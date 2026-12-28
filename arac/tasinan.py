#!/usr/bin/env python3
"""Ebeveynler bölümünden Hazır Şablonlar'a taşınan yazılar (Oguz, 19 Ara 2026: "ceviz boyama, dut boyama...
sayfalarını Ebeveynler sayfasına yerleştirmişsin"; boyama yazıları boyamaların yanında olmalı).

Her yazı 11 dilde ilgili boyama türünün altında durur:
  Türkçe   /boyama-sayfalari/<tür>/<tr-slug>/      (tür yoksa /boyama-sayfalari/<tr-slug>/)
  diğer    /<dil>/<etkinlik kökü>/<tür>/<SLUG>/    (SLUG: veliler_dil.SLUG'taki İngilizce parça)
Eski adresler (/veliler/<tr-slug>/, /<dil>/<veli kökü>/<SLUG>/) yeni adrese yönlendiren küçük sayfalardır
(anında meta refresh + canonical; site haritasına girmez). Görseller ve PDF'ler eski klasörlerinde kalır.

Kaynaklar (ELLE DÜZENLENİR):
  arac/ceviri/veliler/tr/<tr-slug>.html   Türkçe yazı (ilk satırlar <!-- baslik --> <!-- aciklama -->, sonra gövde)
  arac/ceviri/veliler/tr/<tr-slug>.head   Türkçe sayfanın <head>'ine giden sayfaya özel stil / yapılandırılmış veri (isteğe bağlı)
  arac/ceviri/veliler/<dil>/<tr-slug>.html çeviriler (veliler_dil.py ile aynı biçim)
Sayfaları etkinlik.py yazar (temizlikte silinmesinler diye); hızlı yenileme için: python3 arac/tasinan.py
Yeni taşınacak yazı: TASINAN'a ekle, Türkçe sayfayı kaynağa çevir (bkz. tasi_kaynak()).
"""
import html
import json
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK / 'arac'))

SITE = 'https://ressamim.com'
TUM_DILLER = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']
HREFLANG = {'zh': 'zh-Hans'}
RTL = {'ar', 'ur'}
KAYNAK = KOK / 'arac' / 'ceviri' / 'veliler'

# tr-slug → Hazır Şablonlar'daki türü (None: doğrudan /boyama-sayfalari/ altında)
TASINAN = {
    'ceviz-boyama': 'meyve-sebze-boyama',
    'dut-boyama': 'meyve-sebze-boyama',
    'ayva-boyama': 'meyve-sebze-boyama',
    'zeytin-boyama': 'meyve-sebze-boyama',
    'ceylan-boyama': 'hayvan-boyama',
    'mandala-boyama-10-yas': 'mandala-boyama',
    'yazdirilabilir-cizim-sayfalari': None,
    'yazdirilabilir-cizim-oyunlari': None,
}

UI = {  # (bölüm başlığı, kart düğmesi, çeviri notu)
    'tr': ('Rehber yazılar', 'Yazıyı oku', ''),
    'en': ('Guides', 'Read the guide', 'This article was translated from Turkish.'),
    'es': ('Guías', 'Leer la guía', 'Este artículo fue traducido del turco.'),
    'fr': ('Guides', 'Lire le guide', 'Cet article a été traduit du turc.'),
    'pt': ('Guias', 'Ler o guia', 'Este artigo foi traduzido do turco.'),
    'ru': ('Статьи', 'Читать', 'Статья переведена с турецкого.'),
    'zh': ('指南', '阅读指南', '本文译自土耳其语。'),
    'hi': ('गाइड', 'गाइड पढ़ें', 'यह लेख तुर्की से अनुवादित है।'),
    'bn': ('গাইড', 'গাইড পড়ুন', 'এই লেখাটি তুর্কি থেকে অনূদিত।'),
    'ar': ('أدلة', 'اقرأ الدليل', 'هذه المقالة مترجمة عن التركية.'),
    'ur': ('رہنما مضامین', 'مضمون پڑھیں', 'یہ مضمون ترکی سے ترجمہ کیا گیا ہے۔'),
}


def _ed():
    import etkinlik_dil as ED
    return ED


def yol(dil, tr_slug):
    """Yazının yeni adresi."""
    import veliler_dil as VD
    tur = TASINAN[tr_slug]
    if dil == 'tr':
        return f'/boyama-sayfalari/{tur + "/" if tur else ""}{tr_slug}/'
    ED = _ed()
    return f'/{dil}/{ED.UI[dil]["kok"]}/{ED.TUR_SLUG[tur] + "/" if tur else ""}{VD.SLUG[tr_slug]}/'


def eski_yol(dil, tr_slug):
    import veliler_dil as VD
    return f'/veliler/{tr_slug}/' if dil == 'tr' else f'/{dil}/{VD.KOK[dil]}/{VD.SLUG[tr_slug]}/'


def diller(tr_slug):
    return [d for d in TUM_DILLER if (KAYNAK / d / f'{tr_slug}.html').exists()]


def tur_icin(tur_slug):
    """Bir boyama türünün altındaki yazılar (tür sayfasında kart olarak listelenir)."""
    return [s for s, t in TASINAN.items() if t == tur_slug]


