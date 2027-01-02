#!/usr/bin/env python3
"""Veliler yazılarının çevirileri (Oguz, 17 Ara 2026: "bütün dillere çevir"; önce en çok aranan 10 yazı).

Çeviri kaynağı: arac/ceviri/veliler/<dil>/<tr-slug>.html
  1. satır  <!-- baslik: ... -->
  2. satır  <!-- aciklama: ... -->
  sonrası   yazının gövdesi (Türkçe gövdeyle aynı yapı: h1, figure, p, h2, table ...). Bağlantılar Türkçe
            adresleriyle bırakılır; bu araç onları o dildeki adrese çevirir (çevirisi olmayan veli yazısının
            bağlantısı düz metne döner). Görseller Türkçe klasörden ortak kullanılır.
Sayfalar /<dil>/<KOK[dil]>/<SLUG[tr-slug]>/ ve dizin /<dil>/<KOK[dil]>/. Türkçe sayfalara hreflang veliler.py ekler.
Çalıştır: python3 arac/veliler_dil.py  (veliler.py de sonunda çağırır)
"""
import functools
import html
import json
import pathlib
import re
import sys

KOK_DIZIN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK_DIZIN / 'arac'))
import ortak  # noqa: E402

SITE = 'https://ressamim.com'
DILLER = ['en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']
HREFLANG = {'zh': 'zh-Hans'}
RTL = {'ar', 'ur'}
KAYNAK = KOK_DIZIN / 'arac' / 'ceviri' / 'veliler'
KOK = {'en': 'parents', 'es': 'familias', 'fr': 'parents', 'pt': 'pais', 'ru': 'roditelyam', 'zh': 'parents',
       'hi': 'parents', 'bn': 'parents', 'ar': 'parents', 'ur': 'parents'}
