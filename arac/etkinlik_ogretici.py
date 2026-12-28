"""Etkinlik sayfalarına öğretici bilgi: hangi beceriyi çalıştırır, ne kadar sürer,
nasıl kolaylaştırılır ve zorlaştırılır. Aynı bilgi LearningResource yapılandırılmış
verisi olarak da sayfaya girer (yaş aralığı, beceriler, süre).

Gruplar kâğıdı çizen işleve göre seçilir (oge[3][0]): boyama, mandala, noktalar,
sayili, labirent, simetri, adim_adim. Metinler 11 dilde; eksik dil QA hatasıdır.
"""
import html
import ortak  # noqa: E402
import re

DILLER = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']

UI = {
    'h2': {'tr': 'Bu sayfa neyi geliştirir?', 'en': 'What this page helps with', 'es': 'Qué trabaja esta página',
           'fr': 'Ce que cette page fait travailler', 'pt': 'O que esta página desenvolve',
           'ru': 'Что развивает эта страница', 'zh': '这页练习能培养什么', 'hi': 'यह पेज क्या सिखाता है',
           'bn': 'এই পাতা কী শেখায়', 'ar': 'ماذا تنمّي هذه الصفحة؟', 'ur': 'یہ صفحہ کیا سکھاتا ہے'},
    'beceri': {'tr': 'Beceriler:', 'en': 'Skills:', 'es': 'Habilidades:', 'fr': 'Compétences :', 'pt': 'Habilidades:',
               'ru': 'Навыки:', 'zh': '能力：', 'hi': 'कौशल:', 'bn': 'দক্ষতা:', 'ar': 'المهارات:', 'ur': 'مہارتیں:'},
    'sure': {'tr': 'Süre: yaklaşık {a}–{b} dakika', 'en': 'Time: about {a}–{b} minutes',
             'es': 'Tiempo: unos {a}–{b} minutos', 'fr': 'Durée : environ {a} à {b} minutes',
             'pt': 'Tempo: cerca de {a} a {b} minutos', 'ru': 'Время: примерно {a}–{b} минут',
             'zh': '用时：约{a}–{b}分钟', 'hi': 'समय: लगभग {a}–{b} मिनट', 'bn': 'সময়: প্রায় {a}–{b} মিনিট',
             'ar': 'المدة: نحو {a}–{b} دقيقة', 'ur': 'وقت: تقریباً {a}–{b} منٹ'},
    'kolay': {'tr': 'Daha kolay için:', 'en': 'To make it easier:', 'es': 'Para hacerlo más fácil:',
              'fr': 'Pour simplifier :', 'pt': 'Para facilitar:', 'ru': 'Чтобы было проще:', 'zh': '降低难度：',
              'hi': 'आसान बनाने के लिए:', 'bn': 'সহজ করতে:', 'ar': 'لتسهيلها:', 'ur': 'آسان بنانے کے لیے:'},
    'zor': {'tr': 'Daha zor için:', 'en': 'To make it harder:', 'es': 'Para hacerlo más difícil:',
            'fr': 'Pour corser :', 'pt': 'Para dificultar:', 'ru': 'Чтобы было сложнее:', 'zh': '提高难度：',
            'hi': 'कठिन बनाने के लिए:', 'bn': 'কঠিন করতে:', 'ar': 'لجعلها أصعب:', 'ur': 'مشکل بنانے کے لیے:'},
}

