#!/usr/bin/env python3
"""ressamim.com sayfalarını üretir: arac/metin/<dil>.json → index.html (tr) ve <dil>/index.html.

Çalıştır (depo kökünde): python3 arac/uret.py
Metni değiştirmek için ilgili JSON'u düzenleyip yeniden çalıştırın; HTML'i elle düzenlemeyin.
Videolar: video/<dil>/{ders,atolye,oyun,dergi}.mp4, girişte dönen ders-*.mp4 ve vitrindeki ders-ara.mp4 (+ .jpg kapak).
Bir dilin videosu yoksa İngilizcesi (o da yoksa Türkçesi) kullanılır. Ders adları: arac/ders_adlari.json.
Gizlilik sayfası (gizlilik/) bu araçla üretilmez ve adresi değişmemelidir.
"""
import html
import json
import sys
import pathlib

KOK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / 'arac'))
import etkinlik_dil as ED  # noqa: E402
import tanitim_veri as TV  # noqa: E402
SITE = 'https://ressamim.com'
APP_STORE = 'https://apps.apple.com/app/id6835733111'
# İndirim kampanyası (App Store teklif kodu, App Store Connect'te tanımlı: yıllık üyelik ilk yıl %50, 500 kullanım).
# Android'de kod yok: Play'de yıllık plana yeni abone teklifi deneme-7-gun-ilk-yil-yari (7 gün ücretsiz + ilk yıl %50) kendiliğinden uygulanır.
# Kod bitince ya da kampanya kapanınca KAMPANYA_KODU = '' yapıp yeniden üretin; şerit kalkar.
KAMPANYA_KODU = 'RESSAM50'
# Üyelik fiyatları (App Store Connect'ten, 30 Aralık 2026 kararı; App Store'da 2 Ocak 2027'den geçerli). Fiyat ülkeye göre değişir:
# Türkçe sayfa Türkiye fiyatını, diğer diller ABD fiyatını gösterir (metin fiyat_not bunu söyler).
# App Store Connect'te fiyat değişirse burayı güncelleyip yeniden üretin.
GECIS = (2027, 1, 2)  # yeni fiyatların sitede başladığı gün (yerel saat)
FIYAT = {'tr': ('₺79,90', '₺699,90'), '*': ('$4.99', '$29.90')}
# Ziyaretçinin ülkesine göre fiyat: arac/fiyatlar.json (ülke → [aylık, yıllık], App Store'un kendi yazımıyla;
# AB ülkeleri yok çünkü uygulama orada satışta değil) ve arac/saat_dilimi.json (saat dilimi → ülke).
# uret.py bunlardan /fiyat.js yazar; tarayıcı saat diliminden (yoksa dil bölgesinden) ülkeyi bulup fiyatı değiştirir.
# Uygulamadaki sıra (ilk ikisi ana diller).
DILLER = ['tr', 'en', 'zh', 'hi', 'es', 'ar', 'bn', 'fr', 'ru', 'pt', 'ur']
HTML_DIL = {'zh': 'zh-Hans'}

