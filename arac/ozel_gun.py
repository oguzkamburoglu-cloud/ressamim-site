#!/usr/bin/env python3
"""Özel günler bölümünü üretir: /ozel-gunler/ (tr) ve /<dil>/<kök>/ (gün o dilde varsa).

Çalıştır (depo kökünde): python3 arac/ozel_gun.py   (etkinlik.py de sonunda çağırır)
Metinler arac/ozel_gun_veri.py, çizimler arac/ozel_gun_cizim.py. Sayfaları elle düzenlemeyin.
Her gün için üç dilsiz A4 kâğıt (PDF + PNG + küçük JPG) ve üçünü birleştiren PDF.
"""
import hashlib
import html
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import etkinlik as E  # noqa: E402
import ortak  # noqa: E402
import ozel_gun_cizim as Z  # noqa: E402
import ozel_gun_cizim2  # noqa: E402
import ozel_gun_cizim3  # noqa: E402
import ozel_gun_cizim4  # noqa: E402
import ozel_gun_cizim5  # noqa: E402
import ozel_gun_cizim6  # noqa: E402
import ozel_gun_cizim7  # noqa: E402
import ozel_gun_cizim8  # noqa: E402
import ozel_gun_cizim9  # noqa: E402
import ozel_gun_cizim10  # noqa: E402
import ozel_gun_cizim11  # noqa: E402
import ozel_gun_cizim12  # noqa: E402
import ozel_gun_cizim13  # noqa: E402
import ozel_gun_cizim14  # noqa: E402
import ozel_gun_cizim15  # noqa: E402
import ozel_gun_cizim16  # noqa: E402
import ozel_gun_veri as V  # noqa: E402

ozel_gun_cizim2.kayit(Z.KAGITLAR)
ozel_gun_cizim3.kayit(Z.KAGITLAR)
ozel_gun_cizim4.kayit(Z.KAGITLAR)
ozel_gun_cizim5.kayit(Z.KAGITLAR)
ozel_gun_cizim6.kayit(Z.KAGITLAR)
ozel_gun_cizim7.kayit(Z.KAGITLAR)
ozel_gun_cizim8.kayit(Z.KAGITLAR)
ozel_gun_cizim9.kayit(Z.KAGITLAR)
ozel_gun_cizim10.kayit(Z.KAGITLAR)
ozel_gun_cizim11.kayit(Z.KAGITLAR)
ozel_gun_cizim12.kayit(Z.KAGITLAR)
ozel_gun_cizim13.kayit(Z.KAGITLAR)
ozel_gun_cizim14.kayit(Z.KAGITLAR)
ozel_gun_cizim15.kayit(Z.KAGITLAR)
ozel_gun_cizim16.kayit(Z.KAGITLAR)
KOK = E.KOK
SITE = E.SITE
URETIM = KOK / 'arac' / 'ozel_gun_uretim.json'
HREFLANG, RTL = E.HREFLANG, E.RTL

STIL = """
.ozel-kagitlar { list-style: none; padding: 0; margin: 18px 0 0; display: grid; gap: 22px; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
.ozel-kagitlar li { background: var(--kart); border: 1px solid var(--cizgi); border-radius: 22px; padding: 16px; display: grid; gap: 8px; box-shadow: var(--golge-1); }
.ozel-kagitlar img { width: 100%; height: auto; border-radius: 10px; border: 1px solid var(--cizgi); background: #fff; }
.ozel-kagitlar h3 { margin: 4px 0 0; font-size: 1.2rem; }
.ozel-kagitlar p { margin: 0; color: var(--soluk); }
.ozel-kagitlar .indirme { display: flex; flex-wrap: wrap; gap: 8px; }
.ozel-tarih { display: inline-block; background: var(--kagit-2); border: 1px solid var(--cizgi); border-radius: 999px; padding: 6px 14px; font-weight: 800; }
.ozel-fikir { margin: 10px 0 0; padding-inline-start: 22px; display: grid; gap: 8px; font-size: 1.05rem; }
""".strip() + '\n'


def kagit_svg(gun, tur):
    return Z.kagit(tur, Z.KAGITLAR[gun['slug']][tur]())


