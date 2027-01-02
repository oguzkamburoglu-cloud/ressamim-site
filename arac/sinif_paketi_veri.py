"""Sınıf paketleri: metinler ve paket tarifleri (Oguz, 17 Ara 2026: "sınıf paketlerini sen hazırla ve siteye ekle").

Her paket bir yaş grubu ve tema için 20 dilsiz A4 sayfayı tek PDF'de toplar. Sayfalar mevcut etkinliklerden seçilir:
her grubun İLK öğeleri alınır (günlük partiler sona eklendiği için paket içeriği değişmez, PDF yeniden çizilmez).
Üretici: arac/sinif_paketi.py (etkinlik.py sonunda da çalışır). Sayfalar /sinif-paketleri/ (tr) ve /<dil>/<KOK[dil]>/.
"""
import html
import re

KLASOR = 'sinif-paketleri'
DILLER = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']
KOK = {'tr': KLASOR, 'en': 'classroom-packs', 'es': 'paquetes-para-el-aula', 'fr': 'packs-pour-la-classe',
       'pt': 'pacotes-para-sala-de-aula', 'ru': 'nabory-dlya-klassa', 'zh': 'classroom-packs', 'hi': 'classroom-packs',
       'bn': 'classroom-packs', 'ar': 'classroom-packs', 'ur': 'classroom-packs'}
SAYFA = 20

# (tür, grup ya da None, kaç sayfa, kaçıncı öğeden başlanır)
PAKETLER = [
    {'slug': 'hayvanlar-3-5', 'en': 'animals-ages-3-5', 'yas': 0, 'tarif': [
        ('hayvan-boyama', 'evcil', 5, 0), ('hayvan-boyama', 'deniz', 3, 0), ('hayvan-boyama', 'kuslar', 3, 0),
        ('noktalari-birlestir', 't-hayvan', 3, 0), ('sayilarla-boyama', 't-hayvan', 3, 0), ('labirent', 'kolay', 3, 0)]},
    {'slug': 'tasitlar-3-5', 'en': 'vehicles-ages-3-5', 'yas': 0, 'tarif': [
        ('tasit-boyama', 'karada', 5, 0), ('tasit-boyama', 'is', 3, 0), ('tasit-boyama', 'havada', 3, 0),
        ('noktalari-birlestir', 't-tasit', 3, 0), ('sayilarla-boyama', 't-tasit', 3, 0), ('labirent', 'kolay', 3, 3)]},
    {'slug': 'meyve-sebze-3-5', 'en': 'fruit-and-vegetables-ages-3-5', 'yas': 0, 'tarif': [
        ('meyve-sebze-boyama', 'meyveler', 6, 0), ('meyve-sebze-boyama', 'sebzeler', 5, 0),
        ('noktalari-birlestir', 't-meyve', 3, 0), ('sayilarla-boyama', 't-meyve', 3, 0), ('labirent', 'kolay', 3, 6)]},
    {'slug': 'kis-3-5', 'en': 'winter-ages-3-5', 'yas': 0, 'tarif': [
        ('kis-boyama', 'kar', 5, 0), ('kis-boyama', 'yilbasi', 3, 0), ('kis-boyama', 'kis-doga', 3, 0),
        ('noktalari-birlestir', 't-kis', 3, 0), ('sayilarla-boyama', 't-kis', 3, 0), ('labirent', 'kolay', 3, 9)]},
    {'slug': 'lezzetli-yiyecekler-3-5', 'en': 'yummy-food-ages-3-5', 'yas': 0, 'tarif': [
        ('yiyecek-boyama', 'yiyecek', 8, 0), ('meyve-sebze-boyama', 'meyveler', 5, 10), ('noktalari-birlestir', 't-yiyecek', 1, 0),
        ('noktalari-birlestir', 't-meyve', 2, 5), ('sayilarla-boyama', 't-yiyecek', 2, 0), ('labirent', 'kolay', 2, 6)]},
    {'slug': 'dinozorlar-5-7', 'en': 'dinosaurs-ages-5-7', 'yas': 1, 'tarif': [
        ('dinozor-boyama', 'dino-tur', 4, 0), ('dinozor-boyama', 'dino-dunya', 4, 0), ('dinozor-boyama', 'dino-oyun', 4, 0),
        ('noktalari-birlestir', 't-dinozor', 2, 0), ('adim-adim-cizim', 't-dinozor', 3, 0), ('mandala-boyama', 'kolay', 3, 0)]},
    {'slug': 'cicekler-bahce-5-7', 'en': 'flowers-and-garden-ages-5-7', 'yas': 1, 'tarif': [
        ('cicek-boyama', 'cicekler', 5, 0), ('cicek-boyama', 'bahce', 3, 0), ('cicek-boyama', 'cicekli', 3, 0),
        ('noktalari-birlestir', 't-cicek', 3, 0), ('adim-adim-cizim', 't-cicek', 3, 0), ('mandala-boyama', 'kolay', 3, 3)]},
    {'slug': 'hayvan-cizmeyi-ogren-5-7', 'en': 'learn-to-draw-animals-ages-5-7', 'yas': 1, 'tarif': [
        ('adim-adim-cizim', 't-hayvan', 10, 0), ('noktalari-birlestir', 't-hayvan', 5, 3), ('sayilarla-boyama', 't-hayvan', 5, 3)]},
    {'slug': 'uzay-masal-muzik-5-7', 'en': 'space-stories-music-ages-5-7', 'yas': 1, 'tarif': [
        ('uzay-boyama', None, 6, 0), ('masal-boyama', None, 6, 0), ('muzik-aletleri-boyama', None, 6, 0),
        ('noktalari-birlestir', 't-uzay', 1, 0), ('noktalari-birlestir', 't-masal', 1, 0)]},
    {'slug': 'deniz-dunyasi-5-7', 'en': 'ocean-and-boats-ages-5-7', 'yas': 1, 'tarif': [
        ('hayvan-boyama', 'deniz', 8, 3), ('tasit-boyama', 'denizde', 6, 0), ('labirent', 'orta', 1, 11), ('labirent', 'orta', 1, 23), ('labirent', 'orta', 1, 34),
        ('mandala-boyama', 'kolay', 3, 6)]},
    {'slug': 'kuslar-bocekler-5-7', 'en': 'birds-and-bugs-ages-5-7', 'yas': 1, 'tarif': [
        ('hayvan-boyama', 'kuslar', 8, 0), ('hayvan-boyama', 'bocekler', 6, 0), ('noktalari-birlestir', 't-hayvan', 2, 10),
        ('sayilarla-boyama', 't-hayvan', 2, 5), ('simetri-tamamlama', 't-hayvan', 2, 8)]},
    {'slug': 'vahsi-hayvanlar-5-7', 'en': 'wild-animals-ages-5-7', 'yas': 1, 'tarif': [
        ('hayvan-boyama', 'vahsi', 10, 0), ('adim-adim-cizim', 't-hayvan', 4, 20), ('noktalari-birlestir', 't-hayvan', 2, 16),
        ('sayilarla-boyama', 't-hayvan', 2, 10), ('labirent', 'orta', 2, 45)]},
    {'slug': 'mandala-atolyesi-7-12', 'en': 'mandala-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('mandala-boyama', 'orta', 8, 0), ('mandala-boyama', 'zor', 12, 0)]},
    {'slug': 'labirent-ustasi-7-12', 'en': 'maze-master-ages-7-12', 'yas': 2, 'tarif': [
        ('labirent', 'zor', 10, 0), ('labirent', 'en-zor', 10, 0)]},
    {'slug': 'simetri-7-12', 'en': 'symmetry-drawing-ages-7-12', 'yas': 2, 'tarif': [
        ('simetri-tamamlama', 't-hayvan', 6, 0), ('simetri-tamamlama', 't-kis', 4, 0), ('simetri-tamamlama', 't-tasit', 4, 0),
        ('simetri-tamamlama', 't-meyve', 3, 0), ('simetri-tamamlama', 't-cicek', 3, 0)]},
    {'slug': 'adim-adim-cizim-atolyesi-7-12', 'en': 'step-by-step-drawing-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('adim-adim-cizim', 't-tasit', 6, 0), ('adim-adim-cizim', 't-kis', 5, 0), ('adim-adim-cizim', 't-cicek', 5, 3),
        ('adim-adim-cizim', 't-meyve', 4, 0)]},
    {'slug': 'kis-atolyesi-7-12', 'en': 'winter-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('kis-boyama', 'kar', 4, 12), ('simetri-tamamlama', 't-kis', 4, 6), ('adim-adim-cizim', 't-kis', 4, 6),
        ('mandala-boyama', 'zor', 4, 14), ('labirent', 'zor', 4, 12)]},    {'slug': 'tasitlar-5-7', 'en': 'vehicles-ages-5-7', 'yas': 1, 'tarif': [
        ('tasit-boyama', 'rayli', 4, 0), ('tasit-boyama', 'havada', 3, 3), ('tasit-boyama', 'karada', 4, 5),
        ('adim-adim-cizim', 't-tasit', 4, 6), ('noktalari-birlestir', 't-tasit', 2, 3), ('sayilarla-boyama', 't-tasit', 3, 3)]},
    {'slug': 'cicekler-bocekler-3-5', 'en': 'flowers-and-bugs-ages-3-5', 'yas': 0, 'tarif': [
        ('cicek-boyama', 'cicekler', 6, 20), ('cicek-boyama', 'bahce', 3, 10), ('hayvan-boyama', 'bocekler', 2, 10),
        ('noktalari-birlestir', 't-cicek', 3, 5), ('sayilarla-boyama', 't-cicek', 3, 0), ('labirent', 'kolay', 3, 12)]},
    {'slug': 'hayvan-atolyesi-7-12', 'en': 'animal-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('hayvan-boyama', 'vahsi', 3, 40), ('simetri-tamamlama', 't-hayvan', 5, 10), ('adim-adim-cizim', 't-hayvan', 5, 30),
        ('sayilarla-boyama', 't-hayvan', 4, 14), ('noktalari-birlestir', 't-hayvan', 3, 26)]},
    {'slug': 'meyve-sebze-atolyesi-5-7', 'en': 'fruit-and-vegetable-studio-ages-5-7', 'yas': 1, 'tarif': [
        ('meyve-sebze-boyama', 'meyveler', 5, 20), ('meyve-sebze-boyama', 'sebzeler', 4, 8), ('adim-adim-cizim', 't-meyve', 4, 6),
        ('simetri-tamamlama', 't-meyve', 3, 5), ('noktalari-birlestir', 't-meyve', 2, 10), ('sayilarla-boyama', 't-meyve', 2, 6)]},
    {'slug': 'deniz-hayvanlari-3-5', 'en': 'sea-animals-ages-3-5', 'yas': 0, 'tarif': [
        ('hayvan-boyama', 'deniz', 8, 11), ('tasit-boyama', 'denizde', 4, 6), ('labirent', 'kolay', 4, 15),
        ('mandala-boyama', 'kolay', 4, 9)]},
    {'slug': 'dinozor-atolyesi-7-12', 'en': 'dinosaur-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('dinozor-boyama', 'dino-meslek', 8, 0), ('dinozor-boyama', 'dino-oyun', 4, 12),
        ('adim-adim-cizim', 't-dinozor', 4, 3), ('labirent', 'zor', 4, 24)]},
    {'slug': 'tasit-atolyesi-7-12', 'en': 'vehicle-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('tasit-boyama', 'is', 5, 20), ('tasit-boyama', 'denizde', 4, 20), ('tasit-boyama', 'havada', 3, 20),
        ('adim-adim-cizim', 't-tasit', 4, 20), ('simetri-tamamlama', 't-tasit', 2, 10), ('labirent', 'zor', 2, 40)]},
    {'slug': 'cicek-atolyesi-7-12', 'en': 'flower-studio-ages-7-12', 'yas': 2, 'tarif': [
        ('cicek-boyama', 'cicekli', 5, 20), ('cicek-boyama', 'cicekler', 4, 40), ('adim-adim-cizim', 't-cicek', 4, 10),
        ('simetri-tamamlama', 't-cicek', 3, 10), ('sayilarla-boyama', 't-cicek', 2, 10), ('mandala-boyama', 'zor', 2, 30)]},
    {'slug': 'kus-bahcesi-3-5', 'en': 'bird-garden-ages-3-5', 'yas': 0, 'tarif': [
        ('hayvan-boyama', 'kuslar', 11, 20), ('noktalari-birlestir', 't-hayvan', 3, 30), ('sayilarla-boyama', 't-hayvan', 3, 20),
        ('labirent', 'kolay', 3, 20)]},
]