IKON = {
    'ders': '<path d="M3 21l3.8-1 11-11a2.1 2.1 0 0 0-3-3l-11 11L3 21z"/><path d="M13.5 6.5l3 3"/>',
    'atolye': '<path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.8-.9 1.8-1.9 0-.5-.2-.9-.5-1.3-.3-.3-.5-.8-.5-1.3 0-1 .8-1.8 1.8-1.8H17a4 4 0 0 0 4-4C21 6.6 17 3 12 3z"/><circle cx="7.5" cy="11.5" r="1.2"/><circle cx="10.5" cy="7.5" r="1.2"/><circle cx="15" cy="8" r="1.2"/>',
    'oyun': '<circle cx="9" cy="10" r="5"/><circle cx="15" cy="10" r="5"/><circle cx="12" cy="15" r="5"/>',
    'dergi': '<path d="M3 5.5C5 4.5 8 4.3 12 6c4-1.7 7-1.5 9-.5V19c-2-1-5-1.2-9 .5-4-1.7-7-1.5-9-.5V5.5z"/><path d="M12 6v13.5"/>',
    'reklam': '<circle cx="12" cy="12" r="9"/><path d="M5.6 5.6l12.8 12.8"/>',
    'kilit': '<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>',
    'saat': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'grafik': '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    'aile': '<circle cx="8" cy="7" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2.5 20c.5-4 2.8-6 5.5-6s5 2 5.5 6M13.5 20c.4-3 1.8-4.6 3.5-4.6S20.1 17 20.5 20"/>',
    'kamera': '<path d="M4 8h3l2-2.5h6L17 8h3a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.5"/>',
    'ses': '<path d="M4 9.5v5h3.5L12 19V5L7.5 9.5H4z" fill="currentColor" stroke="none"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
    'dunya': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>',
    'ok': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'tik': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.6 2.6L16 9.7"/>',
    'elma': '<path d="M16.4 12.6c0-2 1.6-3 1.7-3.1-1-1.4-2.4-1.6-2.9-1.6-1.2-.1-2.4.7-3 .7-.6 0-1.6-.7-2.6-.7A3.9 3.9 0 0 0 6.3 10c-1.4 2.4-.4 6 1 8 .7 1 1.5 2 2.5 2s1.4-.6 2.6-.6 1.5.6 2.6.6 1.7-1 2.4-2c.8-1.1 1.1-2.2 1.1-2.3 0 0-2.1-.8-2.1-3.1zM14.5 6.4c.5-.7.9-1.6.8-2.5-.8 0-1.8.5-2.3 1.2-.5.6-1 1.5-.8 2.4.9.1 1.8-.4 2.3-1.1z" fill="currentColor" stroke="none"/>',
    'kalem': '<path d="M4 20l1.2-4.6L15.6 5a2.1 2.1 0 0 1 3 3L8.2 18.4 4 20z"/><path d="M13.8 6.8l3 3"/>',
    'parilti': '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9L12 3z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8L19 15z"/>',
    'balon': '<path d="M4 5h16a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1h-9l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/><path d="M7.5 9.5h9M7.5 12.5h6"/>',
    'sonsuz': '<path d="M12 12c-2-2.7-3.6-4-5.5-4a4 4 0 0 0 0 8c1.9 0 3.5-1.3 5.5-4zm0 0c2 2.7 3.6 4 5.5 4a4 4 0 0 0 0-8c-1.9 0-3.5 1.3-5.5 4z"/>',
    'kart': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M7 15l3-3.5 2.5 2.5L17 9"/>',
    'goz': '<path d="M2.5 12s3.5-6.5 9.5-6.5S21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
    'zil': '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15l1.5-2z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>',
    'indir': '<path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/>',
    'yol': '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6.5a3.5 3.5 0 0 0 0-7h-5a3.5 3.5 0 0 1 0-7H16"/>',
    'balik': '<path d="M3 12c3-4.5 7-6 11-6 3 0 5.5 2.5 7 6-1.5 3.5-4 6-7 6-4 0-8-1.5-11-6z"/><path d="M3 12l-1-3.5M3 12l-1 3.5"/><circle cx="16" cy="11" r="1"/>',
    'takvim': '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="M9 15l2 2 4-4"/>',
    'makas': '<circle cx="6" cy="6.5" r="2.5"/><circle cx="6" cy="17.5" r="2.5"/><path d="M8 8l12 9M8 16l12-9"/>',
    'yedek': '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M12 7v7M9 11l3 3 3-3M10 18.5h4"/>',
    'play': '<path d="M5 3.8l11.2 8.2L5 20.2V3.8z" fill="currentColor" stroke="none"/><path d="M5 3.8l9.2 9.5M5 20.2l9.2-6.9" stroke="#fff" stroke-width="1"/>',
}


def ikon(ad: str) -> str:
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{IKON[ad]}</svg>')


def yol(dil: str) -> str:
    return '' if dil == 'tr' else '../'


def adres(dil: str) -> str:
    return f'{SITE}/' if dil == 'tr' else f'{SITE}/{dil}/'


def video(dil: str, sahne: str) -> str:
    for d in (dil, 'en', 'tr'):
        if (KOK / 'video' / d / f'{sahne}.mp4').exists():
            return d
    raise FileNotFoundError(f'video/{dil}/{sahne}.mp4')