def bas(dil, baslik, aciklama, yol_fn, diller, resim, jsonld, tur='website'):
    e = html.escape
    adres = SITE + yol_fn(dil)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE + yol_fn(d)}">' for d in diller)
    xd = 'en' if 'en' in diller else diller[0]
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + yol_fn(xd)}">'
    yon = ' dir="rtl"' if dil in RTL else ''
    # dil menüsü: sayfa o dilde yoksa o dilin ana sayfasına gider
    menu_fn = lambda d: yol_fn(d) if d in diller else ortak.ana(d)  # noqa: E731
    return f"""<!doctype html>
<html lang="{HREFLANG.get(dil, dil)}"{yon}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · {ortak.marka(dil)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{adres}">
{alt}
<link rel="icon" href="/simge.png">
<meta property="og:type" content="{tur}"><meta property="og:site_name" content="{ortak.marka(dil)}"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}"><meta property="og:url" content="{adres}"><meta property="og:image" content="{resim}"><meta property="og:locale" content="{HREFLANG.get(dil, dil).replace('-', '_')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/stil.css">
<link rel="stylesheet" href="/{E.KLASOR}/etkinlik.css">
<link rel="stylesheet" href="/{V.KLASOR}/ozel.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body class="etk-sayfa">
{ortak.ust_cubuk(dil, 'ozel', menu_fn)}
<main class="etk kap">
"""


def son(dil, yol_fn, diller):
    U = E.ui(dil)
    menu_fn = lambda d: yol_fn(d) if d in diller else ortak.ana(d)  # noqa: E731
    return f"""<p class="lisans">{html.escape(U['lisans'])}</p>
</main>
{ortak.alt_bilgi(dil, E.tur_baglantilari(dil), menu_fn, dil_satiri=False)}
<script src="/site.js" defer></script>
</body>
</html>
"""


def gun_sayfasi(dil, gun) -> str:
    e = html.escape
    U, EU = V.UI[dil], E.ui(dil)
    m = gun['metin'][dil]
    diller = V.diller(gun)
    yol_fn = lambda d: V.gun_yol(gun, d)  # noqa: E731
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['kok_ad'], V.hub_yol(dil)), (m['ad'], None)])
    png = SITE + V.dosya_yolu(gun, 'boyama', '.png')
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': m['h1'], 'description': m['aciklama'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil), 'isAccessibleForFree': True,
          'hasPart': [{'@type': 'ImageObject', 'name': U['kagit'][t][0], 'contentUrl': SITE + V.dosya_yolu(gun, t, '.png'),
                       'thumbnailUrl': SITE + V.dosya_yolu(gun, t, '-kucuk.jpg')} for t in V.TURLER]}
    kagitlar = ''
    for t in V.TURLER:
        ad, acik = U['kagit'][t]
        kagitlar += (f'<li><a href="{V.dosya_yolu(gun, t, ".png")}"><img src="{V.dosya_yolu(gun, t, "-kucuk.jpg")}" '
                     f'width="397" height="561" alt="{e(m["ad"])}: {e(ad)}" loading="lazy"></a>'
                     f'<h3>{e(ad)}</h3><p>{e(acik)}</p><div class="indirme">'
                     f'<a class="dugme ana" href="{V.dosya_yolu(gun, t, ".pdf")}" download>{e(EU["pdf"])}</a>'
                     f'<a class="dugme ikinci" href="{V.dosya_yolu(gun, t, ".png")}" download>{e(EU["png"])}</a></div></li>')
    fikir = ''.join(f'<li>{e(x)}</li>' for x in m['fikirler'])
    digerleri = [g for g in V.sirali() if g is not gun and dil in g['metin']]
    diger = ''
    if digerleri:
        diger = (f'<h2 class="ara-baslik">{e(U["diger_h2"])}</h2><nav class="tur-cipler">' + ''.join(
            f'<a href="{V.gun_yol(g, dil)}">{e(g["metin"][dil]["ad"])} · {e(g["metin"][dil]["tarih_metni"])}</a>'
            for g in digerleri) + '</nav>')
    return (bas(dil, m['h1'], m['aciklama'], yol_fn, diller, png, [yld, ld], 'article') + yi + f"""
<header class="etk-bas">
<h1>{e(m['h1'])}</h1>
<p><span class="ozel-tarih">{e(U['tarih'])}: {e(m['tarih_metni'])}</span></p>
<p class="giris-metni">{e(m['giris'])}</p>
</header>
<h2 class="ara-baslik">{e(U['kagitlar_h2'])}</h2>
<ul class="ozel-kagitlar">{kagitlar}</ul>
<p class="hepsi"><a class="dugme ikinci" href="{V.dosya_yolu(gun, 'hepsi', '.pdf')}" download>{e(U['hepsi_pdf'])}</a></p>
<section class="tur-grup"><h2>{e(U['odev_h2'])}</h2><ol class="ozel-fikir">{fikir}</ol></section>
<aside class="ipucu"><h2>{e(EU['veli_h2'])}</h2><p>{e(m['ipucu'])}</p></aside>
{E.uygulama(dil)}
{diger}
""" + son(dil, yol_fn, diller))