_SIRA = DILLER


def _d(*metinler):
    return dict(zip(_SIRA, metinler))


# 3–5 yaş paketlerinin ortak kuyruğu
_KUYRUK = _d('; kolay labirent, noktaları birleştir ve sayılarla boyama.',
             ', plus easy mazes, dot-to-dots and color by number.',
             ', con laberintos fáciles, unir puntos y colorear por números.',
             ', avec labyrinthes faciles, points à relier et coloriages magiques.',
             ', com labirintos fáceis, ligar pontos e pintar por números.',
             ', а также лёгкие лабиринты, точки и раскраски по номерам.',
             '，还有简单迷宫、连点成画和数字填色。',
             ', साथ में आसान भूलभुलैया, बिंदु जोड़ो और संख्या से रंग भरो।',
             ', সঙ্গে সহজ গোলকধাঁধা, বিন্দু মেলাও ও সংখ্যা দেখে রং।',
             '، مع متاهات سهلة وتوصيل النقاط والتلوين بالأرقام.',
             '، ساتھ میں آسان بھول بھلیاں، نقطے ملاؤ اور نمبر سے رنگ۔')


def _k(*konular):
    return {d: k + _KUYRUK[d] for d, k in zip(_SIRA, konular)}


METIN = {
    'kus-bahcesi-3-5': (
        _d('Kuş bahçesi', 'Bird Garden', 'Jardín de pájaros', 'Jardin des oiseaux', 'Jardim dos pássaros',
           'Птичий сад', '鸟儿花园', 'पक्षियों का बगीचा', 'পাখির বাগান', 'حديقة الطيور', 'پرندوں کا باغ'),
        _k('Büyük ve kolay kuş boyamaları', 'Big, easy birds to color', 'Pájaros grandes y fáciles para colorear',
           'Grands oiseaux faciles à colorier', 'Pássaros grandes e fáceis para colorir', 'Большие простые раскраски с птицами',
           '大而简单的鸟儿涂色', 'बड़े और आसान पक्षी रंगो', 'বড় আর সহজ পাখি রং করো', 'طيور كبيرة وسهلة للتلوين',
           'بڑے اور آسان پرندے رنگو')),
    'cicek-atolyesi-7-12': (
        _d('Çiçek atölyesi', 'Flower Studio', 'Taller de flores', 'Atelier fleurs', 'Oficina de flores',
           'Цветочная мастерская', '花朵画室', 'फूलों की कार्यशाला', 'ফুলের কর্মশালা', 'ورشة الزهور', 'پھولوں کی ورکشاپ'),
        _d('Çiçekli hayvan ve taşıt boyamaları, çiçek çeşitleri, adım adım çiçek çizimi, çiçek simetrisi, sayılarla boyama ve zor mandalalar.',
           'Flowery animals and vehicles and many kinds of flowers to color, step-by-step flower drawing, flower symmetry, color by number and hard mandalas.',
           'Animales y vehículos con flores y muchas clases de flores para colorear, dibujo de flores paso a paso, simetría de flores, colorear por números y mandalas difíciles.',
           'Coloriages d’animaux et de véhicules fleuris et de nombreuses fleurs, dessin de fleurs étape par étape, symétrie de fleurs, coloriages magiques et mandalas difficiles.',
           'Animais e veículos floridos e muitos tipos de flores para colorir, desenho de flores passo a passo, simetria de flores, pintar por números e mandalas difíceis.',
           'Раскраски с цветочными зверями и машинами и разными цветами, пошаговое рисование цветов, цветочная симметрия, раскраски по номерам и сложные мандалы.',
           '带花的动物和交通工具、各种花朵涂色，分步画花，花朵对称补画，数字填色和较难的曼陀罗。',
           'फूलों वाले जानवर और वाहन तथा कई तरह के फूल रंगो, क़दम-दर-क़दम फूल बनाओ, फूलों की समरूपता, संख्या से रंग भरो और कठिन मंडला।',
           'ফুলেল প্রাণী আর যানবাহন ও নানা রকম ফুল রং করো, ধাপে ধাপে ফুল আঁকো, ফুলের প্রতিসাম্য, সংখ্যা দেখে রং আর কঠিন মণ্ডলা।',
           'حيوانات ومركبات مزينة بالزهور وأنواع كثيرة من الزهور للتلوين، ورسم الزهور خطوة بخطوة، وتماثل الزهور، والتلوين بالأرقام، ومندالات صعبة.',
           'پھولوں والے جانور اور گاڑیاں اور کئی طرح کے پھول رنگو، قدم بہ قدم پھول بناؤ، پھولوں کی ہم آہنگی، نمبر سے رنگ اور مشکل منڈلا۔')),
    'tasit-atolyesi-7-12': (
        _d('Taşıt atölyesi', 'Vehicle Studio', 'Taller de vehículos', 'Atelier véhicules', 'Oficina de veículos',
           'Мастерская транспорта', '交通工具画室', 'वाहन कार्यशाला', 'যানবাহনের কর্মশালা', 'ورشة المركبات', 'گاڑیوں کی ورکشاپ'),
        _d('İş makineleri, gemiler ve uçan taşıt boyamaları, adım adım taşıt çizimi, taşıt simetrisi ve zor labirentler.',
           'Work machines, ships and flying vehicles to color, step-by-step vehicle drawing, vehicle symmetry and hard mazes.',
           'Máquinas de trabajo, barcos y vehículos voladores para colorear, dibujo de vehículos paso a paso, simetría de vehículos y laberintos difíciles.',
           'Coloriages d’engins, de bateaux et de véhicules volants, dessin de véhicules étape par étape, symétrie de véhicules et labyrinthes difficiles.',
           'Máquinas de trabalho, navios e veículos voadores para colorir, desenho de veículos passo a passo, simetria de veículos e labirintos difíceis.',
           'Раскраски со строительной техникой, кораблями и летающим транспортом, пошаговое рисование транспорта, симметрия и сложные лабиринты.',
           '工程车、船和飞行器涂色，分步画交通工具，交通工具对称补画和较难的迷宫。',
           'काम की मशीनें, जहाज़ और उड़ने वाले वाहन रंगो, क़दम-दर-क़दम वाहन बनाओ, वाहन समरूपता और कठिन भूलभुलैया।',
           'কাজের যন্ত্র, জাহাজ আর উড়ন্ত যান রং করো, ধাপে ধাপে যানবাহন আঁকো, যানবাহনের প্রতিসাম্য আর কঠিন গোলকধাঁধা।',
           'آلات العمل والسفن والمركبات الطائرة للتلوين، ورسم المركبات خطوة بخطوة، وتماثل المركبات، ومتاهات صعبة.',
           'کام کی مشینیں، جہاز اور اڑنے والی گاڑیاں رنگو، قدم بہ قدم گاڑیاں بناؤ، گاڑیوں کی ہم آہنگی اور مشکل بھول بھلیاں۔')),
    'dinozor-atolyesi-7-12': (
        _d('Dinozor atölyesi', 'Dinosaur Studio', 'Taller de dinosaurios', 'Atelier dinosaures', 'Oficina de dinossauros',
           'Мастерская динозавров', '恐龙画室', 'डायनासोर कार्यशाला', 'ডাইনোসরের কর্মশালা', 'ورشة الديناصورات', 'ڈائنوسار ورکشاپ'),
        _d('Meslek sahibi ve oyun oynayan dinozor boyamaları, adım adım dinozor çizimi ve zor labirentler.',
           'Dinosaurs at work and at play to color, step-by-step dinosaur drawing and hard mazes.',
           'Dinosaurios trabajando y jugando para colorear, dibujo de dinosaurios paso a paso y laberintos difíciles.',
           'Coloriages de dinosaures au travail et au jeu, dessin de dinosaures étape par étape et labyrinthes difficiles.',
           'Dinossauros trabalhando e brincando para colorir, desenho de dinossauros passo a passo e labirintos difíceis.',
           'Раскраски с динозаврами за работой и в игре, пошаговое рисование динозавров и сложные лабиринты.',
           '工作和玩耍的恐龙涂色、分步画恐龙和较难的迷宫。',
           'काम करते और खेलते डायनासोर रंगो, क़दम-दर-क़दम डायनासोर बनाओ और कठिन भूलभुलैया।',
           'কাজ করা আর খেলা করা ডাইনোসর রং করো, ধাপে ধাপে ডাইনোসর আঁকো আর কঠিন গোলকধাঁধা।',
           'ديناصورات تعمل وتلعب للتلوين، ورسم الديناصورات خطوة بخطوة، ومتاهات صعبة.',
           'کام کرتے اور کھیلتے ڈائنوسار رنگو، قدم بہ قدم ڈائنوسار بناؤ اور مشکل بھول بھلیاں۔')),
    'deniz-hayvanlari-3-5': (
        _d('Deniz hayvanları', 'Sea Animals', 'Animales del mar', 'Animaux de la mer', 'Animais do mar',
           'Морские животные', '海洋动物', 'समुद्री जानवर', 'সমুদ্রের প্রাণী', 'حيوانات البحر', 'سمندری جانور'),
        _d('Büyük ve kolay deniz hayvanı boyamaları, denizdeki tekneler, kolay labirentler ve kolay mandalalar.',
           'Big, easy sea animal pictures to color, boats at sea, easy mazes and easy mandalas.',
           'Animales del mar grandes y fáciles para colorear, barcos en el mar, laberintos fáciles y mandalas fáciles.',
           'Grands coloriages faciles d’animaux marins, bateaux en mer, labyrinthes faciles et mandalas faciles.',
           'Animais do mar grandes e fáceis para colorir, barcos no mar, labirintos fáceis e mandalas fáceis.',
           'Большие простые раскраски с морскими животными, лодки в море, лёгкие лабиринты и простые мандалы.',
           '大而简单的海洋动物涂色、海上的小船、简单迷宫和简单曼陀罗。',
           'बड़े और आसान समुद्री जानवरों के चित्र रंगो, समुद्र में नावें, आसान भूलभुलैया और आसान मंडला।',
           'বড় আর সহজ সমুদ্রের প্রাণীর ছবি রং করো, সমুদ্রে নৌকা, সহজ গোলকধাঁধা আর সহজ মণ্ডলা।',
           'حيوانات بحرية كبيرة وسهلة للتلوين، وقوارب في البحر، ومتاهات سهلة وماندالا سهلة.',
           'بڑے اور آسان سمندری جانور رنگو، سمندر میں کشتیاں، آسان بھول بھلیاں اور آسان منڈلا۔')),
    'meyve-sebze-atolyesi-5-7': (
        _d('Meyve ve sebze atölyesi', 'Fruit and Vegetable Studio', 'Taller de frutas y verduras', 'Atelier fruits et légumes',
           'Oficina de frutas e legumes', 'Мастерская фруктов и овощей', '水果蔬菜画室', 'फल और सब्ज़ी कार्यशाला',
           'ফল আর সবজির কর্মশালা', 'ورشة الفواكه والخضروات', 'پھلوں اور سبزیوں کی ورکشاپ'),
        _d('Meyve ve sebze boyamaları, adım adım meyve çizimi, meyve simetrisi, noktaları birleştir ve sayılarla boyama.',
           'Fruit and vegetable pictures to color, step-by-step fruit drawing, fruit symmetry, dot-to-dots and color by number.',
           'Frutas y verduras para colorear, dibujo paso a paso de frutas, simetría de frutas, unir puntos y colorear por números.',
           'Coloriages de fruits et légumes, dessin de fruits étape par étape, symétrie, points à relier et coloriages magiques.',
           'Frutas e legumes para colorir, desenho passo a passo de frutas, simetria de frutas, ligar pontos e pintura por números.',
           'Раскраски с фруктами и овощами, пошаговое рисование фруктов, симметрия, соединение точек и раскраски по номерам.',
           '水果蔬菜涂色，分步画水果，水果对称补画，连点成画和数字涂色。',
           'फल और सब्ज़ियों के चित्र रंगो, क़दम-दर-क़दम फल बनाओ, फलों की समरूपता, बिंदु जोड़ो और संख्या से रंग।',
           'ফল আর সবজির ছবি রং করো, ধাপে ধাপে ফল আঁকো, ফলের প্রতিসাম্য, বিন্দু মেলাও আর সংখ্যা দেখে রং।',
           'فواكه وخضروات للتلوين، ورسم الفواكه خطوة بخطوة، وتماثل الفواكه، وتوصيل النقاط والتلوين بالأرقام.',
           'پھل اور سبزیاں رنگو، قدم بہ قدم پھل بناؤ، پھلوں کی تشاکل، نقطے ملاؤ اور نمبر سے رنگ۔')),
    'hayvan-atolyesi-7-12': (
        _d('Hayvan atölyesi', 'Animal Studio', 'Taller de animales', 'Atelier des animaux', 'Oficina de animais',
           'Мастерская животных', '动物画室', 'जानवरों की कार्यशाला', 'প্রাণীদের কর্মশালা', 'ورشة الحيوانات', 'جانوروں کی ورکشاپ'),
        _d('Ayrıntılı vahşi hayvan boyamaları, hayvan simetrisi ve adım adım hayvan çizimi, sayılarla boyama ve noktaları birleştir.',
           'Detailed wild animal pictures to color, animal symmetry and step-by-step animal drawing, color by number and dot-to-dots.',
           'Animales salvajes detallados para colorear, simetría y dibujo paso a paso de animales, colorear por números y unir puntos.',
           'Coloriages détaillés d’animaux sauvages, symétrie et dessin étape par étape d’animaux, coloriages magiques et points à relier.',
           'Animais selvagens detalhados para colorir, simetria e desenho passo a passo de animais, pintura por números e ligar pontos.',
           'Подробные раскраски с дикими животными, симметрия и пошаговое рисование животных, раскраски по номерам и соединение точек.',
           '细节丰富的野生动物涂色，动物对称补画和分步绘画，数字涂色和连点成画。',
           'बारीक जंगली जानवरों के चित्र रंगो, जानवरों की समरूपता और क़दम-दर-क़दम चित्र, संख्या से रंग और बिंदु जोड़ो।',
           'বিস্তারিত বন্য প্রাণীর ছবি রং করো, প্রাণীর প্রতিসাম্য আর ধাপে ধাপে আঁকা, সংখ্যা দেখে রং আর বিন্দু মেলাও।',
           'حيوانات برية مفصلة للتلوين، وتماثل الحيوانات ورسمها خطوة بخطوة، والتلوين بالأرقام وتوصيل النقاط.',
           'تفصیلی جنگلی جانور رنگو، جانوروں کی تشاکل اور قدم بہ قدم ڈرائنگ، نمبر سے رنگ اور نقطے ملاؤ۔')),
    'tasitlar-5-7': (
        _d('Taşıtlar', 'Vehicles', 'Vehículos', 'Véhicules', 'Veículos', 'Транспорт', '交通工具', 'वाहन', 'যানবাহন',
           'وسائل النقل', 'سواریاں'),
        _d('Tren, uçak ve kara taşıtı boyamaları, adım adım taşıt çizimi, noktaları birleştir ve sayılarla boyama.',
           'Trains, planes and road vehicles to color, step-by-step vehicle drawing, dot-to-dots and color by number.',
           'Trenes, aviones y vehículos de carretera para colorear, dibujo de vehículos paso a paso, unir puntos y colorear por números.',
           'Trains, avions et véhicules routiers à colorier, dessin de véhicules étape par étape, points à relier et coloriages magiques.',
           'Trens, aviões e veículos de estrada para colorir, desenho de veículos passo a passo, ligar pontos e pintar por números.',
           'Поезда, самолёты и машины для раскрашивания, пошаговое рисование транспорта, точки и раскраски по номерам.',
           '火车、飞机和汽车涂色，分步画交通工具，连点成画和数字填色。',
           'रेलगाड़ी, हवाई जहाज़ और सड़क के वाहन रंगो, क़दम-दर-क़दम वाहन बनाना, बिंदु जोड़ो और संख्या से रंग भरो।',
           'ট্রেন, উড়োজাহাজ আর রাস্তার গাড়ি রং করো, ধাপে ধাপে যানবাহন আঁকা, বিন্দু মেলাও আর সংখ্যা দেখে রং।',
           'قطارات وطائرات وسيارات للتلوين، ورسم وسائل النقل خطوة بخطوة، وتوصيل النقاط والتلوين بالأرقام.',
           'ریل گاڑیاں، ہوائی جہاز اور سڑک کی سواریاں رنگو، قدم بہ قدم سواریاں بناؤ، نقطے ملاؤ اور نمبر سے رنگ۔')),
    'kis-atolyesi-7-12': (
        _d('Kış atölyesi', 'Winter Studio', 'Taller de invierno', 'Atelier d’hiver', 'Oficina de inverno',
           'Зимняя мастерская', '冬季画室', 'सर्दियों की कार्यशाला', 'শীতের কর্মশালা', 'ورشة الشتاء', 'سردیوں کی ورکشاپ'),
        _d('Kar ve kış boyamaları, kış temalı simetri ve adım adım çizim, zor mandalalar ve zor labirentler.',
           'Snow and winter pictures to color, winter symmetry and step-by-step drawing, hard mandalas and hard mazes.',
           'Dibujos de nieve e invierno para colorear, simetría y dibujo paso a paso de invierno, mandalas difíciles y laberintos difíciles.',
           'Coloriages de neige et d’hiver, symétrie et dessin étape par étape sur l’hiver, mandalas difficiles et labyrinthes difficiles.',
           'Desenhos de neve e inverno para colorir, simetria e desenho passo a passo de inverno, mandalas difíceis e labirintos difíceis.',
           'Снежные и зимние раскраски, зимняя симметрия и пошаговое рисование, сложные мандалы и сложные лабиринты.',
           '冰雪和冬天涂色，冬季对称补画和分步绘画，难度较高的曼陀罗和迷宫。',
           'बर्फ़ और सर्दी के चित्र रंगो, सर्दी वाली समरूपता और क़दम-दर-क़दम चित्र, कठिन मंडला और कठिन भूलभुलैया।',
           'বরফ আর শীতের ছবি রং করো, শীতের প্রতিসাম্য আর ধাপে ধাপে আঁকা, কঠিন মণ্ডলা আর কঠিন গোলকধাঁধা।',
           'رسوم الثلج والشتاء للتلوين، وتناظر ورسم خطوة بخطوة عن الشتاء، وماندالا صعبة ومتاهات صعبة.',
           'برف اور سردیوں کی تصویریں رنگو، سردیوں کی تشاکل اور قدم بہ قدم تصویر، مشکل منڈلا اور مشکل بھول بھلیاں۔')),
    'vahsi-hayvanlar-5-7': (
        _d('Vahşi hayvanlar', 'Wild Animals', 'Animales salvajes', 'Animaux sauvages', 'Animais selvagens',
           'Дикие животные', '野生动物', 'जंगली जानवर', 'বন্য প্রাণী', 'الحيوانات البرية', 'جنگلی جانور'),
        _d('Savan, orman ve kutup hayvanı boyamaları, adım adım hayvan çizimi, noktaları birleştir, sayılarla boyama ve orta labirentler.',
           'Savanna, forest and polar animals to color, step-by-step animal drawing, dot-to-dots, color by number and medium mazes.',
           'Animales de la sabana, el bosque y los polos para colorear, dibujo de animales paso a paso, unir puntos, colorear por números y laberintos medios.',
           'Animaux de la savane, de la forêt et des pôles à colorier, dessin d’animaux étape par étape, points à relier, coloriages magiques et labyrinthes moyens.',
           'Animais da savana, da floresta e dos polos para colorir, desenho de animais passo a passo, ligar pontos, pintar por números e labirintos médios.',
           'Животные саванны, леса и полюсов для раскрашивания, пошаговое рисование животных, точки, раскраски по номерам и лабиринты средней сложности.',
           '草原、森林和极地动物涂色，分步画动物，连点成画、数字填色和中等迷宫。',
           'सवाना, जंगल और ध्रुवों के जानवर रंगो, क़दम-दर-क़दम जानवर बनाना, बिंदु जोड़ो, संख्या से रंग और मध्यम भूलभुलैया।',
           'সাভানা, বন আর মেরু অঞ্চলের প্রাণী রং করো, ধাপে ধাপে প্রাণী আঁকা, বিন্দু মেলাও, সংখ্যা দেখে রং ও মাঝারি গোলকধাঁধা।',
           'حيوانات السافانا والغابة والقطبين للتلوين، ورسم الحيوانات خطوة بخطوة، وتوصيل النقاط، والتلوين بالأرقام، ومتاهات متوسطة.',
           'سوانا، جنگل اور قطبی جانور رنگو، قدم بہ قدم جانور بنانا، نقطے ملاؤ، نمبر سے رنگ اور درمیانی بھول بھلیاں۔')),
    'lezzetli-yiyecekler-3-5': (
        _d('Lezzetli yiyecekler', 'Yummy Food', 'Comida rica', 'Miam, à table !', 'Comidinhas gostosas', 'Вкусная еда',
           '美味食物', 'स्वादिष्ट खाना', 'মজার খাবার', 'أطعمة لذيذة', 'مزے دار کھانے'),
        _k('Pasta, pizza, dondurma ve meyve boyamaları', 'Cakes, pizza, ice cream and fruit to color',
           'Pasteles, pizza, helados y frutas para colorear', 'Gâteaux, pizza, glaces et fruits à colorier',
           'Bolos, pizza, sorvete e frutas para colorir', 'Торты, пицца, мороженое и фрукты для раскрашивания',
           '蛋糕、披萨、冰淇淋和水果涂色', 'केक, पिज़्ज़ा, आइसक्रीम और फल रंगो', 'কেক, পিৎজা, আইসক্রিম আর ফল রং করো',
           'كعك وبيتزا وبوظة وفواكه للتلوين', 'کیک، پیزا، آئس کریم اور پھل رنگو')),
    'kuslar-bocekler-5-7': (
        _d('Kuşlar ve böcekler', 'Birds & Bugs', 'Aves e insectos', 'Oiseaux et petites bêtes', 'Aves e insetos',
           'Птицы и насекомые', '鸟和昆虫', 'पक्षी और कीड़े', 'পাখি ও পোকামাকড়', 'الطيور والحشرات', 'پرندے اور کیڑے'),
        _d('Kuş ve böcek boyamaları, hayvanlı noktaları birleştir, sayılarla boyama ve simetri tamamlama.',
           'Birds and bugs to color, plus animal dot-to-dots, color by number and symmetry drawing.',
           'Aves e insectos para colorear, con unir puntos, colorear por números y simetría de animales.',
           'Oiseaux et petites bêtes à colorier, avec points à relier, coloriages magiques et symétrie d’animaux.',
           'Aves e insetos para colorir, com ligar pontos, pintar por números e simetria de animais.',
           'Птицы и насекомые для раскрашивания, а также точки, раскраски по номерам и симметрия с животными.',
           '鸟和昆虫涂色，还有动物连点成画、数字填色和对称画。',
           'पक्षी और कीड़े रंगो, साथ में जानवरों वाले बिंदु जोड़ो, संख्या से रंग और समरूपता।',
           'পাখি ও পোকামাকড় রং করো, সঙ্গে প্রাণীর বিন্দু মেলাও, সংখ্যা দেখে রং ও প্রতিসাম্য।',
           'طيور وحشرات للتلوين، مع توصيل النقاط والتلوين بالأرقام وإكمال التناظر للحيوانات.',
           'پرندے اور کیڑے رنگو، ساتھ میں جانوروں کے نقطے ملاؤ، نمبر سے رنگ اور ہم آہنگی۔')),
    'deniz-dunyasi-5-7': (
        _d('Deniz dünyası', 'Ocean & Boats', 'Mundo marino', 'Le monde de la mer', 'Mundo do mar', 'Морской мир',
           '海洋世界', 'समुद्र की दुनिया', 'সমুদ্রের জগৎ', 'عالم البحر', 'سمندر کی دنیا'),
        _d('Deniz hayvanı ve gemi boyamaları, deniz labirentleri ve kolay mandalalar.',
           'Sea animals and boats to color, ocean mazes and easy mandalas.',
           'Animales marinos y barcos para colorear, laberintos medios y mandalas fáciles.',
           'Animaux marins et bateaux à colorier, labyrinthes moyens et mandalas faciles.',
           'Animais marinhos e barcos para colorir, labirintos médios e mandalas fáceis.',
           'Морские животные и корабли, лабиринты средней сложности и простые мандалы.',
           '海洋动物和船只涂色、中等迷宫和简单曼陀罗。',
           'समुद्री जानवर और नावें रंगो, मध्यम भूलभुलैया और आसान मंडला।',
           'সামুদ্রিক প্রাণী ও নৌকা রং করো, মাঝারি গোলকধাঁধা ও সহজ ম্যান্ডালা।',
           'حيوانات بحرية وقوارب للتلوين، ومتاهات متوسطة، وماندالا سهلة.',
           'سمندری جانور اور کشتیاں رنگو، درمیانی بھول بھلیاں اور آسان منڈلا۔')),
    'hayvanlar-3-5': (
        _d('Hayvan dostlarımız', 'Animal Friends', 'Amigos animales', 'Nos amis les animaux', 'Amigos animais',
           'Друзья-животные', '动物朋友', 'पशु मित्र', 'পশু বন্ধুরা', 'أصدقاؤنا الحيوانات', 'جانور دوست'),
        _k('Evcil hayvan, deniz hayvanı ve kuş boyamaları', 'Pets, sea animals and birds to color',
           'Mascotas, animales marinos y aves para colorear', 'Animaux domestiques, marins et oiseaux à colorier',
           'Animais de estimação, marinhos e aves para colorir', 'Домашние и морские животные, птицы',
           '宠物、海洋动物和鸟类涂色', 'पालतू, समुद्री जानवर और पक्षी रंगो', 'পোষা প্রাণী, সামুদ্রিক প্রাণী ও পাখি রং করো',
           'حيوانات أليفة وبحرية وطيور للتلوين', 'پالتو اور سمندری جانور اور پرندے رنگو')),
    'tasitlar-3-5': (
        _d('Taşıtlar', 'Vehicles', 'Vehículos', 'Véhicules', 'Veículos', 'Транспорт', '交通工具', 'वाहन', 'যানবাহন',
           'وسائل النقل', 'سواریاں'),
        _k('Araba, iş makinesi ve uçak boyamaları', 'Cars, diggers and planes to color',
           'Coches, máquinas y aviones para colorear', 'Voitures, engins et avions à colorier',
           'Carros, máquinas e aviões para colorir', 'Машины, техника и самолёты', '汽车、工程车和飞机涂色',
           'कार, मशीनें और हवाई जहाज़ रंगो', 'গাড়ি, যন্ত্রযান ও উড়োজাহাজ রং করো', 'سيارات وآليات وطائرات للتلوين',
           'گاڑیاں، مشینیں اور ہوائی جہاز رنگو')),
    'meyve-sebze-3-5': (
        _d('Meyve ve sebzeler', 'Fruit & Veggies', 'Frutas y verduras', 'Fruits et légumes', 'Frutas e legumes',
           'Фрукты и овощи', '水果和蔬菜', 'फल और सब्ज़ियाँ', 'ফল ও সবজি', 'فواكه وخضروات', 'پھل اور سبزیاں'),
        _k('Meyve ve sebze boyamaları', 'Fruit and vegetables to color', 'Frutas y verduras para colorear',
           'Fruits et légumes à colorier', 'Frutas e legumes para colorir', 'Фрукты и овощи', '水果和蔬菜涂色',
           'फल और सब्ज़ियाँ रंगो', 'ফল ও সবজি রং করো', 'فواكه وخضروات للتلوين', 'پھل اور سبزیاں رنگو')),
    'cicekler-bocekler-3-5': (
        _d('Çiçekler ve böcekler', 'Flowers and Bugs', 'Flores e insectos', 'Fleurs et petites bêtes', 'Flores e insetos',
           'Цветы и букашки', '花朵和小虫', 'फूल और कीड़े', 'ফুল আর পোকামাকড়', 'الأزهار والحشرات', 'پھول اور کیڑے'),
        _k('Çiçek, bahçe ve böcek boyamaları', 'Flowers, garden and bug pictures to color',
           'Flores, jardín e insectos para colorear', 'Fleurs, jardin et petites bêtes à colorier', 'Flores, jardim e insetos para colorir',
           'Цветы, сад и букашки', '花朵、花园和小虫涂色', 'फूल, बग़ीचा और कीड़े रंगो', 'ফুল, বাগান আর পোকামাকড় রং করো',
           'أزهار وحديقة وحشرات للتلوين', 'پھول، باغ اور کیڑے رنگو')),
    'kis-3-5': (
        _d('Kış eğlencesi', 'Winter Fun', 'Diversión de invierno', 'Joies de l’hiver', 'Diversão de inverno',
           'Зимние забавы', '冬日乐趣', 'सर्दियों की मस्ती', 'শীতের মজা', 'مرح الشتاء', 'سردیوں کا مزہ'),
        _k('Kar, kış ve yılbaşı boyamaları', 'Snow, winter and holiday pictures to color',
           'Nieve, invierno y fiestas para colorear', 'Neige, hiver et fêtes à colorier', 'Neve, inverno e festas para colorir',
           'Снег, зима и праздники', '雪、冬天和节日涂色', 'बर्फ़, सर्दी और त्योहार रंगो', 'বরফ, শীত ও উৎসবের ছবি রং করো',
           'ثلج وشتاء واحتفالات للتلوين', 'برف، سردی اور تہوار رنگو')),
    'dinozorlar-5-7': (
        _d('Dinozorlar', 'Dinosaurs', 'Dinosaurios', 'Dinosaures', 'Dinossauros', 'Динозавры', '恐龙', 'डायनासोर',
           'ডাইনোসর', 'الديناصورات', 'ڈائنوسار'),
        _d('Dinozor boyamaları, adım adım dinozor çizimi, noktalar ve kolay mandalalar.',
           'Dinosaur coloring, step-by-step dinosaur drawing, dot-to-dots and easy mandalas.',
           'Dinosaurios para colorear, dibujo paso a paso, unir puntos y mandalas fáciles.',
           'Dinosaures à colorier, dessin étape par étape, points à relier et mandalas faciles.',
           'Dinossauros para colorir, desenho passo a passo, ligar pontos e mandalas fáceis.',
           'Раскраски с динозаврами, рисование по шагам, точки и простые мандалы.',
           '恐龙涂色、分步画恐龙、连点成画和简单曼陀罗。',
           'डायनासोर रंगना, चरण-दर-चरण चित्र, बिंदु जोड़ो और आसान मंडला।',
           'ডাইনোসর রং, ধাপে ধাপে আঁকা, বিন্দু মেলাও ও সহজ ম্যান্ডালা।',
           'تلوين الديناصورات، والرسم خطوة بخطوة، وتوصيل النقاط، وماندالا سهلة.',
           'ڈائنوسار رنگنا، قدم بہ قدم ڈرائنگ، نقطے ملاؤ اور آسان منڈلا۔')),
    'cicekler-bahce-5-7': (
        _d('Çiçekler ve bahçe', 'Flowers & Garden', 'Flores y jardín', 'Fleurs et jardin', 'Flores e jardim', 'Цветы и сад',
           '花朵与花园', 'फूल और बगीचा', 'ফুল ও বাগান', 'الزهور والحديقة', 'پھول اور باغ'),
        _d('Çiçek ve bahçe boyamaları, adım adım çiçek çizimi, noktalar ve kolay mandalalar.',
           'Flower and garden coloring, step-by-step flower drawing, dot-to-dots and easy mandalas.',
           'Flores y jardines para colorear, dibujo paso a paso, unir puntos y mandalas fáciles.',
           'Fleurs et jardins à colorier, dessin étape par étape, points à relier et mandalas faciles.',
           'Flores e jardins para colorir, desenho passo a passo, ligar pontos e mandalas fáceis.',
           'Раскраски с цветами и садом, рисование по шагам, точки и простые мандалы.',
           '花朵和花园涂色、分步画花、连点成画和简单曼陀罗。',
           'फूल और बगीचा रंगना, चरण-दर-चरण फूल बनाना, बिंदु जोड़ो और आसान मंडला।',
           'ফুল ও বাগান রং, ধাপে ধাপে ফুল আঁকা, বিন্দু মেলাও ও সহজ ম্যান্ডালা।',
           'تلوين الزهور والحدائق، ورسم الزهور خطوة بخطوة، وتوصيل النقاط، وماندالا سهلة.',
           'پھول اور باغ رنگنا، قدم بہ قدم پھول بنانا، نقطے ملاؤ اور آسان منڈلا۔')),
    'hayvan-cizmeyi-ogren-5-7': (
        _d('Hayvan çizmeyi öğren', 'Learn to Draw Animals', 'Aprende a dibujar animales', 'Apprendre à dessiner les animaux',
           'Aprenda a desenhar animais', 'Учимся рисовать животных', '学画动物', 'जानवर बनाना सीखो', 'প্রাণী আঁকা শিখি',
           'تعلّم رسم الحيوانات', 'جانور بنانا سیکھو'),
        _d('Adım adım hayvan çizimleri, noktaları birleştir ve sayılarla boyama.',
           'Step-by-step animal drawings, dot-to-dots and color by number.',
           'Animales dibujados paso a paso, unir puntos y colorear por números.',
           'Animaux dessinés étape par étape, points à relier et coloriages magiques.',
           'Animais desenhados passo a passo, ligar pontos e pintar por números.',
           'Животные по шагам, точки и раскраски по номерам.',
           '分步画动物、连点成画和数字填色。',
           'चरण-दर-चरण जानवर, बिंदु जोड़ो और संख्या से रंग भरो।',
           'ধাপে ধাপে প্রাণী আঁকা, বিন্দু মেলাও ও সংখ্যা দেখে রং।',
           'رسم الحيوانات خطوة بخطوة، وتوصيل النقاط، والتلوين بالأرقام.',
           'قدم بہ قدم جانور، نقطے ملاؤ اور نمبر سے رنگ۔')),
    'uzay-masal-muzik-5-7': (
        _d('Uzay, masal ve müzik', 'Space, Stories & Music', 'Espacio, cuentos y música', 'Espace, contes et musique',
           'Espaço, contos e música', 'Космос, сказки и музыка', '太空、童话和音乐', 'अंतरिक्ष, कहानियाँ और संगीत',
           'মহাকাশ, রূপকথা ও সংগীত', 'الفضاء والحكايات والموسيقى', 'خلا، کہانیاں اور موسیقی'),
        _d('Roketler, masal kahramanları ve müzik aletleriyle hayal gücü sayfaları.',
           'Imagination pages with rockets, fairy-tale heroes and musical instruments.',
           'Páginas de imaginación con cohetes, personajes de cuentos e instrumentos.',
           'Pages d’imagination avec fusées, héros de contes et instruments de musique.',
           'Páginas de imaginação com foguetes, heróis de contos e instrumentos musicais.',
           'Ракеты, сказочные герои и музыкальные инструменты для фантазии.',
           '火箭、童话人物和乐器，激发想象力。',
           'रॉकेट, कहानी के पात्र और वाद्य यंत्रों वाले कल्पना पन्ने।',
           'রকেট, রূপকথার চরিত্র ও বাদ্যযন্ত্র নিয়ে কল্পনার পাতা।',
           'صفحات للخيال فيها صواريخ وأبطال حكايات وآلات موسيقية.',
           'راکٹ، کہانیوں کے کردار اور ساز، تخیل کے صفحے۔')),
    'mandala-atolyesi-7-12': (
        _d('Mandala atölyesi', 'Mandala Studio', 'Taller de mandalas', 'Atelier mandalas', 'Oficina de mandalas',
           'Мастерская мандал', '曼陀罗工作坊', 'मंडला कार्यशाला', 'ম্যান্ডালা কর্মশালা', 'ورشة الماندالا', 'منڈلا ورکشاپ'),
        _d('Orta ve zor seviyede 20 mandala: sabır, simetri ve renk uyumu çalışması.',
           '20 medium and hard mandalas for patience, symmetry and color harmony.',
           '20 mandalas de nivel medio y difícil para trabajar paciencia, simetría y armonía de color.',
           '20 mandalas moyens et difficiles : patience, symétrie et harmonie des couleurs.',
           '20 mandalas de nível médio e difícil para paciência, simetria e harmonia de cores.',
           '20 мандал среднего и сложного уровня: терпение, симметрия и сочетание цветов.',
           '20幅中等和较难的曼陀罗，练习耐心、对称和色彩搭配。',
           'मध्यम और कठिन 20 मंडला: धैर्य, समरूपता और रंगों का मेल।',
           'মাঝারি ও কঠিন ২০টি ম্যান্ডালা: ধৈর্য, প্রতিসাম্য ও রঙের মিল।',
           '20 ماندالا متوسطة وصعبة للصبر والتماثل وتناسق الألوان.',
           'درمیانے اور مشکل 20 منڈلا: صبر، تشاکل اور رنگوں کا میل۔')),
    'labirent-ustasi-7-12': (
        _d('Labirent ustası', 'Maze Master', 'Maestro de laberintos', 'Champion des labyrinthes', 'Mestre dos labirintos',
           'Мастер лабиринтов', '迷宫高手', 'भूलभुलैया उस्ताद', 'গোলকধাঁধার ওস্তাদ', 'بطل المتاهات', 'بھول بھلیوں کا ماہر'),
        _d('Zor ve en zor 20 labirent: dikkat, planlama ve sabır.',
           '20 hard and expert mazes for focus, planning and patience.',
           '20 laberintos difíciles y muy difíciles: atención, planificación y paciencia.',
           '20 labyrinthes difficiles et experts : attention, planification et patience.',
           '20 labirintos difíceis e muito difíceis: atenção, planejamento e paciência.',
           '20 сложных и очень сложных лабиринтов: внимание, планирование и терпение.',
           '20个困难和超难迷宫，锻炼专注、规划和耐心。',
           '20 कठिन और बहुत कठिन भूलभुलैया: ध्यान, योजना और धैर्य।',
           '২০টি কঠিন ও খুব কঠিন গোলকধাঁধা: মনোযোগ, পরিকল্পনা ও ধৈর্য।',
           '20 متاهة صعبة وصعبة جدًا للتركيز والتخطيط والصبر.',
           '20 مشکل اور بہت مشکل بھول بھلیاں: توجہ، منصوبہ بندی اور صبر۔')),
    'simetri-7-12': (
        _d('Simetri tamamlama', 'Symmetry Drawing', 'Completar la simetría', 'Symétrie à compléter', 'Completar a simetria',
           'Дорисуй симметрию', '对称补画', 'समरूपता पूरी करो', 'প্রতিসাম্য সম্পূর্ণ করো', 'أكمل التماثل', 'تشاکل مکمل کرو'),
        _d('Resmin yarısını aynalayarak tamamla: göz-el uyumu ve oran duygusu.',
           'Mirror the missing half of each picture to build hand-eye control and proportion.',
           'Dibuja la mitad que falta en espejo: coordinación ojo-mano y proporción.',
           'Dessine la moitié manquante en miroir : coordination œil-main et proportions.',
           'Desenhe a metade que falta espelhada: coordenação olho-mão e proporção.',
           'Дорисуй вторую половину зеркально: координация глаз и руки, пропорции.',
           '镜像画出另一半，练习手眼协调和比例感。',
           'चित्र का बाकी आधा दर्पण की तरह बनाओ: हाथ-आँख तालमेल और अनुपात।',
           'ছবির বাকি অর্ধেক আয়নার মতো আঁকো: হাত-চোখের সমন্বয় ও অনুপাত।',
           'ارسم النصف الناقص كالمرآة لتنمية تآزر العين واليد والإحساس بالنسب.',
           'تصویر کا باقی آدھا آئینے کی طرح بناؤ: ہاتھ اور آنکھ کا میل اور تناسب۔')),
    'adim-adim-cizim-atolyesi-7-12': (
        _d('Adım adım çizim atölyesi', 'Step-by-Step Drawing Studio', 'Taller de dibujo paso a paso',
           'Atelier de dessin étape par étape', 'Oficina de desenho passo a passo', 'Студия рисования по шагам',
           '分步绘画工作坊', 'चरण-दर-चरण चित्रकला कार्यशाला', 'ধাপে ধাপে আঁকার কর্মশালা', 'ورشة الرسم خطوة بخطوة',
           'قدم بہ قدم ڈرائنگ ورکشاپ'),
        _d('Taşıt, çiçek, meyve ve kış konularında 20 adım adım çizim sayfası.',
           '20 step-by-step drawing pages: vehicles, flowers, fruit and winter.',
           '20 páginas de dibujo paso a paso: vehículos, flores, frutas e invierno.',
           '20 pages de dessin étape par étape : véhicules, fleurs, fruits et hiver.',
           '20 páginas de desenho passo a passo: veículos, flores, frutas e inverno.',
           '20 страниц рисования по шагам: транспорт, цветы, фрукты и зима.',
           '20页分步绘画：交通工具、花朵、水果和冬天。',
           '20 चरण-दर-चरण चित्र पन्ने: वाहन, फूल, फल और सर्दी।',
           '২০টি ধাপে ধাপে আঁকার পাতা: যানবাহন, ফুল, ফল ও শীত।',
           '20 صفحة رسم خطوة بخطوة: وسائل نقل وزهور وفواكه وشتاء.',
           '20 قدم بہ قدم ڈرائنگ صفحے: سواریاں، پھول، پھل اور سردی۔')),
}

