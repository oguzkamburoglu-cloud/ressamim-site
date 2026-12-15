"""Yeni boyama türleri (15 Aralık 2026): uzay, masal, yiyecek ve tatlı, müzik aletleri.

Oguz'un isteği: boyama sayfalarında daha fazla çeşit. Bu dosya dört türün Türkçe metinlerini, öğelerini,
10 dildeki çevirilerini ve gruplarını tek yerde tutar; etkinlik.py bunu içeri alır (uygula()).
Çizimler arac/etkinlik_cizim_turler.py içinde, hepsi özgün. Günlük partiler bu türlere de öğe ekleyebilir:
PARTI sözlüğünde tür slug'ını kullanmak, grubu da etkinlik_grup.BOYAMA listesine eklemek yeter
(burada her türün tek grubu var, listede olmayan öğe kendiliğinden o gruba düşer).
"""
import etkinlik_cizim_turler  # noqa: F401  (çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-15'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


TURLER = [
    {
        'slug': 'uzay-boyama', 'ad': 'Uzay boyama', 'tekil': 'boyama sayfası',
        'h1': 'Uzay boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Astronot, halkalı gezegen, uzaylı, uçan daire, ay ve yıldızlar: çocuklar için ücretsiz uzay '
                    'boyama sayfaları. A4 PDF ya da PNG indir, yazdır, boya.',
        'giris': 'Gökyüzüne bakmayı seven çocuklar için uzay sayfaları. Kalın çizgiler, büyük alanlar; her sayfa '
                 'tek A4.',
        'yas': '4–9 yaş', 'ipucu': 'Uzay siyah olmak zorunda değil: gezegenlere çocuğunuz kendi renklerini ve '
                                   'adlarını versin. Boyadıktan sonra "Bu gezegende kim yaşıyor?" diye sorun.',
        'ogeler': [
            _b('astronot', 'Astronot', 'Astronotu boya. El sallıyor!', 'Kasklı, el sallayan bir astronot.'),
            _b('gezegen', 'Halkalı gezegen', 'Gezegeni boya. Halkası var!', 'Halkalı bir gezegen ve küçük bir ay.'),
            _b('uzayli', 'Uzaylı', 'Uzaylıyı boya. Üç gözü var!', 'Antenli, üç gözlü sevimli bir uzaylı.'),
            _b('ucan-daire', 'Uçan daire', 'Uçan daireyi boya. Işıkları yanıyor!', 'Kubbesinde minik bir uzaylı olan uçan daire.'),
            _b('ay-ve-yildizlar', 'Ay ve yıldızlar', 'Ayı ve yıldızları boya. Ay uyuyor!', 'Uykulu bir hilal, yıldızlar ve bulutlar.'),
            _b('kuyruklu-yildiz', 'Kuyruklu yıldız', 'Kuyruklu yıldızı boya. Kuyruğu uzun!', 'Gülümseyen, uzun kuyruklu bir yıldız.'),
            _b('teleskop', 'Teleskop', 'Teleskobu boya. Yıldızlara bakıyor!', 'Üç ayaklı sehpada gökyüzüne bakan bir teleskop.'),
            _b('gunes-sistemi', 'Güneş ve gezegenler', 'Güneşi ve gezegenleri boya.', 'Gülümseyen Güneş ve çevresinde dönen gezegenler.'),
        ],
    },
    {
        'slug': 'masal-boyama', 'ad': 'Masal boyama', 'tekil': 'boyama sayfası',
        'h1': 'Masal boyama sayfaları: tek boynuzlu at, ejderha, şato',
        'aciklama': 'Tek boynuzlu at, ejderha, şato, deniz kızı, peri ve taç: çocuklar için ücretsiz masal boyama '
                    'sayfaları. A4 PDF ya da PNG indir, yazdır, boya.',
        'giris': 'Masal dünyasından sayfalar. Her biri tek A4, siyah beyaz yazıcıda da temiz çıkar.',
        'yas': '3–9 yaş', 'ipucu': 'Boyarken birlikte bir masal uydurun: "Ejderha şatoya neden gitti?" Çocuk '
                                   'boyadıkça hikâye de büyüsün.',
        'ogeler': [
            _b('tek-boynuzlu-at', 'Tek boynuzlu at', 'Tek boynuzlu atı boya. Yelesi ne renk?', 'Yeleli, boynuzlu bir masal atı.'),
            _b('ejderha', 'Ejderha', 'Ejderhayı boya. Kanatları var!', 'Kanatlı, boynuzlu, sevimli bir ejderha.'),
            _b('sato', 'Şato', 'Şatoyu boya. Bayrağı dalgalanıyor!', 'Kuleli, bayraklı bir masal şatosu.'),
            _b('deniz-kizi', 'Deniz kızı', 'Deniz kızını boya. Kuyruğu pul pul!', 'Saçında deniz yıldızı olan bir deniz kızı.'),
            _b('peri', 'Peri', 'Periyi boya. Asası parlıyor!', 'Kanatlı, yıldızlı asası olan bir peri.'),
            _b('tac', 'Taç', 'Tacı boya. Taşları parlıyor!', 'Yastık üstünde taşlı bir taç.'),
            _b('sihirli-lamba', 'Sihirli lamba', 'Lambayı boya. İçinden yıldızlar çıkıyor!', 'Ağzından sihirli duman çıkan bir lamba.'),
            _b('hazine-sandigi', 'Hazine sandığı', 'Sandığı boya. İçi altın dolu!', 'Altın ve elmas dolu, açık bir sandık.'),
        ],
    },
    {
        'slug': 'yiyecek-boyama', 'ad': 'Yiyecek ve tatlı boyama', 'tekil': 'boyama sayfası',
        'h1': 'Yiyecek ve tatlı boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Dondurma, doğum günü pastası, kek, pizza, hamburger ve donut: çocuklar için ücretsiz yiyecek '
                    've tatlı boyama sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Dondurmadan pizzaya en sevilen lezzetler. Büyük alanlar, kalın çizgiler; her sayfa tek A4.',
        'yas': '3–8 yaş', 'ipucu': 'Pastadaki mumları birlikte sayın; çocuğunuz kendi yaşı kadar mum ekleyebilir. '
                                   'Pasta sayfası doğum günü masasında süs ya da davetiye de olur.',
        'ogeler': [
            _b('dondurma', 'Dondurma', 'Dondurmayı boya. Üç top!', 'Kirazlı, üç toplu bir külah dondurma.'),
            _b('dogum-gunu-pastasi', 'Doğum günü pastası', 'Pastayı boya. Mumları say!', 'Üç mumlu, iki katlı bir pasta.'),
            _b('kremali-kek', 'Kremalı kek', 'Keki boya. Kreması kat kat!', 'Kâğıt kalıpta, kiraz süslü bir kek.'),
            _b('pizza', 'Pizza', 'Pizza dilimini boya. Üstünde ne var?', 'Sucuklu, zeytinli, mantarlı bir dilim pizza.'),
            _b('hamburger', 'Hamburger', 'Hamburgeri boya. Kat kat!', 'Susamlı ekmekli, peynirli bir hamburger.'),
            _b('pankek', 'Pankek', 'Pankekleri boya. Şurup akıyor!', 'Tereyağlı, şuruplu bir pankek kulesi.'),
            _b('lolipop', 'Lolipop', 'Lolipopu boya. Sarmalı renk renk!', 'Fiyonklu, sarmal desenli bir lolipop ve şekerler.'),
            _b('donut', 'Donut', 'Donutu boya. Serpintileri var!', 'Sırlı, şeker serpintili bir donut.'),
        ],
    },
    {
        'slug': 'muzik-aletleri-boyama', 'ad': 'Müzik aletleri boyama', 'tekil': 'boyama sayfası',
        'h1': 'Müzik aletleri boyama sayfaları: ücretsiz çıktı al',
        'aciklama': 'Gitar, davul, keman, piyano, trompet, ksilofon, bağlama ve tef: çocuklar için ücretsiz müzik '
                    'aletleri boyama sayfaları. A4 PDF ya da PNG indir.',
        'giris': 'Her sayfada bir çalgı ve uçuşan notalar. Her biri tek A4.',
        'yas': '4–10 yaş', 'ipucu': 'Boyarken o çalgının sesini birlikte dinleyin ya da taklit edin: davul "dum dum", '
                                    'trompet "tu tu". Ses ve resim birlikte daha iyi akılda kalır.',
        'ogeler': [
            _b('gitar', 'Gitar', 'Gitarı boya. Telleri var!', 'Notalar arasında bir klasik gitar.'),
            _b('davul', 'Davul', 'Davulu boya. Bagetler hazır!', 'İpli gövdeli bir davul ve iki baget.'),
            _b('keman', 'Keman', 'Kemanı boya. Yayı yanında!', 'Yayıyla birlikte bir keman.'),
            _b('piyano', 'Piyano', 'Piyanoyu boya. Tuşları say!', 'Notası açık, duvar tipi bir piyano.'),
            _b('trompet', 'Trompet', 'Trompeti boya. Üç pistonu var!', 'Üç pistonlu, parlak bir trompet.'),
            _b('ksilofon', 'Ksilofon', 'Ksilofonu boya. Her tahta ayrı renk!', 'Sekiz tahtalı bir ksilofon ve tokmakları.'),
            _b('baglama', 'Bağlama', 'Bağlamayı boya. Sapı çok uzun!', 'Uzun saplı bir bağlama ve mızrabı.'),
            _b('tef', 'Tef', 'Tefi boya. Zilleri var!', 'Zilli, kurdeleli bir tef.'),
        ],
    },
]