def oku(dil, tr_slug):
    import veliler_dil as VD
    if dil != 'tr':
        return VD.oku(dil, tr_slug)
    s = (KAYNAK / 'tr' / f'{tr_slug}.html').read_text(encoding='utf-8')
    b = re.search(r'<!-- baslik: (.*?) -->', s).group(1).strip()
    a = re.search(r'<!-- aciklama: (.*?) -->', s).group(1).strip()
    return b, a, re.sub(r'^\s*(<!--.*?-->\s*)+', '', s, flags=re.S)


def ek_head(tr_slug):
    f = KAYNAK / 'tr' / f'{tr_slug}.head'
    return f.read_text(encoding='utf-8') if f.exists() else ''


def stil(tr_slug):
    m = re.search(r'<style>.*?</style>\n?', ek_head(tr_slug), re.S)
    return (m.group(0).rstrip('\n') + '\n') if m else ''


def kucuk_resim(tr_slug):
    return f'/veliler/{tr_slug}/kapak-kucuk.webp' if (KOK / 'veliler' / tr_slug / 'kapak-kucuk.webp').exists() else None


def _tur_ad(dil, tur_slug):
    import etkinlik as E
    t = next(t for t in E.TURLER if t['slug'] == tur_slug)
    return E.tur_metni(dil, t)[0], E.kok_yol(t, dil=dil)


def sayfa(dil, tr_slug):
    import etkinlik as E
    import ortak
    import veliler
    import veliler_dil as VD
    e = html.escape
    baslik, aciklama, govde = oku(dil, tr_slug)
    if dil != 'tr':
        govde = VD.baglantilari_cevir(dil, govde, VD.ceviriler())
    adres = yol(dil, tr_slug)
    ds = diller(tr_slug)
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE}{yol(d, tr_slug)}">' for d in ds)
    if 'en' in ds:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{yol("en", tr_slug)}">'
    kapak = KOK / 'veliler' / tr_slug / 'kapak.webp'
    resim = f'{SITE}/veliler/{tr_slug}/kapak.webp' if kapak.exists() else None
    U = E.ui(dil)
    parcalar = [(ortak.marka(dil), ortak.ana(dil)), (U['kok_ad'], E.kok_yol(dil=dil))]
    if TASINAN[tr_slug]:
        parcalar.append(_tur_ad(dil, TASINAN[tr_slug]))
    parcalar.append((baslik, None))
    yi, yld = E.yol_izi(parcalar)
    ek = ek_head(tr_slug) if dil == 'tr' else stil(tr_slug)
    makale = {'@context': 'https://schema.org', '@type': 'Article', 'headline': baslik, 'description': aciklama,
              'inLanguage': HREFLANG.get(dil, dil), 'mainEntityOfPage': SITE + adres,
              'author': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': SITE + '/'},
              'publisher': {'@type': 'Organization', 'name': ortak.marka(dil), 'logo': SITE + '/simge.png'},
              **({'image': resim} if resim else {})}
    if dil != 'tr':
        makale['translationOfWork'] = {'@type': 'Article', 'url': SITE + yol('tr', tr_slug), 'inLanguage': 'tr'}
    ld = [yld, makale]
    sss = veliler.sorular('<!-- /ortak-ust -->' + govde)
    if len(sss) >= 2 and 'FAQPage' not in ek:
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in sss]})
    og = (f'<meta property="og:image" content="{resim}"><meta property="og:image:width" content="1200">'
          f'<meta property="og:image:height" content="675"><meta name="twitter:card" content="summary_large_image">'
          if resim else '')
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in ld)
    yon = ' dir="rtl"' if dil in RTL else ''
    not_ = f'<p class="not">{e(UI[dil][2])}</p>\n' if UI[dil][2] else ''
    if dil == 'tr':
        son = re.sub(r'<!-- /?ortak-son -->\n?', '', veliler.son())
    else:
        son = VD.son(dil)
    yol_fn = lambda d: yol(d, tr_slug) if d in ds else E.kok_yol(dil=d)  # noqa: E731
    return f'''<!doctype html>
<html lang="{HREFLANG.get(dil, dil)}"{yon}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · {ortak.marka(dil)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{SITE}{adres}">
{alt}
<link rel="icon" href="/simge.png">
<meta property="og:type" content="article"><meta property="og:site_name" content="{ortak.marka(dil)}"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}"><meta property="og:url" content="{SITE}{adres}">{og}
<link rel="stylesheet" href="/stil.css">
<link rel="stylesheet" href="/veliler/yazi.css">
{ek}{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
<body>
{ortak.ust_cubuk(dil, 'etkinlik', yol_fn)}
<main class="yazi kap">
{yi}
{govde.strip()}
{not_}{son}
</body>
</html>
'''


def yonlendirme(hedef, baslik=''):
    """Eski adreste kalan sayfa: arama motorları anında meta refresh'i kalıcı yönlendirme sayar."""
    u = SITE + hedef
    e = html.escape
    return f'''<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>{e(baslik or u)}</title>
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={hedef}">
<script>location.replace({json.dumps(hedef)} + location.hash)</script>
</head>
<body>
<p><a href="{hedef}">{e(baslik or u)}</a></p>
</body>
</html>
'''