# Sayfa metinleri: menu, h1, aciklama (meta), giris, bant_p, kart (kart düğmesi), pdf (indirme düğmesi), sayfalar_h2,
# plan_h2, plan (4 madde), diger_h2, yas_h2
UI = {
    'tr': {'menu': 'Sınıf Paketleri', 'h1': 'Sınıf paketleri: yaşa ve temaya göre 20 sayfalık PDF’ler',
           'aciklama': 'Öğretmenler için ücretsiz sınıf paketleri: 3–12 yaş, 12 tema, her pakette 20 yazdırılabilir boyama ve etkinlik sayfası tek PDF’de.',
           'giris': 'Her paket bir haftalık sanat etkinliğine hazır: aynı temada boyama, bulmaca ve çizim sayfaları. Bir kez indirin, sınıfınız için çoğaltın.',
           'bant_p': 'Öğretmenler için yaşa ve temaya göre hazır, 20 sayfalık tek PDF paketler.',
           'kart': '20 sayfa · PDF', 'pdf': 'Paketi indir (20 sayfa, PDF)', 'sayfalar_h2': 'Paketteki 20 sayfa',
           'plan_h2': 'Sınıfta nasıl kullanılır?',
           'plan': ['Her güne 4 sayfa ayırın: paket bir haftada biter.',
                    'Boyama sayfalarıyla başlayın, bulmaca ve çizim sayfalarını sona bırakın.',
                    'Bitiren çocuk seçtiği renkleri ve resmini iki cümleyle anlatsın.',
                    'Hafta sonunda en sevilen sayfaları sınıf panosunda sergileyin.'],
           'diger_h2': 'Diğer sınıf paketleri', 'kagitlar': 'Tek tek sayfalar'},
    'en': {'menu': 'Classroom Packs', 'h1': 'Classroom packs: 20-page printable PDFs by age and theme',
           'aciklama': 'Free classroom packs for teachers: ages 3–12, 12 themes, each with 20 printable coloring and activity pages in one PDF.',
           'giris': 'Each pack is ready for a week of art time: coloring, puzzle and drawing pages on one theme. Download once and copy for your class.',
           'bant_p': 'Ready-made 20-page PDF packs for teachers, by age and theme.',
           'kart': '20 pages · PDF', 'pdf': 'Download the pack (20 pages, PDF)', 'sayfalar_h2': 'The 20 pages in this pack',
           'plan_h2': 'How to use it in class',
           'plan': ['Plan 4 pages a day: the pack lasts one week.',
                    'Start with the coloring pages and save the puzzles and drawing pages for later.',
                    'When children finish, ask them to describe their colors and picture in two sentences.',
                    'At the end of the week, display the favorite pages on the class board.'],
           'diger_h2': 'More classroom packs', 'kagitlar': 'Single pages'},
    'es': {'menu': 'Para el aula', 'h1': 'Paquetes para el aula: PDF de 20 páginas por edad y tema',
           'aciklama': 'Paquetes gratis para docentes: de 3 a 12 años, 12 temas, cada uno con 20 páginas para colorear y actividades en un solo PDF.',
           'giris': 'Cada paquete está listo para una semana de arte: páginas para colorear, acertijos y dibujo sobre un tema. Descárgalo una vez y cópialo para tu clase.',
           'bant_p': 'Paquetes PDF de 20 páginas listos para docentes, por edad y tema.',
           'kart': '20 páginas · PDF', 'pdf': 'Descargar el paquete (20 páginas, PDF)', 'sayfalar_h2': 'Las 20 páginas del paquete',
           'plan_h2': 'Cómo usarlo en clase',
           'plan': ['Planifica 4 páginas al día: el paquete dura una semana.',
                    'Empieza por las páginas para colorear y deja los acertijos y el dibujo para el final.',
                    'Al terminar, cada niño describe sus colores y su dibujo en dos frases.',
                    'Al final de la semana, expón las páginas favoritas en el mural de la clase.'],
           'diger_h2': 'Más paquetes para el aula', 'kagitlar': 'Páginas sueltas'},
    'fr': {'menu': 'Pour la classe', 'h1': 'Packs pour la classe : PDF de 20 pages par âge et par thème',
           'aciklama': 'Packs gratuits pour les enseignants : 3 à 12 ans, 12 thèmes, chacun avec 20 pages de coloriage et d’activités dans un seul PDF.',
           'giris': 'Chaque pack est prêt pour une semaine d’arts plastiques : coloriages, jeux et pages de dessin sur un thème. Téléchargez-le une fois et photocopiez-le pour la classe.',
           'bant_p': 'Des packs PDF de 20 pages prêts pour les enseignants, par âge et par thème.',
           'kart': '20 pages · PDF', 'pdf': 'Télécharger le pack (20 pages, PDF)', 'sayfalar_h2': 'Les 20 pages du pack',
           'plan_h2': 'Comment l’utiliser en classe',
           'plan': ['Prévoyez 4 pages par jour : le pack dure une semaine.',
                    'Commencez par les coloriages et gardez les jeux et le dessin pour la fin.',
                    'Une fois fini, chaque enfant décrit ses couleurs et son dessin en deux phrases.',
                    'En fin de semaine, affichez les pages préférées au tableau de la classe.'],
           'diger_h2': 'Autres packs pour la classe', 'kagitlar': 'Pages à l’unité'},
    'pt': {'menu': 'Para a sala', 'h1': 'Pacotes para a sala de aula: PDFs de 20 páginas por idade e tema',
           'aciklama': 'Pacotes gratuitos para professores: 3 a 12 anos, 12 temas, cada um com 20 páginas para colorir e atividades em um só PDF.',
           'giris': 'Cada pacote está pronto para uma semana de artes: páginas para colorir, desafios e desenho sobre um tema. Baixe uma vez e copie para a turma.',
           'bant_p': 'Pacotes PDF de 20 páginas prontos para professores, por idade e tema.',
           'kart': '20 páginas · PDF', 'pdf': 'Baixar o pacote (20 páginas, PDF)', 'sayfalar_h2': 'As 20 páginas do pacote',
           'plan_h2': 'Como usar na sala de aula',
           'plan': ['Planeje 4 páginas por dia: o pacote dura uma semana.',
                    'Comece pelas páginas para colorir e deixe os desafios e o desenho para o fim.',
                    'Ao terminar, cada criança descreve suas cores e seu desenho em duas frases.',
                    'No fim da semana, exponha as páginas favoritas no mural da turma.'],
           'diger_h2': 'Mais pacotes para a sala', 'kagitlar': 'Páginas avulsas'},
    'ru': {'menu': 'Для класса', 'h1': 'Наборы для класса: PDF на 20 страниц по возрасту и теме',
           'aciklama': 'Бесплатные наборы для учителей: 3–12 лет, 12 тем, в каждом 20 раскрасок и заданий в одном PDF.',
           'giris': 'Каждый набор готов на неделю занятий ИЗО: раскраски, головоломки и рисование на одну тему. Скачайте один раз и распечатайте для класса.',
           'bant_p': 'Готовые PDF-наборы на 20 страниц для учителей, по возрасту и теме.',
           'kart': '20 страниц · PDF', 'pdf': 'Скачать набор (20 страниц, PDF)', 'sayfalar_h2': '20 страниц набора',
           'plan_h2': 'Как использовать на уроке',
           'plan': ['Планируйте 4 страницы в день: набора хватит на неделю.',
                    'Начните с раскрасок, а головоломки и рисование оставьте на конец.',
                    'Закончив, ребёнок в двух предложениях рассказывает о цветах и рисунке.',
                    'В конце недели повесьте любимые страницы на стенд класса.'],
           'diger_h2': 'Другие наборы для класса', 'kagitlar': 'Отдельные страницы'},
    'zh': {'menu': '课堂资料包', 'h1': '课堂资料包：按年龄和主题分类的20页PDF',
           'aciklama': '为老师准备的免费课堂资料包：3–12岁，12个主题，每包20页可打印涂色和活动页，合成一个PDF。',
           'giris': '每个资料包够一周美术活动：同一主题的涂色、谜题和绘画页。下载一次，为全班复印。',
           'bant_p': '按年龄和主题整理好的20页PDF资料包，供老师直接使用。',
           'kart': '20页 · PDF', 'pdf': '下载资料包（20页，PDF）', 'sayfalar_h2': '资料包里的20页',
           'plan_h2': '课堂上怎么用',
           'plan': ['每天安排4页：一周用完一个资料包。',
                    '先做涂色页，谜题和绘画页放在后面。',
                    '完成后，请孩子用两句话介绍自己的颜色和画。',
                    '周末把最喜欢的作品贴在班级展示板上。'],
           'diger_h2': '更多课堂资料包', 'kagitlar': '单页下载'},
    'hi': {'menu': 'कक्षा पैकेट', 'h1': 'कक्षा पैकेट: उम्र और विषय के अनुसार 20 पेज की PDF',
           'aciklama': 'शिक्षकों के लिए मुफ़्त कक्षा पैकेट: 3–12 वर्ष, 12 विषय, हर पैकेट में 20 प्रिंट करने योग्य रंग भरने और गतिविधि पेज एक PDF में।',
           'giris': 'हर पैकेट एक हफ़्ते की कला गतिविधि के लिए तैयार है: एक विषय पर रंग भरना, पहेलियाँ और चित्र बनाना। एक बार डाउनलोड करें और कक्षा के लिए कॉपी करें।',
           'bant_p': 'शिक्षकों के लिए उम्र और विषय के अनुसार तैयार 20 पेज के PDF पैकेट।',
           'kart': '20 पेज · PDF', 'pdf': 'पैकेट डाउनलोड करें (20 पेज, PDF)', 'sayfalar_h2': 'इस पैकेट के 20 पेज',
           'plan_h2': 'कक्षा में कैसे इस्तेमाल करें',
           'plan': ['हर दिन 4 पेज रखें: पैकेट एक हफ़्ते में पूरा होगा।',
                    'रंग भरने वाले पेज से शुरू करें, पहेलियाँ और चित्र बाद में।',
                    'पूरा होने पर बच्चा दो वाक्यों में अपने रंग और चित्र के बारे में बताए।',
                    'हफ़्ते के अंत में पसंदीदा पेज कक्षा बोर्ड पर लगाएँ।'],
           'diger_h2': 'और कक्षा पैकेट', 'kagitlar': 'अलग-अलग पेज'},
    'bn': {'menu': 'শ্রেণিকক্ষ প্যাকেট', 'h1': 'শ্রেণিকক্ষ প্যাকেট: বয়স ও বিষয় অনুযায়ী ২০ পাতার PDF',
           'aciklama': 'শিক্ষকদের জন্য বিনামূল্যে শ্রেণিকক্ষ প্যাকেট: ৩–১২ বছর, ১২টি বিষয়, প্রতিটিতে ২০টি ছাপার উপযোগী রং ও কাজের পাতা একটি PDF-এ।',
           'giris': 'প্রতিটি প্যাকেট এক সপ্তাহের আঁকার কাজের জন্য তৈরি: একই বিষয়ে রং, ধাঁধা ও আঁকার পাতা। একবার ডাউনলোড করে ক্লাসের জন্য কপি করুন।',
           'bant_p': 'শিক্ষকদের জন্য বয়স ও বিষয় অনুযায়ী তৈরি ২০ পাতার PDF প্যাকেট।',
           'kart': '২০ পাতা · PDF', 'pdf': 'প্যাকেট ডাউনলোড করুন (২০ পাতা, PDF)', 'sayfalar_h2': 'এই প্যাকেটের ২০টি পাতা',
           'plan_h2': 'ক্লাসে কীভাবে ব্যবহার করবেন',
           'plan': ['প্রতিদিন ৪টি পাতা রাখুন: এক সপ্তাহে প্যাকেট শেষ হবে।',
                    'রং করার পাতা দিয়ে শুরু করুন, ধাঁধা ও আঁকার পাতা পরে।',
                    'শেষ হলে শিশু দুই বাক্যে তার রং ও ছবির কথা বলুক।',
                    'সপ্তাহের শেষে প্রিয় পাতাগুলো ক্লাসের বোর্ডে টাঙান।'],
           'diger_h2': 'আরও শ্রেণিকক্ষ প্যাকেট', 'kagitlar': 'আলাদা পাতা'},
    'ar': {'menu': 'حزم الفصل', 'h1': 'حزم الفصل: ملفات PDF من 20 صفحة حسب العمر والموضوع',
           'aciklama': 'حزم مجانية للمعلمين: من 3 إلى 12 سنة، 12 موضوعًا، في كل حزمة 20 صفحة تلوين وأنشطة قابلة للطباعة في ملف PDF واحد.',
           'giris': 'كل حزمة جاهزة لأسبوع من حصص الفن: صفحات تلوين وألغاز ورسم حول موضوع واحد. نزّلها مرة واحدة وانسخها لطلابك.',
           'bant_p': 'حزم PDF جاهزة من 20 صفحة للمعلمين، حسب العمر والموضوع.',
           'kart': '20 صفحة · PDF', 'pdf': 'نزّل الحزمة (20 صفحة، PDF)', 'sayfalar_h2': 'صفحات الحزمة العشرون',
           'plan_h2': 'كيف تستخدمها في الفصل',
           'plan': ['خصّص 4 صفحات لكل يوم: تكفي الحزمة أسبوعًا.',
                    'ابدأ بصفحات التلوين واترك الألغاز والرسم للنهاية.',
                    'عندما ينتهي الطفل يصف ألوانه ورسمه في جملتين.',
                    'في نهاية الأسبوع اعرض الصفحات المفضلة على لوحة الفصل.'],
           'diger_h2': 'حزم أخرى للفصل', 'kagitlar': 'صفحات منفردة'},
    'ur': {'menu': 'کلاس پیکٹ', 'h1': 'کلاس پیکٹ: عمر اور موضوع کے مطابق 20 صفحوں کی PDF',
           'aciklama': 'اساتذہ کے لیے مفت کلاس پیکٹ: 3–12 سال، 12 موضوعات، ہر پیکٹ میں 20 پرنٹ کے قابل رنگ بھرنے اور سرگرمی کے صفحے ایک PDF میں۔',
           'giris': 'ہر پیکٹ ایک ہفتے کی آرٹ سرگرمی کے لیے تیار ہے: ایک موضوع پر رنگ بھرنا، پہیلیاں اور ڈرائنگ۔ ایک بار ڈاؤن لوڈ کریں اور کلاس کے لیے کاپی کریں۔',
           'bant_p': 'اساتذہ کے لیے عمر اور موضوع کے مطابق تیار 20 صفحوں کے PDF پیکٹ۔',
           'kart': '20 صفحے · PDF', 'pdf': 'پیکٹ ڈاؤن لوڈ کریں (20 صفحے، PDF)', 'sayfalar_h2': 'اس پیکٹ کے 20 صفحے',
           'plan_h2': 'کلاس میں کیسے استعمال کریں',
           'plan': ['ہر دن 4 صفحے رکھیں: پیکٹ ایک ہفتے میں مکمل ہوگا۔',
                    'رنگ بھرنے کے صفحوں سے شروع کریں، پہیلیاں اور ڈرائنگ بعد میں۔',
                    'مکمل ہونے پر بچہ دو جملوں میں اپنے رنگ اور تصویر کے بارے میں بتائے۔',
                    'ہفتے کے آخر میں پسندیدہ صفحے کلاس بورڈ پر لگائیں۔'],
           'diger_h2': 'مزید کلاس پیکٹ', 'kagitlar': 'الگ الگ صفحے'},
}