# İngilizce adres parçaları (bütün dillerde ortak)
TUR_SLUG = {'uzay-boyama': 'space-coloring-pages', 'masal-boyama': 'fairy-tale-coloring-pages',
            'yiyecek-boyama': 'food-coloring-pages', 'muzik-aletleri-boyama': 'musical-instrument-coloring-pages'}

# Tür metinleri: (ad, h1, yaş, açıklama, giriş, ipucu)
TUR_METIN = {
    'en': {
        'uzay-boyama': ('Space coloring', 'Space coloring pages: free printables', 'Ages 4–9',
                        'Astronaut, ringed planet, alien, flying saucer, moon and stars: free space coloring pages for kids. Download A4 PDF or PNG, print and color.',
                        'Space pages for kids who love looking at the sky. Bold lines, big spaces; every page is one A4 sheet.',
                        'Space does not have to be black: let your child pick colors and names for the planets. Afterwards ask, "Who lives on this planet?"'),
        'masal-boyama': ('Fairy tale coloring', 'Fairy tale coloring pages: unicorn, dragon, castle', 'Ages 3–9',
                         'Unicorn, dragon, castle, mermaid, fairy and crown: free fairy tale coloring pages for kids. Download A4 PDF or PNG, print and color.',
                         'Pages from the world of fairy tales. Each one is a single A4 sheet and prints cleanly in black and white.',
                         'Make up a story while you color: "Why did the dragon go to the castle?" The story grows as the picture fills up.'),
        'yiyecek-boyama': ('Food and sweets coloring', 'Food and sweets coloring pages: free printables', 'Ages 3–8',
                           'Ice cream, birthday cake, cupcake, pizza, hamburger and donut: free food and sweets coloring pages for kids. Download A4 PDF or PNG.',
                           'Favorite treats, from ice cream to pizza. Big spaces, bold lines; every page is one A4 sheet.',
                           'Count the candles on the cake together; your child can add as many as their own age. The cake page also works as a party decoration or invitation.'),
        'muzik-aletleri-boyama': ('Musical instrument coloring', 'Musical instrument coloring pages: free printables', 'Ages 4–10',
                                  'Guitar, drum, violin, piano, trumpet, xylophone, baglama and tambourine: free musical instrument coloring pages for kids. Download A4 PDF.',
                                  'One instrument and flying music notes on every page. Each one is a single A4 sheet.',
                                  'Listen to the instrument or imitate its sound while coloring: the drum goes "boom boom", the trumpet "toot toot". Sound and picture together stick better.'),
    },
    'es': {
        'uzay-boyama': ('Espacio para colorear', 'Dibujos del espacio para colorear: gratis para imprimir', '4–9 años',
                        'Astronauta, planeta con anillos, extraterrestre, platillo volante, luna y estrellas: dibujos del espacio para colorear gratis. Descarga en PDF A4 o PNG.',
                        'Páginas del espacio para niños que adoran mirar el cielo. Líneas gruesas y espacios grandes; cada página es una hoja A4.',
                        'El espacio no tiene que ser negro: deja que tu hijo elija colores y nombres para los planetas. Al terminar, pregúntale: «¿Quién vive en este planeta?»'),
        'masal-boyama': ('Cuentos de hadas para colorear', 'Dibujos de cuentos de hadas para colorear: unicornio, dragón, castillo', '3–9 años',
                         'Unicornio, dragón, castillo, sirena, hada y corona: dibujos de cuentos de hadas para colorear gratis. Descarga en PDF A4 o PNG.',
                         'Páginas del mundo de los cuentos. Cada una es una sola hoja A4 y se imprime bien en blanco y negro.',
                         'Inventad un cuento mientras coloreáis: «¿Por qué fue el dragón al castillo?» La historia crece a medida que se llena el dibujo.'),
        'yiyecek-boyama': ('Comida y dulces para colorear', 'Dibujos de comida y dulces para colorear: gratis para imprimir', '3–8 años',
                           'Helado, tarta de cumpleaños, cupcake, pizza, hamburguesa y dónut: dibujos de comida y dulces para colorear gratis. Descarga en PDF A4 o PNG.',
                           'Los sabores favoritos, del helado a la pizza. Espacios grandes y líneas gruesas; cada página es una hoja A4.',
                           'Contad juntos las velas de la tarta; tu hijo puede añadir tantas como años tiene. La página de la tarta también sirve de adorno o invitación.'),
        'muzik-aletleri-boyama': ('Instrumentos musicales para colorear', 'Dibujos de instrumentos musicales para colorear: gratis para imprimir', '4–10 años',
                                  'Guitarra, tambor, violín, piano, trompeta, xilófono, saz y pandereta: dibujos de instrumentos musicales para colorear gratis. PDF A4.',
                                  'Un instrumento y notas musicales en cada página. Cada una es una sola hoja A4.',
                                  'Escuchad o imitad el sonido del instrumento mientras coloreáis: el tambor hace «pum pum», la trompeta «tu tu». Sonido e imagen juntos se recuerdan mejor.'),
    },
    'fr': {
        'uzay-boyama': ("Coloriages de l'espace", "Coloriages de l'espace à imprimer gratuitement", '4–9 ans',
                        "Astronaute, planète à anneaux, extraterrestre, soucoupe volante, lune et étoiles : coloriages de l'espace gratuits pour enfants. PDF A4 ou PNG.",
                        "Des pages de l'espace pour les enfants qui aiment regarder le ciel. Traits épais, grandes zones ; chaque page tient sur une feuille A4.",
                        "L'espace n'a pas besoin d'être noir : laissez votre enfant choisir les couleurs et les noms des planètes. Ensuite, demandez : « Qui habite sur cette planète ? »"),
        'masal-boyama': ('Coloriages de contes de fées', 'Coloriages de contes de fées : licorne, dragon, château', '3–9 ans',
                         'Licorne, dragon, château, sirène, fée et couronne : coloriages de contes de fées gratuits pour enfants. PDF A4 ou PNG à imprimer.',
                         "Des pages venues du monde des contes. Chacune tient sur une feuille A4 et s'imprime bien en noir et blanc.",
                         "Inventez une histoire en coloriant : « Pourquoi le dragon est-il allé au château ? » L'histoire grandit à mesure que le dessin se remplit."),
        'yiyecek-boyama': ('Coloriages de nourriture et de gourmandises', 'Coloriages de nourriture et de gourmandises à imprimer gratuitement', '3–8 ans',
                           "Glace, gâteau d'anniversaire, cupcake, pizza, hamburger et beignet : coloriages gourmands gratuits pour enfants. PDF A4 ou PNG.",
                           'Les gourmandises préférées, de la glace à la pizza. Grandes zones, traits épais ; chaque page tient sur une feuille A4.',
                           "Comptez ensemble les bougies du gâteau ; votre enfant peut en ajouter autant que son âge. La page du gâteau fait aussi une jolie décoration ou invitation."),
        'muzik-aletleri-boyama': ('Coloriages d’instruments de musique', 'Coloriages d’instruments de musique à imprimer gratuitement', '4–10 ans',
                                  'Guitare, tambour, violon, piano, trompette, xylophone, saz et tambourin : coloriages d’instruments de musique gratuits. PDF A4.',
                                  'Un instrument et des notes qui volent sur chaque page. Chacune tient sur une feuille A4.',
                                  "Écoutez ou imitez le son de l'instrument en coloriant : le tambour fait « boum boum », la trompette « tut tut ». Le son et l'image se retiennent mieux ensemble."),
    },
    'pt': {
        'uzay-boyama': ('Espaço para colorir', 'Desenhos do espaço para colorir: grátis para imprimir', '4–9 anos',
                        'Astronauta, planeta com anéis, alienígena, disco voador, lua e estrelas: desenhos do espaço para colorir grátis. Baixe em PDF A4 ou PNG.',
                        'Páginas do espaço para crianças que adoram olhar o céu. Traços grossos, áreas grandes; cada página é uma folha A4.',
                        'O espaço não precisa ser preto: deixe seu filho escolher cores e nomes para os planetas. Depois pergunte: "Quem mora neste planeta?"'),
        'masal-boyama': ('Contos de fadas para colorir', 'Desenhos de contos de fadas para colorir: unicórnio, dragão, castelo', '3–9 anos',
                         'Unicórnio, dragão, castelo, sereia, fada e coroa: desenhos de contos de fadas para colorir grátis. Baixe em PDF A4 ou PNG.',
                         'Páginas do mundo dos contos. Cada uma é uma única folha A4 e sai bem em impressora preto e branco.',
                         'Inventem uma história enquanto colorem: "Por que o dragão foi ao castelo?" A história cresce enquanto o desenho ganha cor.'),
        'yiyecek-boyama': ('Comidas e doces para colorir', 'Desenhos de comidas e doces para colorir: grátis para imprimir', '3–8 anos',
                           'Sorvete, bolo de aniversário, cupcake, pizza, hambúrguer e donut: desenhos de comidas e doces para colorir grátis. Baixe em PDF A4 ou PNG.',
                           'Os sabores favoritos, do sorvete à pizza. Áreas grandes, traços grossos; cada página é uma folha A4.',
                           'Contem juntos as velas do bolo; seu filho pode acrescentar tantas quanto a idade dele. A página do bolo também vira enfeite ou convite de festa.'),
        'muzik-aletleri-boyama': ('Instrumentos musicais para colorir', 'Desenhos de instrumentos musicais para colorir: grátis para imprimir', '4–10 anos',
                                  'Violão, tambor, violino, piano, trompete, xilofone, saz e pandeiro: desenhos de instrumentos musicais para colorir grátis. PDF A4.',
                                  'Um instrumento e notas musicais voando em cada página. Cada uma é uma única folha A4.',
                                  'Ouçam ou imitem o som do instrumento enquanto colorem: o tambor faz "tum tum", o trompete "tu tu". Som e imagem juntos ficam melhor na memória.'),
    },
    'ru': {
        'uzay-boyama': ('Раскраски «Космос»', 'Раскраски «Космос»: распечатать бесплатно', '4–9 лет',
                        'Космонавт, планета с кольцами, инопланетянин, летающая тарелка, луна и звёзды: бесплатные раскраски про космос для детей. PDF A4 или PNG.',
                        'Космические страницы для детей, которые любят смотреть на небо. Толстые линии, большие области; каждая страница — один лист A4.',
                        'Космос не обязан быть чёрным: пусть ребёнок сам выберет цвета и названия планет. А потом спросите: «Кто живёт на этой планете?»'),
        'masal-boyama': ('Сказочные раскраски', 'Сказочные раскраски: единорог, дракон, замок', '3–9 лет',
                         'Единорог, дракон, замок, русалка, фея и корона: бесплатные сказочные раскраски для детей. Скачайте PDF A4 или PNG и распечатайте.',
                         'Страницы из мира сказок. Каждая — один лист A4, хорошо печатается и на чёрно-белом принтере.',
                         'Придумайте сказку, пока раскрашиваете: «Зачем дракон пошёл в замок?» История растёт вместе с рисунком.'),
        'yiyecek-boyama': ('Раскраски «Еда и сладости»', 'Раскраски «Еда и сладости»: распечатать бесплатно', '3–8 лет',
                           'Мороженое, торт на день рождения, капкейк, пицца, гамбургер и пончик: бесплатные раскраски с едой и сладостями. PDF A4 или PNG.',
                           'Любимые лакомства — от мороженого до пиццы. Большие области, толстые линии; каждая страница — один лист A4.',
                           'Посчитайте вместе свечи на торте; ребёнок может дорисовать столько, сколько ему лет. Страница с тортом подойдёт и как украшение или приглашение.'),
        'muzik-aletleri-boyama': ('Раскраски «Музыкальные инструменты»', 'Раскраски «Музыкальные инструменты»: распечатать бесплатно', '4–10 лет',
                                  'Гитара, барабан, скрипка, пианино, труба, ксилофон, саз и бубен: бесплатные раскраски с музыкальными инструментами. PDF A4.',
                                  'На каждой странице — инструмент и летящие ноты. Каждая — один лист A4.',
                                  'Пока раскрашиваете, послушайте или изобразите звук инструмента: барабан «бум-бум», труба «ту-ту». Звук и картинка вместе запоминаются лучше.'),
    },
    'zh': {
        'uzay-boyama': ('太空涂色', '太空涂色页：免费打印', '4–9 岁',
                        '宇航员、带环的行星、外星人、飞碟、月亮和星星：免费儿童太空涂色页。下载 A4 PDF 或 PNG，打印后涂色。',
                        '给爱看星空的孩子的太空涂色页。线条粗、区域大；每页一张 A4 纸。',
                        '太空不一定是黑色的：让孩子自己给行星选颜色、起名字。涂完后问问：“这颗星球上住着谁？”'),
        'masal-boyama': ('童话涂色', '童话涂色页：独角兽、龙、城堡', '3–9 岁',
                         '独角兽、龙、城堡、美人鱼、仙女和王冠：免费儿童童话涂色页。下载 A4 PDF 或 PNG，打印后涂色。',
                         '来自童话世界的涂色页。每页一张 A4 纸，黑白打印机也能印得很清楚。',
                         '边涂色边编故事：“龙为什么要去城堡？”画越涂越满，故事也越来越长。'),
        'yiyecek-boyama': ('美食和甜点涂色', '美食和甜点涂色页：免费打印', '3–8 岁',
                           '冰淇淋、生日蛋糕、纸杯蛋糕、披萨、汉堡和甜甜圈：免费儿童美食和甜点涂色页。下载 A4 PDF 或 PNG。',
                           '从冰淇淋到披萨，孩子最爱的美味。区域大、线条粗；每页一张 A4 纸。',
                           '一起数数蛋糕上的蜡烛；孩子几岁就可以加几根。蛋糕这页也可以当派对装饰或请柬。'),
        'muzik-aletleri-boyama': ('乐器涂色', '乐器涂色页：免费打印', '4–10 岁',
                                  '吉他、鼓、小提琴、钢琴、小号、木琴、萨兹琴和铃鼓：免费儿童乐器涂色页。下载 A4 PDF。',
                                  '每页一件乐器，还有飞舞的音符。每页一张 A4 纸。',
                                  '涂色时一起听听或模仿乐器的声音：鼓“咚咚”，小号“嘟嘟”。声音和图画一起更容易记住。'),
    },
    'hi': {
        'uzay-boyama': ('अंतरिक्ष में रंग भरो', 'अंतरिक्ष के रंग भरने वाले पेज: मुफ़्त प्रिंट करें', '4–9 साल',
                        'अंतरिक्ष यात्री, छल्लों वाला ग्रह, एलियन, उड़न तश्तरी, चाँद और तारे: बच्चों के लिए अंतरिक्ष के मुफ़्त रंग भरने वाले पेज। A4 PDF या PNG डाउनलोड करें।',
                        'आसमान देखना पसंद करने वाले बच्चों के लिए अंतरिक्ष के पेज। मोटी रेखाएँ, बड़ी जगहें; हर पेज एक A4 शीट है।',
                        'अंतरिक्ष काला ही हो, ज़रूरी नहीं: ग्रहों के रंग और नाम बच्चे को चुनने दें। बाद में पूछें, "इस ग्रह पर कौन रहता है?"'),
        'masal-boyama': ('परीकथाओं में रंग भरो', 'परीकथाओं के रंग भरने वाले पेज: यूनिकॉर्न, ड्रैगन, महल', '3–9 साल',
                         'यूनिकॉर्न, ड्रैगन, महल, जलपरी, परी और मुकुट: बच्चों के लिए परीकथाओं के मुफ़्त रंग भरने वाले पेज। A4 PDF या PNG डाउनलोड करें।',
                         'परीकथाओं की दुनिया के पेज। हर पेज एक A4 शीट है और ब्लैक-एंड-व्हाइट प्रिंटर पर भी साफ़ छपता है।',
                         'रंग भरते समय मिलकर एक कहानी बनाइए: "ड्रैगन महल क्यों गया?" जैसे-जैसे चित्र भरेगा, कहानी भी बढ़ेगी।'),
        'yiyecek-boyama': ('खाने और मिठाइयों में रंग भरो', 'खाने और मिठाइयों के रंग भरने वाले पेज: मुफ़्त प्रिंट करें', '3–8 साल',
                           'आइसक्रीम, जन्मदिन का केक, कपकेक, पिज़्ज़ा, हैमबर्गर और डोनट: बच्चों के लिए खाने और मिठाइयों के मुफ़्त रंग भरने वाले पेज। A4 PDF या PNG।',
                           'आइसक्रीम से पिज़्ज़ा तक, बच्चों के पसंदीदा स्वाद। बड़ी जगहें, मोटी रेखाएँ; हर पेज एक A4 शीट है।',
                           'केक की मोमबत्तियाँ साथ में गिनिए; बच्चा अपनी उम्र जितनी मोमबत्तियाँ जोड़ सकता है। केक वाला पेज पार्टी की सजावट या निमंत्रण भी बन सकता है।'),
        'muzik-aletleri-boyama': ('वाद्ययंत्रों में रंग भरो', 'वाद्ययंत्रों के रंग भरने वाले पेज: मुफ़्त प्रिंट करें', '4–10 साल',
                                  'गिटार, ड्रम, वायलिन, पियानो, ट्रम्पेट, ज़ाइलोफ़ोन, साज़ और डफली: बच्चों के लिए वाद्ययंत्रों के मुफ़्त रंग भरने वाले पेज। A4 PDF।',
                                  'हर पेज पर एक वाद्ययंत्र और उड़ते हुए सुर। हर पेज एक A4 शीट है।',
                                  'रंग भरते समय उस वाद्ययंत्र की आवाज़ सुनिए या उसकी नक़ल कीजिए: ड्रम "धम धम", ट्रम्पेट "टू टू"। आवाज़ और चित्र साथ में ज़्यादा याद रहते हैं।'),
    },
    'bn': {
        'uzay-boyama': ('মহাকাশে রং করো', 'মহাকাশের রং করার পাতা: বিনামূল্যে প্রিন্ট করুন', '৪–৯ বছর',
                        'নভোচারী, বলয়ওয়ালা গ্রহ, ভিনগ্রহী, উড়ন্ত চাকি, চাঁদ ও তারা: শিশুদের জন্য মহাকাশের বিনামূল্যে রং করার পাতা। A4 PDF বা PNG ডাউনলোড করুন।',
                        'আকাশ দেখতে ভালোবাসে এমন শিশুদের জন্য মহাকাশের পাতা। মোটা রেখা, বড় জায়গা; প্রতিটি পাতা একটি A4 কাগজ।',
                        'মহাকাশ কালো হতেই হবে এমন নয়: গ্রহগুলোর রং আর নাম শিশুকেই বেছে নিতে দিন। পরে জিজ্ঞেস করুন, "এই গ্রহে কে থাকে?"'),
        'masal-boyama': ('রূপকথায় রং করো', 'রূপকথার রং করার পাতা: ইউনিকর্ন, ড্রাগন, দুর্গ', '৩–৯ বছর',
                         'ইউনিকর্ন, ড্রাগন, দুর্গ, মৎস্যকন্যা, পরি ও মুকুট: শিশুদের জন্য রূপকথার বিনামূল্যে রং করার পাতা। A4 PDF বা PNG ডাউনলোড করুন।',
                         'রূপকথার জগতের পাতা। প্রতিটি একটি A4 কাগজ, সাদা-কালো প্রিন্টারেও পরিষ্কার ছাপা হয়।',
                         'রং করতে করতে একসঙ্গে একটি গল্প বানান: "ড্রাগন দুর্গে কেন গেল?" ছবি যত ভরবে, গল্পও তত বাড়বে।'),
        'yiyecek-boyama': ('খাবার ও মিষ্টিতে রং করো', 'খাবার ও মিষ্টির রং করার পাতা: বিনামূল্যে প্রিন্ট করুন', '৩–৮ বছর',
                           'আইসক্রিম, জন্মদিনের কেক, কাপকেক, পিৎজা, হ্যামবার্গার ও ডোনাট: শিশুদের জন্য খাবার ও মিষ্টির বিনামূল্যে রং করার পাতা। A4 PDF বা PNG।',
                           'আইসক্রিম থেকে পিৎজা, শিশুদের প্রিয় স্বাদ। বড় জায়গা, মোটা রেখা; প্রতিটি পাতা একটি A4 কাগজ।',
                           'কেকের মোমবাতিগুলো একসঙ্গে গুনুন; শিশু নিজের বয়স যত, তত মোমবাতি যোগ করতে পারে। কেকের পাতাটি পার্টির সাজ বা নিমন্ত্রণপত্রও হতে পারে।'),
        'muzik-aletleri-boyama': ('বাদ্যযন্ত্রে রং করো', 'বাদ্যযন্ত্রের রং করার পাতা: বিনামূল্যে প্রিন্ট করুন', '৪–১০ বছর',
                                  'গিটার, ড্রাম, বেহালা, পিয়ানো, ট্রাম্পেট, জাইলোফোন, সাজ ও খঞ্জনি: শিশুদের জন্য বাদ্যযন্ত্রের বিনামূল্যে রং করার পাতা। A4 PDF।',
                                  'প্রতিটি পাতায় একটি বাদ্যযন্ত্র আর উড়ন্ত সুরের চিহ্ন। প্রতিটি একটি A4 কাগজ।',
                                  'রং করার সময় যন্ত্রটির আওয়াজ শুনুন বা নকল করুন: ড্রাম "ঢুম ঢুম", ট্রাম্পেট "টু টু"। শব্দ আর ছবি একসঙ্গে বেশি মনে থাকে।'),
    },
    'ar': {
        'uzay-boyama': ('تلوين الفضاء', 'صفحات تلوين الفضاء: اطبعها مجانًا', '4–9 سنوات',
                        'رائد فضاء، كوكب بحلقات، كائن فضائي، صحن طائر، قمر ونجوم: صفحات تلوين الفضاء مجانًا للأطفال. نزّل PDF بحجم A4 أو PNG.',
                        'صفحات فضاء للأطفال الذين يحبون النظر إلى السماء. خطوط عريضة ومساحات كبيرة؛ كل صفحة ورقة A4 واحدة.',
                        'ليس على الفضاء أن يكون أسود: دع طفلك يختار ألوان الكواكب وأسماءها. وبعد التلوين اسأله: «من يعيش على هذا الكوكب؟»'),
        'masal-boyama': ('تلوين الحكايات الخيالية', 'صفحات تلوين الحكايات: وحيد القرن، تنين، قلعة', '3–9 سنوات',
                         'حصان وحيد القرن، تنين، قلعة، حورية بحر، جنية وتاج: صفحات تلوين الحكايات الخيالية مجانًا للأطفال. نزّل PDF بحجم A4 أو PNG.',
                         'صفحات من عالم الحكايات. كل واحدة ورقة A4 واحدة، وتُطبع بوضوح على الطابعة بالأبيض والأسود أيضًا.',
                         'اخترعا حكاية أثناء التلوين: «لماذا ذهب التنين إلى القلعة؟» تكبر الحكاية كلما امتلأت الصورة بالألوان.'),
        'yiyecek-boyama': ('تلوين الطعام والحلويات', 'صفحات تلوين الطعام والحلويات: اطبعها مجانًا', '3–8 سنوات',
                           'آيس كريم، كعكة عيد ميلاد، كب كيك، بيتزا، همبرغر ودونات: صفحات تلوين الطعام والحلويات مجانًا للأطفال. نزّل PDF بحجم A4 أو PNG.',
                           'أطيب ما يحبه الأطفال، من الآيس كريم إلى البيتزا. مساحات كبيرة وخطوط عريضة؛ كل صفحة ورقة A4 واحدة.',
                           'عُدّا معًا شموع الكعكة؛ يمكن لطفلك أن يضيف شموعًا بعدد سنوات عمره. وتصلح صفحة الكعكة زينةً للحفلة أو بطاقة دعوة.'),
        'muzik-aletleri-boyama': ('تلوين الآلات الموسيقية', 'صفحات تلوين الآلات الموسيقية: اطبعها مجانًا', '4–10 سنوات',
                                  'غيتار، طبل، كمان، بيانو، بوق، إكسيليفون، ساز ودف: صفحات تلوين الآلات الموسيقية مجانًا للأطفال. نزّل PDF بحجم A4.',
                                  'في كل صفحة آلة موسيقية ونوتات تتطاير. كل صفحة ورقة A4 واحدة.',
                                  'استمعا إلى صوت الآلة أو قلّداه أثناء التلوين: الطبل «دُم دُم» والبوق «تو تو». الصوت والصورة معًا يبقيان في الذاكرة أكثر.'),
    },
    'ur': {
        'uzay-boyama': ('خلا میں رنگ بھرو', 'خلا کے رنگ بھرنے والے صفحات: مفت پرنٹ کریں', '4–9 سال',
                        'خلاباز، حلقوں والا سیارہ، خلائی مخلوق، اڑن طشتری، چاند اور ستارے: بچوں کے لیے خلا کے مفت رنگ بھرنے والے صفحات۔ A4 PDF یا PNG ڈاؤن لوڈ کریں۔',
                        'آسمان دیکھنے کے شوقین بچوں کے لیے خلا کے صفحات۔ موٹی لکیریں، بڑی جگہیں؛ ہر صفحہ ایک A4 شیٹ ہے۔',
                        'خلا کا کالا ہونا ضروری نہیں: سیاروں کے رنگ اور نام بچے کو خود چننے دیں۔ بعد میں پوچھیں، "اس سیارے پر کون رہتا ہے؟"'),
        'masal-boyama': ('پریوں کی کہانیوں میں رنگ بھرو', 'پریوں کی کہانیوں کے رنگ بھرنے والے صفحات: یونی کارن، ڈریگن، قلعہ', '3–9 سال',
                         'یونی کارن، ڈریگن، قلعہ، جل پری، پری اور تاج: بچوں کے لیے پریوں کی کہانیوں کے مفت رنگ بھرنے والے صفحات۔ A4 PDF یا PNG ڈاؤن لوڈ کریں۔',
                         'کہانیوں کی دنیا کے صفحات۔ ہر صفحہ ایک A4 شیٹ ہے اور بلیک اینڈ وائٹ پرنٹر پر بھی صاف چھپتا ہے۔',
                         'رنگ بھرتے ہوئے مل کر ایک کہانی بنائیں: "ڈریگن قلعے میں کیوں گیا؟" تصویر جتنی بھرے گی، کہانی بھی اتنی بڑھے گی۔'),
        'yiyecek-boyama': ('کھانوں اور مٹھائیوں میں رنگ بھرو', 'کھانوں اور مٹھائیوں کے رنگ بھرنے والے صفحات: مفت پرنٹ کریں', '3–8 سال',
                           'آئس کریم، سالگرہ کا کیک، کپ کیک، پیزا، ہیمبرگر اور ڈونٹ: بچوں کے لیے کھانوں اور مٹھائیوں کے مفت رنگ بھرنے والے صفحات۔ A4 PDF یا PNG۔',
                           'آئس کریم سے پیزا تک، بچوں کے پسندیدہ ذائقے۔ بڑی جگہیں، موٹی لکیریں؛ ہر صفحہ ایک A4 شیٹ ہے۔',
                           'کیک کی موم بتیاں مل کر گنیں؛ بچہ اپنی عمر جتنی موم بتیاں بڑھا سکتا ہے۔ کیک والا صفحہ سالگرہ کی سجاوٹ یا دعوت نامہ بھی بن سکتا ہے۔'),
        'muzik-aletleri-boyama': ('سازوں میں رنگ بھرو', 'سازوں کے رنگ بھرنے والے صفحات: مفت پرنٹ کریں', '4–10 سال',
                                  'گٹار، ڈھول، وائلن، پیانو، ٹرمپٹ، زائلوفون، ساز اور دف: بچوں کے لیے موسیقی کے سازوں کے مفت رنگ بھرنے والے صفحات۔ A4 PDF۔',
                                  'ہر صفحے پر ایک ساز اور اڑتے ہوئے سُر۔ ہر صفحہ ایک A4 شیٹ ہے۔',
                                  'رنگ بھرتے ہوئے ساز کی آواز سنیں یا اس کی نقل کریں: ڈھول "ڈھم ڈھم"، ٹرمپٹ "ٹو ٹو"۔ آواز اور تصویر ساتھ ہوں تو زیادہ یاد رہتی ہیں۔'),
    },
}

