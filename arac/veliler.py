#!/usr/bin/env python3
"""Veliler yazıları (/veliler/, yalnız Türkçe): ortak üst çubuk ve alt bilgiyi takar, /veliler/ dizinini yazar.

Çalıştır (depo kökünde): python3 arac/veliler.py
Yazıların gövdesi elle yazılır (veliler/<yazı>/index.html). Yeni yazı eklerken var olan bir yazıyı kopyalayın,
gövdeyi değiştirin ve bu aracı çalıştırın: üst çubuk, yol izi, uygulama kartı ve alt bilgi kendiliğinden yenilenir,
yazı /veliler/ dizinine eklenir. İşaretler (<!-- ortak-ust --> ... <!-- /ortak-ust --> gibi) arasını elle düzenlemeyin.
"""
import html
import json
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / 'arac'))
import ortak  # noqa: E402
import etkinlik as ETK  # noqa: E402

SITE = 'https://ressamim.com'
KLASOR = KOK / 'veliler'
# Eski sayfalardaki satır içi stilin bütün yazılarda ortak satırları: artık /veliler/yazi.css'te.
ORTAK_STIL = re.compile(r'^\s*(:root|\* \{|body \{|main \{|h1 \{|h2 \{|p, li \{|a \{|\.ust a|\.dugme \{|\.not \{|img \{|ol, ul \{|hr \{)')

YAZI_CSS = """/* Veliler yazıları (arac/veliler.py). Renkler, yazı tipleri, üst çubuk ve alt bilgi /stil.css'ten gelir. */
.yazi { max-width: 760px; padding: 26px 0 24px; }
.yazi h1 { font-size: clamp(2rem, 4.4vw, 2.75rem); margin: 6px 0 16px; }
.yazi h2 { font-size: clamp(1.3rem, 2.4vw, 1.6rem); margin: 44px 0 12px; }
.yazi h3 { font-size: 1.15rem; margin: 26px 0 8px; }
.yazi p, .yazi li { font-size: 1.07rem; line-height: 1.75; margin: 0 0 12px; }
.yazi ol, .yazi ul { padding-inline-start: 24px; }
.yazi img { max-width: 100%; height: auto; border: 1px solid var(--cizgi); border-radius: 14px; margin: 18px 0 0; box-shadow: var(--golge-1); }
.yazi figure.kapak, .yazi figure.gorsel { margin: 22px 0 26px; }
.yazi figure.kapak img, .yazi figure.gorsel img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; margin: 0; background: #F3EDE2; }
.yazi figure.kapak { margin-top: 8px; }
.yazi .dugme { background: var(--grafit); color: #fff; padding: 13px 22px; margin: 8px 0 4px; }
.yazi .not { color: var(--soluk); font-size: .95rem; }
.yazi table { font-size: 1rem; }
.yazi hr { border: 0; border-top: 1px solid var(--cizgi); margin: 40px 0 20px; }
.yol { display: flex; flex-wrap: wrap; gap: 4px 8px; font-size: .9rem; font-weight: 600; color: var(--soluk); margin-bottom: 10px; }
.yol a { color: var(--soluk); text-decoration: none; }
.yol a:hover { color: var(--sulu-koyu); text-decoration: underline; }
.yazi-son { margin-top: 48px; display: grid; gap: 16px; }
.yazi-son .uyg { display: flex; gap: 18px; align-items: center; background: var(--grafit); color: #D9D6CF; border-radius: 24px; padding: 24px 26px; box-shadow: var(--golge-2); }
.yazi-son .uyg img { width: 72px; height: 72px; border-radius: 22%; flex: none; margin: 0; border: 0; box-shadow: 0 8px 24px rgba(0, 0, 0, .35); }
.yazi-son .uyg p { margin: 0 0 12px; font-size: 1rem; }
.yazi-son .uyg b { color: #fff; font-family: var(--baslik); font-size: 1.2rem; display: block; }
.yazi-son .etk { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 12px; background: var(--kart); border: 1px solid var(--cizgi); border-radius: 20px; padding: 18px 22px; }
.yazi-son .etk p { margin: 0; font-weight: 700; color: var(--grafit); }
.yazi-son .etk a { font-weight: 800; text-decoration: none; }
.dizin { max-width: 1120px; }
.dizin .giris-metni { margin-bottom: 30px; }
.dizin ul.liste { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
.dizin .liste a { display: block; height: 100%; text-decoration: none; background: var(--kart); border: 1px solid var(--cizgi); border-radius: 20px; padding: 0 0 20px; overflow: hidden; box-shadow: var(--golge-1); transition: transform .18s, box-shadow .18s; }
.dizin .liste a:hover { transform: translateY(-3px); box-shadow: var(--golge-2); }
.dizin .liste img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; margin: 0 0 16px; border: 0; border-radius: 0; box-shadow: none; background: #F3EDE2; }
.dizin .liste b, .dizin .liste span { margin-inline: 22px; }
.dizin .liste b { display: block; font: 800 1.12rem/1.3 var(--baslik); color: var(--grafit); margin-bottom: 6px; }
.dizin .liste span { display: block; color: var(--soluk); font-size: .95rem; line-height: 1.5; }
.dizin h2 { margin: 44px 0 16px; }
@media (max-width: 560px) { .yazi-son .uyg { flex-direction: column; align-items: flex-start; } }
"""