def hub_yol(dil):
    return f'/{KLASOR}/' if dil == 'tr' else f'/{dil}/{KOK[dil]}/'


def paket_yol(p, dil):
    return f'/{KLASOR}/{p["slug"]}/' if dil == 'tr' else f'/{dil}/{KOK[dil]}/{p["en"]}/'


def pdf_yol(p):
    """PDF dilsizdir, Türkçe klasörde durur."""
    return f'/{KLASOR}/{p["slug"]}/ressamim-{p["slug"]}.pdf'


def ad(p, dil):
    return METIN[p['slug']][0][dil]


def kisa(p, dil):
    return METIN[p['slug']][1][dil]


def secim(p, turler, gruplar):
    """[(tür, öğe)] — tarifteki her grubun ilk öğeleri (offset'ten başlayarak). gruplar = etkinlik_grup.gruplar."""
    bul = {t['slug']: t for t in turler}
    out = []
    for slug, g, n, bas in p['tarif']:
        t = bul[slug]
        ogeler = dict(gruplar(t, turler))[g] if g else t['ogeler']
        sec = ogeler[bas:bas + n]
        if len(sec) < n:
            raise ValueError(f'{p["slug"]}: {slug}/{g} grubunda {bas}+{n} öğe yok ({len(ogeler)})')
        out += [(t, o) for o in sec]
    if len(out) != SAYFA:
        raise ValueError(f'{p["slug"]}: {len(out)} sayfa (beklenen {SAYFA})')
    return out