# Öğe çevirileri: Türkçe öğe slug'ı -> dil -> (ad, kısa açıklama)
_S = ['astronot', 'gezegen', 'uzayli', 'ucan-daire', 'ay-ve-yildizlar', 'kuyruklu-yildiz', 'teleskop', 'gunes-sistemi',
      'tek-boynuzlu-at', 'ejderha', 'sato', 'deniz-kizi', 'peri', 'tac', 'sihirli-lamba', 'hazine-sandigi',
      'dondurma', 'dogum-gunu-pastasi', 'kremali-kek', 'pizza', 'hamburger', 'pankek', 'lolipop', 'donut',
      'gitar', 'davul', 'keman', 'piyano', 'trompet', 'ksilofon', 'baglama', 'tef']

_OGE = {
    'en': [
        ('Astronaut', 'A waving astronaut in a helmet.'), ('Ringed planet', 'A planet with rings and a little moon.'),
        ('Alien', 'A cute alien with antennae and three eyes.'), ('Flying saucer', 'A flying saucer with a tiny alien in its dome.'),
        ('Moon and stars', 'A sleepy crescent moon, stars and clouds.'), ('Comet', 'A smiling star with a long tail.'),
        ('Telescope', 'A telescope on a tripod, looking at the sky.'), ('Sun and planets', 'A smiling Sun with planets going around it.'),
        ('Unicorn', 'A fairy-tale horse with a mane and a horn.'), ('Dragon', 'A cute dragon with wings and horns.'),
        ('Castle', 'A fairy-tale castle with towers and a flag.'), ('Mermaid', 'A mermaid with a starfish in her hair.'),
        ('Fairy', 'A fairy with wings and a star wand.'), ('Crown', 'A jeweled crown on a cushion.'),
        ('Magic lamp', 'A lamp with magic smoke coming out.'), ('Treasure chest', 'An open chest full of gold and a diamond.'),
        ('Ice cream cone', 'A three-scoop ice cream cone with a cherry.'), ('Birthday cake', 'A two-layer cake with three candles.'),
        ('Cupcake', 'A cupcake in a paper case with a cherry on top.'), ('Pizza slice', 'A slice of pizza with pepperoni, olives and mushrooms.'),
        ('Hamburger', 'A cheeseburger with a sesame bun.'), ('Pancakes', 'A stack of pancakes with butter and syrup.'),
        ('Lollipop', 'A swirly lollipop with a bow, and two candies.'), ('Donut', 'A glazed donut with sprinkles.'),
        ('Guitar', 'An acoustic guitar among music notes.'), ('Drum', 'A drum with ropes and two drumsticks.'),
        ('Violin', 'A violin with its bow.'), ('Piano', 'An upright piano with sheet music.'),
        ('Trumpet', 'A shiny trumpet with three valves.'), ('Xylophone', 'An eight-bar xylophone and its mallets.'),
        ('Baglama', 'A long-necked baglama (saz) and its pick.'), ('Tambourine', 'A tambourine with jingles and ribbons.'),
    ],
    'es': [
        ('Astronauta', 'Un astronauta con casco que saluda.'), ('Planeta con anillos', 'Un planeta con anillos y una lunita.'),
        ('Extraterrestre', 'Un extraterrestre simpático con antenas y tres ojos.'), ('Platillo volante', 'Un platillo volante con un pequeño extraterrestre en la cúpula.'),
        ('Luna y estrellas', 'Una luna dormida, estrellas y nubes.'), ('Cometa', 'Una estrella sonriente con una cola larga.'),
        ('Telescopio', 'Un telescopio sobre un trípode, mirando el cielo.'), ('Sol y planetas', 'Un Sol sonriente con planetas a su alrededor.'),
        ('Unicornio', 'Un caballo de cuento con crin y cuerno.'), ('Dragón', 'Un dragón simpático con alas y cuernos.'),
        ('Castillo', 'Un castillo de cuento con torres y bandera.'), ('Sirena', 'Una sirena con una estrella de mar en el pelo.'),
        ('Hada', 'Un hada con alas y una varita de estrella.'), ('Corona', 'Una corona con joyas sobre un cojín.'),
        ('Lámpara mágica', 'Una lámpara de la que sale humo mágico.'), ('Cofre del tesoro', 'Un cofre abierto lleno de oro y un diamante.'),
        ('Cucurucho de helado', 'Un helado de tres bolas con una cereza.'), ('Tarta de cumpleaños', 'Una tarta de dos pisos con tres velas.'),
        ('Cupcake', 'Un cupcake en molde de papel con una cereza.'), ('Porción de pizza', 'Una porción de pizza con pepperoni, aceitunas y champiñones.'),
        ('Hamburguesa', 'Una hamburguesa con queso y pan de sésamo.'), ('Tortitas', 'Una torre de tortitas con mantequilla y sirope.'),
        ('Piruleta', 'Una piruleta en espiral con lazo y dos caramelos.'), ('Dónut', 'Un dónut glaseado con virutas de colores.'),
        ('Guitarra', 'Una guitarra española entre notas musicales.'), ('Tambor', 'Un tambor con cuerdas y dos baquetas.'),
        ('Violín', 'Un violín con su arco.'), ('Piano', 'Un piano vertical con partitura.'),
        ('Trompeta', 'Una trompeta brillante con tres pistones.'), ('Xilófono', 'Un xilófono de ocho láminas y sus baquetas.'),
        ('Saz', 'Un saz turco (bağlama) de mástil largo y su púa.'), ('Pandereta', 'Una pandereta con sonajas y cintas.'),
    ],
    'fr': [
        ('Astronaute', 'Un astronaute casqué qui fait coucou.'), ('Planète à anneaux', 'Une planète à anneaux et une petite lune.'),
        ('Extraterrestre', 'Un gentil extraterrestre à antennes et à trois yeux.'), ('Soucoupe volante', 'Une soucoupe volante avec un petit extraterrestre sous sa coupole.'),
        ('Lune et étoiles', 'Une lune endormie, des étoiles et des nuages.'), ('Comète', 'Une étoile souriante à longue queue.'),
        ('Télescope', 'Un télescope sur trépied qui regarde le ciel.'), ('Soleil et planètes', 'Un Soleil souriant et ses planètes autour.'),
        ('Licorne', 'Un cheval de conte avec une crinière et une corne.'), ('Dragon', 'Un gentil dragon avec des ailes et des cornes.'),
        ('Château', 'Un château de conte avec des tours et un drapeau.'), ('Sirène', 'Une sirène avec une étoile de mer dans les cheveux.'),
        ('Fée', 'Une fée avec des ailes et une baguette étoilée.'), ('Couronne', 'Une couronne ornée de pierres sur un coussin.'),
        ('Lampe magique', "Une lampe d'où sort une fumée magique."), ('Coffre au trésor', "Un coffre ouvert plein d'or avec un diamant."),
        ('Cornet de glace', 'Une glace à trois boules avec une cerise.'), ("Gâteau d'anniversaire", 'Un gâteau à deux étages avec trois bougies.'),
        ('Cupcake', 'Un cupcake dans sa caissette, avec une cerise.'), ('Part de pizza', 'Une part de pizza au pepperoni, aux olives et aux champignons.'),
        ('Hamburger', 'Un cheeseburger avec un pain au sésame.'), ('Pancakes', 'Une pile de pancakes avec du beurre et du sirop.'),
        ('Sucette', 'Une sucette en spirale avec un nœud, et deux bonbons.'), ('Beignet', 'Un beignet glacé avec des vermicelles.'),
        ('Guitare', 'Une guitare classique au milieu des notes.'), ('Tambour', 'Un tambour à cordes et deux baguettes.'),
        ('Violon', 'Un violon avec son archet.'), ('Piano', 'Un piano droit avec une partition.'),
        ('Trompette', 'Une trompette brillante à trois pistons.'), ('Xylophone', 'Un xylophone à huit lames et ses mailloches.'),
        ('Saz', 'Un saz turc (bağlama) à long manche et son médiator.'), ('Tambourin', 'Un tambourin à cymbalettes et rubans.'),
    ],
    'pt': [
        ('Astronauta', 'Um astronauta de capacete acenando.'), ('Planeta com anéis', 'Um planeta com anéis e uma pequena lua.'),
        ('Alienígena', 'Um alienígena fofo com antenas e três olhos.'), ('Disco voador', 'Um disco voador com um pequeno alienígena na cúpula.'),
        ('Lua e estrelas', 'Uma lua sonolenta, estrelas e nuvens.'), ('Cometa', 'Uma estrela sorridente com uma cauda longa.'),
        ('Telescópio', 'Um telescópio no tripé, olhando o céu.'), ('Sol e planetas', 'Um Sol sorridente com planetas ao redor.'),
        ('Unicórnio', 'Um cavalo de conto de fadas com crina e chifre.'), ('Dragão', 'Um dragão fofo com asas e chifres.'),
        ('Castelo', 'Um castelo de conto de fadas com torres e bandeira.'), ('Sereia', 'Uma sereia com uma estrela-do-mar no cabelo.'),
        ('Fada', 'Uma fada com asas e varinha de estrela.'), ('Coroa', 'Uma coroa com pedras sobre uma almofada.'),
        ('Lâmpada mágica', 'Uma lâmpada soltando fumaça mágica.'), ('Baú do tesouro', 'Um baú aberto cheio de ouro e um diamante.'),
        ('Casquinha de sorvete', 'Um sorvete de três bolas com uma cereja.'), ('Bolo de aniversário', 'Um bolo de dois andares com três velas.'),
        ('Cupcake', 'Um cupcake na forminha de papel com uma cereja.'), ('Fatia de pizza', 'Uma fatia de pizza com pepperoni, azeitonas e cogumelos.'),
        ('Hambúrguer', 'Um cheeseburger com pão de gergelim.'), ('Panquecas', 'Uma pilha de panquecas com manteiga e calda.'),
        ('Pirulito', 'Um pirulito em espiral com laço, e duas balas.'), ('Donut', 'Um donut com cobertura e granulado.'),
        ('Violão', 'Um violão entre notas musicais.'), ('Tambor', 'Um tambor com cordas e duas baquetas.'),
        ('Violino', 'Um violino com seu arco.'), ('Piano', 'Um piano de armário com partitura.'),
        ('Trompete', 'Um trompete brilhante com três pistões.'), ('Xilofone', 'Um xilofone de oito teclas e suas baquetas.'),
        ('Saz', 'Um saz turco (bağlama) de braço longo e sua palheta.'), ('Pandeiro', 'Um pandeiro com platinelas e fitas.'),
    ],
    'ru': [
        ('Космонавт', 'Космонавт в шлеме машет рукой.'), ('Планета с кольцами', 'Планета с кольцами и маленькая луна.'),
        ('Инопланетянин', 'Милый инопланетянин с антеннами и тремя глазами.'), ('Летающая тарелка', 'Летающая тарелка с маленьким инопланетянином под куполом.'),
        ('Луна и звёзды', 'Сонный месяц, звёзды и облака.'), ('Комета', 'Улыбающаяся звезда с длинным хвостом.'),
        ('Телескоп', 'Телескоп на треноге смотрит в небо.'), ('Солнце и планеты', 'Улыбающееся Солнце и планеты вокруг него.'),
        ('Единорог', 'Сказочная лошадка с гривой и рогом.'), ('Дракон', 'Милый дракон с крыльями и рожками.'),
        ('Замок', 'Сказочный замок с башнями и флагом.'), ('Русалка', 'Русалка с морской звездой в волосах.'),
        ('Фея', 'Фея с крылышками и волшебной палочкой.'), ('Корона', 'Корона с камнями на подушке.'),
        ('Волшебная лампа', 'Лампа, из которой идёт волшебный дым.'), ('Сундук с сокровищами', 'Открытый сундук с золотом и алмазом.'),
        ('Мороженое в рожке', 'Мороженое из трёх шариков с вишней.'), ('Торт на день рождения', 'Двухъярусный торт с тремя свечами.'),
        ('Капкейк', 'Капкейк в бумажной формочке с вишенкой.'), ('Кусок пиццы', 'Кусок пиццы с колбасой, оливками и грибами.'),
        ('Гамбургер', 'Чизбургер с булочкой с кунжутом.'), ('Блинчики', 'Стопка блинчиков с маслом и сиропом.'),
        ('Леденец', 'Леденец-спиралька с бантом и две конфеты.'), ('Пончик', 'Пончик с глазурью и посыпкой.'),
        ('Гитара', 'Классическая гитара среди нот.'), ('Барабан', 'Барабан со шнуровкой и две палочки.'),
        ('Скрипка', 'Скрипка со смычком.'), ('Пианино', 'Пианино с нотами на пюпитре.'),
        ('Труба', 'Блестящая труба с тремя клапанами.'), ('Ксилофон', 'Ксилофон из восьми пластинок и молоточки.'),
        ('Саз', 'Турецкий саз (баглама) с длинным грифом и медиатор.'), ('Бубен', 'Бубен с бубенцами и ленточками.'),
    ],
    'zh': [
        ('宇航员', '戴头盔、挥手的宇航员。'), ('带环的行星', '一颗带环的行星和一个小月亮。'),
        ('外星人', '有触角和三只眼睛的可爱外星人。'), ('飞碟', '圆顶里坐着小外星人的飞碟。'),
        ('月亮和星星', '睡着的弯月、星星和云朵。'), ('彗星', '拖着长尾巴、面带微笑的星星。'),
        ('望远镜', '架在三脚架上望向天空的望远镜。'), ('太阳和行星', '微笑的太阳和围着它转的行星。'),
        ('独角兽', '有鬃毛和独角的童话小马。'), ('龙', '有翅膀和角的可爱小龙。'),
        ('城堡', '有塔楼和旗子的童话城堡。'), ('美人鱼', '头发上戴着海星的美人鱼。'),
        ('仙女', '有翅膀、拿着星星魔杖的仙女。'), ('王冠', '放在软垫上的宝石王冠。'),
        ('神灯', '冒出魔法烟雾的神灯。'), ('宝箱', '装满金币和钻石的打开的宝箱。'),
        ('甜筒冰淇淋', '顶着樱桃的三球甜筒。'), ('生日蛋糕', '插着三根蜡烛的双层蛋糕。'),
        ('纸杯蛋糕', '纸托里、顶着樱桃的纸杯蛋糕。'), ('披萨', '有香肠、橄榄和蘑菇的一块披萨。'),
        ('汉堡', '芝麻面包夹芝士的汉堡。'), ('松饼', '抹了黄油、淋了糖浆的一摞松饼。'),
        ('棒棒糖', '系着蝴蝶结的螺旋棒棒糖和两颗糖果。'), ('甜甜圈', '撒了糖粒的糖霜甜甜圈。'),
        ('吉他', '音符间的一把古典吉他。'), ('鼓', '绑着绳子的鼓和两根鼓槌。'),
        ('小提琴', '小提琴和琴弓。'), ('钢琴', '摆着乐谱的立式钢琴。'),
        ('小号', '有三个活塞的闪亮小号。'), ('木琴', '八个琴键的木琴和琴槌。'),
        ('萨兹琴', '长琴颈的土耳其萨兹琴和拨片。'), ('铃鼓', '带小铃和彩带的铃鼓。'),
    ],
    'hi': [
        ('अंतरिक्ष यात्री', 'हेलमेट पहने, हाथ हिलाता अंतरिक्ष यात्री।'), ('छल्लों वाला ग्रह', 'छल्लों वाला एक ग्रह और छोटा चाँद।'),
        ('एलियन', 'एंटीना और तीन आँखों वाला प्यारा एलियन।'), ('उड़न तश्तरी', 'गुंबद में छोटे एलियन वाली उड़न तश्तरी।'),
        ('चाँद और तारे', 'सोता हुआ अर्धचंद्र, तारे और बादल।'), ('धूमकेतु', 'लंबी पूँछ वाला मुस्कुराता तारा।'),
        ('दूरबीन', 'तिपाई पर रखी, आसमान देखती दूरबीन।'), ('सूरज और ग्रह', 'मुस्कुराता सूरज और उसके चारों ओर घूमते ग्रह।'),
        ('यूनिकॉर्न', 'अयाल और सींग वाला परीकथा का घोड़ा।'), ('ड्रैगन', 'पंखों और सींगों वाला प्यारा ड्रैगन।'),
        ('महल', 'मीनारों और झंडे वाला परीकथा का महल।'), ('जलपरी', 'बालों में तारामछली लगाए जलपरी।'),
        ('परी', 'पंखों और सितारे वाली छड़ी वाली परी।'), ('मुकुट', 'गद्दी पर रखा रत्नों वाला मुकुट।'),
        ('जादुई चिराग़', 'जादुई धुआँ छोड़ता चिराग़।'), ('ख़ज़ाने का संदूक', 'सोने और हीरे से भरा खुला संदूक।'),
        ('कोन आइसक्रीम', 'चेरी वाली तीन स्कूप आइसक्रीम।'), ('जन्मदिन का केक', 'तीन मोमबत्तियों वाला दो मंज़िला केक।'),
        ('कपकेक', 'काग़ज़ के साँचे में चेरी वाला कपकेक।'), ('पिज़्ज़ा का टुकड़ा', 'सॉसेज, जैतून और मशरूम वाला पिज़्ज़ा का टुकड़ा।'),
        ('हैमबर्गर', 'तिल वाले बन और चीज़ वाला बर्गर।'), ('पैनकेक', 'मक्खन और सिरप वाले पैनकेक का ढेर।'),
        ('लॉलीपॉप', 'रिबन वाला घुमावदार लॉलीपॉप और दो टॉफ़ियाँ।'), ('डोनट', 'ग्लेज़ और रंगीन दानों वाला डोनट।'),
        ('गिटार', 'सुरों के बीच एक गिटार।'), ('ड्रम', 'रस्सियों वाला ड्रम और दो डंडियाँ।'),
        ('वायलिन', 'गज़ के साथ वायलिन।'), ('पियानो', 'सुरलिपि रखा अपराइट पियानो।'),
        ('ट्रम्पेट', 'तीन वाल्व वाला चमकीला ट्रम्पेट।'), ('ज़ाइलोफ़ोन', 'आठ पट्टियों वाला ज़ाइलोफ़ोन और उसकी छड़ियाँ।'),
        ('साज़', 'लंबी गर्दन वाला तुर्की साज़ (बाग़लामा) और मिज़राब।'), ('डफली', 'घुंघरुओं और रिबन वाली डफली।'),
    ],
    'bn': [
        ('নভোচারী', 'হেলমেট পরা, হাত নাড়ানো নভোচারী।'), ('বলয়ওয়ালা গ্রহ', 'বলয়ওয়ালা একটি গ্রহ আর ছোট্ট চাঁদ।'),
        ('ভিনগ্রহী', 'অ্যান্টেনা আর তিন চোখওয়ালা মিষ্টি ভিনগ্রহী।'), ('উড়ন্ত চাকি', 'গম্বুজে ছোট্ট ভিনগ্রহী বসা উড়ন্ত চাকি।'),
        ('চাঁদ ও তারা', 'ঘুমন্ত বাঁকা চাঁদ, তারা আর মেঘ।'), ('ধূমকেতু', 'লম্বা লেজওয়ালা হাসিখুশি তারা।'),
        ('দূরবিন', 'তেপায়ার ওপর আকাশের দিকে তাকানো দূরবিন।'), ('সূর্য ও গ্রহ', 'হাসিখুশি সূর্য আর তার চারপাশে ঘোরা গ্রহ।'),
        ('ইউনিকর্ন', 'কেশর আর শিংওয়ালা রূপকথার ঘোড়া।'), ('ড্রাগন', 'ডানা আর শিংওয়ালা মিষ্টি ড্রাগন।'),
        ('দুর্গ', 'মিনার আর পতাকাওয়ালা রূপকথার দুর্গ।'), ('মৎস্যকন্যা', 'চুলে তারামাছ গোঁজা মৎস্যকন্যা।'),
        ('পরি', 'ডানা আর তারার জাদুদণ্ডওয়ালা পরি।'), ('মুকুট', 'গদির ওপর রত্নখচিত মুকুট।'),
        ('জাদুর প্রদীপ', 'জাদুর ধোঁয়া বের হওয়া প্রদীপ।'), ('গুপ্তধনের সিন্দুক', 'সোনা আর হীরায় ভরা খোলা সিন্দুক।'),
        ('কোন আইসক্রিম', 'চেরি দেওয়া তিন স্কুপের আইসক্রিম।'), ('জন্মদিনের কেক', 'তিনটি মোমবাতিসহ দুই তলার কেক।'),
        ('কাপকেক', 'কাগজের ছাঁচে চেরি দেওয়া কাপকেক।'), ('পিৎজার টুকরো', 'সসেজ, জলপাই আর মাশরুম দেওয়া পিৎজার টুকরো।'),
        ('হ্যামবার্গার', 'তিলের বান আর চিজ দেওয়া বার্গার।'), ('প্যানকেক', 'মাখন আর সিরাপ দেওয়া প্যানকেকের স্তূপ।'),
        ('ললিপপ', 'ফিতা বাঁধা প্যাঁচানো ললিপপ আর দুটি লজেন্স।'), ('ডোনাট', 'গ্লেজ আর রঙিন দানা দেওয়া ডোনাট।'),
        ('গিটার', 'সুরের চিহ্নের মাঝে একটি গিটার।'), ('ড্রাম', 'দড়ি বাঁধা ড্রাম আর দুটি কাঠি।'),
        ('বেহালা', 'ছড়সহ একটি বেহালা।'), ('পিয়ানো', 'স্বরলিপি রাখা খাড়া পিয়ানো।'),
        ('ট্রাম্পেট', 'তিন ভাল্বের ঝকঝকে ট্রাম্পেট।'), ('জাইলোফোন', 'আট পাতের জাইলোফোন আর তার কাঠি।'),
        ('সাজ', 'লম্বা গলার তুর্কি সাজ (বাগলামা) আর মিজরাব।'), ('খঞ্জনি', 'ঝুনঝুনি আর ফিতাওয়ালা খঞ্জনি।'),
    ],
    'ar': [
        ('رائد فضاء', 'رائد فضاء بخوذة يلوّح بيده.'), ('كوكب بحلقات', 'كوكب بحلقات وقمر صغير.'),
        ('كائن فضائي', 'كائن فضائي لطيف بقرني استشعار وثلاث عيون.'), ('صحن طائر', 'صحن طائر في قبته كائن فضائي صغير.'),
        ('قمر ونجوم', 'هلال نعسان ونجوم وغيوم.'), ('مذنّب', 'نجمة مبتسمة بذيل طويل.'),
        ('تلسكوب', 'تلسكوب على حامل ثلاثي ينظر إلى السماء.'), ('الشمس والكواكب', 'شمس مبتسمة تدور حولها الكواكب.'),
        ('حصان وحيد القرن', 'حصان من الحكايات بعُرف وقرن.'), ('تنين', 'تنين لطيف بجناحين وقرنين.'),
        ('قلعة', 'قلعة من الحكايات بأبراج وعلم.'), ('حورية بحر', 'حورية بحر في شعرها نجمة بحر.'),
        ('جنية', 'جنية بجناحين وعصا سحرية على شكل نجمة.'), ('تاج', 'تاج مرصع بالجواهر على وسادة.'),
        ('مصباح سحري', 'مصباح يخرج منه دخان سحري.'), ('صندوق الكنز', 'صندوق مفتوح مليء بالذهب وفيه ماسة.'),
        ('آيس كريم بالبسكويت', 'آيس كريم بثلاث كرات وحبة كرز.'), ('كعكة عيد ميلاد', 'كعكة من طبقتين بثلاث شموع.'),
        ('كب كيك', 'كب كيك في قالب ورقي فوقه حبة كرز.'), ('شريحة بيتزا', 'شريحة بيتزا بالنقانق والزيتون والفطر.'),
        ('همبرغر', 'همبرغر بالجبن وخبز بالسمسم.'), ('فطائر البان كيك', 'كومة فطائر بالزبدة والشراب.'),
        ('مصاصة', 'مصاصة حلزونية بشريطة ومعها قطعتا حلوى.'), ('دونات', 'دونات مغطاة بالسكر الملون.'),
        ('غيتار', 'غيتار بين النوتات الموسيقية.'), ('طبل', 'طبل بحبال وعصوان.'),
        ('كمان', 'كمان مع قوسه.'), ('بيانو', 'بيانو عمودي عليه نوتة موسيقية.'),
        ('بوق', 'بوق لامع بثلاثة مكابس.'), ('إكسيليفون', 'إكسيليفون بثماني قطع ومطرقتاه.'),
        ('ساز', 'ساز تركي (باغلاما) طويل الرقبة وريشته.'), ('دف', 'دف بصنوج صغيرة وأشرطة.'),
    ],
    'ur': [
        ('خلاباز', 'ہیلمٹ پہنے ہاتھ ہلاتا خلاباز۔'), ('حلقوں والا سیارہ', 'حلقوں والا ایک سیارہ اور چھوٹا سا چاند۔'),
        ('خلائی مخلوق', 'انٹینا اور تین آنکھوں والی پیاری خلائی مخلوق۔'), ('اڑن طشتری', 'گنبد میں چھوٹی خلائی مخلوق والی اڑن طشتری۔'),
        ('چاند اور ستارے', 'سویا ہوا ہلال، ستارے اور بادل۔'), ('دم دار ستارہ', 'لمبی دم والا مسکراتا ستارہ۔'),
        ('دوربین', 'تپائی پر رکھی آسمان دیکھتی دوربین۔'), ('سورج اور سیارے', 'مسکراتا سورج اور اس کے گرد گھومتے سیارے۔'),
        ('یونی کارن', 'ایال اور سینگ والا کہانیوں کا گھوڑا۔'), ('ڈریگن', 'پروں اور سینگوں والا پیارا ڈریگن۔'),
        ('قلعہ', 'میناروں اور جھنڈے والا کہانیوں کا قلعہ۔'), ('جل پری', 'بالوں میں ستارہ مچھلی لگائے جل پری۔'),
        ('پری', 'پروں اور ستارے والی چھڑی والی پری۔'), ('تاج', 'گدی پر رکھا جواہرات والا تاج۔'),
        ('جادوئی چراغ', 'جادوئی دھواں چھوڑتا چراغ۔'), ('خزانے کا صندوق', 'سونے اور ہیرے سے بھرا کھلا صندوق۔'),
        ('کون آئس کریم', 'چیری والی تین اسکوپ آئس کریم۔'), ('سالگرہ کا کیک', 'تین موم بتیوں والا دو منزلہ کیک۔'),
        ('کپ کیک', 'کاغذی سانچے میں چیری والا کپ کیک۔'), ('پیزا کا ٹکڑا', 'ساسیج، زیتون اور مشروم والا پیزا کا ٹکڑا۔'),
        ('ہیمبرگر', 'تل والے بن اور چیز والا برگر۔'), ('پین کیک', 'مکھن اور شیرے والے پین کیک کا ڈھیر۔'),
        ('لالی پاپ', 'ربن والا گھومتا لالی پاپ اور دو ٹافیاں۔'), ('ڈونٹ', 'گلیز اور رنگین دانوں والا ڈونٹ۔'),
        ('گٹار', 'سُروں کے بیچ ایک گٹار۔'), ('ڈھول', 'رسیوں والا ڈھول اور دو ڈنڈیاں۔'),
        ('وائلن', 'گز کے ساتھ وائلن۔'), ('پیانو', 'سُر لپی رکھا سیدھا پیانو۔'),
        ('ٹرمپٹ', 'تین والو والا چمکتا ٹرمپٹ۔'), ('زائلوفون', 'آٹھ پٹیوں والا زائلوفون اور اس کی ڈنڈیاں۔'),
        ('ساز', 'لمبی گردن والا ترکی ساز (باغلاما) اور مضراب۔'), ('دف', 'گھنگھروؤں اور ربن والا دف۔'),
    ],
}

