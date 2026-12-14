"""Özel günler (ülkelerin okul ödevi günleri): metinler ve adresler.

Plan ve takvim: https://claude.ai/artifact/TuE4WzqgN6eKjhGfF8FyQn (14 Aralık 2026).
Kural (Oguz): siyasi ya da dinî kişilerin portresi yok; bayrak, anıt, çiçek ve simgeler. Dinî bayramlar burada yok.
Yeni gün eklemek: GUNLER'e bir sözlük ekle, ozel_gun_cizim.KAGITLAR'a üç kâğıt işlevini yaz, `python3 arac/ozel_gun.py`.
Sayfa yalnız gunun 'diller' listesindeki dillerde açılır (tr her zaman var). Çeviriler yapay zekâ işi.
"""
import datetime

KLASOR = 'ozel-gunler'
KOK = {'tr': KLASOR, 'en': 'special-days', 'es': 'dias-especiales', 'fr': 'jours-speciaux',
       'pt': 'datas-comemorativas', 'ru': 'special-days', 'zh': 'special-days', 'hi': 'special-days',
       'bn': 'special-days', 'ar': 'special-days', 'ur': 'special-days'}
TURLER = ['boyama', 'afis', 'kolaj']

UI = {
    'tr': {'menu': 'Özel Günler', 'kok_ad': 'Özel günler',
           'h1': 'Özel gün etkinlikleri: ücretsiz kolaj, afiş ve boyama',
           'aciklama': 'Ülkelerin özel günleri için okul ödevi kâğıtları: boyama sayfası, afiş şablonu ve kesip '
                       'yapıştırmalık renkli kolaj parçaları. Ücretsiz A4 PDF.',
           'giris': 'Okulun özel gün ödevi için hazır kâğıtlar. Her gün için üç sayfa: boyama sayfası, afiş şablonu ve '
                    'kesip yapıştırmalık renkli kolaj parçaları. Ücretsiz, kayıt yok.',
           'tarih': 'Tarih', 'odev_h2': 'Ödev fikirleri', 'kagitlar_h2': 'Bu gün için 3 kâğıt',
           'diger_h2': 'Diğer özel günler', 'kart_dugme': '3 kâğıt', 'hepsi_pdf': 'Üç kâğıdı tek PDF olarak indir',
           'bant_h2': 'Özel gün ödevleri', 'bant_p': 'Ülkelerin özel günleri için kolaj, afiş ve boyama kâğıtları.',
           'kagit': {'boyama': ('Boyama sayfası', 'Siyah beyaz yazdır, boya.'),
                     'afis': ('Afiş şablonu', 'Üst şeride başlığı yaz, ortaya resmini çiz.'),
                     'kolaj': ('Kolaj parçaları', 'Renkli yazdır, kes, kartona yapıştır.')}},
    'en': {'menu': 'Special Days', 'kok_ad': 'Special days',
           'h1': 'Special day activities: free collage, poster and coloring pages',
           'aciklama': 'School project printables for national and cultural days around the world: coloring page, '
                       'poster template and cut-and-glue color collage pieces. Free A4 PDF.',
           'giris': 'Ready-made printables for school special-day projects. Three pages for each day: a coloring page, '
                    'a poster template and color collage pieces to cut and glue. Free, no sign-up.',
           'tarih': 'Date', 'odev_h2': 'Project ideas', 'kagitlar_h2': '3 printables for this day',
           'diger_h2': 'Other special days', 'kart_dugme': '3 printables', 'hepsi_pdf': 'Download all three as one PDF',
           'bant_h2': 'Special day projects', 'bant_p': 'Collage, poster and coloring printables for special days.',
           'kagit': {'boyama': ('Coloring page', 'Print in black and white and color it in.'),
                     'afis': ('Poster template', 'Write the title on the ribbon and draw in the middle.'),
                     'kolaj': ('Collage pieces', 'Print in color, cut out and glue onto card.')}},
    'es': {'menu': 'Días Especiales', 'kok_ad': 'Días especiales',
           'h1': 'Actividades para días especiales: collage, cartel y dibujos para colorear gratis',
           'aciklama': 'Hojas para tareas escolares de días especiales: dibujo para colorear, plantilla de cartel y '
                       'piezas de collage a color para recortar y pegar. PDF A4 gratis.',
           'giris': 'Hojas listas para la tarea escolar de días especiales. Tres páginas por día: dibujo para colorear, '
                    'plantilla de cartel y piezas de collage a color para recortar y pegar. Gratis, sin registro.',
           'tarih': 'Fecha', 'odev_h2': 'Ideas para la tarea', 'kagitlar_h2': '3 hojas para este día',
           'diger_h2': 'Otros días especiales', 'kart_dugme': '3 hojas', 'hepsi_pdf': 'Descarga las tres en un PDF',
           'bant_h2': 'Tareas de días especiales', 'bant_p': 'Collage, cartel y dibujos para días especiales.',
           'kagit': {'boyama': ('Dibujo para colorear', 'Imprime en blanco y negro y colorea.'),
                     'afis': ('Plantilla de cartel', 'Escribe el título en la cinta y dibuja en el centro.'),
                     'kolaj': ('Piezas de collage', 'Imprime en color, recorta y pega en cartulina.')}},
    'hi': {'menu': 'विशेष दिन', 'kok_ad': 'विशेष दिन',
           'h1': 'विशेष दिनों की गतिविधियाँ: मुफ़्त कोलाज, पोस्टर और रंग भरने के पन्ने',
           'aciklama': 'विशेष दिनों के स्कूल प्रोजेक्ट के लिए पन्ने: रंग भरने का पन्ना, पोस्टर टेम्पलेट और काटकर '
                       'चिपकाने वाले रंगीन कोलाज के टुकड़े। मुफ़्त A4 PDF।',
           'giris': 'स्कूल के विशेष दिन के प्रोजेक्ट के लिए तैयार पन्ने। हर दिन के लिए तीन पन्ने: रंग भरने का पन्ना, '
                    'पोस्टर टेम्पलेट और काटकर चिपकाने वाले रंगीन कोलाज के टुकड़े। मुफ़्त, बिना साइन-अप।',
           'tarih': 'तारीख़', 'odev_h2': 'प्रोजेक्ट के विचार', 'kagitlar_h2': 'इस दिन के लिए 3 पन्ने',
           'diger_h2': 'दूसरे विशेष दिन', 'kart_dugme': '3 पन्ने', 'hepsi_pdf': 'तीनों पन्ने एक PDF में डाउनलोड करें',
           'bant_h2': 'विशेष दिनों के प्रोजेक्ट', 'bant_p': 'विशेष दिनों के लिए कोलाज, पोस्टर और रंग भरने के पन्ने।',
           'kagit': {'boyama': ('रंग भरने का पन्ना', 'काले-सफ़ेद में छापो और रंग भरो।'),
                     'afis': ('पोस्टर टेम्पलेट', 'ऊपर की पट्टी पर शीर्षक लिखो, बीच में चित्र बनाओ।'),
                     'kolaj': ('कोलाज के टुकड़े', 'रंगीन छापो, काटो और कार्ड पर चिपकाओ।')}},
    'ur': {'menu': 'خاص دن', 'kok_ad': 'خاص دن',
           'h1': 'خاص دنوں کی سرگرمیاں: مفت کولاژ، پوسٹر اور رنگ بھرنے کے صفحات',
           'aciklama': 'خاص دنوں کے اسکول پروجیکٹ کے لیے صفحات: رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ اور کاٹ کر '
                       'چپکانے والے رنگین کولاژ کے ٹکڑے۔ مفت A4 PDF۔',
           'giris': 'اسکول کے خاص دن کے پروجیکٹ کے لیے تیار صفحات۔ ہر دن کے لیے تین صفحات: رنگ بھرنے کا صفحہ، '
                    'پوسٹر ٹیمپلیٹ اور کاٹ کر چپکانے والے رنگین کولاژ کے ٹکڑے۔ مفت، بغیر رجسٹریشن۔',
           'tarih': 'تاریخ', 'odev_h2': 'پروجیکٹ کے خیالات', 'kagitlar_h2': 'اس دن کے لیے 3 صفحات',
           'diger_h2': 'دوسرے خاص دن', 'kart_dugme': '3 صفحات', 'hepsi_pdf': 'تینوں صفحات ایک PDF میں ڈاؤن لوڈ کریں',
           'bant_h2': 'خاص دنوں کے پروجیکٹ', 'bant_p': 'خاص دنوں کے لیے کولاژ، پوسٹر اور رنگ بھرنے کے صفحات۔',
           'kagit': {'boyama': ('رنگ بھرنے کا صفحہ', 'بلیک اینڈ وائٹ پرنٹ کریں اور رنگ بھریں۔'),
                     'afis': ('پوسٹر ٹیمپلیٹ', 'اوپر کی پٹی پر عنوان لکھیں، درمیان میں تصویر بنائیں۔'),
                     'kolaj': ('کولاژ کے ٹکڑے', 'رنگین پرنٹ کریں، کاٹیں اور کارڈ پر چپکائیں۔')}},
}