# Türkçe slug → bütün dillerde ortak (İngilizce) adres parçası
SLUG = {
    '3-4-yas-cocuk-cizimi': 'drawing-at-age-3-4',
    '5-6-yas-cocuk-cizimi': 'drawing-at-age-5-6',
    '7-8-yas-cocuk-cizimi': 'drawing-at-age-7-8',
    '9-12-yas-cocuk-cizimi': 'drawing-at-age-9-12',
    'cocuk-cizimleri-yasla-nasil-degisir': 'how-children-drawings-change-with-age',
    'cocuk-insan-cizimi': 'how-children-draw-people',
    'cocuk-resimlerinde-renkler': 'colors-in-childrens-drawings',
    'kalem-tutusu': 'pencil-grip',
    'hayvan-cizmek': 'drawing-animals-with-kids',
    'evde-cizim-oyunlari': 'drawing-games-at-home',
    'cizime-ne-demeli': 'what-to-say-about-your-childs-drawing',
    'solak-cocuk-cizim': 'left-handed-child-drawing',
    'yasa-gore-cizim-malzemesi': 'art-supplies-by-age',
    'evde-cizim-kosesi': 'drawing-corner-at-home',
    'cizemiyorum-diyen-cocuk': 'when-your-child-says-i-cant-draw',
    'hep-ayni-seyi-ciziyor': 'child-always-draws-the-same-thing',
    'yarim-birakan-cocuk': 'child-leaves-drawings-unfinished',
    '7-gunde-7-cizim': '7-drawings-in-7-days',
    'cizimleri-saklamak': 'keeping-and-displaying-childrens-drawings',
    'tablette-cizim-mi-kagitta-mi': 'drawing-on-tablet-or-paper',
    'kardesler-birlikte-cizerken': 'siblings-drawing-together',
    'evde-cizim-sergisi': 'drawing-exhibition-at-home',
    'yilbasi-karti-fikirleri': 'new-year-card-ideas',
    'kis-temali-cizim-fikirleri': 'winter-drawing-ideas',
    'yolculukta-cizim-cantasi': 'travel-drawing-kit',
    'dogada-cizim-gozlem-defteri': 'nature-drawing-journal',
    'renk-karistirma-oyunlari': 'colour-mixing-games',
    'otoportre-cizmek': 'self-portrait-drawing',
    'muzede-cizim': 'drawing-at-the-museum',
    'parmak-boyasi': 'finger-painting',
    'cizgi-roman-yapmak': 'making-comics',
    'muzikle-resim': 'drawing-to-music',
    'origami-ile-baslamak': 'getting-started-with-origami',
    'suluboyaya-baslamak': 'getting-started-with-watercolor',
    'cocukla-kolaj-yapmak': 'making-collages-with-kids',
    'pastel-boyaya-baslamak': 'getting-started-with-pastels',
    'cocukla-baski-resmi': 'printmaking-with-kids',
    'karakaleme-baslamak': 'getting-started-with-pencil-drawing',
    'keceli-kalemle-cizim': 'drawing-with-markers',
    'tebesirle-cizim': 'drawing-with-chalk',
    'renkli-kalemle-cizim': 'drawing-with-colored-pencils',
    'yazdirilabilir-cizim-sayfalari': 'printable-drawing-pages',
    'yazdirilabilir-cizim-oyunlari': 'printable-drawing-games',
    'ceylan-boyama': 'gazelle-coloring-page',
    'zeytin-boyama': 'olive-coloring-page',
    'ayva-boyama': 'quince-coloring-page',
    'mandala-boyama-10-yas': 'mandala-coloring-for-10-year-olds',
    'dut-boyama': 'mulberry-coloring-page',
    'ceviz-boyama': 'walnut-coloring-page',
    'meyve-cizmek': 'drawing-fruit-with-children',
    'silgiyi-birakmayan-cocuk': 'child-who-keeps-erasing',
    'ayicik-cizmek': 'drawing-a-teddy-bear',
    'kolay-ayicik-cizimi': 'easy-teddy-bear-drawing',
    'kolay-kardan-adam-cizimi': 'easy-snowman-drawing',
    'kolay-ceylan-cizimi': 'easy-gazelle-drawing',
    'kolay-zurafa-cizimi': 'easy-giraffe-drawing',
    'kolay-araba-cizimi': 'easy-car-drawing',
    'bakarak-cizen-cocuk': 'child-who-always-copies',
    'ne-cizeyim-diyen-cocuk': 'child-who-asks-what-to-draw',
    'aile-resmi': 'childs-family-drawing',
    'boyamadan-serbest-cizime': 'from-coloring-pages-to-free-drawing',
    'cizerken-sinirlenen-cocuk': 'child-who-gets-angry-while-drawing',
    'duvara-cizen-cocuk': 'child-drawing-on-walls',
    'duygulari-cizerek-konusmak': 'talking-about-feelings-through-drawing',
    'goruntulu-aramada-cizim-oyunlari': 'drawing-games-for-video-calls',
    'hasta-cocukla-evde-cizim': 'drawing-with-a-sick-child-at-home',
    'kardan-adam-cizmek': 'drawing-a-snowman-with-your-child',
    'resim-odevine-yardim': 'helping-with-art-homework',
    'penguen-cizmek': 'drawing-a-penguin-with-your-child',
    'yeni-yil-dilek-resmi': 'new-year-wish-drawing',
    'cizim-bilmeyen-veli': 'when-a-parent-cant-draw',
    'kar-tanesi-cizmek': 'drawing-a-snowflake-with-your-child',
    'noel-baba-cizmek': 'drawing-santa-claus-with-your-child',
    'geyik-cizmek': 'drawing-a-reindeer-with-your-child',
    'yilbasi-agaci-cizmek': 'drawing-a-christmas-tree-with-your-child',
    'kalemsiz-cizim-oyunlari': 'drawing-games-without-a-pencil',
}