BECERI = {
    'ince_motor': ['İnce motor becerileri', 'Fine motor skills', 'Motricidad fina', 'Motricité fine',
                   'Coordenação motora fina', 'Мелкая моторика', '精细动作', 'सूक्ष्म गतिक कौशल',
                   'সূক্ষ্ম পেশি দক্ষতা', 'المهارات الحركية الدقيقة', 'باریک حرکی مہارتیں'],
    'renk': ['Renk tanıma', 'Color recognition', 'Reconocimiento de colores', 'Reconnaissance des couleurs',
             'Reconhecimento de cores', 'Различение цветов', '认识颜色', 'रंगों की पहचान', 'রং চেনা',
             'التعرّف على الألوان', 'رنگوں کی پہچان'],
    'el_goz': ['El-göz koordinasyonu', 'Hand-eye coordination', 'Coordinación ojo-mano', 'Coordination œil-main',
               'Coordenação olho-mão', 'Зрительно-моторная координация', '手眼协调', 'हाथ-आँख समन्वय',
               'হাত ও চোখের সমন্বয়', 'التآزر بين اليد والعين', 'ہاتھ اور آنکھ کا تال میل'],
    'dikkat': ['Dikkat ve odaklanma', 'Focus and attention', 'Atención y concentración', 'Attention et concentration',
               'Atenção e concentração', 'Внимание и сосредоточенность', '专注力', 'ध्यान और एकाग्रता',
               'মনোযোগ ও একাগ্রতা', 'الانتباه والتركيز', 'توجہ اور یکسوئی'],
    'sayi': ['Sayıları tanıma', 'Number recognition', 'Reconocimiento de números', 'Reconnaissance des nombres',
             'Reconhecimento de números', 'Узнавание чисел', '认识数字', 'संख्याओं की पहचान', 'সংখ্যা চেনা',
             'التعرّف على الأرقام', 'گنتی کی پہچان'],
    'sira': ['Sırayla sayma', 'Counting in order', 'Contar en orden', "Compter dans l'ordre", 'Contar em ordem',
             'Счёт по порядку', '按顺序数数', 'क्रम से गिनती', 'ক্রম অনুযায়ী গণনা', 'العدّ بالترتيب',
             'ترتیب سے گنتی'],
    'problem': ['Problem çözme', 'Problem solving', 'Resolución de problemas', 'Résolution de problèmes',
                'Resolução de problemas', 'Решение задач', '解决问题', 'समस्या सुलझाना', 'সমস্যা সমাধান',
                'حل المشكلات', 'مسئلہ حل کرنا'],
    'uzam': ['Uzamsal düşünme', 'Spatial thinking', 'Pensamiento espacial', "Repérage dans l'espace",
             'Pensamento espacial', 'Пространственное мышление', '空间思维', 'स्थानिक सोच', 'স্থানিক চিন্তা',
             'التفكير المكاني', 'مکانی سوچ'],
    'simetri': ['Simetri algısı', 'Understanding symmetry', 'Comprensión de la simetría',
                'Compréhension de la symétrie', 'Noção de simetria', 'Понимание симметрии', '理解对称',
                'समरूपता की समझ', 'প্রতিসাম্য বোঝা', 'فهم التماثل', 'تشاکل کی سمجھ'],
    'gozlem': ['Gözlem ve kopyalama', 'Observing and copying', 'Observar y copiar', 'Observer et reproduire',
               'Observar e copiar', 'Наблюдение и срисовывание', '观察与临摹', 'देखकर बनाना', 'দেখে আঁকা',
               'الملاحظة والنسخ', 'دیکھ کر بنانا'],
    'sekil': ['Şekilleri tanıma', 'Shape recognition', 'Reconocimiento de formas', 'Reconnaissance des formes',
              'Reconhecimento de formas', 'Узнавание фигур', '认识形状', 'आकृतियों की पहचान', 'আকার চেনা',
              'التعرّف على الأشكال', 'شکلوں کی پہچان'],
    'desen': ['Desen ve tekrar', 'Patterns and repetition', 'Patrones y repetición', 'Motifs et répétition',
              'Padrões e repetição', 'Узоры и повторение', '图案与重复', 'पैटर्न और दोहराव', 'নকশা ও পুনরাবৃত্তি',
              'الأنماط والتكرار', 'نمونے اور تکرار'],
    'hayal': ['Hayal gücü', 'Imagination', 'Imaginación', 'Imagination', 'Imaginação', 'Воображение', '想象力',
              'कल्पनाशक्ति', 'কল্পনাশক্তি', 'الخيال', 'تخیل'],
}