def bilgi(metin):
    t = re.search(r'<title>(.*?)</title>', metin, re.S).group(1)
    t = html.unescape(t).replace(' · Ressamım', '').strip()
    d = re.search(r'<meta name="description" content="([^"]*)"', metin)
    return t, html.unescape(d.group(1)) if d else ''


def ust(baslik=None):
    yol = '<nav class="yol" aria-label="breadcrumb"><a href="/">Ressamım</a><span aria-hidden="true">›</span>'
    yol += (f'<a href="/veliler/">Veliler için</a><span aria-hidden="true">›</span><span aria-current="page">'
            f'{html.escape(baslik)}</span></nav>') if baslik else '<span aria-current="page">Veliler için</span></nav>'
    return f'<!-- ortak-ust -->\n{ortak.ust_cubuk("tr", "veliler")}\n<main class="yazi kap">\n{yol}\n<!-- /ortak-ust -->'


def son():
    U = ETK.ui('tr')
    turler = [(ETK.tur_metni('tr', t)[0], ETK.kok_yol(t)) for t in ETK.TURLER]
    toplam = sum(len(t['ogeler']) for t in ETK.TURLER)
    return f'''<!-- ortak-son -->
<div class="yazi-son">
<aside class="uyg"><img src="/simge.png" alt="Ressamım uygulama simgesi" width="72" height="72" loading="lazy"><div><p><b>Ressamım: adım adım resim dersleri</b>4–12 yaş için sesli öğretmen, reklamsız, kişisel veri toplamaz.</p>{ortak.magaza_dugmeleri("tr")}</div></aside>
<aside class="etk"><p>{toplam} ücretsiz boyama sayfası ve etkinlik: yazdır, boya.</p><a href="/boyama-sayfalari/">{html.escape(U["hepsi"])} →</a></aside>
</div>
</main>
{ortak.alt_bilgi("tr", turler)}
<script src="/site.js" defer></script>
<!-- /ortak-son -->'''


def duz(parca):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', parca))).strip()


def sorular(s):
    """Soru biçimindeki h2/h3 başlıkları ve hemen altındaki ilk paragraf ya da liste (sayfada görünen metin)."""
    govde = s.split('<!-- /ortak-ust -->', 1)[-1].split('<!-- ortak-son -->', 1)[0]
    cift = []
    for m in re.finditer(r'<h([23])[^>]*>(.*?)</h\1>(.*?)(?=<h[23][^>]*>|$)', govde, re.S):
        soru = duz(m.group(2))
        if not soru.endswith('?'):
            continue
        ilk = re.search(r'<(p|ul|ol)[^>]*>(.*?)</\1>', m.group(3), re.S)
        if not ilk:
            continue
        if ilk.group(1) == 'p':
            cevap = duz(ilk.group(2))
        else:
            cevap = ' '.join(duz(li) for li in re.findall(r'<li[^>]*>(.*?)</li>', ilk.group(2), re.S))
        if len(cevap) > 40:
            cift.append((soru, cevap[:900]))
    return cift


def kapak_var(slug):
    return (KLASOR / slug / 'kapak.webp').exists()


def kapak_resmi(slug, s):
    """Yazının kapak resmi (veliler/<slug>/kapak.webp) varsa tam adresi ve gövdedeki alt metni."""
    if not kapak_var(slug):
        return None, None
    m = re.search(r'<figure class="kapak"><img [^>]*alt="([^"]*)"', s)
    return f'{SITE}/veliler/{slug}/kapak.webp', (html.unescape(m.group(1)) if m else '')


