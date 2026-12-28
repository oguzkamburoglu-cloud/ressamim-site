#!/usr/bin/env python3
"""Sanat Kütüphanesi bölümünü üretir: /sanat/ (tr) ve /<dil>/<kök>/ (o dilde metin varsa).

Çalıştır (depo kökünde): python3 arac/sanat.py   (etkinlik.py de sonunda çağırır)
Metinler arac/sanat_veri.py (+ arac/ceviri/sanat/<dil>.json), çizimler arac/sanat_cizim.py. Sayfaları elle düzenlemeyin.
Yapı (site standardı, Oguz 14 Ara 2026): menüde kendi sayfası → alanlar büyük görselli kartlarla → alan sayfasında
kâğıt kartları → her kâğıdın kendi sayfası (bilgi, nasıl yapılır, PDF/PNG). Kâğıtlar dilsiz, PDF her dilde aynı.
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
import sanat_cizim as C  # noqa: E402
import sanat_veri as V  # noqa: E402

KOK = E.KOK
SITE = E.SITE
URETIM = KOK / 'arac' / 'sanat_uretim.json'
HREFLANG, RTL = E.HREFLANG, E.RTL

STIL = """
.etk .sanat-bilgi { background: var(--kart); border: 1px solid var(--cizgi); border-radius: 18px; padding: 14px 18px; margin: 14px 0 0; }
.sanat-bilgi h2 { margin: 0 0 6px; font-size: 1.15rem; }
.sanat-bilgi p { margin: 0; }
.sanat-adim { margin: 8px 0 0; padding-inline-start: 22px; display: grid; gap: 6px; }
.sanat-telif { color: var(--soluk); font-size: .92rem; margin: 10px 0 0; }
.sanat-yas { display: inline-block; background: var(--kagit-2); border: 1px solid var(--cizgi); border-radius: 999px; padding: 4px 12px; font-weight: 800; margin: 0 0 8px; }
""".strip() + '\n'


def bas(dil, baslik, aciklama, yol_fn, diller, resim, jsonld, tur='website'):
    e = html.escape
    adres = SITE + yol_fn(dil)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in jsonld)
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE + yol_fn(d)}">' for d in diller)
    xd = 'en' if 'en' in diller else diller[0]
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + yol_fn(xd)}">'
    yon = ' dir="rtl"' if dil in RTL else ''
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
<link rel="stylesheet" href="/{V.KLASOR}/sanat.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body class="etk-sayfa">
{ortak.ust_cubuk(dil, 'sanat', menu_fn)}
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


def sss(dil):
    S = V.UI[dil]['sss']
    h = '<div class="etk-sss">' + ''.join(
        f'<details><summary>{html.escape(s)}</summary><p>{html.escape(c)}</p></details>' for s, c in S) + '</div>'
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': s, 'acceptedAnswer': {'@type': 'Answer', 'text': c}} for s, c in S]}
    return h, ld


def kart(dil, alan, oge):
    e = html.escape
    m = oge['metin'][dil]
    return (f'<a class="kart" href="{V.oge_yol(alan, oge, dil)}"><span class="resim"><img src="{V.dosya_yolu(alan, oge, "-kucuk.jpg")}" '
            f'width="397" height="561" alt="{e(E.ui(dil)["onizleme"].format(x=m["h1"]))}" loading="lazy"></span>'
            f'<h3>{e(m["ad"])}</h3><p>{e(m["kisa"])}</p></a>')


def oge_sayfasi(dil, alan, oge) -> str:
    e = html.escape
    U, EU = V.UI[dil], E.ui(dil)
    m, am = oge['metin'][dil], alan['metin'][dil]
    diller = V.oge_diller(alan, oge)
    yol_fn = lambda d: V.oge_yol(alan, oge, d)  # noqa: E731
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['kok_ad'], V.hub_yol(dil)),
                         (am['ad'], V.alan_yol(alan, dil)), (m['ad'], None)])
    png, pdf, jpg = (V.dosya_yolu(alan, oge, u) for u in ('.png', '.pdf', '-kucuk.jpg'))
    yas = alan['yas']
    aciklama = f'{m["kisa"]} {U["yas"]} {yas}. A4 PDF.'
    ld = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': m['h1'], 'description': m['kisa'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil), 'isAccessibleForFree': True,
          'learningResourceType': 'worksheet', 'typicalAgeRange': yas.replace('–', '-'), 'educationalUse': 'activity',
          'about': am['ad'], 'image': SITE + png, 'thumbnailUrl': SITE + jpg,
          'encoding': {'@type': 'MediaObject', 'contentUrl': SITE + pdf, 'encodingFormat': 'application/pdf'},
          'creator': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': SITE + '/'}}
    adim = ''.join(f'<li>{e(x)}</li>' for x in m['adimlar'])
    telif = f'<p class="sanat-telif">{e(U["telif"])}</p>' if oge.get('eser') else ''
    digerleri = [o for o in alan['ogeler'] if o is not oge and dil in o['metin']]
    kartlar = ''.join(f'<li>{kart(dil, alan, o)}</li>' for o in digerleri)
    return (bas(dil, m['h1'], aciklama, yol_fn, diller, SITE + png, [yld, ld], 'article') + yi + f"""