def hub_sayfasi(dil) -> str:
    e = html.escape
    U = V.UI[dil]
    diller = V.tum_diller()
    yol_fn = V.hub_yol
    gunler = [g for g in V.sirali() if dil in g['metin']]
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['kok_ad'], None)])
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': U['h1'], 'description': U['aciklama'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil),
          'hasPart': [{'@type': 'CollectionPage', 'name': g['metin'][dil]['h1'], 'url': SITE + V.gun_yol(g, dil)}
                      for g in gunler]}
    kartlar = V.kartlar(dil)
    return (bas(dil, U['h1'], U['aciklama'], yol_fn, diller,
                SITE + V.dosya_yolu(gunler[0], 'boyama', '.png'), [yld, ld]) + yi + f"""
<header class="etk-bas merkez">
<h1>{e(U['h1'])}</h1>
<p class="giris-metni">{e(U['giris'])}</p>
</header>
<ul class="buyuk-izgara">{kartlar}</ul>
{E.uygulama(dil)}
""" + son(dil, yol_fn, diller))


def yaz(yol, icerik, yazilan):
    d = KOK / yol.strip('/')
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(icerik, encoding='utf-8')
    yazilan.add(d)


def main():
    hedef = KOK / V.KLASOR
    hedef.mkdir(exist_ok=True)
    ozet = json.loads(URETIM.read_text()) if URETIM.exists() else {}
    yeni, isler, toplu = {}, [], []
    gecici = pathlib.Path(tempfile.mkdtemp(prefix='ozel-'))
    yazilan = set()
    for gun in V.GUNLER:
        gk = hedef / gun['slug']
        gk.mkdir(parents=True, exist_ok=True)
        svgler, hepsi_ozet, gecerli = [], [], {'index.html'}
        for t in V.TURLER:
            icerik = kagit_svg(gun, t)
            h = hashlib.sha1(icerik.encode()).hexdigest()[:16]
            anahtar = f'{gun["slug"]}/{t}'
            yeni[anahtar] = h
            hepsi_ozet.append(h)
            svg = gecici / f'{gun["slug"]}-{t}.svg'
            svg.write_text(icerik, encoding='utf-8')
            svgler.append(str(svg))
            dosyalar = [KOK / V.dosya_yolu(gun, t, u).strip('/') for u in ('.pdf', '.png', '-kucuk.jpg')]
            gecerli.update(d.name for d in dosyalar)
            if ozet.get(anahtar) != h or not all(d.exists() for d in dosyalar):
                isler.append({'svg': str(svg), 'pdf': str(dosyalar[0]), 'png': str(dosyalar[1]), 'jpg': str(dosyalar[2])})
        hepsi = KOK / V.dosya_yolu(gun, 'hepsi', '.pdf').strip('/')
        gecerli.add(hepsi.name)
        yeni[f'{gun["slug"]}/hepsi'] = hashlib.sha1(''.join(hepsi_ozet).encode()).hexdigest()[:16]
        if ozet.get(f'{gun["slug"]}/hepsi') != yeni[f'{gun["slug"]}/hepsi'] or not hepsi.exists():
            toplu.append({'svgler': svgler, 'pdf': str(hepsi)})
        for eski in gk.iterdir():
            if eski.is_file() and eski.name not in gecerli:
                eski.unlink()
        for dil in V.diller(gun):
            yaz(V.gun_yol(gun, dil), gun_sayfasi(dil, gun), yazilan)
    for dil in V.tum_diller():
        yaz(V.hub_yol(dil), hub_sayfasi(dil), yazilan)
    (hedef / 'ozel.css').write_text(STIL, encoding='utf-8')
    # artık olmayan gün klasörlerini sil (Türkçe klasörde dosyalar da durur)
    kokler = {KOK / V.hub_yol(d).strip('/') for d in V.KOK}
    for k in kokler:
        if not k.exists():
            continue
        for d in sorted(k.iterdir(), reverse=True):
            if d.is_dir() and d not in yazilan and not (k == hedef and d.name in {g['slug'] for g in V.GUNLER}):
                shutil.rmtree(d)
        if k != hedef and k not in yazilan and not any(y.is_relative_to(k) for y in yazilan):
            shutil.rmtree(k)
    if isler or toplu:
        liste = gecici / 'isler.json'
        liste.write_text(json.dumps({'yazi': str(KOK / 'yazi'), 'isler': isler, 'toplu': toplu}), encoding='utf-8')
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_ciz.js'), str(liste)], check=True)
        E.kucult([pathlib.Path(i['png']) for i in isler])
        E.pdf_kucult([pathlib.Path(i['pdf']) for i in isler] + [pathlib.Path(t['pdf']) for t in toplu])
    shutil.rmtree(gecici)
    URETIM.write_text(json.dumps(yeni, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    print(f'özel günler: {len(V.GUNLER)} gün, {len(isler)} kâğıt yeniden çizildi, {len(yazilan)} sayfa')


if __name__ == '__main__':
    main()
    if '--harita' in sys.argv:
        subprocess.run([sys.executable, str(KOK / 'arac' / 'site_haritasi.py')], check=True)