def ld_blok(slug, s, baslik):
    url = f'{SITE}/veliler/{slug}/'
    _, aciklama = bilgi(s)
    resim, resim_alt = kapak_resmi(slug, s)
    parcalar = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Ressamım', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Veliler için', 'item': SITE + '/veliler/'},
        {'@type': 'ListItem', 'position': 3, 'name': baslik, 'item': url}]}]
    disari = re.sub(r'<!-- ortak-ld -->.*?<!-- /ortak-ld -->', '', s, flags=re.S)
    if '"@type":"Article"' not in disari.replace(' ', ''):
        parcalar.append({'@context': 'https://schema.org', '@type': 'Article', 'headline': baslik,
                         'description': aciklama, 'inLanguage': 'tr',
                         'author': {'@type': 'Organization', 'name': 'Ressamım', 'url': SITE + '/'},
                         'publisher': {'@type': 'Organization', 'name': 'Ressamım', 'logo': SITE + '/simge.png'},
                         'mainEntityOfPage': url, **({'image': resim} if resim else {})})
    sss = sorular(s)
    if len(sss) >= 2 and 'FAQPage' not in disari:
        parcalar.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in sss]})
    meta = ''
    if resim and 'og:image' not in disari:
        # Paylaşım önizlemesi (WhatsApp, Facebook, X) için kapak resmi
        meta = (f'<meta property="og:image" content="{resim}"><meta property="og:image:width" content="1200">'
                f'<meta property="og:image:height" content="675"><meta property="og:image:alt" content="{html.escape(resim_alt)}">'
                f'<meta name="twitter:card" content="summary_large_image">\n')
    import veliler_dil
    meta += veliler_dil.hreflang_tr(slug)
    return '<!-- ortak-ld -->\n' + meta + '\n'.join(
        f'<script type="application/ld+json">{json.dumps(p, ensure_ascii=False)}</script>' for p in parcalar
    ) + '\n<!-- /ortak-ld -->'


def makale_resmi(s, resim):
    """Elle yazılmış Article verisine (ortak-ld dışında) kapak resmini ekler; zaten varsa dokunmaz."""
    if not resim:
        return s
    def degistir(m):
        try:
            veri = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        if veri.get('@type') != 'Article' or veri.get('image') == resim:
            return m.group(0)
        veri['image'] = resim
        return f'<script type="application/ld+json">{json.dumps(veri, ensure_ascii=False, separators=(",", ":"))}</script>'
    bas, ayrac, kalan = s.partition('<!-- ortak-ld -->')
    bas = re.sub(r'<script type="application/ld\+json">(.*?)</script>', degistir, bas, flags=re.S)
    return bas + ayrac + kalan


def llms(yazilar):
    """/llms.txt: yapay zekâ asistanlarının siteyi tek dosyadan tanıması için kısa özet ve bağlantılar."""
    satirlar = ['# Ressamım', '',
                '> Ressamım, 4–12 yaş çocuklar için adım adım resim dersleri veren bir iOS ve Android uygulamasıdır: sesli öğretmen, '
                'reklamsız, kişisel veri toplamaz. Bu site veliler için ücretsiz rehberler ve yazdırılabilir boyama sayfaları sunar.',
                '', f'- Uygulama (App Store): https://apps.apple.com/app/id6835733111',
                f'- Uygulama (Google Play): {ortak.PLAY_STORE}',
                f'- Ana sayfa: {SITE}/', f'- Ücretsiz boyama sayfaları ve etkinlikler: {SITE}/boyama-sayfalari/',
                '', '## Veliler için rehberler (Türkçe)', '']
    satirlar += [f'- [{t}]({SITE}/veliler/{slug}/): {d}' for slug, t, d in yazilar]
    satirlar += ['', '## Diğer diller', '']
    satirlar += [f'- {SITE}/{k}/' for k in ('en', 'es', 'fr', 'pt', 'ru', 'ar', 'zh', 'hi', 'bn', 'ur')]
    return '\n'.join(satirlar) + '\n'