<div class="oge-ust">
<div class="kagit-kutu"><img class="kagit yazdir" src="{png}" width="1240" height="1754" alt="{e(EU['alt_kagit'].format(h1=m['h1']))}"></div>
<div class="oge-yan">
<h1>{e(m['h1'])}</h1>
<p class="sanat-yas">{e(U['yas'])} {e(yas)}</p>
<p class="oge-giris">{e(m['kisa'])}</p>
<div class="indirme"><a class="dugme ana" href="{pdf}" download>{e(EU['pdf'])}</a><a class="dugme ikinci" href="{png}" download>{e(EU['png'])}</a><button class="dugme ikinci" type="button" onclick="window.print()">{e(EU['yazdir'])}</button></div>
<section class="sanat-bilgi"><h2>{e(U['bilgi_h2'])}</h2><p>{e(m['bilgi'])}</p>{telif}</section>
<section class="sanat-bilgi"><h2>{e(U['nasil_h2'])}</h2><ol class="sanat-adim">{adim}</ol></section>
{E.uygulama(dil, mini=True)}
<div class="veli">
<h2>{e(EU['veli_h2'])}</h2>
<p>{e(am['rehber'])}</p>
</div>
</div>
</div>
<h2 class="ara-baslik">{e(U['diger_h2'])}</h2>
<ul class="sayfa-izgara">{kartlar}</ul>
<p class="hepsi"><a class="dugme ikinci" href="{V.alan_yol(alan, dil)}">{e(am['ad'])} · {e(U['kart_dugme'].format(n=len(digerleri) + 1))}</a></p>
<h2 class="ara-baslik">{e(U['alan_diger_h2'])}</h2>
<ul class="buyuk-izgara">{V.alan_kartlari(dil, ozel=alan)}</ul>
""" + son(dil, yol_fn, diller))


def alan_sayfasi(dil, alan) -> str:
    e = html.escape
    U, EU = V.UI[dil], E.ui(dil)
    am = alan['metin'][dil]
    diller = V.alan_diller(alan)
    yol_fn = lambda d: V.alan_yol(alan, d)  # noqa: E731
    ogs = [o for o in alan['ogeler'] if dil in o['metin']]
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['kok_ad'], V.hub_yol(dil)), (am['ad'], None)])
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': am['h1'], 'description': am['aciklama'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil), 'isAccessibleForFree': True,
          'hasPart': [{'@type': 'LearningResource', 'name': o['metin'][dil]['h1'], 'url': SITE + V.oge_yol(alan, o, dil),
                       'image': SITE + V.dosya_yolu(alan, o, '.png')} for o in ogs]}
    kartlar = ''.join(f'<li>{kart(dil, alan, o)}</li>' for o in ogs)
    return (bas(dil, am['h1'], am['aciklama'], yol_fn, diller, SITE + V.dosya_yolu(alan, ogs[0], '.png'), [yld, ld])
            + yi + f"""
