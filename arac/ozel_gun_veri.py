"""Özel günler (ülkelerin okul ödevi günleri): metinler ve adresler.

Plan ve takvim: https://claude.ai/artifact/TuE4WzqgN6eKjhGfF8FyQn (14 Aralık 2026).
Kural (Oguz): siyasi ya da dinî kişilerin portresi yok; bayrak, anıt, çiçek ve simgeler. Dinî bayramlar burada yok.
Yeni gün eklemek: GUNLER'e bir sözlük ekle, ozel_gun_cizim2.kayit içinde KAGITLAR'a dört kâğıt işlevini yaz, `python3 arac/ozel_gun.py`.
Sayfa yalnız gunun 'diller' listesindeki dillerde açılır (tr her zaman var). Çeviriler yapay zekâ işi.
"""
import datetime

KLASOR = 'ozel-gunler'
KOK = {'tr': KLASOR, 'en': 'special-days', 'es': 'dias-especiales', 'fr': 'jours-speciaux',
       'pt': 'datas-comemorativas', 'ru': 'special-days', 'zh': 'special-days', 'hi': 'special-days',
       'bn': 'special-days', 'ar': 'special-days', 'ur': 'special-days'}
TURLER = ['boyama', 'afis', 'kolaj', 'odev']

UI = {
    'tr': {'menu': 'Özel Günler', 'kok_ad': 'Özel günler',
           'h1': 'Özel gün ödevleri: ücretsiz kolaj, afiş, boyama ve ödev kâğıdı',
           'aciklama': 'Özel günler için okul ödevi kâğıtları: boyama sayfası, afiş şablonu, kesip yapıştırmalık '
                       'renkli kolaj parçaları ve çiz-yaz ödev kâğıdı. Ücretsiz A4 PDF.',
           'giris': 'Okulun özel gün ödevi için hazır kâğıtlar. Her gün için dört sayfa: boyama sayfası, afiş şablonu, '
                    'kesip yapıştırmalık renkli kolaj parçaları ve çiz-yaz ödev kâğıdı. Ücretsiz, kayıt yok.',
           'tarih': 'Tarih', 'odev_h2': 'Ödev fikirleri', 'kagitlar_h2': 'Bu gün için 4 kâğıt',
           'diger_h2': 'Diğer özel günler', 'kart_dugme': '4 kâğıt', 'hepsi_pdf': 'Dört kâğıdı tek PDF olarak indir',
           'bant_h2': 'Özel gün ödevleri', 'bant_p': 'Özel günler için kolaj, afiş, boyama ve çiz-yaz ödev kâğıtları.',
           'kagit': {'boyama': ('Boyama sayfası', 'Siyah beyaz yazdır, boya.'),
                     'afis': ('Afiş şablonu', 'Üst şeride başlığı yaz, ortaya resmini çiz.'),
                     'kolaj': ('Kolaj parçaları', 'Renkli yazdır, kes, kartona yapıştır.'),
                     'odev': ('Ödev kâğıdı', 'Üstteki çerçeveye resmini çiz, alttaki çizgilere birkaç cümle yaz.')}},
    'en': {'menu': 'Special Days', 'kok_ad': 'Special days',
           'h1': 'Special day activities: free collage, poster, coloring and homework pages',
           'aciklama': 'School project printables for national and cultural days around the world: coloring page, '
                       'poster template, cut-and-glue color collage pieces and a draw-and-write homework page. Free A4 PDF.',
           'giris': 'Ready-made printables for school special-day projects. Four pages for each day: a coloring page, '
                    'a poster template, color collage pieces to cut and glue, and a draw-and-write homework page. Free, no sign-up.',
           'tarih': 'Date', 'odev_h2': 'Project ideas', 'kagitlar_h2': '4 printables for this day',
           'diger_h2': 'Other special days', 'kart_dugme': '4 printables', 'hepsi_pdf': 'Download all four as one PDF',
           'bant_h2': 'Special day projects', 'bant_p': 'Collage, poster, coloring and homework printables for special days.',
           'kagit': {'boyama': ('Coloring page', 'Print in black and white and color it in.'),
                     'afis': ('Poster template', 'Write the title on the ribbon and draw in the middle.'),
                     'kolaj': ('Collage pieces', 'Print in color, cut out and glue onto card.'),
                     'odev': ('Homework page', 'Draw your picture in the frame and write a few sentences on the lines.')}},
    'es': {'menu': 'Días Especiales', 'kok_ad': 'Días especiales',
           'h1': 'Actividades para días especiales: collage, cartel, dibujos para colorear y hoja de tarea gratis',
           'aciklama': 'Hojas para tareas escolares de días especiales: dibujo para colorear, plantilla de cartel y '
                       'piezas de collage a color para recortar y pegar, y hoja de tarea para dibujar y escribir. PDF A4 gratis.',
           'giris': 'Hojas listas para la tarea escolar de días especiales. Cuatro páginas por día: dibujo para colorear, '
                    'plantilla de cartel, piezas de collage a color y hoja para dibujar y escribir. Gratis, sin registro.',
           'tarih': 'Fecha', 'odev_h2': 'Ideas para la tarea', 'kagitlar_h2': '4 hojas para este día',
           'diger_h2': 'Otros días especiales', 'kart_dugme': '4 hojas', 'hepsi_pdf': 'Descarga las cuatro en un PDF',
           'bant_h2': 'Tareas de días especiales', 'bant_p': 'Collage, cartel, dibujos y hojas de tarea para días especiales.',
           'kagit': {'boyama': ('Dibujo para colorear', 'Imprime en blanco y negro y colorea.'),
                     'afis': ('Plantilla de cartel', 'Escribe el título en la cinta y dibuja en el centro.'),
                     'kolaj': ('Piezas de collage', 'Imprime en color, recorta y pega en cartulina.'),
                     'odev': ('Hoja de tarea', 'Dibuja en el marco y escribe unas frases en las líneas.')}},
    'hi': {'menu': 'विशेष दिन', 'kok_ad': 'विशेष दिन',
           'h1': 'विशेष दिनों की गतिविधियाँ: मुफ़्त कोलाज, पोस्टर, रंग भरने और होमवर्क के पन्ने',
           'aciklama': 'विशेष दिनों के स्कूल प्रोजेक्ट के लिए पन्ने: रंग भरने का पन्ना, पोस्टर टेम्पलेट और काटकर '
                       'चिपकाने वाले रंगीन कोलाज के टुकड़े और चित्र बनाकर लिखने वाला होमवर्क पन्ना। मुफ़्त A4 PDF।',
           'giris': 'स्कूल के विशेष दिन के प्रोजेक्ट के लिए तैयार पन्ने। हर दिन के लिए चार पन्ने: रंग भरने का पन्ना, '
                    'पोस्टर टेम्पलेट, रंगीन कोलाज के टुकड़े और चित्र बनाकर लिखने वाला पन्ना। मुफ़्त, बिना साइन-अप।',
           'tarih': 'तारीख़', 'odev_h2': 'प्रोजेक्ट के विचार', 'kagitlar_h2': 'इस दिन के लिए 4 पन्ने',
           'diger_h2': 'दूसरे विशेष दिन', 'kart_dugme': '4 पन्ने', 'hepsi_pdf': 'चारों पन्ने एक PDF में डाउनलोड करें',
           'bant_h2': 'विशेष दिनों के प्रोजेक्ट', 'bant_p': 'विशेष दिनों के लिए कोलाज, पोस्टर, रंग भरने और होमवर्क के पन्ने।',
           'kagit': {'boyama': ('रंग भरने का पन्ना', 'काले-सफ़ेद में छापो और रंग भरो।'),
                     'afis': ('पोस्टर टेम्पलेट', 'ऊपर की पट्टी पर शीर्षक लिखो, बीच में चित्र बनाओ।'),
                     'kolaj': ('कोलाज के टुकड़े', 'रंगीन छापो, काटो और कार्ड पर चिपकाओ।'),
                     'odev': ('होमवर्क पन्ना', 'फ़्रेम में चित्र बनाओ और लाइनों पर कुछ वाक्य लिखो।')}},
    'ur': {'menu': 'خاص دن', 'kok_ad': 'خاص دن',
           'h1': 'خاص دنوں کی سرگرمیاں: مفت کولاژ، پوسٹر، رنگ بھرنے اور ہوم ورک کے صفحات',
           'aciklama': 'خاص دنوں کے اسکول پروجیکٹ کے لیے صفحات: رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ اور کاٹ کر '
                       'چپکانے والے رنگین کولاژ کے ٹکڑے اور تصویر بنا کر لکھنے والا ہوم ورک صفحہ۔ مفت A4 PDF۔',
           'giris': 'اسکول کے خاص دن کے پروجیکٹ کے لیے تیار صفحات۔ ہر دن کے لیے چار صفحات: رنگ بھرنے کا صفحہ، '
                    'پوسٹر ٹیمپلیٹ، رنگین کولاژ کے ٹکڑے اور تصویر بنا کر لکھنے والا صفحہ۔ مفت، بغیر رجسٹریشن۔',
           'tarih': 'تاریخ', 'odev_h2': 'پروجیکٹ کے خیالات', 'kagitlar_h2': 'اس دن کے لیے 4 صفحات',
           'diger_h2': 'دوسرے خاص دن', 'kart_dugme': '4 صفحات', 'hepsi_pdf': 'چاروں صفحات ایک PDF میں ڈاؤن لوڈ کریں',
           'bant_h2': 'خاص دنوں کے پروجیکٹ', 'bant_p': 'خاص دنوں کے لیے کولاژ، پوسٹر، رنگ بھرنے اور ہوم ورک کے صفحات۔',
           'kagit': {'boyama': ('رنگ بھرنے کا صفحہ', 'بلیک اینڈ وائٹ پرنٹ کریں اور رنگ بھریں۔'),
                     'afis': ('پوسٹر ٹیمپلیٹ', 'اوپر کی پٹی پر عنوان لکھیں، درمیان میں تصویر بنائیں۔'),
                     'kolaj': ('کولاژ کے ٹکڑے', 'رنگین پرنٹ کریں، کاٹیں اور کارڈ پر چپکائیں۔'),
                     'odev': ('ہوم ورک صفحہ', 'فریم میں تصویر بنائیں اور لکیروں پر چند جملے لکھیں۔')}},
    'zh': {'menu': '节日手工', 'kok_ad': '节日手工',
           'h1': '节日手工作业：免费拼贴、海报、涂色和作业纸',
           'aciklama': '各国节日的学校手工作业纸：涂色页、海报模板、可剪贴的彩色拼贴素材和画画写字作业纸。免费A4 PDF。',
           'giris': '为学校节日作业准备的现成纸张。每个节日四页：涂色页、海报模板、可剪贴的彩色拼贴素材和画画写字作业纸。免费，无需注册。',
           'tarih': '日期', 'odev_h2': '作业创意', 'kagitlar_h2': '这个节日的4张纸',
           'diger_h2': '其他节日', 'kart_dugme': '4张纸', 'hepsi_pdf': '把四张纸下载为一个PDF',
           'bant_h2': '节日手工作业', 'bant_p': '节日用的拼贴、海报、涂色和作业纸。',
           'kagit': {'boyama': ('涂色页', '用黑白打印，然后涂色。'),
                     'afis': ('海报模板', '在上面的彩带上写标题，在中间画画。'),
                     'kolaj': ('拼贴素材', '彩色打印，剪下来，贴在卡纸上。'),
                     'odev': ('作业纸', '在上面的框里画画，在下面的线上写几句话。')}},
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
    {
        'slug': 'cin-bahar-bayrami', 'tarih': '2027-02-06', 'ulkeler': ['CN', 'TW', 'HK', 'SG', 'MY'],
        'metin': {
            'tr': {'slug': 'cin-bahar-bayrami', 'ad': 'Çin Bahar Bayramı (Ay Yeni Yılı)',
                   'h1': 'Çin Bahar Bayramı: fener, keçi ve erik çiçeği kâğıtları (ücretsiz)',
                   'tarih_metni': '6 Şubat 2027 (Keçi yılı)',
                   'aciklama': 'Çin Yeni Yılı okul ödevi için ücretsiz kâğıtlar: fenerli ve keçili boyama sayfası, afiş '
                               'şablonu, kırmızı fener, kırmızı zarf ve erik çiçeği kolaj parçaları.',
                   'giris': 'Bahar Bayramı, Çin takviminde yeni yılın ilk günüdür ve 2027\'de 6 Şubat\'a denk gelir. '
                            'Evler kırmızı fenerlerle süslenir, çocuklar kırmızı zarf alır; 2027 keçi yılıdır.',
                   'fikirler': ['Kolaj: Fenerleri, kırmızı zarfları ve erik dallarını kes, kartona bayram süsü gibi diz.',
                                'Afiş: Üst şeride yeni yıl dileğini yaz, ortaya keçi yılının resmini çiz.',
                                'Boyama: Fenerleri kırmızı ve altın sarısına, erik çiçeklerini pembeye boya. Kırmızı bu bayramda şans rengidir.'],
                   'ipucu': 'Kâğıtlarda yazı yok, yalnız fener, Çin düğümü, kırmızı zarf, erik çiçeği ve keçi var. '
                            'Kolaj parçalarını renkli yazıcıdan alın; zarfları gerçekten katlayıp içine küçük bir resim koyabilirsiniz.'},
            'en': {'slug': 'chinese-new-year', 'ad': 'Chinese New Year (Spring Festival)',
                   'h1': 'Chinese New Year activities: free lantern, goat and plum blossom printables',
                   'tarih_metni': '6 February 2027 (Year of the Goat)',
                   'aciklama': 'Free Chinese New Year printables for kids: lantern and goat coloring page, poster template, '
                               'and red lantern, red envelope and plum blossom collage pieces.',
                   'giris': 'The Spring Festival is the first day of the Chinese calendar year; in 2027 it falls on 6 February. '
                            'Homes are hung with red lanterns and children receive red envelopes. 2027 is the Year of the Goat.',
                   'fikirler': ['Collage: Cut out the lanterns, red envelopes and plum branches and arrange them on card like festival decorations.',
                                'Poster: Write a New Year wish on the ribbon and draw the Year of the Goat in the middle.',
                                'Coloring: Color the lanterns red and gold and the plum blossoms pink. Red is the lucky color of the festival.'],
                   'ipucu': 'There is no text on these pages, only lanterns, a Chinese knot, red envelopes, plum blossoms and a goat. '
                            'Print the collage pieces in color; children can fold the envelopes and slip a tiny drawing inside.'},
            'zh': {'slug': 'chinese-new-year', 'ad': '春节',
                   'h1': '春节手工：免费灯笼、山羊和梅花涂色与拼贴纸',
                   'tarih_metni': '2027年2月6日（羊年）',
                   'aciklama': '春节学校手工作业免费纸张：灯笼和山羊涂色页、海报模板，以及红灯笼、红包和梅花拼贴素材。',
                   'giris': '春节是农历新年的第一天，2027年是2月6日。家家户户挂起红灯笼，孩子们收到红包。2027年是羊年。',
                   'fikirler': ['拼贴：剪下灯笼、红包和梅花枝，像节日装饰一样贴在卡纸上。',
                                '海报：在彩带上写下新年愿望，在中间画一幅羊年的画。',
                                '涂色：把灯笼涂成红色和金色，把梅花涂成粉色。红色是春节的吉祥色。'],
                   'ipucu': '纸上没有文字，只有灯笼、中国结、红包、梅花和山羊。拼贴素材请用彩色打印；孩子们可以把红包折起来，在里面放一张小画。'},
        },
    },
    {
        'slug': 'istiklal-marsinin-kabulu', 'tarih': '2027-03-12', 'ulkeler': ['TR'],
        'metin': {
            'tr': {'slug': 'istiklal-marsinin-kabulu', 'ad': "12 Mart: İstiklal Marşı'nın Kabulü",
                   'h1': "12 Mart İstiklal Marşı'nın Kabulü: kolaj, afiş, boyama ve ödev kâğıdı (ücretsiz)",
                   'tarih_metni': '12 Mart',
                   'aciklama': "12 Mart İstiklal Marşı'nın Kabulü ve Mehmet Akif Ersoy'u Anma Günü ödevi için ücretsiz "
                               'kâğıtlar: bayraklı boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'giris': "12 Mart 1921'de İstiklal Marşı Meclis'te kabul edildi. Okullarda bu hafta marş okunur, "
                            'bayraklı panolar ve şiir köşeleri hazırlanır.',
                   'fikirler': ['Kolaj: Bayrakları, yıldızları ve lâleleri kesin, kartona bir sınıf panosu gibi yapıştırın.',
                                'Afiş: Üst şeride günün adını yazın, ortaya marşı dinlerken aklınıza gelen resmi çizin.',
                                'Boyama: Bayrağı, açık kitabı ve tüy kalemi boyayın.',
                                "Ödev kâğıdı: Marşın sevdiğiniz bir dizesini çizin, alt çizgilere neden sevdiğinizi yazın."],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; bayrak, kitap ve tüy kalem gibi simgeler var. Kolaj parçalarını '
                            'renkli yazıcıdan alın; siyah beyaz alırsanız çocuk önce boyayıp sonra kessin.'},
        },
    },
    {
        'slug': '23-nisan-cocuk-bayrami', 'tarih': '2027-04-23', 'ulkeler': ['TR'],
        'metin': {
            'tr': {'slug': '23-nisan-cocuk-bayrami', 'ad': '23 Nisan Ulusal Egemenlik ve Çocuk Bayramı',
                   'h1': '23 Nisan Çocuk Bayramı: kolaj, afiş, boyama ve ödev kâğıdı (ücretsiz)', 'tarih_metni': '23 Nisan',
                   'aciklama': '23 Nisan Ulusal Egemenlik ve Çocuk Bayramı ödevi için ücretsiz kâğıtlar: ilk Meclis binalı '
                               'boyama sayfası, afiş şablonu, çocuk ve balon kolaj parçaları, çiz-yaz ödev kâğıdı.',
                   'giris': "23 Nisan 1920'de Ankara'da Meclis açıldı. Bu gün dünyada çocuklara armağan edilen ilk bayramdır; "
                            'okullarda gösteriler, panolar ve el işleri hazırlanır.',
                   'fikirler': ['Kolaj: El ele tutuşan çocukları kesip kartona dizin, üstüne balon ve flamaları yapıştırın.',
                                'Afiş: Üst şeride "23 Nisan" yazın, ortaya bayramda yapmak istediğiniz şeyi çizin.',
                                "Boyama: Ankara'daki ilk Meclis binasını, çocukları, uçurtmayı ve balonları boyayın.",
                                'Ödev kâğıdı: Bayramda en çok sevdiğiniz anı çizin, alt çizgilere birkaç cümleyle anlatın.'],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; bayrak, ilk Meclis binası, çocuklar ve balonlar var. Kolaj '
                            'parçalarını renkli yazıcıdan alın; siyah beyaz alırsanız çocuk önce boyayıp sonra kessin.'},
            'en': {'slug': 'national-sovereignty-and-childrens-day', 'ad': "National Sovereignty and Children's Day (Türkiye)",
                   'h1': "Children's Day in Türkiye (23 April): free collage, poster, coloring and homework pages",
                   'tarih_metni': '23 April',
                   'aciklama': "Free printables for 23 April, Türkiye's National Sovereignty and Children's Day: coloring page "
                               'with the first parliament building, poster template, children and balloon collage pieces, '
                               'and a draw-and-write homework page.',
                   'giris': "On 23 April 1920 Türkiye's parliament first met in Ankara. The day was given to children and "
                            'is celebrated with school shows, posters and crafts, often with children from other countries.',
                   'fikirler': ['Collage: Cut out the children holding hands, line them up on card and add balloons and bunting.',
                                'Poster: Write "23 April" on the ribbon and draw what you would like to do on the day.',
                                'Coloring: Color the first parliament building in Ankara, the children, the kite and the balloons.',
                                'Homework page: Draw your favorite moment of the day and write a few sentences about it.'],
                   'ipucu': 'There are no portraits on these pages, only the flag, the first parliament building, children '
                            'and balloons. Print the collage pieces in color; in black and white, color them first and then cut.'},
        },
    },
    {
        'slug': '29-ekim-cumhuriyet-bayrami', 'tarih': '2027-10-29', 'ulkeler': ['TR'],
        'metin': {
            'tr': {'slug': '29-ekim-cumhuriyet-bayrami', 'ad': '29 Ekim Cumhuriyet Bayramı',
                   'h1': '29 Ekim Cumhuriyet Bayramı: kolaj, afiş, boyama ve ödev kâğıdı (ücretsiz)', 'tarih_metni': '29 Ekim',
                   'aciklama': '29 Ekim Cumhuriyet Bayramı ödevi için ücretsiz kâğıtlar: bayraklı ve fenerli boyama sayfası, '
                               'afiş şablonu, bayrak, fener ve havai fişek kolaj parçaları, çiz-yaz ödev kâğıdı.',
                   'giris': "29 Ekim 1923'te Cumhuriyet ilan edildi. Okullarda bayrak panoları, fener alayı fenerleri "
                            've kutlama afişleri hazırlanır.',
                   'fikirler': ['Kolaj: Bayrakları, fenerleri ve havai fişeği kesin, kartona bir kutlama gecesi gibi yapıştırın.',
                                'Afiş: Üst şeride "Cumhuriyet Bayramımız kutlu olsun" yazın, ortaya kutlamayı çizin.',
                                'Boyama: Bayrağı, flamaları, fener alayını ve havai fişekleri boyayın.',
                                'Ödev kâğıdı: Fener alayını ya da okuldaki töreni çizin, alt çizgilere neler yaptığınızı yazın.'],
                   'ipucu': 'Kâğıtlarda kişi portresi yok; bayrak, fener ve havai fişek gibi simgeler var. Kolaj parçalarını '
                            'renkli yazıcıdan alın; siyah beyaz alırsanız çocuk önce boyayıp sonra kessin.'},
        },
    },
    {
        'slug': 'ogretmenler-gunu', 'tarih': '2027-11-24', 'ulkeler': ['TR'],
        'metin': {
            'tr': {'slug': 'ogretmenler-gunu', 'ad': '24 Kasım Öğretmenler Günü',
                   'h1': '24 Kasım Öğretmenler Günü: kolaj, afiş, boyama ve ödev kâğıdı (ücretsiz)', 'tarih_metni': '24 Kasım',
                   'aciklama': '24 Kasım Öğretmenler Günü için ücretsiz kâğıtlar: kara tahtalı boyama sayfası, afiş şablonu, '
                               'elma, kitap ve çiçek kolaj parçaları, öğretmene çiz-yaz kartı.',
                   'giris': "Türkiye'de 24 Kasım Öğretmenler Günü'dür. Çocuklar öğretmenlerine resim, kart ve kendi "
                            'yaptıkları küçük hediyeler verir.',
                   'fikirler': ['Kolaj: Kara tahtayı, elmaları ve çiçekleri kesin, kartona yapıştırıp öğretmeninize kart yapın.',
                                'Afiş: Üst şeride "Öğretmenim, iyi ki varsın" yazın, ortaya sınıfınızı çizin.',
                                'Boyama: Kara tahtayı, kitapları, elmayı ve çiçek buketini boyayın.',
                                'Ödev kâğıdı: Öğretmeninizle bir anınızı çizin, alt çizgilere ona teşekkür mektubu yazın.'],
                   'ipucu': 'Ödev kâğıdı katlanıp kart olarak verilebilir. Kolaj parçalarını renkli yazıcıdan alın; siyah '
                            'beyaz alırsanız çocuk önce boyayıp sonra kessin.'},
        },
    },
]

# Eski günlere ödev kâğıdı fikri (4. kâğıt)
_ODEV_FIKRI = {
    'tr': 'Ödev kâğıdı: Üstteki çerçeveye günün resmini çizin, alt çizgilere bu günü birkaç cümleyle anlatın.',
    'en': 'Homework page: Draw the day in the frame and write a few sentences about it on the lines.',
    'es': 'Hoja de tarea: Dibuja el día en el marco y escribe unas frases sobre él en las líneas.',
    'hi': 'होमवर्क पन्ना: फ़्रेम में इस दिन का चित्र बनाओ और लाइनों पर इसके बारे में कुछ वाक्य लिखो।',
    'ur': 'ہوم ورک صفحہ: فریم میں اس دن کی تصویر بنائیں اور لکیروں پر اس کے بارے میں چند جملے لکھیں۔',
    'zh': '作业纸：在框里画出这个节日，在线上写几句关于它的话。',
}
for _g in GUNLER:
    for _d, _m in _g['metin'].items():
        if len(_m['fikirler']) == 3:
            _m['fikirler'].append(_ODEV_FIKRI[_d])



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