# (beceriler, süre dk (en az, en çok), kolaylaştır [11 dil], zorlaştır [11 dil])
GRUP = {
    'boyama': (['ince_motor', 'renk', 'el_goz', 'hayal'], (10, 20), [
        'Küçükler için kalın keçeli kalem verin; çizgi dışına taşmak sorun değil.',
        'Give little ones thick markers; going over the lines is fine.',
        'Da a los más pequeños rotuladores gruesos; salirse de las líneas no es un problema.',
        "Donnez de gros feutres aux plus petits ; dépasser des traits n'est pas grave.",
        'Dê canetinhas grossas aos menores; sair da linha não é problema.',
        'Дайте малышам толстые фломастеры; выйти за контур — не страшно.',
        '给小一点的孩子用粗水彩笔；涂出线外没关系。',
        'छोटे बच्चों को मोटे स्केच पेन दें; रेखा से बाहर रंग जाना कोई बात नहीं।',
        'ছোটদের মোটা মার্কার দিন; দাগের বাইরে রং গেলে সমস্যা নেই।',
        'أعطِ الصغار أقلامًا عريضة؛ لا بأس بالخروج عن الخطوط.',
        'چھوٹے بچوں کو موٹے مارکر دیں؛ لکیر سے باہر رنگ جانا کوئی مسئلہ نہیں۔',
    ], [
        'Gölge ve desen eklemesini, arka plana kendi resmini çizmesini isteyin.',
        'Ask them to add shading and patterns, and to draw their own background.',
        'Pídeles que añadan sombras y patrones, y que dibujen su propio fondo.',
        "Demandez-leur d'ajouter des ombres et des motifs, puis de dessiner leur propre décor.",
        'Peça para acrescentar sombras e padrões e desenhar o próprio cenário.',
        'Предложите добавить тени и узоры и нарисовать свой фон.',
        '让孩子加上阴影和花纹，再画出自己的背景。',
        'उनसे छाया और पैटर्न जोड़ने और अपनी पृष्ठभूमि बनाने को कहें।',
        'ছায়া ও নকশা যোগ করতে এবং নিজের পটভূমি আঁকতে বলুন।',
        'اطلب منهم إضافة ظلال وزخارف، ورسم خلفية من خيالهم.',
        'ان سے سایہ اور نمونے بنانے اور اپنا پس منظر بنانے کو کہیں۔',
    ]),
    'mandala': (['desen', 'ince_motor', 'dikkat', 'renk'], (20, 40), [
        'Halka halka ilerleyin; her halkaya tek renk yeter.',
        'Work ring by ring; one color per ring is enough.',
        'Avanzad anillo por anillo; basta un color por anillo.',
        'Avancez anneau par anneau ; une couleur par anneau suffit.',
        'Avancem anel por anel; uma cor por anel já basta.',
        'Двигайтесь кольцо за кольцом; одного цвета на кольцо достаточно.',
        '一圈一圈地涂，每圈用一种颜色就够了。',
        'एक-एक घेरा करके आगे बढ़ें; हर घेरे में एक रंग काफ़ी है।',
        'একটি একটি বৃত্ত ধরে এগোন; প্রতিটি বৃত্তে একটি রং-ই যথেষ্ট।',
        'تقدّموا حلقةً حلقة؛ يكفي لون واحد لكل حلقة.',
        'ایک ایک دائرہ کر کے آگے بڑھیں؛ ہر دائرے میں ایک رنگ کافی ہے۔',
    ], [
        'Aynı şekilleri aynı renge boyayarak bir renk düzeni kurmasını isteyin.',
        'Ask them to build a color pattern by giving matching shapes the same color.',
        'Pídeles que creen un patrón de colores pintando del mismo color las formas iguales.',
        'Demandez-leur de créer un motif en donnant la même couleur aux formes identiques.',
        'Peça para criar um padrão pintando formas iguais com a mesma cor.',
        'Предложите составить цветовой узор: одинаковые фигуры — одним цветом.',
        '让孩子把相同的形状涂成同一种颜色，组成配色图案。',
        'एक जैसी आकृतियों को एक ही रंग देकर रंगों का पैटर्न बनाने को कहें।',
        'একই আকারগুলোকে একই রঙে রাঙিয়ে রঙের নকশা তৈরি করতে বলুন।',
        'اطلب منهم تكوين نمط لوني بتلوين الأشكال المتشابهة باللون نفسه.',
        'ایک جیسی شکلوں کو ایک ہی رنگ دے کر رنگوں کا نمونہ بنانے کو کہیں۔',
    ]),
    'noktalar': (['sayi', 'sira', 'el_goz', 'sekil'], (10, 15), [
        'Sayıları birlikte yüksek sesle okuyun; ilk birkaç çizgiyi birlikte çizin.',
        'Read the numbers aloud together and draw the first few lines with them.',
        'Leed los números en voz alta y trazad juntos las primeras líneas.',
        'Lisez les nombres à voix haute ensemble et tracez les premiers traits avec eux.',
        'Leiam os números em voz alta e façam juntos as primeiras linhas.',
        'Читайте числа вслух вместе и проведите первые линии вместе с ребёнком.',
        '一起大声读出数字，前几条线和孩子一起连。',
        'संख्याएँ साथ में ज़ोर से पढ़ें और पहली कुछ रेखाएँ साथ मिलकर बनाएँ।',
        'একসঙ্গে জোরে সংখ্যাগুলো পড়ুন এবং প্রথম কয়েকটি রেখা একসঙ্গে টানুন।',
        'اقرؤوا الأرقام معًا بصوت عالٍ وارسموا الخطوط الأولى معًا.',
        'مل کر اونچی آواز میں نمبر پڑھیں اور پہلی چند لکیریں ساتھ کھینچیں۔',
    ], [
        'Bitirmeden önce resmin ne olduğunu tahmin etmesini, sonra boyamasını isteyin.',
        'Ask them to guess the picture before finishing, then color it in.',
        'Pídeles que adivinen el dibujo antes de terminar y luego que lo coloreen.',
        'Demandez-leur de deviner le dessin avant la fin, puis de le colorier.',
        'Peça para adivinhar o desenho antes de terminar e depois colorir.',
        'Попросите угадать рисунок до конца, а потом раскрасить его.',
        '让孩子在连完之前先猜猜是什么图，再涂上颜色。',
        'पूरा करने से पहले चित्र का अनुमान लगाने और फिर रंग भरने को कहें।',
        'শেষ করার আগে ছবিটি কী তা অনুমান করতে, তারপর রং করতে বলুন।',
        'اطلب منهم تخمين الصورة قبل الانتهاء، ثم تلوينها.',
        'مکمل کرنے سے پہلے تصویر کا اندازہ لگانے اور پھر رنگ بھرنے کو کہیں۔',
    ]),
    'sayili': (['sayi', 'renk', 'dikkat', 'ince_motor'], (15, 30), [
        "Bir seferde tek sayıyı boyayın: önce bütün 1'ler, sonra 2'ler.",
        'Color one number at a time: all the 1s first, then the 2s.',
        'Colorea un número cada vez: primero todos los 1, luego los 2.',
        "Coloriez un nombre à la fois : d'abord tous les 1, puis les 2.",
        'Pinte um número de cada vez: primeiro todos os 1, depois os 2.',
        'Раскрашивайте по одному числу: сначала все 1, потом все 2.',
        '一次只涂一个数字：先涂所有的1，再涂2。',
        'एक बार में एक संख्या रंगें: पहले सारे 1, फिर 2।',
        'একবারে একটি সংখ্যা রং করুন: আগে সব 1, তারপর 2।',
        'لوّنوا رقمًا واحدًا في كل مرة: كل خانات الرقم 1 أولًا، ثم 2.',
        'ایک وقت میں ایک نمبر رنگیں: پہلے سارے 1، پھر 2۔',
    ], [
        'Renk kutusunu kapatın; hangi sayının hangi renk olduğunu aklında tutsun.',
        'Cover the color key and let them remember which color goes with each number.',
        'Tapa la clave de colores y que recuerden qué color va con cada número.',
        "Cachez la légende des couleurs : l'enfant doit se souvenir de la couleur de chaque nombre.",
        'Cubra a legenda de cores e deixe a criança lembrar a cor de cada número.',
        'Закройте подсказку с цветами — пусть ребёнок запомнит цвет каждого числа.',
        '把颜色提示遮住，让孩子记住每个数字对应的颜色。',
        'रंगों की सूची ढक दें; बच्चा याद रखे कि किस संख्या का कौन-सा रंग है।',
        'রঙের তালিকা ঢেকে দিন; কোন সংখ্যার কোন রং তা শিশু মনে রাখুক।',
        'غطِّ دليل الألوان ليتذكّر الطفل لون كل رقم.',
        'رنگوں کی فہرست ڈھانپ دیں؛ بچہ یاد رکھے کہ کس نمبر کا کون سا رنگ ہے۔',
    ]),
    'labirent': (['problem', 'uzam', 'dikkat', 'el_goz'], (5, 15), [
        'Önce parmağıyla yolu bulsun, sonra kalemle çizsin.',
        'Let them find the path with a finger first, then with a pencil.',
        'Que busquen primero el camino con el dedo y luego con el lápiz.',
        'Laissez-les trouver le chemin avec le doigt, puis avec le crayon.',
        'Deixe a criança achar o caminho com o dedo e depois com o lápis.',
        'Пусть ребёнок сначала найдёт путь пальцем, а потом карандашом.',
        '先让孩子用手指找路，再用铅笔画。',
        'पहले उँगली से रास्ता खोजने दें, फिर पेंसिल से।',
        'আগে আঙুল দিয়ে পথ খুঁজতে দিন, তারপর পেনসিল দিয়ে।',
        'دع الطفل يجد الطريق بإصبعه أولًا، ثم بالقلم.',
        'پہلے انگلی سے راستہ ڈھونڈنے دیں، پھر پنسل سے۔',
    ], [
        'Kalemi kaldırmadan ve duvara değmeden çizmesini isteyin; süre tutun.',
        'Ask them to draw without lifting the pencil or touching a wall, and time it.',
        'Pídeles que lo tracen sin levantar el lápiz ni tocar las paredes, y cronometradlo.',
        'Demandez-leur de tracer sans lever le crayon ni toucher un mur, et chronométrez.',
        'Peça para traçar sem levantar o lápis nem tocar nas paredes, e marque o tempo.',
        'Предложите пройти, не отрывая карандаш и не касаясь стенок, и засеките время.',
        '让孩子不抬笔、不碰墙地走完，并计时。',
        'पेंसिल उठाए बिना और दीवार छुए बिना रास्ता बनाने को कहें, और समय नापें।',
        'পেনসিল না তুলে ও দেয়াল না ছুঁয়ে পথ আঁকতে বলুন, আর সময় মাপুন।',
        'اطلب منه رسم الطريق دون رفع القلم أو لمس الجدران، واحسب الوقت.',
        'پنسل اٹھائے اور دیوار چھوئے بغیر راستہ بنانے کو کہیں، اور وقت نوٹ کریں۔',
    ]),
    'simetri': (['simetri', 'gozlem', 'uzam', 'ince_motor'], (10, 20), [
        'Orta çizgiye küçük bir ayna koyun; çocuk eksik yarıyı aynada görsün.',
        'Put a small mirror on the middle line so they can see the missing half.',
        'Pon un espejo pequeño sobre la línea central para que vean la mitad que falta.',
        'Posez un petit miroir sur la ligne du milieu pour voir la moitié manquante.',
        'Coloque um espelhinho na linha do meio para ver a metade que falta.',
        'Поставьте маленькое зеркало на среднюю линию, чтобы увидеть недостающую половину.',
        '在中线上放一面小镜子，让孩子看到缺少的另一半。',
        'बीच की रेखा पर एक छोटा शीशा रखें ताकि बच्चा अधूरा आधा हिस्सा देख सके।',
        'মাঝের রেখায় একটি ছোট আয়না রাখুন, যাতে শিশু বাকি অর্ধেকটি দেখতে পায়।',
        'ضع مرآة صغيرة على الخط الأوسط ليرى الطفل النصف الناقص.',
        'درمیانی لکیر پر ایک چھوٹا آئینہ رکھیں تاکہ بچہ ادھورا آدھا حصہ دیکھ سکے۔',
    ], [
        'Kareleri sayarak çizmesini, sonra iki yarıyı aynı renklere boyamasını isteyin.',
        'Ask them to count squares as they draw, then color both halves to match.',
        'Pídeles que cuenten cuadros al dibujar y que coloreen ambas mitades igual.',
        'Demandez-leur de compter les carreaux en dessinant, puis de colorier les deux moitiés pareil.',
        'Peça para contar os quadradinhos ao desenhar e pintar as duas metades iguais.',
        'Попросите считать клетки при рисовании и раскрасить обе половины одинаково.',
        '让孩子边画边数格子，再把两边涂成一样的颜色。',
        'बनाते समय खाने गिनने और दोनों हिस्सों को एक जैसे रंगने को कहें।',
        'আঁকার সময় ঘর গুনতে এবং দুই অর্ধেক একই রঙে রাঙাতে বলুন।',
        'اطلب منه عدّ المربعات أثناء الرسم، ثم تلوين النصفين بالألوان نفسها.',
        'بناتے وقت خانے گننے اور دونوں حصوں کو ایک جیسا رنگنے کو کہیں۔',
    ]),
    'adim_adim': (['gozlem', 'sekil', 'ince_motor', 'hayal'], (10, 20), [
        'Her adımı önce parmakla havada çizin, sonra kâğıda geçin.',
        'Trace each step in the air with a finger before drawing it on paper.',
        'Trazad cada paso en el aire con el dedo antes de dibujarlo en el papel.',
        "Tracez chaque étape en l'air avec le doigt avant de la dessiner sur le papier.",
        'Façam cada passo no ar com o dedo antes de desenhar no papel.',
        'Сначала проведите каждый шаг пальцем в воздухе, потом рисуйте на бумаге.',
        '每一步先用手指在空中画一遍，再画到纸上。',
        'हर चरण पहले उँगली से हवा में बनाएँ, फिर काग़ज़ पर।',
        'প্রতিটি ধাপ আগে আঙুল দিয়ে বাতাসে আঁকুন, তারপর কাগজে।',
        'ارسموا كل خطوة في الهواء بالإصبع قبل رسمها على الورق.',
        'ہر قدم پہلے انگلی سے ہوا میں بنائیں، پھر کاغذ پر۔',
    ], [
        'Son resmi farklı bir duruşta ya da kendi kurduğu bir sahnede çizmesini isteyin.',
        'Ask them to draw the final picture in a new pose or inside their own scene.',
        'Pídeles que dibujen el resultado final en otra postura o dentro de su propia escena.',
        'Demandez-leur de dessiner le résultat dans une autre pose ou dans leur propre décor.',
        'Peça para desenhar o resultado em outra pose ou num cenário próprio.',
        'Предложите нарисовать итог в другой позе или в своей собственной сцене.',
        '让孩子换一个姿势，或在自己设计的场景里画出最后的图。',
        'आख़िरी चित्र को किसी नई मुद्रा में या अपने दृश्य में बनाने को कहें।',
        'শেষ ছবিটি নতুন ভঙ্গিতে বা নিজের দৃশ্যের ভেতরে আঁকতে বলুন।',
        'اطلب منه رسم الصورة النهائية بوضعية جديدة أو داخل مشهد من خياله.',
        'آخری تصویر کو نئے انداز میں یا اپنے منظر کے اندر بنانے کو کہیں۔',
    ]),
}