def sayfalar(dil):
    """[(yeni adres, html)] — etkinlik.py bu dilin klasörünü yazarken çağırır."""
    return [(yol(dil, s), sayfa(dil, s)) for s in TASINAN if dil in diller(s)]


def yonlendirmeler():
    out = []
    for s in TASINAN:
        for d in diller(s):
            out.append((eski_yol(d, s), yonlendirme(yol(d, s), oku(d, s)[0])))
    return out


def kartlar(dil, sluglar):
    """Hazır Şablonlar'daki büyük kart biçiminde yazı kartları (kapak resmi + başlık + açıklama)."""
    e = html.escape
    import ortak
    import etkinlik as E
    out = ''
    for i, s in enumerate(sluglar):
        if dil not in diller(s):
            continue
        b, a, _ = oku(dil, s)
        r = kucuk_resim(s)
        if r:
            sinif, resim = 'buyuk-kart rehber-kart', f'<img src="{r}" width="480" height="270" alt="" loading="lazy" decoding="async">'
        else:  # kapak yoksa yazının yazdırılabilir sayfalarından üçlü yelpaze
            k = KOK / 'veliler' / s / dil if dil != 'tr' and (KOK / 'veliler' / s / dil).is_dir() else KOK / 'veliler' / s
            jpg = sorted(k.glob('[0-9]*.jpg'))
            sec = jpg[:1] + jpg[len(jpg) // 2:len(jpg) // 2 + 1] + jpg[-1:]
            sinif, resim = 'buyuk-kart', E.yelpaze(None, [], ['/' + str(j.relative_to(KOK)) for j in sec])
        out += (f'<li class="{sinif}" style="--z: {E.RENKLER[(i + 2) % len(E.RENKLER)]}">'
                f'<a class="kapla" href="{yol(dil, s)}" aria-label="{e(b)}"></a>'
                f'<span class="resim">{resim}</span>'
                f'<span class="yazi"><b>{e(b)}</b><span class="acik">{e(a)}</span>'
                f'<span class="ac-dugme">{e(UI[dil][1])}{ortak.ikon("ok")}</span></span></li>')
    return out


def bolum(dil, sluglar, kimlik='rehber'):
    k = kartlar(dil, sluglar)
    if not k:
        return ''
    return (f'<section id="{kimlik}" class="tur-grup"><h2>{html.escape(UI[dil][0])}</h2>\n'
            f'<ul class="buyuk-izgara">{k}</ul></section>\n')


def yaz_hepsi():
    """Yeni sayfalar + eski adreslerdeki yönlendirmeler (etkinlik.py'yi çalıştırmadan hızlı yenileme)."""
    n = 0
    for dil in TUM_DILLER:
        for adres, icerik in sayfalar(dil):
            d = KOK / adres.strip('/')
            d.mkdir(parents=True, exist_ok=True)
            (d / 'index.html').write_text(icerik, encoding='utf-8')
            n += 1
    for adres, icerik in yonlendirmeler():
        d = KOK / adres.strip('/')
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(icerik, encoding='utf-8')
    print(f'taşınan yazılar: {len(TASINAN)} yazı, {n} sayfa + yönlendirmeler')


def tasi_kaynak(tr_slug):
    """Bir kerelik: Türkçe yazıyı veliler/<slug>/index.html'den arac/ceviri/veliler/tr/ kaynağına çevirir."""
    import veliler
    s = (KOK / 'veliler' / tr_slug / 'index.html').read_text(encoding='utf-8')
    if 'http-equiv="refresh"' in s:
        return
    b, a = veliler.bilgi(s)
    govde = s.split('<!-- /ortak-ust -->', 1)[1].split('<!-- ortak-son -->', 1)[0]
    # göreli dosya bağlantıları mutlak olsun (sayfa başka klasöre taşınıyor)
    govde = re.sub(r'\b(href|src)="(?![a-z]+:|/|#)([^"]+)"', lambda m: f'{m.group(1)}="/veliler/{tr_slug}/{m.group(2)}"', govde)
    bas = s.split('<link rel="stylesheet" href="/veliler/yazi.css">', 1)[1].split('<!-- ortak-ld -->', 1)[0]
    bas = re.sub(r'<script src="/ga-onay.js"[^>]*></script>\n?', '', bas).strip()
    (KAYNAK / 'tr').mkdir(parents=True, exist_ok=True)
    (KAYNAK / 'tr' / f'{tr_slug}.html').write_text(
        f'<!-- baslik: {b} -->\n<!-- aciklama: {a} -->\n{govde.strip()}\n', encoding='utf-8')
    if bas:
        (KAYNAK / 'tr' / f'{tr_slug}.head').write_text(bas + '\n', encoding='utf-8')


if __name__ == '__main__':
    if sys.argv[1:] == ['kaynak']:
        for s in TASINAN:
            tasi_kaynak(s)
    yaz_hepsi()