def yazi_duzenle(dosya):
    s = dosya.read_text(encoding='utf-8')
    t, _ = bilgi(s)
    # 1) stil: ortak satırlar dışarı, sayfaya özgü satırlar kalır
    if '/veliler/yazi.css' not in s:
        st = re.search(r'<style>(.*?)</style>\n?', s, re.S)
        kalan = '\n'.join(l for l in st.group(1).split('\n') if l.strip() and not ORTAK_STIL.match(l))
        yeni = '<link rel="stylesheet" href="/stil.css">\n<link rel="stylesheet" href="/veliler/yazi.css">\n'
        if kalan:
            yeni += f'<style>\n{kalan}\n</style>\n'
        s = s[:st.start()] + yeni + s[st.end():]
    # 2) üst
    if '<!-- ortak-ust -->' in s:
        s = re.sub(r'<!-- ortak-ust -->.*?<!-- /ortak-ust -->', lambda _: ust(t), s, flags=re.S)
    else:
        s = re.sub(r'<body>\s*<main>\s*<p class="ust"><a href="/">Ressamım</a></p>', lambda _: '<body>\n' + ust(t), s, count=1)
    # 3) son: eski tek satırlık alt not kalkar
    if '<!-- ortak-son -->' in s:
        s = re.sub(r'<!-- ortak-son -->.*?<!-- /ortak-son -->', lambda _: son(), s, flags=re.S)
    else:
        s = re.sub(r'<hr>\s*<p class="not">Ressamım, 4–12 yaş.*?</p>\s*</main>', lambda _: son(), s, count=1, flags=re.S)
    # 4) yapılandırılmış veri (Article + BreadcrumbList + varsa soru başlıklarından FAQPage): yapay zekâ
    #    asistanları ve arama motorları sayfayı bununla özetler. Yalnız sayfada görünen metinden üretilir.
    s = makale_resmi(s, kapak_resmi(dosya.parent.name, s)[0])
    blok = ld_blok(dosya.parent.name, s, t)
    if '<!-- ortak-ld -->' in s:
        s = re.sub(r'<!-- ortak-ld -->.*?<!-- /ortak-ld -->', lambda _: blok, s, flags=re.S)
    else:
        s = s.replace('</head>', blok + '\n</head>', 1)
    if '<!-- ortak-ust -->' not in s or '<!-- ortak-son -->' not in s:
        raise SystemExit(f'{dosya}: üst ya da son bölüm bulunamadı (biçim değişmiş olabilir)')
    dosya.write_text(s, encoding='utf-8')
    return t


def dizin(yazilar):
    baslik = 'Veliler için: çocuk çizimi rehberi'
    aciklama = ('Çocuğunuzun çizimine ne demeli, yaşa göre çizim, evde çizim oyunları ve yazdırılabilir planlar: '
                'Ressamım’ın veliler için hazırladığı bütün yazılar.')
    gruplar = [('Yaşa göre çizim', lambda y: 'yas' in y), ('Yazdırılabilir planlar ve oyunlar', lambda y: 'yazdirilabilir' in y or '7-gunde' in y),
               ('Evde ve yolda çizim', lambda y: True)]
    kalan = list(yazilar)
    bolumler = ''
    for ad, kosul in gruplar:
        secilen = [y for y in kalan if kosul(y[0])]
        kalan = [y for y in kalan if y not in secilen]
        if secilen:
            bolumler += f'<h2>{ad}</h2>\n<ul class="liste">' + ''.join(
                f'<li><a href="/veliler/{slug}/">'
                + (f'<img src="/veliler/{slug}/kapak-kucuk.webp" alt="" width="480" height="270" loading="lazy" decoding="async">'
                   if (KLASOR / slug / 'kapak-kucuk.webp').exists() else '')
                + f'<b>{html.escape(t)}</b><span>{html.escape(d)}</span></a></li>'
                for slug, t, d in secilen) + '</ul>\n'
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': baslik, 'description': aciklama,
          'url': SITE + '/veliler/', 'inLanguage': 'tr',
          'hasPart': [{'@type': 'Article', 'headline': t, 'url': f'{SITE}/veliler/{slug}/'} for slug, t, _ in yazilar]}
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{baslik} · Ressamım</title>
<meta name="description" content="{html.escape(aciklama)}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{SITE}/veliler/">
<link rel="icon" href="/simge.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="Ressamım"><meta property="og:title" content="{baslik}"><meta property="og:description" content="{html.escape(aciklama)}"><meta property="og:url" content="{SITE}/veliler/">
<link rel="stylesheet" href="/stil.css">
<link rel="stylesheet" href="/veliler/yazi.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body>
{ust().replace('<main class="yazi kap">', '<main class="yazi dizin kap">')}
<h1>{baslik}</h1>
<p class="giris-metni">Çocuğunuz çizerken yanında olmanın kolay yolları: ne demeli, hangi yaşta ne beklenir, evde ve yolda neler çizilir. Kısa, uygulanabilir yazılar.</p>
{bolumler}{son()}
</body>
</html>
'''


def main():
    import tasinan
    yazilar = []
    for d in sorted(p for p in KLASOR.iterdir() if (p / 'index.html').exists() and p.name not in tasinan.TASINAN):
        t = yazi_duzenle(d / 'index.html')
        yazilar.append((d.name, t, bilgi((d / 'index.html').read_text(encoding='utf-8'))[1]))
    (KLASOR / 'yazi.css').write_text(YAZI_CSS, encoding='utf-8')
    (KLASOR / 'index.html').write_text(dizin(yazilar), encoding='utf-8')
    (KOK / 'llms.txt').write_text(llms(yazilar), encoding='utf-8')
    print(f'{len(yazilar)} yazı düzenlendi, /veliler/ dizini yazıldı')
    import veliler_dil
    veliler_dil.main()
    import site_haritasi
    site_haritasi.main()


if __name__ == '__main__':
    main()
