#!/usr/bin/env python3
"""Özellikler sayfasını üretir: /ozellikler/ (tr) ve /<dil>/<kök>/ (11 dil).

Çalıştır (depo kökünde): python3 arac/ozellik.py
Her özellik bir video kartıdır (uygulamanın gerçek ekran kaydı, video/<dil>/<sahne>.mp4). Metinler arac/ozellik_veri.py.
Ana sayfadaki "Uygulamada neler var?" bölümü aynı kartları kullanır (uret.py → bant()). Sayfaları elle düzenlemeyin.
"""
import html
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ortak  # noqa: E402
import ozellik_veri as V  # noqa: E402

KOK = ortak.KOK
SITE = 'https://ressamim.com'
HREFLANG = {'zh': 'zh-Hans'}
RTL = {'ar', 'ur'}


def video_dili(dil, sahne):
    for d in (dil, 'en', 'tr'):
        if (KOK / 'video' / d / f'{sahne}.mp4').exists():
            return d
    raise FileNotFoundError(f'video/{dil}/{sahne}.mp4')


def kart(dil, sahne, renk, r='/'):
    """Videolu özellik kartı. Video görünürken sessiz oynar (site.js data-oto); ses düğmesi o videonun sesini açar."""
    e = html.escape
    M, U = ortak.METIN[dil], V.METIN[dil]
    ad, acik = U[sahne]
    v = video_dili(dil, sahne)
    kimlik = f'oz-{sahne}'
    return (f'<li class="oz-kart belir" style="--r: {renk}">'
            f'<div class="oz-sahne"><div class="telefon kucuk">'
            f'<video id="{kimlik}" data-oto loop muted playsinline preload="none" poster="{r}video/{v}/{sahne}.jpg" '
            f'aria-label="{e(ad)}"><source src="{r}video/{v}/{sahne}.mp4" type="video/mp4"></video></div>'
            f'<button class="ses" type="button" data-ses="{kimlik}" data-acik="{e(M["ses_ac_vitrin"])}" '
            f'data-kapali="{e(M["ses_kapat"])}" aria-pressed="false"><span class="halka">{ortak.ikon("ses")}</span>'
            f'<span class="yazi">{e(M["ses_ac_vitrin"])}</span></button></div>'
            f'<div class="oz-yazi"><h3>{e(ad)}</h3><p>{e(acik)}</p></div></li>')


def kartlar(dil, sahneler=None, r='/'):
    renk = dict(V.OZELLIKLER)
    return ''.join(kart(dil, s, renk[s], r) for s in (sahneler or [s for s, _ in V.OZELLIKLER]))


def bant(dil, r='/'):
    """Ana sayfadaki bölüm: vitrinde olmayan özelliklerin kartları + bütün özellikler düğmesi."""
    e = html.escape
    U = V.METIN[dil]
    return f'''
  <section class="ozellikler" id="ozellikler">
    <div class="kap">
      <div class="bolum-basi orta belir">
        <span class="ust-baslik">{e(U["menu"])}</span>
        <h2>{e(U["bant_h2"])}</h2>
        <p>{e(U["bant_p"])}</p>
      </div>
      <ul class="oz-izgara">{kartlar(dil, V.YENI, r)}</ul>
      <p class="oz-hepsi"><a class="dugme ana" href="{V.hub_yol(dil)}">{e(U["hepsi"])}<span class="ok">{ortak.ikon("ok")}</span></a></p>
    </div>
  </section>
'''


def sayfa(dil):
    e = html.escape
    U = V.METIN[dil]
    yol = V.hub_yol(dil)
    adres = SITE + yol
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE + V.hub_yol(d)}">' for d in V.DILLER)
    alt += f'<link rel="alternate" hreflang="x-default" href="{SITE + V.hub_yol("en")}">'
    yon = ' dir="rtl"' if dil in RTL else ''
    ana = ortak.ana(dil)
    resim = f'{SITE}/video/{video_dili(dil, "sihirli")}/sihirli.jpg'
    ld = [
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': ortak.marka(dil), 'item': SITE + ana},
            {'@type': 'ListItem', 'position': 2, 'name': U['menu']}]},
        {'@context': 'https://schema.org', '@type': 'ItemList', 'name': U['h1'], 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'item': {
                '@type': 'VideoObject', 'name': U[s][0], 'description': U[s][1],
                'thumbnailUrl': f'{SITE}/video/{video_dili(dil, s)}/{s}.jpg',
                'contentUrl': f'{SITE}/video/{video_dili(dil, s)}/{s}.mp4', 'uploadDate': '2026-12-26',
                'inLanguage': HREFLANG.get(dil, dil)}}
            for i, (s, _) in enumerate(V.OZELLIKLER)]},
    ]
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in ld)
    import etkinlik as ETK  # alt bilgideki tür bağlantıları için
    turler = [(ETK.tur_metni(dil, t)[0], ETK.kok_yol(t, dil=dil)) for t in ETK.TURLER]
    return f"""<!doctype html>
<html lang="{HREFLANG.get(dil, dil)}"{yon} class="js-yok">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(U['h1'])} · {ortak.marka(dil)}</title>
<meta name="description" content="{e(U['aciklama'])}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{adres}">
{alt}
<link rel="icon" href="/simge.png">
<link rel="apple-touch-icon" href="/simge.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="{ortak.marka(dil)}"><meta property="og:title" content="{e(U['h1'])}"><meta property="og:description" content="{e(U['aciklama'])}"><meta property="og:url" content="{adres}"><meta property="og:image" content="{resim}"><meta property="og:locale" content="{HREFLANG.get(dil, dil).replace('-', '_')}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/stil.css">
{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body>
{ortak.ust_cubuk(dil, 'ozellik', lambda d: V.hub_yol(d))}
<main>
  <section class="oz-giris">
    <div class="kap">
      <nav class="yol" aria-label="breadcrumb"><a href="{ana}">{ortak.marka(dil)}</a><span aria-hidden="true">›</span><span aria-current="page">{e(U['menu'])}</span></nav>
      <div class="bolum-basi orta">
        <span class="ust-baslik">{e(U['menu'])}</span>
        <h1>{e(U['h1'])}</h1>
        <p>{e(U['giris'])}</p>
        <div class="magaza">{ortak.magaza_dugmeleri(dil)}</div>
      </div>
      <ul class="oz-izgara">{kartlar(dil)}</ul>
    </div>
  </section>
</main>
{ortak.alt_bilgi(dil, turler, lambda d: V.hub_yol(d))}
<script src="/site.js" defer></script>
</body>
</html>
"""


def main():
    for d in V.DILLER:
        hedef = KOK / V.hub_yol(d).strip('/') / 'index.html'
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_text(sayfa(d), encoding='utf-8')
        print(hedef.relative_to(KOK))


if __name__ == '__main__':
    main()