UI = {
    'en': {'h1': 'For parents: a guide to children’s drawing', 'kok_ad': 'For parents',
           'aciklama': 'What to say about your child’s drawing, what to expect at each age, drawing games at home: practical guides from DrawTeach.',
           'giris': 'Simple ways to support your child while they draw: what to say, what to expect at each age, what to draw at home. Short, practical articles.',
           'not_ceviri': 'This article was translated from Turkish.', 'uyg_b': 'DrawTeach: step-by-step drawing lessons',
           'uyg_p': 'A talking teacher for ages 4–12, ad-free, no personal data collected.', 'etk': 'Free printable coloring pages and activities'},
    'es': {'h1': 'Para familias: guía del dibujo infantil', 'kok_ad': 'Para familias',
           'aciklama': 'Qué decir del dibujo de tu hijo, qué esperar a cada edad y juegos de dibujo en casa: guías prácticas de DrawTeach.',
           'giris': 'Formas sencillas de acompañar a tu hijo mientras dibuja: qué decir, qué esperar a cada edad, qué dibujar en casa. Artículos breves y prácticos.',
           'not_ceviri': 'Este artículo fue traducido del turco.', 'uyg_b': 'DrawTeach: clases de dibujo paso a paso',
           'uyg_p': 'Un profesor que habla, para 4 a 12 años, sin anuncios y sin recopilar datos personales.', 'etk': 'Dibujos para colorear y actividades gratis'},
    'fr': {'h1': 'Pour les parents : guide du dessin de l’enfant', 'kok_ad': 'Pour les parents',
           'aciklama': 'Que dire du dessin de votre enfant, à quoi s’attendre à chaque âge, jeux de dessin à la maison : les guides pratiques de DrawTeach.',
           'giris': 'Des façons simples d’accompagner votre enfant quand il dessine : quoi dire, à quoi s’attendre à chaque âge, quoi dessiner à la maison. Des articles courts et pratiques.',
           'not_ceviri': 'Cet article a été traduit du turc.', 'uyg_b': 'DrawTeach : des leçons de dessin pas à pas',
           'uyg_p': 'Un professeur qui parle, de 4 à 12 ans, sans publicité, sans collecte de données personnelles.', 'etk': 'Coloriages et activités gratuits à imprimer'},
    'pt': {'h1': 'Para pais: guia do desenho infantil', 'kok_ad': 'Para pais',
           'aciklama': 'O que dizer sobre o desenho do seu filho, o que esperar em cada idade e jogos de desenho em casa: guias práticos do DrawTeach.',
           'giris': 'Formas simples de acompanhar seu filho enquanto ele desenha: o que dizer, o que esperar em cada idade, o que desenhar em casa. Artigos curtos e práticos.',
           'not_ceviri': 'Este artigo foi traduzido do turco.', 'uyg_b': 'DrawTeach: aulas de desenho passo a passo',
           'uyg_p': 'Um professor que fala, para 4 a 12 anos, sem anúncios e sem coletar dados pessoais.', 'etk': 'Desenhos para colorir e atividades grátis'},
    'ru': {'h1': 'Родителям: всё о детском рисунке', 'kok_ad': 'Родителям',
           'aciklama': 'Что сказать о рисунке ребёнка, чего ждать в каждом возрасте, игры с рисованием дома: практические советы от DrawTeach.',
           'giris': 'Простые способы поддержать ребёнка, когда он рисует: что сказать, чего ждать в каждом возрасте, что рисовать дома. Короткие практичные статьи.',
           'not_ceviri': 'Статья переведена с турецкого.', 'uyg_b': 'DrawTeach: уроки рисования шаг за шагом',
           'uyg_p': 'Говорящий учитель для детей 4–12 лет, без рекламы, без сбора личных данных.', 'etk': 'Бесплатные раскраски и задания для печати'},
    'zh': {'h1': '家长指南：孩子的绘画', 'kok_ad': '家长指南',
           'aciklama': '如何评价孩子的画、各年龄段的特点、在家玩的绘画游戏：DrawTeach 为家长准备的实用指南。',
           'giris': '孩子画画时，家长可以怎样陪伴：说什么、每个年龄会看到什么、在家画什么。简短实用的文章。',
           'not_ceviri': '本文译自土耳其语。', 'uyg_b': 'DrawTeach：一步一步学画画',
           'uyg_p': '会说话的老师，适合4–12岁，无广告，不收集个人数据。', 'etk': '免费可打印涂色页和活动'},
    'hi': {'h1': 'माता-पिता के लिए: बच्चों की ड्रॉइंग गाइड', 'kok_ad': 'माता-पिता के लिए',
           'aciklama': 'बच्चे की ड्रॉइंग पर क्या कहें, हर उम्र में क्या उम्मीद करें, घर पर ड्रॉइंग खेल: DrawTeach की व्यावहारिक गाइड।',
           'giris': 'बच्चा जब चित्र बनाए तो साथ देने के आसान तरीके: क्या कहें, हर उम्र में क्या दिखता है, घर पर क्या बनाएँ। छोटे, काम के लेख।',
           'not_ceviri': 'यह लेख तुर्की से अनुवादित है।', 'uyg_b': 'DrawTeach: चरण-दर-चरण ड्रॉइंग पाठ',
           'uyg_p': '4–12 वर्ष के लिए बोलने वाले शिक्षक, विज्ञापन नहीं, निजी डेटा नहीं लिया जाता।', 'etk': 'मुफ़्त प्रिंट करने योग्य रंग भरने के पेज और गतिविधियाँ'},
    'bn': {'h1': 'অভিভাবকদের জন্য: শিশুর আঁকা নিয়ে গাইড', 'kok_ad': 'অভিভাবকদের জন্য',
           'aciklama': 'শিশুর আঁকা দেখে কী বলবেন, কোন বয়সে কী আশা করবেন, ঘরে আঁকার খেলা: DrawTeach-এর কাজের গাইড।',
           'giris': 'শিশু যখন আঁকে, পাশে থাকার সহজ উপায়: কী বলবেন, কোন বয়সে কী দেখবেন, ঘরে কী আঁকবেন। ছোট, কাজের লেখা।',
           'not_ceviri': 'এই লেখাটি তুর্কি থেকে অনূদিত।', 'uyg_b': 'DrawTeach: ধাপে ধাপে আঁকার পাঠ',
           'uyg_p': '৪–১২ বছরের জন্য কথা-বলা শিক্ষক, বিজ্ঞাপন নেই, ব্যক্তিগত তথ্য নেওয়া হয় না।', 'etk': 'বিনামূল্যে ছাপার উপযোগী রং করার পাতা ও কাজ'},
    'ar': {'h1': 'للوالدين: دليل رسم الأطفال', 'kok_ad': 'للوالدين',
           'aciklama': 'ماذا تقول عن رسم طفلك، وماذا تتوقع في كل عمر، وألعاب رسم في البيت: أدلة عملية من DrawTeach.',
           'giris': 'طرق بسيطة لمرافقة طفلك وهو يرسم: ماذا تقول، وماذا تتوقع في كل عمر، وماذا يرسم في البيت. مقالات قصيرة وعملية.',
           'not_ceviri': 'هذه المقالة مترجمة عن التركية.', 'uyg_b': 'DrawTeach: دروس رسم خطوة بخطوة',
           'uyg_p': 'معلّم يتكلم للأعمار 4–12، بلا إعلانات، ولا يجمع بيانات شخصية.', 'etk': 'صفحات تلوين وأنشطة مجانية للطباعة'},
    'ur': {'h1': 'والدین کے لیے: بچوں کی ڈرائنگ گائیڈ', 'kok_ad': 'والدین کے لیے',
           'aciklama': 'بچے کی ڈرائنگ پر کیا کہیں، ہر عمر میں کیا توقع کریں، گھر پر ڈرائنگ کے کھیل: DrawTeach کی عملی گائیڈ۔',
           'giris': 'بچہ جب ڈرائنگ کرے تو ساتھ دینے کے آسان طریقے: کیا کہیں، ہر عمر میں کیا نظر آتا ہے، گھر پر کیا بنائیں۔ مختصر، کام کے مضامین۔',
           'not_ceviri': 'یہ مضمون ترکی سے ترجمہ کیا گیا ہے۔', 'uyg_b': 'DrawTeach: قدم بہ قدم ڈرائنگ کے اسباق',
           'uyg_p': '4–12 سال کے لیے بولنے والا استاد، اشتہار نہیں، ذاتی ڈیٹا جمع نہیں کیا جاتا۔', 'etk': 'مفت پرنٹ ہونے والے رنگ بھرنے کے صفحات اور سرگرمیاں'},
}