AYRAC = {'zh': '、', 'ar': '، ', 'ur': '، '}


def grup(oge) -> str:
    islev = oge[3][0]
    if islev.startswith('noktalar'):
        return 'noktalar'
    if islev.startswith('sayili'):
        return 'sayili'
    return islev


def _i(dil):
    return DILLER.index(dil)


KUCUK = {'tr', 'en', 'es', 'fr', 'pt', 'ru'}  # listede ilkinden sonrakiler küçük harfle


def beceriler(dil, oge):
    l = [BECERI[b][_i(dil)] for b in GRUP[grup(oge)][0]]
    if dil in KUCUK:
        l = l[:1] + [x[0].lower() + x[1:] for x in l[1:]]
    return l


def yas_araligi(yas):
    """'3–8 yaş' / '3–8 years' → '3-8'"""
    m = re.search(r'(\d+)\s*[–-]\s*(\d+)', yas)
    return f'{m.group(1)}-{m.group(2)}' if m else None


def html_blok(dil, oge) -> str:
    e = html.escape
    _, (a, b), kolay, zor = GRUP[grup(oge)]
    i = _i(dil)
    return (f'<div class="veli ogretici">\n<h2>{e(UI["h2"][dil])}</h2>\n'
            f'<p><b>{e(UI["beceri"][dil])}</b> {AYRAC.get(dil, ", ").join(e(x) for x in beceriler(dil, oge))}</p>\n'
            f'<p>{e(UI["sure"][dil].format(a=a, b=b))}</p>\n'
            f'<p><b>{e(UI["kolay"][dil])}</b> {e(kolay[i])}</p>\n'
            f'<p><b>{e(UI["zor"][dil])}</b> {e(zor[i])}</p>\n</div>')