# Her gün: slug (Türkçe, dosyalar burada), tarih (sıradaki kutlama, ISO), ülke kodları (App Store etkinliği için),
# dil başına metin: slug, ad, h1, tarih_metni, aciklama (meta), giris, fikirler (3), ipucu.
GUNLER = [
    {
        'slug': 'pakistan-kaid-i-azam-gunu', 'tarih': '2026-12-25', 'ulkeler': ['PK'],
        'metin': {
            'tr': {'slug': 'pakistan-kaid-i-azam-gunu', 'ad': 'Pakistan: Kaid-i Azam Günü',
                   'h1': 'Pakistan Kaid-i Azam Günü: kolaj, afiş ve boyama (ücretsiz)', 'tarih_metni': '25 Aralık',
                   'aciklama': 'Pakistan 25 Aralık okul ödevi için ücretsiz kâğıtlar: bayraklı boyama sayfası, afiş şablonu '
                               've yeşil-beyaz kolaj parçaları.',
                   'giris': "Pakistan'da 25 Aralık, ülkenin kurucusunun doğum günü olarak kutlanır. Okullarda çocuklar "
                            'bayrak kolajı, afiş ve yeşil-beyaz el işleri hazırlar.',
                   'fikirler': ['Kolaj: Renkli parçaları kesin, kartona bayrak ve flama dizisi yapıştırın.',
                                "Afiş: Üst şeride günün adını yazın, ortadaki alana Pakistan'dan sevdiğiniz bir şeyi çizin.",
                                "Boyama: Anıtı ve yasemin çiçeklerini boyayın. Yasemin Pakistan'ın ulusal çiçeğidir."],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; bayrak, Karaçi\'deki anıt ve ulusal çiçek gibi simgeler var. '
                            'Kolaj parçalarını renkli yazıcıdan alın; siyah beyaz alırsanız çocuk önce boyayıp sonra kessin.'},
            'en': {'slug': 'quaid-e-azam-day', 'ad': 'Quaid-e-Azam Day (Pakistan)',
                   'h1': 'Quaid-e-Azam Day activities: free collage, poster and coloring page', 'tarih_metni': '25 December',
                   'aciklama': 'Free printables for the 25 December school project in Pakistan: flag coloring page, poster '
                               'template and green-and-white collage pieces.',
                   'giris': 'On 25 December Pakistan celebrates the birthday of its founder. At school, children make flag '
                            'collages, posters and green-and-white crafts.',
                   'fikirler': ['Collage: Cut out the color pieces and glue a flag and a row of bunting onto card.',
                                'Poster: Write the name of the day on the ribbon and draw something you love about Pakistan.',
                                "Coloring: Color the monument and the jasmine flowers. Jasmine is Pakistan's national flower."],
                   'ipucu': 'There are no portraits on these pages, only symbols: the flag, the monument in Karachi and the '
                            'national flower. Print the collage pieces in color; in black and white, color them first and then cut.'},
            'ur': {'slug': 'quaid-e-azam-day', 'ad': 'یومِ قائدِ اعظم',
                   'h1': 'یومِ قائدِ اعظم: مفت کولاژ، پوسٹر اور رنگ بھرنے کا صفحہ', 'tarih_metni': '25 دسمبر',
                   'aciklama': '25 دسمبر کے اسکول پروجیکٹ کے لیے مفت صفحات: جھنڈے والا رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ '
                               'اور سبز و سفید کولاژ کے ٹکڑے۔',
                   'giris': '25 دسمبر کو پاکستان اپنے بانی کی سالگرہ مناتا ہے۔ اسکولوں میں بچے جھنڈے کے کولاژ، پوسٹر اور '
                            'سبز و سفید دستکاری بناتے ہیں۔',
                   'fikirler': ['کولاژ: رنگین ٹکڑے کاٹیں اور کارڈ پر جھنڈا اور جھنڈیوں کی لڑی چپکائیں۔',
                                'پوسٹر: پٹی پر دن کا نام لکھیں اور درمیان میں پاکستان کی کوئی پسندیدہ چیز بنائیں۔',
                                'رنگ بھریں: مزار اور چنبیلی کے پھولوں میں رنگ بھریں۔ چنبیلی پاکستان کا قومی پھول ہے۔'],
                   'ipucu': 'ان صفحات پر کسی شخصیت کی تصویر نہیں، صرف علامتیں ہیں: جھنڈا، کراچی کا مزار اور قومی پھول۔ '
                            'کولاژ کے ٹکڑے رنگین پرنٹ کریں؛ بلیک اینڈ وائٹ ہوں تو پہلے رنگ بھریں پھر کاٹیں۔'},
        },
    },
    {
        'slug': 'abd-martin-luther-king-gunu', 'tarih': '2027-01-18', 'ulkeler': ['US'],
        'metin': {
            'tr': {'slug': 'abd-martin-luther-king-gunu', 'ad': 'ABD: Martin Luther King Günü',
                   'h1': 'Martin Luther King Günü: hayal bulutu, el ele kolajı ve boyama (ücretsiz)',
                   'tarih_metni': 'Ocak ayının üçüncü pazartesisi (18 Ocak 2027)',
                   'aciklama': 'ABD\'de Martin Luther King Günü okul ödevi için ücretsiz kâğıtlar: hayal bulutu afişi, '
                               'farklı ten renklerinde eller ve kalpli kolaj parçaları, boyama sayfası.',
                   'giris': "ABD'de ocak ayının üçüncü pazartesisi eşitlik ve barış için anılan bir gündür. Okullarda "
                            'çocuklar "Benim de bir hayalim var" bulutları ve el ele kolajları hazırlar.',
                   'fikirler': ['Hayal bulutu: Bulutun içine daha iyi bir dünya için hayalini yaz ya da çiz.',
                                'El ele kolajı: Farklı ten renklerindeki elleri kes, bir kalbin çevresine daire olarak yapıştır.',
                                'Barış afişi: Her renkten arkadaşların birlikte oynadığı bir resim çiz.'],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; hayal bulutu, eller, kalp ve barış güvercini var. Konuşmayı '
                            '"Senin hayalin ne?" sorusuyla açın.'},
            'en': {'slug': 'martin-luther-king-jr-day', 'ad': 'Martin Luther King Jr. Day',
                   'h1': 'MLK Day activities: free dream cloud, hands collage and coloring page',
                   'tarih_metni': 'Third Monday of January (January 18, 2027)',
                   'aciklama': 'Free MLK Day printables for kids: "I have a dream" cloud poster, hands in many skin tones '
                               'and hearts to cut and glue, and a peace coloring page.',
                   'giris': 'On the third Monday of January, schools in the United States honor equality and peace. '
                            'Children write their own dreams in clouds and make hand-in-hand collages.',
                   'fikirler': ['Dream cloud: Write or draw your dream for a kinder world inside the cloud.',
                                'Hands collage: Cut out the hands in many skin tones and glue them in a circle around a heart.',
                                'Peace poster: Draw friends of every color playing together.'],
                   'ipucu': 'There are no portraits on these pages: a dream cloud, hands, hearts and a peace dove. '
                            'Start the talk with one question: "What is your dream?"'},
            'es': {'slug': 'dia-de-martin-luther-king', 'ad': 'Día de Martin Luther King Jr.',
                   'h1': 'Día de Martin Luther King: nube de sueños, collage de manos y dibujo (gratis)',
                   'tarih_metni': 'Tercer lunes de enero (18 de enero de 2027)',
                   'aciklama': 'Hojas gratis para el Día de Martin Luther King: cartel de nube de sueños, manos de muchos '
                               'tonos de piel y corazones para recortar, y un dibujo de paz para colorear.',
                   'giris': 'El tercer lunes de enero, las escuelas de Estados Unidos recuerdan la igualdad y la paz. '
                            'Los niños escriben sus sueños en nubes y hacen collages de manos unidas.',
                   'fikirler': ['Nube de sueños: escribe o dibuja tu sueño para un mundo más amable.',
                                'Collage de manos: recorta las manos de muchos tonos de piel y pégalas en círculo alrededor de un corazón.',
                                'Cartel de paz: dibuja amigos de todos los colores jugando juntos.'],
                   'ipucu': 'En estas hojas no hay retratos: una nube de sueños, manos, corazones y una paloma de la paz. '
                            'Empiecen con una pregunta: "¿Cuál es tu sueño?"'},
        },
    },
    {
        'slug': 'hindistan-cumhuriyet-gunu', 'tarih': '2027-01-26', 'ulkeler': ['IN'],
        'metin': {
            'tr': {'slug': 'hindistan-cumhuriyet-gunu', 'ad': 'Hindistan: Cumhuriyet Günü',
                   'h1': 'Hindistan Cumhuriyet Günü: üç renkli kolaj, afiş ve boyama (ücretsiz)', 'tarih_metni': '26 Ocak',
                   'aciklama': 'Hindistan 26 Ocak okul ödevi için ücretsiz kâğıtlar: anıt ve uçurtmalı boyama sayfası, afiş '
                               'şablonu, üç renkli bayrak ve uçurtma kolaj parçaları.',
                   'giris': "Hindistan'da 26 Ocak Cumhuriyet Günü'dür. Okullarda çocuklar turuncu-beyaz-yeşil bayrak "
                            'kolajları, afişler ve rangoli desenleri hazırlar.',
                   'fikirler': ['Kolaj: Bayrağı, uçurtmaları ve çiçek desenlerini kes, kartona yapıştır.',
                                'Afiş: Üst şeride günün adını yaz, ortaya Hindistan\'dan sevdiğin bir şeyi çiz.',
                                "Boyama: Yeni Delhi'deki anıt kemeri, uçurtmaları ve nilüferleri boya. Nilüfer Hindistan'ın ulusal çiçeğidir."],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; bayrak, anıt, uçurtma ve nilüfer gibi simgeler var. Kolaj '
                            'parçalarını renkli yazıcıdan alın.'},
            'en': {'slug': 'india-republic-day', 'ad': 'Republic Day (India)',
                   'h1': 'India Republic Day activities: free tricolor collage, poster and coloring page',
                   'tarih_metni': '26 January',
                   'aciklama': 'Free printables for the 26 January school project in India: monument and kites coloring '
                               'page, poster template, tricolor flag and kite collage pieces.',
                   'giris': 'India celebrates Republic Day on 26 January. At school, children make saffron, white and '
                            'green flag collages, posters and rangoli patterns.',
                   'fikirler': ['Collage: Cut out the flag, kites and flower patterns and glue them onto card.',
                                'Poster: Write the name of the day on the ribbon and draw something you love about India.',
                                "Coloring: Color the arch monument in New Delhi, the kites and the lotus flowers. The lotus is India's national flower."],
                   'ipucu': 'There are no portraits on these pages, only symbols: the flag, the monument, kites and lotus '
                            'flowers. Print the collage pieces in color.'},
            'hi': {'slug': 'republic-day', 'ad': 'गणतंत्र दिवस',
                   'h1': 'गणतंत्र दिवस: मुफ़्त तिरंगा कोलाज, पोस्टर और रंग भरने का पन्ना', 'tarih_metni': '26 जनवरी',
                   'aciklama': '26 जनवरी के स्कूल प्रोजेक्ट के लिए मुफ़्त पन्ने: स्मारक और पतंगों वाला रंग भरने का पन्ना, '
                               'पोस्टर टेम्पलेट, तिरंगा और पतंगों के कोलाज के टुकड़े।',
                   'giris': '26 जनवरी को भारत गणतंत्र दिवस मनाता है। स्कूलों में बच्चे केसरिया, सफ़ेद और हरे रंग के '
                            'तिरंगा कोलाज, पोस्टर और रंगोली बनाते हैं।',
                   'fikirler': ['कोलाज: तिरंगा, पतंगें और फूलों के डिज़ाइन काटो और कार्ड पर चिपकाओ।',
                                'पोस्टर: पट्टी पर दिन का नाम लिखो और बीच में भारत की कोई प्यारी चीज़ बनाओ।',
                                'रंग भरो: नई दिल्ली के स्मारक, पतंगों और कमल के फूलों में रंग भरो। कमल भारत का राष्ट्रीय फूल है।'],
                   'ipucu': 'इन पन्नों पर किसी व्यक्ति का चित्र नहीं है, सिर्फ़ प्रतीक हैं: तिरंगा, स्मारक, पतंगें और कमल। '
                            'कोलाज के टुकड़े रंगीन छापें।'},
        },
    },
]