# Grup adları (tek grup; tr en es fr pt ru zh hi bn ar ur). Tema anahtarları (t-*) bulmaca türleri için.
_GRUP = {
    'uzay': 'Uzay|Space|Espacio|Espace|Espaço|Космос|太空|अंतरिक्ष|মহাকাশ|الفضاء|خلا',
    'masal': 'Masal dünyası|Fairy tale world|Mundo de cuento|Monde des contes|Mundo dos contos|Сказочный мир|童话世界|परीकथाओं की दुनिया|রূপকথার জগৎ|عالم الحكايات|کہانیوں کی دنیا',
    'yiyecek': 'Yiyecekler ve tatlılar|Food and sweets|Comida y dulces|Nourriture et gourmandises|Comidas e doces|Еда и сладости|美食和甜点|खाना और मिठाइयाँ|খাবার ও মিষ্টি|الطعام والحلويات|کھانے اور مٹھائیاں',
    'muzik': 'Müzik aletleri|Musical instruments|Instrumentos musicales|Instruments de musique|Instrumentos musicais|Музыкальные инструменты|乐器|वाद्ययंत्र|বাদ্যযন্ত্র|الآلات الموسيقية|موسیقی کے ساز',
}
_GRUP_TUR = {'uzay-boyama': 'uzay', 'masal-boyama': 'masal', 'yiyecek-boyama': 'yiyecek', 'muzik-aletleri-boyama': 'muzik'}