def ld(dil, oge, ad, adres, resim, yas, dil_kodu) -> dict:
    _, (a, b), _, _ = GRUP[grup(oge)]
    j = {'@context': 'https://schema.org', '@type': 'LearningResource', 'name': ad, 'url': adres, 'image': resim,
         'inLanguage': dil_kodu, 'learningResourceType': 'worksheet', 'isAccessibleForFree': True,
         'teaches': beceriler(dil, oge), 'timeRequired': f'PT{b}M',
         'audience': {'@type': 'EducationalAudience', 'educationalRole': 'student'},
         'provider': {'@type': 'Organization', 'name': ortak.marka(dil), 'url': 'https://ressamim.com/'}}
    ya = yas_araligi(yas)
    if ya:
        j['typicalAgeRange'] = ya
    return j


def eksikler() -> list[str]:
    """QA: her metin 11 dilde var mı?"""
    hata = []
    for ad, d in UI.items():
        hata += [f'öğretici UI {ad}: {x} yok' for x in DILLER if not d.get(x)]
    for ad, l in BECERI.items():
        if len(l) != len(DILLER) or not all(l):
            hata.append(f'öğretici beceri {ad}: 11 dil değil')
    for ad, (bec, _, k, z) in GRUP.items():
        if len(k) != len(DILLER) or len(z) != len(DILLER) or not all(k + z):
            hata.append(f'öğretici grup {ad}: 11 dil değil')
        hata += [f'öğretici grup {ad}: beceri {b} yok' for b in bec if b not in BECERI]
    return hata