# Vitrin (Ücretsiz neler var?) sekmelerinin videoları, sekme adından farklıysa.
VITRIN_VIDEO = {'ders': 'ders-ara'}

# Girişteki telefonda sırayla dönen ders videoları: (sahne, uygulamadaki ders adı anahtarı).
HERO_DERSLER = [('ders', 'd_gunes'), ('ders-balonlar', 'd_ana'), ('ders-gokkusagi', 'd_firca'),
                ('ders-elma', 'd_elma'), ('ders-kedi', 'd_kedi')]
DERS_ADLARI = json.loads((KOK / 'arac' / 'ders_adlari.json').read_text(encoding='utf-8'))


def sayfa(dil: str, m: dict, adlar: dict) -> str:
    import ortak
    e = html.escape
    r = yol(dil)
    hd = HTML_DIL.get(dil, dil)
    # Ebeveyn bölümünün altında veliler yazılarına tek bağlantı (yalnız Türkçe; yazılar Türkçe).
    plan = ('\n      <p class="bolum-alt"><a href="/veliler/">Veliler için yazılar ve yazdırılabilir planlar'
            f'<span class="ok">{ikon("ok")}</span></a></p>') if dil == 'tr' else ''
    fiyat = FIYAT.get(dil, FIYAT["*"])
    kampanya = (f'<aside class="kampanya"><div class="kap"><p>{e(m["kampanya_metin"])} '
                f'<span class="kod">{e(m["kampanya_kod"])}: <b>{KAMPANYA_KODU}</b></span></p>'
                f'<a class="dugme ana" href="https://apps.apple.com/redeem?ctx=offercodes&amp;id=6835733111&amp;code={KAMPANYA_KODU}">'
                f'{e(m["kampanya_dugme"])}</a>'
                f'<p class="android">{e(m["kampanya_android"])}</p>'
                f'<a class="dugme" href="https://play.google.com/store/apps/details?id=app.cizimogretmenim.app">'
                f'{e(m["kampanya_play"])}</a></div></aside>\n') if KAMPANYA_KODU else ''
    # Ana sayfa uygulama tanıtımı: ücretsiz etkinlikler menüde (her sayfada en önde) ve sayfanın sonunda tek bant.
    import etkinlik as ETK
    import ortak
    bkok = ETK.kok_yol(dil=dil)
    btoplam = sum(len(t['ogeler']) for t in ETK.TURLER)
    turler = [(ETK.tur_metni(dil, t)[0], ETK.kok_yol(t, dil=dil)) for t in ETK.TURLER]
    ETK_ONE = ['hayvan-boyama', 'mandala-boyama', 'dinozor-boyama', 'noktalari-birlestir', 'labirent', 'sayilarla-boyama']
    tmap = {t['slug']: t for t in ETK.TURLER}
    cipler = ''.join(f'<a href="{ETK.kok_yol(tmap[s], dil=dil)}">{e(ETK.tur_metni(dil, tmap[s])[0])}</a>' for s in ETK_ONE)
    yelpaze = ''.join(
        f'<img src="{ETK.dosya_yolu(tmap[s], tmap[s]["ogeler"][i], "-kucuk.jpg")}" width="397" height="561" alt="" loading="lazy">'
        for s, i in [('labirent', 2), ('hayvan-boyama', 0), ('mandala-boyama', 1)])
    etk_bant = f'''
  <section class="etk-bant" id="etkinlikler">
    <div class="kap">
      <div class="kart belir">
        <div class="metin">
          <span class="ust-baslik">{e(m["etk_ust"])}</span>
          <h2>{e(m["etk_h2"])}</h2>
          <p>{e(m["etk_p"].format(n=btoplam))}</p>
          <div class="cipler">{cipler}</div>
          <a class="dugme ana" href="{bkok}">{e(m["etk_dugme"])}<span class="ok">{ikon("ok")}</span></a>
        </div>
        <a class="yelpaze" href="{bkok}" aria-hidden="true" tabindex="-1">{yelpaze}</a>
      </div>
    </div>
  </section>
'''
    alternatifler = '\n'.join(f'<link rel="alternate" hreflang="{HTML_DIL.get(d, d)}" href="{adres(d)}">' for d in DILLER)

    def vid(sahne, kimlik, gizli=False, oto=True):
        v = video(dil, sahne)
        return (f'<video id="{kimlik}"{" data-oto" if oto else ""} loop muted playsinline preload="{"none" if gizli else "metadata"}"'
                f'{" hidden" if gizli else ""} poster="{r}video/{v}/{sahne}.jpg" aria-label="{e(m["video_" + sahne.replace("-", "_")])}">'
                f'<source src="{r}video/{v}/{sahne}.mp4" type="video/mp4"></video>')

    renk = {'ders': 'var(--sulu)', 'atolye': 'var(--gul)', 'oyun': 'var(--okr)', 'dergi': 'var(--sogut)'}
    sekmeler = []
    for i, s in enumerate(['ders', 'atolye', 'oyun', 'dergi']):
        lis = ''.join(f'<li>{x}</li>' for x in m[f'{s}_li'])
        sekmeler.append(f'''        <div class="sekme-kutu{" secili" if i == 0 else ""}" style="--r: {renk[s]}">
          <button class="sekme" type="button" role="tab" id="s-{s}" aria-controls="v-{s}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">
            <span class="simge">{ikon(s)}</span>
            <span class="ad">{e(m[s + "_h"])} <small>{e(m["ucretsiz_etiket"])}</small></span>
            <span class="ozet">{e(m[s + "_ozet"])}</span>
          </button>
          <div class="ayrinti"><ul>{lis}</ul><p class="kilit">{ikon("kilit")}<span>{e(m[s + "_kilit"])}</span></p></div>
        </div>''')
    sekmeler = '\n'.join(sekmeler)
    # Vitrinde her sekmenin kendi videosu; ders sekmesi girişte dönen 5 dersten farklı bir dersi gösterir.
    eb_film = ''
    if TV.SURUM_12_YAYINDA:
        fb, fa = TV.EB_FILM[dil]
        eb_film = f'''
      <div class="eb-film belir">
        <div class="telefon kucuk">
          <video id="v-ebeveyn" data-oto loop muted playsinline preload="metadata" poster="{r}video/{video(dil, 'ebeveyn-film')}/ebeveyn-film.jpg" aria-label="{e(fb)}"><source src="{r}video/{video(dil, 'ebeveyn-film')}/ebeveyn-film.mp4" type="video/mp4"></video>
        </div>
        <div class="eb-film-yazi">
          <h3>{e(fb)}</h3>
          <p>{e(fa)}</p>
          <button class="ses" type="button" data-ses="v-ebeveyn" data-acik="{e(m["ses_ac"])}" data-kapali="{e(m["ses_kapat"])}" aria-pressed="false"><span class="halka">{ikon("ses")}</span><span class="yazi">{e(m["ses_ac"])}</span></button>
        </div>
      </div>'''
    vitrin_videolar = '\n          '.join(vid(VITRIN_VIDEO.get(s, s), f'v-{s}', gizli=(s != 'ders')) for s in ['ders', 'atolye', 'oyun', 'dergi'])

    v0 = video(dil, 'ders')
    hero_video = (f'<video id="v-hero" data-oto data-liste muted playsinline preload="metadata" poster="{r}video/{v0}/ders.jpg" '
                  f'aria-label="{e(m["video_ders"])}"><source src="{r}video/{v0}/ders.mp4" type="video/mp4"></video>')
    hero_noktalar = ''.join(
        f'<button type="button" class="nokta" data-src="{r}video/{video(dil, s)}/{s}.mp4" data-poster="{r}video/{video(dil, s)}/{s}.jpg" '
        f'data-ad="{e(DERS_ADLARI[a][dil])}" aria-label="{e(DERS_ADLARI[a][dil])}"{" aria-current=\"true\"" if i == 0 else ""}></button>'
        for i, (s, a) in enumerate(HERO_DERSLER))

    adimlar = '\n'.join(f'        <li style="--r: {c}"><h3>{e(m[f"adim{i}_h"])}</h3><p>{e(m[f"adim{i}_p"])}</p></li>'
                        for i, c in [(1, 'var(--sulu)'), (2, 'var(--okr)'), (3, 'var(--gul)')])
    T = TV.METIN[dil]
    one_cikan = '\n'.join(f'        <article class="belir" style="--r: {c}"><span class="simge a-{ik}">{ikon(ik)}</span><h3><span class="vurgu">{e(TV.metin(dil, kn, k)[0])}</span></h3><p>{e(TV.metin(dil, kn, k)[1])}</p></article>'
                           for k, ik, c, kn in TV.one_cikan())
    ebeveyn = '\n'.join(f'        <article class="belir" style="--r: {c}"><span class="simge a-{ik}">{ikon(ik)}</span><h3><span class="vurgu">{e(TV.metin(dil, kn, k)[0])}</span></h3><p>{e(TV.metin(dil, kn, k)[1])}</p></article>'
                         for k, ik, c, kn in TV.ebeveyn())
    S = TV.SAYILAR
    sss = '\n'.join(f'        <details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in m['sss'])
    import ozellik
    ozellik_bant = ozellik.bant(dil, r)
    app_store = ortak.magaza_dugmeleri(dil)
    magaza = f'<div class="magaza">{app_store}</div>'
    return f'''<!doctype html>
<html lang="{hd}" dir="{m["yon"]}" class="js-yok">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(m["baslik"])}</title>
<meta name="description" content="{e(m["aciklama"])}">
<meta name="theme-color" content="#FAF6EE">
<link rel="icon" href="{r}simge.png">
<link rel="apple-touch-icon" href="{r}simge.png">
<link rel="canonical" href="{adres(dil)}">
{alternatifler}
<link rel="alternate" hreflang="x-default" href="{adres("en")}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{ortak.marka(dil)}">
<meta property="og:title" content="{e(m["baslik"])}">
<meta property="og:description" content="{e(m["og_aciklama"])}">
<meta property="og:image" content="{SITE}/video/{video(dil, "ders")}/ders.jpg">
<meta property="og:url" content="{adres(dil)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{r}stil.css">
<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body>
{ortak.ust_cubuk(dil, serit=False)}
{kampanya}
<main>
  <section class="hero">
    <div class="kap">
      <div>
        <h1>{m["hero_h1"]}</h1>
        <p class="giris-metni">{e(m["hero_metin"])}</p>
        <ul class="rozetler">
          <li style="--r: var(--sulu)"><i></i>{e(m["rozet_yas"])}</li><li style="--r: var(--okr)"><i></i>{e(m["rozet_dil"])}</li><li style="--r: var(--gul)"><i></i>{e(m["rozet_reklam"])}</li><li style="--r: var(--sogut)"><i></i>{e(m["rozet_veri"])}</li>
        </ul>
        <div class="eylemler">
          <a class="dugme ana" href="#ucretsiz">{e(m["dugme_izle"])}<span class="ok">{ikon("ok")}</span></a>
          <a class="dugme ikinci" href="#nasil">{e(m["dugme_nasil"])}</a>
        </div>
        {magaza}
      </div>
      <div class="sahne">
        <i class="leke l1"></i><i class="leke l2"></i>
        <div class="telefon">{hero_video}</div>
        <div class="hero-liste">
          <p class="hero-ad" aria-live="polite">{e(DERS_ADLARI[HERO_DERSLER[0][1]][dil])}</p>
          <div class="noktalar">{hero_noktalar}</div>
        </div>
        <button class="ses" type="button" data-ses="v-hero" data-acik="{e(m["ses_ac"])}" data-kapali="{e(m["ses_kapat"])}" aria-pressed="false"><span class="halka">{ikon("ses")}</span><span class="yazi">{e(m["ses_ac"])}</span></button>
      </div>
    </div>
  </section>

  <div class="rakamlar">
    <ul class="kap">
      <li><b>4–12</b><span>{e(m["rakam_yas"])}</span></li><li><b>{S["dil"]}</b><span>{e(m["rakam_dil"])}</span></li><li><b>{S["ders"]}</b><span>{e(m["rakam_ders"])}</span></li><li><b>0</b><span>{e(m["rakam_reklam"])}</span></li>
    </ul>
  </div>

  <section class="one-cikan" id="one-cikan">
    <div class="kap">
      <div class="bolum-basi orta belir">
        <span class="ust-baslik">{e(T["oc_ust"])}</span>
        <h2>{e(T["oc_h2"])}</h2>
        <p>{e(T["oc_p"])}</p>
      </div>
      <div class="izgara dort">
{one_cikan}
      </div>
    </div>
  </section>

  <section id="nasil">
    <div class="kap">
      <div class="bolum-basi orta belir">
        <span class="ust-baslik">{e(m["nasil_ust"])}</span>
        <h2>{e(m["nasil_h2"])}</h2>
        <p>{e(m["nasil_metin"])}</p>
      </div>
      <ol class="adimlar belir">
{adimlar}
      </ol>
    </div>
  </section>

  <section class="ucretsiz" id="ucretsiz">
    <div class="kap">
      <div class="bolum-basi belir">
        <span class="ust-baslik">{e(m["ucretsiz_ust"])}</span>
        <h2>{e(m["ucretsiz_h2"])}</h2>
        <p>{e(m["ucretsiz_metin"])}</p>
      </div>
      <div class="vitrin">
        <div class="sekmeler" role="tablist" aria-label="{e(m["ucretsiz_h2"])}">
{sekmeler}
          <p class="not">{ikon("tik")}<span>{e(m["ucretsiz_not"])}</span></p>
        </div>
        <div class="sahne">
          <div class="telefon">
          {vitrin_videolar}
          </div>
          <button class="ses" type="button" data-ses="vitrin" data-acik="{e(m["ses_ac_vitrin"])}" data-kapali="{e(m["ses_kapat"])}" aria-pressed="false"><span class="halka">{ikon("ses")}</span><span class="yazi">{e(m["ses_ac_vitrin"])}</span></button>
        </div>
      </div>
    </div>
  </section>

{ozellik_bant}
  <section class="uyelik" id="uyelik">
    <div class="kap">
      <div class="kart belir">
        <div>
          <span class="ust-baslik">{e(m["uyelik_ust"])}</span>
          <h2>{e(m["uyelik_h2"])}</h2>
          <p>{e(m["uyelik_metin"])}</p>
          <div class="fiyatlar">
            <div class="fiyat"><span>{e(m["fiyat_aylik"])}</span><b><bdi data-fiyat="0">{fiyat[0]}</bdi></b><small>/ {e(m["fiyat_ay"])}</small></div>
            <div class="fiyat"><span>{e(m["fiyat_yillik"])}</span><b><bdi data-fiyat="1">{fiyat[1]}</bdi></b><small>/ {e(m["fiyat_yil"])}</small></div>
          </div>
          <p class="deneme">{ikon("tik")}<span>{e(m["fiyat_deneme"])}</span></p>
          <p class="kucuk">{e(m["fiyat_not"])} {e(m["uyelik_kucuk"])}</p>
          {app_store}
        </div>
        <ul>
          <li><b>{S["ders"]}</b><span>{e(m["uyelik_ders"])}</span></li>
          <li><b>{S["oyun"]}</b><span>{e(m["uyelik_oyun"])}</span></li>
          <li><b>{S["dergi"]}</b><span>{e(m["uyelik_dergi"])}</span></li>
          <li><b>{S["boyama"]}</b><span>{e(m["uyelik_boyama"])}</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section id="ebeveyn">
    <div class="kap">
      <div class="bolum-basi orta belir">
        <span class="ust-baslik">{e(m["ebeveyn_ust"])}</span>
        <h2>{e(m["ebeveyn_h2"])}</h2>
        <p>{e(T["eb_p"])}</p>
      </div>{eb_film}
      <div class="izgara">
{ebeveyn}
      </div>{plan}
    </div>
  </section>

  <section class="sss" id="sss">
    <div class="kap">
      <div class="bolum-basi">
        <span class="ust-baslik">{e(m["sss_ust"])}</span>
        <h2>{e(m["sss_h2"])}</h2>
        <p>{e(m["sss_metin"])} <a href="mailto:destek@ressamim.com">destek@ressamim.com</a></p>
      </div>
      <div>
{sss}
      </div>
    </div>
  </section>

{etk_bant}
  <section class="kapanis" id="destek">
    <div class="kap">
      <div class="kart belir">
        <img src="{r}gorsel/ogretmen.webp" alt="" width="200" height="200">
        <h2>{e(m["son_h2"])}</h2>
        <p>{e(m["son_metin"])}</p>
        <div class="eylemler">
          {app_store}
          <a class="dugme ikinci" href="mailto:destek@ressamim.com">{e(m["son_yaz"])}</a>
        </div>
      </div>
    </div>
  </section>
</main>

{ortak.alt_bilgi(dil, turler)}
<script src="{r}site.js" defer></script>
<script src="{r}fiyat.js" defer></script>
</body>
</html>
'''


def fiyat_js_yaz() -> None:
    f = json.loads((KOK / 'arac' / 'fiyatlar.json').read_text(encoding='utf-8'))
    tz = {k: v for k, v in json.loads((KOK / 'arac' / 'saat_dilimi.json').read_text(encoding='utf-8')).items() if v in f}
    j = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))  # noqa: E731
    # Geçiş: fiyatlar_eski.json varsa, GECIS tarihine (ziyaretçinin yerel saatiyle) kadar eski fiyatlar gösterilir.
    # App Store'da yeni fiyat 2 Ocak 2027'de başlıyor; o tarihten sonra fiyatlar_eski.json ve GECIS silinebilir.
    eski_yol = KOK / 'arac' / 'fiyatlar_eski.json'
    gecis = ''
    if eski_yol.exists():
        o = json.loads(eski_yol.read_text(encoding='utf-8'))
        gecis = (f'  var O = {j(o)};\n'
                 f'  if (new Date() < new Date({GECIS[0]}, {GECIS[1] - 1}, {GECIS[2]})) {{\n'
                 '    var o = (u && O[u]) || (document.documentElement.lang === \'tr\' ? O.tr : O.us);\n'
                 '    if (o) document.querySelectorAll(\'[data-fiyat]\').forEach(function (el) { el.textContent = o[+el.getAttribute(\'data-fiyat\')]; });\n'
                 '    return;\n  }\n')
    (KOK / 'fiyat.js').write_text(
        '// arac/uret.py üretir; elle düzenlemeyin. Fiyatı ziyaretçinin ülkesine göre gösterir.\n'
        f'(function () {{\n  var F = {j(f)};\n  var T = {j(tz)};\n'
        '  var u = null;\n'
        '  try { u = T[Intl.DateTimeFormat().resolvedOptions().timeZone]; } catch (e) {}\n'
        '  if (!u) { var b = /[-_]([A-Za-z]{2})\\b/.exec(navigator.language || \'\'); if (b && F[b[1].toLowerCase()]) u = b[1].toLowerCase(); }\n'
        + gecis +
        '  if (!u || !F[u]) return;\n'
        '  document.querySelectorAll(\'[data-fiyat]\').forEach(function (el) { el.textContent = F[u][+el.getAttribute(\'data-fiyat\')]; });\n'
        '})();\n', encoding='utf-8')


def main() -> None:
    metinler = {d: json.loads((KOK / 'arac' / 'metin' / f'{d}.json').read_text(encoding='utf-8'))
                for d in DILLER if (KOK / 'arac' / 'metin' / f'{d}.json').exists()}
    adlar = {d: metinler[d]['ad'] if d in metinler else d for d in DILLER}
    anahtarlar = set(metinler['tr'])
    for d, m in metinler.items():
        eksik = anahtarlar - set(m)
        if eksik:
            raise SystemExit(f'{d}.json eksik anahtarlar: {sorted(eksik)}')
        hedef = KOK / ('index.html' if d == 'tr' else f'{d}/index.html')
        hedef.parent.mkdir(exist_ok=True)
        hedef.write_text(sayfa(d, m, adlar), encoding='utf-8')
        print(hedef.relative_to(KOK))
    import ortak
    ortak.ikon_dosyasi_yaz()
    fiyat_js_yaz()
    import site_haritasi
    site_haritasi.main()


if __name__ == '__main__':
    main()
