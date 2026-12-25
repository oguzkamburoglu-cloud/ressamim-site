"""Etkinlik sayfaları için kalite kontrolü (etkinlik.py sonunda çalışır; ayrıca tek başına da çalışır).

Denetlenenler:
  - üretim uyarıları (labirent çözülemiyor, nokta etiketi çakışıyor, sayı yazacak yer yok…)
  - noktaları birleştir: yönergedeki sayı ile nokta sayısı aynı mı
  - kâğıt: boş mu, çizim çerçeveden / kâğıt kenarından taşıyor mu
  - benzerlik: aynı türde birbirine çok benzeyen sayfa var mı; boyama temalarında aynı çizim iki kez var mı
  - dosyalar: PDF tek sayfa mı, PNG 1240×1754 mü, küçük resim var mı, boyutlar makul mü
  - HTML: tek h1, başlık ve açıklama benzersiz ve uygun uzunlukta mı, bütün yerel bağlantılar çalışıyor mu
Hata bulunursa 1 döner ve raporu /tmp/etkinlik-qa.md'ye yazar.
"""
import html
import pathlib
import re

import numpy as np
from PIL import Image
from pypdf import PdfReader

KOK = pathlib.Path(__file__).resolve().parent.parent
MM = 1240 / 210


def _dhash(yol, alan=(12, 36, 198, 276), boy=16):
    im = Image.open(yol).convert('L')
    im = im.point(lambda v: 255 if v >= 235 else v)  # açık logo tramını (#ececec) yok say
    im = im.crop(tuple(int(v * MM) for v in alan)).resize((boy + 1, boy))
    a = np.asarray(im, dtype=np.int16)
    return (a[:, 1:] > a[:, :-1]).flatten()


def _kagit_denetle(yol, en_az=0.004):
    sorun = []
    a = np.asarray(Image.open(yol).convert('L'))
    h, w = a.shape
    if (w, h) != (1240, 1754):
        sorun.append(f'PNG boyutu {w}×{h}')
        return sorun
    koyu = a < 110
    y0, y1 = int(34 * MM), int(279 * MM)
    if koyu[y0:y1, :int(10.5 * MM)].sum() > 20 or koyu[y0:y1, int(199.5 * MM):].sum() > 20:
        sorun.append('çizim kâğıdın yan kenarına taşıyor')
    # sağ alttaki marka kartı (x 128–198 mm) bu şeridin içinde; yalnız solunu denetle
    if koyu[int(281 * MM):int(283.5 * MM), :int(126 * MM)].sum() > 40:
        sorun.append('çizim alt yazıya taşıyor')
    ic = koyu[y0:y1, int(12 * MM):int(198 * MM)]
    if ic.mean() < en_az:
        sorun.append('kâğıt neredeyse boş')
    if ic.mean() > 0.35:
        sorun.append('kâğıt fazla koyu (çizgiler birbirine girmiş olabilir)')
    return sorun


