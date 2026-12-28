#!/usr/bin/env python3
"""Sınıf paketleri bölümünü üretir: /sinif-paketleri/ (tr) ve /<dil>/<kök>/ (11 dil).

Çalıştır (depo kökünde): python3 arac/sinif_paketi.py   (etkinlik.py de sonunda çağırır)
Metinler ve tarifler arac/sinif_paketi_veri.py. Sayfalar mevcut etkinlik kâğıtlarından seçilir;
her paket için 20 sayfalık tek PDF (dilsiz) /sinif-paketleri/<slug>/ içinde durur. Sayfaları elle düzenlemeyin.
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
import sinif_paketi_veri as V  # noqa: E402

KOK = E.KOK
SITE = E.SITE
URETIM = KOK / 'arac' / 'sinif_paketi_uretim.json'
HREFLANG, RTL = E.HREFLANG, E.RTL

STIL = """
.paket-ust { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; margin-top: 14px; }
.paket-plan { margin: 10px 0 0; padding-inline-start: 22px; display: grid; gap: 8px; font-size: 1.05rem; }
.paket-yelpaze { display: flex; justify-content: center; align-items: flex-end; height: 300px; padding: 26px 20px 0;
  background: var(--z, var(--kagit-2)); border-radius: 26px; overflow: hidden; margin: 18px 0 0; }
.paket-yelpaze .yelpaze { position: relative; width: 100%; max-width: 420px; height: 100%; display: block; }
""".strip() + '\n'


def bas(dil, baslik, aciklama, yol_fn, resim, jsonld, tur='website'):
    e = html.escape
    adres = SITE + yol_fn(dil)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE + yol_fn(d)}">' for d in V.DILLER)
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + yol_fn("en")}">'
    yon = ' dir="rtl"' if dil in RTL else ''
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
<link rel="stylesheet" href="/{V.KLASOR}/paket.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body class="etk-sayfa">
{ortak.ust_cubuk(dil, 'paket', yol_fn)}
<main class="etk kap">
"""


def son(dil, yol_fn):
    U = E.ui(dil)
    return f"""<p class="lisans">{html.escape(U['lisans'])}</p>
</main>
{ortak.alt_bilgi(dil, E.tur_baglantilari(dil), yol_fn, dil_satiri=False)}
<script src="/site.js" defer></script>
</body>
</html>
"""


def paket_sayfasi(dil, p, i) -> str:
    e = html.escape
    U, EU = V.UI[dil], E.ui(dil)
    ad, kisa, yas = V.ad(p, dil), V.kisa(p, dil), V.yas_adi(E, dil, p['yas'])
    yol_fn = lambda d: V.paket_yol(p, d)  # noqa: E731
    sec = V.secim(p, E.TURLER, E.EG.gruplar)
    baslik = f'{ad} · {yas}'
    aciklama = f'{kisa} {U["kart"]}.'
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['menu'], V.hub_yol(dil)), (ad, None)])
    png = SITE + E.dosya_yolu(*sec[0], '.png')
    yas_aralik = p['slug'].rsplit('-', 2)[-2:]
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': baslik, 'description': kisa,
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil), 'isAccessibleForFree': True,
          'learningResourceType': 'worksheet', 'educationalUse': 'classroom', 'typicalAgeRange': '-'.join(yas_aralik),
          'audience': {'@type': 'EducationalAudience', 'educationalRole': 'teacher'},
          'encoding': {'@type': 'MediaObject', 'contentUrl': SITE + V.pdf_yol(p), 'encodingFormat': 'application/pdf'},
          'image': png, 'provider': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': SITE + '/'},
          'hasPart': [{'@type': 'CreativeWork', 'name': E.oge_metni(dil, t, o)['h1'], 'url': SITE + E.kok_yol(t, o, dil)}
                      for t, o in sec]}
    resimler = [E.dosya_yolu(t, o, '-kucuk.jpg') for t, o in (sec[0], sec[len(sec) // 2], sec[-1])]
    yel = E.yelpaze(None, [], resimler)
    kartlar = ''.join(f'<li>{E.kart(dil, t, o, E.kok_yol(t, o, dil), n)}</li>' for n, (t, o) in enumerate(sec, 1))
    plan = ''.join(f'<li>{e(x)}</li>' for x in U['plan'])
    digerleri = [q for q in V.PAKETLER if q is not p]
    return (bas(dil, baslik, aciklama, yol_fn, png, [yld, ld], 'article') + yi + f"""
<header class="etk-bas">
<h1>{e(ad)}</h1>
<p class="kucuk-not">{e(yas)} · {e(U['kart'])}</p>
<p class="giris-metni">{e(kisa)}</p>
<div class="paket-ust indirme"><a class="dugme ana" href="{V.pdf_yol(p)}" download>{e(U['pdf'])}</a></div>
<div class="paket-yelpaze" style="--z: {E.RENKLER[i % len(E.RENKLER)]}">{yel}</div>
</header>
<section class="tur-grup"><h2>{e(U['plan_h2'])}</h2><ol class="paket-plan">{plan}</ol></section>
<section class="tur-grup"><h2>{e(U['sayfalar_h2'])}</h2>
<ul class="sayfa-izgara">{kartlar}</ul></section>
<p class="hepsi"><a class="dugme ana" href="{V.pdf_yol(p)}" download>{e(U['pdf'])}</a></p>
{E.uygulama(dil)}
<section class="tur-grup"><h2>{e(U['diger_h2'])}</h2>
<ul class="buyuk-izgara">{V.kartlar(E, dil, digerleri)}</ul></section>
""" + son(dil, yol_fn))


def hub_sayfasi(dil) -> str:
    e = html.escape
    U = V.UI[dil]
    yol_fn = V.hub_yol
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['menu'], None)])
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': U['h1'], 'description': U['aciklama'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil),
          'hasPart': [{'@type': 'LearningResource', 'name': V.ad(p, dil), 'url': SITE + V.paket_yol(p, dil)}
                      for p in V.PAKETLER]}
    bolumler = ''
    for y in range(3):
        ps = [p for p in V.PAKETLER if p['yas'] == y]
        bolumler += (f'<section id="yas-{y + 1}" class="tur-grup"><h2>{e(V.yas_adi(E, dil, y))}</h2>\n'
                     f'<ul class="buyuk-izgara">{V.kartlar(E, dil, ps)}</ul></section>\n')
    ilk = V.secim(V.PAKETLER[0], E.TURLER, E.EG.gruplar)[0]
    return (bas(dil, U['h1'], U['aciklama'], yol_fn, SITE + E.dosya_yolu(*ilk, '.png'), [yld, ld]) + yi + f"""
<header class="etk-bas merkez">
<h1>{e(U['h1'])}</h1>
<p class="giris-metni">{e(U['giris'])}</p>
<ul class="olcu"><li><b>{len(V.PAKETLER)} × {e(U['kart'])}</b></li><li><b>3–12</b></li></ul>
</header>
{bolumler}<section class="tur-grup"><h2>{e(U['plan_h2'])}</h2><ol class="paket-plan">{''.join(f'<li>{e(x)}</li>' for x in U['plan'])}</ol></section>
{E.uygulama(dil)}
""" + son(dil, yol_fn))