<header class="etk-bas">
<h1>{e(am['h1'])}</h1>
<p><span class="sanat-yas">{e(U['yas'])} {e(alan['yas'])}</span></p>
<p class="giris-metni">{e(am['giris'])}</p>
</header>
<h2 class="ara-baslik">{e(U['kagitlar_h2'])}</h2>
<ul class="sayfa-izgara">{kartlar}</ul>
<p class="hepsi"><a class="dugme ikinci" href="{V.toplu_yolu(alan)}" download>{e(U['hepsi_pdf'])}</a></p>
<aside class="ipucu"><h2>{e(EU['veli_h2'])}</h2><p>{e(am['rehber'])}</p></aside>
{E.uygulama(dil)}
<h2 class="ara-baslik">{e(U['alan_diger_h2'])}</h2>
<ul class="buyuk-izgara">{V.alan_kartlari(dil, ozel=alan)}</ul>
""" + son(dil, yol_fn, diller))


def hub_sayfasi(dil) -> str:
    e = html.escape
    U = V.UI[dil]
    diller = V.tum_diller()
    yol_fn = V.hub_yol
    alanlar = [a for a in V.ALANLAR if dil in V.alan_diller(a)]
    yi, yld = E.yol_izi([(ortak.marka(dil), E.ana_adres(dil)), (U['kok_ad'], None)])
    sh, sld = sss(dil)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': U['h1'], 'description': U['aciklama'],
          'url': SITE + yol_fn(dil), 'inLanguage': HREFLANG.get(dil, dil), 'isAccessibleForFree': True,
          'hasPart': [{'@type': 'CollectionPage', 'name': a['metin'][dil]['h1'], 'url': SITE + V.alan_yol(a, dil)}
                      for a in alanlar]}
    ilk = alanlar[0]
    return (bas(dil, U['h1'], U['aciklama'], yol_fn, diller, SITE + V.dosya_yolu(ilk, ilk['ogeler'][0], '.png'),
                [yld, ld, sld]) + yi + f"""
<header class="etk-bas merkez">
<h1>{e(U['h1'])}</h1>
<p class="giris-metni">{e(U['giris'])}</p>
</header>
<section class="tur-grup"><h2>{e(U['alanlar_h2'])}</h2>
<ul class="buyuk-izgara">{V.alan_kartlari(dil)}</ul></section>
{E.uygulama(dil)}
<h2 class="ara-baslik">{e(U['sss_h2'])}</h2>
{sh}
""" + son(dil, yol_fn, diller))


def yaz(yol, icerik, yazilan):
    d = KOK / yol.strip('/')
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(icerik, encoding='utf-8')
    yazilan.add(d)


def harita_ekle(yazilan):
    """Yeni sayfaları sitemap-<dil>.xml'e ekler (tam site_haritasi.py çok yavaş; o çalışınca zaten hepsini yazar)."""
    import datetime
    import site_haritasi as SH
    bugun = datetime.date.today().isoformat()
    gruplar = {}
    for d in sorted(yazilan):
        adres = SITE + '/' + '/'.join(d.relative_to(KOK).parts) + '/'
        gruplar.setdefault(SH.adres_dili(adres), []).append(adres)
    for dil, adresler in gruplar.items():
        yol = KOK / f'sitemap-{dil}.xml'
        if not yol.exists():
            continue
        metin = yol.read_text(encoding='utf-8')
        ek = ''.join(f'  <url>\n    <loc>{a}</loc>\n    <lastmod>{bugun}</lastmod>\n  </url>\n'
                     for a in adresler if f'<loc>{a}</loc>' not in metin)
        if ek:
            yol.write_text(metin.replace('</urlset>', ek + '</urlset>'), encoding='utf-8')