def yas_adi(E, dil, i):
    """Etkinlik ana sayfasındaki yaş kartının kalın kısmı: '3–5 yaş' gibi."""
    m = re.match(r'<b>(.*?)</b>', E.ui(dil)['yas'][i])
    return re.sub(r'\s*[:：]\s*$', '', m.group(1)) if m else ''


def kart(E, dil, p, i):
    """Büyük görselli paket kartı (Hazır Şablonlar'daki buyuk-kart biçimi)."""
    import ortak
    e = html.escape
    sec = secim(p, E.TURLER, E.EG.gruplar)
    resimler = [E.dosya_yolu(t, o, '-kucuk.jpg') for t, o in (sec[0], sec[len(sec) // 2], sec[-1])]
    yel = '<span class="yelpaze">' + ''.join(
        f'<img src="{r}" width="397" height="561" alt="" loading="lazy">' for r in resimler) + '</span>'
    return (f'<li class="buyuk-kart" style="--z: {E.RENKLER[i % len(E.RENKLER)]}">'
            f'<a class="kapla" href="{paket_yol(p, dil)}" aria-label="{e(ad(p, dil))}"></a>'
            f'<span class="resim">{yel}</span><span class="yazi"><b>{e(ad(p, dil))}</b>'
            f'<small>{e(yas_adi(E, dil, p["yas"]))}</small><span class="acik">{e(kisa(p, dil))}</span>'
            f'<span class="ac-dugme">{e(UI[dil]["kart"])}{ortak.ikon("ok")}</span></span></li>')


def kartlar(E, dil, paketler=None):
    return ''.join(kart(E, dil, p, i) for i, p in enumerate(paketler or PAKETLER))


def bant(E, dil):
    """Hazır Şablonlar ana sayfasında Sınıf Paketleri bölümü: aynı büyük kartlar."""
    U = UI[dil]
    return (f'<section id="sinif-paketleri" class="tur-grup"><h2><a href="{hub_yol(dil)}">{html.escape(U["menu"])}</a></h2>'
            f'<p>{html.escape(U["bant_p"])}</p>\n<ul class="buyuk-izgara">{kartlar(E, dil)}</ul></section>\n')