def yaz(yol, icerik, yazilan):
    d = KOK / yol.strip('/')
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(icerik, encoding='utf-8')
    yazilan.add(d)


def main():
    hedef = KOK / V.KLASOR
    hedef.mkdir(exist_ok=True)
    ozet = json.loads(URETIM.read_text()) if URETIM.exists() else {}
    yeni, toplu = {}, []
    gecici = pathlib.Path(tempfile.mkdtemp(prefix='paket-'))
    yazilan = set()
    for i, p in enumerate(V.PAKETLER):
        pk = hedef / p['slug']
        pk.mkdir(parents=True, exist_ok=True)
        svgler, hs = [], []
        for n, (t, o) in enumerate(V.secim(p, E.TURLER, E.EG.gruplar)):
            icerik = E.kagit_uret(t, o)
            hs.append(hashlib.sha1(icerik.encode()).hexdigest()[:16])
            svg = gecici / f'{p["slug"]}-{n:02d}.svg'
            svg.write_text(icerik, encoding='utf-8')
            svgler.append(str(svg))
        h = hashlib.sha1(''.join(hs).encode()).hexdigest()[:16]
        yeni[p['slug']] = h
        pdf = KOK / V.pdf_yol(p).strip('/')
        if ozet.get(p['slug']) != h or not pdf.exists():
            toplu.append({'svgler': svgler, 'pdf': str(pdf)})
        for eski in pk.iterdir():
            if eski.is_file() and eski.name not in ('index.html', pdf.name):
                eski.unlink()
        for dil in V.DILLER:
            yaz(V.paket_yol(p, dil), paket_sayfasi(dil, p, i), yazilan)
    for dil in V.DILLER:
        yaz(V.hub_yol(dil), hub_sayfasi(dil), yazilan)
    (hedef / 'paket.css').write_text(STIL, encoding='utf-8')
    # artık olmayan paket klasörlerini sil
    for dil in V.DILLER:
        k = KOK / V.hub_yol(dil).strip('/')
        for d in k.iterdir():
            if d.is_dir() and d not in yazilan:
                shutil.rmtree(d)
    if toplu:
        liste = gecici / 'isler.json'
        liste.write_text(json.dumps({'yazi': str(KOK / 'yazi'), 'isler': [], 'toplu': toplu}), encoding='utf-8')
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_ciz.js'), str(liste)], check=True)
        E.pdf_kucult([pathlib.Path(t['pdf']) for t in toplu])
    shutil.rmtree(gecici)
    URETIM.write_text(json.dumps(yeni, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    print(f'sınıf paketleri: {len(V.PAKETLER)} paket, {len(toplu)} PDF yeniden çizildi, {len(yazilan)} sayfa')


if __name__ == '__main__':
    main()