def diller(gun):
    return list(gun['metin'])


def tum_diller():
    """Özel gün sayfası olan diller (tr önce)."""
    out = ['tr']
    for gn in GUNLER:
        for d in gn['metin']:
            if d not in out:
                out.append(d)
    return out


def hub_yol(dil):
    return f'/{KLASOR}/' if dil == 'tr' else f'/{dil}/{KOK[dil]}/'


def gun_yol(gun, dil):
    return hub_yol(dil) + gun['metin'][dil]['slug'] + '/'


def dosya_yolu(gun, tur, uzanti):
    return f'/{KLASOR}/{gun["slug"]}/{gun["slug"]}-{tur}{uzanti}'


def sirali(bugun=None):
    """Yaklaşan günler önce, geçmişler sonda."""
    bugun = bugun or datetime.date.today().isoformat()
    return sorted(GUNLER, key=lambda g: (g['tarih'] < bugun, g['tarih']))


def kartlar(dil, renk0=0):
    """Özel günlerin büyük görselli kartları (Hazır Şablonlar'daki buyuk-kart biçimi). Hem özel günler sayfası
    hem Hazır Şablonlar ana sayfası bunu kullanır: iki yerde aynı görünüm."""
    import html
    import ortak
    renkler = ['#F6E2B3', '#DCE8F4', '#F8D9DC', '#DDEBD9', '#E9E0F3', '#FBE3CF']
    U = UI[dil]
    e = html.escape
    out = ''
    for i, g in enumerate(gn for gn in sirali() if dil in gn['metin']):
        m = g['metin'][dil]
        yel = '<span class="yelpaze">' + ''.join(
            f'<img src="{dosya_yolu(g, t, "-kucuk.jpg")}" alt="" width="397" height="561" loading="lazy">'
            for t in ('boyama', 'kolaj', 'afis')) + '</span>'
        out += (f'<li class="buyuk-kart" style="--z: {renkler[(i + renk0) % len(renkler)]}">'
                f'<a class="kapla" href="{gun_yol(g, dil)}" aria-label="{e(m["ad"])}"></a>'
                f'<span class="resim">{yel}</span><span class="yazi"><b>{e(m["ad"])}</b>'
                f'<small>{e(m["tarih_metni"])}</small><span class="acik">{e(m["giris"].split(". ")[0].rstrip(".") + ".")}</span>'
                f'<span class="ac-dugme">{e(U["kart_dugme"])}{ortak.ikon("ok")}</span></span></li>')
    return out


def bant(dil):
    """Hazır Şablonlar ana sayfasında Özel Günler bölümü: başlık, kısa açıklama ve aynı büyük kartlar."""
    import html
    if dil not in tum_diller():
        return ''
    U = UI[dil]
    return (f'<section id="ozel-gunler" class="tur-grup"><h2>{html.escape(U["menu"])}</h2>'
            f'<p>{html.escape(U["bant_p"])}</p>\n<ul class="buyuk-izgara">{kartlar(dil)}</ul></section>\n')
