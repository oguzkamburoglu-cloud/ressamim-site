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
    'fr': {   'aciklama': 'Fiches pour les projets d’école des jours spéciaux : coloriage, modèle d’affiche, pièces de collage '
                'en couleur à découper et à coller, et fiche pour dessiner et écrire. PDF A4 gratuit.',
    'bant_h2': 'Projets des jours spéciaux',
    'bant_p': 'Collage, affiche, coloriage et fiches de devoir pour les jours spéciaux.',
    'diger_h2': 'Autres jours spéciaux',
    'giris': 'Des fiches prêtes pour les projets d’école des jours spéciaux. Quatre pages par jour : un coloriage, '
             'un modèle d’affiche, des pièces de collage en couleur et une fiche pour dessiner et écrire. Gratuit, '
             'sans inscription.',
    'h1': 'Activités pour les jours spéciaux : collage, affiche, coloriage et fiche de devoir gratuits',
    'hepsi_pdf': 'Télécharger les quatre en un PDF',
    'kagit': {   'afis': ('Modèle d’affiche', 'Écris le titre sur le ruban et dessine au milieu.'),
                 'boyama': ('Coloriage', 'Imprime en noir et blanc et colorie.'),
                 'kolaj': ('Pièces de collage', 'Imprime en couleur, découpe et colle sur du carton.'),
                 'odev': ('Fiche de devoir', 'Dessine dans le cadre et écris quelques phrases sur les lignes.')},
    'kagitlar_h2': '4 fiches pour ce jour',
    'kart_dugme': '4 fiches',
    'kok_ad': 'Jours spéciaux',
    'menu': 'Jours spéciaux',
    'odev_h2': 'Idées de projet',
    'tarih': 'Date'},
    'pt': {   'aciklama': 'Folhas para trabalhos escolares de datas comemorativas: desenho para colorir, modelo de cartaz, '
                'peças de colagem coloridas para recortar e colar e folha para desenhar e escrever. PDF A4 grátis.',
    'bant_h2': 'Trabalhos de datas comemorativas',
    'bant_p': 'Colagem, cartaz, desenho para colorir e folhas de tarefa para datas comemorativas.',
    'diger_h2': 'Outras datas comemorativas',
    'giris': 'Folhas prontas para os trabalhos escolares de datas comemorativas. Quatro páginas por data: desenho '
             'para colorir, modelo de cartaz, peças de colagem coloridas e folha para desenhar e escrever. Grátis, '
             'sem cadastro.',
    'h1': 'Atividades para datas comemorativas: colagem, cartaz, desenho para colorir e folha de tarefa grátis',
    'hepsi_pdf': 'Baixe as quatro em um PDF',
    'kagit': {   'afis': ('Modelo de cartaz', 'Escreva o título na faixa e desenhe no meio.'),
                 'boyama': ('Desenho para colorir', 'Imprima em preto e branco e pinte.'),
                 'kolaj': ('Peças de colagem', 'Imprima colorido, recorte e cole em cartolina.'),
                 'odev': ('Folha de tarefa', 'Desenhe no quadro e escreva algumas frases nas linhas.')},
    'kagitlar_h2': '4 folhas para esta data',
    'kart_dugme': '4 folhas',
    'kok_ad': 'Datas comemorativas',
    'menu': 'Datas Comemorativas',
    'odev_h2': 'Ideias de trabalho',
    'tarih': 'Data'},
    'ru': {   'aciklama': 'Листы для школьных заданий к праздникам: раскраска, шаблон плаката, цветные детали коллажа, которые '
                'нужно вырезать и наклеить, и лист «нарисуй и напиши». Бесплатный PDF A4.',
    'bant_h2': 'Задания к праздникам',
    'bant_p': 'Коллаж, плакат, раскраска и листы для заданий к праздникам.',
    'diger_h2': 'Другие праздники',
    'giris': 'Готовые листы для школьных заданий к праздникам. Для каждого праздника четыре страницы: раскраска, '
             'шаблон плаката, цветные детали коллажа и лист «нарисуй и напиши». Бесплатно, без регистрации.',
    'h1': 'Поделки к праздникам: бесплатные коллаж, плакат, раскраска и лист для задания',
    'hepsi_pdf': 'Скачать все четыре одним PDF',
    'kagit': {   'afis': ('Шаблон плаката', 'Напиши заголовок на ленте и нарисуй картинку в середине.'),
                 'boyama': ('Раскраска', 'Распечатай в чёрно-белом цвете и раскрась.'),
                 'kolaj': ('Детали коллажа', 'Распечатай в цвете, вырежи и наклей на картон.'),
                 'odev': (   'Лист для задания',
                             'Нарисуй картинку в рамке и напиши несколько предложений на строчках.')},
    'kagitlar_h2': '4 листа к этому празднику',
    'kart_dugme': '4 листа',
    'kok_ad': 'Праздники',
    'menu': 'Праздники',
    'odev_h2': 'Идеи для задания',
    'tarih': 'Дата'},
    'bn': {   'aciklama': 'বিশেষ দিনের স্কুল প্রজেক্টের পাতা: রং করার পাতা, পোস্টার টেমপ্লেট, কেটে আঠা দিয়ে লাগানোর রঙিন '
                'কোলাজের টুকরো আর ছবি এঁকে লেখার হোমওয়ার্ক পাতা। বিনামূল্যে A4 PDF।',
    'bant_h2': 'বিশেষ দিনের প্রজেক্ট',
    'bant_p': 'বিশেষ দিনের জন্য কোলাজ, পোস্টার, রং করার আর হোমওয়ার্ক পাতা।',
    'diger_h2': 'অন্যান্য বিশেষ দিন',
    'giris': 'স্কুলের বিশেষ দিনের প্রজেক্টের জন্য তৈরি পাতা। প্রতিটি দিনের জন্য চারটি পাতা: রং করার পাতা, পোস্টার '
             'টেমপ্লেট, রঙিন কোলাজের টুকরো আর ছবি এঁকে লেখার পাতা। বিনামূল্যে, নিবন্ধন ছাড়াই।',
    'h1': 'বিশেষ দিনের কাজ: বিনামূল্যে কোলাজ, পোস্টার, রং করার পাতা আর হোমওয়ার্ক পাতা',
    'hepsi_pdf': 'চারটি পাতা একটি PDF-এ ডাউনলোড করুন',
    'kagit': {   'afis': ('পোস্টার টেমপ্লেট', 'ওপরের ফিতায় শিরোনাম লেখো, মাঝখানে ছবি আঁকো।'),
                 'boyama': ('রং করার পাতা', 'সাদা-কালোয় প্রিন্ট করে রং করো।'),
                 'kolaj': ('কোলাজের টুকরো', 'রঙিন প্রিন্ট করো, কেটে কার্ডে লাগাও।'),
                 'odev': ('হোমওয়ার্ক পাতা', 'ফ্রেমে ছবি আঁকো আর লাইনে কয়েকটি বাক্য লেখো।')},
    'kagitlar_h2': 'এই দিনের জন্য ৪টি পাতা',
    'kart_dugme': '৪টি পাতা',
    'kok_ad': 'বিশেষ দিন',
    'menu': 'বিশেষ দিন',
    'odev_h2': 'প্রজেক্টের ভাবনা',
    'tarih': 'তারিখ'},
    'ar': {   'aciklama': 'أوراق للواجبات المدرسية في المناسبات الخاصة: صفحة تلوين، وقالب ملصق، وقطع كولاج ملونة للقص واللصق، '
                'وورقة ارسم واكتب. ملف PDF مجاني بمقاس A4.',
    'bant_h2': 'واجبات المناسبات الخاصة',
    'bant_p': 'كولاج وملصق وتلوين وأوراق واجب للمناسبات الخاصة.',
    'diger_h2': 'مناسبات أخرى',
    'giris': 'أوراق جاهزة لواجبات المدرسة في المناسبات الخاصة. أربع صفحات لكل مناسبة: صفحة تلوين، وقالب ملصق، وقطع '
             'كولاج ملونة، وورقة ارسم واكتب. مجانًا ومن دون تسجيل.',
    'h1': 'أنشطة المناسبات الخاصة: كولاج وملصق وصفحة تلوين وورقة واجب مجانية',
    'hepsi_pdf': 'نزّل الأوراق الأربع في ملف PDF واحد',
    'kagit': {   'afis': ('قالب ملصق', 'اكتب العنوان على الشريط وارسم في الوسط.'),
                 'boyama': ('صفحة تلوين', 'اطبعها بالأبيض والأسود ولوّنها.'),
                 'kolaj': ('قطع الكولاج', 'اطبعها ملونة وقصها والصقها على كرتون.'),
                 'odev': ('ورقة الواجب', 'ارسم في الإطار واكتب بضع جمل على السطور.')},
    'kagitlar_h2': '4 أوراق لهذه المناسبة',
    'kart_dugme': '4 أوراق',
    'kok_ad': 'مناسبات خاصة',
    'menu': 'مناسبات خاصة',
    'odev_h2': 'أفكار للواجب',
    'tarih': 'التاريخ'},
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
    {   'metin': {   'ar': {   'aciklama': 'أوراق مجانية لرأس السنة: صفحة تلوين لساعة منتصف الليل والألعاب النارية، '
                                           'وقالب ملصق، وقطع كولاج للبالونات والساعة والأطفال المحتفلين، وورقة واجب.',
                               'ad': 'رأس السنة الميلادية (1 يناير)',
                               'fikirler': [   'كولاج: قص الساعة والألعاب النارية والبالونات والأطفال، والصقها على كرتون '
                                               'كأنها مشهد احتفال.',
                                               'ملصق: اكتب أمنيتك للعام الجديد على الشريط، وارسم في الوسط شيئًا تريد أن '
                                               'تفعله هذا العام.',
                                               'تلوين: لوّن الألعاب النارية بألوان زاهية والسماء بالأزرق الداكن؛ عقربا '
                                               'الساعة يشيران إلى منتصف الليل.'],
                               'giris': 'تبدأ السنة الجديدة في 1 يناير؛ وفي أنحاء العالم حين تشير الساعة إلى منتصف الليل '
                                        'تضيء السماء بالألعاب النارية. وهي فرصة جميلة للأطفال ليتذكروا العام الماضي '
                                        'ويتمنوا أمنية للعام الجديد.',
                               'h1': 'أنشطة رأس السنة للأطفال: أوراق مجانية للساعة والألعاب النارية والبالونات',
                               'ipucu': 'لا توجد في الأوراق كتابة ولا أرقام، بل ساعة وألعاب نارية وبالونات وقصاصات ملونة '
                                        'وأطفال يحتفلون. ويمكن للطفل أن يكتب في ورقة الواجب "أجمل لحظة في العام الماضي" '
                                        'أو "أمنيتي للعام الجديد".',
                               'slug': 'new-year',
                               'tarih_metni': '1 يناير 2027'},
                     'bn': {   'aciklama': 'ইংরেজি নববর্ষের বিনামূল্যে পাতা: মাঝরাতের ঘড়ি আর আতশবাজির রং করার পাতা, '
                                           'পোস্টার টেমপ্লেট, বেলুন, ঘড়ি আর উৎসব করা শিশুদের কোলাজের টুকরো, আর '
                                           'হোমওয়ার্ক পাতা।',
                               'ad': 'ইংরেজি নববর্ষ (১ জানুয়ারি)',
                               'fikirler': [   'কোলাজ: ঘড়ি, আতশবাজি, বেলুন আর শিশুদের কেটে কার্ডে উৎসবের দৃশ্যের মতো '
                                               'সাজাও।',
                                               'পোস্টার: ফিতায় নতুন বছরের ইচ্ছে লেখো আর মাঝখানে এ বছর যা করতে চাও তা '
                                               'আঁকো।',
                                               'রং করা: আতশবাজি উজ্জ্বল রঙে আর আকাশ গাঢ় নীলে রং করো; ঘড়ির দুটি কাঁটাই '
                                               'মাঝরাত দেখাচ্ছে।'],
                               'giris': 'নতুন বছর শুরু হয় ১ জানুয়ারি; সারা পৃথিবীতে ঘড়ি যখন মাঝরাত দেখায়, আকাশ '
                                        'আতশবাজিতে ঝলমল করে ওঠে। শিশুদের জন্য এটি পেরিয়ে আসা বছর মনে করার আর নতুন বছরের '
                                        'জন্য একটা ইচ্ছে করার সুন্দর সুযোগ।',
                               'h1': 'ইংরেজি নববর্ষের কাজ: ঘড়ি, আতশবাজি আর বেলুনের বিনামূল্যে পাতা',
                               'ipucu': 'পাতায় কোনো লেখা বা সংখ্যা নেই, শুধু ঘড়ি, আতশবাজি, বেলুন, কনফেটি আর উৎসব করা '
                                        'শিশু। হোমওয়ার্ক পাতায় শিশুরা "গত বছরের আমার সেরা মুহূর্ত" বা "নতুন বছরের আমার '
                                        'ইচ্ছে" লিখতে পারে।',
                               'slug': 'new-year',
                               'tarih_metni': '১ জানুয়ারি ২০২৭'},
                     'en': {   'aciklama': 'Free New Year printables for kids: midnight clock and fireworks coloring '
                                           'page, poster template, balloon, clock and celebrating children collage '
                                           'pieces, and a draw-and-write homework page.',
                               'ad': 'New Year (1 January)',
                               'fikirler': [   'Collage: Cut out the clock, fireworks, balloons and children and arrange '
                                               'them on card as a party scene.',
                                               'Poster: Write your New Year wish on the ribbon and draw something you '
                                               'want to do this year in the middle.',
                                               'Coloring: Color the fireworks in bright colors and the sky dark blue; '
                                               'both hands of the clock point to midnight.'],
                               'giris': 'The new year begins on 1 January; all over the world, when the clock strikes '
                                        'midnight, the sky lights up with fireworks. For children, New Year is a lovely '
                                        'chance to remember the past year and make a wish for the next.',
                               'h1': 'New Year activities for kids: free clock, fireworks and balloon printables',
                               'ipucu': 'There is no text or numbers on these pages, only a clock, fireworks, balloons, '
                                        'confetti and celebrating children. On the homework page, children can write "My '
                                        'favorite moment of last year" or "My wish for the new year".',
                               'slug': 'new-year',
                               'tarih_metni': '1 January 2027'},
                     'es': {   'aciklama': 'Hojas gratis de Año Nuevo: dibujo para colorear con reloj de medianoche y '
                                           'fuegos artificiales, plantilla de cartel, piezas de collage de globos, reloj '
                                           'y niños celebrando, y hoja de tarea.',
                               'ad': 'Año Nuevo (1 de enero)',
                               'fikirler': [   'Collage: Recorta el reloj, los fuegos artificiales, los globos y los '
                                               'niños y pégalos en cartulina como una fiesta.',
                                               'Cartel: Escribe tu deseo de Año Nuevo en la cinta y dibuja en el centro '
                                               'algo que quieras hacer este año.',
                                               'Colorear: Pinta los fuegos artificiales con colores vivos y el cielo de '
                                               'azul oscuro; las dos agujas marcan la medianoche.'],
                               'giris': 'El año nuevo empieza el 1 de enero; en todo el mundo, cuando el reloj marca la '
                                        'medianoche, el cielo se llena de fuegos artificiales. Para los niños es una '
                                        'buena ocasión para recordar el año pasado y pedir un deseo.',
                               'h1': 'Actividades de Año Nuevo para niños: reloj, fuegos artificiales y globos gratis',
                               'ipucu': 'Las hojas no tienen texto ni números, solo un reloj, fuegos artificiales, '
                                        'globos, confeti y niños celebrando. En la hoja de tarea pueden escribir "Mi '
                                        'mejor momento del año pasado" o "Mi deseo para el año nuevo".',
                               'slug': 'ano-nuevo',
                               'tarih_metni': '1 de enero de 2027'},
                     'fr': {   'aciklama': 'Fiches gratuites du Nouvel An : coloriage avec horloge de minuit et feux '
                                           'd’artifice, modèle d’affiche, pièces de collage ballons, horloge et enfants '
                                           'qui font la fête, et fiche de devoir.',
                               'ad': 'Nouvel An (1er janvier)',
                               'fikirler': [   'Collage : découpe l’horloge, les feux d’artifice, les ballons et les '
                                               'enfants, et colle-les sur du carton comme une fête.',
                                               'Affiche : écris ton vœu de Nouvel An sur le ruban et dessine au milieu '
                                               'quelque chose que tu veux faire cette année.',
                                               'Coloriage : colorie les feux d’artifice de couleurs vives et le ciel en '
                                               'bleu foncé ; les deux aiguilles indiquent minuit.'],
                               'giris': 'La nouvelle année commence le 1er janvier ; partout dans le monde, quand '
                                        'l’horloge sonne minuit, le ciel s’illumine de feux d’artifice. Pour les '
                                        'enfants, c’est l’occasion de se souvenir de l’année passée et de faire un vœu.',
                               'h1': 'Activités du Nouvel An pour enfants : horloge, feux d’artifice et ballons à '
                                     'imprimer',
                               'ipucu': 'Les fiches n’ont ni texte ni chiffres : seulement une horloge, des feux '
                                        'd’artifice, des ballons, des confettis et des enfants. Sur la fiche de devoir, '
                                        'l’enfant peut écrire « Mon meilleur moment de l’année » ou « Mon vœu pour la '
                                        'nouvelle année ».',
                               'slug': 'nouvel-an',
                               'tarih_metni': '1er janvier 2027'},
                     'hi': {   'aciklama': 'नए साल के मुफ़्त पन्ने: आधी रात की घड़ी और आतिशबाज़ी वाला रंग भरने का पन्ना, '
                                           'पोस्टर टेम्पलेट, गुब्बारे, घड़ी और जश्न मनाते बच्चों के कोलाज टुकड़े, और '
                                           'होमवर्क पन्ना।',
                               'ad': 'नया साल (1 जनवरी)',
                               'fikirler': [   'कोलाज: घड़ी, आतिशबाज़ी, गुब्बारे और बच्चे काटो और कार्ड पर जश्न के दृश्य '
                                               'की तरह चिपकाओ।',
                                               'पोस्टर: पट्टी पर नए साल की अपनी इच्छा लिखो और बीच में वह चीज़ बनाओ जो '
                                               'तुम इस साल करना चाहते हो।',
                                               'रंग भरना: आतिशबाज़ी को चटकीले रंगों से और आसमान को गहरे नीले रंग से भरो; '
                                               'घड़ी की दोनों सुइयाँ आधी रात दिखा रही हैं।'],
                               'giris': 'नया साल 1 जनवरी से शुरू होता है; दुनिया भर में जब घड़ी आधी रात बजाती है, आसमान '
                                        'आतिशबाज़ी से जगमगा उठता है। बच्चों के लिए यह बीते साल को याद करने और नए साल के '
                                        'लिए कोई इच्छा करने का अच्छा मौक़ा है।',
                               'h1': 'नए साल की गतिविधियाँ: घड़ी, आतिशबाज़ी और गुब्बारों के मुफ़्त पन्ने',
                               'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं हैं, सिर्फ़ घड़ी, आतिशबाज़ी, गुब्बारे, कंफ़ेटी '
                                        'और जश्न मनाते बच्चे हैं। होमवर्क पन्ने पर बच्चे "पिछले साल का मेरा सबसे अच्छा '
                                        'पल" या "नए साल की मेरी इच्छा" लिख सकते हैं।',
                               'slug': 'new-year',
                               'tarih_metni': '1 जनवरी 2027'},
                     'pt': {   'aciklama': 'Folhas grátis de Ano-Novo: desenho para colorir com relógio da meia-noite e '
                                           'fogos, modelo de cartaz, peças de colagem de balões, relógio e crianças '
                                           'comemorando, e folha de tarefa.',
                               'ad': 'Ano-Novo (1º de janeiro)',
                               'fikirler': [   'Colagem: recorte o relógio, os fogos, os balões e as crianças e cole na '
                                               'cartolina como uma festa.',
                                               'Cartaz: escreva seu desejo de Ano-Novo na faixa e desenhe no meio algo '
                                               'que você quer fazer este ano.',
                                               'Colorir: pinte os fogos com cores vivas e o céu de azul-escuro; os dois '
                                               'ponteiros marcam meia-noite.'],
                               'giris': 'O ano novo começa em 1º de janeiro; no mundo todo, quando o relógio marca '
                                        'meia-noite, o céu se enche de fogos de artifício. Para as crianças, é uma boa '
                                        'hora para lembrar o ano que passou e fazer um pedido.',
                               'h1': 'Atividades de Ano-Novo para crianças: relógio, fogos de artifício e balões para '
                                     'imprimir',
                               'ipucu': 'As folhas não têm texto nem números, só relógio, fogos de artifício, balões, '
                                        'confete e crianças comemorando. Na folha de tarefa a criança pode escrever "Meu '
                                        'melhor momento do ano" ou "Meu desejo para o ano novo".',
                               'slug': 'ano-novo',
                               'tarih_metni': '1º de janeiro de 2027'},
                     'ru': {   'aciklama': 'Бесплатные листы к Новому году: раскраска с часами в полночь и салютом, '
                                           'шаблон плаката, детали коллажа (шары, часы, празднующие дети) и лист '
                                           '«нарисуй и напиши».',
                               'ad': 'Новый год (1 января)',
                               'fikirler': [   'Коллаж: вырежи часы, салют, шары и детей и наклей их на картон, как '
                                               'праздничную сцену.',
                                               'Плакат: напиши на ленте новогоднее желание, а в середине нарисуй то, что '
                                               'хочешь сделать в новом году.',
                                               'Раскраска: раскрась салют яркими цветами, а небо тёмно-синим; обе '
                                               'стрелки часов показывают полночь.'],
                               'giris': 'Новый год начинается 1 января: во всём мире, когда часы бьют полночь, небо '
                                        'загорается салютом. Для детей это хороший повод вспомнить прошедший год и '
                                        'загадать желание на новый.',
                               'h1': 'Поделки на Новый год: часы, салют и воздушные шары — бесплатные листы',
                               'ipucu': 'На листах нет ни букв, ни цифр: только часы, салют, шары, конфетти и '
                                        'празднующие дети. На листе для задания можно написать «Мой лучший момент года» '
                                        'или «Моё желание на Новый год».',
                               'slug': 'new-year',
                               'tarih_metni': '1 января 2027 года'},
                     'tr': {   'aciklama': 'Yeni yıl okul ödevi için ücretsiz kâğıtlar: gece yarısı saati ve havai '
                                           'fişekli boyama sayfası, afiş şablonu, balon, saat ve kutlayan çocuk kolaj '
                                           'parçaları, çiz-yaz ödev kâğıdı.',
                               'ad': 'Yeni Yıl (1 Ocak)',
                               'fikirler': [   'Kolaj: Saati, havai fişekleri, balonları ve çocukları kes, kartona '
                                               'kutlama sahnesi gibi diz.',
                                               'Afiş: Üst şeride yeni yıl dileğini yaz, ortaya yeni yılda yapmak '
                                               'istediğin bir şeyi çiz.',
                                               'Boyama: Havai fişekleri parlak renklere, gökyüzünü koyu maviye boya; '
                                               'saatin iki kolu da gece yarısını gösteriyor.'],
                               'giris': "Yeni yıl 1 Ocak'ta başlar; dünyanın her yerinde saat gece yarısını gösterince "
                                        'gökyüzü havai fişeklerle aydınlanır. Çocuklar için yeni yıl, geçen yılı '
                                        'hatırlamak ve yeni yıla dilek tutmak için güzel bir fırsattır.',
                               'h1': 'Yeni yıl etkinlikleri: saat, havai fişek ve balon kâğıtları (ücretsiz)',
                               'ipucu': 'Kâğıtlarda yazı ve rakam yok, yalnız saat, havai fişek, balon, konfeti ve '
                                        'kutlayan çocuklar var. Ödev kâğıdına "Geçen yıl en sevdiğim an" ya da "Yeni yıl '
                                        'dileğim" yazdırabilirsiniz.',
                               'slug': 'yeni-yil',
                               'tarih_metni': '1 Ocak 2027'},
                     'ur': {   'aciklama': 'نئے سال کے مفت صفحات: آدھی رات کی گھڑی اور آتش بازی والا رنگ بھرنے کا صفحہ، '
                                           'پوسٹر ٹیمپلیٹ، غبارے، گھڑی اور جشن مناتے بچوں کے کولاژ ٹکڑے، اور ہوم ورک '
                                           'صفحہ۔',
                               'ad': 'نیا سال (1 جنوری)',
                               'fikirler': [   'کولاژ: گھڑی، آتش بازی، غبارے اور بچے کاٹیں اور کارڈ پر جشن کے منظر کی '
                                               'طرح چپکائیں۔',
                                               'پوسٹر: پٹی پر نئے سال کی اپنی خواہش لکھیں اور بیچ میں وہ چیز بنائیں جو '
                                               'آپ اس سال کرنا چاہتے ہیں۔',
                                               'رنگ بھرنا: آتش بازی کو شوخ رنگوں سے اور آسمان کو گہرے نیلے سے رنگیں؛ '
                                               'گھڑی کی دونوں سوئیاں آدھی رات دکھا رہی ہیں۔'],
                               'giris': 'نیا سال 1 جنوری سے شروع ہوتا ہے؛ دنیا بھر میں جب گھڑی آدھی رات بجاتی ہے تو '
                                        'آسمان آتش بازی سے جگمگا اٹھتا ہے۔ بچوں کے لیے یہ گزرے سال کو یاد کرنے اور نئے '
                                        'سال کے لیے ایک خواہش کرنے کا اچھا موقع ہے۔',
                               'h1': 'نئے سال کی سرگرمیاں: گھڑی، آتش بازی اور غباروں کے مفت صفحات',
                               'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں، صرف گھڑی، آتش بازی، غبارے، کنفیٹی اور جشن مناتے '
                                        'بچے ہیں۔ ہوم ورک صفحے پر بچے "پچھلے سال کا میرا بہترین لمحہ" یا "نئے سال کی '
                                        'میری خواہش" لکھ سکتے ہیں۔',
                               'slug': 'new-year',
                               'tarih_metni': '1 جنوری 2027'},
                     'zh': {   'aciklama': '元旦学校手工作业免费纸张：午夜时钟和烟花涂色页、海报模板、气球、时钟和庆祝的孩子拼贴素材，以及画画写字作业纸。',
                               'ad': '元旦（1月1日）',
                               'fikirler': [   '拼贴：剪下时钟、烟花、气球和孩子，像庆祝场景一样贴在卡纸上。',
                                               '海报：在彩带上写下新年愿望，在中间画一件你新的一年想做的事。',
                                               '涂色：把烟花涂成鲜艳的颜色，把天空涂成深蓝色；时钟的两根指针都指向午夜。'],
                               'giris': '新的一年从1月1日开始。在世界各地，当时钟指向午夜，天空就会被烟花点亮。对孩子来说，元旦是回顾过去一年、许下新年愿望的好机会。',
                               'h1': '元旦手工：免费时钟、烟花和气球涂色与拼贴纸',
                               'ipucu': '纸上没有文字和数字，只有时钟、烟花、气球、彩纸屑和庆祝的孩子。作业纸上可以写“去年最开心的时刻”或“我的新年愿望”。',
                               'slug': 'new-year',
                               'tarih_metni': '2027年1月1日'}},
        'slug': 'yeni-yil',
        'tarih': '2027-01-01',
        'ulkeler': []},
    {   'metin': {   'ar': {   'aciklama': 'أوراق مجانية لليوم الدولي للتعليم: صفحة تلوين لكرة أرضية وأطفال ذاهبين إلى '
                                           'المدرسة، وقالب ملصق، وقطع كولاج للكرة الأرضية والكتب والحقائب والأقلام، وورقة '
                                           'واجب للرسم والكتابة.',
                               'ad': 'اليوم الدولي للتعليم (24 يناير)',
                               'fikirler': [   'كولاج: قصّ الكرة الأرضية والكتب والحقائب والأطفال الذين يحملون الكتب، '
                                               'وألصقها على ورق مقوى كمشهد «مدارس حول العالم».',
                                               'ملصق: اكتب على الشريط «كل طفل في المدرسة» وارسم في الوسط مادتك المفضلة أو '
                                               'مدرستك.',
                                               'تلوين: لوّن اليابسة على الكرة الأرضية بالأخضر والبحار بالأزرق، وأعطِ كتب '
                                               'الأطفال ألوانًا مختلفة.'],
                               'giris': 'تحتفل الأمم المتحدة يوم 24 يناير باليوم الدولي للتعليم. ويذكّرنا هذا اليوم بأن '
                                        'الأطفال في كل مكان من العالم يستحقون الذهاب إلى المدرسة وتعلّم القراءة والكتابة '
                                        'والاكتشاف.',
                               'h1': 'أنشطة اليوم الدولي للتعليم: أوراق مجانية للكرة الأرضية والكتب والأقلام',
                               'ipucu': 'لا توجد في الأوراق كلمات أو أرقام، فقط كرة أرضية وكتب وأقلام وحقائب وأطفال. ويمكن '
                                        'للأطفال أن يكتبوا في ورقة الواجب «أحب شيء إليّ في المدرسة» أو «ما أريد أن أتعلمه '
                                        'عندما أكبر».',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '24 يناير 2027'},
                     'bn': {   'aciklama': 'আন্তর্জাতিক শিক্ষা দিবসের বিনামূল্যের পাতা: গ্লোব আর স্কুলে যাওয়া শিশুদের রং '
                                           'করার পাতা, পোস্টার টেমপ্লেট, গ্লোব, বই, ব্যাগ আর পেনসিলের কোলাজ টুকরো, আর '
                                           'আঁকো-লেখো হোমওয়ার্ক পাতা।',
                               'ad': 'আন্তর্জাতিক শিক্ষা দিবস (২৪ জানুয়ারি)',
                               'fikirler': [   'কোলাজ: গ্লোব, বই, ব্যাগ আর বই হাতে শিশুদের কেটে কার্ডে “বিশ্বজুড়ে স্কুল” '
                                               'দৃশ্যের মতো সাজাও।',
                                               'পোস্টার: ফিতায় “প্রতিটি শিশু স্কুলে” লেখো আর মাঝে তোমার প্রিয় বিষয় বা '
                                               'তোমার স্কুল আঁকো।',
                                               'রং করা: গ্লোবের স্থলভাগ সবুজ আর সাগর নীল করো; শিশুদের বইয়ে আলাদা আলাদা রং '
                                               'দাও।'],
                               'giris': 'জাতিসংঘ ২৪ জানুয়ারিকে আন্তর্জাতিক শিক্ষা দিবস হিসেবে পালন করে। দিনটি মনে করিয়ে '
                                        'দেয়, পৃথিবীর সব জায়গার শিশুর স্কুলে যাওয়ার আর পড়তে, লিখতে ও নতুন কিছু জানতে '
                                        'শেখার অধিকার আছে।',
                               'h1': 'আন্তর্জাতিক শিক্ষা দিবসের কাজ: গ্লোব, বই আর পেনসিলের বিনামূল্যের পাতা',
                               'ipucu': 'পাতায় কোনো শব্দ বা সংখ্যা নেই, শুধু গ্লোব, বই, পেনসিল, ব্যাগ আর শিশু। হোমওয়ার্ক '
                                        'পাতায় শিশুরা “স্কুলে আমার সবচেয়ে প্রিয় জিনিস” বা “বড় হয়ে আমি যা শিখতে চাই” '
                                        'লিখতে পারে।',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '২৪ জানুয়ারি ২০২৭'},
                     'en': {   'aciklama': 'Free pages for the International Day of Education: a coloring page with a '
                                           'globe and children going to school, a poster template, globe, book, backpack '
                                           'and pencil collage pieces, and a draw-and-write homework page.',
                               'ad': 'International Day of Education (24 January)',
                               'fikirler': [   'Collage: Cut out the globe, books, backpacks and children holding books, '
                                               'and arrange them on card as a “school around the world” scene.',
                                               'Poster: Write “Every child in school” on the ribbon and draw your favorite '
                                               'subject or your school in the middle.',
                                               'Coloring: Color the land on the globe green and the seas blue; give the '
                                               'children’s books different colors.'],
                               'giris': 'The United Nations celebrates 24 January as the International Day of Education. '
                                        'The day reminds us that children everywhere in the world deserve to go to school '
                                        'and learn to read, write and discover.',
                               'h1': 'International Day of Education activities: free globe, book and pencil pages',
                               'ipucu': 'The pages have no words or numbers, only a globe, books, pencils, backpacks and '
                                        'children. On the homework page, children can write “My favorite thing at school” '
                                        'or “What I want to learn when I grow up”.',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '24 January 2027'},
                     'es': {   'aciklama': 'Hojas gratis para el Día Internacional de la Educación: dibujo para colorear '
                                           'con un globo terráqueo y niños que van a la escuela, plantilla de cartel, '
                                           'piezas de collage de globo, libros, mochilas y lápices, y hoja de tarea para '
                                           'dibujar y escribir.',
                               'ad': 'Día Internacional de la Educación (24 de enero)',
                               'fikirler': [   'Collage: Recorta el globo, los libros, las mochilas y los niños con '
                                               'libros, y pégalos en una cartulina como una escena de «escuelas del '
                                               'mundo».',
                                               'Cartel: Escribe «Todos los niños a la escuela» en la cinta y dibuja en el '
                                               'centro tu materia favorita o tu escuela.',
                                               'Colorear: Pinta la tierra del globo de verde y los mares de azul; da a los '
                                               'libros de los niños colores distintos.'],
                               'giris': 'Las Naciones Unidas celebran el 24 de enero como Día Internacional de la '
                                        'Educación. Este día nos recuerda que los niños de todo el mundo merecen ir a la '
                                        'escuela y aprender a leer, escribir y descubrir.',
                               'h1': 'Actividades para el Día Internacional de la Educación: hojas gratis de globo '
                                     'terráqueo, libros y lápices',
                               'ipucu': 'Las hojas no tienen palabras ni números, solo un globo, libros, lápices, mochilas '
                                        'y niños. En la hoja de tarea los niños pueden escribir «Lo que más me gusta de la '
                                        'escuela» o «Lo que quiero aprender de mayor».',
                               'slug': 'dia-internacional-de-la-educacion',
                               'tarih_metni': '24 de enero de 2027'},
                     'fr': {   'aciklama': 'Fiches gratuites pour la Journée internationale de l’éducation : coloriage '
                                           'avec un globe et des enfants qui vont à l’école, modèle d’affiche, pièces de '
                                           'collage globe, livres, cartables et crayons, et fiche de devoir pour dessiner '
                                           'et écrire.',
                               'ad': 'Journée internationale de l’éducation (24 janvier)',
                               'fikirler': [   'Collage : découpe le globe, les livres, les cartables et les enfants avec '
                                               'leurs livres, et colle-les sur un carton comme une scène « l’école autour '
                                               'du monde ».',
                                               'Affiche : écris « Tous les enfants à l’école » sur le ruban et dessine au '
                                               'milieu ta matière préférée ou ton école.',
                                               'Coloriage : colorie les terres du globe en vert et les mers en bleu ; '
                                               'donne des couleurs différentes aux livres des enfants.'],
                               'giris': 'Les Nations unies célèbrent le 24 janvier la Journée internationale de '
                                        'l’éducation. Cette journée rappelle que les enfants du monde entier ont le droit '
                                        'd’aller à l’école et d’apprendre à lire, à écrire et à découvrir.',
                               'h1': 'Activités pour la Journée internationale de l’éducation : fiches gratuites globe, '
                                     'livres et crayons',
                               'ipucu': 'Les fiches n’ont ni mots ni chiffres, seulement un globe, des livres, des '
                                        'crayons, des cartables et des enfants. Sur la fiche de devoir, l’enfant peut '
                                        'écrire « Ce que je préfère à l’école » ou « Ce que je veux apprendre plus tard ».',
                               'slug': 'journee-internationale-de-l-education',
                               'tarih_metni': '24 janvier 2027'},
                     'hi': {   'aciklama': 'अंतरराष्ट्रीय शिक्षा दिवस के मुफ़्त पन्ने: ग्लोब और स्कूल जाते बच्चों वाला रंग '
                                           'भरने का पन्ना, पोस्टर टेम्पलेट, ग्लोब, किताब, बस्ता और पेंसिल के कोलाज टुकड़े, '
                                           'और चित्र बनाओ-लिखो होमवर्क पन्ना।',
                               'ad': 'अंतरराष्ट्रीय शिक्षा दिवस (24 जनवरी)',
                               'fikirler': [   'कोलाज: ग्लोब, किताबें, बस्ते और किताब पकड़े बच्चे काटो और कार्ड पर “दुनिया '
                                               'भर के स्कूल” जैसा दृश्य बनाओ।',
                                               'पोस्टर: पट्टी पर “हर बच्चा स्कूल में” लिखो और बीच में अपना पसंदीदा विषय या '
                                               'अपना स्कूल बनाओ।',
                                               'रंग भरना: ग्लोब की ज़मीन को हरा और समुद्रों को नीला रंगो; बच्चों की '
                                               'किताबों को अलग-अलग रंग दो।'],
                               'giris': 'संयुक्त राष्ट्र 24 जनवरी को अंतरराष्ट्रीय शिक्षा दिवस के रूप में मनाता है। यह दिन '
                                        'याद दिलाता है कि दुनिया भर के बच्चों को स्कूल जाने और पढ़ना, लिखना और नई चीज़ें '
                                        'सीखने का हक़ है।',
                               'h1': 'अंतरराष्ट्रीय शिक्षा दिवस गतिविधियाँ: ग्लोब, किताब और पेंसिल के मुफ़्त पन्ने',
                               'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं, सिर्फ़ ग्लोब, किताबें, पेंसिल, बस्ते और बच्चे '
                                        'हैं। होमवर्क पन्ने पर बच्चे “स्कूल में मुझे सबसे अच्छा क्या लगता है” या “बड़ा '
                                        'होकर मैं क्या सीखना चाहता हूँ” लिख सकते हैं।',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '24 जनवरी 2027'},
                     'pt': {   'aciklama': 'Folhas grátis para o Dia Internacional da Educação: desenho para colorir com '
                                           'um globo e crianças indo para a escola, modelo de cartaz, peças de colagem de '
                                           'globo, livros, mochilas e lápis, e folha de tarefa para desenhar e escrever.',
                               'ad': 'Dia Internacional da Educação (24 de janeiro)',
                               'fikirler': [   'Colagem: recorte o globo, os livros, as mochilas e as crianças com livros, '
                                               'e cole numa cartolina como uma cena de “escolas pelo mundo”.',
                                               'Cartaz: escreva “Toda criança na escola” na faixa e desenhe no meio sua '
                                               'matéria favorita ou sua escola.',
                                               'Colorir: pinte a terra do globo de verde e os mares de azul; dê cores '
                                               'diferentes aos livros das crianças.'],
                               'giris': 'As Nações Unidas celebram 24 de janeiro como o Dia Internacional da Educação. A '
                                        'data lembra que as crianças de todo o mundo merecem ir à escola e aprender a ler, '
                                        'escrever e descobrir.',
                               'h1': 'Atividades para o Dia Internacional da Educação: folhas grátis de globo, livros e '
                                     'lápis',
                               'ipucu': 'As folhas não têm palavras nem números, só um globo, livros, lápis, mochilas e '
                                        'crianças. Na folha de tarefa, a criança pode escrever “O que eu mais gosto na '
                                        'escola” ou “O que quero aprender quando crescer”.',
                               'slug': 'dia-internacional-da-educacao',
                               'tarih_metni': '24 de janeiro de 2027'},
                     'ru': {   'aciklama': 'Бесплатные листы к Международному дню образования: раскраска с глобусом и '
                                           'детьми, которые идут в школу, шаблон плаката, детали для коллажа (глобус, '
                                           'книги, рюкзаки, карандаши) и лист для задания «нарисуй и напиши».',
                               'ad': 'Международный день образования (24 января)',
                               'fikirler': [   'Коллаж: вырежи глобус, книги, рюкзаки и детей с книгами и наклей их на '
                                               'картон как сцену «школа по всему миру».',
                                               'Плакат: напиши на ленте «Каждого ребёнка — в школу» и нарисуй в центре '
                                               'любимый урок или свою школу.',
                                               'Раскраска: сушу на глобусе раскрась зелёным, моря — синим; книги у детей '
                                               'сделай разных цветов.'],
                               'giris': 'Организация Объединённых Наций отмечает 24 января как Международный день '
                                        'образования. Этот день напоминает, что дети во всём мире должны ходить в школу и '
                                        'учиться читать, писать и открывать новое.',
                               'h1': 'Международный день образования: бесплатные листы с глобусом, книгами и карандашами',
                               'ipucu': 'На листах нет слов и цифр, только глобус, книги, карандаши, рюкзаки и дети. На '
                                        'листе для задания ребёнок может написать «Что я больше всего люблю в школе» или '
                                        '«Что я хочу узнать, когда вырасту».',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '24 января 2027 года'},
                     'tr': {   'aciklama': 'Uluslararası Eğitim Günü için ücretsiz kâğıtlar: dünya küresi ve okula giden '
                                           'çocuklar boyama sayfası, afiş şablonu, küre, kitap, çanta ve kalem kolaj '
                                           'parçaları, çiz-yaz ödev kâğıdı.',
                               'ad': 'Uluslararası Eğitim Günü (24 Ocak)',
                               'fikirler': [   'Kolaj: Küreyi, kitapları, çantaları ve kitap tutan çocukları kes, kartona '
                                               '“dünyanın dört bir yanında okul” sahnesi gibi diz.',
                                               'Afiş: Üst şeride “Her çocuk okula” yaz, ortaya en sevdiğin dersi ya da '
                                               'okulunu çiz.',
                                               'Boyama: Küredeki karaları yeşile, denizleri maviye boya; çocukların '
                                               'kitaplarına farklı renkler ver.'],
                               'giris': 'Birleşmiş Milletler 24 Ocak’ı Uluslararası Eğitim Günü olarak kutlar. Bu gün, '
                                        'dünyanın her yerindeki çocukların okula gidip okumayı, yazmayı ve öğrenmeyi hak '
                                        'ettiğini hatırlatır.',
                               'h1': 'Uluslararası Eğitim Günü etkinlikleri: küre, kitap ve kalem kâğıtları (ücretsiz)',
                               'ipucu': 'Kâğıtlarda yazı ve rakam yok, yalnız küre, kitap, kalem, çanta ve çocuklar var. '
                                        'Ödev kâğıdına “Okulda en sevdiğim şey” ya da “Büyüyünce öğrenmek istediğim şey” '
                                        'yazdırabilirsiniz.',
                               'slug': 'uluslararasi-egitim-gunu',
                               'tarih_metni': '24 Ocak 2027'},
                     'ur': {   'aciklama': 'تعلیم کے عالمی دن کے مفت صفحات: گلوب اور اسکول جاتے بچوں والا رنگ بھرنے کا '
                                           'صفحہ، پوسٹر ٹیمپلیٹ، گلوب، کتاب، بستے اور پنسل کے کولاژ ٹکڑے، اور تصویر '
                                           'بناؤ-لکھو ہوم ورک صفحہ۔',
                               'ad': 'تعلیم کا عالمی دن (24 جنوری)',
                               'fikirler': [   'کولاژ: گلوب، کتابیں، بستے اور کتاب تھامے بچے کاٹیں اور کارڈ پر “دنیا بھر '
                                               'کے اسکول” جیسا منظر بنائیں۔',
                                               'پوسٹر: پٹی پر “ہر بچہ اسکول میں” لکھیں اور بیچ میں اپنا پسندیدہ مضمون یا '
                                               'اپنا اسکول بنائیں۔',
                                               'رنگ بھرنا: گلوب کی زمین کو سبز اور سمندروں کو نیلا رنگیں؛ بچوں کی کتابوں '
                                               'کو الگ الگ رنگ دیں۔'],
                               'giris': 'اقوام متحدہ 24 جنوری کو تعلیم کا عالمی دن مناتی ہے۔ یہ دن یاد دلاتا ہے کہ دنیا '
                                        'بھر کے بچوں کو اسکول جانے اور پڑھنا، لکھنا اور نئی چیزیں سیکھنے کا حق ہے۔',
                               'h1': 'تعلیم کے عالمی دن کی سرگرمیاں: گلوب، کتاب اور پنسل کے مفت صفحات',
                               'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں، صرف گلوب، کتابیں، پنسلیں، بستے اور بچے ہیں۔ ہوم '
                                        'ورک صفحے پر بچے “اسکول میں مجھے سب سے اچھی چیز” یا “بڑا ہو کر میں کیا سیکھنا '
                                        'چاہتا ہوں” لکھ سکتے ہیں۔',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '24 جنوری 2027'},
                     'zh': {   'aciklama': '国际教育日免费练习纸：地球仪和上学孩子的涂色页、海报模板、地球仪、书本、书包和铅笔拼贴素材，以及画画写字作业纸。',
                               'ad': '国际教育日（1月24日）',
                               'fikirler': [   '拼贴：剪下地球仪、书本、书包和捧着书的孩子，在卡纸上拼成“世界各地的学校”场景。',
                                               '海报：在彩带上写“每个孩子都能上学”，在中间画你最喜欢的课或你的学校。',
                                               '涂色：把地球仪上的陆地涂成绿色、海洋涂成蓝色；孩子们手里的书用不同的颜色。'],
                               'giris': '联合国把1月24日定为国际教育日。这一天提醒我们：世界各地的孩子都应该上学，学习读书、写字和探索世界。',
                               'h1': '国际教育日手工：免费地球仪、书本和铅笔涂色与拼贴纸',
                               'ipucu': '纸上没有文字和数字，只有地球仪、书本、铅笔、书包和孩子。作业纸上可以写“我在学校最喜欢的事”或“长大后我想学的东西”。',
                               'slug': 'international-day-of-education',
                               'tarih_metni': '2027年1月24日'}},
        'slug': 'uluslararasi-egitim-gunu',
        'tarih': '2027-01-24',
        'ulkeler': []},
    {'metin': {'ar': {'aciklama': 'أوراق مجانية لليوم العالمي للغة برايل: صفحة تلوين لكتاب منقط يُقرأ بالأصابع، وقالب '
                                  'ملصق، وقطع كولاج للكتاب والأيدي وخلايا النقاط، وورقة واجب للرسم والكتابة.',
                      'ad': 'اليوم العالمي للغة برايل (4 يناير)',
                      'fikirler': ['كولاج: قصّ الكتاب المنقط والأيدي القارئة وخلايا النقاط والصقها على ورق مقوى، ثم ضع '
                                   'قطرة غراء على كل نقطة واتركها تجف، وأغمض عينيك والمسها.',
                                   'ملصق: اكتب على الشريط «الجميع يستطيع القراءة» وارسم في الوسط كتابك المفضل.',
                                   'تلوين: لوّن النقاط بألوان مختلفة، ولوّن الأيدي والأطفال بما تحب من ألوان.'],
                      'giris': 'تحتفل الأمم المتحدة في 4 يناير باليوم العالمي للغة برايل. برايل نظام كتابة من نقاط بارزة '
                               'يقرؤه المكفوفون وضعاف البصر بأطراف أصابعهم، وكل حرف فيه خلية صغيرة من ست نقاط. ويذكّرنا '
                               'هذا اليوم بأن لكل إنسان الحق في القراءة والوصول إلى المعلومات.',
                      'h1': 'أنشطة اليوم العالمي للغة برايل: أوراق مجانية لكتاب بنقاط بارزة وأيدٍ',
                      'ipucu': 'لا توجد في الأوراق كلمات أو أرقام، وخلايا النقاط للزينة فقط ولا تكتب شيئًا. إذا وضعت قطرات '
                               'صغيرة من الغراء أو حبات عدس على نقاط الكولاج، يستطيع الطفل أن يتحسس النقاط البارزة '
                               'بأصابعه.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 يناير 2027'},
               'bn': {'aciklama': 'বিশ্ব ব্রেইল দিবসের বিনামূল্যে পাতা: আঙুল দিয়ে পড়া বিন্দুর বইয়ের রং করার পাতা, '
                                  'পোস্টার টেমপ্লেট, বই, হাত আর বিন্দু-ঘরের কোলাজ টুকরো, আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                      'ad': 'বিশ্ব ব্রেইল দিবস (৪ জানুয়ারি)',
                      'fikirler': ['কোলাজ: বিন্দুর বই, পড়ার হাত আর বিন্দু-ঘরগুলো কেটে কার্ডে লাগাও; প্রতিটি বিন্দুতে আঠার '
                                   'ফোঁটা দাও, শুকাতে দাও, তারপর চোখ বন্ধ করে ছুঁয়ে দেখো।',
                                   'পোস্টার: ফিতায় “সবাই পড়তে পারে” লেখো আর মাঝে তোমার প্রিয় বই আঁকো।',
                                   'রং করা: বিন্দুগুলো আলাদা আলাদা রঙে রং করো, পড়ার হাত আর শিশুদের ইচ্ছেমতো রং দাও।'],
                      'giris': 'জাতিসংঘ ৪ জানুয়ারি বিশ্ব ব্রেইল দিবস পালন করে। ব্রেইল হলো উঁচু বিন্দুর লিপি, যা দৃষ্টিহীন '
                               'ও স্বল্পদৃষ্টির মানুষ আঙুলের ডগা দিয়ে পড়েন; প্রতিটি অক্ষর ছয়টি বিন্দুর একটি ছোট ঘর। এই '
                               'দিন মনে করিয়ে দেয় যে পড়ার আর তথ্য পাওয়ার অধিকার সবার।',
                      'h1': 'বিশ্ব ব্রেইল দিবসের কাজ: উঁচু বিন্দুর বই আর হাতের বিনামূল্যে পাতা',
                      'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই; বিন্দু-ঘরগুলো শুধু সাজসজ্জা, কিছু লেখে না। কোলাজের '
                               'বিন্দুর ওপর আঠার ছোট ফোঁটা বা মসুর ডাল দিলে শিশু আঙুল দিয়ে উঁচু বিন্দু অনুভব করতে পারবে।',
                      'slug': 'world-braille-day',
                      'tarih_metni': '৪ জানুয়ারি ২০২৭'},
               'en': {'aciklama': 'Free pages for World Braille Day: a coloring page with a dotted book read by fingers, a '
                                  'poster template, book, hands and dot-cell collage pieces, and a draw-and-write homework '
                                  'page.',
                      'ad': 'World Braille Day (4 January)',
                      'fikirler': ['Collage: Cut out the dotted book, the reading hands and the dot cells and glue them on '
                                   'card; put a drop of glue on each dot, let it dry, then close your eyes and touch it.',
                                   'Poster: Write “Everyone can read” on the ribbon and draw your favorite book in the '
                                   'middle.',
                                   'Coloring: Color the dots in different colors and fill in the reading hands and the '
                                   'children with any colors you like.'],
                      'giris': 'The United Nations marks 4 January as World Braille Day. Braille is a writing system of '
                               'raised dots that blind and partially sighted people read with their fingertips; each '
                               'letter is a small cell of six dots. The day reminds us that everyone has the right to read '
                               'and to get information.',
                      'h1': 'World Braille Day activities: free raised-dot book and hands pages',
                      'ipucu': 'The pages have no words or numbers; the dot cells are only decoration and don’t spell '
                               'anything. If you put small drops of glue or lentils on the dots in the collage, children '
                               'can feel the raised dots with their fingers.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 January 2027'},
               'es': {'aciklama': 'Hojas gratis para el Día Mundial del Braille: dibujo para colorear de un libro de '
                                  'puntos que se lee con los dedos, plantilla de cartel, piezas de collage de libro, manos '
                                  'y celdas de puntos, y hoja de tarea para dibujar y escribir.',
                      'ad': 'Día Mundial del Braille (4 de enero)',
                      'fikirler': ['Collage: Recorta el libro de puntos, las manos que leen y las celdas, y pégalos en una '
                                   'cartulina; pon una gota de pegamento en cada punto, deja secar, cierra los ojos y '
                                   'tócalo.',
                                   'Cartel: Escribe «Todos podemos leer» en la cinta y dibuja tu libro favorito en el '
                                   'centro.',
                                   'Colorear: Pinta los puntos de colores distintos y colorea las manos y los niños como '
                                   'quieras.'],
                      'giris': 'Las Naciones Unidas celebran el 4 de enero el Día Mundial del Braille. El braille es un '
                               'sistema de escritura de puntos en relieve que las personas ciegas o con baja visión leen '
                               'con la yema de los dedos; cada letra es una pequeña celda de seis puntos. Este día '
                               'recuerda que todos tenemos derecho a leer y a acceder a la información.',
                      'h1': 'Día Mundial del Braille: hojas gratis con libro de puntos en relieve y manos',
                      'ipucu': 'Las hojas no tienen palabras ni números; las celdas de puntos son solo decoración y no '
                               'escriben nada. Si pones gotitas de pegamento o lentejas sobre los puntos del collage, los '
                               'niños podrán sentir los puntos en relieve con los dedos.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 de enero de 2027'},
               'fr': {'aciklama': 'Fiches gratuites pour la Journée mondiale du braille : coloriage d’un livre à points lu '
                                  'avec les doigts, modèle d’affiche, pièces de collage (livre, mains, cellules de points) '
                                  'et fiche de devoir dessin et écriture.',
                      'ad': 'Journée mondiale du braille (4 janvier)',
                      'fikirler': ['Collage : Découpe le livre à points, les mains qui lisent et les cellules, colle-les '
                                   'sur du carton ; mets une goutte de colle sur chaque point, laisse sécher, ferme les '
                                   'yeux et touche.',
                                   'Affiche : Écris « Tout le monde peut lire » sur la bande et dessine ton livre préféré '
                                   'au centre.',
                                   'Coloriage : Colorie les points de couleurs différentes et les mains et les enfants '
                                   'comme tu veux.'],
                      'giris': 'Les Nations unies célèbrent le 4 janvier la Journée mondiale du braille. Le braille est '
                               'une écriture en points en relief que les personnes aveugles ou malvoyantes lisent du bout '
                               'des doigts ; chaque lettre est une petite cellule de six points. Cette journée rappelle '
                               'que chacun a le droit de lire et d’accéder à l’information.',
                      'h1': 'Journée mondiale du braille : fiches gratuites livre à points en relief et mains',
                      'ipucu': 'Les fiches n’ont ni mots ni chiffres ; les cellules de points sont seulement décoratives '
                               'et n’écrivent rien. Si vous posez de petites gouttes de colle ou des lentilles sur les '
                               'points du collage, l’enfant pourra sentir le relief avec ses doigts.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 janvier 2027'},
               'hi': {'aciklama': 'विश्व ब्रेल दिवस के मुफ़्त पन्ने: उँगलियों से पढ़ी जाने वाली बिंदुओं वाली किताब का रंग '
                                  'भरने का पन्ना, पोस्टर टेम्पलेट, किताब, हाथ और बिंदु-खानों के कोलाज टुकड़े, और चित्र '
                                  'बनाओ-लिखो होमवर्क पन्ना।',
                      'ad': 'विश्व ब्रेल दिवस (4 जनवरी)',
                      'fikirler': ['कोलाज: बिंदुओं वाली किताब, पढ़ते हाथ और बिंदु-खाने काटो और कार्ड पर चिपकाओ; हर बिंदु '
                                   'पर गोंद की बूँद रखो, सूखने दो, फिर आँखें बंद करके छूकर देखो।',
                                   'पोस्टर: पट्टी पर “हर कोई पढ़ सकता है” लिखो और बीच में अपनी पसंदीदा किताब बनाओ।',
                                   'रंग भरना: बिंदुओं को अलग-अलग रंग दो, पढ़ते हाथों और बच्चों में मनचाहे रंग भरो।'],
                      'giris': 'संयुक्त राष्ट्र 4 जनवरी को विश्व ब्रेल दिवस मनाता है। ब्रेल उभरे हुए बिंदुओं की लिपि है, '
                               'जिसे दृष्टिहीन और कम देखने वाले लोग उँगलियों के सिरों से पढ़ते हैं; हर अक्षर छह बिंदुओं '
                               'वाला एक छोटा खाना होता है। यह दिन याद दिलाता है कि हर किसी को पढ़ने और जानकारी पाने का '
                               'अधिकार है।',
                      'h1': 'विश्व ब्रेल दिवस गतिविधियाँ: उभरे बिंदुओं वाली किताब और हाथों के मुफ़्त पन्ने',
                      'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है; बिंदु-खाने सिर्फ़ सजावट हैं और कुछ नहीं लिखते। कोलाज के '
                               'बिंदुओं पर गोंद की छोटी बूँदें या मसूर के दाने रखें, तो बच्चा उँगलियों से उभरे बिंदु महसूस '
                               'कर सकता है।',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 जनवरी 2027'},
               'pt': {'aciklama': 'Folhas grátis para o Dia Mundial do Braille: desenho para colorir de um livro de pontos '
                                  'lido com os dedos, modelo de cartaz, peças de colagem de livro, mãos e celas de pontos, '
                                  'e folha de tarefa para desenhar e escrever.',
                      'ad': 'Dia Mundial do Braille (4 de janeiro)',
                      'fikirler': ['Colagem: Recorte o livro de pontos, as mãos que leem e as celas e cole numa cartolina; '
                                   'ponha uma gota de cola em cada ponto, deixe secar, feche os olhos e toque.',
                                   'Cartaz: Escreva «Todos podem ler» na faixa e desenhe seu livro favorito no meio.',
                                   'Colorir: Pinte os pontos de cores diferentes e as mãos e as crianças como quiser.'],
                      'giris': 'As Nações Unidas celebram o 4 de janeiro como Dia Mundial do Braille. O braille é uma '
                               'escrita de pontos em relevo que pessoas cegas ou com baixa visão leem com a ponta dos '
                               'dedos; cada letra é uma pequena cela de seis pontos. O dia lembra que todos têm direito de '
                               'ler e de ter acesso à informação.',
                      'h1': 'Dia Mundial do Braille: folhas grátis com livro de pontos em relevo e mãos',
                      'ipucu': 'As folhas não têm palavras nem números; as celas de pontos são só enfeite e não escrevem '
                               'nada. Se você puser gotinhas de cola ou lentilhas sobre os pontos da colagem, a criança '
                               'poderá sentir o relevo com os dedos.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 de janeiro de 2027'},
               'ru': {'aciklama': 'Бесплатные листы ко Всемирному дню азбуки Брайля: раскраска с книгой, которую читают '
                                  'пальцами, шаблон плаката, детали для коллажа (книга, руки, точечные ячейки) и лист для '
                                  'задания «нарисуй и напиши».',
                      'ad': 'Всемирный день азбуки Брайля (4 января)',
                      'fikirler': ['Коллаж: вырежи книгу с точками, читающие руки и ячейки, наклей на картон; капни клей '
                                   'на каждую точку, дай высохнуть, закрой глаза и потрогай.',
                                   'Плакат: напиши на ленте «Читать может каждый» и нарисуй в центре свою любимую книгу.',
                                   'Раскраска: раскрась точки разными цветами, а руки и детей — как хочешь.'],
                      'giris': 'Организация Объединённых Наций отмечает 4 января как Всемирный день азбуки Брайля. Шрифт '
                               'Брайля — это выпуклые точки, которые незрячие и слабовидящие люди читают кончиками '
                               'пальцев; каждая буква — маленькая ячейка из шести точек. Этот день напоминает, что у '
                               'каждого есть право читать и получать информацию.',
                      'h1': 'Всемирный день азбуки Брайля: бесплатные листы с выпуклыми точками и руками',
                      'ipucu': 'На листах нет слов и цифр; точечные ячейки только для украшения и ничего не означают. Если '
                               'положить на точки коллажа капельки клея или чечевицу, ребёнок сможет нащупать выпуклые '
                               'точки пальцами.',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 января 2027 года'},
               'tr': {'aciklama': 'Dünya Braille Günü için ücretsiz kâğıtlar: parmaklarla okunan noktalı kitap boyama '
                                  'sayfası, afiş şablonu, kitap, el ve nokta hücresi kolaj parçaları, çiz-yaz ödev kâğıdı.',
                      'ad': 'Dünya Braille Günü (4 Ocak)',
                      'fikirler': ['Kolaj: Noktalı kitabı, okuyan elleri ve nokta hücrelerini kes, kartona yapıştır; '
                                   'noktaların üstüne yapıştırıcı damlası koyup kurut, gözünü kapatıp parmağınla dokun.',
                                   'Afiş: Üst şeride “Herkes okuyabilir” yaz, ortaya kendi en sevdiğin kitabı çiz.',
                                   'Boyama: Noktaları farklı renklere boya; kitabı okuyan elleri ve çocukları istediğin '
                                   'renklerle doldur.'],
                      'giris': 'Birleşmiş Milletler 4 Ocak’ı Dünya Braille Günü olarak kutlar. Braille, görme engelli '
                               'insanların parmak uçlarıyla okuduğu kabarık nokta yazısıdır; her harf altı noktalı küçük '
                               'bir hücreyle gösterilir. Bu gün, herkesin okuma ve bilgiye ulaşma hakkını hatırlatır.',
                      'h1': 'Dünya Braille Günü etkinlikleri: kabarık noktalı kitap ve el kâğıtları (ücretsiz)',
                      'ipucu': 'Kâğıtlarda yazı ve rakam yok; nokta hücreleri yalnız süs içindir, bir sözcük yazmaz. '
                               'Kolajdaki noktaların üstüne yapıştırıcıyla küçük damlalar ya da mercimek koyarsanız çocuk '
                               'parmaklarıyla kabarık noktaları hissedebilir.',
                      'slug': 'dunya-braille-gunu',
                      'tarih_metni': '4 Ocak 2027'},
               'ur': {'aciklama': 'بریل کے عالمی دن کے مفت صفحات: انگلیوں سے پڑھی جانے والی نقطوں والی کتاب کا رنگ بھرنے '
                                  'کا صفحہ، پوسٹر ٹیمپلیٹ، کتاب، ہاتھ اور نقطوں کے خانوں کے کولاژ ٹکڑے، اور تصویر '
                                  'بناؤ-لکھو ہوم ورک صفحہ۔',
                      'ad': 'بریل کا عالمی دن (4 جنوری)',
                      'fikirler': ['کولاژ: نقطوں والی کتاب، پڑھتے ہاتھ اور خانے کاٹیں اور کارڈ پر چپکائیں؛ ہر نقطے پر گوند '
                                   'کا قطرہ رکھیں، سوکھنے دیں، پھر آنکھیں بند کر کے چھو کر دیکھیں۔',
                                   'پوسٹر: پٹی پر “ہر کوئی پڑھ سکتا ہے” لکھیں اور بیچ میں اپنی پسندیدہ کتاب بنائیں۔',
                                   'رنگ بھرنا: نقطوں کو الگ الگ رنگ دیں، پڑھتے ہاتھوں اور بچوں میں من پسند رنگ بھریں۔'],
                      'giris': 'اقوام متحدہ 4 جنوری کو بریل کا عالمی دن مناتی ہے۔ بریل ابھرے ہوئے نقطوں کی تحریر ہے جسے '
                               'نابینا اور کم بینائی والے لوگ انگلیوں کے سروں سے پڑھتے ہیں؛ ہر حرف چھ نقطوں کا ایک چھوٹا '
                               'خانہ ہوتا ہے۔ یہ دن یاد دلاتا ہے کہ ہر ایک کو پڑھنے اور معلومات تک پہنچنے کا حق ہے۔',
                      'h1': 'بریل کے عالمی دن کی سرگرمیاں: ابھرے نقطوں والی کتاب اور ہاتھوں کے مفت صفحات',
                      'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں؛ نقطوں کے خانے صرف سجاوٹ ہیں اور کچھ نہیں لکھتے۔ کولاژ کے '
                               'نقطوں پر گوند کے چھوٹے قطرے یا مسور کے دانے رکھیں تو بچہ انگلیوں سے ابھرے نقطے محسوس کر '
                               'سکتا ہے۔',
                      'slug': 'world-braille-day',
                      'tarih_metni': '4 جنوری 2027'},
               'zh': {'aciklama': '世界盲文日免费练习纸：用手指阅读的凸点书涂色页、海报模板、书本、小手和点格拼贴素材，以及画画写字作业纸。',
                      'ad': '世界盲文日（1月4日）',
                      'fikirler': ['拼贴：剪下凸点书、读书的小手和点格，贴在卡纸上；在每个点上滴一滴胶水，晾干后闭上眼睛摸一摸。',
                                   '海报：在彩带上写“每个人都能阅读”，在中间画你最喜欢的书。',
                                   '涂色：把小点涂成不同的颜色，读书的小手和孩子们随你涂。'],
                      'giris': '联合国把1月4日定为世界盲文日。盲文是由凸起的小点组成的文字，盲人和视力不好的人用指尖来阅读；每个字母都是一个由六个点组成的小方格。这一天提醒我们：每个人都有阅读和获取信息的权利。',
                      'h1': '世界盲文日手工：免费凸点书本和小手涂色与拼贴纸',
                      'ipucu': '纸上没有文字和数字；点格只是装饰，不代表任何字。如果在拼贴的小点上滴一点胶水或放上小扁豆，孩子就能用手指摸到凸起的点。',
                      'slug': 'world-braille-day',
                      'tarih_metni': '2027年1月4日'}},
     'slug': 'dunya-braille-gunu',
     'tarih': '2027-01-04',
     'ulkeler': []},
    {'metin': {'ar': {'aciklama': 'أوراق مجانية لليوم العالمي للأراضي الرطبة: صفحة تلوين لقصب فيه مالك الحزين وبط وضفدع '
                                  'وزنابق ماء، وقالب ملصق، وقطع كولاج، وورقة واجب للرسم والكتابة.',
                      'ad': 'اليوم العالمي للأراضي الرطبة (2 فبراير)',
                      'fikirler': ['كولاج: قص مالك الحزين والبطة والضفدع والقصب وزنبقة الماء والصقها على ورق مقوى أزرق '
                                   'لتصنع أرضك الرطبة.',
                                   'ملصق: اكتب على الشريط «لنحمِ الأراضي الرطبة» وارسم في الوسط بحيرة أو جدولًا قريبًا '
                                   'منك.',
                                   'تلوين: لوّن الماء بالأزرق والأخضر، واجعل رؤوس القصب بنية وزنبقة الماء وردية.'],
                      'giris': 'تحتفل الأمم المتحدة في 2 فبراير باليوم العالمي للأراضي الرطبة. يوافق هذا التاريخ ذكرى '
                               'توقيع اتفاقية الأراضي الرطبة عام 1971 في مدينة رامسار في إيران. تنظّف البحيرات '
                               'والمستنقعات ومنابت القصب والدلتا الماء، وتبطئ الفيضانات، وتكون موطنًا لعدد لا يحصى من '
                               'الطيور والأسماك والضفادع.',
                      'h1': 'أنشطة اليوم العالمي للأراضي الرطبة: أوراق مجانية للقصب وزنابق الماء والطيور',
                      'ipucu': 'لا توجد في الأوراق كلمات أو أرقام. قبل التلوين عُدّا الحيوانات معًا وتحدثا عن أيها يعيش '
                               'في الماء وأيها في الهواء. وإذا كانت قربكم بحيرة أو جدول فراقبوا الطيور من بعيد وأضيفوا '
                               'ما ترونه إلى الرسم.',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2 فبراير 2027'},
               'bn': {'aciklama': 'বিশ্ব জলাভূমি দিবসের বিনামূল্যে পাতা: বক, হাঁস, ব্যাঙ আর শাপলাসহ নলখাগড়ার বনের রং '
                                  'করার পাতা, পোস্টার টেমপ্লেট, কোলাজ টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                      'ad': 'বিশ্ব জলাভূমি দিবস (২ ফেব্রুয়ারি)',
                      'fikirler': ['কোলাজ: বক, হাঁস, ব্যাঙ, নলখাগড়া আর শাপলা কেটে নীল কার্ডে লাগাও, নিজের জলাভূমি '
                                   'বানাও।',
                                   'পোস্টার: ফিতায় “জলাভূমি রক্ষা করি” লেখো আর মাঝে তোমার কাছের কোনো হ্রদ বা খাল আঁকো।',
                                   'রং করা: পানি নীল আর সবুজ রঙে করো; নলখাগড়ার মাথা বাদামি আর শাপলা গোলাপি করো।'],
                      'giris': 'জাতিসংঘ ২ ফেব্রুয়ারি বিশ্ব জলাভূমি দিবস পালন করে। ১৯৭১ সালে ইরানের রামসার শহরে জলাভূমি '
                               'সনদ সই হয়েছিল, এই দিন তারই বার্ষিকী। হ্রদ, জলা, নলখাগড়ার বন আর বদ্বীপ পানি পরিষ্কার '
                               'করে, বন্যা ধীর করে আর অসংখ্য পাখি, মাছ ও ব্যাঙের ঘর হয়।',
                      'h1': 'বিশ্ব জলাভূমি দিবসের কাজ: নলখাগড়া, শাপলা আর পাখির বিনামূল্যে পাতা',
                      'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। রং করার আগে একসঙ্গে প্রাণীগুলো গুনুন আর কে পানিতে, '
                               'কে আকাশে থাকে তা নিয়ে কথা বলুন। কাছে হ্রদ বা খাল থাকলে দূর থেকে পাখি দেখুন আর যা দেখলেন '
                               'ছবিতে যোগ করুন।',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '২ ফেব্রুয়ারি ২০২৭'},
               'en': {'aciklama': 'Free pages for World Wetlands Day: a coloring page of reeds with a heron, ducks, a '
                                  'frog and water lilies, a poster template, collage pieces and a draw-and-write '
                                  'homework page.',
                      'ad': 'World Wetlands Day (2 February)',
                      'fikirler': ['Collage: Cut out the heron, the duck, the frog, the reeds and the water lily and '
                                   'glue them on blue card to build your own wetland.',
                                   'Poster: Write “Let’s protect wetlands” on the ribbon and draw a lake or stream near '
                                   'you in the middle.',
                                   'Coloring: Color the water in blues and greens; give the reeds brown tops and the '
                                   'water lily pink.'],
                      'giris': 'The United Nations marks 2 February as World Wetlands Day. The date is the anniversary '
                               'of the Convention on Wetlands, signed in 1971 in the city of Ramsar in Iran. Lakes, '
                               'marshes, reed beds and deltas clean water, slow down floods and are home to countless '
                               'birds, fish and frogs.',
                      'h1': 'World Wetlands Day activities: free reeds, water lily and bird pages',
                      'ipucu': 'The pages have no words or numbers. Before coloring, count the animals together and talk '
                               'about which live in the water and which in the air. If there is a lake or stream near '
                               'you, watch the birds from a distance and add what you see to the picture.',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2 February 2027'},
               'es': {'aciklama': 'Hojas gratis para el Día Mundial de los Humedales: dibujo para colorear de un juncal '
                                  'con garza, patos, rana y nenúfares, plantilla de cartel, piezas de collage y hoja de '
                                  'tarea para dibujar y escribir.',
                      'ad': 'Día Mundial de los Humedales (2 de febrero)',
                      'fikirler': ['Collage: Recorta la garza, el pato, la rana, los juncos y el nenúfar y pégalos en '
                                   'una cartulina azul para crear tu propio humedal.',
                                   'Cartel: Escribe “Cuidemos los humedales” en la cinta y dibuja en el centro un lago o '
                                   'un arroyo cercano.',
                                   'Colorear: Pinta el agua con azules y verdes; da a los juncos puntas marrones y al '
                                   'nenúfar color rosa.'],
                      'giris': 'Las Naciones Unidas celebran el 2 de febrero el Día Mundial de los Humedales. La fecha '
                               'recuerda la Convención sobre los Humedales, firmada en 1971 en la ciudad de Ramsar, en '
                               'Irán. Lagos, pantanos, juncales y deltas limpian el agua, frenan las inundaciones y son '
                               'el hogar de muchísimas aves, peces y ranas.',
                      'h1': 'Actividades del Día Mundial de los Humedales: hojas gratis de juncos, nenúfares y aves',
                      'ipucu': 'Las hojas no tienen palabras ni números. Antes de colorear, cuenten juntos los animales '
                               'y hablen de cuáles viven en el agua y cuáles en el aire. Si hay un lago o un arroyo '
                               'cerca, observen las aves desde lejos y añadan al dibujo lo que vean.',
                      'slug': 'dia-mundial-de-los-humedales',
                      'tarih_metni': '2 de febrero de 2027'},
               'fr': {'aciklama': 'Fiches gratuites pour la Journée mondiale des zones humides : coloriage d’une '
                                  'roselière avec un héron, des canards, une grenouille et des nénuphars, modèle '
                                  'd’affiche, pièces de collage et fiche de devoir dessin-écriture.',
                      'ad': 'Journée mondiale des zones humides (2 février)',
                      'fikirler': ['Collage : découpe le héron, le canard, la grenouille, les roseaux et le nénuphar et '
                                   'colle-les sur un carton bleu pour créer ta propre zone humide.',
                                   'Affiche : écris « Protégeons les zones humides » sur le ruban et dessine au milieu '
                                   'un lac ou un ruisseau près de chez toi.',
                                   'Coloriage : colorie l’eau en bleus et en verts ; donne aux roseaux des épis bruns et '
                                   'au nénuphar du rose.'],
                      'giris': 'Les Nations unies célèbrent le 2 février la Journée mondiale des zones humides. Cette '
                               'date rappelle la Convention sur les zones humides, signée en 1971 dans la ville de '
                               'Ramsar, en Iran. Lacs, marais, roselières et deltas nettoient l’eau, ralentissent les '
                               'crues et abritent d’innombrables oiseaux, poissons et grenouilles.',
                      'h1': 'Journée mondiale des zones humides : fiches gratuites roseaux, nénuphars et oiseaux',
                      'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, comptez ensemble les animaux et '
                               'parlez de ceux qui vivent dans l’eau et de ceux qui vivent dans l’air. S’il y a un lac '
                               'ou un ruisseau près de chez vous, observez les oiseaux de loin et ajoutez au dessin ce '
                               'que vous voyez.',
                      'slug': 'journee-mondiale-des-zones-humides',
                      'tarih_metni': '2 février 2027'},
               'hi': {'aciklama': 'विश्व आर्द्रभूमि दिवस के मुफ़्त पन्ने: बगुले, बत्तख़, मेंढक और कुमुदिनी वाले सरकंडों '
                                  'का रंग भरने का पन्ना, पोस्टर टेम्पलेट, कोलाज के टुकड़े और बनाओ-लिखो होमवर्क पन्ना।',
                      'ad': 'विश्व आर्द्रभूमि दिवस (2 फ़रवरी)',
                      'fikirler': ['कोलाज: बगुला, बत्तख़, मेंढक, सरकंडे और कुमुदिनी काटकर नीले कार्ड पर चिपकाओ और अपनी '
                                   'आर्द्रभूमि बनाओ।',
                                   'पोस्टर: पट्टी पर “आर्द्रभूमि बचाएँ” लिखो और बीच में अपने पास की कोई झील या नदी बनाओ।',
                                   'रंग भरना: पानी को नीले और हरे रंगों से भरो; सरकंडों के ऊपर भूरा और कुमुदिनी को '
                                   'गुलाबी रंग दो।'],
                      'giris': 'संयुक्त राष्ट्र 2 फ़रवरी को विश्व आर्द्रभूमि दिवस मनाता है। यह दिन 1971 में ईरान के '
                               'रामसर शहर में हुए आर्द्रभूमि समझौते की याद में है। झीलें, दलदल, सरकंडों के झुरमुट और '
                               'डेल्टा पानी साफ़ करते हैं, बाढ़ को धीमा करते हैं और अनगिनत पक्षियों, मछलियों और मेंढकों '
                               'का घर होते हैं।',
                      'h1': 'विश्व आर्द्रभूमि दिवस गतिविधियाँ: सरकंडे, कुमुदिनी और पक्षियों के मुफ़्त पन्ने',
                      'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले साथ में जानवर गिनें और बात करें कि '
                               'कौन पानी में रहता है और कौन हवा में। पास में कोई झील या नदी हो तो दूर से पक्षियों को '
                               'देखें और जो दिखे उसे चित्र में जोड़ें।',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2 फ़रवरी 2027'},
               'pt': {'aciklama': 'Folhas grátis para o Dia Mundial das Zonas Úmidas: desenho para colorir de um juncal '
                                  'com garça, patos, sapo e ninfeias, modelo de cartaz, peças de colagem e folha de '
                                  'tarefa para desenhar e escrever.',
                      'ad': 'Dia Mundial das Zonas Úmidas (2 de fevereiro)',
                      'fikirler': ['Colagem: Recorte a garça, o pato, o sapo, os juncos e a ninfeia e cole numa '
                                   'cartolina azul para montar a sua própria zona úmida.',
                                   'Cartaz: Escreva “Vamos proteger as zonas úmidas” na faixa e desenhe no meio um lago '
                                   'ou riacho perto de você.',
                                   'Colorir: Pinte a água com azuis e verdes; dê pontas marrons aos juncos e cor-de-rosa '
                                   'à ninfeia.'],
                      'giris': 'As Nações Unidas celebram o 2 de fevereiro como Dia Mundial das Zonas Úmidas. A data '
                               'lembra a Convenção sobre Zonas Úmidas, assinada em 1971 na cidade de Ramsar, no Irã. '
                               'Lagos, pântanos, juncais e deltas limpam a água, diminuem as enchentes e são a casa de '
                               'muitíssimas aves, peixes e sapos.',
                      'h1': 'Atividades do Dia Mundial das Zonas Úmidas: folhas grátis de juncos, ninfeias e aves',
                      'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, contem juntos os animais e '
                               'conversem sobre quais vivem na água e quais no ar. Se houver um lago ou riacho por '
                               'perto, observem as aves de longe e acrescentem ao desenho o que virem.',
                      'slug': 'dia-mundial-das-zonas-umidas',
                      'tarih_metni': '2 de fevereiro de 2027'},
               'ru': {'aciklama': 'Бесплатные листы ко Всемирному дню водно-болотных угодий: раскраска с камышом, '
                                  'цаплей, утками, лягушкой и кувшинками, шаблон плаката, детали для коллажа и лист для '
                                  'задания «нарисуй и напиши».',
                      'ad': 'Всемирный день водно-болотных угодий (2 февраля)',
                      'fikirler': ['Коллаж: вырежи цаплю, утку, лягушку, камыши и кувшинку и наклей на синий картон — '
                                   'получится твоё собственное болотце.',
                                   'Плакат: напиши на ленте «Берегите водно-болотные угодья» и нарисуй в центре озеро '
                                   'или ручей рядом с домом.',
                                   'Раскраска: раскрась воду синими и зелёными оттенками, камышам дай коричневые '
                                   'верхушки, а кувшинке — розовый цвет.'],
                      'giris': 'ООН отмечает 2 февраля Всемирный день водно-болотных угодий. В этот день в 1971 году в '
                               'иранском городе Рамсар подписали Конвенцию о водно-болотных угодьях. Озёра, болота, '
                               'камышовые заросли и дельты очищают воду, сдерживают паводки и служат домом для множества '
                               'птиц, рыб и лягушек.',
                      'h1': 'Всемирный день водно-болотных угодий: бесплатные листы с камышом, кувшинками и птицами',
                      'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием посчитайте вместе животных и поговорите, '
                               'кто живёт в воде, а кто в воздухе. Если рядом есть озеро или ручей, понаблюдайте за '
                               'птицами издалека и добавьте увиденное на рисунок.',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2 февраля 2027'},
               'tr': {'aciklama': 'Dünya Sulak Alanlar Günü için ücretsiz kâğıtlar: balıkçıl, ördek, kurbağa ve '
                                  'nilüferli sazlık boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz ödev '
                                  'kâğıdı.',
                      'ad': 'Dünya Sulak Alanlar Günü (2 Şubat)',
                      'fikirler': ['Kolaj: Balıkçılı, ördeği, kurbağayı, kamışları ve nilüferi kesip mavi bir kartona '
                                   'yapıştır; kendi sulak alanını kur.',
                                   'Afiş: Üst şeride “Sulak alanları koruyalım” yaz, ortaya yakınındaki bir gölü ya da '
                                   'dereyi çiz.',
                                   'Boyama: Suyu mavi ve yeşil tonlarla boya; kamışlara kahverengi püskül, nilüfere '
                                   'pembe ver.'],
                      'giris': 'Birleşmiş Milletler 2 Şubat’ı Dünya Sulak Alanlar Günü olarak kutlar. Bu tarih, 1971’de '
                               'İran’ın Ramsar kentinde imzalanan Sulak Alanlar Sözleşmesi’nin yıl dönümüdür. Göller, '
                               'bataklıklar, sazlıklar ve deltalar suyu temizler, selleri yavaşlatır ve sayısız kuşa, '
                               'balığa ve kurbağaya yuva olur.',
                      'h1': 'Dünya Sulak Alanlar Günü etkinlikleri: sazlık, nilüfer ve kuş kâğıtları (ücretsiz)',
                      'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce resimdeki canlıları birlikte sayın ve '
                               'hangisinin suda, hangisinin havada yaşadığını konuşun. Yakınınızda bir göl ya da dere '
                               'varsa, kuşları uzaktan izleyip gördüklerinizi resme ekleyin.',
                      'slug': 'dunya-sulak-alanlar-gunu',
                      'tarih_metni': '2 Şubat 2027'},
               'ur': {'aciklama': 'آب گاہوں کے عالمی دن کے مفت صفحات: بگلے، بطخوں، مینڈک اور کنول والے سرکنڈوں کا رنگ '
                                  'بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ، کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک صفحہ۔',
                      'ad': 'آب گاہوں کا عالمی دن (2 فروری)',
                      'fikirler': ['کولاژ: بگلا، بطخ، مینڈک، سرکنڈے اور کنول کاٹ کر نیلے کارڈ پر چپکائیں اور اپنی آب گاہ '
                                   'بنائیں۔',
                                   'پوسٹر: پٹی پر “آب گاہوں کو بچائیں” لکھیں اور بیچ میں اپنے قریب کی کوئی جھیل یا ندی '
                                   'بنائیں۔',
                                   'رنگ بھرنا: پانی کو نیلے اور سبز رنگوں سے بھریں؛ سرکنڈوں کے سرے بھورے اور کنول گلابی '
                                   'کریں۔'],
                      'giris': 'اقوام متحدہ 2 فروری کو آب گاہوں کا عالمی دن مناتی ہے۔ یہ دن 1971 میں ایران کے شہر رامسر '
                               'میں آب گاہوں کے معاہدے پر دستخط کی یاد میں ہے۔ جھیلیں، دلدلیں، سرکنڈوں کے جھنڈ اور ڈیلٹا '
                               'پانی صاف کرتے ہیں، سیلاب کو آہستہ کرتے ہیں اور بے شمار پرندوں، مچھلیوں اور مینڈکوں کا '
                               'گھر ہوتے ہیں۔',
                      'h1': 'آب گاہوں کے عالمی دن کی سرگرمیاں: سرکنڈوں، کنول اور پرندوں کے مفت صفحے',
                      'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے مل کر جانور گنیں اور بات کریں کہ کون '
                               'پانی میں رہتا ہے اور کون ہوا میں۔ قریب کوئی جھیل یا ندی ہو تو دور سے پرندے دیکھیں اور جو '
                               'نظر آئے اسے تصویر میں شامل کریں۔',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2 فروری 2027'},
               'zh': {'aciklama': '世界湿地日免费练习纸：有苍鹭、鸭子、青蛙和睡莲的芦苇荡涂色页、海报模板、拼贴素材和画一画写一写作业纸。',
                      'ad': '世界湿地日（2月2日）',
                      'fikirler': ['拼贴：剪下苍鹭、鸭子、青蛙、芦苇和睡莲，贴在蓝色卡纸上，做一片你自己的湿地。',
                                   '海报：在彩带上写“保护湿地”，在中间画你家附近的湖或小溪。',
                                   '涂色：用蓝色和绿色涂水，芦苇顶端涂棕色，睡莲涂粉色。'],
                      'giris': '联合国把2月2日定为世界湿地日。这一天是1971年在伊朗拉姆萨尔市签订《湿地公约》的纪念日。湖泊、沼泽、芦苇荡和三角洲能净化水、减缓洪水，还是无数鸟、鱼和青蛙的家。',
                      'h1': '世界湿地日手工：免费芦苇、睡莲和水鸟涂色与拼贴纸',
                      'ipucu': '纸上没有文字和数字。涂色前，一起数一数画里的动物，说说哪些住在水里、哪些在空中飞。如果附近有湖或小溪，可以远远地观察水鸟，把看到的加到画里。',
                      'slug': 'world-wetlands-day',
                      'tarih_metni': '2027年2月2日'}},
     'slug': 'dunya-sulak-alanlar-gunu',
     'tarih': '2027-02-02',
     'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية لليوم الدولي للطاقة النظيفة: صفحة تلوين فيها توربينات رياح وألواح شمسية '
                               'وناعورة ماء، وقالب ملصق، وقطع كولاج، وورقة واجب للرسم والكتابة.',
                   'ad': 'اليوم الدولي للطاقة النظيفة (26 يناير)',
                   'fikirler': ['كولاج: قصّ التوربين والشمس والناعورة والألواح والصقها على ورق مقوّى لتبني قريتك '
                                'الخاصة بالطاقة النظيفة.',
                                'ملصق: اكتب على الشريط «الشمس والرياح طاقتنا» وارسم في الوسط مدينة تعمل بالطاقة '
                                'النظيفة.',
                                'تلوين: لوّن السماء بالأزرق الفاتح والتلال بالأخضر والألواح بالأزرق الداكن، واترك '
                                'التوربينات بيضاء.'],
                   'giris': 'تحتفل الأمم المتحدة في 26 يناير باليوم الدولي للطاقة النظيفة، وهو يوم تأسيس الوكالة '
                            'الدولية للطاقة المتجددة (إيرينا) عام 2009. الرياح والشمس والمياه الجارية تنتج الكهرباء '
                            'دون أن تلوّث الهواء، ويذكّرنا هذا اليوم بأن تصل الطاقة النظيفة إلى الجميع.',
                   'h1': 'أنشطة اليوم الدولي للطاقة النظيفة: أوراق مجانية لتوربينات الرياح والألواح الشمسية',
                   'ipucu': 'لا توجد في الأوراق كلمات ولا أرقام. قبل التلوين ابحثوا معاً عمّا ينتج الكهرباء في الرسم: '
                            'التوربينات والألواح والناعورة. ثم تحدّثوا عن طرق صغيرة لتوفير الطاقة في البيت، مثل إطفاء '
                            'الأضواء وفصل الشواحن.',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '26 يناير 2027'},
            'bn': {'aciklama': 'আন্তর্জাতিক পরিচ্ছন্ন জ্বালানি দিবসের বিনামূল্যে পাতা: বায়ুকল, সৌর প্যানেল আর জলচাকা '
                               'নিয়ে রং করার পাতা, পোস্টার টেমপ্লেট, কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                   'ad': 'আন্তর্জাতিক পরিচ্ছন্ন জ্বালানি দিবস (২৬ জানুয়ারি)',
                   'fikirler': ['কোলাজ: বায়ুকল, সূর্য, জলচাকা আর প্যানেলগুলো কেটে কার্ডে আঠা দিয়ে লাগাও; নিজের '
                                'পরিচ্ছন্ন জ্বালানির গ্রাম বানাও।',
                                'পোস্টার: ফিতায় “রোদ আর বাতাস আমাদের শক্তি” লেখো আর মাঝখানে পরিচ্ছন্ন জ্বালানিতে চলা '
                                'একটি শহর আঁকো।',
                                'রং করা: আকাশ হালকা নীল, পাহাড় সবুজ আর প্যানেল গাঢ় নীল করো; বায়ুকল সাদা রাখো।'],
                   'giris': 'জাতিসংঘ ২৬ জানুয়ারিকে আন্তর্জাতিক পরিচ্ছন্ন জ্বালানি দিবস হিসেবে পালন করে। ২০০৯ সালে এই '
                            'দিনে আন্তর্জাতিক নবায়নযোগ্য জ্বালানি সংস্থা (IRENA) প্রতিষ্ঠিত হয়। বাতাস, রোদ আর বয়ে '
                            'চলা পানি বাতাস দূষিত না করেই বিদ্যুৎ তৈরি করে; এই দিন মনে করিয়ে দেয়, পরিচ্ছন্ন '
                            'জ্বালানি সবার কাছে পৌঁছানো দরকার।',
                   'h1': 'আন্তর্জাতিক পরিচ্ছন্ন জ্বালানি দিবসের কাজ: বায়ুকল আর সৌর প্যানেলের বিনামূল্যে পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। রং করার আগে একসঙ্গে খুঁজুন ছবিতে কোনগুলো বিদ্যুৎ '
                            'তৈরি করে: বায়ুকল, প্যানেল, জলচাকা। তারপর ঘরে বিদ্যুৎ বাঁচানোর ছোট উপায় নিয়ে কথা বলুন, '
                            'যেমন বাতি আর চার্জার বন্ধ রাখা।',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '২৬ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free pages for the International Day of Clean Energy: a coloring page with wind '
                               'turbines, solar panels and a water wheel, a poster template, collage pieces and a '
                               'draw-and-write homework page.',
                   'ad': 'International Day of Clean Energy (26 January)',
                   'fikirler': ['Collage: Cut out the turbine, the sun, the water wheel and the panels and glue them '
                                'on card to build your own clean energy village.',
                                'Poster: Write “Sun and wind are our energy” on the ribbon and draw a city powered by '
                                'clean energy in the middle.',
                                'Coloring: Color the sky light blue, the hills green and the panels dark blue; leave '
                                'the turbines white.'],
                   'giris': 'The United Nations marks 26 January as the International Day of Clean Energy. The date '
                            'is the founding day of the International Renewable Energy Agency (IRENA) in 2009. Wind, '
                            'sun and flowing water make electricity without polluting the air, and the day is a '
                            'reminder to bring clean energy to everyone.',
                   'h1': 'International Day of Clean Energy activities: free wind turbine and solar panel pages',
                   'ipucu': 'The pages have no words or numbers. Before coloring, find together the things in the '
                            'picture that make electricity: the turbines, the panels, the water wheel. Then talk '
                            'about small ways to save energy at home, like switching off lights and chargers.',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '26 January 2027'},
            'es': {'aciklama': 'Hojas gratis para el Día Internacional de la Energía Limpia: dibujo para colorear con '
                               'aerogeneradores, paneles solares y una rueda hidráulica, plantilla de cartel, piezas '
                               'de collage y hoja de tarea para dibujar y escribir.',
                   'ad': 'Día Internacional de la Energía Limpia (26 de enero)',
                   'fikirler': ['Collage: Recorta el aerogenerador, el sol, la rueda hidráulica y los paneles y '
                                'pégalos en una cartulina para crear tu propio pueblo de energía limpia.',
                                'Cartel: Escribe “El sol y el viento son nuestra energía” en la cinta y dibuja en el '
                                'centro una ciudad que funciona con energía limpia.',
                                'Colorear: Pinta el cielo de celeste, las colinas de verde y los paneles de azul '
                                'oscuro; deja blancos los aerogeneradores.'],
                   'giris': 'Las Naciones Unidas celebran el 26 de enero el Día Internacional de la Energía Limpia. '
                            'Es la fecha en que se fundó la Agencia Internacional de Energías Renovables (IRENA), en '
                            '2009. El viento, el sol y el agua en movimiento producen electricidad sin contaminar el '
                            'aire, y este día recuerda que la energía limpia debe llegar a todos.',
                   'h1': 'Actividades del Día Internacional de la Energía Limpia: hojas gratis de aerogeneradores y '
                         'paneles solares',
                   'ipucu': 'Las hojas no tienen palabras ni números. Antes de colorear, busquen juntos lo que '
                            'produce electricidad en el dibujo: aerogeneradores, paneles y rueda hidráulica. Luego '
                            'hablen de pequeñas formas de ahorrar energía en casa, como apagar luces y cargadores.',
                   'slug': 'dia-internacional-de-la-energia-limpia',
                   'tarih_metni': '26 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée internationale de l’énergie propre : coloriage avec '
                               'éoliennes, panneaux solaires et roue à aubes, modèle d’affiche, pièces de collage et '
                               'fiche de devoir à dessiner et écrire.',
                   'ad': 'Journée internationale de l’énergie propre (26 janvier)',
                   'fikirler': ['Collage : découpe l’éolienne, le soleil, la roue à aubes et les panneaux et '
                                'colle-les sur un carton pour créer ton village à énergie propre.',
                                'Affiche : écris « Le soleil et le vent sont notre énergie » sur le ruban et dessine '
                                'au milieu une ville qui marche à l’énergie propre.',
                                'Coloriage : colorie le ciel en bleu clair, les collines en vert et les panneaux en '
                                'bleu foncé ; laisse les éoliennes blanches.'],
                   'giris': 'Les Nations unies célèbrent le 26 janvier la Journée internationale de l’énergie propre. '
                            'C’est le jour de la création de l’Agence internationale pour les énergies renouvelables '
                            '(IRENA), en 2009. Le vent, le soleil et l’eau qui coule produisent de l’électricité sans '
                            'polluer l’air, et cette journée rappelle que l’énergie propre doit arriver à tous.',
                   'h1': 'Journée internationale de l’énergie propre : fiches gratuites éoliennes et panneaux '
                         'solaires',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, cherchez ensemble ce qui '
                            'produit de l’électricité sur le dessin : éoliennes, panneaux, roue à aubes. Parlez '
                            'ensuite des petits gestes pour économiser l’énergie à la maison, comme éteindre les '
                            'lumières et les chargeurs.',
                   'slug': 'journee-internationale-de-l-energie-propre',
                   'tarih_metni': '26 janvier 2027'},
            'hi': {'aciklama': 'अंतरराष्ट्रीय स्वच्छ ऊर्जा दिवस के मुफ़्त पन्ने: पवन टर्बाइन, सोलर पैनल और पनचक्की '
                               'वाला रंग भरने का पन्ना, पोस्टर टेम्पलेट, कोलाज के टुकड़े और बनाओ-लिखो होमवर्क पन्ना।',
                   'ad': 'अंतरराष्ट्रीय स्वच्छ ऊर्जा दिवस (26 जनवरी)',
                   'fikirler': ['कोलाज: टर्बाइन, सूरज, पनचक्की और पैनल काटकर कार्ड पर चिपकाओ और अपना स्वच्छ ऊर्जा '
                                'वाला गाँव बनाओ।',
                                'पोस्टर: पट्टी पर “धूप और हवा हमारी ऊर्जा” लिखो और बीच में स्वच्छ ऊर्जा से चलने वाला '
                                'शहर बनाओ।',
                                'रंग भरना: आसमान हल्का नीला, पहाड़ियाँ हरी और पैनल गहरे नीले रंग से भरो; टर्बाइन '
                                'सफ़ेद छोड़ दो।'],
                   'giris': 'संयुक्त राष्ट्र 26 जनवरी को अंतरराष्ट्रीय स्वच्छ ऊर्जा दिवस मनाता है। इसी दिन 2009 में '
                            'अंतरराष्ट्रीय नवीकरणीय ऊर्जा एजेंसी (IRENA) की स्थापना हुई थी। हवा, धूप और बहता पानी हवा '
                            'को गंदा किए बिना बिजली बनाते हैं, और यह दिन याद दिलाता है कि स्वच्छ ऊर्जा सब तक पहुँचे।',
                   'h1': 'अंतरराष्ट्रीय स्वच्छ ऊर्जा दिवस गतिविधियाँ: पवन चक्की और सोलर पैनल के मुफ़्त पन्ने',
                   'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले मिलकर ढूँढें कि चित्र में बिजली कौन '
                            'बनाता है: टर्बाइन, पैनल, पनचक्की। फिर घर में बिजली बचाने के छोटे तरीक़ों पर बात करें, '
                            'जैसे बत्ती और चार्जर बंद करना।',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '26 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia Internacional da Energia Limpa: desenho para colorir com '
                               'turbinas eólicas, painéis solares e roda d’água, modelo de cartaz, peças de colagem e '
                               'folha de tarefa para desenhar e escrever.',
                   'ad': 'Dia Internacional da Energia Limpa (26 de janeiro)',
                   'fikirler': ['Colagem: Recorte a turbina, o sol, a roda d’água e os painéis e cole numa cartolina '
                                'para montar a sua vila de energia limpa.',
                                'Cartaz: Escreva “O sol e o vento são a nossa energia” na faixa e desenhe no meio uma '
                                'cidade movida a energia limpa.',
                                'Colorir: Pinte o céu de azul-claro, os morros de verde e os painéis de azul-escuro; '
                                'deixe as turbinas brancas.'],
                   'giris': 'As Nações Unidas celebram o 26 de janeiro como Dia Internacional da Energia Limpa. É a '
                            'data de fundação da Agência Internacional de Energia Renovável (IRENA), em 2009. O '
                            'vento, o sol e a água corrente produzem eletricidade sem poluir o ar, e o dia lembra que '
                            'a energia limpa deve chegar a todos.',
                   'h1': 'Atividades do Dia Internacional da Energia Limpa: folhas grátis de turbinas eólicas e '
                         'painéis solares',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, procurem juntos o que produz '
                            'eletricidade no desenho: turbinas, painéis e roda d’água. Depois conversem sobre '
                            'pequenas formas de economizar energia em casa, como apagar luzes e carregadores.',
                   'slug': 'dia-internacional-da-energia-limpa',
                   'tarih_metni': '26 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы к Международному дню чистой энергии: раскраска с ветряками, '
                               'солнечными панелями и водяным колесом, шаблон плаката, детали для коллажа и лист для '
                               'задания «нарисуй и напиши».',
                   'ad': 'Международный день чистой энергии (26 января)',
                   'fikirler': ['Коллаж: вырежи ветряк, солнце, водяное колесо и панели и наклей на картон — '
                                'получится твоя деревня чистой энергии.',
                                'Плакат: напиши на ленте «Солнце и ветер — наша энергия» и нарисуй в центре город, '
                                'который работает на чистой энергии.',
                                'Раскраска: раскрась небо голубым, холмы зелёным, а панели тёмно-синим; ветряки '
                                'оставь белыми.'],
                   'giris': 'ООН отмечает 26 января Международный день чистой энергии. В этот день в 2009 году было '
                            'основано Международное агентство по возобновляемым источникам энергии (IRENA). Ветер, '
                            'солнце и текущая вода дают электричество, не загрязняя воздух, а этот день напоминает, '
                            'что чистая энергия должна быть у всех.',
                   'h1': 'Международный день чистой энергии: бесплатные листы с ветряками и солнечными панелями',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием найдите вместе, что на рисунке '
                            'вырабатывает электричество: ветряки, панели, водяное колесо. Потом поговорите о '
                            'маленьких способах беречь энергию дома, например выключать свет и зарядки.',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '26 января 2027'},
            'tr': {'aciklama': 'Uluslararası Temiz Enerji Günü için ücretsiz kâğıtlar: rüzgâr türbinleri, güneş '
                               'panelleri ve su çarkıyla boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz '
                               'ödev kâğıdı.',
                   'ad': 'Uluslararası Temiz Enerji Günü (26 Ocak)',
                   'fikirler': ['Kolaj: Türbini, güneşi, su çarkını ve panelleri kesip bir kartona yapıştır; kendi '
                                'temiz enerji köyünü kur.',
                                'Afiş: Üst şeride “Güneş ve rüzgâr bizim enerjimiz” yaz, ortaya temiz enerjiyle '
                                'çalışan bir şehir çiz.',
                                'Boyama: Gökyüzünü açık maviye, tepeleri yeşile, panelleri koyu maviye boya; '
                                'türbinleri beyaz bırak.'],
                   'giris': 'Birleşmiş Milletler 26 Ocak’ı Uluslararası Temiz Enerji Günü olarak kutlar. Bu tarih, '
                            'Uluslararası Yenilenebilir Enerji Ajansı’nın (IRENA) 2009’da kuruluş günüdür. Rüzgâr, '
                            'güneş ve akan su havayı kirletmeden elektrik üretir; bu gün, temiz enerjinin herkese '
                            'ulaşmasını hatırlatır.',
                   'h1': 'Uluslararası Temiz Enerji Günü etkinlikleri: rüzgâr türbini ve güneş paneli kâğıtları '
                         '(ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce resimde elektrik üreten şeyleri birlikte '
                            'bulun: türbin, panel, su çarkı. Sonra evde ışığı ve şarj aletini gereksiz yere açık '
                            'bırakmamak gibi küçük tasarruf fikirleri konuşun.',
                   'slug': 'temiz-enerji-gunu',
                   'tarih_metni': '26 Ocak 2027'},
            'ur': {'aciklama': 'صاف توانائی کے عالمی دن کے مفت صفحات: ہوائی ٹربائن، سولر پینل اور پن چکی والا رنگ '
                               'بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ، کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک صفحہ۔',
                   'ad': 'صاف توانائی کا عالمی دن (26 جنوری)',
                   'fikirler': ['کولاژ: ٹربائن، سورج، پن چکی اور پینل کاٹ کر کارڈ پر چپکائیں اور اپنا صاف توانائی '
                                'والا گاؤں بنائیں۔',
                                'پوسٹر: پٹی پر “دھوپ اور ہوا ہماری توانائی” لکھیں اور بیچ میں صاف توانائی سے چلنے '
                                'والا شہر بنائیں۔',
                                'رنگ بھرنا: آسمان ہلکا نیلا، پہاڑیاں سبز اور پینل گہرے نیلے کریں؛ ٹربائن سفید رہنے '
                                'دیں۔'],
                   'giris': 'اقوام متحدہ 26 جنوری کو صاف توانائی کا عالمی دن مناتی ہے۔ اسی دن 2009 میں قابل تجدید '
                            'توانائی کی بین الاقوامی ایجنسی (IRENA) قائم ہوئی تھی۔ ہوا، دھوپ اور بہتا پانی ہوا کو '
                            'آلودہ کیے بغیر بجلی بناتے ہیں، اور یہ دن یاد دلاتا ہے کہ صاف توانائی سب تک پہنچے۔',
                   'h1': 'صاف توانائی کے عالمی دن کی سرگرمیاں: ہوائی چکیوں اور سولر پینلز کے مفت صفحے',
                   'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے مل کر ڈھونڈیں کہ تصویر میں بجلی کون '
                            'بناتا ہے: ٹربائن، پینل، پن چکی۔ پھر گھر میں بجلی بچانے کے چھوٹے طریقوں پر بات کریں، جیسے '
                            'بتیاں اور چارجر بند کرنا۔',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '26 جنوری 2027'},
            'zh': {'aciklama': '国际清洁能源日免费练习纸：有风力发电机、太阳能板和水车的涂色页、海报模板、拼贴素材和画一画写一写作业纸。',
                   'ad': '国际清洁能源日（1月26日）',
                   'fikirler': ['拼贴：剪下风力发电机、太阳、水车和太阳能板，贴在卡纸上，建一个你自己的清洁能源小村庄。',
                                '海报：在彩带上写“阳光和风是我们的能源”，在中间画一座用清洁能源的城市。',
                                '涂色：天空涂浅蓝色，山坡涂绿色，太阳能板涂深蓝色；风力发电机留白。'],
                   'giris': '联合国把1月26日定为国际清洁能源日。这一天是国际可再生能源机构（IRENA）2009年成立的日子。风、阳光和流水都能发电，而且不会污染空气；这个节日提醒我们，要让每个人都用上清洁能源。',
                   'h1': '国际清洁能源日手工：免费风力发电机和太阳能板涂色与拼贴纸',
                   'ipucu': '纸上没有文字和数字。涂色前，一起找一找画里哪些东西能发电：风力发电机、太阳能板、水车。然后聊聊在家里节约用电的小办法，比如随手关灯、拔掉充电器。',
                   'slug': 'international-day-of-clean-energy',
                   'tarih_metni': '2027年1月26日'}},
  'slug': 'temiz-enerji-gunu',
  'tarih': '2027-01-26',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية لليوم العالمي للثلج: صفحة تلوين فيها رجل ثلج وزلاجة وزلاجات تزلج وجبال '
                               'مثلجة، وقالب ملصق، وقطع كولاج، وورقة واجب للرسم والكتابة.',
                   'ad': 'اليوم العالمي للثلج (17 يناير)',
                   'fikirler': ['كولاج: قصّ رجل الثلج والجبل والزلاجة وزلاجات التزلج وأشجار الصنوبر والصقها على ورق '
                                'مقوّى لتصنع منظر عطلتك الشتوية.',
                                'ملصق: اكتب على الشريط «هيا نلعب في الثلج» وارسم في الوسط لعبتك المفضلة في الثلج.',
                                'تلوين: لوّن السماء بالأزرق الفاتح وأشجار الصنوبر بالأخضر والزلاجة بالأحمر، واترك الثلج '
                                'أبيض واستعمل الرمادي الفاتح للظلال.'],
                   'giris': 'ينظّم الاتحاد الدولي للتزلج والتزلج على اللوح (FIS) اليوم العالمي للثلج كل عام في الأحد '
                            'الثالث من يناير، ليقرّب الأطفال من الثلج ورياضات الشتاء. ويوافق في عام 2027 يوم 17 يناير. '
                            'التزحلق بالزلاجة وبناء رجل الثلج والمشي على الثلج من أحب ألعاب هذا اليوم.',
                   'h1': 'أنشطة اليوم العالمي للثلج: أوراق مجانية لرجل الثلج والزلاجة والجبال المثلجة',
                   'ipucu': 'لا توجد في الأوراق كلمات ولا أرقام. قبل التلوين ابحثوا معًا عن ألعاب الشتاء في الرسم: '
                            'الزلاجة وزلاجات التزلج ورجل الثلج. ثم تحدّثوا عن الملابس التي تدفئنا في الثلج: القبعة '
                            'والقفازات والوشاح.',
                   'slug': 'world-snow-day',
                   'tarih_metni': '17 يناير 2027'},
            'bn': {'aciklama': 'বিশ্ব তুষার দিবসের বিনামূল্যে পাতা: তুষারমানব, স্লেজ, স্কি আর বরফের পাহাড় নিয়ে রং '
                               'করার পাতা, পোস্টার টেমপ্লেট, কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                   'ad': 'বিশ্ব তুষার দিবস (১৭ জানুয়ারি)',
                   'fikirler': ['কোলাজ: তুষারমানব, পাহাড়, স্লেজ, স্কি আর পাইনগাছ কেটে কার্ডে আঠা দিয়ে লাগাও; নিজের '
                                'শীতের ছুটির দৃশ্য বানাও।',
                                'পোস্টার: ফিতায় “চলো বরফে খেলি” লেখো আর মাঝখানে তোমার প্রিয় বরফের খেলা আঁকো।',
                                'রং করা: আকাশ হালকা নীল, পাইন সবুজ আর স্লেজ লাল করো; বরফ সাদা রাখো আর ছায়া হালকা ধূসর '
                                'দাও।'],
                   'giris': 'বিশ্ব তুষার দিবস প্রতি বছর জানুয়ারির তৃতীয় রবিবার আন্তর্জাতিক স্কি ও স্নোবোর্ড ফেডারেশন '
                            '(FIS) আয়োজন করে, যাতে শিশুরা বরফ আর শীতের খেলার সঙ্গে পরিচিত হয়। ২০২৭ সালে দিনটি ১৭ '
                            'জানুয়ারি। স্লেজে চড়া, তুষারমানব বানানো আর বরফে হাঁটা এই দিনের সবচেয়ে প্রিয় খেলা।',
                   'h1': 'বিশ্ব তুষার দিবসের কাজ: তুষারমানব, স্লেজ আর বরফের পাহাড়ের বিনামূল্যে পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। রং করার আগে একসঙ্গে ছবিতে শীতের খেলা খুঁজুন: স্লেজ, '
                            'স্কি, তুষারমানব। তারপর বরফে গরম রাখার কাপড় নিয়ে কথা বলুন: টুপি, দস্তানা আর মাফলার।',
                   'slug': 'world-snow-day',
                   'tarih_metni': '১৭ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free pages for World Snow Day: a coloring page with a snowman, a sled, skis and snowy '
                               'mountains, a poster template, collage pieces and a draw-and-write homework page.',
                   'ad': 'World Snow Day (17 January)',
                   'fikirler': ['Collage: Cut out the snowman, the mountain, the sled, the skis and the pine trees and '
                                'glue them on card to build your own winter holiday scene.',
                                'Poster: Write “Let’s play in the snow” on the ribbon and draw your favorite snow game '
                                'in the middle.',
                                'Coloring: Color the sky light blue, the pines green and the sled red; leave the snow '
                                'white and use light gray for shadows.'],
                   'giris': 'World Snow Day is organised every year on the third Sunday of January by the International '
                            'Ski and Snowboard Federation (FIS) to bring children to the snow and to winter sports. In '
                            '2027 it falls on 17 January. Sledding, building a snowman and walking in the snow are the '
                            'favorite games of the day.',
                   'h1': 'World Snow Day activities: free snowman, sled and snowy mountain pages',
                   'ipucu': 'The pages have no words or numbers. Before coloring, find the winter games in the picture '
                            'together: the sled, the skis, the snowman. Then talk about the clothes that keep us warm '
                            'in the snow: a hat, mittens and a scarf.',
                   'slug': 'world-snow-day',
                   'tarih_metni': '17 January 2027'},
            'es': {'aciklama': 'Hojas gratis para el Día Mundial de la Nieve: dibujo para colorear con muñeco de nieve, '
                               'trineo, esquís y montañas nevadas, plantilla de cartel, piezas de collage y hoja de '
                               'tarea para dibujar y escribir.',
                   'ad': 'Día Mundial de la Nieve (17 de enero)',
                   'fikirler': ['Collage: Recorta el muñeco de nieve, la montaña, el trineo, los esquís y los pinos y '
                                'pégalos en una cartulina para crear tu propio paisaje de vacaciones de invierno.',
                                'Cartel: Escribe “¡A jugar en la nieve!” en la cinta y dibuja en el centro tu juego de '
                                'nieve favorito.',
                                'Colorear: Pinta el cielo de celeste, los pinos de verde y el trineo de rojo; deja la '
                                'nieve blanca y usa gris claro para las sombras.'],
                   'giris': 'El Día Mundial de la Nieve lo organiza cada año, el tercer domingo de enero, la Federación '
                            'Internacional de Esquí y Snowboard (FIS) para acercar a los niños a la nieve y a los '
                            'deportes de invierno. En 2027 cae el 17 de enero. Tirarse en trineo, hacer un muñeco de '
                            'nieve y caminar por la nieve son los juegos favoritos del día.',
                   'h1': 'Actividades del Día Mundial de la Nieve: hojas gratis de muñeco de nieve, trineo y montañas '
                         'nevadas',
                   'ipucu': 'Las hojas no tienen palabras ni números. Antes de colorear, busquen juntos los juegos de '
                            'invierno del dibujo: el trineo, los esquís y el muñeco de nieve. Luego hablen de la ropa '
                            'que nos abriga en la nieve: gorro, manoplas y bufanda.',
                   'slug': 'dia-mundial-de-la-nieve',
                   'tarih_metni': '17 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée mondiale de la neige : coloriage avec bonhomme de '
                               'neige, luge, skis et montagnes enneigées, modèle d’affiche, pièces de collage et fiche '
                               'de devoir à dessiner et écrire.',
                   'ad': 'Journée mondiale de la neige (17 janvier)',
                   'fikirler': ['Collage : découpe le bonhomme de neige, la montagne, la luge, les skis et les sapins '
                                'et colle-les sur un carton pour créer ton paysage de vacances d’hiver.',
                                'Affiche : écris « Allons jouer dans la neige » sur le ruban et dessine au milieu ton '
                                'jeu de neige préféré.',
                                'Coloriage : colorie le ciel en bleu clair, les sapins en vert et la luge en rouge ; '
                                'laisse la neige blanche et mets du gris clair pour les ombres.'],
                   'giris': 'La Journée mondiale de la neige est organisée chaque année, le troisième dimanche de '
                            'janvier, par la Fédération internationale de ski et de snowboard (FIS) pour faire '
                            'découvrir la neige et les sports d’hiver aux enfants. En 2027, elle tombe le 17 janvier. '
                            'Faire de la luge, construire un bonhomme de neige et marcher dans la neige sont les jeux '
                            'préférés de la journée.',
                   'h1': 'Journée mondiale de la neige : fiches gratuites bonhomme de neige, luge et montagnes '
                         'enneigées',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, cherchez ensemble les jeux '
                            'd’hiver sur le dessin : la luge, les skis, le bonhomme de neige. Parlez ensuite des '
                            'vêtements qui tiennent chaud dans la neige : bonnet, moufles et écharpe.',
                   'slug': 'journee-mondiale-de-la-neige',
                   'tarih_metni': '17 janvier 2027'},
            'hi': {'aciklama': 'विश्व हिम दिवस के मुफ़्त पन्ने: स्नोमैन, स्लेज, स्की और बर्फ़ीले पहाड़ों वाला रंग भरने '
                               'का पन्ना, पोस्टर टेम्पलेट, कोलाज के टुकड़े और बनाओ-लिखो होमवर्क पन्ना।',
                   'ad': 'विश्व हिम दिवस (17 जनवरी)',
                   'fikirler': ['कोलाज: स्नोमैन, पहाड़, स्लेज, स्की और चीड़ के पेड़ काटकर कार्ड पर चिपकाओ और अपनी '
                                'सर्दियों की छुट्टी का दृश्य बनाओ।',
                                'पोस्टर: पट्टी पर “चलो बर्फ़ में खेलें” लिखो और बीच में अपना पसंदीदा बर्फ़ का खेल बनाओ।',
                                'रंग भरना: आसमान हल्का नीला, चीड़ हरे और स्लेज लाल रंग से भरो; बर्फ़ सफ़ेद छोड़ो और '
                                'छाया हल्की स्लेटी करो।'],
                   'giris': 'विश्व हिम दिवस हर साल जनवरी के तीसरे रविवार को अंतरराष्ट्रीय स्की और स्नोबोर्ड महासंघ '
                            '(FIS) मनाता है, ताकि बच्चे बर्फ़ और सर्दियों के खेलों से जुड़ें। 2027 में यह 17 जनवरी को '
                            'है। स्लेज पर फिसलना, स्नोमैन बनाना और बर्फ़ पर चलना इस दिन के सबसे पसंदीदा खेल हैं।',
                   'h1': 'विश्व हिम दिवस गतिविधियाँ: स्नोमैन, स्लेज और बर्फ़ीले पहाड़ के मुफ़्त पन्ने',
                   'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले मिलकर चित्र में सर्दियों के खेल '
                            'ढूँढें: स्लेज, स्की, स्नोमैन। फिर बर्फ़ में गरम रखने वाले कपड़ों की बात करें: टोपी, '
                            'दस्ताने और मफ़लर।',
                   'slug': 'world-snow-day',
                   'tarih_metni': '17 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia Mundial da Neve: desenho para colorir com boneco de neve, '
                               'trenó, esquis e montanhas nevadas, modelo de cartaz, peças de colagem e folha de tarefa '
                               'para desenhar e escrever.',
                   'ad': 'Dia Mundial da Neve (17 de janeiro)',
                   'fikirler': ['Colagem: Recorte o boneco de neve, a montanha, o trenó, os esquis e os pinheiros e '
                                'cole numa cartolina para montar a sua paisagem de férias de inverno.',
                                'Cartaz: Escreva “Vamos brincar na neve” na faixa e desenhe no meio a sua brincadeira '
                                'de neve preferida.',
                                'Colorir: Pinte o céu de azul-claro, os pinheiros de verde e o trenó de vermelho; deixe '
                                'a neve branca e use cinza-claro nas sombras.'],
                   'giris': 'O Dia Mundial da Neve é organizado todo ano, no terceiro domingo de janeiro, pela '
                            'Federação Internacional de Esqui e Snowboard (FIS) para aproximar as crianças da neve e '
                            'dos esportes de inverno. Em 2027 ele cai em 17 de janeiro. Descer de trenó, fazer boneco '
                            'de neve e andar na neve são as brincadeiras preferidas do dia.',
                   'h1': 'Atividades do Dia Mundial da Neve: folhas grátis de boneco de neve, trenó e montanhas nevadas',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, procurem juntos as brincadeiras '
                            'de inverno no desenho: o trenó, os esquis, o boneco de neve. Depois conversem sobre as '
                            'roupas que nos aquecem na neve: gorro, luvas e cachecol.',
                   'slug': 'dia-mundial-da-neve',
                   'tarih_metni': '17 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Всемирному дню снега: раскраска со снеговиком, санками, лыжами и '
                               'снежными горами, шаблон плаката, детали для коллажа и лист для задания «нарисуй и '
                               'напиши».',
                   'ad': 'Всемирный день снега (17 января)',
                   'fikirler': ['Коллаж: вырежи снеговика, гору, санки, лыжи и ёлки и наклей на картон — получится твой '
                                'зимний пейзаж.',
                                'Плакат: напиши на ленте «Давай играть в снегу» и нарисуй в центре свою любимую снежную '
                                'игру.',
                                'Раскраска: раскрась небо голубым, ёлки зелёным, санки красным; снег оставь белым, а '
                                'тени сделай светло-серыми.'],
                   'giris': 'Всемирный день снега каждый год в третье воскресенье января проводит Международная '
                            'федерация лыжного спорта и сноуборда (FIS), чтобы познакомить детей со снегом и зимними '
                            'видами спорта. В 2027 году он приходится на 17 января. Кататься на санках, лепить '
                            'снеговика и гулять по снегу — любимые игры этого дня.',
                   'h1': 'Всемирный день снега: бесплатные листы со снеговиком, санками и снежными горами',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием найдите вместе зимние игры на рисунке: '
                            'санки, лыжи, снеговика. Потом поговорите об одежде, которая греет на снегу: шапке, '
                            'варежках и шарфе.',
                   'slug': 'world-snow-day',
                   'tarih_metni': '17 января 2027'},
            'tr': {'aciklama': 'Dünya Kar Günü için ücretsiz kâğıtlar: kardan adam, kızak, kayak ve karlı dağlarla '
                               'boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Dünya Kar Günü (17 Ocak)',
                   'fikirler': ['Kolaj: Kardan adamı, dağı, kızağı, kayakları ve çamları kesip bir kartona yapıştır; '
                                'kendi kış tatili manzaranı kur.',
                                'Afiş: Üst şeride “Haydi karda oynayalım” yaz, ortaya en sevdiğin kar oyununu çiz.',
                                'Boyama: Gökyüzünü açık maviye, çamları yeşile, kızağı kırmızıya boya; karı beyaz '
                                'bırak, gölgelere açık gri ver.'],
                   'giris': 'Dünya Kar Günü, Uluslararası Kayak ve Snowboard Federasyonu’nun (FIS) çocukları karla ve '
                            'kış sporlarıyla buluşturmak için her yıl Ocak ayının üçüncü pazarı düzenlediği gündür. '
                            '2027’de 17 Ocak’a denk gelir. Kızak kaymak, kardan adam yapmak ve karda yürümek bu günün '
                            'en sevilen oyunlarıdır.',
                   'h1': 'Dünya Kar Günü etkinlikleri: kardan adam, kızak ve karlı dağ kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce resimdeki kış oyunlarını birlikte bulun: '
                            'kızak, kayak, kardan adam. Sonra karda sıcak tutan giysileri konuşun: bere, eldiven ve '
                            'atkı.',
                   'slug': 'dunya-kar-gunu',
                   'tarih_metni': '17 Ocak 2027'},
            'ur': {'aciklama': 'برف کے عالمی دن کے مفت صفحات: برفانی آدمی، سلیج، اسکی اور برفیلے پہاڑوں والا رنگ بھرنے '
                               'کا صفحہ، پوسٹر ٹیمپلیٹ، کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک صفحہ۔',
                   'ad': 'برف کا عالمی دن (17 جنوری)',
                   'fikirler': ['کولاژ: برفانی آدمی، پہاڑ، سلیج، اسکی اور چیڑ کے درخت کاٹ کر کارڈ پر چپکائیں اور اپنی '
                                'سردیوں کی چھٹی کا منظر بنائیں۔',
                                'پوسٹر: پٹی پر “آؤ برف میں کھیلیں” لکھیں اور بیچ میں اپنا پسندیدہ برف کا کھیل بنائیں۔',
                                'رنگ بھرنا: آسمان ہلکا نیلا، چیڑ سبز اور سلیج سرخ کریں؛ برف سفید رہنے دیں اور سائے ہلکے '
                                'سرمئی کریں۔'],
                   'giris': 'برف کا عالمی دن ہر سال جنوری کے تیسرے اتوار کو اسکی اور اسنو بورڈ کی بین الاقوامی فیڈریشن '
                            '(FIS) مناتی ہے، تاکہ بچے برف اور سردیوں کے کھیلوں سے جڑیں۔ 2027 میں یہ 17 جنوری کو ہے۔ '
                            'سلیج پر پھسلنا، برفانی آدمی بنانا اور برف پر چلنا اس دن کے سب سے پسندیدہ کھیل ہیں۔',
                   'h1': 'برف کے عالمی دن کی سرگرمیاں: برفانی آدمی، سلیج اور برفیلے پہاڑ کے مفت صفحے',
                   'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے مل کر تصویر میں سردیوں کے کھیل ڈھونڈیں: '
                            'سلیج، اسکی، برفانی آدمی۔ پھر برف میں گرم رکھنے والے کپڑوں پر بات کریں: ٹوپی، دستانے اور '
                            'مفلر۔',
                   'slug': 'world-snow-day',
                   'tarih_metni': '17 جنوری 2027'},
            'zh': {'aciklama': '世界雪日免费练习纸：有雪人、雪橇、滑雪板和雪山的涂色页、海报模板、拼贴素材和画一画写一写作业纸。',
                   'ad': '世界雪日（1月17日）',
                   'fikirler': ['拼贴：剪下雪人、雪山、雪橇、滑雪板和松树，贴在卡纸上，做一幅你自己的冬季假期风景。',
                                '海报：在彩带上写“一起去玩雪吧”，在中间画出你最喜欢的雪地游戏。',
                                '涂色：天空涂浅蓝色，松树涂绿色，雪橇涂红色；雪留白，阴影用浅灰色。'],
                   'giris': '世界雪日由国际滑雪和单板滑雪联合会（FIS）每年在一月的第三个星期日举办，目的是让孩子们走近冰雪和冬季运动。2027年的世界雪日是1月17日。坐雪橇、堆雪人、在雪地里散步，都是这一天最受欢迎的游戏。',
                   'h1': '世界雪日手工：免费雪人、雪橇和雪山涂色与拼贴纸',
                   'ipucu': '纸上没有文字和数字。涂色前，一起找一找画里的冬季游戏：雪橇、滑雪板、雪人。然后聊聊在雪地里保暖的衣物：帽子、手套和围巾。',
                   'slug': 'world-snow-day',
                   'tarih_metni': '2027年1月17日'}},
  'slug': 'dunya-kar-gunu',
  'tarih': '2027-01-17',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم التوعية بالبطاريق: صفحة تلوين فيها بطاريق على قطع الجليد وجبال جليدية '
                              'وأسماك، وقالب ملصق، وقطع كولاج، وورقة واجب للرسم والكتابة.',
                  'ad': 'يوم التوعية بالبطاريق (20 يناير)',
                  'fikirler': ['كولاج: قصّ البطاريق والصغير والجبل الجليدي والأسماك وقطعة الجليد والصقها على ورق مقوى '
                               'أزرق لتصنع بحرك الجليدي.',
                               'ملصق: اكتب على الشريط «هيا نحمي البطاريق» وارسم في الوسط عائلة البطاريق المفضلة لديك.',
                               'تلوين: لوّن ظهور البطاريق بالأسود واترك بطونها بيضاء، واستعمل البرتقالي للمناقير '
                               'والأقدام، والأزرق للبحر، والأزرق الفاتح للجبال الجليدية.'],
                  'giris': 'يحتفل بيوم التوعية بالبطاريق كل عام في 20 يناير للتعرف إلى البطاريق والبحار الباردة التي '
                           'تعيش فيها. لا تستطيع البطاريق الطيران، لكنها سباحة ماهرة تستعمل أجنحتها كالمجاديف. يعيش '
                           'معظمها في نصف الكرة الجنوبي وتأكل السمك والحبار والكريل.',
                  'h1': 'أنشطة يوم التوعية بالبطاريق: أوراق مجانية للبطاريق والجبال الجليدية والأسماك',
                  'ipucu': 'لا توجد في الأوراق كلمات ولا أرقام. قبل التلوين عدّوا البطاريق في الرسم وابحثوا عن الصغير. '
                           'ثم تحدثوا عن كيف تدفأ البطاريق في البرد: ريش كثيف وطبقة دهن سميكة والتجمع متلاصقة.',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '20 يناير 2027'},
           'bn': {'aciklama': 'পেঙ্গুইন সচেতনতা দিবসের বিনামূল্যে পাতা: বরফের চাঁইয়ে পেঙ্গুইন, হিমশৈল আর মাছ নিয়ে রং '
                              'করার পাতা, পোস্টার টেমপ্লেট, কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                  'ad': 'পেঙ্গুইন সচেতনতা দিবস (২০ জানুয়ারি)',
                  'fikirler': ['কোলাজ: পেঙ্গুইন, ছানা, হিমশৈল, মাছ আর বরফের চাঁই কেটে নীল কার্ডে আঠা দিয়ে লাগাও; '
                               'নিজের বরফের সমুদ্র বানাও।',
                               'পোস্টার: ফিতায় “চলো পেঙ্গুইন বাঁচাই” লেখো আর মাঝখানে তোমার প্রিয় পেঙ্গুইন পরিবার '
                               'আঁকো।',
                               'রং করা: পেঙ্গুইনের পিঠ কালো আর পেট সাদা রাখো; ঠোঁট আর পা কমলা, সমুদ্র নীল আর হিমশৈল '
                               'হালকা নীল করো।'],
                  'giris': 'পেঙ্গুইন সচেতনতা দিবস প্রতি বছর ২০ জানুয়ারি পালিত হয়, পেঙ্গুইন আর তাদের ঠান্ডা সমুদ্র '
                           'চেনার জন্য। পেঙ্গুইন উড়তে পারে না, কিন্তু দারুণ সাঁতারু; ডানা দাঁড়ের মতো ব্যবহার করে। '
                           'বেশির ভাগ পেঙ্গুইন দক্ষিণ গোলার্ধে থাকে আর মাছ, স্কুইড ও ক্রিল খায়।',
                  'h1': 'পেঙ্গুইন সচেতনতা দিবসের কাজ: পেঙ্গুইন, হিমশৈল আর মাছের বিনামূল্যে পাতা',
                  'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। রং করার আগে ছবির পেঙ্গুইনগুলো গুনুন আর ছানাটা খুঁজুন। '
                           'তারপর কথা বলুন পেঙ্গুইন ঠান্ডায় কীভাবে গরম থাকে: ঘন পালক, চর্বির পুরু স্তর আর গা ঘেঁষে '
                           'দাঁড়ানো।',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '২০ জানুয়ারি ২০২৭'},
           'en': {'aciklama': 'Free pages for Penguin Awareness Day: a coloring page with penguins on ice floes, '
                              'icebergs and fish, a poster template, collage pieces and a draw-and-write homework '
                              'page.',
                  'ad': 'Penguin Awareness Day (20 January)',
                  'fikirler': ['Collage: Cut out the penguins, the chick, the iceberg, the fish and the ice floe and '
                               'glue them on blue card to build your own icy sea.',
                               'Poster: Write “Let’s protect penguins” on the ribbon and draw your favorite penguin '
                               'family in the middle.',
                               'Coloring: Color the penguins’ backs black and leave their bellies white; use orange '
                               'for beaks and feet, blue for the sea and light blue for the icebergs.'],
                  'giris': 'Penguin Awareness Day is celebrated every year on 20 January to learn about penguins and '
                           'the cold seas they live in. Penguins cannot fly, but they are excellent swimmers and use '
                           'their wings like paddles. Most of them live in the Southern Hemisphere and eat fish, squid '
                           'and krill.',
                  'h1': 'Penguin Awareness Day activities: free penguin, iceberg and fish pages',
                  'ipucu': 'The pages have no words or numbers. Before coloring, count the penguins in the picture and '
                           'find the chick. Then talk about how penguins keep warm in the cold: thick feathers, a '
                           'layer of fat and huddling together.',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '20 January 2027'},
           'es': {'aciklama': 'Hojas gratis para el Día de Concienciación sobre los Pingüinos: dibujo para colorear '
                              'con pingüinos sobre témpanos, icebergs y peces, plantilla de cartel, piezas de collage '
                              'y hoja de tarea para dibujar y escribir.',
                  'ad': 'Día de Concienciación sobre los Pingüinos (20 de enero)',
                  'fikirler': ['Collage: Recorta los pingüinos, la cría, el iceberg, los peces y el témpano y pégalos '
                               'en una cartulina azul para crear tu propio mar helado.',
                               'Cartel: Escribe “Cuidemos a los pingüinos” en la cinta y dibuja en el centro tu '
                               'familia de pingüinos favorita.',
                               'Colorear: Pinta de negro la espalda de los pingüinos y deja blanca la barriga; usa '
                               'naranja para picos y patas, azul para el mar y celeste para los icebergs.'],
                  'giris': 'El Día de Concienciación sobre los Pingüinos se celebra cada año el 20 de enero para '
                           'conocer a los pingüinos y los mares fríos donde viven. Los pingüinos no pueden volar, pero '
                           'nadan muy bien y usan las alas como remos. La mayoría vive en el hemisferio sur y come '
                           'peces, calamares y kril.',
                  'h1': 'Actividades del Día de los Pingüinos: hojas gratis de pingüinos, icebergs y peces',
                  'ipucu': 'Las hojas no tienen palabras ni números. Antes de colorear, cuenten los pingüinos del '
                           'dibujo y busquen la cría. Luego hablen de cómo se abrigan los pingüinos en el frío: plumas '
                           'densas, una capa de grasa y juntarse unos con otros.',
                  'slug': 'dia-del-pinguino',
                  'tarih_metni': '20 de enero de 2027'},
           'fr': {'aciklama': 'Fiches gratuites pour la Journée de sensibilisation aux manchots : coloriage avec des '
                              'manchots sur la banquise, des icebergs et des poissons, modèle d’affiche, pièces de '
                              'collage et fiche de devoir à dessiner et écrire.',
                  'ad': 'Journée de sensibilisation aux manchots (20 janvier)',
                  'fikirler': ['Collage : découpe les manchots, le petit, l’iceberg, les poissons et le bloc de glace '
                               'et colle-les sur un carton bleu pour créer ta mer glacée.',
                               'Affiche : écris « Protégeons les manchots » sur le ruban et dessine au milieu ta '
                               'famille de manchots préférée.',
                               'Coloriage : colorie le dos des manchots en noir et laisse le ventre blanc ; mets de '
                               'l’orange pour le bec et les pattes, du bleu pour la mer et du bleu clair pour les '
                               'icebergs.'],
                  'giris': 'La Journée de sensibilisation aux manchots est célébrée chaque année le 20 janvier pour '
                           'découvrir les manchots et les mers froides où ils vivent. Les manchots ne volent pas, mais '
                           'ce sont d’excellents nageurs qui se servent de leurs ailes comme de rames. La plupart '
                           'vivent dans l’hémisphère Sud et mangent des poissons, des calmars et du krill.',
                  'h1': 'Journée des manchots : fiches gratuites manchots, icebergs et poissons',
                  'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, comptez les manchots du dessin et '
                           'trouvez le petit. Parlez ensuite de la façon dont les manchots se tiennent chaud : des '
                           'plumes serrées, une couche de graisse et en se serrant les uns contre les autres.',
                  'slug': 'journee-des-manchots',
                  'tarih_metni': '20 janvier 2027'},
           'hi': {'aciklama': 'पेंगुइन जागरूकता दिवस के मुफ़्त पन्ने: बर्फ़ की सिल्लियों पर पेंगुइन, हिमखंडों और '
                              'मछलियों वाला रंग भरने का पन्ना, पोस्टर टेम्पलेट, कोलाज के टुकड़े और बनाओ-लिखो होमवर्क '
                              'पन्ना।',
                  'ad': 'पेंगुइन जागरूकता दिवस (20 जनवरी)',
                  'fikirler': ['कोलाज: पेंगुइन, बच्चा, हिमखंड, मछलियाँ और बर्फ़ की सिल्ली काटकर नीले कार्ड पर चिपकाओ '
                               'और अपना बर्फ़ीला समुद्र बनाओ।',
                               'पोस्टर: पट्टी पर “चलो पेंगुइन बचाएँ” लिखो और बीच में अपना पसंदीदा पेंगुइन परिवार बनाओ।',
                               'रंग भरना: पेंगुइन की पीठ काली और पेट सफ़ेद रखो; चोंच और पैर नारंगी, समुद्र नीला और '
                               'हिमखंड हल्के नीले करो।'],
                  'giris': 'पेंगुइन जागरूकता दिवस हर साल 20 जनवरी को पेंगुइन और उनके ठंडे समुद्रों को जानने के लिए '
                           'मनाया जाता है। पेंगुइन उड़ नहीं सकते, पर बहुत अच्छे तैराक हैं और पंखों को चप्पू की तरह '
                           'चलाते हैं। ज़्यादातर पेंगुइन दक्षिणी गोलार्ध में रहते हैं और मछली, स्क्विड और क्रिल खाते '
                           'हैं।',
                  'h1': 'पेंगुइन जागरूकता दिवस गतिविधियाँ: पेंगुइन, हिमखंड और मछली के मुफ़्त पन्ने',
                  'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले चित्र में पेंगुइन गिनें और बच्चे को '
                           'ढूँढें। फिर बात करें कि पेंगुइन ठंड में कैसे गरम रहते हैं: घने पंख, चर्बी की मोटी परत और '
                           'एक-दूसरे से सटकर खड़े होना।',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '20 जनवरी 2027'},
           'pt': {'aciklama': 'Folhas grátis para o Dia de Conscientização sobre os Pinguins: desenho para colorir com '
                              'pinguins sobre blocos de gelo, icebergs e peixes, modelo de cartaz, peças de colagem e '
                              'folha de tarefa para desenhar e escrever.',
                  'ad': 'Dia de Conscientização sobre os Pinguins (20 de janeiro)',
                  'fikirler': ['Colagem: Recorte os pinguins, o filhote, o iceberg, os peixes e o bloco de gelo e cole '
                               'numa cartolina azul para montar o seu mar gelado.',
                               'Cartaz: Escreva “Vamos proteger os pinguins” na faixa e desenhe no meio a sua família '
                               'de pinguins preferida.',
                               'Colorir: Pinte as costas dos pinguins de preto e deixe a barriga branca; use laranja '
                               'no bico e nos pés, azul no mar e azul-claro nos icebergs.'],
                  'giris': 'O Dia de Conscientização sobre os Pinguins é celebrado todo ano em 20 de janeiro para '
                           'conhecer os pinguins e os mares frios onde vivem. Os pinguins não voam, mas nadam muito '
                           'bem e usam as asas como remos. A maioria vive no Hemisfério Sul e come peixes, lulas e '
                           'krill.',
                  'h1': 'Atividades do Dia do Pinguim: folhas grátis de pinguins, icebergs e peixes',
                  'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, contem os pinguins do desenho e '
                           'encontrem o filhote. Depois conversem sobre como os pinguins se aquecem no frio: penas '
                           'densas, uma camada de gordura e ficando juntinhos.',
                  'slug': 'dia-do-pinguim',
                  'tarih_metni': '20 de janeiro de 2027'},
           'ru': {'aciklama': 'Бесплатные листы ко Дню осведомлённости о пингвинах: раскраска с пингвинами на льдинах, '
                              'айсбергами и рыбками, шаблон плаката, детали для коллажа и лист для задания «нарисуй и '
                              'напиши».',
                  'ad': 'День осведомлённости о пингвинах (20 января)',
                  'fikirler': ['Коллаж: вырежи пингвинов, птенца, айсберг, рыбок и льдину и наклей на голубой картон — '
                               'получится твоё ледяное море.',
                               'Плакат: напиши на ленте «Давай беречь пингвинов» и нарисуй в центре свою любимую семью '
                               'пингвинов.',
                               'Раскраска: спинки пингвинов сделай чёрными, животики оставь белыми; клювы и лапки — '
                               'оранжевыми, море — синим, айсберги — голубыми.'],
                  'giris': 'День осведомлённости о пингвинах отмечают каждый год 20 января, чтобы узнать больше о '
                           'пингвинах и холодных морях, где они живут. Пингвины не летают, но отлично плавают, работая '
                           'крыльями, как вёслами. Большинство из них живут в Южном полушарии и едят рыбу, кальмаров и '
                           'криль.',
                  'h1': 'День пингвинов: бесплатные листы с пингвинами, айсбергами и рыбками',
                  'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием посчитайте пингвинов на рисунке и найдите '
                           'птенца. Потом поговорите о том, как пингвины согреваются в холод: густые перья, слой жира '
                           'и привычка тесно прижиматься друг к другу.',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '20 января 2027'},
           'tr': {'aciklama': 'Penguen Farkındalık Günü için ücretsiz kâğıtlar: buz kütleleri üzerinde penguenler, '
                              'buzdağları ve balıklarla boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz ödev '
                              'kâğıdı.',
                  'ad': 'Penguen Farkındalık Günü (20 Ocak)',
                  'fikirler': ['Kolaj: Penguenleri, yavruyu, buzdağını, balıkları ve buz kütlesini kesip mavi bir '
                               'kartona yapıştır; kendi buzlu denizini kur.',
                               'Afiş: Üst şeride “Penguenleri koruyalım” yaz, ortaya en sevdiğin penguen ailesini çiz.',
                               'Boyama: Penguenlerin sırtını siyah, karnını beyaz bırak; gagaya ve ayaklara turuncu, '
                               'denize mavi, buzdağlarına açık mavi ver.'],
                  'giris': 'Penguen Farkındalık Günü, penguenleri ve yaşadıkları soğuk denizleri tanımak için her yıl '
                           '20 Ocak’ta kutlanır. Penguenler uçamaz ama çok iyi yüzer; kanatlarını kürek gibi '
                           'kullanırlar. Çoğu Güney Yarımküre’de yaşar ve balık, kalamar ve kril yer.',
                  'h1': 'Penguen Farkındalık Günü etkinlikleri: penguen, buzdağı ve balık kâğıtları (ücretsiz)',
                  'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce resimdeki penguenleri sayın ve yavruyu bulun. '
                           'Sonra penguenlerin soğukta nasıl ısındığını konuşun: sık tüyler, kalın yağ tabakası ve '
                           'birbirine sokulmak.',
                  'slug': 'penguen-farkindalik-gunu',
                  'tarih_metni': '20 Ocak 2027'},
           'ur': {'aciklama': 'پینگوئن آگاہی کے دن کے مفت صفحات: برف کے ٹکڑوں پر پینگوئن، برفانی تودوں اور مچھلیوں '
                              'والا رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ، کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک صفحہ۔',
                  'ad': 'پینگوئن آگاہی کا دن (20 جنوری)',
                  'fikirler': ['کولاژ: پینگوئن، بچہ، برفانی تودہ، مچھلیاں اور برف کا ٹکڑا کاٹ کر نیلے کارڈ پر چپکائیں '
                               'اور اپنا برفیلا سمندر بنائیں۔',
                               'پوسٹر: پٹی پر “آؤ پینگوئن بچائیں” لکھیں اور بیچ میں اپنا پسندیدہ پینگوئن خاندان '
                               'بنائیں۔',
                               'رنگ بھرنا: پینگوئن کی پیٹھ کالی اور پیٹ سفید رکھیں؛ چونچ اور پاؤں نارنجی، سمندر نیلا '
                               'اور برفانی تودے ہلکے نیلے کریں۔'],
                  'giris': 'پینگوئن آگاہی کا دن ہر سال 20 جنوری کو پینگوئن اور ان کے ٹھنڈے سمندروں کو جاننے کے لیے '
                           'منایا جاتا ہے۔ پینگوئن اڑ نہیں سکتے مگر بہت اچھے تیراک ہیں اور پروں کو چپو کی طرح چلاتے '
                           'ہیں۔ زیادہ تر پینگوئن جنوبی نصف کرہ میں رہتے ہیں اور مچھلی، اسکوئڈ اور کرل کھاتے ہیں۔',
                  'h1': 'پینگوئن آگاہی کے دن کی سرگرمیاں: پینگوئن، برفانی تودے اور مچھلی کے مفت صفحے',
                  'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے تصویر میں پینگوئن گنیں اور بچہ ڈھونڈیں۔ '
                           'پھر بات کریں کہ پینگوئن سردی میں کیسے گرم رہتے ہیں: گھنے پر، چربی کی موٹی تہہ اور ایک '
                           'دوسرے سے جڑ کر کھڑے ہونا۔',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '20 جنوری 2027'},
           'zh': {'aciklama': '企鹅关注日免费练习纸：有浮冰上的企鹅、冰山和小鱼的涂色页、海报模板、拼贴素材和画一画写一写作业纸。',
                  'ad': '企鹅关注日（1月20日）',
                  'fikirler': ['拼贴：剪下企鹅、企鹅宝宝、冰山、小鱼和浮冰，贴在蓝色卡纸上，做一片你自己的冰海。',
                               '海报：在彩带上写“一起保护企鹅”，在中间画出你最喜欢的企鹅一家。',
                               '涂色：企鹅的背涂黑色，肚子留白；嘴和脚涂橙色，大海涂蓝色，冰山涂浅蓝色。'],
                  'giris': '企鹅关注日在每年1月20日，让大家认识企鹅和它们生活的寒冷海洋。企鹅不会飞，却是游泳高手，会把翅膀当作船桨来划水。大多数企鹅生活在南半球，吃鱼、鱿鱼和磷虾。',
                  'h1': '企鹅关注日手工：免费企鹅、冰山和小鱼涂色与拼贴纸',
                  'ipucu': '纸上没有文字和数字。涂色前，一起数一数画里有几只企鹅，再找找企鹅宝宝。然后聊聊企鹅在寒冷中怎样保暖：密密的羽毛、厚厚的脂肪，还有大家挤在一起。',
                  'slug': 'penguin-awareness-day',
                  'tarih_metni': '2027年1月20日'}},
 'slug': 'penguen-gunu',
 'tarih': '2027-01-20',
 'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم الطيور: صفحة تلوين فيها طيور على الأغصان وعش فيه بيض وبيت للطيور '
                               'ووعاء للحبوب، وقالب ملصق، وقطع كولاج، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم الطيور (5 يناير)',
                   'fikirler': ['كولاج: قصّ بيت الطيور والغصن والعش ووعاء الحبوب والطيور والريش والصقها على ورق مقوى '
                                'أزرق فاتح لتصنع حديقة طيورك.',
                                'ملصق: اكتب على الشريط «هيا نحمي الطيور» وارسم في الوسط الطيور التي تزور نافذتك.',
                                'تلوين: لوّن الطيور بالأحمر أو الأزرق أو الأخضر، مع أجنحة بنية وصدر فاتح. لوّن البيض '
                                'بالأزرق الفاتح وبيت الطيور بالأصفر.'],
                   'giris': 'يحتفل بيوم الطيور كل عام في 5 يناير للتعرف إلى الطيور وحمايتها، وقد بدأ في الولايات '
                            'المتحدة. في الشتاء يصعب على الطيور أن تجد طعامًا. وعاء حبوب صغير عند النافذة وقليل من '
                            'الماء النظيف يساعدانها كثيرًا.',
                   'h1': 'أنشطة يوم الطيور: أوراق مجانية للطيور والعش وبيت الطيور',
                   'ipucu': 'لا توجد في الأوراق كلمات ولا أرقام. قبل التلوين عدّوا الطيور في الرسم وابحثوا عن العش. ثم '
                            'تحدثوا عن الطيور التي رأيتموها من النافذة أو في الحديقة: ما لونها وماذا كانت تأكل؟',
                   'slug': 'national-bird-day',
                   'tarih_metni': '5 يناير 2027'},
            'bn': {'aciklama': 'পাখি দিবসের বিনামূল্যে পাতা: ডালে পাখি, ডিমসহ বাসা, পাখির ঘর আর দানার পাত্র নিয়ে রং '
                               'করার পাতা, পোস্টার টেমপ্লেট, কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                   'ad': 'পাখি দিবস (৫ জানুয়ারি)',
                   'fikirler': ['কোলাজ: পাখির ঘর, ডাল, বাসা, দানার পাত্র, পাখি আর পালক কেটে হালকা নীল কার্ডে আঠা দিয়ে '
                                'লাগাও; নিজের পাখির বাগান বানাও।',
                                'পোস্টার: ফিতায় “চলো পাখি বাঁচাই” লেখো আর মাঝখানে তোমার জানালায় আসা পাখিদের আঁকো।',
                                'রং করা: পাখিদের লাল, নীল বা সবুজ করো, ডানা বাদামি আর বুক হালকা রাখো। ডিম হালকা নীল আর '
                                'পাখির ঘর হলুদ করো।'],
                   'giris': 'পাখি দিবস প্রতি বছর ৫ জানুয়ারি পালিত হয়, পাখি চেনা আর রক্ষা করার জন্য; এর শুরু '
                            'যুক্তরাষ্ট্রে। শীতে পাখিদের খাবার খুঁজে পাওয়া কঠিন। জানালায় ঝোলানো ছোট একটা দানার পাত্র '
                            'আর পরিষ্কার পানি তাদের অনেক সাহায্য করে।',
                   'h1': 'পাখি দিবসের কাজ: পাখি, বাসা আর পাখির ঘরের বিনামূল্যে পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। রং করার আগে ছবির পাখিগুলো গুনুন আর বাসাটা খুঁজুন। '
                            'তারপর জানালা দিয়ে বা পার্কে দেখা পাখিদের কথা বলুন: সেগুলো কোন রঙের ছিল আর কী খাচ্ছিল?',
                   'slug': 'national-bird-day',
                   'tarih_metni': '৫ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free pages for Bird Day: a coloring page with birds on branches, a nest with eggs, a '
                               'birdhouse and a feeder, a poster template, collage pieces and a draw-and-write homework '
                               'page.',
                   'ad': 'National Bird Day (5 January)',
                   'fikirler': ['Collage: Cut out the birdhouse, the branch, the nest, the feeder, the birds and the '
                                'feathers and glue them on light blue card to make your own bird garden.',
                                'Poster: Write “Let’s protect birds” on the ribbon and draw the birds that visit your '
                                'window in the middle.',
                                'Coloring: Make the birds red, blue or green, with brown wings and light chests. Color '
                                'the eggs light blue and the birdhouse yellow.'],
                   'giris': 'Bird Day is celebrated every year on 5 January to learn about birds and protect them; it '
                            'began in the United States. In winter birds find it hard to get food. A small feeder by '
                            'the window and some clean water help them a lot.',
                   'h1': 'Bird Day activities: free bird, nest and birdhouse pages',
                   'ipucu': 'The pages have no words or numbers. Before coloring, count the birds in the picture and '
                            'find the nest. Then talk about birds you have seen from the window or in the park: what '
                            'color were they and what were they eating?',
                   'slug': 'national-bird-day',
                   'tarih_metni': '5 January 2027'},
            'es': {'aciklama': 'Hojas gratis para el Día de las Aves: dibujo para colorear con pájaros en ramas, un '
                               'nido con huevos, una casita y un comedero, plantilla de cartel, piezas de collage y '
                               'hoja de tarea para dibujar y escribir.',
                   'ad': 'Día de las Aves (5 de enero)',
                   'fikirler': ['Collage: Recorta la casita, la rama, el nido, el comedero, los pájaros y las plumas y '
                                'pégalos en una cartulina celeste para crear tu propio jardín de pájaros.',
                                'Cartel: Escribe “Cuidemos a los pájaros” en la cinta y dibuja en el centro los pájaros '
                                'que visitan tu ventana.',
                                'Colorear: Pinta los pájaros de rojo, azul o verde, con alas marrones y pecho claro. '
                                'Pinta los huevos de celeste y la casita de amarillo.'],
                   'giris': 'El Día de las Aves se celebra cada año el 5 de enero para conocer y proteger a los '
                            'pájaros; empezó en Estados Unidos. En invierno a los pájaros les cuesta encontrar comida. '
                            'Un pequeño comedero junto a la ventana y agua limpia los ayudan mucho.',
                   'h1': 'Actividades del Día de las Aves: hojas gratis de pájaros, nidos y casitas',
                   'ipucu': 'Las hojas no tienen palabras ni números. Antes de colorear, cuenten los pájaros del dibujo '
                            'y busquen el nido. Luego hablen de los pájaros que han visto desde la ventana o en el '
                            'parque: ¿de qué color eran y qué comían?',
                   'slug': 'dia-de-las-aves',
                   'tarih_metni': '5 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée des oiseaux : coloriage avec des oiseaux sur des '
                               'branches, un nid avec des œufs, un nichoir et une mangeoire, modèle d’affiche, pièces '
                               'de collage et fiche de devoir à dessiner et écrire.',
                   'ad': 'Journée des oiseaux (5 janvier)',
                   'fikirler': ['Collage : découpe le nichoir, la branche, le nid, la mangeoire, les oiseaux et les '
                                'plumes et colle-les sur un carton bleu clair pour créer ton jardin d’oiseaux.',
                                'Affiche : écris « Protégeons les oiseaux » sur le ruban et dessine au milieu les '
                                'oiseaux qui viennent à ta fenêtre.',
                                'Coloriage : colorie les oiseaux en rouge, bleu ou vert, avec des ailes marron et un '
                                'ventre clair. Mets du bleu clair sur les œufs et du jaune sur le nichoir.'],
                   'giris': 'La Journée des oiseaux est célébrée chaque année le 5 janvier pour découvrir et protéger '
                            'les oiseaux ; elle est née aux États-Unis. En hiver, les oiseaux ont du mal à trouver à '
                            'manger. Une petite mangeoire près de la fenêtre et de l’eau propre les aident beaucoup.',
                   'h1': 'Journée des oiseaux : fiches gratuites oiseaux, nid et nichoir',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, comptez les oiseaux du dessin et '
                            'trouvez le nid. Parlez ensuite des oiseaux que vous avez vus par la fenêtre ou au parc : '
                            'de quelle couleur étaient-ils et que mangeaient-ils ?',
                   'slug': 'journee-des-oiseaux',
                   'tarih_metni': '5 janvier 2027'},
            'hi': {'aciklama': 'पक्षी दिवस के मुफ़्त पन्ने: डालियों पर चिड़ियाँ, अंडों वाला घोंसला, चिड़िया का घर और '
                               'दाना-पात्र वाला रंग भरने का पन्ना, पोस्टर टेम्पलेट, कोलाज के टुकड़े और बनाओ-लिखो '
                               'होमवर्क पन्ना।',
                   'ad': 'पक्षी दिवस (5 जनवरी)',
                   'fikirler': ['कोलाज: चिड़िया का घर, डाली, घोंसला, दाना-पात्र, चिड़ियाँ और पंख काटकर हल्के नीले कार्ड '
                                'पर चिपकाओ और अपना पक्षी बगीचा बनाओ।',
                                'पोस्टर: पट्टी पर “चलो पक्षियों को बचाएँ” लिखो और बीच में अपनी खिड़की पर आने वाली '
                                'चिड़ियाँ बनाओ।',
                                'रंग भरना: चिड़ियों को लाल, नीला या हरा करो, पंख भूरे और सीना हल्का रखो। अंडे हल्के '
                                'नीले और चिड़िया का घर पीला करो।'],
                   'giris': 'पक्षी दिवस हर साल 5 जनवरी को पक्षियों को जानने और बचाने के लिए मनाया जाता है; इसकी शुरुआत '
                            'अमेरिका में हुई। सर्दियों में पक्षियों को खाना ढूँढना मुश्किल होता है। खिड़की पर टँगा छोटा '
                            'दाना-पात्र और साफ़ पानी उनकी बहुत मदद करता है।',
                   'h1': 'पक्षी दिवस गतिविधियाँ: चिड़िया, घोंसले और पक्षी-घर के मुफ़्त पन्ने',
                   'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले चित्र में चिड़ियाँ गिनें और घोंसला '
                            'ढूँढें। फिर उन पक्षियों के बारे में बात करें जो आपने खिड़की से या पार्क में देखे: वे किस '
                            'रंग के थे और क्या खा रहे थे?',
                   'slug': 'national-bird-day',
                   'tarih_metni': '5 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia das Aves: desenho para colorir com pássaros nos galhos, um '
                               'ninho com ovos, uma casinha e um comedouro, modelo de cartaz, peças de colagem e folha '
                               'de tarefa para desenhar e escrever.',
                   'ad': 'Dia das Aves (5 de janeiro)',
                   'fikirler': ['Colagem: Recorte a casinha, o galho, o ninho, o comedouro, os pássaros e as penas e '
                                'cole numa cartolina azul-clara para montar o seu jardim de pássaros.',
                                'Cartaz: Escreva “Vamos proteger os pássaros” na faixa e desenhe no meio os pássaros '
                                'que visitam a sua janela.',
                                'Colorir: Pinte os pássaros de vermelho, azul ou verde, com asas marrons e peito claro. '
                                'Pinte os ovos de azul-claro e a casinha de amarelo.'],
                   'giris': 'O Dia das Aves é celebrado todo ano em 5 de janeiro para conhecer e proteger os pássaros; '
                            'começou nos Estados Unidos. No inverno os pássaros têm dificuldade para achar comida. Um '
                            'pequeno comedouro perto da janela e água limpa ajudam muito.',
                   'h1': 'Atividades do Dia das Aves: folhas grátis de pássaros, ninho e casinha',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, contem os pássaros do desenho e '
                            'encontrem o ninho. Depois conversem sobre os pássaros que vocês viram da janela ou no '
                            'parque: de que cor eram e o que comiam?',
                   'slug': 'dia-das-aves',
                   'tarih_metni': '5 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню птиц: раскраска с птичками на ветках, гнездом с яйцами, '
                               'скворечником и кормушкой, шаблон плаката, детали для коллажа и лист для задания '
                               '«нарисуй и напиши».',
                   'ad': 'День птиц (5 января)',
                   'fikirler': ['Коллаж: вырежи скворечник, ветку, гнездо, кормушку, птичек и перья и наклей на голубой '
                                'картон — получится твой птичий сад.',
                                'Плакат: напиши на ленте «Давай беречь птиц» и нарисуй в центре птиц, которые прилетают '
                                'к твоему окну.',
                                'Раскраска: птичек сделай красными, синими или зелёными, крылья — коричневыми, грудку — '
                                'светлой. Яйца раскрась голубым, скворечник — жёлтым.'],
                   'giris': 'День птиц отмечают каждый год 5 января, чтобы узнать больше о птицах и беречь их; праздник '
                            'появился в США. Зимой птицам трудно найти еду. Маленькая кормушка у окна и чистая вода '
                            'очень им помогают.',
                   'h1': 'День птиц: бесплатные листы с птичками, гнездом и скворечником',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием посчитайте птиц на рисунке и найдите '
                            'гнездо. Потом поговорите о птицах, которых вы видели из окна или в парке: какого они были '
                            'цвета и что ели?',
                   'slug': 'national-bird-day',
                   'tarih_metni': '5 января 2027'},
            'tr': {'aciklama': 'Kuş Günü için ücretsiz kâğıtlar: dallarda kuşlar, yumurtalı yuva, kuş evi ve yem '
                               'kabıyla boyama sayfası, afiş şablonu, kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Kuş Günü (5 Ocak)',
                   'fikirler': ['Kolaj: Kuş evini, dalı, yuvayı, yem kabını, kuşları ve tüyleri kesip açık mavi bir '
                                'kartona yapıştır; kendi kuş bahçeni kur.',
                                'Afiş: Üst şeride “Kuşları koruyalım” yaz, ortaya penceren önüne gelen kuşları çiz.',
                                'Boyama: Kuşlara kırmızı, mavi ya da yeşil ver; kanatları kahverengi, göğüsleri açık '
                                'bırak. Yumurtaları açık maviye, kuş evini sarıya boya.'],
                   'giris': 'Kuş Günü, kuşları tanımak ve korumak için her yıl 5 Ocak’ta kutlanır; ilk olarak ABD’de '
                            'başladı. Kışın kuşlar yiyecek bulmakta zorlanır. Pencereye asılan küçük bir yem kabı ve '
                            'temiz su onlara çok yardım eder.',
                   'h1': 'Kuş Günü etkinlikleri: kuş, yuva ve kuş evi kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce resimdeki kuşları sayın ve yuvayı bulun. '
                            'Sonra pencereden ya da parkta gördüğünüz kuşları konuşun: hangi renkteydiler, ne '
                            'yiyorlardı?',
                   'slug': 'kus-gunu',
                   'tarih_metni': '5 Ocak 2027'},
            'ur': {'aciklama': 'پرندوں کے دن کے مفت صفحات: شاخوں پر چڑیاں، انڈوں والا گھونسلا، پرندوں کا گھر اور دانے '
                               'کا برتن والا رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ، کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک '
                               'صفحہ۔',
                   'ad': 'پرندوں کا دن (5 جنوری)',
                   'fikirler': ['کولاژ: پرندوں کا گھر، شاخ، گھونسلا، دانے کا برتن، چڑیاں اور پر کاٹ کر ہلکے نیلے کارڈ '
                                'پر چپکائیں اور اپنا پرندوں کا باغ بنائیں۔',
                                'پوسٹر: پٹی پر “آؤ پرندے بچائیں” لکھیں اور بیچ میں اپنی کھڑکی پر آنے والی چڑیاں بنائیں۔',
                                'رنگ بھرنا: چڑیوں کو سرخ، نیلا یا سبز کریں، پر بھورے اور سینہ ہلکا رکھیں۔ انڈے ہلکے '
                                'نیلے اور پرندوں کا گھر پیلا کریں۔'],
                   'giris': 'پرندوں کا دن ہر سال 5 جنوری کو پرندوں کو جاننے اور بچانے کے لیے منایا جاتا ہے؛ اس کی '
                            'شروعات امریکہ میں ہوئی۔ سردیوں میں پرندوں کو کھانا ڈھونڈنا مشکل ہوتا ہے۔ کھڑکی پر لٹکا '
                            'چھوٹا سا دانے کا برتن اور صاف پانی ان کی بہت مدد کرتا ہے۔',
                   'h1': 'پرندوں کے دن کی سرگرمیاں: چڑیا، گھونسلے اور پرندوں کے گھر کے مفت صفحے',
                   'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے تصویر میں چڑیاں گنیں اور گھونسلا ڈھونڈیں۔ '
                            'پھر ان پرندوں کی بات کریں جو آپ نے کھڑکی سے یا پارک میں دیکھے: وہ کس رنگ کے تھے اور کیا '
                            'کھا رہے تھے؟',
                   'slug': 'national-bird-day',
                   'tarih_metni': '5 جنوری 2027'},
            'zh': {'aciklama': '爱鸟日免费练习纸：有树枝上的小鸟、装着鸟蛋的鸟巢、鸟屋和喂鸟器的涂色页、海报模板、拼贴素材和画一画写一写作业纸。',
                   'ad': '爱鸟日（1月5日）',
                   'fikirler': ['拼贴：剪下鸟屋、树枝、鸟巢、喂鸟器、小鸟和羽毛，贴在浅蓝色卡纸上，做一个你自己的小鸟花园。',
                                '海报：在彩带上写“一起保护小鸟”，在中间画出飞到你窗前的小鸟。',
                                '涂色：小鸟涂红色、蓝色或绿色，翅膀涂棕色，胸口留浅色。鸟蛋涂浅蓝色，鸟屋涂黄色。'],
                   'giris': '美国的全国爱鸟日在每年1月5日，让大家认识和保护鸟类。冬天鸟儿很难找到食物。在窗边挂一个小小的喂鸟器，再放一点干净的水，就能帮上大忙。',
                   'h1': '爱鸟日手工：免费小鸟、鸟巢和鸟屋涂色与拼贴纸',
                   'ipucu': '纸上没有文字和数字。涂色前，一起数一数画里有几只小鸟，再找找鸟巢。然后聊聊你们在窗外或公园里见过的小鸟：它们是什么颜色？在吃什么？',
                   'slug': 'national-bird-day',
                   'tarih_metni': '2027年1月5日'}},
  'slug': 'kus-gunu',
  'tarih': '2027-01-05',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم دوران الأرض: صفحة تلوين لليل والنهار فيها الأرض وهي تدور والشمس '
                               'والقمر البدر والنجوم، وقالب ملصق، وقطع كولاج فيها بندول، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم دوران الأرض (8 يناير)',
                   'fikirler': ['كولاج: قص الأرض والشمس والقمر والنجوم والبيوت، ولوّن نصف كرتونة زرقاء داكنة بالأصفر، '
                                'وكوّن جهة للنهار وجهة لليل.',
                                'ملصق: اكتب على الشريط «الأرض تدور» وارسم في الوسط الأرض مقابل الشمس مع جهة الليل.',
                                'تلوين: لوّن جهة النهار بالأزرق الفاتح والأصفر وجهة الليل بالأزرق الداكن. اترك النوافذ '
                                'زرقاء فاتحة نهارًا وصفراء ليلًا.'],
                   'giris': 'يُحتفى بيوم دوران الأرض كل عام في 8 يناير. في هذا اليوم من عام 1851 أظهر العالم الفرنسي '
                            'ليون فوكو للجميع، باستخدام بندول طويل، أن الأرض تدور حول نفسها. تدور الأرض دورة واحدة كل '
                            'يوم: يكون النهار في الجهة المقابلة للشمس ويكون الليل في الجهة الأخرى.',
                   'h1': 'أنشطة يوم دوران الأرض: أوراق مجانية عن الليل والنهار والأرض والبندول',
                   'ipucu': 'لا توجد كلمات أو أرقام في الأوراق. قبل التلوين مثّلوا الليل والنهار بمصباح يدوي وكرة: '
                            'أديروا الكرة ببطء وانظروا أين يقع الضوء. ثم ابحثوا معًا عن جهة النهار وجهة الليل في '
                            'الرسم.',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '8 يناير 2027'},
            'bn': {'aciklama': 'পৃথিবীর আবর্তন দিবসের বিনামূল্যের পাতা: ঘুরন্ত পৃথিবী, সূর্য, পূর্ণিমার চাঁদ আর তারা '
                               'দিয়ে দিন-রাতের রং করার পাতা, পোস্টার টেমপ্লেট, দোলকসহ কোলাজের টুকরো আর আঁকো-লেখো '
                               'হোমওয়ার্ক পাতা।',
                   'ad': 'পৃথিবীর আবর্তন দিবস (৮ জানুয়ারি)',
                   'fikirler': ['কোলাজ: পৃথিবী, সূর্য, চাঁদ, তারা আর বাড়িগুলো কাটো; গাঢ় নীল কার্ডের অর্ধেক হলুদ রং '
                                'করে দিনের দিক আর রাতের দিক সাজাও।',
                                'পোস্টার: ফিতায় “পৃথিবী ঘুরছে” লেখো আর মাঝে সূর্যের দিকে মুখ করা পৃথিবী আর তার রাতের '
                                'দিক আঁকো।',
                                'রং করা: দিনের দিক হালকা নীল আর হলুদ, রাতের দিক গাঢ় নীল রং করো। জানালা দিনে হালকা নীল '
                                'আর রাতে হলুদ রাখো।'],
                   'giris': 'পৃথিবীর আবর্তন দিবস প্রতি বছর ৮ জানুয়ারি পালিত হয়। ১৮৫১ সালের এই দিনে ফরাসি বিজ্ঞানী '
                            'লেওঁ ফুকো একটি লম্বা দোলক দিয়ে সবাইকে দেখান যে পৃথিবী নিজের চারপাশে ঘোরে। পৃথিবী এক দিনে '
                            'একবার ঘোরে: সূর্যের দিকে থাকা পাশে দিন আর অন্য পাশে রাত হয়।',
                   'h1': 'পৃথিবীর আবর্তন দিবসের কাজ: দিন-রাত, পৃথিবী আর দোলকের বিনামূল্যের পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো লেখা বা সংখ্যা নেই। রং করার আগে একটি টর্চ আর বল দিয়ে দিন-রাতের খেলা '
                            'করুন: বলটা আস্তে ঘোরান আর দেখুন আলো কোথায় পড়ে। তারপর ছবিতে দিনের দিক আর রাতের দিক '
                            'একসঙ্গে খুঁজে বের করুন।',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '৮ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free sheets for Earth’s Rotation Day: a day-and-night coloring page with the spinning '
                               'Earth, the Sun, a full moon and stars, a poster template, collage pieces with a '
                               'pendulum and a draw-and-write homework page.',
                   'ad': 'Earth’s Rotation Day (January 8)',
                   'fikirler': ['Collage: Cut out the Earth, the Sun, the Moon, the stars and the houses; paint half '
                                'of a dark blue card yellow and build a day side and a night side.',
                                'Poster: Write “The Earth is spinning” on the banner and draw the Earth facing the '
                                'Sun, with its night side, in the middle.',
                                'Coloring: Color the day side light blue and yellow and the night side dark blue. '
                                'Leave the windows light blue by day and yellow by night.'],
                   'giris': 'Earth’s Rotation Day is marked every year on January 8. On this day in 1851, the French '
                            'scientist Léon Foucault used a long pendulum to show everyone that the Earth spins around '
                            'itself. The Earth turns once a day: it is day on the side facing the Sun and night on the '
                            'other side.',
                   'h1': 'Earth’s Rotation Day activities: free day-and-night, Earth and pendulum sheets',
                   'ipucu': 'The sheets have no words or numbers. Before coloring, act out day and night with a '
                            'flashlight and a ball: turn the ball slowly and watch where the light falls. Then find '
                            'the day side and the night side in the picture together.',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': 'January 8, 2027'},
            'es': {'aciklama': 'Láminas gratis para el Día de la Rotación de la Tierra: página para colorear del día y '
                               'la noche con la Tierra girando, el Sol, la luna llena y estrellas, plantilla de '
                               'cartel, piezas de collage con un péndulo y hoja de tarea para dibujar y escribir.',
                   'ad': 'Día de la Rotación de la Tierra (8 de enero)',
                   'fikirler': ['Collage: Recorta la Tierra, el Sol, la Luna, las estrellas y las casas; pinta de '
                                'amarillo la mitad de una cartulina azul oscuro y arma el lado del día y el de la '
                                'noche.',
                                'Cartel: Escribe “La Tierra gira” en la cinta y dibuja en el centro la Tierra mirando '
                                'al Sol con su lado de noche.',
                                'Colorear: Pinta el lado del día de azul claro y amarillo, y el de la noche de azul '
                                'oscuro. Deja las ventanas azul claro de día y amarillas de noche.'],
                   'giris': 'El Día de la Rotación de la Tierra se recuerda cada 8 de enero. Ese día de 1851, el '
                            'científico francés Léon Foucault mostró con un péndulo largo que la Tierra gira sobre sí '
                            'misma. La Tierra da una vuelta al día: es de día en el lado que mira al Sol y de noche en '
                            'el otro.',
                   'h1': 'Día de la Rotación de la Tierra: láminas gratis del día y la noche, la Tierra y el péndulo',
                   'ipucu': 'Las láminas no tienen palabras ni números. Antes de colorear, representad el día y la '
                            'noche con una linterna y una pelota: girad la pelota despacio y mirad dónde cae la luz. '
                            'Luego buscad juntos el lado del día y el de la noche en el dibujo.',
                   'slug': 'dia-de-la-rotacion-de-la-tierra',
                   'tarih_metni': '8 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée de la rotation de la Terre : coloriage du jour et de '
                               'la nuit avec la Terre qui tourne, le Soleil, la pleine lune et des étoiles, modèle '
                               'd’affiche, pièces de collage avec un pendule et fiche de devoir dessiner-écrire.',
                   'ad': 'Journée de la rotation de la Terre (8 janvier)',
                   'fikirler': ['Collage : Découpe la Terre, le Soleil, la Lune, les étoiles et les maisons ; peins en '
                                'jaune la moitié d’un carton bleu foncé et construis un côté jour et un côté nuit.',
                                'Affiche : Écris « La Terre tourne » sur la banderole et dessine au milieu la Terre '
                                'face au Soleil, avec son côté nuit.',
                                'Coloriage : Colorie le côté jour en bleu clair et jaune, le côté nuit en bleu foncé. '
                                'Laisse les fenêtres bleu clair le jour et jaunes la nuit.'],
                   'giris': 'La Journée de la rotation de la Terre a lieu chaque année le 8 janvier. Ce jour-là, en '
                            '1851, le savant français Léon Foucault a montré à tous, grâce à un long pendule, que la '
                            'Terre tourne sur elle-même. La Terre fait un tour par jour : il fait jour du côté tourné '
                            'vers le Soleil et nuit de l’autre côté.',
                   'h1': 'Journée de la rotation de la Terre : fiches gratuites sur le jour et la nuit, la Terre et le '
                         'pendule',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, jouez le jour et la nuit avec '
                            'une lampe de poche et un ballon : tournez le ballon doucement et regardez où tombe la '
                            'lumière. Puis cherchez ensemble le côté jour et le côté nuit sur le dessin.',
                   'slug': 'journee-de-la-rotation-de-la-terre',
                   'tarih_metni': '8 janvier 2027'},
            'hi': {'aciklama': 'पृथ्वी घूर्णन दिवस के मुफ़्त पन्ने: घूमती पृथ्वी, सूरज, पूरे चाँद और तारों वाला '
                               'दिन-रात का रंग भरने का पन्ना, पोस्टर टेम्पलेट, लोलक वाले कोलाज के टुकड़े और बनाओ-लिखो '
                               'होमवर्क पन्ना।',
                   'ad': 'पृथ्वी घूर्णन दिवस (8 जनवरी)',
                   'fikirler': ['कोलाज: पृथ्वी, सूरज, चाँद, तारे और घर काटो; गहरे नीले कार्ड के आधे हिस्से को पीला '
                                'रंगो और दिन और रात की ओर बनाओ।',
                                'पोस्टर: पट्टी पर “पृथ्वी घूम रही है” लिखो और बीच में सूरज की ओर देखती पृथ्वी और उसकी '
                                'रात वाली ओर बनाओ।',
                                'रंग भरना: दिन वाली ओर हल्का नीला और पीला, रात वाली ओर गहरा नीला रंगो। खिड़कियाँ दिन '
                                'में हल्की नीली और रात में पीली रखो।'],
                   'giris': 'पृथ्वी घूर्णन दिवस हर साल 8 जनवरी को मनाया जाता है। 1851 में इसी दिन फ़्रांसीसी वैज्ञानिक '
                            'लियों फ़ूको ने एक लंबे लोलक से सबको दिखाया कि पृथ्वी अपने चारों ओर घूमती है। पृथ्वी एक '
                            'दिन में एक चक्कर लगाती है: सूरज की ओर वाले हिस्से में दिन और दूसरी ओर रात होती है।',
                   'h1': 'पृथ्वी घूर्णन दिवस गतिविधियाँ: दिन-रात, पृथ्वी और लोलक के मुफ़्त पन्ने',
                   'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। रंग भरने से पहले टॉर्च और गेंद से दिन और रात का खेल '
                            'करें: गेंद को धीरे-धीरे घुमाएँ और देखें कि रोशनी कहाँ पड़ती है। फिर चित्र में दिन और रात '
                            'वाला हिस्सा साथ मिलकर ढूँढें।',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '8 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia da Rotação da Terra: página para colorir do dia e da noite '
                               'com a Terra girando, o Sol, a lua cheia e estrelas, modelo de cartaz, peças de colagem '
                               'com um pêndulo e folha de tarefa de desenhar e escrever.',
                   'ad': 'Dia da Rotação da Terra (8 de janeiro)',
                   'fikirler': ['Colagem: Recorte a Terra, o Sol, a Lua, as estrelas e as casas; pinte de amarelo '
                                'metade de uma cartolina azul-escura e monte o lado do dia e o lado da noite.',
                                'Cartaz: Escreva “A Terra gira” na faixa e desenhe no meio a Terra virada para o Sol, '
                                'com seu lado da noite.',
                                'Colorir: Pinte o lado do dia de azul-claro e amarelo, e o da noite de azul-escuro. '
                                'Deixe as janelas azul-claras de dia e amarelas à noite.'],
                   'giris': 'O Dia da Rotação da Terra é lembrado todo ano em 8 de janeiro. Nesse dia, em 1851, o '
                            'cientista francês Léon Foucault mostrou com um pêndulo comprido que a Terra gira em torno '
                            'de si mesma. A Terra dá uma volta por dia: é dia no lado virado para o Sol e noite no '
                            'outro lado.',
                   'h1': 'Dia da Rotação da Terra: folhas grátis do dia e da noite, da Terra e do pêndulo',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, encenem o dia e a noite com uma '
                            'lanterna e uma bola: girem a bola devagar e vejam onde a luz bate. Depois encontrem '
                            'juntos o lado do dia e o lado da noite no desenho.',
                   'slug': 'dia-da-rotacao-da-terra',
                   'tarih_metni': '8 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню вращения Земли: раскраска «день и ночь» с вращающейся Землёй, '
                               'Солнцем, полной луной и звёздами, шаблон плаката, детали для коллажа с маятником и '
                               'лист задания «нарисуй и напиши».',
                   'ad': 'День вращения Земли (8 января)',
                   'fikirler': ['Коллаж: вырежи Землю, Солнце, Луну, звёзды и домики; половину тёмно-синего картона '
                                'закрась жёлтым и собери дневную и ночную сторону.',
                                'Плакат: напиши на ленте «Земля вращается» и нарисуй в центре Землю, повёрнутую к '
                                'Солнцу, и её ночную сторону.',
                                'Раскраска: дневную сторону раскрась голубым и жёлтым, ночную — тёмно-синим. Окна днём '
                                'оставь голубыми, а ночью — жёлтыми.'],
                   'giris': 'День вращения Земли отмечают каждый год 8 января. В этот день в 1851 году французский '
                            'учёный Леон Фуко с помощью длинного маятника показал всем, что Земля вращается вокруг '
                            'себя. За сутки Земля делает один оборот: на стороне, обращённой к Солнцу, день, а на '
                            'другой — ночь.',
                   'h1': 'День вращения Земли: бесплатные листы про день и ночь, Землю и маятник',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием изобразите день и ночь фонариком и мячом: '
                            'медленно поворачивайте мяч и смотрите, куда падает свет. Потом вместе найдите на рисунке '
                            'дневную и ночную сторону.',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '8 января 2027'},
            'tr': {'aciklama': 'Dünyanın Dönüşü Günü için ücretsiz kâğıtlar: dönen Dünya, Güneş, dolunay ve '
                               'yıldızlarla gece-gündüz boyama sayfası, afiş şablonu, sarkaçlı kolaj parçaları ve '
                               'çiz-yaz ödev kâğıdı.',
                   'ad': 'Dünyanın Dönüşü Günü (8 Ocak)',
                   'fikirler': ['Kolaj: Dünya’yı, Güneş’i, Ay’ı, yıldızları ve evleri kesin; koyu mavi kartonun bir '
                                'yarısını sarıya boyayıp gece ve gündüz tarafını kurun.',
                                'Afiş: Üst şeride “Dünya dönüyor” yazın, ortaya Güneş’e bakan Dünya’yı ve gece '
                                'tarafını çizin.',
                                'Boyama: Gündüz tarafını açık mavi ve sarıyla, gece tarafını lacivertle boyayın. '
                                'Pencereleri gündüz açık mavi, gece sarı bırakın.'],
                   'giris': 'Dünyanın Dönüşü Günü her yıl 8 Ocak’ta anılır. 1851’de bu gün Fransız bilim insanı Léon '
                            'Foucault, uzun bir sarkaçla Dünya’nın kendi çevresinde döndüğünü herkese gösterdi. Dünya '
                            'bir günde bir tur döner: Güneş’e bakan yüzümüzde gündüz, öbür yüzde gece olur.',
                   'h1': 'Dünyanın Dönüşü Günü etkinlikleri: gece-gündüz, Dünya ve sarkaç kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce bir el feneri ve bir topla gece ile gündüzü '
                            'canlandırın: topu yavaşça döndürün, ışığın nereye düştüğüne bakın. Sonra resimde gündüz '
                            've gece tarafını birlikte bulun.',
                   'slug': 'dunyanin-donusu-gunu',
                   'tarih_metni': '8 Ocak 2027'},
            'ur': {'aciklama': 'زمین کی گردش کے دن کے مفت صفحات: گھومتی زمین، سورج، پورے چاند اور ستاروں والا دن رات '
                               'کا رنگ بھرنے کا صفحہ، پوسٹر ٹیمپلیٹ، پینڈولم والے کولاژ کے ٹکڑے اور بناؤ-لکھو ہوم ورک '
                               'صفحہ۔',
                   'ad': 'زمین کی گردش کا دن (8 جنوری)',
                   'fikirler': ['کولاژ: زمین، سورج، چاند، ستارے اور گھر کاٹیں؛ گہرے نیلے کارڈ کا آدھا حصہ پیلا رنگ کر '
                                'دن اور رات کی طرف بنائیں۔',
                                'پوسٹر: پٹی پر “زمین گھوم رہی ہے” لکھیں اور بیچ میں سورج کی طرف دیکھتی زمین اور اس کی '
                                'رات والی طرف بنائیں۔',
                                'رنگ بھرنا: دن والی طرف ہلکا نیلا اور پیلا، رات والی طرف گہرا نیلا کریں۔ کھڑکیاں دن '
                                'میں ہلکی نیلی اور رات میں پیلی رکھیں۔'],
                   'giris': 'زمین کی گردش کا دن ہر سال 8 جنوری کو منایا جاتا ہے۔ 1851 میں اسی دن فرانسیسی سائنس دان '
                            'لیون فوکو نے ایک لمبے پینڈولم سے سب کو دکھایا کہ زمین اپنے گرد گھومتی ہے۔ زمین ایک دن میں '
                            'ایک چکر لگاتی ہے: سورج کی طرف والے حصے میں دن اور دوسری طرف رات ہوتی ہے۔',
                   'h1': 'زمین کی گردش کے دن کی سرگرمیاں: دن رات، زمین اور پینڈولم کے مفت صفحے',
                   'ipucu': 'صفحات پر کوئی لفظ یا عدد نہیں۔ رنگ بھرنے سے پہلے ٹارچ اور گیند سے دن اور رات کا کھیل '
                            'کریں: گیند کو آہستہ آہستہ گھمائیں اور دیکھیں کہ روشنی کہاں پڑتی ہے۔ پھر تصویر میں دن اور '
                            'رات والی طرف مل کر ڈھونڈیں۔',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '8 جنوری 2027'},
            'zh': {'aciklama': '地球自转日免费练习纸：有转动的地球、太阳、满月和星星的白天黑夜涂色页、海报模板、带摆锤的拼贴素材和画一画写一写作业纸。',
                   'ad': '地球自转日（1月8日）',
                   'fikirler': ['拼贴：剪下地球、太阳、月亮、星星和小房子；把深蓝色卡纸的一半涂成黄色，摆出白天和黑夜两边。',
                                '海报：在彩带上写“地球在转动”，在中间画出对着太阳的地球和它黑夜的一面。',
                                '涂色：白天的一边涂浅蓝色和黄色，黑夜的一边涂深蓝色。白天的窗户留浅蓝色，晚上的窗户涂黄色。'],
                   'giris': '每年1月8日是地球自转日。1851年的这一天，法国科学家莱昂·傅科用一个很长的摆锤，让大家看到了地球在自己转动。地球一天转一圈：对着太阳的一面是白天，另一面是黑夜。',
                   'h1': '地球自转日手工：免费白天黑夜、地球和摆锤练习纸',
                   'ipucu': '纸上没有文字和数字。涂色前，用手电筒和一个球演一演白天和黑夜：慢慢转动小球，看看光照在哪里。然后一起在画里找出白天的一边和黑夜的一边。',
                   'slug': 'earths-rotation-day',
                   'tarih_metni': '2027年1月8日'}},
  'slug': 'dunyanin-donusu-gunu',
  'tarih': '2027-01-08',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم تقدير النباتات المنزلية: صفحة تلوين لحافة نافذة فيها صبار ونبات جلد النمر ونباتات عصارية، '
                               'وقالب ملصق، وقطع كولاج للأصص والمرشّة، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم تقدير النباتات المنزلية (10 يناير)',
                   'fikirler': ['كولاج: قص النباتات والأصص والمرشّة، وارسم رفًا أسفل كرتونة وكوّن حديقة نافذتك الخاصة.',
                                'ملصق: اكتب على الشريط «أحب نباتاتي» وارسم في الوسط نبتتك المفضلة في البيت.',
                                'تلوين: لوّن الأوراق بدرجات مختلفة من الأخضر والأصص بالبرتقالي والبني. واجعل الزهرة فوق الصبار حمراء.',
                                'ورقة الواجب: ارسم هذه المناسبة في الإطار واكتب عنها بضع جمل على السطور.'],
                   'giris': 'يُحتفل بيوم تقدير النباتات المنزلية كل عام في 10 يناير. حتى عندما يكون الجو باردًا ورماديًا في الخارج شتاءً، '
                            'تبقى نباتات الأصص في البيت خضراء. إنه يوم جميل لسقيها ومسح الغبار عن أوراقها ووضعها في مكان مضيء.',
                   'h1': 'أنشطة يوم تقدير النباتات المنزلية: أوراق مجانية لنباتات الأصص والمرشّة وحافة النافذة',
                   'ipucu': 'لا توجد كلمات أو أرقام في الأوراق. قبل التلوين انظروا معًا إلى نبتة في البيت: عدّوا أوراقها والمسوا التراب '
                            'لتعرفوا هل هي عطشى. ثم لوّنوا نباتات الرسم لتشبهها.',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '10 يناير 2027'},
            'bn': {'aciklama': 'ঘরের গাছ সমাদর দিবসের বিনামূল্যের পাতা: ক্যাকটাস, স্নেক প্ল্যান্ট আর রসালো গাছসহ জানালার ধারের রং করার '
                               'পাতা, পোস্টার টেমপ্লেট, টব আর ঝাঁঝরির কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                   'ad': 'ঘরের গাছ সমাদর দিবস (১০ জানুয়ারি)',
                   'fikirler': ['কোলাজ: গাছ, টব আর ঝাঁঝরি কাটো; কার্ডের নিচে একটা তাক এঁকে নিজের জানালার বাগান সাজাও।',
                                'পোস্টার: ফিতায় “আমি আমার গাছ ভালোবাসি” লেখো আর মাঝে ঘরের প্রিয় গাছটি আঁকো।',
                                'রং করা: পাতাগুলো সবুজের নানা রঙে আর টবগুলো কমলা ও বাদামিতে রং করো। ক্যাকটাসের মাথার ফুলটি লাল করো।',
                                'হোমওয়ার্ক পাতা: ফ্রেমে এই দিনের ছবি আঁকো আর লাইনে এ নিয়ে কয়েকটি বাক্য লেখো।'],
                   'giris': 'ঘরের গাছ সমাদর দিবস প্রতি বছর ১০ জানুয়ারি পালিত হয়। শীতে বাইরে ঠান্ডা আর ধূসর থাকলেও ঘরের টবের গাছ সবুজ '
                            'থাকে। এই দিনটি গাছে জল দেওয়া, পাতার ধুলো মোছা আর আলো আসে এমন জায়গায় রাখার জন্য দারুণ।',
                   'h1': 'ঘরের গাছ সমাদর দিবসের কাজ: টবের গাছ, ঝাঁঝরি আর জানালার ধারের বিনামূল্যের পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো লেখা বা সংখ্যা নেই। রং করার আগে ঘরের একটি গাছ একসঙ্গে দেখুন: পাতা গুনুন, মাটি ছুঁয়ে দেখুন তার '
                            'তেষ্টা পেয়েছে কি না। তারপর ছবির গাছগুলো তার মতো করে রং করুন।',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '১০ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free sheets for Houseplant Appreciation Day: a windowsill coloring page with a cactus, a snake plant and '
                               'succulents, a poster template, pot and watering can collage pieces and a draw-and-write homework page.',
                   'ad': 'Houseplant Appreciation Day (January 10)',
                   'fikirler': ['Collage: Cut out the plants, the pots and the watering can; draw a shelf at the bottom of a card and build '
                                'your own windowsill garden.',
                                'Poster: Write “I love my plants” on the banner and draw your favorite plant at home in the middle.',
                                'Coloring: Color the leaves with different shades of green and the pots orange and brown. Make the flower '
                                'on top of the cactus red.',
                                'Homework page: Draw the day in the frame and write a few sentences about it on the lines.'],
                   'giris': 'Houseplant Appreciation Day is celebrated every year on January 10. Even when it is cold and gray outside in '
                            'winter, the potted plants at home stay green. It is a nice day to water the plants, dust their leaves and move '
                            'them to a bright spot.',
                   'h1': 'Houseplant Appreciation Day activities: free potted plant, watering can and windowsill sheets',
                   'ipucu': 'The sheets have no words or numbers. Before coloring, look at a plant at home together: count its leaves, '
                            'touch the soil and check whether it is thirsty. Then color the plants in the picture to look like it.',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': 'January 10, 2027'},
            'es': {'aciklama': 'Láminas gratis para el Día de las Plantas de Interior: página para colorear de una ventana con cactus, '
                               'sansevieria y suculentas, plantilla de cartel, piezas de collage de macetas y regadera y hoja de tarea para '
                               'dibujar y escribir.',
                   'ad': 'Día de las Plantas de Interior (10 de enero)',
                   'fikirler': ['Collage: Recorta las plantas, las macetas y la regadera; dibuja un estante abajo en una cartulina y arma '
                                'tu propio jardín de ventana.',
                                'Cartel: Escribe “Quiero a mis plantas” en la cinta y dibuja en el centro tu planta favorita de casa.',
                                'Colorear: Pinta las hojas con distintos verdes y las macetas de naranja y marrón. Haz roja la flor de '
                                'arriba del cactus.',
                                'Hoja de tarea: Dibuja el día en el marco y escribe unas frases sobre él en las líneas.'],
                   'giris': 'El Día de las Plantas de Interior se celebra cada año el 10 de enero. Aunque en invierno afuera haga frío y '
                            'esté gris, las plantas en maceta de casa siguen verdes. Es un buen día para regarlas, quitar el polvo de sus '
                            'hojas y ponerlas en un lugar con luz.',
                   'h1': 'Día de las Plantas de Interior: láminas gratis de macetas, regadera y alféizar',
                   'ipucu': 'Las láminas no tienen palabras ni números. Antes de colorear, mirad juntos una planta de casa: contad sus '
                            'hojas, tocad la tierra y comprobad si tiene sed. Luego pintad las plantas del dibujo para que se le parezcan.',
                   'slug': 'dia-de-las-plantas-de-interior',
                   'tarih_metni': '10 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée des plantes d’intérieur : coloriage d’un rebord de fenêtre avec un cactus, '
                               'une sansevière et des succulentes, modèle d’affiche, pièces de collage pots et arrosoir et fiche de devoir '
                               'dessiner-écrire.',
                   'ad': 'Journée des plantes d’intérieur (10 janvier)',
                   'fikirler': ['Collage : Découpe les plantes, les pots et l’arrosoir ; dessine une étagère en bas d’un carton et crée ton '
                                'jardin de fenêtre.',
                                'Affiche : Écris « J’aime mes plantes » sur la banderole et dessine au milieu ta plante préférée de la '
                                'maison.',
                                'Coloriage : Colorie les feuilles avec différents verts et les pots en orange et marron. Fais la fleur du '
                                'cactus en rouge.',
                                'Fiche de devoir : dessine ce jour dans le cadre et écris quelques phrases sur les lignes.'],
                   'giris': 'La Journée des plantes d’intérieur a lieu chaque année le 10 janvier. Même quand il fait froid et gris dehors '
                            'en hiver, les plantes en pot de la maison restent vertes. C’est une belle journée pour les arroser, '
                            'dépoussiérer leurs feuilles et les mettre dans un endroit lumineux.',
                   'h1': 'Journée des plantes d’intérieur : fiches gratuites de plantes en pot, arrosoir et rebord de fenêtre',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, regardez ensemble une plante de la maison : comptez '
                            'ses feuilles, touchez la terre et vérifiez si elle a soif. Puis coloriez les plantes du dessin pour qu’elles '
                            'lui ressemblent.',
                   'slug': 'journee-des-plantes-d-interieur',
                   'tarih_metni': '10 janvier 2027'},
            'hi': {'aciklama': 'घरेलू पौधा सराहना दिवस के मुफ़्त पेज: कैक्टस, स्नेक प्लांट और रसीले पौधों वाली खिड़की का रंग भरने का पेज, '
                               'पोस्टर टेम्पलेट, गमलों और झारे के कोलाज टुकड़े और बनाओ-लिखो होमवर्क पेज।',
                   'ad': 'घरेलू पौधा सराहना दिवस (10 जनवरी)',
                   'fikirler': ['कोलाज: पौधे, गमले और झारा काटो; कार्ड के नीचे एक शेल्फ़ बनाओ और अपना खिड़की वाला बगीचा सजाओ।',
                                'पोस्टर: पट्टी पर “मुझे अपने पौधे पसंद हैं” लिखो और बीच में घर का अपना पसंदीदा पौधा बनाओ।',
                                'रंग भरना: पत्तियों को हरे के अलग-अलग रंगों से और गमलों को नारंगी और भूरे से रंगो। कैक्टस के ऊपर का फूल लाल '
                                'करो।',
                                'होमवर्क पेज: फ़्रेम में इस दिन का चित्र बनाओ और लाइनों पर इसके बारे में कुछ वाक्य लिखो।'],
                   'giris': 'घरेलू पौधा सराहना दिवस हर साल 10 जनवरी को मनाया जाता है। सर्दियों में बाहर ठंड और धुंधलापन हो, तब भी घर के '
                            'गमलों के पौधे हरे रहते हैं। यह पौधों को पानी देने, पत्तियों की धूल साफ़ करने और उन्हें रोशनी वाली जगह रखने का '
                            'अच्छा दिन है।',
                   'h1': 'घरेलू पौधा सराहना दिवस की गतिविधियाँ: गमले के पौधे, पानी का झारा और खिड़की वाले मुफ़्त पेज',
                   'ipucu': 'पेजों पर कोई शब्द या अंक नहीं है। रंगने से पहले घर के किसी पौधे को साथ में देखें: पत्तियाँ गिनें, मिट्टी छूकर '
                            'देखें कि उसे प्यास तो नहीं लगी। फिर चित्र के पौधों को उसी जैसा रंगें।',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '10 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia das Plantas de Interior: página para colorir de uma janela com cacto, '
                               'espada-de-são-jorge e suculentas, modelo de cartaz, peças de colagem de vasos e regador e folha de tarefa '
                               'para desenhar e escrever.',
                   'ad': 'Dia das Plantas de Interior (10 de janeiro)',
                   'fikirler': ['Colagem: Recorte as plantas, os vasos e o regador; desenhe uma prateleira embaixo numa cartolina e monte '
                                'seu jardim de janela.',
                                'Cartaz: Escreva “Eu amo minhas plantas” na faixa e desenhe no meio sua planta favorita de casa.',
                                'Colorir: Pinte as folhas com verdes diferentes e os vasos de laranja e marrom. Faça a flor em cima do '
                                'cacto vermelha.',
                                'Folha de tarefa: Desenhe o dia na moldura e escreva algumas frases sobre ele nas linhas.'],
                   'giris': 'O Dia das Plantas de Interior é comemorado todo ano em 10 de janeiro. Mesmo quando lá fora está frio e '
                            'cinzento no inverno, as plantas de vaso de casa continuam verdes. É um bom dia para regá-las, tirar o pó das '
                            'folhas e colocá-las num lugar com luz.',
                   'h1': 'Dia das Plantas de Interior: folhas grátis de vasos, regador e parapeito da janela',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, olhem juntos uma planta de casa: contem as folhas, '
                            'toquem a terra e vejam se ela está com sede. Depois pintem as plantas do desenho parecidas com ela.',
                   'slug': 'dia-das-plantas-de-interior',
                   'tarih_metni': '10 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню комнатных растений: раскраска с подоконником, кактусом, сансевиерией и '
                               'суккулентами, шаблон плаката, детали для коллажа с горшками и лейкой и лист для домашнего задания «нарисуй '
                               'и напиши».',
                   'ad': 'День комнатных растений (10 января)',
                   'fikirler': ['Коллаж: вырежи растения, горшки и лейку; нарисуй внизу картона полку и собери свой сад на подоконнике.',
                                'Плакат: напиши на ленте «Я люблю свои растения» и нарисуй в центре своё любимое домашнее растение.',
                                'Раскраска: раскрась листья разными оттенками зелёного, а горшки оранжевым и коричневым. Цветок на макушке '
                                'кактуса сделай красным.',
                                'Лист для домашнего задания: нарисуй этот день в рамке и напиши о нём несколько предложений на строчках.'],
                   'giris': 'День комнатных растений отмечают каждый год 10 января. Даже когда зимой на улице холодно и серо, растения в '
                            'горшках дома остаются зелёными. Это хороший день, чтобы полить их, протереть листья от пыли и поставить в '
                            'светлое место.',
                   'h1': 'День комнатных растений: бесплатные листы с цветами в горшках, лейкой и подоконником',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием вместе рассмотрите растение дома: посчитайте листья, '
                            'потрогайте землю и проверьте, не хочет ли оно пить. Потом раскрасьте растения на рисунке похожими на него.',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '10 января 2027'},
            'tr': {'aciklama': 'Ev Bitkileri Günü için ücretsiz kâğıtlar: pencere kenarında kaktüs, paşa kılıcı ve sukulentli boyama '
                               'sayfası, afiş şablonu, saksı ve sulama kabı kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Ev Bitkileri Günü (10 Ocak)',
                   'fikirler': ['Kolaj: Bitkileri, saksıları ve sulama kabını kesin; bir kartonun altına raf çizip kendi pencere kenarı '
                                'bahçenizi kurun.',
                                'Afiş: Üst şeride “Bitkilerimi seviyorum” yazın, ortaya evdeki en sevdiğiniz bitkiyi çizin.',
                                'Boyama: Yaprakları yeşilin farklı tonlarıyla, saksıları turuncu ve kahverengiyle boyayın. Kaktüsün '
                                'tepesindeki çiçeği kırmızı yapın.',
                                'Ödev kâğıdı: Üstteki çerçeveye günün resmini çizin, alt çizgilere bu günü birkaç cümleyle anlatın.'],
                   'giris': 'Ev Bitkileri Günü her yıl 10 Ocak’ta kutlanır. Kışın dışarısı soğuk ve gri olsa da evdeki saksı bitkileri '
                            'yeşil kalır. Bu gün bitkileri sulamak, yapraklarının tozunu almak ve onları ışık alan bir yere koymak için '
                            'güzel bir fırsattır.',
                   'h1': 'Ev Bitkileri Günü etkinlikleri: saksı bitkileri, sulama kabı ve pencere kenarı kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce evdeki bir bitkiye birlikte bakın: yapraklarını sayın, toprağına '
                            'dokunun, susamış mı diye kontrol edin. Sonra resimdeki bitkileri ona benzeterek boyayın.',
                   'slug': 'ev-bitkileri-gunu',
                   'tarih_metni': '10 Ocak 2027'},
            'ur': {'aciklama': 'گھریلو پودوں کی قدر کے دن کے مفت صفحے: کیکٹس، اسنیک پلانٹ اور رس دار پودوں والا کھڑکی کا رنگ بھرنے کا صفحہ، '
                               'پوسٹر کا سانچہ، گملوں اور فوارے کے کولاج ٹکڑے اور بناؤ اور لکھو ہوم ورک صفحہ۔',
                   'ad': 'گھریلو پودوں کی قدر کا دن (10 جنوری)',
                   'fikirler': ['کولاج: پودے، گملے اور فوارہ کاٹو؛ کارڈ کے نیچے ایک شیلف بنا کر اپنا کھڑکی والا باغ سجاؤ۔',
                                'پوسٹر: پٹی پر “مجھے اپنے پودے پسند ہیں” لکھو اور بیچ میں گھر کا اپنا پسندیدہ پودا بناؤ۔',
                                'رنگ بھرنا: پتوں کو ہرے کے مختلف رنگوں سے اور گملوں کو نارنجی اور بھورے سے رنگو۔ کیکٹس کے اوپر والا پھول '
                                'سرخ کرو۔',
                                'ہوم ورک صفحہ: فریم میں اس دن کی تصویر بناؤ اور لائنوں پر اس کے بارے میں چند جملے لکھو۔'],
                   'giris': 'گھریلو پودوں کی قدر کا دن ہر سال 10 جنوری کو منایا جاتا ہے۔ سردیوں میں باہر ٹھنڈ اور دھندلاہٹ ہو تب بھی گھر کے '
                            'گملوں کے پودے ہرے رہتے ہیں۔ یہ پودوں کو پانی دینے، پتوں کی دھول صاف کرنے اور انہیں روشنی والی جگہ رکھنے کا '
                            'اچھا دن ہے۔',
                   'h1': 'گھریلو پودوں کی قدر کے دن کی سرگرمیاں: گملے کے پودوں، فوارے اور کھڑکی کے مفت صفحے',
                   'ipucu': 'صفحوں پر کوئی لفظ یا ہندسہ نہیں ہے۔ رنگنے سے پہلے گھر کے کسی پودے کو ساتھ مل کر دیکھیں: پتے گنیں، مٹی چھو کر '
                            'دیکھیں کہ اسے پیاس تو نہیں لگی۔ پھر تصویر کے پودوں کو اسی جیسا رنگیں۔',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '10 جنوری 2027'},
            'zh': {'aciklama': '室内植物欣赏日免费纸页：有仙人掌、虎尾兰和多肉植物的窗台涂色页、海报模板、花盆和洒水壶拼贴零件，以及画画写字作业纸。',
                   'ad': '室内植物欣赏日（1月10日）',
                   'fikirler': ['拼贴：剪下植物、花盆和洒水壶；在卡纸下方画一个架子，布置你自己的窗台花园。',
                                '海报：在横幅上写“我爱我的植物”，在中间画出你家里最喜欢的植物。',
                                '涂色：用深浅不同的绿色涂叶子，用橙色和棕色涂花盆。把仙人掌顶上的小花涂成红色。',
                                '作业纸：在框里画出这一天，在横线上写几句话。'],
                   'giris': '室内植物欣赏日在每年的1月10日。冬天外面又冷又灰，家里的盆栽却还是绿绿的。这一天很适合给植物浇浇水、擦擦叶子上的灰，再把它们放到明亮的地方。',
                   'h1': '室内植物欣赏日活动：免费的盆栽、洒水壶和窗台纸页',
                   'ipucu': '纸页上没有文字和数字。涂色前，一起看看家里的一盆植物：数数叶子，摸摸泥土，看看它渴不渴。然后照着它的样子给画里的植物涂色。',
                   'slug': 'houseplant-appreciation-day',
                   'tarih_metni': '2027年1月10日'}},
  'slug': 'ev-bitkileri-gunu',
  'tarih': '2027-01-10',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم القبعة: صفحة تلوين لواجهة محل قبعات، وقالب ملصق، وقطع كولاج لقبعة الصوف وقبعة القش والكاب '
                               'وقبعة الحفلة، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم القبعة (15 يناير)',
                   'fikirler': ['كولاج: قص القبعات، وارسم على كرتونة وجوهًا أو حيوانات أو رجال ثلج والصق القبعات على رؤوسهم.',
                                'ملصق: اكتب على الشريط «يوم القبعة» وارسم في الوسط قبعة غريبة صممتها بنفسك.',
                                'تلوين: لوّن القبعات في الواجهة بألوان مختلفة؛ أضف خطوطًا إلى قبعة الصوف وزهورًا إلى قبعة القش.',
                                'ورقة الواجب: ارسم هذه المناسبة في الإطار واكتب عنها بضع جمل على السطور.'],
                   'giris': 'يُحتفل بيوم القبعة كل عام في 15 يناير. في هذا اليوم يمكنك أن تلبس قبعتك المفضلة أو تصمم قبعتك الخاصة. في '
                            'الشتاء تدفئنا قبعة الصوف، وفي الصيف تحمينا قبعة القش من الشمس؛ لكل قبعة عمل وحكاية.',
                   'h1': 'أنشطة يوم القبعة: أوراق مجانية لقبعة الصوف وقبعة القش والكاب ومحل القبعات',
                   'ipucu': 'لا توجد كلمات أو أرقام في الأوراق. قبل التلوين انظروا معًا إلى القبعات في البيت: أيها للشتاء وأيها للصيف؟ ثم '
                            'اصنعوا قبعة من الورق والبسوها والتقطوا صورة.',
                   'slug': 'national-hat-day',
                   'tarih_metni': '15 يناير 2027'},
            'bn': {'aciklama': 'টুপি দিবসের বিনামূল্যের পাতা: টুপির দোকানের জানালার রং করার পাতা, পোস্টার টেমপ্লেট, উলের টুপি, খড়ের টুপি, '
                               'ক্যাপ আর পার্টি টুপির কোলাজের টুকরো আর আঁকো-লেখো হোমওয়ার্ক পাতা।',
                   'ad': 'টুপি দিবস (১৫ জানুয়ারি)',
                   'fikirler': ['কোলাজ: টুপিগুলো কাটো; কার্ডে মুখ, প্রাণী বা স্নোম্যান এঁকে টুপিগুলো তাদের মাথায় লাগাও।',
                                'পোস্টার: ফিতায় “টুপি দিবস” লেখো আর মাঝে নিজের বানানো একটি মজার টুপি আঁকো।',
                                'রং করা: জানালার টুপিগুলো নানা রঙে রং করো; উলের টুপিতে ডোরা আর খড়ের টুপিতে ফুল যোগ করো।',
                                'হোমওয়ার্ক পাতা: ফ্রেমে এই দিনের ছবি আঁকো আর লাইনে এ নিয়ে কয়েকটি বাক্য লেখো।'],
                   'giris': 'টুপি দিবস প্রতি বছর ১৫ জানুয়ারি পালিত হয়। এই দিনে তুমি প্রিয় টুপিটি পরতে পারো বা নিজের টুপি বানাতে পারো। '
                            'শীতে উলের টুপি গরম রাখে আর গরমে খড়ের টুপি রোদ থেকে বাঁচায়; প্রতিটি টুপির একটা কাজ আর একটা গল্প আছে।',
                   'h1': 'টুপি দিবসের কাজ: উলের টুপি, খড়ের টুপি, ক্যাপ আর টুপির দোকানের বিনামূল্যের পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো লেখা বা সংখ্যা নেই। রং করার আগে ঘরের টুপিগুলো একসঙ্গে দেখুন: কোনগুলো শীতের আর কোনগুলো গরমের? '
                            'তারপর কাগজের একটি টুপি বানিয়ে পরুন আর ছবি তুলুন।',
                   'slug': 'national-hat-day',
                   'tarih_metni': '১৫ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free sheets for National Hat Day: a hat shop window coloring page, a poster template, beanie, straw hat, '
                               'cap and party hat collage pieces and a draw-and-write homework page.',
                   'ad': 'National Hat Day (January 15)',
                   'fikirler': ['Collage: Cut out the hats; draw faces, animals or snowmen on a card and glue the hats on their heads.',
                                'Poster: Write “Hat Day” on the banner and draw a wild hat you designed yourself in the middle.',
                                'Coloring: Color the hats in the window with different colors; add stripes to the beanie and flowers to the '
                                'straw hat.',
                                'Homework page: Draw the day in the frame and write a few sentences about it on the lines.'],
                   'giris': 'National Hat Day is celebrated every year on January 15. On this day you can wear your favorite hat or design '
                            'your own. In winter a beanie keeps us warm and in summer a straw hat protects us from the sun; every hat has a '
                            'job and a story.',
                   'h1': 'National Hat Day activities: free beanie, straw hat, cap and hat shop sheets',
                   'ipucu': 'The sheets have no words or numbers. Before coloring, look at the hats at home together: which ones are for '
                            'winter and which for summer? Then make a paper hat, put it on and take a photo.',
                   'slug': 'national-hat-day',
                   'tarih_metni': 'January 15, 2027'},
            'es': {'aciklama': 'Láminas gratis para el Día del Sombrero: página para colorear del escaparate de una sombrerería, plantilla '
                               'de cartel, piezas de collage de gorro de lana, sombrero de paja, gorra y gorro de fiesta y hoja de tarea '
                               'para dibujar y escribir.',
                   'ad': 'Día del Sombrero (15 de enero)',
                   'fikirler': ['Collage: Recorta los sombreros; dibuja caras, animales o muñecos de nieve en una cartulina y pégales los '
                                'sombreros en la cabeza.',
                                'Cartel: Escribe “Día del Sombrero” en la cinta y dibuja en el centro un sombrero loco que hayas diseñado '
                                'tú.',
                                'Colorear: Pinta los sombreros del escaparate de distintos colores; añade rayas al gorro de lana y flores '
                                'al sombrero de paja.',
                                'Hoja de tarea: Dibuja el día en el marco y escribe unas frases sobre él en las líneas.'],
                   'giris': 'El Día del Sombrero se celebra cada año el 15 de enero. Ese día puedes ponerte tu sombrero favorito o diseñar '
                            'el tuyo. En invierno el gorro de lana nos abriga y en verano el sombrero de paja nos protege del sol; cada '
                            'sombrero tiene una función y una historia.',
                   'h1': 'Día del Sombrero: láminas gratis de gorro de lana, sombrero de paja, gorra y tienda de sombreros',
                   'ipucu': 'Las láminas no tienen palabras ni números. Antes de colorear, mirad juntos los sombreros de casa: ¿cuáles son '
                            'de invierno y cuáles de verano? Luego haced un sombrero de papel, ponéoslo y sacad una foto.',
                   'slug': 'dia-del-sombrero',
                   'tarih_metni': '15 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée du chapeau : coloriage de la vitrine d’une chapellerie, modèle d’affiche, '
                               'pièces de collage bonnet, chapeau de paille, casquette et chapeau de fête et fiche de devoir '
                               'dessiner-écrire.',
                   'ad': 'Journée du chapeau (15 janvier)',
                   'fikirler': ['Collage : Découpe les chapeaux ; dessine des visages, des animaux ou des bonshommes de neige sur un carton '
                                'et colle-leur les chapeaux sur la tête.',
                                'Affiche : Écris « Journée du chapeau » sur la banderole et dessine au milieu un chapeau fou que tu as '
                                'inventé.',
                                'Coloriage : Colorie les chapeaux de la vitrine de couleurs différentes ; ajoute des rayures au bonnet et '
                                'des fleurs au chapeau de paille.',
                                'Fiche de devoir : dessine ce jour dans le cadre et écris quelques phrases sur les lignes.'],
                   'giris': 'La Journée du chapeau a lieu chaque année le 15 janvier. Ce jour-là, tu peux porter ton chapeau préféré ou '
                            'inventer le tien. En hiver, le bonnet nous tient chaud et en été, le chapeau de paille nous protège du soleil '
                            '; chaque chapeau a un rôle et une histoire.',
                   'h1': 'Journée du chapeau : fiches gratuites de bonnet, chapeau de paille, casquette et boutique de chapeaux',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Avant de colorier, regardez ensemble les chapeaux de la maison : '
                            'lesquels sont pour l’hiver, lesquels pour l’été ? Puis fabriquez un chapeau en papier, mettez-le et prenez une '
                            'photo.',
                   'slug': 'journee-du-chapeau',
                   'tarih_metni': '15 janvier 2027'},
            'hi': {'aciklama': 'टोपी दिवस के मुफ़्त पेज: टोपी की दुकान की खिड़की का रंग भरने का पेज, पोस्टर टेम्पलेट, ऊनी टोपी, तिनके का '
                               'हैट, कैप और पार्टी टोपी के कोलाज टुकड़े और बनाओ-लिखो होमवर्क पेज।',
                   'ad': 'टोपी दिवस (15 जनवरी)',
                   'fikirler': ['कोलाज: टोपियाँ काटो; कार्ड पर चेहरे, जानवर या स्नोमैन बनाकर टोपियाँ उनके सिर पर चिपकाओ।',
                                'पोस्टर: पट्टी पर “टोपी दिवस” लिखो और बीच में अपनी बनाई एक मज़ेदार टोपी बनाओ।',
                                'रंग भरना: खिड़की की टोपियों को अलग-अलग रंगों से भरो; ऊनी टोपी पर धारियाँ और तिनके के हैट पर फूल जोड़ो।',
                                'होमवर्क पेज: फ़्रेम में इस दिन का चित्र बनाओ और लाइनों पर इसके बारे में कुछ वाक्य लिखो।'],
                   'giris': 'टोपी दिवस हर साल 15 जनवरी को मनाया जाता है। इस दिन तुम अपनी पसंदीदा टोपी पहन सकते हो या अपनी खुद की टोपी बना '
                            'सकते हो। सर्दी में ऊनी टोपी गर्म रखती है और गर्मी में तिनके का हैट धूप से बचाता है; हर टोपी का एक काम और एक '
                            'कहानी होती है।',
                   'h1': 'टोपी दिवस की गतिविधियाँ: ऊनी टोपी, तिनके का हैट, कैप और टोपी की दुकान वाले मुफ़्त पेज',
                   'ipucu': 'पेजों पर कोई शब्द या अंक नहीं है। रंगने से पहले घर की टोपियाँ साथ में देखें: कौन-सी सर्दी की हैं और कौन-सी '
                            'गर्मी की? फिर कागज़ की एक टोपी बनाकर पहनें और फ़ोटो लें।',
                   'slug': 'national-hat-day',
                   'tarih_metni': '15 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia do Chapéu: página para colorir da vitrine de uma chapelaria, modelo de cartaz, '
                               'peças de colagem de gorro, chapéu de palha, boné e chapéu de festa e folha de tarefa para desenhar e '
                               'escrever.',
                   'ad': 'Dia do Chapéu (15 de janeiro)',
                   'fikirler': ['Colagem: Recorte os chapéus; desenhe rostos, animais ou bonecos de neve numa cartolina e cole os chapéus '
                                'na cabeça deles.',
                                'Cartaz: Escreva “Dia do Chapéu” na faixa e desenhe no meio um chapéu maluco criado por você.',
                                'Colorir: Pinte os chapéus da vitrine de cores diferentes; ponha listras no gorro e flores no chapéu de '
                                'palha.',
                                'Folha de tarefa: Desenhe o dia na moldura e escreva algumas frases sobre ele nas linhas.'],
                   'giris': 'O Dia do Chapéu é comemorado todo ano em 15 de janeiro. Nesse dia você pode usar seu chapéu favorito ou criar '
                            'o seu. No inverno o gorro nos aquece e no verão o chapéu de palha nos protege do sol; cada chapéu tem uma '
                            'função e uma história.',
                   'h1': 'Dia do Chapéu: folhas grátis de gorro, chapéu de palha, boné e loja de chapéus',
                   'ipucu': 'As folhas não têm palavras nem números. Antes de colorir, olhem juntos os chapéus de casa: quais são de '
                            'inverno e quais de verão? Depois façam um chapéu de papel, coloquem e tirem uma foto.',
                   'slug': 'dia-do-chapeu',
                   'tarih_metni': '15 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню шляпы: раскраска с витриной шляпного магазина, шаблон плаката, детали для коллажа — '
                               'шапка, соломенная шляпа, кепка и праздничный колпак — и лист для домашнего задания «нарисуй и напиши».',
                   'ad': 'День шляпы (15 января)',
                   'fikirler': ['Коллаж: вырежи шляпы; нарисуй на картоне лица, зверей или снеговиков и приклей шляпы им на головы.',
                                'Плакат: напиши на ленте «День шляпы» и нарисуй в центре необычную шляпу, которую придумал сам.',
                                'Раскраска: раскрась шляпы на витрине разными цветами; добавь шапке полоски, а соломенной шляпе цветы.',
                                'Лист для домашнего задания: нарисуй этот день в рамке и напиши о нём несколько предложений на строчках.'],
                   'giris': 'День шляпы отмечают каждый год 15 января. В этот день можно надеть любимую шляпу или придумать свою. Зимой '
                            'шапка греет, а летом соломенная шляпа защищает от солнца; у каждой шляпы есть своё дело и своя история.',
                   'h1': 'День шляпы: бесплатные листы с шапкой, соломенной шляпой, кепкой и шляпным магазином',
                   'ipucu': 'На листах нет слов и цифр. Перед раскрашиванием вместе рассмотрите шапки и шляпы дома: какие для зимы, а какие '
                            'для лета? Потом сделайте шляпу из бумаги, наденьте её и сфотографируйтесь.',
                   'slug': 'national-hat-day',
                   'tarih_metni': '15 января 2027'},
            'tr': {'aciklama': 'Şapka Günü için ücretsiz kâğıtlar: şapka dükkânı vitrini boyama sayfası, afiş şablonu, bere, hasır şapka, '
                               'kep ve parti şapkası kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Şapka Günü (15 Ocak)',
                   'fikirler': ['Kolaj: Şapkaları kesin; bir kartona yüzler, hayvanlar ya da kardan adamlar çizip şapkaları başlarına '
                                'yapıştırın.',
                                'Afiş: Üst şeride “Şapka Günü” yazın, ortaya kendi tasarladığınız çılgın bir şapka çizin.',
                                'Boyama: Vitrindeki şapkaları farklı renklerle boyayın; bereye çizgili, hasır şapkaya çiçekli bir desen '
                                'ekleyin.',
                                'Ödev kâğıdı: Üstteki çerçeveye günün resmini çizin, alt çizgilere bu günü birkaç cümleyle anlatın.'],
                   'giris': 'Şapka Günü her yıl 15 Ocak’ta kutlanır. Bu gün en sevdiğiniz şapkayı takabilir ya da kendi şapkanızı '
                            'tasarlayabilirsiniz. Kışın bere bizi sıcak tutar, yazın hasır şapka güneşten korur; her şapkanın bir görevi ve '
                            'bir hikâyesi vardır.',
                   'h1': 'Şapka Günü etkinlikleri: bere, hasır şapka, kep ve şapka dükkânı kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Boyamadan önce evdeki şapkalara birlikte bakın: hangisi kış, hangisi yaz için? '
                            'Sonra kâğıttan bir şapka yapıp takın ve fotoğrafını çekin.',
                   'slug': 'sapka-gunu',
                   'tarih_metni': '15 Ocak 2027'},
            'ur': {'aciklama': 'ٹوپی کے دن کے مفت صفحے: ٹوپیوں کی دکان کی کھڑکی کا رنگ بھرنے کا صفحہ، پوسٹر کا سانچہ، اونی ٹوپی، تنکوں کا '
                               'ہیٹ، کیپ اور پارٹی ٹوپی کے کولاج ٹکڑے اور بناؤ اور لکھو ہوم ورک صفحہ۔',
                   'ad': 'ٹوپی کا دن (15 جنوری)',
                   'fikirler': ['کولاج: ٹوپیاں کاٹو؛ کارڈ پر چہرے، جانور یا برف کے پتلے بنا کر ٹوپیاں ان کے سروں پر چپکاؤ۔',
                                'پوسٹر: پٹی پر “ٹوپی کا دن” لکھو اور بیچ میں اپنی بنائی ہوئی ایک مزے دار ٹوپی بناؤ۔',
                                'رنگ بھرنا: کھڑکی کی ٹوپیوں کو مختلف رنگوں سے بھرو؛ اونی ٹوپی پر دھاریاں اور تنکوں کے ہیٹ پر پھول بناؤ۔',
                                'ہوم ورک صفحہ: فریم میں اس دن کی تصویر بناؤ اور لائنوں پر اس کے بارے میں چند جملے لکھو۔'],
                   'giris': 'ٹوپی کا دن ہر سال 15 جنوری کو منایا جاتا ہے۔ اس دن تم اپنی پسندیدہ ٹوپی پہن سکتے ہو یا اپنی ٹوپی خود بنا سکتے '
                            'ہو۔ سردیوں میں اونی ٹوپی گرم رکھتی ہے اور گرمیوں میں تنکوں کا ہیٹ دھوپ سے بچاتا ہے؛ ہر ٹوپی کا ایک کام اور ایک '
                            'کہانی ہوتی ہے۔',
                   'h1': 'ٹوپی کے دن کی سرگرمیاں: اونی ٹوپی، تنکوں کا ہیٹ، کیپ اور ٹوپیوں کی دکان کے مفت صفحے',
                   'ipucu': 'صفحوں پر کوئی لفظ یا ہندسہ نہیں ہے۔ رنگنے سے پہلے گھر کی ٹوپیاں ساتھ مل کر دیکھیں: کون سی سردی کی ہیں اور کون '
                            'سی گرمی کی؟ پھر کاغذ کی ایک ٹوپی بنا کر پہنیں اور تصویر لیں۔',
                   'slug': 'national-hat-day',
                   'tarih_metni': '15 جنوری 2027'},
            'zh': {'aciklama': '帽子日免费纸页：帽子店橱窗涂色页、海报模板、毛线帽、草帽、鸭舌帽和派对帽拼贴零件，以及画画写字作业纸。',
                   'ad': '帽子日（1月15日）',
                   'fikirler': ['拼贴：剪下帽子；在卡纸上画脸、小动物或雪人，再把帽子贴到它们头上。',
                                '海报：在横幅上写“帽子日”，在中间画一顶你自己设计的奇特帽子。',
                                '涂色：用不同颜色涂橱窗里的帽子；给毛线帽加条纹，给草帽加小花。',
                                '作业纸：在框里画出这一天，在横线上写几句话。'],
                   'giris': '帽子日在每年的1月15日。这一天你可以戴上最喜欢的帽子，或者自己设计一顶。冬天毛线帽让我们暖和，夏天草帽帮我们挡太阳；每顶帽子都有自己的用处和故事。',
                   'h1': '帽子日活动：免费的毛线帽、草帽、鸭舌帽和帽子店纸页',
                   'ipucu': '纸页上没有文字和数字。涂色前，一起看看家里的帽子：哪些是冬天戴的，哪些是夏天戴的？然后用纸做一顶帽子，戴上拍张照片。',
                   'slug': 'national-hat-day',
                   'tarih_metni': '2027年1月15日'}},
  'slug': 'sapka-gunu',
  'tarih': '2027-01-15',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم البطة المطاطية: صفحة تلوين لعائلة بط في حوض مليء بالرغوة، وقالب ملصق، وقطع كولاج للبطة '
                               'المطاطية والقارب والصابون والإسفنجة والفقاعات، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم البطة المطاطية (13 يناير)',
                   'fikirler': ['كولاج: قص البط والقارب والفقاعات، وارسم ماءً متموجًا على كرتونة زرقاء والصقها كلها فوق الماء.',
                                'ملصق: اكتب على الشريط «يوم البطة المطاطية» وارسم في الوسط أطرف بطة لديك: بقبعة أو نظارة أو عباءة.',
                                'تلوين: لوّن البط بالأصفر أو البرتقالي أو الوردي أو الأزرق، واترك فقاعات الحوض بيضاء ولوّن حوافها بالأزرق '
                                'الفاتح.',
                                'ورقة الواجب: ارسم أكثر ما تحب فعله وقت الاستحمام واكتب بضع جمل.'],
                   'giris': 'يُحتفل بيوم البطة المطاطية كل عام في 13 يناير. البطة المطاطية الصفراء من أحب الألعاب التي تجعل وقت الاستحمام '
                            'ممتعًا. في هذا اليوم يمكنك أن تلوّن بطتك أو تختار لها اسمًا أو تصمم عائلة بط خاصة بك.',
                   'h1': 'أنشطة يوم البطة المطاطية: أوراق مجانية للحمّام والرغوة وعائلة البط والقارب اللعبة',
                   'ipucu': 'لا توجد كلمات أو أرقام في الأوراق. ضعوا بطة مطاطية في ماء الحمّام: لماذا لا تغرق؟ الهواء في داخلها يجعلها '
                            'تطفو. ثم حاولوا رسمها وأنتم تنظرون إليها.',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '13 يناير 2027'},
            'bn': {'aciklama': 'রাবারের হাঁস দিবসের বিনামূল্যের পাতা: ফেনাভরা বাথটাবে হাঁস পরিবারের রং করার পাতা, পোস্টার টেমপ্লেট, রাবারের '
                               'হাঁস, নৌকা, সাবান, স্পঞ্জ আর বুদবুদের কোলাজ টুকরো আর আঁকা-লেখার বাড়ির কাজের পাতা।',
                   'ad': 'রাবারের হাঁস দিবস (১৩ জানুয়ারি)',
                   'fikirler': ['কোলাজ: হাঁস, নৌকা আর বুদবুদ কাটো; নীল কার্ডে ঢেউখেলানো পানি এঁকে সবগুলো পানির ওপর লাগাও।',
                                'পোস্টার: পট্টিতে “রাবারের হাঁস দিবস” লেখো আর মাঝে তোমার সবচেয়ে মজার হাঁসটি আঁকো: টুপি, চশমা বা আলখাল্লা '
                                'পরা।',
                                'রং করা: হাঁসগুলো হলুদ, কমলা, গোলাপি বা নীল করো; টাবের বুদবুদ সাদা রেখে কিনারা হালকা নীল করো।',
                                'বাড়ির কাজের পাতা: গোসলের সময় তোমার সবচেয়ে প্রিয় কাজটি এঁকে কয়েকটি বাক্য লেখো।'],
                   'giris': 'রাবারের হাঁস দিবস প্রতি বছর ১৩ জানুয়ারি পালিত হয়। হলুদ রাবারের হাঁস গোসলের সময়কে মজার করে তোলা সবচেয়ে '
                            'প্রিয় খেলনাগুলোর একটি। এই দিনে তুমি তোমার হাঁসে রং করতে পারো, তার নাম রাখতে পারো বা নিজের হাঁস পরিবার বানাতে '
                            'পারো।',
                   'h1': 'রাবারের হাঁস দিবসের কাজ: গোসল, ফেনা, হাঁস পরিবার আর খেলনা নৌকার বিনামূল্যের পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো লেখা বা সংখ্যা নেই। গোসলের পানিতে একটি রাবারের হাঁস ছাড়ুন: সেটি ডোবে না কেন? ভেতরের বাতাস '
                            'তাকে ভাসিয়ে রাখে। তারপর হাঁসটি দেখে আঁকার চেষ্টা করুন।',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '১৩ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free sheets for National Rubber Ducky Day: a coloring page of a duck family in a bubbly bathtub, a poster '
                               'template, rubber duck, boat, soap, sponge and bubble collage pieces and a draw-and-write homework page.',
                   'ad': 'National Rubber Ducky Day (January 13)',
                   'fikirler': ['Collage: Cut out the ducks, the boat and the bubbles; draw wavy water on a blue card and glue them all on '
                                'top of the water.',
                                'Poster: Write “Rubber Ducky Day” on the banner and draw your funniest duck in the middle: with a hat, '
                                'glasses or a cape.',
                                'Coloring: Make the ducks yellow, orange, pink or blue; leave the bubbles in the tub white and color their '
                                'edges light blue.',
                                'Homework page: Draw what you like doing most at bath time and write a few sentences about it.'],
                   'giris': 'National Rubber Ducky Day is celebrated every year on January 13. The yellow rubber duck is one of the '
                            'best-loved toys for turning bath time into fun. On this day you can color your duck, give it a name or design '
                            'your own duck family.',
                   'h1': 'National Rubber Ducky Day activities: free bath, bubbles, duck family and toy boat sheets',
                   'ipucu': 'The sheets have no words or numbers. Put a rubber duck in the bath: why does it not sink? The air inside keeps '
                            'it afloat. Then try drawing the duck while looking at it.',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': 'January 13, 2027'},
            'es': {'aciklama': 'Láminas gratis para el Día del Patito de Goma: página para colorear de una familia de patos en una bañera '
                               'con espuma, plantilla de cartel, piezas de collage de patito, barco, jabón, esponja y burbujas y hoja de '
                               'tarea para dibujar y escribir.',
                   'ad': 'Día del Patito de Goma (13 de enero)',
                   'fikirler': ['Collage: Recorta los patos, el barco y las burbujas; dibuja agua ondulada en una cartulina azul y pégalo '
                                'todo encima del agua.',
                                'Cartel: Escribe “Día del Patito de Goma” en la cinta y dibuja en el centro tu pato más divertido: con '
                                'sombrero, gafas o capa.',
                                'Colorear: Pinta los patos de amarillo, naranja, rosa o azul; deja blancas las burbujas de la bañera y '
                                'colorea sus bordes de azul claro.',
                                'Hoja de tarea: Dibuja lo que más te gusta hacer a la hora del baño y escribe unas frases.'],
                   'giris': 'El Día del Patito de Goma se celebra cada año el 13 de enero. El patito amarillo de goma es uno de los '
                            'juguetes más queridos para convertir la hora del baño en diversión. Ese día puedes colorear tu patito, ponerle '
                            'nombre o inventar tu propia familia de patos.',
                   'h1': 'Día del Patito de Goma: láminas gratis de baño, burbujas, familia de patos y barquito de juguete',
                   'ipucu': 'Las láminas no tienen palabras ni números. Poned un patito de goma en el agua del baño: ¿por qué no se hunde? '
                            'El aire de dentro lo hace flotar. Luego intentad dibujarlo mirándolo.',
                   'slug': 'dia-del-patito-de-goma',
                   'tarih_metni': '13 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée du canard en plastique : coloriage d’une famille de canards dans une '
                               'baignoire pleine de mousse, modèle d’affiche, pièces de collage canard, bateau, savon, éponge et bulles et '
                               'fiche de devoir à dessiner et écrire.',
                   'ad': 'Journée du canard en plastique (13 janvier)',
                   'fikirler': ['Collage : Découpe les canards, le bateau et les bulles ; dessine de l’eau ondulée sur un carton bleu et '
                                'colle le tout sur l’eau.',
                                'Affiche : Écris « Journée du canard » sur la bande et dessine au milieu ton canard le plus drôle : avec un '
                                'chapeau, des lunettes ou une cape.',
                                'Coloriage : Colorie les canards en jaune, orange, rose ou bleu ; laisse les bulles de la baignoire '
                                'blanches et colorie leur bord en bleu clair.',
                                'Fiche de devoir : Dessine ce que tu préfères faire au moment du bain et écris quelques phrases.'],
                   'giris': 'La Journée du canard en plastique a lieu chaque année le 13 janvier. Le petit canard jaune est l’un des jouets '
                            'préférés pour transformer l’heure du bain en jeu. Ce jour-là, tu peux colorier ton canard, lui donner un nom '
                            'ou inventer ta propre famille de canards.',
                   'h1': 'Journée du canard en plastique : fiches gratuites de bain, bulles, famille de canards et petit bateau',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Posez un canard en plastique dans l’eau du bain : pourquoi ne coule-t-il '
                            'pas ? L’air à l’intérieur le fait flotter. Puis essayez de le dessiner en le regardant.',
                   'slug': 'journee-du-canard-en-plastique',
                   'tarih_metni': '13 janvier 2027'},
            'hi': {'aciklama': 'रबर डकी दिवस के मुफ़्त पेज: झाग भरे टब में बत्तख परिवार का रंग भरने का पेज, पोस्टर टेम्पलेट, रबर बत्तख, '
                               'नाव, साबुन, स्पंज और बुलबुलों के कोलाज टुकड़े और चित्र बनाकर लिखने वाला होमवर्क पेज।',
                   'ad': 'रबर डकी दिवस (13 जनवरी)',
                   'fikirler': ['कोलाज: बत्तखें, नाव और बुलबुले काटो; नीले कार्ड पर लहरदार पानी बनाकर सबको पानी पर चिपकाओ।',
                                'पोस्टर: पट्टी पर “रबर डकी दिवस” लिखो और बीच में अपनी सबसे मज़ेदार बत्तख बनाओ: टोपी, चश्मे या चोगे के साथ।',
                                'रंग भरना: बत्तखों को पीला, नारंगी, गुलाबी या नीला रंगो; टब के बुलबुले सफ़ेद छोड़ो और उनके किनारे हल्के '
                                'नीले रंग से रंगो।',
                                'होमवर्क पेज: नहाते समय तुम्हें सबसे ज़्यादा क्या करना पसंद है, वह बनाओ और कुछ वाक्य लिखो।'],
                   'giris': 'रबर डकी दिवस हर साल 13 जनवरी को मनाया जाता है। पीली रबर बत्तख नहाने के समय को मज़ेदार बनाने वाले सबसे पसंदीदा '
                            'खिलौनों में से है। इस दिन तुम अपनी बत्तख को रंग सकते हो, उसका नाम रख सकते हो या अपना बत्तख परिवार बना सकते हो।',
                   'h1': 'रबर डकी दिवस की गतिविधियाँ: नहाने, झाग, बत्तख परिवार और खिलौना नाव वाले मुफ़्त पेज',
                   'ipucu': 'पेजों पर कोई शब्द या अंक नहीं है। नहाने के पानी में एक रबर बत्तख डालें: वह डूबती क्यों नहीं? अंदर की हवा उसे '
                            'तैराती है। फिर बत्तख को देखकर उसे बनाने की कोशिश करें।',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '13 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia do Patinho de Borracha: página para colorir de uma família de patos numa banheira '
                               'com espuma, modelo de cartaz, peças de colagem de patinho, barco, sabonete, esponja e bolhas e folha de '
                               'tarefa para desenhar e escrever.',
                   'ad': 'Dia do Patinho de Borracha (13 de janeiro)',
                   'fikirler': ['Colagem: Recorte os patos, o barco e as bolhas; desenhe água ondulada numa cartolina azul e cole tudo em '
                                'cima da água.',
                                'Cartaz: Escreva “Dia do Patinho” na faixa e desenhe no meio o seu pato mais engraçado: de chapéu, óculos '
                                'ou capa.',
                                'Pintura: Pinte os patos de amarelo, laranja, rosa ou azul; deixe as bolhas da banheira brancas e pinte as '
                                'bordas de azul-claro.',
                                'Folha de tarefa: Desenhe o que você mais gosta de fazer na hora do banho e escreva algumas frases.'],
                   'giris': 'O Dia do Patinho de Borracha é comemorado todo ano em 13 de janeiro. O patinho amarelo de borracha é um dos '
                            'brinquedos mais queridos para deixar a hora do banho divertida. Nesse dia você pode colorir seu patinho, dar '
                            'um nome a ele ou criar sua própria família de patos.',
                   'h1': 'Dia do Patinho de Borracha: folhas grátis de banho, bolhas, família de patos e barquinho de brinquedo',
                   'ipucu': 'As folhas não têm palavras nem números. Coloquem um patinho de borracha na água do banho: por que ele não '
                            'afunda? O ar lá dentro faz ele boiar. Depois tentem desenhá-lo olhando para ele.',
                   'slug': 'dia-do-patinho-de-borracha',
                   'tarih_metni': '13 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню резиновой уточки: раскраска с семьёй уточек в ванне с пеной, шаблон плаката, детали '
                               'для коллажа — уточки, кораблик, мыло, губка и пузыри — и лист для рисования и письма.',
                   'ad': 'День резиновой уточки (13 января)',
                   'fikirler': ['Коллаж: вырежи уточек, кораблик и пузыри; нарисуй на синем картоне волны и наклей всё поверх воды.',
                                'Плакат: напиши на ленте «День уточки», а в середине нарисуй самую смешную уточку — в шляпе, очках или '
                                'плаще.',
                                'Раскраска: сделай уточек жёлтыми, оранжевыми, розовыми или голубыми; пузыри в ванне оставь белыми, а их '
                                'края раскрась светло-голубым.',
                                'Лист для заданий: нарисуй, что ты больше всего любишь делать во время купания, и напиши пару предложений.'],
                   'giris': 'День резиновой уточки отмечают каждый год 13 января. Жёлтая резиновая уточка — одна из самых любимых игрушек, '
                            'с ней купание превращается в игру. В этот день можно раскрасить свою уточку, придумать ей имя или нарисовать '
                            'целую семью уточек.',
                   'h1': 'День резиновой уточки: бесплатные листы с ванной, пеной, семьёй уточек и игрушечным корабликом',
                   'ipucu': 'На листах нет слов и цифр. Опустите резиновую уточку в воду: почему она не тонет? Её держит на плаву воздух '
                            'внутри. Потом попробуйте нарисовать уточку, глядя на неё.',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '13 января 2027'},
            'tr': {'aciklama': 'Lastik Ördek Günü için ücretsiz kâğıtlar: köpüklü küvette ördek ailesi boyama sayfası, afiş şablonu, lastik '
                               'ördek, tekne, sabun, sünger ve kabarcık kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Lastik Ördek Günü (13 Ocak)',
                   'fikirler': ['Kolaj: Ördekleri, tekneyi ve kabarcıkları kesin; mavi bir kartona dalgalı bir su çizip hepsini suyun '
                                'üstüne yapıştırın.',
                                'Afiş: Üst şeride “Lastik Ördek Günü” yazın, ortaya en komik ördeğinizi çizin: şapkalı, gözlüklü ya da '
                                'pelerinli.',
                                'Boyama: Ördekleri sarı, turuncu, pembe ya da mavi yapın; küvetteki köpükleri beyaz bırakıp kenarlarını '
                                'açık maviyle boyayın.',
                                'Ödev kâğıdı: Banyo vaktinde en çok ne yapmayı sevdiğinizi çizin ve birkaç cümleyle anlatın.'],
                   'giris': 'Lastik Ördek Günü her yıl 13 Ocak’ta kutlanır. Sarı lastik ördek, banyo vaktini eğlenceye çeviren en sevilen '
                            'oyuncaklardan biridir. Bu gün ördeğinizi boyayabilir, ona bir isim verebilir ya da kendi ördek ailenizi '
                            'tasarlayabilirsiniz.',
                   'h1': 'Lastik Ördek Günü etkinlikleri: banyo, köpük, ördek ailesi ve oyuncak tekne kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Banyoda bir lastik ördeği suya bırakın: neden batmıyor? İçindeki hava onu '
                            'yüzdürür. Sonra ördeği kâğıda bakarak çizmeyi deneyin.',
                   'slug': 'lastik-ordek-gunu',
                   'tarih_metni': '13 Ocak 2027'},
            'ur': {'aciklama': 'ربڑ کی بطخ کے دن کے مفت صفحے: جھاگ بھرے ٹب میں بطخ خاندان کا رنگ بھرنے کا صفحہ، پوسٹر کا سانچہ، ربڑ کی بطخ، '
                               'کشتی، صابن، اسپنج اور بلبلوں کے کولاج ٹکڑے اور ڈرائنگ اور لکھنے کا ہوم ورک صفحہ۔',
                   'ad': 'ربڑ کی بطخ کا دن (13 جنوری)',
                   'fikirler': ['کولاج: بطخیں، کشتی اور بلبلے کاٹو؛ نیلے کارڈ پر لہردار پانی بنا کر سب کو پانی پر چپکاؤ۔',
                                'پوسٹر: پٹی پر “ربڑ کی بطخ کا دن” لکھو اور بیچ میں اپنی سب سے مزے دار بطخ بناؤ: ٹوپی، عینک یا چوغے کے ساتھ۔',
                                'رنگ بھرنا: بطخوں کو پیلا، نارنجی، گلابی یا نیلا رنگو؛ ٹب کے بلبلے سفید چھوڑو اور ان کے کنارے ہلکے نیلے رنگ '
                                'سے رنگو۔',
                                'ہوم ورک صفحہ: نہاتے وقت تمہیں سب سے زیادہ کیا کرنا پسند ہے، وہ بناؤ اور چند جملے لکھو۔'],
                   'giris': 'ربڑ کی بطخ کا دن ہر سال 13 جنوری کو منایا جاتا ہے۔ پیلی ربڑ کی بطخ نہانے کے وقت کو مزے دار بنانے والے سب سے '
                            'پسندیدہ کھلونوں میں سے ہے۔ اس دن تم اپنی بطخ کو رنگ سکتے ہو، اس کا نام رکھ سکتے ہو یا اپنا بطخ خاندان بنا سکتے '
                            'ہو۔',
                   'h1': 'ربڑ کی بطخ کے دن کی سرگرمیاں: نہانے، جھاگ، بطخ خاندان اور کھلونا کشتی کے مفت صفحے',
                   'ipucu': 'صفحوں پر کوئی لفظ یا ہندسہ نہیں ہے۔ نہانے کے پانی میں ایک ربڑ کی بطخ ڈالیں: وہ ڈوبتی کیوں نہیں؟ اندر کی ہوا '
                            'اسے تیراتی ہے۔ پھر بطخ کو دیکھ کر اسے بنانے کی کوشش کریں۔',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '13 جنوری 2027'},
            'zh': {'aciklama': '橡皮鸭日免费纸页：泡泡浴缸里的鸭子一家涂色页、海报模板、橡皮鸭、小船、肥皂、海绵和泡泡拼贴零件，以及画画写字作业纸。',
                   'ad': '橡皮鸭日（1月13日）',
                   'fikirler': ['拼贴：剪下小鸭、小船和泡泡；在蓝色卡纸上画出波浪水面，再把它们都贴在水面上。',
                                '海报：在横幅上写“橡皮鸭日”，在中间画一只你最搞笑的小鸭：戴帽子、戴眼镜或披斗篷。',
                                '涂色：把小鸭涂成黄色、橙色、粉色或蓝色；浴缸里的泡泡留白，边缘涂浅蓝色。',
                                '作业纸：画出你洗澡时最喜欢做的事，再写几句话。'],
                   'giris': '橡皮鸭日在每年的1月13日。黄色的橡皮鸭是最受喜爱的洗澡玩具之一，让洗澡时间变得很好玩。这一天你可以给小鸭涂色、给它起名字，或者设计一个自己的鸭子家庭。',
                   'h1': '橡皮鸭日活动：免费的洗澡、泡泡、鸭子一家和玩具小船纸页',
                   'ipucu': '纸页上没有文字和数字。把一只橡皮鸭放进洗澡水里：它为什么不会沉下去？是里面的空气让它浮起来。然后看着小鸭试着把它画下来。',
                   'slug': 'national-rubber-ducky-day',
                   'tarih_metni': '2027年1月13日'}},
  'slug': 'lastik-ordek-gunu',
  'tarih': '2027-01-13',
  'ulkeler': []},
 {'metin': {'ar': {'aciklama': 'أوراق مجانية ليوم السنجاب: صفحة تلوين لعائلة سناجب في حديقة مثلجة، وقالب ملصق، وقطع كولاج للسنجاب وثمرة '
                               'البلوط وكوز الصنوبر والجوز والورقة، وورقة واجب للرسم والكتابة.',
                   'ad': 'يوم السنجاب (21 يناير)',
                   'fikirler': ['كولاج: قص السناجب وثمار البلوط والأوراق، وارسم جذع شجرة على كرتونة بنية والصقها كلها على الأغصان.',
                                'ملصق: اكتب على الشريط «يوم السنجاب» وارسم في الوسط سنجابًا بذيل ضخم وأضف حوله ثمار البلوط.',
                                'تلوين: لوّن السناجب بالبرتقالي أو البني أو الرمادي، واترك الأرض المثلجة بيضاء ولوّن السماء بالأزرق الفاتح.',
                                'ورقة الواجب: ارسم المكان الذي يخبّئ فيه السنجاب طعامه للشتاء واكتب بضع جمل.'],
                   'giris': 'يُحتفل بيوم السنجاب كل عام في 21 يناير. تخبّئ السناجب البلوط والجوز في الخريف استعدادًا للشتاء، وذيلها الكثيف '
                            'يساعدها على التوازن. في هذا اليوم يمكنك أن تلوّن سنجابًا أو تختار له اسمًا أو تصمم غابتك الشتوية الخاصة.',
                   'h1': 'أنشطة يوم السنجاب: أوراق مجانية لحديقة الشتاء والبلوط وكوز الصنوبر وعائلة السناجب',
                   'ipucu': 'لا توجد كلمات أو أرقام في الأوراق. إذا رأيتم سنجابًا في الحديقة فانظروا إلى ذيله: يستخدمه للتوازن عندما يجري '
                            'ويقفز. ثم حاولوا رسم الذيل مثل علامة استفهام كبيرة.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 يناير 2027'},
            'bn': {'aciklama': 'কাঠবিড়ালি দিবসের বিনামূল্যের পাতা: বরফঢাকা পার্কে কাঠবিড়ালি পরিবারের রং করার পাতা, পোস্টারের ছাঁচ, '
                               'কাঠবিড়ালি, ওক ফল, পাইন কোন, আখরোট আর পাতার কোলাজ টুকরো আর আঁকা-লেখার বাড়ির কাজের পাতা।',
                   'ad': 'কাঠবিড়ালি দিবস (২১ জানুয়ারি)',
                   'fikirler': ['কোলাজ: কাঠবিড়ালি, ওক ফল আর পাতা কাটো; বাদামি কার্ডে গাছের গুঁড়ি এঁকে সবগুলো ডালে আটকাও।',
                                'পোস্টার: পট্টিতে “কাঠবিড়ালি দিবস” লেখো, মাঝে বিশাল লেজওয়ালা একটি কাঠবিড়ালি আঁকো আর চারপাশে ওক ফল দাও।',
                                'রং করা: কাঠবিড়ালিদের কমলা, বাদামি বা ধূসর রং করো; বরফের মাটি সাদা রেখে আকাশ হালকা নীল করো।',
                                'বাড়ির কাজের পাতা: কাঠবিড়ালি শীতের খাবার কোথায় লুকায় তা আঁকো আর কয়েকটি বাক্য লেখো।'],
                   'giris': 'কাঠবিড়ালি দিবস প্রতি বছর ২১ জানুয়ারি পালিত হয়। শীতের প্রস্তুতির জন্য কাঠবিড়ালিরা শরতে ওক ফল আর বাদাম '
                            'লুকিয়ে রাখে, আর তাদের ঝাঁকড়া লেজ ভারসাম্য রাখতে সাহায্য করে। এই দিনে তুমি একটি কাঠবিড়ালি রং করতে পারো, তার '
                            'নাম দিতে পারো বা নিজের শীতের বন আঁকতে পারো।',
                   'h1': 'কাঠবিড়ালি দিবসের কাজ: শীতের পার্ক, ওক ফল, পাইন কোন আর কাঠবিড়ালি পরিবারের বিনামূল্যের পাতা',
                   'ipucu': 'পাতাগুলোতে কোনো শব্দ বা সংখ্যা নেই। পার্কে কাঠবিড়ালি দেখলে তার লেজ দেখুন: দৌড়ানো আর লাফানোর সময় সে লেজ '
                            'দিয়ে ভারসাম্য রাখে। তারপর লেজটা একটা বড় প্রশ্নচিহ্নের মতো আঁকার চেষ্টা করুন।',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '২১ জানুয়ারি ২০২৭'},
            'en': {'aciklama': 'Free Squirrel Appreciation Day pages: a squirrel family coloring page in a snowy park, a poster template, '
                               'squirrel, acorn, pine cone, walnut and leaf collage pieces, and a draw-and-write homework page.',
                   'ad': 'Squirrel Appreciation Day (January 21)',
                   'fikirler': ['Collage: Cut out the squirrels, acorns and leaves; draw a tree trunk on brown card and glue them all onto '
                                'the branches.',
                                'Poster: Write “Squirrel Day” on the top banner, draw a squirrel with a huge tail in the middle and add '
                                'acorns around it.',
                                'Coloring: Make the squirrels orange, brown or gray; leave the snowy ground white and color the sky light '
                                'blue.',
                                'Homework page: Draw where a squirrel hides its food for winter and write a few sentences about it.'],
                   'giris': 'Squirrel Appreciation Day is celebrated every year on January 21. Squirrels hide acorns and nuts in autumn to '
                            'get ready for winter, and their fluffy tails help them balance. Today you can color a squirrel, give it a name '
                            'or design your own winter forest.',
                   'h1': 'Squirrel Appreciation Day activities: free winter park, acorn, pine cone and squirrel family pages',
                   'ipucu': 'The pages have no words or numbers. If you see a squirrel in the park, watch its tail: it uses it for balance '
                            'when it runs and jumps. Then try drawing the tail like a big question mark.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': 'January 21, 2027'},
            'es': {'aciklama': 'Hojas gratis para el Día de la Ardilla: dibujo para colorear de una familia de ardillas en un parque '
                               'nevado, plantilla de cartel, piezas de collage de ardilla, bellota, piña, nuez y hoja, y hoja de tarea para '
                               'dibujar y escribir.',
                   'ad': 'Día de la Ardilla (21 de enero)',
                   'fikirler': ['Collage: Recorta las ardillas, las bellotas y las hojas; dibuja un tronco en una cartulina marrón y '
                                'pégalas todas en las ramas.',
                                'Cartel: Escribe “Día de la Ardilla” en la cinta de arriba, dibuja en el centro una ardilla con una cola '
                                'enorme y añade bellotas alrededor.',
                                'Colorear: Pinta las ardillas de naranja, marrón o gris; deja blanco el suelo nevado y colorea el cielo de '
                                'azul claro.',
                                'Hoja de tarea: Dibuja dónde esconde una ardilla su comida para el invierno y escribe unas frases.'],
                   'giris': 'El Día de la Ardilla se celebra cada año el 21 de enero. Las ardillas esconden bellotas y nueces en otoño para '
                            'prepararse para el invierno, y su cola esponjosa las ayuda a mantener el equilibrio. Hoy puedes colorear una '
                            'ardilla, ponerle nombre o diseñar tu propio bosque de invierno.',
                   'h1': 'Actividades del Día de la Ardilla: hojas gratis de parque invernal, bellotas, piñas y familia de ardillas',
                   'ipucu': 'Las hojas no tienen palabras ni números. Si ves una ardilla en el parque, mira su cola: la usa para '
                            'equilibrarse cuando corre y salta. Luego intenta dibujar la cola como un gran signo de interrogación.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 de enero de 2027'},
            'fr': {'aciklama': 'Fiches gratuites pour la Journée de l’écureuil : coloriage d’une famille d’écureuils dans un parc enneigé, '
                               'modèle d’affiche, pièces de collage écureuil, gland, pomme de pin, noix et feuille, et fiche de devoir '
                               'dessin-écriture.',
                   'ad': 'Journée de l’écureuil (21 janvier)',
                   'fikirler': ['Collage : découpe les écureuils, les glands et les feuilles ; dessine un tronc sur un carton marron et '
                                'colle-les tous sur les branches.',
                                'Affiche : écris « Journée de l’écureuil » sur la bande du haut, dessine au milieu un écureuil avec une '
                                'énorme queue et ajoute des glands autour.',
                                'Coloriage : colorie les écureuils en orange, marron ou gris ; laisse le sol enneigé blanc et colorie le '
                                'ciel en bleu clair.',
                                'Fiche de devoir : dessine l’endroit où un écureuil cache sa nourriture pour l’hiver et écris quelques '
                                'phrases.'],
                   'giris': 'La Journée de l’écureuil est célébrée chaque année le 21 janvier. Les écureuils cachent des glands et des noix '
                            'en automne pour se préparer à l’hiver, et leur queue touffue les aide à garder l’équilibre. Aujourd’hui, tu '
                            'peux colorier un écureuil, lui donner un nom ou créer ta propre forêt d’hiver.',
                   'h1': 'Activités de la Journée de l’écureuil : fiches gratuites parc d’hiver, glands, pommes de pin et famille '
                         'd’écureuils',
                   'ipucu': 'Les fiches n’ont ni mots ni chiffres. Si vous voyez un écureuil au parc, regardez sa queue : elle l’aide à '
                            'garder l’équilibre quand il court et saute. Essayez ensuite de dessiner la queue comme un grand point '
                            'd’interrogation.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 janvier 2027'},
            'hi': {'aciklama': 'गिलहरी दिवस के मुफ़्त पन्ने: बर्फ़ीले पार्क में गिलहरी परिवार का रंग भरने का पन्ना, पोस्टर टेम्पलेट, '
                               'गिलहरी, बलूत, चीड़ शंकु, अखरोट और पत्ती के कोलाज टुकड़े और चित्र बनाने व लिखने का होमवर्क पन्ना।',
                   'ad': 'गिलहरी दिवस (21 जनवरी)',
                   'fikirler': ['कोलाज: गिलहरियाँ, बलूत और पत्तियाँ काटो; भूरे कार्ड पर पेड़ का तना बनाकर सबको डालियों पर चिपकाओ।',
                                'पोस्टर: पट्टी पर “गिलहरी दिवस” लिखो, बीच में बहुत बड़ी पूँछ वाली गिलहरी बनाओ और चारों ओर बलूत जोड़ो।',
                                'रंग भरना: गिलहरियों को नारंगी, भूरा या सलेटी रंगो; बर्फ़ीली ज़मीन सफ़ेद छोड़ो और आसमान हल्का नीला रंगो।',
                                'होमवर्क पन्ना: गिलहरी सर्दियों के लिए अपना खाना कहाँ छिपाती है, वह बनाओ और कुछ वाक्य लिखो।'],
                   'giris': 'गिलहरी दिवस हर साल 21 जनवरी को मनाया जाता है। गिलहरियाँ सर्दी की तैयारी के लिए पतझड़ में बलूत और मेवे छिपाती '
                            'हैं, और उनकी झबरी पूँछ संतुलन बनाने में मदद करती है। इस दिन तुम एक गिलहरी में रंग भर सकते हो, उसका नाम रख सकते '
                            'हो या अपना सर्दियों का जंगल बना सकते हो।',
                   'h1': 'गिलहरी दिवस गतिविधियाँ: सर्दियों का पार्क, बलूत, चीड़ शंकु और गिलहरी परिवार के मुफ़्त पन्ने',
                   'ipucu': 'पन्नों पर कोई शब्द या अंक नहीं है। पार्क में गिलहरी दिखे तो उसकी पूँछ देखिए: दौड़ते और कूदते समय वह उसी से '
                            'संतुलन बनाती है। फिर पूँछ को एक बड़े प्रश्नचिह्न की तरह बनाने की कोशिश कीजिए।',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 जनवरी 2027'},
            'pt': {'aciklama': 'Folhas grátis para o Dia do Esquilo: desenho para colorir de uma família de esquilos num parque com neve, '
                               'modelo de cartaz, peças de colagem de esquilo, bolota, pinha, noz e folha, e folha de tarefa para desenhar '
                               'e escrever.',
                   'ad': 'Dia do Esquilo (21 de janeiro)',
                   'fikirler': ['Colagem: recorte os esquilos, as bolotas e as folhas; desenhe um tronco num cartão marrom e cole tudo nos '
                                'galhos.',
                                'Cartaz: escreva “Dia do Esquilo” na faixa de cima, desenhe no meio um esquilo com uma cauda enorme e '
                                'coloque bolotas em volta.',
                                'Colorir: pinte os esquilos de laranja, marrom ou cinza; deixe o chão com neve branco e pinte o céu de '
                                'azul-claro.',
                                'Folha de tarefa: desenhe onde um esquilo esconde a comida para o inverno e escreva algumas frases.'],
                   'giris': 'O Dia do Esquilo é comemorado todos os anos em 21 de janeiro. Os esquilos escondem bolotas e nozes no outono '
                            'para se prepararem para o inverno, e a cauda fofa os ajuda a manter o equilíbrio. Hoje você pode colorir um '
                            'esquilo, dar um nome a ele ou criar a sua própria floresta de inverno.',
                   'h1': 'Atividades do Dia do Esquilo: folhas grátis de parque de inverno, bolotas, pinhas e família de esquilos',
                   'ipucu': 'As folhas não têm palavras nem números. Se vir um esquilo no parque, olhe para a cauda: ele a usa para se '
                            'equilibrar quando corre e pula. Depois tente desenhar a cauda como um grande ponto de interrogação.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 de janeiro de 2027'},
            'ru': {'aciklama': 'Бесплатные листы ко Дню белки: раскраска с семьёй белок в заснеженном парке, шаблон плаката, детали для '
                               'коллажа — белки, жёлуди, шишка, орех и листья — и лист для рисования и письма.',
                   'ad': 'День белки (21 января)',
                   'fikirler': ['Коллаж: вырежи белок, жёлуди и листья; нарисуй ствол дерева на коричневом картоне и наклей всё на ветки.',
                                'Плакат: напиши на ленте «День белки», а в середине нарисуй белку с огромным хвостом и добавь вокруг '
                                'жёлуди.',
                                'Раскраска: сделай белок рыжими, коричневыми или серыми; снег оставь белым, а небо раскрась светло-голубым.',
                                'Лист для заданий: нарисуй, где белка прячет еду на зиму, и напиши пару предложений.'],
                   'giris': 'День белки отмечают каждый год 21 января. Осенью белки прячут жёлуди и орехи, чтобы подготовиться к зиме, а '
                            'пушистый хвост помогает им держать равновесие. В этот день можно раскрасить белку, придумать ей имя или '
                            'нарисовать свой зимний лес.',
                   'h1': 'День белки: бесплатные листы с зимним парком, желудями, шишками и семьёй белок',
                   'ipucu': 'На листах нет слов и цифр. Если увидите белку в парке, посмотрите на её хвост: он помогает ей держать '
                            'равновесие, когда она бегает и прыгает. Потом попробуйте нарисовать хвост как большой вопросительный знак.',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 января 2027'},
            'tr': {'aciklama': 'Sincap Günü için ücretsiz kâğıtlar: karlı parkta sincap ailesi boyama sayfası, afiş şablonu, sincap, meşe '
                               'palamudu, kozalak, ceviz ve yaprak kolaj parçaları ve çiz-yaz ödev kâğıdı.',
                   'ad': 'Sincap Günü (21 Ocak)',
                   'fikirler': ['Kolaj: Sincapları, palamutları ve yaprakları kesin; kahverengi bir kartona ağaç gövdesi çizip hepsini '
                                'dallara yapıştırın.',
                                'Afiş: Üst şeride “Sincap Günü” yazın, ortaya kocaman kuyruklu bir sincap çizin ve çevresine palamutlar '
                                'ekleyin.',
                                'Boyama: Sincapları turuncu, kahverengi ya da gri yapın; karlı zemini beyaz bırakıp gökyüzünü açık maviyle '
                                'boyayın.',
                                'Ödev kâğıdı: Bir sincabın kış için nereye yiyecek sakladığını çizin ve birkaç cümleyle anlatın.'],
                   'giris': 'Sincap Günü her yıl 21 Ocak’ta kutlanır. Sincaplar kışa hazırlanmak için sonbaharda palamut ve ceviz saklar, '
                            'kabarık kuyruklarıyla dengede durur. Bu gün bir sincap boyayabilir, ona bir isim verebilir ya da kendi kış '
                            'ormanınızı tasarlayabilirsiniz.',
                   'h1': 'Sincap Günü etkinlikleri: kış parkı, meşe palamudu, kozalak ve sincap ailesi kâğıtları (ücretsiz)',
                   'ipucu': 'Kâğıtlarda yazı ve rakam yok. Parkta bir sincap görürseniz kuyruğuna bakın: koşarken ve zıplarken dengesini '
                            'onunla sağlar. Sonra kuyruğu büyük bir soru işareti gibi çizmeyi deneyin.',
                   'slug': 'sincap-gunu',
                   'tarih_metni': '21 Ocak 2027'},
            'ur': {'aciklama': 'گلہری کے دن کے مفت صفحے: برفیلے پارک میں گلہری خاندان کا رنگ بھرنے کا صفحہ، پوسٹر کا سانچہ، گلہری، بلوط، '
                               'صنوبر کے کون، اخروٹ اور پتے کے کولاج ٹکڑے اور ڈرائنگ اور لکھنے کا ہوم ورک صفحہ۔',
                   'ad': 'گلہری کا دن (21 جنوری)',
                   'fikirler': ['کولاج: گلہریاں، بلوط اور پتے کاٹو؛ بھورے کارڈ پر درخت کا تنا بنا کر سب کو شاخوں پر چپکاؤ۔',
                                'پوسٹر: پٹی پر “گلہری کا دن” لکھو، بیچ میں بہت بڑی دم والی گلہری بناؤ اور چاروں طرف بلوط لگاؤ۔',
                                'رنگ بھرنا: گلہریوں کو نارنجی، بھورا یا سرمئی رنگو؛ برفیلی زمین سفید چھوڑو اور آسمان ہلکا نیلا رنگو۔',
                                'ہوم ورک صفحہ: گلہری سردیوں کے لیے اپنا کھانا کہاں چھپاتی ہے، وہ بناؤ اور چند جملے لکھو۔'],
                   'giris': 'گلہری کا دن ہر سال 21 جنوری کو منایا جاتا ہے۔ گلہریاں سردیوں کی تیاری کے لیے خزاں میں بلوط اور میوے چھپاتی '
                            'ہیں، اور ان کی گھنی دم توازن رکھنے میں مدد کرتی ہے۔ اس دن تم ایک گلہری میں رنگ بھر سکتے ہو، اس کا نام رکھ سکتے '
                            'ہو یا اپنا سردیوں کا جنگل بنا سکتے ہو۔',
                   'h1': 'گلہری کے دن کی سرگرمیاں: سردیوں کے پارک، بلوط، صنوبر کے کون اور گلہری خاندان کے مفت صفحے',
                   'ipucu': 'صفحوں پر کوئی لفظ یا ہندسہ نہیں ہے۔ پارک میں گلہری نظر آئے تو اس کی دم دیکھیں: دوڑتے اور کودتے وقت وہ اسی سے '
                            'توازن رکھتی ہے۔ پھر دم کو ایک بڑے سوالیہ نشان کی طرح بنانے کی کوشش کریں۔',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '21 جنوری 2027'},
            'zh': {'aciklama': '松鼠节免费纸页：雪地公园里的松鼠一家涂色页、海报模板、松鼠、橡果、松果、核桃和树叶拼贴零件，以及画画写字作业纸。',
                   'ad': '松鼠节（1月21日）',
                   'fikirler': ['拼贴：剪下松鼠、橡果和树叶；在棕色卡纸上画一根树干，再把它们都贴在树枝上。',
                                '海报：在横幅上写“松鼠节”，在中间画一只尾巴特别大的松鼠，再在周围加上橡果。',
                                '涂色：把松鼠涂成橙色、棕色或灰色；雪地留白，天空涂浅蓝色。',
                                '作业纸：画出松鼠把过冬的食物藏在哪里，再写几句话。'],
                   'giris': '松鼠节在每年的1月21日。松鼠在秋天藏起橡果和坚果，为过冬做准备，蓬松的大尾巴帮助它们保持平衡。这一天你可以给松鼠涂色、给它起名字，或者设计一片自己的冬日森林。',
                   'h1': '松鼠节活动：免费的冬日公园、橡果、松果和松鼠一家纸页',
                   'ipucu': '纸页上没有文字和数字。如果在公园里看到松鼠，看看它的尾巴：奔跑和跳跃时它靠尾巴保持平衡。然后试着把尾巴画成一个大问号的样子。',
                   'slug': 'squirrel-appreciation-day',
                   'tarih_metni': '2027年1月21日'}},
  'slug': 'sincap-gunu',
  'tarih': '2027-01-21',
  'ulkeler': []},
]

# Eski günlere ödev kâğıdı fikri (4. kâğıt)
_ODEV_FIKRI = {
    'tr': 'Ödev kâğıdı: Üstteki çerçeveye günün resmini çizin, alt çizgilere bu günü birkaç cümleyle anlatın.',
    'en': 'Homework page: Draw the day in the frame and write a few sentences about it on the lines.',
    'es': 'Hoja de tarea: Dibuja el día en el marco y escribe unas frases sobre él en las líneas.',
    'hi': 'होमवर्क पन्ना: फ़्रेम में इस दिन का चित्र बनाओ और लाइनों पर इसके बारे में कुछ वाक्य लिखो।',
    'ur': 'ہوم ورک صفحہ: فریم میں اس دن کی تصویر بنائیں اور لکیروں پر اس کے بارے میں چند جملے لکھیں۔',
    'zh': '作业纸：在框里画出这个节日，在线上写几句关于它的话。',
    'fr': 'Fiche de devoir : dessine ce jour dans le cadre et écris quelques phrases sur les lignes.',
    'pt': 'Folha de tarefa: desenhe esta data no quadro e escreva algumas frases sobre ela nas linhas.',
    'ru': 'Лист для задания: нарисуй этот праздник в рамке и напиши о нём несколько предложений на строчках.',
    'bn': 'হোমওয়ার্ক পাতা: ফ্রেমে এই দিনের ছবি আঁকো আর লাইনে এ নিয়ে কয়েকটি বাক্য লেখো।',
    'ar': 'ورقة الواجب: ارسم هذه المناسبة في الإطار واكتب عنها بضع جمل على السطور.',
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