def denetle(turler, uyarilar, dosya_adi, kok_yol, diller=('tr',), eksik=()) -> int:
    import etkinlik_sayfa as S
    hatalar, notlar = [], []
    sayac = 0
    # 1) üretim uyarıları
    for k, v in sorted(uyarilar.items()):
        for u in v:
            hatalar.append(f'{k}: {u}')
    # 1b) eksik çeviriler
    for x in sorted(set(eksik)):
        hatalar.append(f'çeviri eksik: {x}')
    # 1c) her dilde her sayfa var mı, adresler benzersiz mi
    bolumler = {'boyama-sayfalari'}
    for dil in diller:
        if dil == 'tr':
            continue
        bolumler.add(kok_yol(dil=dil).strip('/'))
        for tur in turler:
            yollar = [kok_yol(tur, o, dil) for o in tur['ogeler']]
            if len(set(yollar)) != len(yollar):
                hatalar.append(f'{dil}/{tur["slug"]}: iki sayfanın adresi aynı')
            for y in yollar + [kok_yol(tur, dil=dil)]:
                if not (KOK / y.strip('/') / 'index.html').exists():
                    hatalar.append(f'{dil}: sayfa yok {y}')
    # 2) sayfa başına
    boyama_cizimleri = {}
    for tur in turler:
        hashler = []
        for oge in tur['ogeler']:
            sayac += 1
            klasor = KOK / kok_yol(tur, oge).strip('/')
            da = dosya_adi(tur, oge)
            ad = f'{tur["slug"]}/{oge[0]}'
            png, pdf, jpg = klasor / f'{da}.png', klasor / f'{da}.pdf', klasor / f'{da}-kucuk.jpg'
            for yol in (png, pdf, jpg, klasor / 'index.html'):
                if not yol.exists():
                    hatalar.append(f'{ad}: {yol.name} yok')
            if not png.exists() or not pdf.exists():
                continue
            try:
                r = PdfReader(str(pdf))
                if len(r.pages) != 1:
                    hatalar.append(f'{ad}: PDF {len(r.pages)} sayfa')
                kutu = r.pages[0].mediabox
                if abs(float(kutu.width) - 595.3) > 2 or abs(float(kutu.height) - 841.9) > 2:
                    hatalar.append(f'{ad}: PDF A4 değil')
            except Exception as hata:  # noqa: BLE001
                hatalar.append(f'{ad}: PDF açılamadı ({hata})')
            if pdf.stat().st_size > 400_000:
                notlar.append(f'{ad}: PDF büyük ({pdf.stat().st_size // 1024} KB)')
            islev = oge[3][0]
            for sorun in _kagit_denetle(png, 0.0012 if islev.startswith('noktalar') else 0.004):
                hatalar.append(f'{ad}: {sorun}')
            # adım adım sayfalarında boş çizim alanı her sayfada aynı; yalnız adım kutularını karşılaştır
            hashler.append((oge[0], _dhash(png, (15, 38, 195, 164) if islev == 'adim_adim' else (12, 36, 198, 276))))
            islev, arg = oge[3]
            if islev == 'boyama':
                if arg in boyama_cizimleri:
                    hatalar.append(f'{ad}: aynı çizim {boyama_cizimleri[arg]} sayfasında da var')
                boyama_cizimleri[arg] = ad
            if islev in ('noktalar', 'noktalar_oto'):
                m = re.search(r'(\d+)’', oge[2].split('den')[-1])
                beklenen = int(m.group(1)) if m else None
                if islev == 'noktalar':
                    n = len(S.NOKTALAR[arg][0])
                else:
                    import etkinlik_otomatik as O
                    n = len(O.noktalar_cikar({arg[0]: arg})[arg[0]]['noktalar'])
                if beklenen != n:
                    hatalar.append(f'{ad}: yönerge {beklenen} nokta diyor, kâğıtta {n} nokta var')
        # benzerlik (labirentler yapı olarak zaten farklı tohumla üretilir)
        if tur['slug'] != 'labirent':
            for i in range(len(hashler)):
                for j in range(i + 1, len(hashler)):
                    fark = int((hashler[i][1] != hashler[j][1]).sum())
                    if fark < 17:  # logo tramı ~1 bit gürültü ekler (önce 18)
                        hatalar.append(f'{tur["slug"]}: {hashler[i][0]} ile {hashler[j][0]} çok benzer (fark {fark}/256)')
        else:
            anahtarlar = [str(o[3][1]) for o in tur['ogeler']]
            if len(set(anahtarlar)) != len(anahtarlar):
                hatalar.append('labirent: aynı ayarla üretilmiş iki labirent var')
    # 3) HTML
    basliklar, aciklamalar = {}, {}
    sayfalar = sorted(KOK.rglob('index.html'))
    for sayfa in sayfalar:
        goreli = sayfa.relative_to(KOK)
        if goreli.parts[0].startswith('.'):
            continue
        metin = sayfa.read_text(encoding='utf-8')
        t = re.search(r'<title>(.*?)</title>', metin, re.S)
        d = re.search(r'<meta name="description" content="([^"]*)"', metin)
        if t:
            basliklar.setdefault(html.unescape(t.group(1)), []).append(str(goreli))
        if d:
            aciklamalar.setdefault(html.unescape(d.group(1)), []).append(str(goreli))
        bolum = next((b for b in bolumler if str(goreli).startswith(b + '/')), None)
        if bolum is None:
            continue
        if len(diller) > 1 and metin.count('rel="alternate" hreflang=') != len(diller) + 1:
            hatalar.append(f'{goreli}: dil bağlantıları eksik')
        if metin.count('<h1') != 1:
            hatalar.append(f'{goreli}: {metin.count("<h1")} adet h1')
        if t and len(html.unescape(t.group(1))) > 90:
            notlar.append(f'{goreli}: başlık uzun ({len(t.group(1))})')
        cjk = bolum.startswith('zh/')
        if not d or not (25 if cjk else 50) <= len(html.unescape(d.group(1))) <= 230:
            hatalar.append(f'{goreli}: açıklama yok ya da uzunluğu uygun değil')
        for hedef in re.findall(r'(?:href|src)="([^"#]+)"', metin):
            if hedef.startswith(('http://', 'https://', 'mailto:', 'data:')):
                continue
            yol = (KOK / hedef.lstrip('/')) if hedef.startswith('/') else (sayfa.parent / hedef)
            if hedef.endswith('/'):
                yol = yol / 'index.html'
            if not yol.resolve().exists():
                hatalar.append(f'{goreli}: kırık bağlantı {hedef}')
    for b, liste in basliklar.items():
        if len(liste) > 1 and any(x.startswith(tuple(bolumler)) for x in liste):
            hatalar.append(f'aynı başlık: "{b}" → {", ".join(liste)}')
    for a, liste in aciklamalar.items():
        if len(liste) > 1 and any(x.startswith(tuple(bolumler)) for x in liste):
            hatalar.append(f'aynı açıklama: {", ".join(liste)}')
    rapor = [f'# Etkinlik QA', f'{sayac} etkinlik denetlendi.', '']
    rapor += ['## Hatalar'] + ([f'- {h}' for h in hatalar] or ['- yok'])
    rapor += ['', '## Notlar'] + ([f'- {n}' for n in notlar] or ['- yok'])
    metin = '\n'.join(rapor) + '\n'
    pathlib.Path('/tmp/etkinlik-qa.md').write_text(metin, encoding='utf-8')
    print(metin)
    return 1 if hatalar else 0


if __name__ == '__main__':
    import sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    import etkinlik as E
    E.diller_yaz  # noqa: B018
    sys.exit(denetle(E.TURLER, {}, E.dosya_adi, E.kok_yol, E.DILLER, E.EKSIK))