def hub_yol(dil):
    return f'/{dil}/{KOK[dil]}/'


def yazi_yol(dil, tr_slug):
    return f'/{dil}/{KOK[dil]}/{SLUG[tr_slug]}/'


def _tasinan():
    import tasinan
    return tasinan.TASINAN


@functools.lru_cache(None)
def ceviriler():
    """{tr_slug: [dil, ...]} — kaynak dosyası olan çeviriler."""
    out = {}
    for dil in DILLER:
        for f in sorted((KAYNAK / dil).glob('*.html')) if (KAYNAK / dil).exists() else []:
            if f.stem not in SLUG:
                raise SystemExit(f'{f}: SLUG tablosunda yok')
            if f.stem in _tasinan():
                continue  # Hazır Şablonlar'a taşındı (arac/tasinan.py yazar)
            out.setdefault(f.stem, []).append(dil)
    return out


def diller_olan():
    """En az bir yazısı çevrilmiş diller (menü bu dillerde veliler dizinine gider)."""
    return sorted({d for ds in ceviriler().values() for d in ds})


def hreflang_tr(tr_slug):
    """Türkçe yazının <head>'ine: kendisi + çevirileri."""
    ds = ceviriler().get(tr_slug, [])
    if not ds:
        return ''
    s = f'<link rel="alternate" hreflang="tr" href="{SITE}/veliler/{tr_slug}/">'
    s += ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE}{yazi_yol(d, tr_slug)}">' for d in ds)
    if 'en' in ds:
        s += f'<link rel="alternate" hreflang="x-default" href="{SITE}{yazi_yol("en", tr_slug)}">'
    return s + '\n'