def main():
    hedef = KOK / V.KLASOR
    hedef.mkdir(exist_ok=True)
    ozet = json.loads(URETIM.read_text()) if URETIM.exists() else {}
    yeni, isler, toplu = {}, [], []
    gecici = pathlib.Path(tempfile.mkdtemp(prefix='sanat-'))
    yazilan = set()
    for alan in V.ALANLAR:
        ak = hedef / alan['slug']
        ak.mkdir(parents=True, exist_ok=True)
        svgler, hepsi_ozet = [], []
        for oge in alan['ogeler']:
            icerik = C.KAGITLAR[oge['slug']]()
            h = hashlib.sha1(icerik.encode()).hexdigest()[:16]
            anahtar = f'{alan["slug"]}/{oge["slug"]}'
            yeni[anahtar] = h
            hepsi_ozet.append(h)
            svg = gecici / f'{oge["slug"]}.svg'
            svg.write_text(icerik, encoding='utf-8')
            svgler.append(str(svg))
            dosyalar = [KOK / V.dosya_yolu(alan, oge, u).strip('/') for u in ('.pdf', '.png', '-kucuk.jpg')]
            dosyalar[0].parent.mkdir(parents=True, exist_ok=True)
            if ozet.get(anahtar) != h or not all(d.exists() for d in dosyalar):
                isler.append({'svg': str(svg), 'pdf': str(dosyalar[0]), 'png': str(dosyalar[1]), 'jpg': str(dosyalar[2])})
            for dil in V.oge_diller(alan, oge):
                yaz(V.oge_yol(alan, oge, dil), oge_sayfasi(dil, alan, oge), yazilan)
        hepsi = KOK / V.toplu_yolu(alan).strip('/')
        yeni[f'{alan["slug"]}/hepsi'] = hashlib.sha1(''.join(hepsi_ozet).encode()).hexdigest()[:16]
        if ozet.get(f'{alan["slug"]}/hepsi') != yeni[f'{alan["slug"]}/hepsi'] or not hepsi.exists():
            toplu.append({'svgler': svgler, 'pdf': str(hepsi)})
        for dil in V.alan_diller(alan):
            yaz(V.alan_yol(alan, dil), alan_sayfasi(dil, alan), yazilan)
    for dil in V.tum_diller():
        yaz(V.hub_yol(dil), hub_sayfasi(dil), yazilan)
    (hedef / 'sanat.css').write_text(STIL, encoding='utf-8')
    # artık olmayan sayfa klasörlerini sil (tr klasöründe kâğıt dosyaları da durur: yalnız index.html'i olmayanlar kalır)
    for dil in V.tum_diller():
        k = KOK / V.hub_yol(dil).strip('/')
        for d in sorted(k.rglob('index.html'), reverse=True):
            if d.parent not in yazilan:
                d.unlink()
    if isler or toplu:
        liste = gecici / 'isler.json'
        liste.write_text(json.dumps({'yazi': str(KOK / 'yazi'), 'isler': isler, 'toplu': toplu}), encoding='utf-8')
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_ciz.js'), str(liste)], check=True)
        E.kucult([pathlib.Path(i['png']) for i in isler])
        E.pdf_kucult([pathlib.Path(i['pdf']) for i in isler] + [pathlib.Path(t['pdf']) for t in toplu])
    shutil.rmtree(gecici)
    URETIM.write_text(json.dumps(yeni, indent=0, sort_keys=True) + '\n', encoding='utf-8')
    harita_ekle(yazilan)
    n = sum(len(a['ogeler']) for a in V.ALANLAR)
    print(f'sanat: {len(V.ALANLAR)} alan, {n} kâğıt, {len(isler)} yeniden çizildi, {len(yazilan)} sayfa')


if __name__ == '__main__':
    main()
    if '--harita' in sys.argv:
        subprocess.run([sys.executable, str(KOK / 'arac' / 'site_haritasi.py')], check=True)