def uygula(turler, ED, EG):
    """Türleri, tür metinlerini, adres parçalarını ve grupları ekler. TURLER listesinde boyama türlerinin sonuna koyar."""
    sira = [t['slug'] for t in turler]
    yer = sira.index('cicek-boyama') + 1
    for i, t in enumerate(TURLER):
        if t['slug'] not in sira:
            turler.insert(yer + i, t)
    ED.TUR_SLUG.update(TUR_SLUG)
    for d, m in TUR_METIN.items():
        ED.TURLER[d].update(m)
    diller = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']
    for k, v in _GRUP.items():
        ad = dict(zip(diller, v.split('|')))
        assert len(ad) == 11
        EG.ADLAR[k] = ad
        EG.ADLAR['t-' + k] = ad
    for s, k in _GRUP_TUR.items():
        EG.BOYAMA.setdefault(s, [(k, [])])
        EG.VARSAYILAN.setdefault(s, k)
        if (s, 't-' + k) not in EG.TEMALAR:
            EG.TEMALAR.append((s, 't-' + k))


def ceviri_ekle(ceviri):
    """Öğe adlarını ve kısa açıklamalarını dillerin çeviri sözlüğüne ekler (JSON dosyalarına dokunmadan)."""
    tr = {o[0]: (t['slug'], o[1]) for t in TURLER for o in t['ogeler']}
    for d, liste in _OGE.items():
        assert len(liste) == len(_S), d
        for slug, (ad, kisa) in zip(_S, liste):
            tur, tr_ad = tr[slug]
            ceviri[d]['ad'].setdefault(tr_ad, ad)
            ceviri[d]['kisa'].setdefault(f'{tur}/{slug}', kisa)