def oku(dil, tr_slug):
    s = (KAYNAK / dil / f'{tr_slug}.html').read_text(encoding='utf-8')
    b = re.search(r'<!-- baslik: (.*?) -->', s).group(1).strip()
    a = re.search(r'<!-- aciklama: (.*?) -->', s).group(1).strip()
    govde = re.sub(r'^\s*(<!--.*?-->\s*)+', '', s, flags=re.S)
    return b, a, govde


_ADRES = {}


def adres_tablosu(dil):
    """Türkçe adres → o dildeki adres (etkinlik sayfaları, sınıf paketleri, özel günler kökü)."""
    if dil in _ADRES:
        return _ADRES[dil]
    import etkinlik as E
    import sinif_paketi_veri as SPV
    t = {'/': ortak.ana(dil), f'/{E.KLASOR}/': E.kok_yol(dil=dil), f'/{SPV.KLASOR}/': SPV.hub_yol(dil)}
    for tur in E.TURLER:
        t[E.kok_yol(tur)] = E.kok_yol(tur, dil=dil)
        for o in tur['ogeler']:
            t[E.kok_yol(tur, o)] = E.kok_yol(tur, o, dil)
    for p in SPV.PAKETLER:
        t[SPV.paket_yol(p, 'tr')] = SPV.paket_yol(p, dil)
    import sanat_veri as SNV  # Sanat kütüphanesi: hub, alan ve öğe sayfaları
    t[SNV.hub_yol('tr')] = SNV.hub_yol(dil)
    for alan in SNV.ALANLAR:
        t[SNV.alan_yol(alan, 'tr')] = SNV.alan_yol(alan, dil)
        for oge in alan['ogeler']:
            t[SNV.oge_yol(alan, oge, 'tr')] = SNV.oge_yol(alan, oge, dil)
    import tasinan
    for s in tasinan.TASINAN:  # Hazır Şablonlar'a taşınan yazılar: yeni ve eski Türkçe adres
        if dil in tasinan.diller(s):
            t[tasinan.yol('tr', s)] = t[f'/veliler/{s}/'] = tasinan.yol(dil, s)
    _ADRES[dil] = t
    return t


def baglantilari_cevir(dil, govde, mevcut):
    t = adres_tablosu(dil)

    def degistir(m):
        once, href, sonra, ic = m.groups()
        yol, _, cap = href.partition('#')
        cap = f'#{cap}' if cap else ''
        v = re.fullmatch(r'/veliler/([^/]+)/', yol)
        if v and yol in t:  # Hazır Şablonlar'a taşınan yazı
            return f'<a{once} href="{t[yol]}{cap}"{sonra}>{ic}</a>'
        if v:
            if dil in mevcut.get(v.group(1), []):
                return f'<a{once} href="{yazi_yol(dil, v.group(1))}{cap}"{sonra}>{ic}</a>'
            return ic  # bu dilde çevirisi yok: düz metin
        if yol in t:
            return f'<a{once} href="{t[yol]}{cap}"{sonra}>{ic}</a>'
        if yol.startswith('/') and not yol.startswith('//') and not re.search(r'\.(pdf|png|jpg|webp)$', yol):
            raise SystemExit(f'{dil}: çevrilemeyen iç bağlantı {href}')
        return m.group(0)
    return re.sub(r'<a\b([^>]*?)\shref="([^"]+)"([^>]*)>(.*?)</a>', degistir, govde, flags=re.S)


def tr_stil(tr_slug):
    import tasinan
    if tr_slug in tasinan.TASINAN:
        return tasinan.stil(tr_slug)
    s = (KOK_DIZIN / 'veliler' / tr_slug / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'<style>.*?</style>\n', s, re.S)
    return m.group(0) if m else ''


def son(dil):
    import etkinlik as E
    U = UI[dil]
    return f'''<div class="yazi-son">
<aside class="uyg"><img src="/simge.png" alt="{ortak.marka(dil)}" width="72" height="72" loading="lazy"><div><p><b>{html.escape(U["uyg_b"])}</b>{html.escape(U["uyg_p"])}</p>{ortak.app_store_dugme(dil)}</div></aside>
<aside class="etk"><p>{html.escape(U["etk"])}</p><a href="{E.kok_yol(dil=dil)}">{html.escape(E.ui(dil)["hepsi"])} →</a></aside>
</div>
</main>
{ortak.alt_bilgi(dil, E.tur_baglantilari(dil))}
<script src="/site.js" defer></script>'''


def bas(dil, baslik, aciklama, adres, alternatifler, ek_head='', tur='article', resim=None, ld=()):
    e = html.escape
    yon = ' dir="rtl"' if dil in RTL else ''
    og = (f'<meta property="og:image" content="{resim}"><meta name="twitter:card" content="summary_large_image">' if resim else '')
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>\n' for j in ld)
    return f'''<!doctype html>
<html lang="{HREFLANG.get(dil, dil)}"{yon}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(baslik)} · {ortak.marka(dil)}</title>
<meta name="description" content="{e(aciklama)}">
<meta name="theme-color" content="#FAF6EE">
<link rel="canonical" href="{SITE}{adres}">
{alternatifler}<link rel="icon" href="/simge.png">
<meta property="og:type" content="{tur}"><meta property="og:site_name" content="{ortak.marka(dil)}"><meta property="og:title" content="{e(baslik)}"><meta property="og:description" content="{e(aciklama)}"><meta property="og:url" content="{SITE}{adres}">{og}
<link rel="stylesheet" href="/stil.css">
<link rel="stylesheet" href="/veliler/yazi.css">
{ek_head}{lds}<script src="/ga-onay.js" data-ga="G-V70ME7F98S" data-gizlilik="/gizlilik/" defer></script>
</head>
'''


def yol_izi(dil, baslik=None):
    a = f'<nav class="yol" aria-label="breadcrumb"><a href="{ortak.ana(dil)}">{ortak.marka(dil)}</a><span aria-hidden="true">›</span>'
    if baslik:
        return a + (f'<a href="{hub_yol(dil)}">{html.escape(UI[dil]["kok_ad"])}</a><span aria-hidden="true">›</span>'
                    f'<span aria-current="page">{html.escape(baslik)}</span></nav>')
    return a + f'<span aria-current="page">{html.escape(UI[dil]["kok_ad"])}</span></nav>'