# Yeni çizimlerden bulmaca sayfaları: sayılarla boyama ve noktaları birleştir (aramada iyi giden türler).
def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


BULMACA = {
    'noktalari-birlestir': [
        _n('pizza', 'Pizza', 12, 'ye', [0], [1, 3, 4], 'bir dilim pizza.'),
        _n('kuyruklu-yildiz', 'Kuyruklu yıldız', 14, 'e', [4], [0, 1, 2, 3, 5], 'bir kuyruklu yıldız.'),
        _n('tac', 'Taç', 16, 'ya', [1], [0, 2, 3, 4, 5], 'bir taç.'),
        _n('gitar', 'Gitar', 18, 'e', [0], [1, 2, 3, 4, 5, 6], 'bir gitar.'),
    ],
    'sayilarla-boyama': [
        _s('donut', 'Donut', [7, 8, None, None], 'pembe sırlı donut.'),
        _s('gezegen', 'Halkalı gezegen', [None, 9, 5, 6, None, 5], 'mor gezegen.'),
        _s('uzayli', 'Uzaylı', [None, 2, 4, 4, 4, None, 4, None, None], 'yeşil uzaylı.'),
        _s('dondurma', 'Dondurma', [5, None, 8, 7, 2, 1, None], 'üç toplu dondurma.'),
        _s('tac', 'Taç', [1, 2, None, 2, 3, None], 'taşlı taç.'),
        _s('sato', 'Şato', [4, 9, 1, 3, 9, 1, None, 2], 'masal şatosu.'),
    ],
}


def bulmaca_ekle(turler):
    """Bulmaca türlerinin sonuna (günlük partilerden sonra) yeni sayfaları ekler."""
    for t in turler:
        var = {o[0] for o in t['ogeler']}
        t['ogeler'] = t['ogeler'] + [o for o in BULMACA.get(t['slug'], []) if o[0] not in var]