def yazi_sayfasi(dil, tr_slug, mevcut):
    baslik, aciklama, govde = oku(dil, tr_slug)
    govde = baglantilari_cevir(dil, govde, mevcut)
    adres = yazi_yol(dil, tr_slug)
    ds = mevcut[tr_slug]
    alt = f'<link rel="alternate" hreflang="tr" href="{SITE}/veliler/{tr_slug}/">' + ''.join(
        f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE}{yazi_yol(d, tr_slug)}">' for d in ds)
    if 'en' in ds:
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{yazi_yol("en", tr_slug)}">'
    kapak = KOK_DIZIN / 'veliler' / tr_slug / 'kapak.webp'
    resim = f'{SITE}/veliler/{tr_slug}/kapak.webp' if kapak.exists() else None
    ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
              {'@type': 'ListItem', 'position': 1, 'name': ortak.marka(dil), 'item': SITE + ortak.ana(dil)},
              {'@type': 'ListItem', 'position': 2, 'name': UI[dil]['kok_ad'], 'item': SITE + hub_yol(dil)},
              {'@type': 'ListItem', 'position': 3, 'name': baslik, 'item': SITE + adres}]},
          {'@context': 'https://schema.org', '@type': 'Article', 'headline': baslik, 'description': aciklama,
           'inLanguage': HREFLANG.get(dil, dil), 'mainEntityOfPage': SITE + adres,
           'author': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': SITE + '/'},
           'publisher': {'@type': 'Organization', 'name': ortak.marka(dil), 'logo': SITE + '/simge.png'},
           'translationOfWork': {'@type': 'Article', 'url': f'{SITE}/veliler/{tr_slug}/', 'inLanguage': 'tr'},
           **({'image': resim} if resim else {})}]
    return (bas(dil, baslik, aciklama, adres, alt + '\n', tr_stil(tr_slug), 'article', resim, ld) + '<body>\n'
            + ortak.ust_cubuk(dil, 'veliler', lambda d: yazi_yol(d, tr_slug) if d in ds else ('/veliler/' + tr_slug + '/' if d == 'tr' else ortak.ana(d)))
            + '\n<main class="yazi kap">\n' + yol_izi(dil, baslik) + '\n' + govde.strip() + '\n'
            + f'<p class="not">{html.escape(UI[dil]["not_ceviri"])}</p>\n' + son(dil) + '\n</body>\n</html>\n')


def hub_sayfasi(dil, mevcut):
    U = UI[dil]
    yazilar = [(s, *oku(dil, s)[:2]) for s in SLUG if dil in mevcut.get(s, [])]
    diller = diller_olan()
    alt = ''.join(f'<link rel="alternate" hreflang="{HREFLANG.get(d, d)}" href="{SITE}{hub_yol(d)}">' for d in diller)
    alt += f'<link rel="alternate" hreflang="tr" href="{SITE}/veliler/">'
    liste = ''.join(
        f'<li><a href="{yazi_yol(dil, s)}">'
        + (f'<img src="/veliler/{s}/kapak-kucuk.webp" alt="" width="480" height="270" loading="lazy" decoding="async">'
           if (KOK_DIZIN / 'veliler' / s / 'kapak-kucuk.webp').exists() else '')
        + f'<b>{html.escape(b)}</b><span>{html.escape(a)}</span></a></li>' for s, b, a in yazilar)
    ld = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': U['h1'], 'description': U['aciklama'],
           'url': SITE + hub_yol(dil), 'inLanguage': HREFLANG.get(dil, dil),
           'hasPart': [{'@type': 'Article', 'headline': b, 'url': SITE + yazi_yol(dil, s)} for s, b, _ in yazilar]}]
    return (bas(dil, U['h1'], U['aciklama'], hub_yol(dil), alt + '\n', '', 'website', None, ld) + '<body>\n'
            + ortak.ust_cubuk(dil, 'veliler', lambda d: hub_yol(d) if d in diller else ('/veliler/' if d == 'tr' else ortak.ana(d)))
            + '\n<main class="yazi dizin kap">\n' + yol_izi(dil) + f'\n<h1>{html.escape(U["h1"])}</h1>\n'
            + f'<p class="giris-metni">{html.escape(U["giris"])}</p>\n<ul class="liste">{liste}</ul>\n'
            + son(dil) + '\n</body>\n</html>\n')


def main():
    mevcut = ceviriler()
    n = 0
    for tr_slug, ds in mevcut.items():
        for dil in ds:
            d = KOK_DIZIN / yazi_yol(dil, tr_slug).strip('/')
            d.mkdir(parents=True, exist_ok=True)
            (d / 'index.html').write_text(yazi_sayfasi(dil, tr_slug, mevcut), encoding='utf-8')
            n += 1
    for dil in diller_olan():
        d = KOK_DIZIN / hub_yol(dil).strip('/')
        d.mkdir(parents=True, exist_ok=True)
        (d / 'index.html').write_text(hub_sayfasi(dil, mevcut), encoding='utf-8')
    print(f'veli çevirileri: {len(mevcut)} yazı, {n} sayfa')


if __name__ == '__main__':
    main()
