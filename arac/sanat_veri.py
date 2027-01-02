"""Sanat Kütüphanesi: alanlar, kâğıtlar ve metinler (kütüphane planı, 19 Aralık 2026 Oguz: "hemen başla").

Plan: https://claude.ai/artifact/CLv7Ta51CBYnwcWEMRG8LS (çizim-resim alanları: dünya sanatları desenleri, renk ve boya,
ünlü eserler, kâğıt sanatı). Kurallar: desenlerde dinî simge ve yazı yok; ünlü eserlerde yalnız telif süresi dolmuş
tablolar, çizgiler bizim (yeniden çizim). Çeviriler yapay zekâ işi; anadili kontrolü önerilir.

Yeni kâğıt: arac/sanat_cizim.py'ye çizim işlevini yaz, KAGITLAR'a ekle; burada ilgili alanın 'ogeler' listesine
metinleriyle ekle (en azından tr; sayfa yalnız metni olan dillerde açılır). Sonra `python3 arac/sanat.py`.
Dil metinleri: tr ve en burada; diğer diller arac/ceviri/sanat/<dil>.json (aynı anahtarlar).
"""
import json
import pathlib

KLASOR = 'sanat'
KOK = {'tr': KLASOR, 'en': 'art', 'es': 'arte', 'fr': 'art', 'pt': 'arte', 'ru': 'art', 'zh': 'art', 'hi': 'art',
       'bn': 'art', 'ar': 'art', 'ur': 'art'}
DILLER = ['tr', 'en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur']

UI = {
    'tr': {
        'menu': 'Sanat', 'kok_ad': 'Sanat Kütüphanesi',
        'h1': 'Sanat Kütüphanesi: dünya desenleri, renk, ünlü eserler ve kâğıt sanatı',
        'aciklama': 'Çocuklar için ücretsiz sanat kâğıtları: dünya sanatlarından desenler, renk ve boya alıştırmaları, '
                    'ünlü tablolardan boyama ve kâğıt sanatı kalıpları. A4 PDF, kayıt yok.',
        'giris': 'Boyamanın bir adım ötesi: dünyanın dört bir yanından desenler, renk bilgisi, ünlü ressamların tabloları '
                 've kes-katla-yapıştır kâğıt işleri. Her kâğıt ücretsiz, A4 ve yazı içermez; her dilde aynı kâğıt kullanılır.',
        'alanlar_h2': 'Sanat alanları', 'kart_dugme': '{n} kâğıt', 'yas': 'Yaş', 'bilgi_h2': 'Biraz bilgi',
        'nasil_h2': 'Nasıl yapılır?', 'diger_h2': 'Bu bölümdeki diğer kâğıtlar', 'alan_diger_h2': 'Diğer sanat alanları',
        'kagitlar_h2': 'Kâğıtlar', 'hepsi_pdf': 'Bütün kâğıtları tek PDF olarak indir',
        'bant_p': 'Dünya desenleri, renk ve boya, ünlü eserler ve kâğıt sanatı: boyamanın bir adım ötesi.',
        'telif': 'Bu kâğıt, telif süresi dolmuş bir tablodan esinlenerek Ressamım için sade çizgilerle yeniden çizildi.',
        'sss_h2': 'Sık sorulan sorular',
        'sss': [('Kâğıtlar ücretsiz mi?', 'Evet. Bütün kâğıtlar ücretsizdir; evde, sınıfta ve kütüphanede yazdırıp '
                 'kullanabilirsiniz. Satmak ya da başka sitede yayımlamak serbest değildir.'),
                ('Hangi yaşa uygun?', 'Her kâğıdın yanında yaş aralığı yazar. Genel olarak kâğıt sanatı 4 yaştan, '
                 'renk alıştırmaları 5 yaştan, desenler ve ünlü eserler 6 yaştan itibaren uygundur.'),
                ('Renkli yazıcı gerekir mi?', 'Çoğu kâğıt siyah beyaz yazdırılır. Renk karıştırma ve kolaj gibi '
                 'birkaç kâğıtta renkli parçalar vardır; onlar renkli yazdırılınca daha kolay kullanılır.')],
    },
    'en': {
        'menu': 'Art', 'kok_ad': 'Art Library',
        'h1': 'Art Library: world patterns, color, famous paintings and paper crafts',
        'aciklama': 'Free art printables for kids: patterns from world art, color and paint practice, coloring pages '
                    'from famous paintings and paper craft templates. A4 PDF, no sign-up.',
        'giris': 'One step beyond coloring: patterns from around the world, color basics, paintings by famous artists '
                 'and cut-fold-glue paper crafts. Every printable is free, A4 and wordless, so the same page works in every language.',
        'alanlar_h2': 'Art areas', 'kart_dugme': '{n} printables', 'yas': 'Ages', 'bilgi_h2': 'A little background',
        'nasil_h2': 'How to do it', 'diger_h2': 'More printables in this area', 'alan_diger_h2': 'Other art areas',
        'kagitlar_h2': 'Printables', 'hepsi_pdf': 'Download all printables as one PDF',
        'bant_p': 'World patterns, color and paint, famous paintings and paper crafts: one step beyond coloring.',
        'telif': 'This page was redrawn for DrawTeach in simple lines, inspired by a painting that is in the public domain.',
        'sss_h2': 'Frequently asked questions',
        'sss': [('Are the printables free?', 'Yes. Every printable is free to print and use at home, in class and in '
                 'libraries. Selling them or publishing them on another website is not allowed.'),
                ('What ages are they for?', 'Each printable shows an age range. In general, paper crafts suit ages 4 and up, '
                 'color practice ages 5 and up, and patterns and famous paintings ages 6 and up.'),
                ('Do I need a color printer?', 'Most pages print in black and white. A few, like color mixing and collage, '
                 'have colored pieces and work best printed in color.')],
    },
}

# Alanlar ve kâğıtlar. 'adres': tr adres parçası; diğer diller 'en' parçasını kullanır.
ALANLAR = [
    {'slug': 'dunya-sanatlari-desenleri', 'en': 'world-art-patterns', 'yas': '6–12', 'renk': '#F6E2B3', 'metin': {
        'tr': {'ad': 'Dünya sanatları desenleri',
               'h1': 'Dünya sanatları desenleri: boyama sayfaları (rangoli, çini, papel picado)',
               'aciklama': 'Hindistan\'dan Meksika\'ya, Türkiye\'den Rusya\'ya geleneksel desenleri boya: rangoli, alpana, '
                           'çini, papel picado, hohloma, azulejo. Ücretsiz A4 PDF.',
               'giris': 'Her kültürün kendine özgü süsleri vardır. Bu kâğıtlarda dünyanın farklı yerlerinden geleneksel '
                        'desenler var; her birinin yanında nereden geldiğini ve nasıl yapıldığını kısaca anlatıyoruz.',
               'rehber': 'Desen boyamak, çocuğa tekrar, simetri ve ritmi fark ettirir. Önce desenin hangi ülkeden '
                         'geldiğini haritada birlikte bulun, sonra o kültürün sevdiği renkleri konuşun: çinide mavi ve '
                         'kırmızı, hohlomada kırmızı, siyah ve altın sarısı, azulejoda mavi ve beyaz. Çocuk isterse kendi '
                         'renklerini seçsin; amaç kopya değil, deseni tanımak.'},
        'en': {'ad': 'World art patterns',
               'h1': 'World art patterns: coloring pages (rangoli, Turkish tiles, papel picado)',
               'aciklama': 'Color traditional patterns from India to Mexico and Turkey to Russia: rangoli, alpana, Iznik '
                           'tiles, papel picado, Khokhloma and azulejo. Free A4 PDF.',
               'giris': 'Every culture has its own way of decorating. These pages bring traditional patterns from around '
                        'the world, each with a short note on where it comes from and how it is made.',
               'rehber': 'Coloring patterns helps children notice repetition, symmetry and rhythm. First find the '
                         'country on a map together, then talk about the colors that culture loves: blue and red in Iznik '
                         'tiles, red, black and gold in Khokhloma, blue and white in azulejo. Children can also choose '
                         'their own colors; the goal is to get to know the pattern, not to copy it.'}},
     'ogeler': [
        {'slug': 'rangoli', 'en': 'rangoli', 'metin': {
            'tr': {'ad': 'Rangoli (Hindistan)', 'h1': 'Rangoli deseni boyama sayfası',
                   'kisa': 'Ortasında lotus çiçeği olan, halka halka yapraklı yuvarlak rangoli deseni.',
                   'bilgi': 'Rangoli, Hindistan\'da evlerin kapı önüne yere yapılan renkli bir desendir. Renkli toz, '
                            'pirinç unu ya da çiçek yapraklarıyla yapılır; bayramlarda ve konuk karşılarken kapıyı süsler. '
                            'Çoğu rangoli önce noktalarla çizilir, sonra bu noktalar kıvrımlarla birleştirilir.',
                   'adimlar': ['Önce ortadaki lotusu boya.', 'Her halkayı tek bir renkle boya; komşu halkalar farklı olsun.',
                               'Noktalara parlak renkler ver, deseni bir kez daha çevir ve bak.']},
            'en': {'ad': 'Rangoli (India)', 'h1': 'Rangoli pattern coloring page',
                   'kisa': 'A round rangoli pattern with a lotus in the middle and rings of petals.',
                   'bilgi': 'Rangoli is a colorful pattern made on the floor at the entrance of homes in India. It is made '
                            'with colored powder, rice flour or flower petals, and decorates the doorway on festive days and '
                            'when guests arrive. Many rangolis start as a grid of dots joined with curving lines.',
                   'adimlar': ['Color the lotus in the middle first.', 'Give each ring one color; neighboring rings should differ.',
                               'Color the dots in bright colors, then turn the page around and look again.']}}},
        {'slug': 'alpana', 'en': 'alpana', 'metin': {
            'tr': {'ad': 'Alpana (Bengal)', 'h1': 'Alpana deseni boyama sayfası',
                   'kisa': 'Lotus ortalı, damla motifli ve dalgalı kenarlı yuvarlak alpana deseni.',
                   'bilgi': 'Alpana, Bangladeş ve Batı Bengal\'de yere ve duvara çizilen geleneksel bir desendir. Pirinç '
                            'unu suyla karıştırılır ve parmakla akıcı beyaz çizgiler çizilir. Bengal yeni yılı gibi '
                            'kutlamalarda sokaklar ve avlular alpanayla süslenir. Lotus çiçeği en sevilen motiflerdendir.',
                   'adimlar': ['Ortadaki lotusun yapraklarını iki renkle sırayla boya.', 'Damla motiflerini aynı renkle boya.',
                               'Dış kenardaki yarım daireleri ve noktaları tamamla.']},
            'en': {'ad': 'Alpana (Bengal)', 'h1': 'Alpana pattern coloring page',
                   'kisa': 'A round alpana pattern with a lotus center, teardrop motifs and a scalloped edge.',
                   'bilgi': 'Alpana is a traditional pattern drawn on floors and walls in Bangladesh and West Bengal. Rice '
                            'flour is mixed with water and the flowing white lines are painted with the fingers. For '
                            'celebrations such as the Bengali New Year, streets and courtyards are decorated with alpana. '
                            'The lotus is one of the favorite motifs.',
                   'adimlar': ['Color the lotus petals in two alternating colors.', 'Color all the teardrops in the same color.',
                               'Finish the scallops and dots on the outer edge.']}}},
        {'slug': 'cini', 'en': 'iznik-tile', 'metin': {
            'tr': {'ad': 'Çini (Türkiye)', 'h1': 'Çini deseni boyama sayfası: lale, karanfil ve saz yaprağı',
                   'kisa': 'Vazodan çıkan lale, karanfil ve saz yapraklarıyla süslü çini karo.',
                   'bilgi': 'Çini, sırlı ve desenli seramik karodur. Osmanlı döneminde İznik\'te yapılan çiniler lale, '
                            'karanfil, saz yaprağı ve bahar dallarıyla ünlüdür. Ustalar en çok kobalt mavisi, firuze, yeşil '
                            've parlak bir kırmızı kullanırdı. Bu çiniler saray, köşk ve çeşme duvarlarını süsler.',
                   'adimlar': ['Zemini açık bırak ya da çok açık bir renkle boya.', 'Laleleri kırmızı, yaprakları yeşil boya.',
                               'Kenar şeridini ve köşeleri maviyle bitir.']},
            'en': {'ad': 'Iznik tile (Turkey)', 'h1': 'Turkish tile coloring page: tulip, carnation and saz leaf',
                   'kisa': 'An Iznik-style tile with tulips, carnations and saz leaves rising from a vase.',
                   'bilgi': 'Turkish tiles (çini) are glazed, patterned ceramic tiles. The tiles made in Iznik in the '
                            'Ottoman era are famous for tulips, carnations, long saz leaves and blossom branches. Artists '
                            'mostly used cobalt blue, turquoise, green and a bright red. These tiles decorate the walls of '
                            'palaces, pavilions and fountains.',
                   'adimlar': ['Leave the background white or use a very light color.', 'Color the tulips red and the leaves green.',
                               'Finish the border and corners in blue.']}}},
        {'slug': 'papel-picado', 'en': 'papel-picado', 'metin': {
            'tr': {'ad': 'Papel picado (Meksika)', 'h1': 'Papel picado boyama ve kesme sayfası',
                   'kisa': 'İpe asılı iki desenli bayrak ve kendi desenini çizeceğin boş bir bayrak.',
                   'bilgi': 'Papel picado, İspanyolcada "delikli kâğıt" demektir. Meksika\'da ince renkli kâğıtlar kat kat '
                            'üst üste konur ve küçük keskilerle oyularak bayraklar yapılır. Bu bayraklar ipe dizilip '
                            'şenliklerde sokakların üstüne asılır. Rüzgârda sallanınca deliklerden ışık geçer.',
                   'adimlar': ['Bayrakları farklı parlak renklere boya.', 'Büyükler yardımıyla küçük şekilleri kesip delik aç.',
                               'Alttaki boş bayrağa kendi desenini çiz.']},
            'en': {'ad': 'Papel picado (Mexico)', 'h1': 'Papel picado coloring and cutting page',
                   'kisa': 'Two patterned flags on a string and a blank flag for your own design.',
                   'bilgi': 'Papel picado means "perforated paper" in Spanish. In Mexico, thin colored tissue papers are '
                            'stacked and cut with small chisels to make banners. The flags are strung together and hung '
                            'above streets for festivals. When the wind moves them, light shines through the holes.',
                   'adimlar': ['Color each flag in a different bright color.', 'With an adult, cut out the small shapes to make holes.',
                               'Draw your own design on the blank flag below.']}}},
        {'slug': 'geometrik-yildiz', 'en': 'geometric-star-pattern', 'metin': {
            'tr': {'ad': 'Geometrik yıldız deseni', 'h1': 'Geometrik yıldız deseni boyama sayfası',
                   'kisa': 'Sekiz köşeli yıldızlar ve aralarındaki baklavalarla tekrar eden bir döşeme deseni.',
                   'bilgi': 'Sekiz köşeli yıldız desenleri Endülüs\'ten Orta Asya\'ya kadar saray, medrese ve çeşme '
                            'duvarlarında, ahşap kapılarda ve çinilerde görülür. Bu desenler yalnız pergel ve cetvelle '
                            'çizilir: iki kare üst üste konunca sekiz köşeli yıldız oluşur. Granada\'daki Elhamra Sarayı '
                            'bu desenlerle ünlüdür.',
                   'adimlar': ['Bütün yıldızların dışını aynı renkle boya.', 'İçlerindeki sekizgenleri başka bir renge boya.',
                               'Baklavaları üçüncü bir renkle doldur; desen ortaya çıksın.']},
            'en': {'ad': 'Geometric star pattern', 'h1': 'Geometric star pattern coloring page',
                   'kisa': 'A repeating tiling of eight-pointed stars with small diamonds in between.',
                   'bilgi': 'Eight-pointed star patterns appear from Andalusia to Central Asia on the walls of palaces, '
                            'schools and fountains, on carved wooden doors and on tiles. They are drawn only with a compass '
                            'and a ruler: two overlapping squares make an eight-pointed star. The Alhambra palace in '
                            'Granada is famous for these patterns.',
                   'adimlar': ['Color the outside of every star in one color.', 'Color the octagons inside in another color.',
                               'Fill the diamonds with a third color and watch the pattern appear.']}}},
        {'slug': 'hohloma', 'en': 'khokhloma', 'metin': {
            'tr': {'ad': 'Hohloma (Rusya)', 'h1': 'Hohloma deseni boyama sayfası: çilek ve yapraklı tabak',
                   'kisa': 'Çilek, üvez kümeleri, yapraklar ve kıvrık otlarla süslü yuvarlak tahta tabak.',
                   'bilgi': 'Hohloma, Rusya\'da Volga kıyısındaki köylerde 17. yüzyıldan beri yapılan bir boyama sanatıdır. '
                            'Tahta tabak, kaşık ve kâseler kırmızı, siyah ve altın sarısıyla boyanır. Desenlerde çilek, '
                            'üvez meyvesi, yapraklar ve fırçayla tek hamlede çizilen kıvrık "otlar" vardır.',
                   'adimlar': ['Tabağın zeminini siyah ya da altın sarısı boya.', 'Çilekleri ve üvezleri kırmızı boya.',
                               'Yaprakları ve kıvrık otları sarı ya da yeşil boya.']},
            'en': {'ad': 'Khokhloma (Russia)', 'h1': 'Khokhloma pattern coloring page: berry and leaf plate',
                   'kisa': 'A round wooden plate decorated with strawberries, rowan berries, leaves and curly grass.',
                   'bilgi': 'Khokhloma is a painting craft made since the 17th century in villages near the Volga River in '
                            'Russia. Wooden plates, spoons and bowls are painted in red, black and gold. The patterns show '
                            'strawberries, rowan berries, leaves and curly "grass" strokes painted with one sweep of the brush.',
                   'adimlar': ['Paint the plate background black or gold.', 'Color the strawberries and rowan berries red.',
                               'Color the leaves and curls yellow or green.']}}},
        {'slug': 'azulejo', 'en': 'azulejo', 'metin': {
            'tr': {'ad': 'Azulejo (Portekiz)', 'h1': 'Azulejo karo deseni boyama sayfası',
                   'kisa': 'Dört karonun köşeleri birleşince ortada çiçek oluşan 16 karoluk duvar deseni.',
                   'bilgi': 'Azulejo, Portekiz\'de 15. yüzyıldan beri kullanılan sırlı duvar karosudur. Lizbon\'da evlerin '
                            'cepheleri, istasyonlar ve kiliseler bu karolarla kaplıdır; Brezilya\'da da çok yaygındır. '
                            'Mavi ve beyaz en bilinen renkleridir. Desen tek bir karoda değil, karolar yan yana gelince tamamlanır.',
                   'adimlar': ['Yalnız mavinin açık ve koyu tonlarını kullan.', 'Önce ortada birleşen büyük çiçekleri boya.',
                               'Küçük çiçekleri ve kenar kıvrımlarını tamamla.']},
            'en': {'ad': 'Azulejo (Portugal)', 'h1': 'Azulejo tile pattern coloring page',
                   'kisa': 'A wall of 16 tiles where the corners of four tiles meet to form a flower.',
                   'bilgi': 'Azulejos are glazed wall tiles used in Portugal since the 15th century. In Lisbon they cover '
                            'house fronts, stations and churches, and they are also common in Brazil. Blue and white are their '
                            'best-known colors. The pattern is not complete on one tile; it appears when the tiles are placed side by side.',
                   'adimlar': ['Use only light and dark shades of blue.', 'Color the big flowers in the middle first.',
                               'Finish the small flowers and the curls along the edges.']}}},
        {'slug': 'cin-kagit-kesme', 'en': 'chinese-paper-cutting', 'metin': {
            'tr': {'ad': 'Kâğıt kesme sanatı (Çin)', 'h1': 'Çin kâğıt kesme deseni boyama sayfası',
                   'kisa': 'Ortasında iki balık, çevresinde bulut kıvrımları ve çiçekler olan yuvarlak pencere süsü.',
                   'bilgi': 'Çin\'de kâğıt kesme (jianzhi) çok eski bir halk sanatıdır. Kırmızı kâğıt katlanır ve makasla '
                            'kesilir; açılınca simetrik bir desen çıkar. Bu süsler pencerelere yapıştırıldığı için "pencere '
                            'çiçeği" diye de anılır. Balık bolluğu anlatır. Çin kâğıt kesme sanatı UNESCO\'nun somut olmayan '
                            'kültürel miras listesindedir.',
                   'adimlar': ['Geleneğe uyup her şeyi kırmızı boya ya da kendi renklerini seç.', 'Balıkların pullarını iki renkle sırayla boya.',
                               'İstersen kâğıdı katlayıp kendi simetrik desenini kes.']},
            'en': {'ad': 'Paper cutting (China)', 'h1': 'Chinese paper cutting pattern coloring page',
                   'kisa': 'A round window decoration with two fish in the middle, cloud curls and flowers around them.',
                   'bilgi': 'Paper cutting (jianzhi) is a very old folk art in China. Red paper is folded and cut with '
                            'scissors; when it is opened, a symmetrical pattern appears. Because these decorations are stuck '
                            'on windows, they are also called "window flowers". The fish stands for plenty. Chinese paper '
                            'cutting is on UNESCO\'s list of intangible cultural heritage.',
                   'adimlar': ['Follow tradition and color everything red, or choose your own colors.',
                               'Color the fish scales in two alternating colors.',
                               'If you like, fold a sheet and cut your own symmetrical pattern.']}}},
        {'slug': 'kente', 'en': 'kente-cloth', 'metin': {
            'tr': {'ad': 'Kente (Gana)', 'h1': 'Kente kumaşı deseni boyama sayfası',
                   'kisa': 'Yan yana dikilmiş dokuma şeritlerden oluşan, çizgili, zikzaklı ve damalı kente deseni.',
                   'bilgi': "Kente, Gana'da Asante ve Ewe halklarının dokuduğu renkli bir kumaştır. Dokumacılar küçük tezgâhlarda yaklaşık bir karış genişliğinde dar şeritler dokur, sonra bu şeritleri yan yana dikerek büyük bir kumaş yapar. Eskiden Asante sarayına özgüydü; bugün önemli günlerde giyilir. En sevilen renkler altın sarısı, yeşil, kırmızı ve siyahtır.",
                   'adimlar': ['Her şeridi ayrı bir ana renkle boya.', 'Zikzak ve baklavalara altın sarısı, yeşil ya da kırmızı ver.', 'Dama karelerini iki renkle sırayla boya.']},
            'en': {'ad': 'Kente cloth (Ghana)', 'h1': 'Kente cloth pattern coloring page',
                   'kisa': 'A kente pattern of woven strips sewn side by side, with stripes, zigzags and checks.',
                   'bilgi': 'Kente is a colorful cloth woven by the Asante and Ewe peoples of Ghana. Weavers make narrow strips, about a hand wide, on small looms, then sew the strips side by side into a large cloth. It was once reserved for the Asante court; today people wear it on special days. Favorite colors are gold, green, red and black.',
                   'adimlar': ['Color each strip with its own main color.', 'Give the zigzags and diamonds gold, green or red.', 'Color the checks in two alternating colors.']}}},
        {'slug': 'seigaiha', 'en': 'seigaiha', 'metin': {
            'tr': {'ad': 'Seigaiha dalgaları (Japonya)', 'h1': 'Seigaiha dalga deseni boyama sayfası',
                   'kisa': 'Üst üste binen iç içe yarım dairelerden oluşan Japon dalga deseni.',
                   'bilgi': 'Seigaiha, Japoncada "mavi denizin dalgaları" demektir. Desen, iç içe dairelerin sıra sıra üst üste dizilmesiyle yapılır; her sıra yarım daire kadar yana kayar. Japonyada yüzyıllardır kumaşlarda, seramiklerde ve kâğıtlarda kullanılır. Adının, dansçıları bu desenli giysiler giyen eski bir saray dansından geldiği anlatılır.',
                   'adimlar': ['Önce en dış halkaları tek bir mavi tonla boya.', 'İçe doğru her halkayı biraz daha açık bir renkle boya.', 'İstersen bazı dalgaları farklı bir renkle vurgula.']},
            'en': {'ad': 'Seigaiha waves (Japan)', 'h1': 'Seigaiha wave pattern coloring page',
                   'kisa': 'A Japanese wave pattern of overlapping rows of nested half-circles.',
                   'bilgi': 'Seigaiha means "waves of the blue sea" in Japanese. The pattern is made by stacking rows of nested circles, each row shifted sideways by half a circle. It has been used on fabric, ceramics and paper in Japan for centuries. Its name is said to come from an old court dance whose dancers wore costumes with this pattern.',
                   'adimlar': ['Color the outer rings first in one shade of blue.', 'Color each ring toward the middle a little lighter.', 'If you like, make a few waves stand out with another color.']}}},
        {'slug': 'kilim', 'en': 'kilim', 'metin': {
            'tr': {'ad': 'Kilim (Anadolu)', 'h1': 'Kilim deseni boyama sayfası: göz, koçboynuzu ve su yolu',
                   'kisa': 'Ortasında iç içe baklavalar, yanlarında koçboynuzu, uçlarında basamaklı zikzak olan kilim.',
                   'bilgi': 'Kilim, Anadolu’da ve çevre bölgelerde dokunan, havsız ve düz bir halıdır. Atkı ipleri çözgü iplerinin arasından geçirilerek dokunur; bu yüzden desenler eğri değil köşeli ve basamaklıdır. Baklava biçimli göz, kıvrık koçboynuzu ve zikzak su yolu en çok kullanılan motiflerdendir. Her bölgenin kendine özgü renkleri ve desenleri vardır.',
                   'adimlar': ['Önce kenar şeridinin zeminini koyu bir renkle boya.', 'Baklavaları içten dışa farklı renklerle, halka halka boya.', 'Koçboynuzlarını ve zikzakları aynı renkle boyayıp deseni tamamla.']},
            'en': {'ad': 'Kilim (Anatolia)', 'h1': 'Kilim rug pattern coloring page: eye, ram’s horn and water path',
                   'kisa': 'A kilim with nested diamonds in the middle, ram’s horns on the sides and stepped zigzags at the ends.',
                   'bilgi': 'A kilim is a flat, pileless rug woven in Anatolia and nearby regions. The weft threads are passed between the warp threads, so the patterns are angular and stepped rather than curved. The diamond-shaped eye, the curling ram’s horn and the zigzag water path are among the best-known motifs. Each region has its own colors and patterns.',
                   'adimlar': ['First color the background of the border strips in a dark color.', 'Color the diamonds ring by ring with different colors.', 'Color the ram’s horns and zigzags in the same color to finish the pattern.']}}},
        {'slug': 'mola', 'en': 'mola', 'metin': {
            'tr': {'ad': 'Mola (Panama)', 'h1': 'Mola deseni boyama sayfası: kat kat çizgili kuş',
                   'kisa': 'Ortasında iç içe çizgilerle çevrili bir kuş, çevresinde kısa yarık süsler olan mola paneli.',
                   'bilgi': 'Mola, Panama’daki Guna halkının kadınlarının yaptığı renkli bir kumaş sanatıdır. Birkaç renkli kumaş üst üste konur, üstteki katlar kesilip kenarları içe kıvrılarak dikilir; böylece alttaki renkler ince çizgiler hâlinde görünür. Molalar bluzların önüne ve arkasına dikilir. Kuşlar, balıklar ve labirent gibi desenler sık görülür.',
                   'adimlar': ['Kuşun gövdesini her halkada farklı bir renkle, içten dışa boya.', 'Gagayı ve kuyruğu parlak renklerle boya.', 'Kenar çerçevelerini ve küçük yarıkları zıt renklerle tamamla.']},
            'en': {'ad': 'Mola (Panama)', 'h1': 'Mola pattern coloring page: layered bird',
                   'kisa': 'A mola panel with a bird outlined by nested lines and small slit shapes around it.',
                   'bilgi': 'A mola is a colorful textile art made by women of the Guna people of Panama. Several layers of colored cloth are stacked; the top layers are cut and their edges are turned under and sewn, so the colors below show as thin lines. Molas are sewn onto the front and back of blouses. Birds, fish and maze-like patterns are common.',
                   'adimlar': ['Color the bird’s body ring by ring, from the inside out, in different colors.', 'Color the beak and tail in bright colors.', 'Finish the border frames and little slits in contrasting colors.']}}},
        {'slug': 'talavera', 'en': 'talavera', 'metin': {
            'tr': {'ad': 'Talavera karoları (Meksika)', 'h1': 'Talavera karo deseni boyama sayfası',
                   'kisa': 'Ortasında sekiz yapraklı çiçek olan altı kare karo; köşelerde birleşen küçük daireler.',
                   'bilgi': 'Talavera, Meksika’nın Puebla şehrinde yüzyıllardır yapılan sırlı seramiktir. Ustalar karoları, tabakları ve vazoları elle boyar; en bilinen renk koyu kobalt mavisidir, yanında sarı, yeşil ve turuncu da kullanılır. Karolar yan yana dizilince köşelerdeki çeyrek daireler birleşip yeni çiçekler oluşturur.',
                   'adimlar': ['Önce bütün çiçeklerin yapraklarını aynı renkle boya.', 'Köşelerde birleşen daireleri ikinci bir renkle boya.', 'Kalan zemine açık bir renk ver; karolar tekrar eden bir desen gibi görünsün.']},
            'en': {'ad': 'Talavera tiles (Mexico)', 'h1': 'Talavera tile pattern coloring page',
                   'kisa': 'Six square tiles, each with an eight-petal flower, and small circles where the corners meet.',
                   'bilgi': 'Talavera is a glazed pottery made for centuries in the city of Puebla, Mexico. Artisans paint tiles, plates and vases by hand; the best-known color is deep cobalt blue, together with yellow, green and orange. When the tiles are placed side by side, the quarter circles in the corners join up and make new flowers.',
                   'adimlar': ['First color all the flower petals in the same color.', 'Color the circles where the corners meet in a second color.', 'Give the rest of the background a light color so the tiles look like a repeating pattern.']}}},
        {'slug': 'batik-kawung', 'en': 'batik-kawung', 'metin': {
            'tr': {'ad': 'Batik kawung (Endonezya)', 'h1': 'Batik kawung deseni boyama sayfası',
                   'kisa': 'Dört oval yaprağın bir noktada buluştuğu, sayfayı baştan sona dolduran tekrarlı kawung deseni.',
                   'bilgi': 'Batik, Endonezya’nın Cava adasında gelişmiş bir kumaş boyama sanatıdır. Desen kumaşa sıcak balmumuyla çizilir; kumaş boyaya batırılınca mumlu yerler boyayı almaz ve açık renkte kalır. Kawung, dört oval yaprağın bir merkezde buluştuğu çok eski bir motiftir. UNESCO, Endonezya batiğini 2009’da insanlığın somut olmayan kültürel mirası listesine aldı.',
                   'adimlar': ['Ovalleri tek bir koyu renkle boya, örneğin kahverengi ya da lacivert.', 'Ovallerin içindeki noktaları ve aradaki küçük çiçekleri açık bırak ya da sarıya boya.', 'Kalan zemini krem ya da açık kahve yap; batik renkleri böyledir.']},
            'en': {'ad': 'Batik kawung (Indonesia)', 'h1': 'Batik kawung pattern coloring page',
                   'kisa': 'A repeating kawung pattern of four oval leaves meeting at a point, filling the whole page.',
                   'bilgi': 'Batik is a fabric-dyeing art that grew on the island of Java in Indonesia. The pattern is drawn on cloth with hot wax; when the cloth is dipped in dye, the waxed parts don’t take the color and stay light. Kawung is a very old motif of four oval leaves meeting at a center. UNESCO added Indonesian batik to its list of the intangible cultural heritage of humanity in 2009.',
                   'adimlar': ['Color the ovals in one dark color, such as brown or navy.', 'Leave the dots in the ovals and the little flowers between them white, or color them yellow.', 'Make the rest of the background cream or light brown, like real batik.']}}},
        {'slug': 'rosemaling', 'en': 'rosemaling', 'metin': {
            'tr': {'ad': 'Rosemaling (Norveç)', 'h1': 'Rosemaling deseni boyama sayfası',
                   'kisa': 'Ortasında iri bir gül, çevresinde C ve S biçimli kıvrık yapraklar ve küçük çiçekler olan yuvarlak tabak.',
                   'bilgi': 'Rosemaling, “gül boyama” demektir. 1700’lerde Norveç’in kırsal bölgelerinde, özellikle Telemark ve Hallingdal vadilerinde gelişti. Köylü ressamlar tahta kâseleri, sandıkları, dolapları ve duvarları kıvrık yaprak ve çiçeklerle süsledi. Fırça darbeleri çoğu zaman C ve S harflerine benzer.',
                   'adimlar': ['Ortadaki gülün yapraklarını içten dışa doğru açılan tonlarla boya.', 'Kıvrık yaprakları yeşil ya da mavi yap.', 'Kenardaki küçük daireleri iki renkle sırayla boya.']},
            'en': {'ad': 'Rosemaling (Norway)', 'h1': 'Rosemaling pattern coloring page',
                   'kisa': 'A round plate with a big rose in the middle, C- and S-shaped scrolls and little flowers around it.',
                   'bilgi': 'Rosemaling means “rose painting”. It grew in the 1700s in the countryside of Norway, especially in the Telemark and Hallingdal valleys. Village painters decorated wooden bowls, chests, cupboards and walls with curling leaves and flowers. The brushstrokes often look like the letters C and S.',
                   'adimlar': ['Color the petals of the middle rose with shades that get lighter toward the outside.', 'Make the curling leaves green or blue.', 'Color the little circles around the edge in two colors, one after another.']}}},
        {'slug': 'matyo-nakisi', 'en': 'matyo-embroidery', 'metin': {
            'tr': {'ad': 'Matyó nakışı (Macaristan)', 'h1': 'Matyó nakışı deseni boyama sayfası',
                   'kisa': 'Ortada iri bir Matyó gülü, çevresinde küçük güller, laleler ve uzun yapraklarla dolu bir çiçek demeti.',
                   'bilgi': 'Matyó nakışı, Macaristan’ın kuzeydoğusundaki Mezőkövesd çevresinde yaşayan Matyó topluluğunun el işidir. Kadınlar giysileri, önlükleri ve yastıkları rengârenk iri güller, laleler ve yapraklarla işler. Bu çiçekler bugün evlerde, modada ve binalarda da kullanılır. UNESCO, Matyó halk sanatını 2012’de somut olmayan kültürel miras listesine aldı.',
                   'adimlar': ['Büyük gülü kırmızı ve pembe gibi canlı renklerle boya.', 'Küçük güllere mavi, sarı ve mor ver.', 'Yaprakları yeşil, zemini siyah ya da koyu mavi yaparsan renkler parlar.']},
            'en': {'ad': 'Matyó embroidery (Hungary)', 'h1': 'Matyó embroidery pattern coloring page',
                   'kisa': 'A bunch of flowers with a big Matyó rose in the middle, small roses, tulips and long leaves around it.',
                   'bilgi': 'Matyó embroidery is the handwork of the Matyó community around Mezőkövesd in north-eastern Hungary. Women stitch clothes, aprons and pillows with big, colorful roses, tulips and leaves. Today the flowers also appear in homes, fashion and buildings. UNESCO added the folk art of the Matyó to its list of intangible cultural heritage in 2012.',
                   'adimlar': ['Color the big rose with bright colors such as red and pink.', 'Give the small roses blue, yellow and purple.', 'Make the leaves green; a black or dark blue background makes the colors glow.']}}},
        {'slug': 'tenango', 'en': 'tenango-embroidery', 'metin': {
            'tr': {'ad': 'Tenango nakışı (Meksika)', 'h1': 'Tenango nakışı deseni boyama sayfası',
                   'kisa': 'Ortada kuyruğunu açmış büyük bir kuş; çevresinde tavşan, geyik, küçük kuşlar ve çiçekler.',
                   'bilgi': 'Tenango nakışı, Meksika’nın Hidalgo eyaletindeki Tenango de Doria çevresinde yaşayan Otomi kadınlarının el işidir. Eski Otomi nakışından doğdu; 1960’larda kuraklık yüzünden tarla işleri azalınca kadınlar kumaşa iri hayvan ve bitki figürleri işleyip satmaya başladı. Figürler bazen tek renkle, bazen gökkuşağı renkleriyle işlenir.',
                   'adimlar': ['Önce büyük kuşu boya; kuyruk yapraklarının her birine ayrı bir renk ver.', 'Tavşanı, geyiği ve küçük kuşları canlı renklerle boya.', 'Çiçekleri tamamla; istersen hepsini tek bir renkle boyayıp tek renkli Tenango yap.']},
            'en': {'ad': 'Tenango embroidery (Mexico)', 'h1': 'Tenango embroidery pattern coloring page',
                   'kisa': 'A big bird with an open tail in the middle, with a rabbit, a deer, little birds and flowers around it.',
                   'bilgi': 'Tenango embroidery is the handwork of Otomi women around Tenango de Doria in the Mexican state of Hidalgo. It grew out of older Otomi embroidery: in the 1960s, when a drought hurt farming, women began stitching big animal and plant figures on cloth to sell. The figures are sometimes stitched in one color and sometimes in all the colors of the rainbow.',
                   'adimlar': ['Color the big bird first; give each tail feather its own color.', 'Color the rabbit, the deer and the little birds in bright colors.', 'Finish the flowers; if you like, use just one color for everything to make a one-color Tenango.']}}},
        {'slug': 'sashiko', 'en': 'sashiko', 'metin': {
            'tr': {'ad': 'Sashiko (Japonya)', 'h1': 'Sashiko deseni boyama sayfası',
                   'kisa': 'Üç bölmeli bir kumaş: yıldızlı üçgen ağ, iç içe geçen halkalar ve baklava dilimleri; kenarda teyel izi.',
                   'bilgi': 'Sashiko, Japonca “küçük batış” demektir ve ileri-geri basit teyelle yapılan bir nakıştır. Edo döneminde kırsal bölgelerdeki aileler eskiyen giysileri sağlamlaştırmak için kumaşları üst üste koyup bu teyelle diktiler. Genellikle çivit mavisi kumaşa beyaz iplik kullanılır; desenler dalga, halka, baklava ve yıldız gibi geometrik şekillerdir.',
                   'adimlar': ['Gerçek sashiko gibi zemini koyu mavi boyayıp çizgileri beyaz bırakabilirsin.', 'Ya da her bölmeyi farklı bir renk ailesiyle boya.', 'Yıldızlı ağda aynı yöne bakan üçgenleri aynı renge boyarsan yeni bir desen çıkar.']},
            'en': {'ad': 'Sashiko (Japan)', 'h1': 'Sashiko pattern coloring page',
                   'kisa': 'A cloth in three panels: a starry triangle grid, overlapping rings and diamonds, with running stitches around the edge.',
                   'bilgi': 'Sashiko means “little stabs” in Japanese: it is embroidery made with a simple running stitch. In the Edo period, families in the countryside layered fabric and stitched it this way to make worn clothes stronger. It is usually white thread on indigo-blue cloth, and the patterns are geometric shapes such as waves, rings, diamonds and stars.',
                   'adimlar': ['Like real sashiko, you can color the background dark blue and leave the lines white.', 'Or color each panel with a different family of colors.', 'In the starry grid, color the triangles that point the same way in the same color and a new pattern appears.']}}},
        {'slug': 'wycinanki', 'en': 'wycinanki-paper-cut', 'metin': {
            'tr': {'ad': 'Wycinanki (Polonya)', 'h1': 'Wycinanki kâğıt kesme deseni boyama sayfası',
                   'kisa': 'Ortada çiçekli bir dal, iki yanında karşılıklı horozlar; iki yarısı birbirinin aynısı.',
                   'bilgi': 'Wycinanki, Polonya’nın köylerinde renkli kâğıtları katlayıp makasla keserek yapılan halk süsüdür. Eskiden evlerin duvarlarına ve tavan kirişlerine yapıştırılırdı. Łowicz bölgesinde kat kat renkli kâğıtlar üst üste konur; horozlar, çiçekler ve yapraklar en sevilen figürlerdir.',
                   'adimlar': ['Önce ortadaki dalı ve tepedeki çiçeği boya.', 'İki horozu aynı renklerle boya; desen iki yanda eş olsun.', 'Yapraklara ve lalelere parlak renkler ver; her katmana ayrı bir renk seç.']},
            'en': {'ad': 'Wycinanki (Poland)', 'h1': 'Wycinanki paper-cut pattern coloring page',
                   'kisa': 'A flowering branch in the middle with two roosters facing each other; both halves match.',
                   'bilgi': 'Wycinanki is a Polish folk decoration made by folding colored paper and cutting it with scissors. Village families used to glue them on walls and ceiling beams. In the Łowicz region, layers of colored paper are stacked on top of each other, and roosters, flowers and leaves are the favorite figures.',
                   'adimlar': ['Color the branch in the middle and the flower on top first.', 'Color both roosters the same way so the two sides match.', 'Give the leaves and tulips bright colors; choose a different color for each layer.']}}},
        {'slug': 'buta', 'en': 'paisley-pattern', 'metin': {
            'tr': {'ad': 'Buta deseni (İran ve Hindistan)', 'h1': 'Buta (paisley) deseni boyama sayfası',
                   'kisa': 'Kıvrık damla biçimli altı büyük buta, aralarında küçük çiçekler ve noktalı bir kenar.',
                   'bilgi': 'Buta, ucu kıvrık bir damlaya benzeyen eski bir süs motifidir. İran’da ve Hindistan’da yüzlerce yıldır kumaşlara, halılara ve şallara işlenir; Kaşmir şalları onu bütün dünyaya tanıttı. Avrupa’da İskoçya’daki Paisley kasabasında çok dokunduğu için “paisley” diye de bilinir.',
                   'adimlar': ['Önce büyük butaların dış çizgisini ve içini iki farklı renkle boya.', 'İçteki halkalara ve noktalara canlı renkler ver.', 'Küçük çiçekleri ve kenardaki noktaları tamamla.']},
            'en': {'ad': 'Paisley pattern (Iran and India)', 'h1': 'Paisley pattern coloring page',
                   'kisa': 'Six big curling teardrop shapes, little flowers in between and a dotted border.',
                   'bilgi': 'Paisley, called buta in Persian, is an old motif shaped like a teardrop with a curled tip. For hundreds of years it has decorated cloth, carpets and shawls in Iran and India, and Kashmir shawls made it famous around the world. In Europe it took the name of Paisley, a Scottish town where it was woven a lot.',
                   'adimlar': ['Color the outline and the inside of the big paisleys in two different colors.', 'Give the inner rings and dots bright colors.', 'Finish the little flowers and the dots around the border.']}}},
        {'slug': 'ndebele', 'en': 'ndebele-house-painting', 'metin': {
            'tr': {'ad': 'Ndebele ev boyaması (Güney Afrika)', 'h1': 'Ndebele ev boyaması deseni boyama sayfası',
                   'kisa': 'Ortada bir kapı, iki yanında kalın siyah çizgili, basamaklı ve üçgenli geometrik paneller.',
                   'bilgi': 'Güney Afrika’daki Ndebele halkının kadınları evlerinin ön duvarlarını kalın siyah çizgiler ve parlak renklerle boyar. Desenler düz çizgilerden, basamaklardan ve üçgenlerden oluşur; iki yan çoğu zaman birbirinin aynısıdır. Bu sanat anneden kıza öğretilir ve her ev kendi desenini taşır.',
                   'adimlar': ['Önce siyah kalın çizgileri bir kez daha geç.', 'Panelleri kırmızı, sarı, mavi ve yeşil gibi parlak renklerle boya.', 'İki yanı aynı renklerle boya; desen kapının iki tarafında eş olsun.']},
            'en': {'ad': 'Ndebele house painting (South Africa)', 'h1': 'Ndebele house painting pattern coloring page',
                   'kisa': 'A door in the middle with stepped and triangle panels outlined in thick black lines on both sides.',
                   'bilgi': 'Women of the Ndebele people in South Africa paint the front walls of their homes with thick black outlines and bright colors. The patterns are made of straight lines, steps and triangles, and both sides often match. The art is taught from mother to daughter, and every house carries its own design.',
                   'adimlar': ['Go over the thick black lines once more first.', 'Color the panels with bright colors such as red, yellow, blue and green.', 'Use the same colors on both sides so the pattern matches around the door.']}}},
        {'slug': 'ebru-lale', 'en': 'ebru-marbled-tulip', 'metin': {
            'tr': {'ad': 'Ebru lalesi (Türkiye)', 'h1': 'Ebru lalesi deseni boyama sayfası',
                   'kisa': 'Dalgalı ebru çizgileri üstünde katmanlı bir lale, yaprakları ve köşelerde küçük papatyalar.',
                   'bilgi': 'Ebru, kıvamlı suyun üstüne damlatılan boyaların ince bir çubukla çekilip kâğıda alınmasıyla yapılan bir Türk kâğıt sanatıdır. Zemindeki dalgalı çizgilere battal ya da taraklı ebru denir. Ustalar boyaları iç içe damlatıp çekerek lale, karanfil ve papatya gibi çiçekler yapar.',
                   'adimlar': ['Zemindeki dalgalı çizgilerin arasını sırayla iki üç renkle boya.', 'Laleyi dıştan içe doğru koyudan açığa boya: kırmızı, turuncu, sarı.', 'Sap ve yaprakları yeşile, papatyaları beyaz ve sarıya boya.']},
            'en': {'ad': 'Ebru marbled tulip (Türkiye)', 'h1': 'Ebru marbled tulip pattern coloring page',
                   'kisa': 'A layered tulip with leaves on wavy marbling lines, with small daisies in the corners.',
                   'bilgi': 'Ebru is a Turkish paper art: drops of paint are floated on thickened water, pulled into shapes with a thin stick and then lifted onto paper. The wavy lines in the background are called combed marbling. Masters drop colors inside each other and pull them to make flowers such as tulips, carnations and daisies.',
                   'adimlar': ['Color between the wavy background lines with two or three colors in turn.', 'Color the tulip from dark to light, outside to inside: red, orange, yellow.', 'Color the stem and leaves green and the daisies white and yellow.']}}},
        {'slug': 'maori-koru', 'en': 'maori-koru-pattern', 'metin': {
            'tr': {'ad': 'Maori koru deseni (Yeni Zelanda)', 'h1': 'Maori koru deseni boyama sayfası',
                   'kisa': 'Ortada iki büyük sarmal koru, köşelerde küçük korular, üstte ve altta üçgen dişli bant.',
                   'bilgi': 'Koru, Yeni Zelanda’daki Maori halkının sanatında açılmakta olan eğrelti filizini anlatan sarmaldır. Yeni bir başlangıcı, büyümeyi ve huzuru temsil eder. Koru desenleri ahşap oymalarda, evlerin süslerinde ve kumaşlarda görülür.',
                   'adimlar': ['Önce iki büyük sarmalın içindeki beyaz yolu tek renkle boya.', 'Köşelerdeki küçük koruları başka bir renkle boya.', 'Üst ve alt banttaki üçgenleri bir koyu bir açık renk sırasıyla boya.']},
            'en': {'ad': 'Maori koru pattern (New Zealand)', 'h1': 'Maori koru pattern coloring page',
                   'kisa': 'Two large koru spirals in the middle, small korus in the corners and a band of triangle teeth at top and bottom.',
                   'bilgi': 'The koru is a spiral in Māori art from New Zealand that shows a young fern frond as it unfurls. It stands for new beginnings, growth and peace. Koru patterns appear in wood carving, on meeting houses and on fabric.',
                   'adimlar': ['First color the white path inside the two big spirals with one color.', 'Color the small corner korus with another color.', 'Color the triangles in the top and bottom bands dark, light, dark, light.']}}},
        {'slug': 'bogolan', 'en': 'bogolan-mud-cloth', 'metin': {
            'tr': {'ad': 'Bogolan çamur kumaşı (Mali)', 'h1': 'Bogolan çamur kumaşı deseni boyama sayfası',
                   'kisa': 'On iki kare panelde noktalar, zikzaklar, artılar, iç içe baklavalar, çizgiler ve dalgalar.',
                   'bilgi': 'Bogolan, Mali’de pamuklu kumaşın yapraklardan yapılan boya ve nehir çamuruyla desenlenmesiyle yapılan geleneksel bir kumaştır. Desenler genellikle kare panellere bölünür ve her işaretin bir anlamı vardır. Kahverengi, krem ve siyah onun bilinen renkleridir.',
                   'adimlar': ['Kumaşın gerçek renklerini dene: kahverengi, krem ve siyah.', 'Bir paneli koyu, yanındakini açık boya; dama gibi sırala.', 'Noktaları ve çizgileri zemin renginden farklı boya ki desen görünsün.']},
            'en': {'ad': 'Bogolan mud cloth (Mali)', 'h1': 'Bogolan mud cloth pattern coloring page',
                   'kisa': 'Twelve square panels with dots, zigzags, crosses, nested diamonds, stripes and waves.',
                   'bilgi': 'Bogolan is a traditional cloth from Mali, made by painting cotton with leaf dyes and river mud. The patterns are usually divided into square panels, and each mark has a meaning. Brown, cream and black are its best-known colors.',
                   'adimlar': ['Try the cloth’s real colors: brown, cream and black.', 'Color one panel dark and the next one light, like a checkerboard.', 'Color the dots and lines differently from the background so the pattern shows.']}}},
        {'slug': 'shippo', 'en': 'shippo-pattern', 'metin': {
            'tr': {'ad': 'Shippo deseni (Japonya)', 'h1': 'Shippo deseni boyama sayfası',
                   'kisa': 'Üst üste binen eşit dairelerden oluşan ağ, dört yapraklı çiçeklere benzeyen şekiller ve küçük çiçek düğmeleri.',
                   'bilgi': 'Shippo, Japonya’da eşit dairelerin üst üste bindirilmesiyle yapılan geleneksel bir desendir. Adı "yedi hazine" demektir ve uyumu, bolluğu anlatır. Kimonolarda, seramiklerde ve kâğıt süslerde görülür.',
                   'adimlar': ['Önce çiçeğe benzeyen yaprak şekillerini tek renkle boya.', 'Aradaki yıldız gibi boşlukları başka bir renkle boya.', 'Küçük çiçek düğmelerini parlak bir renkle boya.']},
            'en': {'ad': 'Shippo pattern (Japan)', 'h1': 'Shippo pattern coloring page',
                   'kisa': 'A grid of overlapping equal circles, shapes that look like four-petal flowers and small flower buttons.',
                   'bilgi': 'Shippo is a traditional Japanese pattern made by overlapping equal circles. Its name means "seven treasures", and it stands for harmony and plenty. It appears on kimonos, ceramics and paper decorations.',
                   'adimlar': ['First color the petal shapes with one color.', 'Color the star-like spaces between them with another color.', 'Color the little flower buttons with a bright color.']}}},
        {'slug': 'kelt-dugumu', 'en': 'celtic-knotwork', 'metin': {
            'tr': {'ad': 'Kelt düğüm işi (İrlanda, İskoçya)', 'h1': 'Kelt düğüm işi deseni boyama sayfası',
                   'kisa': 'Bir üstten bir alttan geçen iki şeritli beş örgü bandı, aralarında düz şeritler ve gözlerde küçük noktalar.',
                   'bilgi': 'Kelt düğüm işi İrlanda, İskoçya ve Galler’de çok eski zamanlardan beri yapılan bir süslemedir. Şeritler birbirinin bir üstünden bir altından geçer ve hiç bitmeyen bir örgü oluşturur. Eski el yazması kitaplarda, taş oymalarda ve takılarda görülür.',
                   'adimlar': ['Her banttaki iki şeridi iki farklı renkle boya; bir şeridi sonuna kadar izle.', 'Şeritlerin arasındaki göz şekillerini açık bir renkle boya.', 'Bantların arasındaki düz şeritleri koyu bir renkle boya.']},
            'en': {'ad': 'Celtic knotwork (Ireland, Scotland)', 'h1': 'Celtic knotwork pattern coloring page',
                   'kisa': 'Five bands of two strands weaving over and under, plain stripes between them and small dots in the eyes.',
                   'bilgi': 'Celtic knotwork is an ancient decoration from Ireland, Scotland and Wales. The strands pass over and under each other and make a braid with no end. It appears in old handwritten books, stone carvings and jewelry.',
                   'adimlar': ['Color the two strands in each band with two different colors; follow one strand to the end.', 'Color the eye shapes between the strands with a light color.', 'Color the plain stripes between the bands with a dark color.']}}},
        {'slug': 'ikat', 'en': 'ikat-pattern', 'metin': {
            'tr': {'ad': 'İkat deseni', 'h1': 'İkat deseni boyama sayfası',
                   'kisa': 'Kenarları basamak basamak üç sütun büyük baklava, içlerinde küçük baklavalar ve aralarda ok motifli şeritler.',
                   'bilgi': 'İkat, iplikler dokunmadan önce bağlanıp boyandığı eski bir dokuma yöntemidir. Bu yüzden motiflerin kenarı basamaklı ve hafif dağınık görünür. Orta Asya’da, Endonezya’da ve Hindistan’da yapılır.',
                   'adimlar': ['Önce büyük baklavaları tek renkle boya.', 'İçteki küçük baklavaları ve noktaları başka renklerle boya.', 'Ok motifli şeritleri koyu bir renkle boya.']},
            'en': {'ad': 'Ikat pattern', 'h1': 'Ikat pattern coloring page',
                   'kisa': 'Three columns of large step-edged diamonds with small diamonds inside and arrow-patterned stripes between them.',
                   'bilgi': 'Ikat is an old weaving method where threads are tied and dyed before weaving. That is why the edges of its shapes look stepped and a little blurry. It is made in Central Asia, Indonesia and India.',
                   'adimlar': ['First color the big diamonds with one color.', 'Color the small diamonds and dots inside with other colors.', 'Color the arrow stripes with a dark color.']}}},
        {'slug': 'suzani', 'en': 'suzani-embroidery', 'metin': {
            'tr': {'ad': 'Suzani nakışı', 'h1': 'Suzani nakışı boyama sayfası',
                   'kisa': 'Ortada güneş gibi büyük bir çiçek madalyonu, köşelerde dört küçük madalyon, aralarda yapraklı dallar ve noktalı kenar.',
                   'bilgi': 'Suzani, Özbekistan ve Tacikistan’da pamuklu kumaşa renkli iplikle işlenen büyük örtülerdir. Üzerlerinde iri yuvarlak çiçekler ve kıvrık dallar olur. Eskiden çeyiz için aylarca işlenirdi.',
                   'adimlar': ['Önce ortadaki büyük madalyonun yapraklarını boya.', 'Köşedeki küçük madalyonları ve dalları boya.', 'Kenardaki noktaları sırayla iki renkle boya.']},
            'en': {'ad': 'Suzani embroidery', 'h1': 'Suzani embroidery coloring page',
                   'kisa': 'A large sun-like flower medallion in the middle, four small medallions in the corners, leafy branches between them and a dotted border.',
                   'bilgi': 'Suzani are large cloths from Uzbekistan and Tajikistan, embroidered with colorful thread on cotton. They are covered with big round flowers and curling branches. In the past, families spent months stitching them.',
                   'adimlar': ['First color the petals of the big medallion in the middle.', 'Color the small corner medallions and the branches.', 'Color the dots on the border with two colors, one after another.']}}},
        {'slug': 'kuba-kumasi', 'en': 'kuba-cloth', 'metin': {
            'tr': {'ad': 'Kuba kumaşı', 'h1': 'Kuba kumaşı boyama sayfası',
                   'kisa': 'Yan yana dizilmiş, her biri başka desenli kareler: zikzaklar, iç içe kareler, eğik şeritler, baklavalar ve kıvrık kutular.',
                   'bilgi': 'Kuba kumaşı Kongo’da rafya bitkisinin liflerinden dokunur ve işlenir. Desenler bilerek biraz düzensiz yapılır, çünkü her kare yeni bir fikirdir. Bu kumaşlar ressamlara bile ilham vermiştir.',
                   'adimlar': ['Her kareye kendi rengini seç.', 'Zikzak ve şeritleri iki renkle sırayla boya.', 'Kıvrık kutuları koyu bir renkle boyayıp öne çıkar.']},
            'en': {'ad': 'Kuba cloth', 'h1': 'Kuba cloth coloring page',
                   'kisa': 'Squares side by side, each with a different pattern: zigzags, nested squares, slanted stripes, diamonds and twisting boxes.',
                   'bilgi': 'Kuba cloth is woven and embroidered from raffia palm fibers in Congo. The patterns are made a little uneven on purpose, because every square is a new idea. These cloths have even inspired famous painters.',
                   'adimlar': ['Choose a color for each square.', 'Color the zigzags and stripes with two colors in turn.', 'Make the twisting boxes stand out with a dark color.']}}},
        {'slug': 'hmong-nakisi', 'en': 'hmong-embroidery', 'metin': {
            'tr': {'ad': 'Hmong nakışı', 'h1': 'Hmong nakışı boyama sayfası',
                   'kisa': 'Ortada dört kıvrık salyangoz sarmalı olan büyük kare, basamaklı kenarlar, testere dişi üçgenli çerçeve ve köşelerde sarmallı küçük kareler.',
                   'bilgi': 'Hmong halkı Güneydoğu Asya’nın dağlarında yaşar. Paj ntaub denen işlerinde kumaş katları kesilir, kenarları içe kıvrılıp dikilir. Kıvrık salyangoz motifi ailenin birlikte büyümesini anlatır.',
                   'adimlar': ['Önce büyük kareyi ve köşe karelerini boya.', 'Sarmalları parlak bir renkle boya.', 'Testere dişi üçgenleri iki renkle sırayla boya.']},
            'en': {'ad': 'Hmong embroidery', 'h1': 'Hmong embroidery coloring page',
                   'kisa': 'A big square with four curling snail spirals in the middle, stepped edges, a frame of sawtooth triangles and small spiral squares in the corners.',
                   'bilgi': 'The Hmong people live in the mountains of Southeast Asia. In their needlework, called paj ntaub, layers of cloth are cut and their edges are folded under and stitched. The curling snail shape stands for a family growing together.',
                   'adimlar': ['First color the big square and the corner squares.', 'Color the spirals with a bright color.', 'Color the sawtooth triangles with two colors in turn.']}}},
        {'slug': 'yunan-meandiri', 'en': 'greek-key', 'metin': {
            'tr': {'ad': 'Yunan meandırı', 'h1': 'Yunan meandırı boyama sayfası',
                   'kisa': 'Üstte ve altta dik açılarla kıvrılan meandır şeritleri; ortada meandır bandı olan bir amfora ve iki zeytin dalı.',
                   'bilgi': 'Meandır, tek bir çizginin hiç kopmadan köşe köşe kıvrılarak tekrar ettiği bir desendir. Adını Anadolu’daki çok kıvrımlı Menderes nehrinden alır. Antik Yunan’da vazoları, duvarları ve kumaşları süslerdi.',
                   'adimlar': ['Meandır şeritlerini tek bir koyu renkle boya.', 'Amforayı turuncu ya da kiremit rengiyle boya.', 'Zeytin dallarına yeşil, noktalara siyah ver.']},
            'en': {'ad': 'Greek key', 'h1': 'Greek key coloring page',
                   'kisa': 'Meander borders that turn at right angles above and below; in the middle an amphora with a meander band and two olive branches.',
                   'bilgi': 'The meander is a pattern in which one unbroken line turns corner after corner and repeats. It is named after the very winding Meander river in Anatolia. In ancient Greece it decorated vases, walls and cloth.',
                   'adimlar': ['Color the meander borders with one dark color.', 'Color the amphora orange or terracotta.', 'Make the olive branches green and the dots black.']}}},
        {'slug': 'tapa-kumasi', 'en': 'tapa-cloth', 'metin': {
            'tr': {'ad': 'Tapa kumaşı', 'h1': 'Tapa kumaşı boyama sayfası',
                   'kisa': 'Dokuz kareli bir tapa: üçgen sıraları, baklavalar, eğrelti yaprakları, çizgiler ve ortada bir kaplumbağa.',
                   'bilgi': 'Tapa, Samoa, Tonga ve Fiji gibi Pasifik adalarında ağaç kabuğunun dövülerek inceltilmesiyle yapılan bir kumaştır. Üstüne kahverengi ve siyah boyayla kalın geometrik desenler basılır. Kaplumbağa ve yaprak motifleri deniz ile adayı anlatır.',
                   'adimlar': ['Zemini açık bej ya da krem bırak.', 'Desenleri kahverengi ve siyahla boya.', 'Kaplumbağaya istersen bir renk daha ekle.']},
            'en': {'ad': 'Tapa cloth', 'h1': 'Tapa cloth coloring page',
                   'kisa': 'A nine-square tapa: rows of triangles, diamonds, fern leaves, lines and a turtle in the middle.',
                   'bilgi': 'Tapa is a cloth made on Pacific islands such as Samoa, Tonga and Fiji by beating tree bark until it is thin. Bold geometric patterns are printed on it in brown and black. Turtle and leaf motifs tell about the sea and the island.',
                   'adimlar': ['Leave the background light beige or cream.', 'Color the patterns brown and black.', 'Add one more color to the turtle if you like.']}}},
        {'slug': 'sadu-dokuma', 'en': 'sadu-weaving', 'metin': {
            'tr': {'ad': 'Sadu dokuması', 'h1': 'Sadu dokuması boyama sayfası',
                   'kisa': 'Yatay bantlarda üçgen sıraları, zincir baklavalar, zikzaklar ve basamaklar; ortada içi noktalı büyük baklavalar ve altta püsküller.',
                   'bilgi': 'Sadu, Arap yarımadasındaki çöl göçebelerinin yünle dokuduğu uzun, renkli şeritlerdir. Çadır duvarı, minder ve heybe olurdu. Desenler hep yatay bantlar hâlinde dizilir ve çoğunlukla kırmızı, siyah ve beyazla dokunur.',
                   'adimlar': ['Bantları sırayla kırmızı, siyah ve beyazla boya.', 'Ortadaki baklavalara turuncu ya da sarı ver.', 'Püskülleri istediğin renge boya.']},
            'en': {'ad': 'Sadu weaving', 'h1': 'Sadu weaving coloring page',
                   'kisa': 'Horizontal bands of triangle rows, linked diamonds, zigzags and steps; big dotted diamonds in the middle and tassels at the bottom.',
                   'bilgi': 'Sadu is the long, colorful woven strips made from wool by desert nomads of the Arabian Peninsula. They became tent walls, cushions and saddle bags. The patterns always run in horizontal bands and are mostly woven in red, black and white.',
                   'adimlar': ['Color the bands in turn with red, black and white.', 'Give the diamonds in the middle orange or yellow.', 'Color the tassels any color you like.']}}},
        {'slug': 'kantha-nakisi', 'en': 'kantha-embroidery', 'metin': {
            'tr': {'ad': 'Kantha nakışı', 'h1': 'Kantha nakışı boyama sayfası',
                   'kisa': 'Ortada büyük bir çiçek madalyonu; köşelerde balık ve kuşlar, kenarlarda küçük çiçekler, yapraklı dallar ve dalgalı bordür. Dikişler kesik çizgiyle gösterildi.',
                   'bilgi': 'Kantha, Bengal’de eski kumaşların üst üste konup baştan sona ince teyel dikişiyle işlenmesiyle yapılan yorgan ve örtülerdir. Kadınlar bu örtülere balık, kuş, çiçek ve yaprak işlerdi. Kesik kesik dikiş çizgileri kumaşa dalgalı bir doku verir.',
                   'adimlar': ['Madalyondaki yaprakları sıcak renklerle boya.', 'Balıklara ve kuşlara mavi ve yeşil ver.', 'Kesik dikiş çizgilerini renkli kalemle üstünden geç.']},
            'en': {'ad': 'Kantha embroidery', 'h1': 'Kantha embroidery coloring page',
                   'kisa': 'A big flower medallion in the middle; fish and birds in the corners, small flowers, leafy sprigs and a wavy border along the edges. The stitches are shown as dashed lines.',
                   'bilgi': 'Kantha is the quilts and covers made in Bengal by layering old cloth and stitching it all over with small running stitches. Women embroidered fish, birds, flowers and leaves on them. The dashed lines of stitches give the cloth a rippled texture.',
                   'adimlar': ['Color the medallion petals with warm colors.', 'Give the fish and birds blue and green.', 'Trace over the dashed stitch lines with a colored pencil.']}}},
        {'slug': 'ekose', 'en': 'tartan', 'metin': {
            'tr': {'ad': 'Ekose (tartan)', 'h1': 'Ekose (tartan) deseni boyama sayfası',
                   'kisa': 'Dikey ve yatay geniş, orta ve ince şeritlerin birbirini kestiği kareli bir atkı; altta saçaklar.',
                   'bilgi': 'Ekose, İskoçya’da yünlü kumaşlara dokunan kareli desendir; İngilizcede tartan denir. Renkli şeritler hem enine hem boyuna aynı sırayla tekrar eder. Şeritlerin kesiştiği yerlerde iki rengin karışımı gibi görünen yeni kareler çıkar.',
                   'adimlar': ['Dikey şeritleri bir renkle, yatay şeritleri başka bir renkle boya.', 'Şeritlerin kesiştiği karelere iki rengin karışımını ver.', 'Saçakları atkının ana rengiyle boya.']},
            'en': {'ad': 'Tartan', 'h1': 'Tartan pattern coloring page',
                   'kisa': 'A checked scarf where wide, medium and thin stripes cross up and down and side to side, with a fringe at the bottom.',
                   'bilgi': 'Tartan is the checked pattern woven into woollen cloth in Scotland. The colored stripes repeat in the same order both across and down. Where stripes cross, new squares appear that look like a mix of the two colors.',
                   'adimlar': ['Color the up-and-down stripes with one color and the side-to-side stripes with another.', 'Give the squares where stripes cross a mix of the two colors.', 'Color the fringe with the main color of the scarf.']}}},
        {'slug': 'hawaii-yorgani', 'en': 'hawaiian-quilt', 'metin': {
            'tr': {'ad': 'Hawaii yorganı', 'h1': 'Hawaii yorganı deseni boyama sayfası',
                   'kisa': 'Ortada sekiz ekmek ağacı yaprağından bir madalyon, çevresinde dalga dikişler ve kenarda yapraklı sarmaşık bordür.',
                   'bilgi': 'Hawaii yorganlarında tek renk bir kumaş, kâğıt keser gibi katlanıp büyük bir desen hâlinde kesilir ve beyaz zeminin üstüne dikilir. En sevilen motif ekmek ağacı yaprağıdır. Desenin çevresine su dalgaları gibi sıra sıra dikiş atılır.',
                   'adimlar': ['Yaprak madalyonunu tek bir koyu renkle boya.', 'Zemini açık bırak ya da çok açık bir renk ver.', 'Kenardaki sarmaşığı madalyonla aynı renge boya.']},
            'en': {'ad': 'Hawaiian quilt', 'h1': 'Hawaiian quilt pattern coloring page',
                   'kisa': 'A medallion of eight breadfruit leaves in the middle, rings of wavy stitches around it and a leafy vine border.',
                   'bilgi': 'In Hawaiian quilts, one plain piece of cloth is folded and cut into a big design, like cutting paper, then sewn onto a white background. The favorite motif is the breadfruit leaf. Rows of stitches go around the design like ripples on water.',
                   'adimlar': ['Color the leaf medallion with one dark color.', 'Leave the background white or give it a very light color.', 'Color the vine on the border the same color as the medallion.']}}},
     ]},
    {'slug': 'renk-ve-boya', 'en': 'color-and-paint', 'yas': '5–12', 'renk': '#DCE8F4', 'metin': {
        'tr': {'ad': 'Renk ve boya', 'h1': 'Renk ve boya alıştırma kâğıtları: renk çemberi, renk karıştırma',
               'aciklama': 'Renk çemberi, renk karıştırma kartı, sıcak ve soğuk renkler, açık-koyu ton merdiveni, suluboya '
                           've pastel alıştırma kâğıtları. Ücretsiz A4 PDF.',
               'giris': 'Renkleri tanımak, resim yapmanın temelidir. Bu kâğıtlarla çocuk ana ve ara renkleri, sıcak ve '
                        'soğuk renkleri, açık ve koyu tonları deneyerek öğrenir; suluboya ve pastelle ilk teknikleri dener.',
               'rehber': 'Renk kâğıtlarında doğru ya da yanlış yoktur; önemli olan denemek. Masaya eski bir gazete serin, '
                         'suluboyada iki kap su kullanın (biri fırçayı temizlemek, biri boyayı açmak için). Kuru boya, pastel '
                         've suluboya aynı kâğıtta denenebilir. Bitince sonuçları yan yana koyup hangi rengin nasıl '
                         'oluştuğunu birlikte konuşun.'},
        'en': {'ad': 'Color and paint', 'h1': 'Color and paint practice sheets: color wheel, color mixing',
               'aciklama': 'Color wheel, color mixing card, warm and cool colors, a light-to-dark value scale, watercolor '
                           'and oil pastel practice sheets. Free A4 PDF.',
               'giris': 'Knowing colors is the basis of making pictures. With these sheets children learn primary and '
                        'secondary colors, warm and cool colors and light and dark shades by trying them out, and test '
                        'their first watercolor and pastel techniques.',
               'rehber': 'There is no right or wrong on a color sheet; what matters is trying. Cover the table with old '
                         'newspaper and use two cups of water for watercolor (one to clean the brush, one to thin the '
                         'paint). Colored pencils, pastels and watercolor can all be tried on the same sheet. When you '
                         'finish, put the results side by side and talk about how each color was made.'}},
     'ogeler': [
        {'slug': 'renk-cemberi', 'en': 'color-wheel', 'metin': {
            'tr': {'ad': 'Renk çemberi', 'h1': 'Boş renk çemberi çalışma kâğıdı',
                   'kisa': 'Ana renklerin yeri işaretli, 12 dilimli boş renk çemberi ve gri ton şeridi.',
                   'bilgi': 'Renk çemberinde üç ana renk vardır: kırmızı, sarı ve mavi. İki ana renk karışınca ara renk '
                            'olur: turuncu, yeşil ve mor. Aralarda kalan dilimler de komşu iki rengin karışımıdır. Çemberde '
                            'karşı karşıya duran renklere zıt renk denir; yan yana konunca birbirini parlatır.',
                   'adimlar': ['Renkli noktaların yanındaki dilimleri ana renklerle boya.', 'İki noktalı dilimlere o iki rengin karışımını yap.',
                               'Kalan dilimleri komşularının karışımıyla doldur.']},
            'en': {'ad': 'Color wheel', 'h1': 'Blank color wheel worksheet',
                   'kisa': 'A blank 12-part color wheel with the primary colors marked, plus a gray value strip.',
                   'bilgi': 'A color wheel has three primary colors: red, yellow and blue. Mixing two primaries makes a '
                            'secondary color: orange, green and purple. The parts in between are mixes of their two '
                            'neighbors. Colors opposite each other on the wheel are called complementary; side by side, '
                            'they make each other look brighter.',
                   'adimlar': ['Paint the parts next to the colored dots with the primary colors.',
                               'For parts with two dots, mix those two colors.', 'Fill the rest with a mix of their neighbors.']}}},
        {'slug': 'renk-karistirma', 'en': 'color-mixing', 'metin': {
            'tr': {'ad': 'Renk karıştırma kartı', 'h1': 'Renk karıştırma çalışma kâğıdı',
                   'kisa': 'İki renk toplanınca hangi renk çıkar? Beş karışım, beş boş daire.',
                   'bilgi': 'Kırmızı ile sarı turuncuyu, sarı ile mavi yeşili, mavi ile kırmızı moru verir. Bir renge beyaz '
                            'katınca açık tonu, siyah katınca koyu tonu elde edilir. Suluboyada beyaz yerine su eklemek de '
                            'rengi açar. Karışımı önce paletin kenarında küçük bir damla ile denemek iyi bir alışkanlıktır.',
                   'adimlar': ['İlk iki daireye bak ve renkleri paletinde karıştır.', 'Çıkan rengi boş daireye boya.',
                               'Bütün satırları bitirince sonuçları birbirleriyle karşılaştır.']},
            'en': {'ad': 'Color mixing card', 'h1': 'Color mixing worksheet',
                   'kisa': 'What color do two colors make? Five mixes, five empty circles.',
                   'bilgi': 'Red and yellow make orange, yellow and blue make green, and blue and red make purple. Adding '
                            'white to a color makes a lighter tint, and adding black makes a darker shade. In watercolor, '
                            'adding water instead of white also lightens the color. Testing a mix with a small drop at the '
                            'edge of the palette first is a good habit.',
                   'adimlar': ['Look at the first two circles and mix those colors on your palette.',
                               'Paint the result in the empty circle.', 'When every row is done, compare the results.']}}},
        {'slug': 'sicak-soguk', 'en': 'warm-and-cool-colors', 'metin': {
            'tr': {'ad': 'Sıcak ve soğuk renkler', 'h1': 'Sıcak ve soğuk renkler çalışma kâğıdı',
                   'kisa': 'Aynı manzarayı bir kez sıcak, bir kez soğuk renklerle boya ve farkı gör.',
                   'bilgi': 'Kırmızı, turuncu ve sarı sıcak renklerdir; güneşi ve ateşi hatırlatır. Mavi, yeşil ve mor soğuk '
                            'renklerdir; suyu, gölgeyi ve geceyi hatırlatır. Aynı resim sıcak renklerle neşeli ve hareketli, '
                            'soğuk renklerle sakin ve serin görünür. Ressamlar bu farkı resimlerinde duygu anlatmak için kullanır.',
                   'adimlar': ['Üstteki manzarayı yalnız kırmızı, turuncu ve sarıyla boya.', 'Alttakini yalnız mavi, yeşil ve morla boya.',
                               'İki resme bak: hangisi sıcak, hangisi serin hissettiriyor?']},
            'en': {'ad': 'Warm and cool colors', 'h1': 'Warm and cool colors worksheet',
                   'kisa': 'Color the same landscape once in warm and once in cool colors and see the difference.',
                   'bilgi': 'Red, orange and yellow are warm colors; they remind us of the sun and fire. Blue, green and '
                            'purple are cool colors; they remind us of water, shade and night. The same picture looks cheerful '
                            'and lively in warm colors and calm and fresh in cool colors. Artists use this difference to show feelings.',
                   'adimlar': ['Color the top landscape using only red, orange and yellow.',
                               'Color the bottom one using only blue, green and purple.',
                               'Compare them: which one feels warm, and which one feels cool?']}}},
        {'slug': 'ton-merdiveni', 'en': 'value-scale', 'metin': {
            'tr': {'ad': 'Açık-koyu ton merdiveni', 'h1': 'Açık ve koyu ton merdiveni çalışma kâğıdı',
                   'kisa': 'Kalemle ve renklerle açıktan koyuya altı kutu; altta ışık alan bir top.',
                   'bilgi': 'Bir rengin açıktan koyuya değişen hallerine ton denir. Kurşun kalemde ton, kalemi ne kadar '
                            'bastırdığına bağlıdır: hafif basınca açık, sert basınca koyu çıkar. Bir cismi gerçek gibi '
                            'göstermek için ışığın geldiği tarafı açık, karşı tarafı koyu boyarız; bu yüzden top yuvarlak görünür.',
                   'adimlar': ['Her sırada beyazdan en koyuya doğru kutuları giderek koyulaştır.',
                               'Topun güneşe bakan yanını açık bırak, karşı yanı koyu boya.', 'Topun altındaki gölgeyi en koyu yap.']},
            'en': {'ad': 'Light-to-dark value scale', 'h1': 'Value scale worksheet: light to dark',
                   'kisa': 'Six boxes from light to dark in pencil and color, plus a ball in the light.',
                   'bilgi': 'The light-to-dark versions of a color are called values or shades. With a pencil, the value '
                            'depends on how hard you press: a light touch is pale, a firm one is dark. To make an object look '
                            'real, we color the side facing the light lightly and the opposite side darker; that is why the '
                            'ball looks round.',
                   'adimlar': ['In each row, make the boxes darker step by step from white to the darkest.',
                               'Leave the side of the ball facing the sun light and make the other side dark.',
                               'Make the shadow under the ball the darkest part.']}}},
        {'slug': 'suluboya-alistirma', 'en': 'watercolor-practice', 'metin': {
            'tr': {'ad': 'Suluboya alıştırması', 'h1': 'Suluboya teknikleri alıştırma kâğıdı',
                   'kisa': 'Dört teknik kutusu: düz boya, koyudan açığa, ıslak üstüne ıslak, kuru fırça; altta bir balon.',
                   'bilgi': 'Suluboyada su miktarı her şeydir. Düz boyada kutu tek tonla doldurulur. Koyudan açığa geçişte '
                            'her sırada fırçaya biraz daha su alınır. Islak kâğıda boya değince renk kendiliğinden yayılır. '
                            'Neredeyse kuru fırça ise pürüzlü, çimen ya da ağaç kabuğu gibi bir iz bırakır. Kalın kâğıda '
                            'yazdırmak sonucu güzelleştirir.',
                   'adimlar': ['Her kutunun köşesindeki küçük resme bak ve o tekniği dene.',
                               'Kutular kuruyunca hangisini en çok sevdiğini seç.', 'Seçtiğin teknikle balonu boya.']},
            'en': {'ad': 'Watercolor practice', 'h1': 'Watercolor techniques practice sheet',
                   'kisa': 'Four technique boxes: flat wash, dark to light, wet on wet and dry brush, plus a balloon.',
                   'bilgi': 'In watercolor, the amount of water is everything. A flat wash fills the box in one even tone. For '
                            'a dark-to-light gradient, add a little more water to the brush on each row. When paint touches '
                            'wet paper, the color spreads by itself. An almost dry brush leaves a rough mark, like grass or '
                            'tree bark. Printing on thick paper gives better results.',
                   'adimlar': ['Look at the small picture in the corner of each box and try that technique.',
                               'When the boxes are dry, choose your favorite.', 'Paint the balloon with that technique.']}}},
        {'slug': 'pastel-alistirma', 'en': 'oil-pastel-practice', 'metin': {
            'tr': {'ad': 'Pastel boya alıştırması', 'h1': 'Pastel boya teknikleri alıştırma kâğıdı',
                   'kisa': 'Tarama, çapraz tarama, parmakla karıştırma ve noktalama kutuları; altta bir balık.',
                   'bilgi': 'Pastel boya yumuşaktır ve renkler kâğıt üstünde karıştırılabilir. Aynı yöne çizilen çizgilere '
                            'tarama, birbirini kesen çizgilere çapraz tarama denir; çizgiler sıklaştıkça renk koyulaşır. '
                            'İki rengi yan yana sürüp parmakla ovunca yumuşak bir geçiş olur. Küçük noktalar yan yana gelince '
                            'uzaktan bir renk gibi görünür.',
                   'adimlar': ['Her kutudaki küçük örneğe bak ve o tekniği dene.', 'Parmakla karıştırmadan sonra elini sil.',
                               'Balığı en az iki tekniği birlikte kullanarak boya.']},
            'en': {'ad': 'Oil pastel practice', 'h1': 'Oil pastel techniques practice sheet',
                   'kisa': 'Boxes for hatching, cross-hatching, finger blending and dots, plus a fish to color.',
                   'bilgi': 'Oil pastels are soft, and colors can be mixed right on the paper. Lines drawn in one direction '
                            'are called hatching, and crossing lines are cross-hatching; the closer the lines, the darker '
                            'the color. Rubbing two colors side by side with a finger makes a soft blend. Small dots placed '
                            'close together look like one color from a distance.',
                   'adimlar': ['Look at the small sample in each box and try that technique.',
                               'Wipe your finger after blending.', 'Color the fish using at least two techniques together.']}}},
        {'slug': 'tamamlayici-renkler', 'en': 'complementary-colors', 'metin': {
            'tr': {'ad': 'Tamamlayıcı (karşıt) renkler', 'h1': 'Tamamlayıcı renkler alıştırma sayfası',
                   'kisa': 'Renkli dairenin karşıt rengini bul, sonra resmi bu iki renkle boya.',
                   'bilgi': 'Renk çemberinde tam karşı karşıya duran renklere tamamlayıcı ya da karşıt renkler denir: kırmızı ile yeşil, mavi ile turuncu, sarı ile mor. Bu renkler yan yana gelince birbirini daha parlak gösterir. Ressamlar bir şeyi öne çıkarmak istediklerinde bu eşleri sık kullanır.',
                   'adimlar': ['Her satırda boş daireye renkli dairenin karşıt rengini boya.', 'Yandaki resmi yalnız bu iki renkle boya.', 'Hangi renk ikilisinin daha çok parladığını konuşun.']},
            'en': {'ad': 'Complementary colors', 'h1': 'Complementary colors practice page',
                   'kisa': 'Find the opposite of each colored circle, then color the picture with the two colors.',
                   'bilgi': 'Colors that sit directly across from each other on the color wheel are called complementary colors: red and green, blue and orange, yellow and purple. Placed side by side, they make each other look brighter. Artists often use these pairs when they want something to stand out.',
                   'adimlar': ['In each row, color the empty circle with the opposite of the colored one.', 'Color the picture next to it using only those two colors.', 'Talk about which pair looks the brightest.']}}},
        {'slug': 'noktacilik', 'en': 'pointillism-practice', 'metin': {
            'tr': {'ad': 'Noktacılık alıştırması', 'h1': 'Noktacılık (puantilizm) alıştırma sayfası',
                   'kisa': 'Örnek kutulara bak, sonra manzarayı yalnız renkli noktalarla doldur.',
                   'bilgi': "Noktacılık, resmi fırça darbeleri yerine küçük renkli noktalarla yapma yöntemidir. Fransız ressam Georges Seurat 1880'lerde bu yolu denedi. Kırmızı ve sarı noktalar yan yana gelince uzaktan turuncu görünür; göz renkleri kendisi karıştırır.",
                   'adimlar': ['Örnek kutulara bak, son kutuyu iki renk noktayla doldur.', 'Manzaradaki her bölümü küçük noktalarla doldur.', 'Kâğıdı uzağa tutup renklerin nasıl karıştığına bak.']},
            'en': {'ad': 'Pointillism practice', 'h1': 'Pointillism practice page',
                   'kisa': 'Look at the sample boxes, then fill the landscape using only colored dots.',
                   'bilgi': 'Pointillism is a way of painting with tiny dots of color instead of brushstrokes. The French painter Georges Seurat tried this method in the 1880s. When red and yellow dots sit side by side, they look orange from far away: the eye mixes the colors by itself.',
                   'adimlar': ['Look at the sample boxes and fill the last box with dots in two colors.', 'Fill each part of the landscape with small dots.', 'Hold the page far away and see how the colors mix.']}}},
        {'slug': 'gokkusagi-sirasi', 'en': 'rainbow-order', 'metin': {
            'tr': {'ad': 'Gökkuşağı sırası', 'h1': 'Gökkuşağı renk sırası alıştırma kâğıdı',
                   'kisa': 'Renkli noktalardaki sırayla boyanacak yedi bantlı gökkuşağı ve yedi renk şeridi.',
                   'bilgi': 'Güneş ışığı yağmur damlalarından geçerken kırılır ve renklerine ayrılır; gökkuşağı böyle oluşur. Renkler her zaman aynı sırada dizilir: kırmızı, turuncu, sarı, yeşil, mavi, çivit ve mor. Gökkuşağını görmek için güneş arkanda, yağmur önünde olmalıdır.',
                   'adimlar': ['Üstteki noktalara bakarak en dış bandı kırmızı boya.', 'İçe doğru sırayla turuncu, sarı, yeşil, mavi, çivit ve mor kullan.', 'Alttaki şeritleri de noktaların rengine göre aynı sırayla boya.']},
            'en': {'ad': 'Rainbow order', 'h1': 'Rainbow color order practice sheet',
                   'kisa': 'A seven-band rainbow and seven strips to color in the order shown by the colored dots.',
                   'bilgi': 'When sunlight passes through raindrops, it bends and splits into its colors; that is how a rainbow forms. The colors always appear in the same order: red, orange, yellow, green, blue, indigo and violet. To see a rainbow, the sun must be behind you and the rain in front of you.',
                   'adimlar': ['Look at the dots on top and color the outer band red.', 'Going inward, use orange, yellow, green, blue, indigo and violet in order.', 'Color the strips at the bottom in the same order, matching the dots.']}}},
        {'slug': 'komsu-renkler', 'en': 'analogous-colors', 'metin': {
            'tr': {'ad': 'Komşu renkler', 'h1': 'Komşu (benzeşen) renkler alıştırma kâğıdı',
                   'kisa': 'Üç renkli örnek gruplar ve her grubun yalnız kendi renkleriyle boyanacak güneş, dalga ve çiçek resmi.',
                   'bilgi': 'Renk çemberinde yan yana duran renklere komşu ya da benzeşen renkler denir; sarı, sarı-turuncu ve turuncu gibi. Bu renkler birbirine yakın olduğu için birlikte kullanılınca sakin ve uyumlu bir görüntü verir. Ressamlar günbatımı, deniz ya da sonbahar yaprakları gibi konularda sık sık komşu renkler kullanır.',
                   'adimlar': ['Soldaki üç renkli noktaya bak: o satırda yalnız bu üç rengi kullan.', 'Güneşi sarı ve turuncularla, dalgaları mavi-yeşillerle boya.', 'Çiçeği kırmızı, pembe ve morla boya; renkleri yan yana sırayla kullan.']},
            'en': {'ad': 'Analogous colors', 'h1': 'Analogous colors practice sheet',
                   'kisa': 'Groups of three neighboring colors and a sun, waves and a flower to color with only that group’s colors.',
                   'bilgi': 'Colors that sit next to each other on the color wheel are called analogous colors, like yellow, yellow-orange and orange. Because they are close to each other, they look calm and harmonious together. Artists often use analogous colors for sunsets, the sea or autumn leaves.',
                   'adimlar': ['Look at the three dots on the left: use only these three colors in that row.', 'Color the sun with yellows and oranges, and the waves with blue-greens.', 'Color the flower with red, pink and purple, using the colors side by side.']}}},
        {'slug': 'renkler-ve-duygular', 'en': 'colors-and-feelings', 'metin': {
            'tr': {'ad': 'Renkler ve duygular', 'h1': 'Renkler ve duygular boyama sayfası',
                   'kisa': 'Dört kutuda dört yüz: mutlu, sakin, kızgın ve uykulu; arkalarında ışınlar, dalgalar, zikzaklar ve yıldızlar.',
                   'bilgi': 'Ressamlar renkleri yalnızca nesneleri göstermek için değil, duyguları anlatmak için de kullanır. Birçok kişiye sarı ve turuncu neşeli, mavi ve yeşil sakin, kırmızı heyecanlı ya da öfkeli, lacivert ve mor uykulu gelir. Ama bu bir kural değildir: her çocuk kendi duygusuna uyan rengi seçebilir ve nedenini anlatabilir.',
                   'adimlar': ['Her yüze bakıp nasıl hissettiğini söyle.', 'O duyguya uygun bulduğun renkleri seç ve arka planı boya.', 'Bitince renkleri neden seçtiğini birine anlat.']},
            'en': {'ad': 'Colors and feelings', 'h1': 'Colors and feelings coloring page',
                   'kisa': 'Four faces in four boxes: happy, calm, angry and sleepy, with rays, waves, zigzags and stars behind them.',
                   'bilgi': 'Artists use color not only to show things but also to express feelings. To many people yellow and orange feel cheerful, blue and green calm, red excited or angry, and navy and purple sleepy. But this isn’t a rule: every child can choose the color that fits their own feeling and explain why.',
                   'adimlar': ['Look at each face and say how it feels.', 'Pick the colors you think match that feeling and color the background.', 'When you finish, tell someone why you chose those colors.']}}},
        {'slug': 'dogal-renkler', 'en': 'earth-tones', 'metin': {
            'tr': {'ad': 'Doğal renkler', 'h1': 'Doğal (toprak) renkler boyama sayfası',
                   'kisa': 'Kahverengi, gri, bej ve koyu toprak tonları için örnek noktalar; taş duvar, tahta çit, ağaç ve kayalı bir kır manzarası.',
                   'bilgi': 'Doğal renkler ya da toprak tonları; kahverengi, gri, bej ve krem gibi sakin renklerdir. Taşlarda, toprakta, ağaç kabuğunda ve hayvan tüylerinde sık görülür. İnsanlar çok eski çağlardan beri bu renkleri topraktan elde edilen boyalarla mağara duvarlarına resim yapmak için kullandı. Kahverengi, ana renkleri karıştırarak da elde edilebilir.',
                   'adimlar': ['Üstteki örnek renklerin her birini bulup bir kenara ayır.', 'Taşları, çiti ve ağacı yalnız bu renklerle boya; her taşı biraz farklı bir tonda yapabilirsin.', 'Gökyüzü ve dağlar için açık gri ya da bej seç.']},
            'en': {'ad': 'Earth tones', 'h1': 'Earth tones (neutral colors) coloring page',
                   'kisa': 'Sample dots for brown, gray, beige and dark earth tones, and a countryside scene with a stone wall, wooden fence, tree and rocks.',
                   'bilgi': 'Earth tones, or neutral colors, are calm colors like brown, gray, beige and cream. You often see them in stones, soil, tree bark and animal fur. Since very early times, people have used paints made from earth in these colors to paint on cave walls. Brown can also be made by mixing the primary colors.',
                   'adimlar': ['Find each of the sample colors at the top and set them aside.', 'Color the stones, fence and tree with only these colors; you can make each stone a slightly different shade.', 'Choose light gray or beige for the sky and mountains.']}}},
        {'slug': 'tek-renkli-resim', 'en': 'monochrome-picture', 'metin': {
            'tr': {'ad': 'Tek renkli resim', 'h1': 'Tek renkli resim boyama sayfası',
                   'kisa': 'Katman katman dağlar, tepeler ve çam ağaçları; hepsi tek bir rengin açık, orta ve koyu tonlarıyla boyanır.',
                   'bilgi': 'Tek renkli (monokrom) resimde yalnızca bir renk kullanılır, ama o rengin birçok tonu vardır. Bir renge beyaz eklenince açılır, siyah ya da biraz koyu boya eklenince koyulaşır. Manzarada uzaktaki şeyler daha açık ve soluk, yakındakiler daha koyu görünür; bu yüzden tek renkle bile derinlik yapılabilir.',
                   'adimlar': ['Bir renk seç ve üstteki üç örnek gibi açık, orta ve koyu tonunu hazırla.', 'En uzaktaki dağı en açık tonla, ortadaki tepeyi orta tonla boya.', 'Öndeki tepeyi ve ağaçları en koyu tonla boya.']},
            'en': {'ad': 'One-color picture', 'h1': 'One-color (monochrome) picture coloring page',
                   'kisa': 'Layers of mountains, hills and pine trees, all colored with light, medium and dark shades of a single color.',
                   'bilgi': 'A monochrome picture uses only one color, but in many shades. Adding white to a color makes it lighter; adding black or a darker paint makes it darker. In a landscape, faraway things look paler and nearby things look darker, so you can show depth even with one color.',
                   'adimlar': ['Pick one color and get a light, medium and dark shade ready, like the three samples at the top.', 'Color the farthest mountains with the lightest shade and the middle hills with the medium shade.', 'Color the front hill and the trees with the darkest shade.']}}},
        {'slug': 'gokyuzu-renkleri', 'en': 'sky-colors', 'metin': {
            'tr': {'ad': 'Gökyüzünün renkleri', 'h1': 'Gökyüzü renkleri boyama sayfası',
                   'kisa': 'Aynı tepe, ev ve ağaç dört kutuda: gün doğumu, öğle, gün batımı ve gece. Her kutuda gökyüzü başka renkte.',
                   'bilgi': 'Gökyüzünün rengi gün boyunca değişir. Öğle vakti güneş tepedeyken gökyüzü mavidir. Sabah ve akşam güneş ışığı havada daha uzun yol alır; maviler dağılır, geriye turuncu, pembe ve kırmızı kalır. Gece ise gökyüzü lacivert ve siyaha döner. Ressamlar aynı yeri günün farklı saatlerinde resmederek bu değişimi gösterir.',
                   'adimlar': ['Her kutunun köşesindeki renk noktalarına bak; gökyüzünü o renklerle boya.', 'Gün doğumu ve gün batımında ufka yakın yeri daha sıcak renklerle boya.', 'Gece kutusunda evi ve ağacı da koyu renklerle boya, ay ve yıldızları sarı bırak.']},
            'en': {'ad': 'Colors of the sky', 'h1': 'Sky colors coloring page',
                   'kisa': 'The same hill, house and tree in four boxes: sunrise, noon, sunset and night, each with a different sky color.',
                   'bilgi': 'The color of the sky changes through the day. At noon, with the sun high up, the sky is blue. In the morning and evening, sunlight travels a longer way through the air; the blues scatter away and orange, pink and red are left. At night the sky turns navy and black. Painters show this change by painting the same place at different times of day.',
                   'adimlar': ['Look at the color dots in the corner of each box and color the sky with those colors.', 'At sunrise and sunset, use warmer colors near the horizon.', 'In the night box, color the house and tree in dark colors too, and leave the moon and stars yellow.']}}},
        {'slug': 'isik-ve-golge', 'en': 'light-and-shadow', 'metin': {
            'tr': {'ad': 'Işık ve gölge', 'h1': 'Işık ve gölge boyama alıştırması',
                   'kisa': 'Sol üstteki güneşin aydınlattığı top, kutu ve silindir; her şeklin aydınlık ve gölgeli yüzü ayrı, yerde gölgeleri var.',
                   'bilgi': 'Işık bir yönden gelince nesnenin ona bakan yüzü aydınlık, öbür yüzü daha koyu olur. Nesne ışığı kestiği için yere de bir gölge düşer; gölge her zaman ışığın ters tarafındadır. Ressamlar aynı rengin açık, orta ve koyu tonlarını kullanarak düz bir kâğıtta şekillerin yuvarlak ya da köşeli görünmesini sağlar.',
                   'adimlar': ['Bir renk seç ve güneşe bakan yüzleri en açık tonla boya.', 'Öbür yüzleri aynı rengin daha koyu tonuyla boya.', 'Yerdeki gölgeleri en koyu tonla, gri ya da mor ile boya.']},
            'en': {'ad': 'Light and shadow', 'h1': 'Light and shadow coloring practice',
                   'kisa': 'A ball, a box and a cylinder lit by the sun in the top left; each shape has a light side and a shadow side, with shadows on the ground.',
                   'bilgi': 'When light comes from one direction, the side of an object facing it is bright and the other side is darker. The object also blocks the light, so a shadow falls on the ground, always on the side away from the light. Painters use light, medium and dark shades of one color to make shapes on flat paper look round or boxy.',
                   'adimlar': ['Pick one color and use its lightest shade on the sides facing the sun.', 'Color the other sides with a darker shade of the same color.', 'Color the shadows on the ground with the darkest shade, or with gray or purple.']}}},
        {'slug': 'doku-alistirmasi', 'en': 'texture-practice', 'metin': {
            'tr': {'ad': 'Doku alıştırması', 'h1': 'Doku alıştırması boyama sayfası',
                   'kisa': 'Üstte altı örnek doku (nokta, çizgi, tarama, zikzak, halka, dalga), altta pul bantlarıyla bölünmüş büyük bir balık.',
                   'bilgi': 'Doku, bir yüzeyin dokunduğumuzda nasıl hissettireceğini resimde gösterir: pürüzlü, yumuşak, çizgili ya da benekli. Ressamlar dokuyu noktalar, kısa çizgiler, tarama ve kıvrımlar gibi işaretlerle yapar. Aynı renk farklı dokuyla boyandığında bile resim daha canlı görünür.',
                   'adimlar': ['Üstteki örneklere bak ve balığın her bandına başka bir doku çiz.', 'Dokuları kurşun kalem ya da keçeli kalemle yap, sonra istersen üstünü boya.', 'Yüzgeçlere ve kuyruğa kendi icat ettiğin bir doku ekle.']},
            'en': {'ad': 'Texture practice', 'h1': 'Texture practice coloring page',
                   'kisa': 'Six sample textures at the top (dots, lines, cross-hatching, zigzags, rings, waves) and a big fish divided into scale bands below.',
                   'bilgi': 'Texture shows in a picture how a surface would feel if we touched it: rough, soft, striped or spotty. Painters make texture with marks such as dots, short lines, cross-hatching and curls. Even when the same color is used, different textures make a picture look more alive.',
                   'adimlar': ['Look at the samples at the top and draw a different texture in each band of the fish.', 'Make the textures with a pencil or a marker, then color over them if you like.', 'Add a texture you invent yourself to the fins and the tail.']}}},
        {'slug': 'uclu-uyum', 'en': 'triadic-colors', 'metin': {
            'tr': {'ad': 'Üçlü renk uyumu', 'h1': 'Üçlü renk uyumu: üç renkle boyama alıştırması',
                   'kisa': 'Renk çemberinde üçgenle seçilen üç renk; biri ana renklerle balon, öbürü ara renklerle kelebek.',
                   'bilgi': 'Renk çemberinde birbirinden eşit uzaklıkta duran üç renge üçlü uyum denir. Bu üç renk yan yana çok canlı görünür ama birbiriyle kavga etmez. Kırmızı, sarı ve mavi bir üçlüdür; turuncu, yeşil ve mor da başka bir üçlüdür.',
                   'adimlar': ['Üçgenin köşelerinin hangi renklere değdiğine bak.', 'Balonu yalnız kırmızı, sarı ve maviyle boya.', 'Kelebeği yalnız turuncu, yeşil ve morla boya; hangisi daha neşeli görünüyor?']},
            'en': {'ad': 'Triadic colors', 'h1': 'Triadic colors: a three-color coloring exercise',
                   'kisa': 'Three colors picked with a triangle on the color wheel; a balloon in primary colors and a butterfly in secondary colors.',
                   'bilgi': 'Three colors that sit at equal distances on the color wheel make a triad. They look very lively together, yet they do not fight with each other. Red, yellow and blue are one triad; orange, green and purple are another.',
                   'adimlar': ['Look at which colors the corners of the triangle touch.', 'Color the balloon only with red, yellow and blue.', 'Color the butterfly only with orange, green and purple; which one looks happier?']}}},
        {'slug': 'renk-yanilsamasi', 'en': 'color-illusion', 'metin': {
            'tr': {'ad': 'Renk yanılsaması', 'h1': 'Renk yanılsaması: aynı renk neden farklı görünür?',
                   'kisa': 'Açık ve koyu zeminlerin ortasında boş kareler; ikisini de aynı kalemle boya ve karşılaştır.',
                   'bilgi': 'Bir renk, çevresindeki renklere göre daha açık ya da daha koyu görünür. Ressam ve öğretmen Josef Albers bu durumu renkli kâğıt karelerle yıllarca denedi ve öğrencilerine gösterdi. Gözümüz renkleri hep yan yana olduklarıyla birlikte görür.',
                   'adimlar': ['Soldaki daireyi bir renkle boya, sonra aynı kalemle o satırdaki iki küçük kareyi de boya.', 'Her satırı ayrı bir renkle dene.', 'Kâğıdı uzaktan izle: hangi küçük kare daha açık görünüyor?']},
            'en': {'ad': 'Color illusion', 'h1': 'Color illusion: why does the same color look different?',
                   'kisa': 'Empty squares in the middle of light and dark backgrounds; color both with the same pencil and compare.',
                   'bilgi': 'A color looks lighter or darker depending on the colors around it. The painter and teacher Josef Albers explored this for years with squares of colored paper and showed it to his students. Our eyes always see a color together with its neighbors.',
                   'adimlar': ['Color the circle on the left, then use the same pencil for both small squares in that row.', 'Try a different color in each row.', 'Look at the page from far away: which small square looks lighter?']}}},
        {'slug': 'mevsim-renkleri', 'en': 'colors-of-the-seasons', 'metin': {
            'tr': {'ad': 'Mevsim renkleri', 'h1': 'Mevsim renkleri alıştırması boyama sayfası',
                   'kisa': 'Aynı ağaç dört kutuda: çiçekli ilkbahar, elmalı yaz, yaprak döken sonbahar ve karlı kış.',
                   'bilgi': 'Doğanın renkleri mevsimden mevsime değişir. İlkbaharda açık yeşil ve pembe, yazın koyu yeşil ve canlı renkler, sonbaharda turuncu ve kahverengi, kışın beyaz, gri ve açık mavi öne çıkar. Ressamlar bir mevsimi anlatmak için önce o mevsimin renklerini seçer.',
                   'adimlar': ['Her kutunun köşesindeki iki renk noktasına bak.', 'Ağacı ve zemini o iki rengi ve tonlarını kullanarak boya.', 'Dört kutuyu yan yana koyup mevsimlerin nasıl değiştiğine bak.']},
            'en': {'ad': 'Colors of the seasons', 'h1': 'Colors of the seasons coloring practice page',
                   'kisa': 'The same tree in four boxes: spring blossoms, summer apples, falling autumn leaves and snowy winter.',
                   'bilgi': 'Nature’s colors change from season to season. Spring brings light green and pink, summer dark green and bright colors, autumn orange and brown, and winter white, gray and pale blue. To show a season, artists first choose that season’s colors.',
                   'adimlar': ['Look at the two color dots in the corner of each box.', 'Color the tree and the ground using those two colors and their shades.', 'Put the four boxes side by side and see how the seasons change.']}}},
        {'slug': 'uzak-yakin', 'en': 'near-and-far-colors', 'metin': {
            'tr': {'ad': 'Uzaklık ve renk', 'h1': 'Uzaklık ve renk (hava perspektifi) boyama sayfası',
                   'kisa': 'Arka arkaya dört sıra tepe; uzaktakiler açık mavi, yakındakiler koyu yeşil boyanacak.',
                   'bilgi': 'Uzaktaki dağlara bakınca daha soluk ve mavimsi göründüklerini fark ederiz; çünkü aradaki hava rengi hafifçe örter. Ressamlar buna hava perspektifi der ve derinlik vermek için kullanır. Yakındaki şeyler daha koyu, daha canlı ve daha ayrıntılı boyanır.',
                   'adimlar': ['Her sıranın solundaki renk noktasına bak: en uzak sıra en açık renk.', 'Tepeleri arkadan öne doğru, her sırada biraz daha koyu boya.', 'Öndeki ağacı ve evi en canlı renklerle boya.']},
            'en': {'ad': 'Near and far colors', 'h1': 'Near and far colors (aerial perspective) coloring page',
                   'kisa': 'Four rows of hills one behind the other; far ones in pale blue, near ones in dark green.',
                   'bilgi': 'When we look at faraway mountains, they seem paler and bluer, because the air in between softly covers their color. Artists call this aerial perspective and use it to show depth. Things that are close are painted darker, brighter and with more detail.',
                   'adimlar': ['Look at the color dot to the left of each row: the farthest row is the lightest.', 'Color the hills from back to front, a little darker in each row.', 'Color the tree and the house in front with the brightest colors.']}}},
        {'slug': 'renk-ritmi', 'en': 'color-patterns', 'metin': {
            'tr': {'ad': 'Renk ritmi: deseni sürdür', 'h1': 'Renk ritmi ve desen tekrarı boyama sayfası',
                   'kisa': 'Daire, kare ve üçgen sıraları, bir tırtıl ve boncuklu kolye; ilk şekiller boyalı, deseni sen sürdür.',
                   'bilgi': 'Renkler belirli bir sırayla tekrar edince göz bir ritim fark eder ve desen oluşur. Kırmızı-sarı (AB), mavi-mavi-yeşil (AAB) gibi kalıplar kumaşlarda, kilimlerde ve boncuk işlerinde kullanılır. Kalıbı bulup sürdürmek hem sanatta hem matematikte önemli bir beceridir.',
                   'adimlar': ['Her sıradaki boyalı şekillere bak ve renk sırasını yüksek sesle söyle.', 'Aynı sırayla boş şekilleri boya.', 'Tırtıl ve kolye için ilk boncuklardaki kalıbı sürdür.']},
            'en': {'ad': 'Color rhythm: continue the pattern', 'h1': 'Color rhythm and repeating pattern coloring page',
                   'kisa': 'Rows of circles, squares and triangles, a caterpillar and a bead necklace; the first shapes are colored and you continue the pattern.',
                   'bilgi': 'When colors repeat in a set order, the eye notices a rhythm and a pattern appears. Patterns such as red-yellow (AB) or blue-blue-green (AAB) are used in fabrics, rugs and beadwork. Finding a pattern and continuing it is an important skill in art and in math.',
                   'adimlar': ['Look at the colored shapes in each row and say the color order out loud.', 'Color the empty shapes in the same order.', 'Continue the pattern from the first beads on the caterpillar and the necklace.']}}},
        {'slug': 'ten-renkleri', 'en': 'skin-tones', 'metin': {
            'tr': {'ad': 'Ten renkleri: herkesin rengi', 'h1': 'Ten rengi karıştırma boyama sayfası',
                   'kisa': 'Üstte ten rengi karıştırma örnekleri, altta boyanacak altı farklı yüz ve deneme daireleri.',
                   'bilgi': 'İnsanların teni açıktan koyuya kadar çok farklı renklerdedir ve hepsi güzeldir. Hazır “ten rengi” kalemi tek bir tonu gösterir; sarı, turuncu, kahverengi, kırmızı ve beyazı karıştırarak pek çok ton elde edebilirsin. Kendi tenine ve arkadaşlarının tenine en yakın rengi bulmak iyi bir gözlem alıştırmasıdır.',
                   'adimlar': ['Üstteki iki renk noktasını karıştırarak altındaki tonu elde etmeyi dene.', 'Her yüzün yanındaki boş dairede karışımını önce dene.', 'Yüzleri farklı tonlarla boya; saçlara ve kıyafetlere de renk ver.']},
            'en': {'ad': 'Skin tones: everyone’s color', 'h1': 'Skin tone mixing coloring page',
                   'kisa': 'Skin tone mixing examples at the top and six different faces to color below, each with a test circle.',
                   'bilgi': 'People’s skin comes in many colors, from light to dark, and all of them are beautiful. A ready-made “skin color” pencil shows only one shade; by mixing yellow, orange, brown, red and white you can make many tones. Finding the color closest to your own skin and your friends’ is a good observation exercise.',
                   'adimlar': ['Try to make the tone below by mixing the two color dots above it.', 'Test your mix first in the empty circle next to each face.', 'Color the faces with different tones, and color the hair and clothes too.']}}},
        {'slug': 'tarama-ile-renk', 'en': 'hatching-with-color', 'metin': {
            'tr': {'ad': 'Tarama ile renk', 'h1': 'Tarama ile renk alıştırma sayfası',
                   'kisa': 'Üstte dört renkli tarama örneği, ortada taranacak üç kare, altta taranacak balık ve yaprak.',
                   'bilgi': 'Tarama, renkli kalemle birbirine yakın düz çizgiler çekerek boyamaktır. Çizgileri çapraz atınca renk koyulaşır. İki farklı rengi üst üste tarayınca da yeni bir renk görünür: mavi ile sarı yeşil olur.',
                   'adimlar': ['Örneklere bak, ilk kareyi tek yönde düz çizgilerle tara.', 'İkinci kareyi çapraz tara, üçüncüde iki rengi üst üste tara.', 'Balığı ve yaprağı tarama ile boya; çizgileri sık çek.']},
            'en': {'ad': 'Hatching with color', 'h1': 'Hatching with color practice page',
                   'kisa': 'Four colored hatching examples at the top, three squares to hatch in the middle, and a fish and a leaf at the bottom.',
                   'bilgi': 'Hatching means coloring with a colored pencil by drawing straight lines close together. Crossing the lines makes the color darker. Hatching two colors on top of each other makes a new color: blue and yellow look green.',
                   'adimlar': ['Look at the examples and hatch the first square with lines going one way.', 'Cross-hatch the second square, and hatch two colors on top of each other in the third.', 'Color the fish and the leaf by hatching; keep the lines close.']}}},
        {'slug': 'acik-koyu', 'en': 'light-and-dark-contrast', 'metin': {
            'tr': {'ad': 'Açık ve koyu zıtlığı', 'h1': 'Açık ve koyu zıtlığı boyama sayfası',
                   'kisa': 'Üstte koyu zeminde açık yıldız ve açık zeminde koyu yıldız örneği, altta balık, ağaç, ev ve ay olan dört çerçeve.',
                   'bilgi': 'Açık bir şekil koyu bir zeminde, koyu bir şekil de açık bir zeminde çok daha iyi görünür. Ressamlar resimde önemli olan şeyi öne çıkarmak için bu zıtlığı kullanır. Sarı ile lacivert, beyaz ile siyah güçlü zıtlıklardır.',
                   'adimlar': ['Balığı açık renkle, çerçevesinin zeminini koyu renkle boya.', 'Ağaçta tersini dene: ağacı koyu, zemini açık boya.', 'Ev ve ayda hangisinin daha iyi göründüğüne karar ver ve öyle boya.']},
            'en': {'ad': 'Light and dark contrast', 'h1': 'Light and dark contrast coloring page',
                   'kisa': 'At the top, a light star on a dark background and a dark star on a light one; below, four frames with a fish, a tree, a house and a moon.',
                   'bilgi': 'A light shape stands out much better on a dark background, and a dark shape on a light one. Artists use this contrast to make the most important thing in a picture stand out. Yellow and navy, or white and black, are strong contrasts.',
                   'adimlar': ['Color the fish light and the background of its frame dark.', 'Try the opposite with the tree: color the tree dark and the background light.', 'For the house and the moon, decide which way looks better and color it that way.']}}},
        {'slug': 'mozaik-renkler', 'en': 'mosaic-colors', 'metin': {
            'tr': {'ad': 'Mozaik renkler', 'h1': 'Mozaik renkler boyama sayfası',
                   'kisa': 'Üstte sıcak ve soğuk renkli örnek kareler; altta küçük karelere bölünmüş alanda büyük bir balık. Her kare bir mozaik taşı gibi.',
                   'bilgi': 'Mozaik, küçük renkli taşlar ya da camlar yan yana dizilerek yapılan resimdir. Yakından bakınca tek tek kareler, uzaktan bakınca bütün resim görünür. Bir şekli içinde bir renk grubu, dışında başka bir grup kullanınca resim belirginleşir.',
                   'adimlar': ['Balığın içindeki kareleri sarı, turuncu ve kırmızı ile boya.', 'Balığın dışındaki kareleri mavi ve yeşilin tonlarıyla boya.', 'Uzaktan bak: balık mozaikte ortaya çıktı mı?']},
            'en': {'ad': 'Mosaic colors', 'h1': 'Mosaic colors coloring page',
                   'kisa': 'Warm and cool sample squares at the top; below, a big fish over a field of small squares. Each square is like a mosaic tile.',
                   'bilgi': 'A mosaic is a picture made by placing small colored stones or bits of glass side by side. Up close you see the single squares; from far away you see the whole picture. Using one group of colors inside a shape and another group outside makes the picture stand out.',
                   'adimlar': ['Color the squares inside the fish with yellow, orange and red.', 'Color the squares outside the fish with shades of blue and green.', 'Look from far away: can you see the fish in the mosaic?']}}},
        {'slug': 'renk-gecisi', 'en': 'color-gradient', 'metin': {
            'tr': {'ad': 'Renk geçişi', 'h1': 'Renk geçişi boyama sayfası',
                   'kisa': 'Sarıdan kırmızıya örnek şerit, uçlarında renk noktaları olan üç boş şerit ve dilimlere bölünmüş büyük bir sonbahar yaprağı.',
                   'bilgi': 'Renk geçişi, bir renkten öbürüne küçük adımlarla yavaş yavaş geçmektir. Ortadaki kutulara iki rengi karıştırarak ya da üst üste sürerek ara renkler yapılır. Gökyüzünde, meyvelerde ve sonbahar yapraklarında bu geçişi sık görürüz.',
                   'adimlar': ['Her şeridin ilk kutusunu soldaki, son kutusunu sağdaki renkle boya.', 'Aradaki kutularda iki rengi azar azar karıştır.', 'Yaprağı saptan uca yeşilden kırmızıya geçerek boya.']},
            'en': {'ad': 'Color gradient', 'h1': 'Color gradient coloring page',
                   'kisa': 'A sample strip from yellow to red, three empty strips with color dots at the ends and a big autumn leaf divided into slices.',
                   'bilgi': 'A color gradient means moving from one color to another slowly, in small steps. In the middle boxes you make in-between colors by mixing the two colors or layering them. We often see gradients in the sky, on fruit and on autumn leaves.',
                   'adimlar': ['Color the first box of each strip with the left color and the last box with the right color.', 'In the boxes between, mix the two colors little by little.', 'Color the leaf from green at the stem to red at the tip.']}}},
        {'slug': 'mum-boya-direnci', 'en': 'crayon-resist', 'metin': {
            'tr': {'ad': 'Mum boya ve suluboya', 'h1': 'Mum boya ve suluboya alıştırması',
                   'kisa': 'Üstte örnek: mavi boyanın içinden parlayan beyaz mum boya çizgileri. Altta kalın çizgili deniz altı: balık, denizanası, yosunlar, kabarcıklar.',
                   'bilgi': 'Mum boya yağlıdır, su onu iter. Önce çizgileri mum boyayla bastırarak çizersin, sonra üstünü sulu boyayla boyarsın. Boya mumun üstünde tutunmaz, çizgiler sihirli gibi ortaya çıkar.',
                   'adimlar': ['Kalın çizgilerin üstünden beyaz ya da açık renk mum boyayla bastırarak geç.', 'Bütün kâğıdı mavi ya da yeşil suluboyayla boya.', 'Kuruyunca balığa ve denizanasına başka renkler ekle.']},
            'en': {'ad': 'Crayon resist', 'h1': 'Crayon resist painting practice',
                   'kisa': 'At the top, an example: white crayon lines shining through blue paint. Below, an underwater scene with thick lines: a fish, a jellyfish, seaweed and bubbles.',
                   'bilgi': 'Wax crayon is oily, and water slides off it. First you press hard and draw the lines with crayon, then you paint over them with watercolor. The paint does not stick to the wax, so the lines appear like magic.',
                   'adimlar': ['Press hard and go over the thick lines with a white or light crayon.', 'Paint the whole sheet with blue or green watercolor.', 'When it is dry, add other colors to the fish and the jellyfish.']}}},
        {'slug': 'renkli-golgeler', 'en': 'colored-shadows', 'metin': {
            'tr': {'ad': 'Renkli gölgeler', 'h1': 'Renkli gölgeler boyama sayfası',
                   'kisa': 'Güneşli bir kış sabahı: küçük ev, çam ağacı ve kardan adam. Güneş sağ üstte, gölgeler karda sola uzanıyor. Üstte mavi, mor ve lila örnek noktalar.',
                   'bilgi': 'Gölgeler her zaman gri değildir. Karın üstünde gökyüzünün rengini yansıtır, mavi ve mor görünür. Ressamlar bu yüzden gölgeleri çoğu zaman renkli boyar. Gölgeyi bulmak için güneşin nerede olduğuna bak.',
                   'adimlar': ['Karı beyaz bırak ya da çok açık sarıyla boya.', 'Uzun gölgeleri mavi, mor ya da lilayla boya.', 'Evi, çamı ve kardan adamın şapkasını parlak renklerle boya.']},
            'en': {'ad': 'Colored shadows', 'h1': 'Colored shadows coloring page',
                   'kisa': 'A sunny winter morning: a small house, a pine tree and a snowman. The sun is at the top right, and the shadows stretch to the left on the snow. At the top, blue, purple and lilac example dots.',
                   'bilgi': 'Shadows are not always gray. On snow they reflect the color of the sky and look blue and purple. That is why painters often paint shadows in color. To find a shadow, look at where the sun is.',
                   'adimlar': ['Leave the snow white or color it very light yellow.', 'Color the long shadows blue, purple or lilac.', 'Color the house, the pine and the snowman’s hat with bright colors.']}}},
        {'slug': 'parmak-boyasi', 'en': 'finger-painting', 'metin': {
            'tr': {'ad': 'Parmak boyası', 'h1': 'Parmak boyası alıştırma sayfası',
                   'kisa': 'Üstte renkli parmak izi örnekleri; altta yaprak yerleri kesik dairelerle gösterilmiş bir ağaç, parmak izinden tırtıl ve uğur böcekleri.',
                   'bilgi': 'Parmak ucunu boyaya bastırıp kâğıda basınca yuvarlak bir iz kalır. İzler yan yana gelince yapraklar, tırtıllar ve böcekler olur. Parmak boyası en küçük ressamlar için bile kolaydır ve renkleri karıştırmayı eğlenceli öğretir.',
                   'adimlar': ['Her kesik daireye bir parmak izi bas; sıcak renkler sonbahar, yeşiller yaz olur.', 'Her renkten sonra parmağını sil.', 'İzler kuruyunca kalemle göz, bacak ve anten çiz.']},
            'en': {'ad': 'Finger painting', 'h1': 'Finger painting practice page',
                   'kisa': 'Colored fingerprint samples at the top; below, a tree whose leaf spots are dashed circles, a fingerprint caterpillar and ladybugs.',
                   'bilgi': 'Press a fingertip into paint and then onto paper, and a round print is left. Put prints side by side and they become leaves, caterpillars and bugs. Finger painting is easy even for the youngest artists and makes mixing colors fun.',
                   'adimlar': ['Press one fingerprint into each dashed circle; warm colors make autumn, greens make summer.', 'Wipe your finger after each color.', 'When the prints are dry, draw eyes, legs and feelers with a pen.']}}},
        {'slug': 'renkli-kalem-katmanlama', 'en': 'colored-pencil-layering', 'metin': {
            'tr': {'ad': 'Renkli kalemle katmanlama', 'h1': 'Renkli kalemle katmanlama alıştırma sayfası',
                   'kisa': 'Üstte üç örnek: iki rengin kesiştiği yerde yeni renk çıkar; altta katman katman boyanacak yaprak, armut, balık ve gün batımı.',
                   'bilgi': 'Renkli kalemi hafif bastırarak sürersen kâğıdın beyazı biraz görünür. Üstüne başka bir renk sürünce iki renk birlikte yeni bir renk gibi görünür: sarı ve mavi yeşil, sarı ve kırmızı turuncu olur. Ressamlar böyle katmanlarla derinlik verir.',
                   'adimlar': ['Önce açık rengi hafifçe sür.', 'Üstüne ikinci rengi yine hafif bastırarak sür.', 'Koyu yerlere bir katman daha ekle; kalemi hiç sert bastırma.']},
            'en': {'ad': 'Colored pencil layering', 'h1': 'Colored pencil layering practice page',
                   'kisa': 'Three samples at the top: a new color appears where two colors cross; below, a leaf, a pear, a fish and a sunset to color in layers.',
                   'bilgi': 'If you color with light pressure, a little of the white paper shows through. Color another color on top and the two look like a new color together: yellow and blue look green, yellow and red look orange. Artists add depth with layers like this.',
                   'adimlar': ['First color the light color softly.', 'Color the second color on top, also with light pressure.', 'Add one more layer on the dark parts; never press hard.']}}},
        {'slug': 'tuzlu-suluboya', 'en': 'salt-watercolor', 'metin': {
            'tr': {'ad': 'Tuzlu suluboya', 'h1': 'Tuzlu suluboya alıştırma sayfası',
                   'kisa': 'Üstte tuz izli üç renk örneği ve bir tuzluk; altta tuz dokusuna çok uyan denizanası, balık, yosunlar, kabarcıklar ve kum.',
                   'bilgi': 'Suluboya henüz ıslakken üstüne iri tuz serpilirse tuz taneleri suyu emer ve boyanın içinde açık renkli yıldızcıklar bırakır. Kuruyunca tuz elle silkelenir. Bu doku deniz, kar ve gece göğü için çok güzel durur.',
                   'adimlar': ['Bir şekli mavi ya da mor suluboyayla bol sulu boya.', 'Boya ıslakken üstüne bir tutam iri tuz serp.', 'Tamamen kuruyunca tuzu silkele ve izlere bak.']},
            'en': {'ad': 'Salt watercolor', 'h1': 'Salt watercolor practice sheet',
                   'kisa': 'At the top three color samples with salt marks and a salt shaker; below a jellyfish, a fish, seaweed, bubbles and sand that suit the salt texture.',
                   'bilgi': 'If you sprinkle coarse salt on watercolor while it is still wet, the grains soak up the water and leave little light stars in the paint. When it is dry, brush the salt off by hand. This texture looks lovely for the sea, snow and the night sky.',
                   'adimlar': ['Paint a shape with lots of watery blue or purple paint.', 'While it is wet, sprinkle a pinch of coarse salt on it.', 'When it is completely dry, brush off the salt and look at the marks.']}}},
        {'slug': 'sunger-boyama', 'en': 'sponge-painting', 'metin': {
            'tr': {'ad': 'Süngerle boyama', 'h1': 'Süngerle boyama alıştırma sayfası',
                   'kisa': 'Üstte kare, daire ve üçgen kesilmiş süngerler ve bıraktıkları delikli renk izleri; altta süngerle doldurmaya uygun kabarık bir koyun, bulutlar, çalılar ve tepe.',
                   'bilgi': 'Küçük bir süngeri biraz boyaya batırıp kâğıda hafifçe bastırınca minik delikli, yumuşak bir doku çıkar. Fırçayla yapılması zor olan bulut, yün ve yaprak gibi kabarık şeyler süngerle kolayca boyanır. Az boya almak izi daha güzel gösterir.',
                   'adimlar': ['Süngeri az boyaya batır, fazlasını kenarda sil.', 'Koyunun yününe ve bulutlara beyaz ya da açık gri bastır.', 'Çalılara ve tepeye yeşilin iki tonunu üst üste bastır.']},
            'en': {'ad': 'Sponge painting', 'h1': 'Sponge painting practice sheet',
                   'kisa': 'At the top sponges cut into a square, a circle and a triangle and the speckled color prints they leave; below a fluffy sheep, clouds, bushes and a hill to fill with a sponge.',
                   'bilgi': 'Dip a small sponge in a little paint and press it gently on paper, and you get a soft, speckled texture. Fluffy things that are hard to paint with a brush, like clouds, wool and leaves, are easy with a sponge. Taking only a little paint makes the prints look nicer.',
                   'adimlar': ['Dip the sponge in a little paint and wipe off the extra.', 'Press white or light gray on the sheep’s wool and the clouds.', 'Press two shades of green, one over the other, on the bushes and the hill.']}}},
        {'slug': 'pipetle-ufleme', 'en': 'straw-blow-painting', 'metin': {
            'tr': {'ad': 'Pipetle boya üfleme', 'h1': 'Pipetle boya üfleme alıştırma sayfası',
                   'kisa': 'Pipet, boya damlası ve üflenmiş renkli dallar; altta üflenen boyanın dal ve saç olacağı iki ağaç gövdesi ve iki gülen yüz.',
                   'bilgi': 'Kâğıda sulu boyadan bir damla koyup pipetle üflersen boya ince kollara ayrılarak kâğıtta koşar. Üfleme yönünü değiştirdikçe yeni dallar çıkar. Bu yolla ağaç dalları, rüzgârda uçuşan saçlar ya da havai fişek gibi şekiller yapılır.',
                   'adimlar': ['Gövdenin ucuna bir damla kahverengi ya da yeşil sulu boya koy ve pipetle üfle.', 'Yüzlerin üstüne istediğin renkte damla koyup üfleyerek saç yap.', 'Boya kuruyunca yüzleri ve çimeni boya.']},
            'en': {'ad': 'Straw blow painting', 'h1': 'Straw blow painting practice page',
                   'kisa': 'A straw, a drop of paint and blown colored branches; below, two tree trunks and two smiling faces where the blown paint becomes branches and hair.',
                   'bilgi': 'If you put a drop of runny paint on paper and blow through a straw, the paint splits into thin arms and runs across the paper. Each time you change the direction you blow, new branches appear. You can make tree branches, windblown hair or firework shapes this way.',
                   'adimlar': ['Put a drop of brown or green watercolor at the top of a trunk and blow with the straw.', 'Put a drop in any color above each face and blow to make hair.', 'When the paint is dry, color the faces and the grass.']}}},
        {'slug': 'ip-ile-boyama', 'en': 'string-pull-painting', 'metin': {
            'tr': {'ad': 'İple boyama', 'h1': 'İple boyama (ip çekme) alıştırma sayfası',
                   'kisa': 'Katlanmış kâğıt, boyalı ip ve iki yanı aynı renkli bir örnek; altta ortadan katlanmış kâğıtta boyanacak büyük aynalı ip desenleri.',
                   'bilgi': 'Bir ipi boyaya batırıp kâğıdın bir yarısına kıvrımlı koyarsın, kâğıdı kapatıp elinle bastırırken ipi çekersin. Açınca iki yanı tıpatıp aynı, kelebek ya da çiçek gibi süslü bir şekil çıkar. Her ip çekişi başka bir desen verir.',
                   'adimlar': ['Desenin bir yanını boyarken aynı renkleri öbür yanda da kullan.', 'Dış kıvrımlara koyu, iç kıvrımlara açık renk ver.', 'Kendi kâğıdında iki farklı renkli ip deneyip sonucu karşılaştır.']},
            'en': {'ad': 'String pull painting', 'h1': 'String pull painting practice page',
                   'kisa': 'Folded paper, a painted string and a colored example that matches on both sides; below, big mirrored string patterns on paper folded down the middle, ready to color.',
                   'bilgi': 'You dip a string in paint, lay it in curls on one half of the paper, close the paper and pull the string out while pressing with your hand. When you open it, you find a fancy shape that is exactly the same on both sides, like a butterfly or a flower. Every pull makes a different pattern.',
                   'adimlar': ['When you color one side of the pattern, use the same colors on the other side.', 'Give the outer curls dark colors and the inner curls light ones.', 'On your own paper, try two strings with different colors and compare.']}}},
     ]},
    {'slug': 'unlu-eserler', 'en': 'famous-paintings', 'yas': '6–12', 'renk': '#F8D9DC', 'metin': {
        'tr': {'ad': 'Ünlü eserler', 'h1': 'Ünlü tablolardan boyama sayfaları: Van Gogh, Hokusai, Monet, Klimt',
               'aciklama': 'Yıldızlı Gece, Ayçiçekleri, Büyük Dalga, Japon köprüsü ve Hayat Ağacı gibi ünlü tablolardan '
                           'yeniden çizilmiş boyama sayfaları ve ressam bilgileri. Ücretsiz A4 PDF.',
               'giris': 'Dünyaca ünlü tabloları boyarken ressamlarını da tanı. Bu kâğıtlar, telif süresi dolmuş tablolardan '
                        'esinlenerek sade çizgilerle yeniden çizildi; her birinin yanında eser ve ressam hakkında kısa bilgi var.',
               'rehber': 'Önce tablonun aslına birlikte bakın: bir kitapta ya da müzenin sitesinde. Çocuğa "Ne görüyorsun? '
                         'Hangi renkler var? Ressam neden böyle boyamış olabilir?" diye sorun. Sonra kâğıdı ister aslındaki '
                         'renklerle, ister kendi renkleriyle boyasın. Son kâğıt boş bir çerçeve: çocuk orada aynı konuyu kendi '
                         'gözüyle çizer. Bu, sanat tarihine en eğlenceli giriştir.'},
        'en': {'ad': 'Famous paintings', 'h1': 'Famous painting coloring pages: Van Gogh, Hokusai, Monet, Klimt',
               'aciklama': 'Coloring pages redrawn from famous paintings such as The Starry Night, Sunflowers, The Great '
                           'Wave, the Japanese footbridge and The Tree of Life, with notes on each artist. Free A4 PDF.',
               'giris': 'Get to know famous artists while coloring their best-known paintings. These pages were redrawn in '
                        'simple lines from paintings in the public domain, each with a short note on the work and the artist.',
               'rehber': 'First look at the original together, in a book or on the museum\'s website. Ask: "What do you '
                         'see? Which colors are there? Why do you think the artist painted it this way?" Then the child can '
                         'color the page in the original colors or in their own. The last page is an empty frame where '
                         'children draw the same subject their own way. It is the most fun introduction to art history.'}},
     'ogeler': [
        {'slug': 'yildizli-gece', 'en': 'starry-night', 'eser': True, 'metin': {
            'tr': {'ad': 'Yıldızlı Gece (Van Gogh)', 'h1': 'Van Gogh Yıldızlı Gece boyama sayfası',
                   'kisa': 'Kıvrılan gökyüzü, parlayan yıldızlar, hilal, servi ağacı ve uyuyan köy.',
                   'bilgi': 'Hollandalı ressam Vincent van Gogh (1853–1890) Yıldızlı Gece\'yi 1889\'da, Fransa\'nın güneyinde, '
                            'penceresinden gördüğü manzaradan esinlenerek yaptı. Gökyüzünü kalın ve kıvrımlı fırça '
                            'darbeleriyle hareketli gösterdi. Tablo bugün New York\'taki Modern Sanat Müzesi\'ndedir.',
                   'adimlar': ['Gökyüzünü koyu ve açık mavilerle, kıvrımları izleyerek boya.', 'Yıldızlara ve aya sarı, halelerine açık sarı ver.',
                               'Servi ağacını koyu yeşil, köyü kahverengi ve sarı pencerelerle bitir.']},
            'en': {'ad': 'The Starry Night (Van Gogh)', 'h1': 'Van Gogh The Starry Night coloring page',
                   'kisa': 'A swirling sky, glowing stars, a crescent moon, a cypress tree and a sleeping village.',
                   'bilgi': 'The Dutch painter Vincent van Gogh (1853–1890) painted The Starry Night in 1889 in the south of '
                            'France, inspired by the view from his window. He made the sky look alive with thick, curling brush '
                            'strokes. The painting is now at the Museum of Modern Art in New York.',
                   'adimlar': ['Color the sky with dark and light blues, following the swirls.',
                               'Make the stars and moon yellow, and their halos light yellow.',
                               'Finish the cypress in dark green and the village in brown with yellow windows.']}}},
        {'slug': 'aycicekleri', 'en': 'sunflowers', 'eser': True, 'metin': {
            'tr': {'ad': 'Ayçiçekleri (Van Gogh)', 'h1': 'Van Gogh Ayçiçekleri boyama sayfası',
                   'kisa': 'Masadaki toprak vazoda açmış ve solmaya başlamış ayçiçekleri.',
                   'bilgi': 'Van Gogh 1888\'de Fransa\'nın Arles kentinde, arkadaşı ressam Gauguin\'in odasını süslemek için '
                            'bir dizi ayçiçeği tablosu yaptı. Neredeyse yalnız sarının tonlarını kullandı. Bu tablolardan biri '
                            'bugün Londra\'daki Ulusal Galeri\'dedir. Çiçeklerin bazıları taze, bazıları solgundur.',
                   'adimlar': ['Taç yaprakları sarının farklı tonlarıyla boya.', 'Çiçeklerin ortasını kahverengi ve turuncu yap.',
                               'Vazoyu ve masayı açık sarı ya da turuncu boya.']},
            'en': {'ad': 'Sunflowers (Van Gogh)', 'h1': 'Van Gogh Sunflowers coloring page',
                   'kisa': 'Sunflowers in full bloom and fading, in an earthenware vase on a table.',
                   'bilgi': 'In 1888, in the French town of Arles, Van Gogh painted a series of sunflower paintings to '
                            'decorate the room of his friend, the painter Gauguin. He used almost only shades of yellow. One '
                            'of these paintings is now at the National Gallery in London. Some of the flowers are fresh and '
                            'some are wilting.',
                   'adimlar': ['Color the petals in different shades of yellow.', 'Make the flower centers brown and orange.',
                               'Color the vase and table light yellow or orange.']}}},
        {'slug': 'buyuk-dalga', 'en': 'great-wave', 'eser': True, 'metin': {
            'tr': {'ad': 'Büyük Dalga (Hokusai)', 'h1': 'Hokusai Büyük Dalga boyama sayfası',
                   'kisa': 'Pençe gibi köpüklü dev bir dalga, kayıklar ve uzakta karlı Fuji Dağı.',
                   'bilgi': 'Japon sanatçı Katsushika Hokusai (1760–1849) Kanagawa Açıklarında Büyük Dalga\'yı 1831 '
                            'civarında yaptı. Bu bir tablo değil, oyulmuş tahta kalıpla basılan bir baskıdır; bu yüzden '
                            'binlerce kopyası basıldı. Fuji Dağı\'nı farklı yerlerden gösteren bir dizinin parçasıdır.',
                   'adimlar': ['Dalgayı koyu mavi, köpükleri beyaz bırak.', 'Gökyüzünü açık bej ya da gri boya.',
                               'Kayıkları sarı, Fuji Dağı\'nı mavi ve beyaz yap.']},
            'en': {'ad': 'The Great Wave (Hokusai)', 'h1': 'Hokusai The Great Wave coloring page',
                   'kisa': 'A giant wave with claw-like foam, boats and snowy Mount Fuji in the distance.',
                   'bilgi': 'The Japanese artist Katsushika Hokusai (1760–1849) made The Great Wave off Kanagawa around '
                            '1831. It is not a painting but a woodblock print, so thousands of copies were printed. It is part '
                            'of a series showing Mount Fuji from different places.',
                   'adimlar': ['Make the wave dark blue and leave the foam white.', 'Color the sky light beige or gray.',
                               'Make the boats yellow and Mount Fuji blue and white.']}}},
        {'slug': 'japon-koprusu', 'en': 'japanese-footbridge', 'eser': True, 'metin': {
            'tr': {'ad': 'Japon Köprüsü (Monet)', 'h1': 'Monet Japon Köprüsü ve nilüferler boyama sayfası',
                   'kisa': 'Nilüferli bir havuzun üstünde kemerli tahta köprü ve sarkan söğüt dalları.',
                   'bilgi': 'Fransız ressam Claude Monet (1840–1926) Giverny\'deki evinin bahçesinde bir nilüfer havuzu ve '
                            'üstüne Japon tarzı bir köprü yaptırdı. 1899\'dan sonra bu köprüyü ve nilüferleri defalarca '
                            'boyadı. Monet, ışığın ve rengin anlık değişimini yakalamaya çalışan izlenimcilerdendir.',
                   'adimlar': ['Köprüyü yeşil boya.', 'Suyu mavi ve yeşil karışık, yaprakları koyu yeşil yap.',
                               'Nilüferlere pembe ve beyaz ver.']},
            'en': {'ad': 'The Japanese Footbridge (Monet)', 'h1': 'Monet Japanese footbridge and water lilies coloring page',
                   'kisa': 'An arched wooden bridge over a water lily pond with hanging willow branches.',
                   'bilgi': 'The French painter Claude Monet (1840–1926) had a water lily pond and a Japanese-style bridge '
                            'built in the garden of his home in Giverny. After 1899 he painted the bridge and the water lilies '
                            'again and again. Monet was one of the Impressionists, who tried to capture how light and color change.',
                   'adimlar': ['Color the bridge green.', 'Make the water a mix of blue and green and the lily pads dark green.',
                               'Give the water lilies pink and white.']}}},
        {'slug': 'hayat-agaci', 'en': 'tree-of-life', 'eser': True, 'metin': {
            'tr': {'ad': 'Hayat Ağacı (Klimt)', 'h1': 'Klimt Hayat Ağacı boyama sayfası',
                   'kisa': 'Gövdesinden kıvrıla kıvrıla sarmal yapan dallar ve dallardaki göz biçimli süsler.',
                   'bilgi': 'Avusturyalı ressam Gustav Klimt (1862–1918) Hayat Ağacı\'nı 1905–1909 yılları arasında, '
                            'Brüksel\'deki bir evin yemek salonunu süsleyecek büyük bir duvar panosu için tasarladı. Klimt '
                            'resimlerinde çok altın rengi ve tekrar eden süsler kullanırdı. Dalların sarmalları sonsuz büyümeyi anlatır.',
                   'adimlar': ['Gövdeyi ve dalları sarı ya da altın rengine boya.', 'Sarmalların içine farklı renkler ver.',
                               'Göz biçimli süsleri ve yerdeki daireleri parlak renklerle bitir.']},
            'en': {'ad': 'The Tree of Life (Klimt)', 'h1': 'Klimt The Tree of Life coloring page',
                   'kisa': 'Branches curling into spirals from the trunk, with eye-shaped ornaments along them.',
                   'bilgi': 'The Austrian painter Gustav Klimt (1862–1918) designed The Tree of Life between 1905 and 1909 '
                            'for a large wall panel in the dining room of a house in Brussels. Klimt often used gold and '
                            'repeating ornaments in his work. The spirals of the branches suggest endless growth.',
                   'adimlar': ['Color the trunk and branches yellow or gold.', 'Give the inside of the spirals different colors.',
                               'Finish the eye-shaped ornaments and the circles on the ground in bright colors.']}}},
        {'slug': 'arles-oda', 'en': 'bedroom-in-arles', 'eser': True, 'metin': {
            'tr': {'ad': 'Arles\'daki Yatak Odası (Van Gogh)', 'h1': 'Van Gogh Arles\'daki Yatak Odası boyama sayfası',
                   'kisa': 'Tahta yatak, sandalye, masa, pencere ve duvarda tablolar olan perspektifli bir oda.',
                   'bilgi': 'Van Gogh 1888\'de Arles\'daki "Sarı Ev"de kendi yatak odasını boyadı ve tabloyu o kadar sevdi ki '
                            'iki kez daha yaptı. Duvarları mavi, yatağı sarı, yeri kırmızımsı boyadı. Odanın köşeleri biraz '
                            'eğri görünür; bu, tabloya sıcak ve canlı bir hava verir. İlk sürümü Amsterdam\'daki Van Gogh Müzesi\'ndedir.',
                   'adimlar': ['Duvarları açık mavi, yeri kırmızımsı kahverengi boya.', 'Yatağı ve sandalyeyi sarı yap.',
                               'Pencereyi yeşil, tabloları istediğin renklerle doldur.']},
            'en': {'ad': 'The Bedroom in Arles (Van Gogh)', 'h1': 'Van Gogh The Bedroom in Arles coloring page',
                   'kisa': 'A room in perspective with a wooden bed, a chair, a table, a window and pictures on the wall.',
                   'bilgi': 'In 1888 Van Gogh painted his own bedroom in the "Yellow House" in Arles, and he liked it so much '
                            'that he painted it twice more. He made the walls blue, the bed yellow and the floor reddish. The '
                            'corners of the room look a little crooked, which gives the painting a warm and lively feeling. The '
                            'first version is at the Van Gogh Museum in Amsterdam.',
                   'adimlar': ['Color the walls light blue and the floor reddish brown.', 'Make the bed and chair yellow.',
                               'Color the window green and fill the pictures with any colors you like.']}}},
        {'slug': 'saskin-kaplan', 'en': 'surprised-tiger', 'eser': True, 'metin': {
            'tr': {'ad': 'Şaşırdın! (Rousseau)', 'h1': 'Henri Rousseau Şaşırdın! (Tropik Fırtınada Kaplan) boyama sayfası',
                   'kisa': 'Yağmurlu, şimşekli bir ormanda büyük yaprakların arasından ilerleyen kaplan.',
                   'bilgi': "Fransız ressam Henri Rousseau (1844–1910) Şaşırdın! tablosunu 1891'de yaptı; tablo Tropik Fırtınada Kaplan adıyla da bilinir. Rousseau hiç Fransa dışına çıkmadı; ormanları Paris'teki botanik bahçesinde gördüğü bitkilerden ve kitaplardaki resimlerden hayal ederek çizdi. Bugün tablo Londra'daki Ulusal Galeri'dedir.",
                   'adimlar': ['Kaplanı turuncu boya, çizgilerini siyah bırak.', 'Yaprakları açık ve koyu yeşillerle boya.', 'Gökyüzünü koyu gri, şimşeği sarı yap.']},
            'en': {'ad': 'Surprised! (Rousseau)', 'h1': 'Henri Rousseau Surprised! (Tiger in a Tropical Storm) coloring page',
                   'kisa': 'A tiger creeping through big leaves in a rainy jungle with a flash of lightning.',
                   'bilgi': 'The French painter Henri Rousseau (1844–1910) made Surprised! in 1891; it is also known as Tiger in a Tropical Storm. Rousseau never left France: he imagined his jungles from the plants he saw in a Paris botanical garden and from pictures in books. Today the painting hangs in the National Gallery in London.',
                   'adimlar': ['Color the tiger orange and keep its stripes black.', 'Color the leaves in light and dark greens.', 'Make the sky dark gray and the lightning yellow.']}}},
        {'slug': 'kandinsky-halkalar', 'en': 'kandinsky-circles', 'eser': True, 'metin': {
            'tr': {'ad': 'Kareler ve iç içe halkalar (Kandinsky)', 'h1': 'Kandinsky kareler ve iç içe halkalar boyama sayfası',
                   'kisa': 'On iki karenin her birinde iç içe halkalar: her kareyi farklı renklerle boya.',
                   'bilgi': "Rus ressam Vasiliy Kandinsky (1866–1944) bu küçük renk çalışmasını 1913'te kâğıda suluboya ve guaşla yaptı. Kandinsky renklerin insana farklı duygular verdiğine inanırdı ve hangi renklerin yan yana nasıl göründüğünü denerdi. Çalışma bugün Münih'teki Lenbachhaus müzesindedir.",
                   'adimlar': ['Her karenin zeminini ayrı bir renkle boya.', 'Halkaları içten dışa farklı renklerle boya.', 'Komşu karelerde aynı renkleri yan yana getirme.']},
            'en': {'ad': 'Squares with concentric circles (Kandinsky)', 'h1': 'Kandinsky squares with concentric circles coloring page',
                   'kisa': 'Twelve squares, each with circles inside circles: color every square differently.',
                   'bilgi': 'The Russian painter Wassily Kandinsky (1866–1944) made this small color study in 1913 with watercolor and gouache on paper. Kandinsky believed colors give people different feelings, and he tested how colors look next to each other. The study is now in the Lenbachhaus museum in Munich.',
                   'adimlar': ['Color the background of each square a different color.', 'Color the rings from the inside out in different colors.', 'Try not to repeat the same colors in neighboring squares.']}}},
        {'slug': 'kale-ve-gunes', 'en': 'castle-and-sun', 'eser': True, 'metin': {
            'tr': {'ad': 'Kale ve Güneş (Klee)', 'h1': 'Paul Klee Kale ve Güneş boyama sayfası',
                   'kisa': 'Karelerden, dikdörtgenlerden ve üçgenlerden kurulmuş kuleli bir kale ve yuvarlak bir güneş.',
                   'bilgi': 'İsviçre doğumlu Alman ressam Paul Klee (1879–1940) Kale ve Güneş tablosunu 1928’de yaptı. Klee bu resimde kaleyi yalnızca kare, dikdörtgen ve üçgen gibi basit şekillerle kurdu; şekillerin her birini ayrı bir renkle boyayarak sıcak, mozaik gibi bir görüntü elde etti. Klee çocuk resimlerini de çok severdi.',
                   'adimlar': ['Her şekli ayrı bir renkle boya; yan yana iki şekle aynı rengi verme.', 'Turuncu, kırmızı, sarı ve kahverengi gibi sıcak renkler kullan.', 'Güneşi parlak kırmızıya ya da turuncuya boya.']},
            'en': {'ad': 'Castle and Sun (Klee)', 'h1': 'Paul Klee Castle and Sun coloring page',
                   'kisa': 'A castle with towers built from squares, rectangles and triangles, and a round sun.',
                   'bilgi': 'The Swiss-born German painter Paul Klee (1879–1940) made Castle and Sun in 1928. In this painting Klee built the castle only from simple shapes like squares, rectangles and triangles, and gave each shape its own color, which creates a warm, mosaic-like picture. Klee also loved children’s drawings.',
                   'adimlar': ['Give each shape its own color; don’t use the same color on two neighboring shapes.', 'Use warm colors like orange, red, yellow and brown.', 'Color the sun bright red or orange.']}}},
        {'slug': 'mondrian-kompozisyon', 'en': 'mondrian-composition', 'eser': True, 'metin': {
            'tr': {'ad': 'Kırmızı, Mavi ve Sarılı Kompozisyon (Mondrian)', 'h1': 'Piet Mondrian Kırmızı, Mavi ve Sarılı Kompozisyon boyama sayfası',
                   'kisa': 'Kalın siyah çizgilerle bölünmüş beyaz alanlar; renkli noktalar kırmızı, mavi ve sarının yerini gösterir.',
                   'bilgi': 'Hollandalı ressam Piet Mondrian (1872–1944) bu tabloyu 1930’da yaptı. Mondrian yalnızca düz siyah çizgiler, beyaz alanlar ve üç ana rengi (kırmızı, mavi, sarı) kullanarak dengeli bir resim kurmaya çalıştı. Büyük kırmızı kare ile küçük mavi ve sarı alanlar birbirini dengeler. Tablo bugün Zürih’teki Kunsthaus müzesindedir.',
                   'adimlar': ['Kırmızı noktalı büyük kareyi kırmızıya boya.', 'Mavi noktalı alanı maviye, sarı noktalı küçük alanı sarıya boya.', 'Diğer alanları beyaz bırak; kendi kompozisyonunu da yan sayfaya çizebilirsin.']},
            'en': {'ad': 'Composition with Red, Blue and Yellow (Mondrian)', 'h1': 'Piet Mondrian Composition with Red, Blue and Yellow coloring page',
                   'kisa': 'White areas divided by thick black lines; colored dots show where red, blue and yellow go.',
                   'bilgi': 'The Dutch painter Piet Mondrian (1872–1944) made this painting in 1930. Mondrian tried to build a balanced picture using only straight black lines, white areas and the three primary colors: red, blue and yellow. The big red square and the small blue and yellow areas balance each other. The painting is in the Kunsthaus museum in Zurich.',
                   'adimlar': ['Color the big square with the red dot red.', 'Color the area with the blue dot blue and the small area with the yellow dot yellow.', 'Leave the other areas white; you can draw your own composition on another sheet too.']}}},
        {'slug': 'mavi-at', 'en': 'blue-horse', 'eser': True, 'metin': {
            'tr': {'ad': 'Mavi At (Franz Marc)', 'h1': 'Franz Marc Mavi At boyama sayfası',
                   'kisa': 'Başını eğmiş, sakin duran bir at ve arkasında yuvarlak tepeler; köşedeki mavi nokta atın rengini gösterir.',
                   'bilgi': 'Alman ressam Franz Marc (1880–1916) Mavi At I tablosunu 1911’de yaptı. Marc hayvanları gerçek renkleriyle değil, onlara yakıştırdığı duygularla boyadı: ona göre mavi huzuru ve nezaketi, sarı neşeyi, kırmızı gücü anlatırdı. Arkadaşı Kandinsky ile birlikte “Mavi Süvari” adlı bir sanatçı grubu kurdu.',
                   'adimlar': ['Atı mavinin farklı tonlarıyla boya; gövdede koyu, karında açık mavi kullan.', 'Tepeler için kırmızı, sarı ya da mor gibi canlı renkler seç.', 'Gökyüzünü atın mavisinden farklı bir renge boya ki at öne çıksın.']},
            'en': {'ad': 'Blue Horse (Franz Marc)', 'h1': 'Franz Marc Blue Horse coloring page',
                   'kisa': 'A calm horse with its head bowed and round hills behind it; the blue dot in the corner shows the horse’s color.',
                   'bilgi': 'The German painter Franz Marc (1880–1916) painted Blue Horse I in 1911. Marc didn’t paint animals in their real colors but in the feelings he saw in them: for him blue meant peace and gentleness, yellow joy and red strength. Together with his friend Kandinsky he founded an artists’ group called The Blue Rider.',
                   'adimlar': ['Color the horse in different shades of blue; use dark blue on the body and light blue on the belly.', 'Choose bright colors like red, yellow or purple for the hills.', 'Color the sky a different color from the horse so the horse stands out.']}}},
        {'slug': 'koprude-sagnak', 'en': 'sudden-shower-on-the-bridge', 'eser': True, 'metin': {
            'tr': {'ad': 'Köprüde Ani Sağanak (Hiroshige)', 'h1': 'Hiroshige Köprüde Ani Sağanak boyama sayfası',
                   'kisa': 'Çapraz uzanan ahşap köprü, şemsiyeli ve hasır şapkalı yolcular, ince yağmur çizgileri ve uzakta karşı kıyı.',
                   'bilgi': 'Japon sanatçı Utagawa Hiroshige (1797–1858), Ōhashi Köprüsünde Ani Sağanak baskısını 1857’de “Edo’nun Yüz Ünlü Manzarası” dizisi için yaptı. Bu resim tahta oyma baskıdır: her renk için ayrı bir tahta kalıp oyulur ve kâğıda sırayla basılır. Yağmuru ince çapraz çizgilerle göstermesiyle ünlüdür; Van Gogh bu baskıyı çok beğenip kendi yorumuyla kopyalamıştı.',
                   'adimlar': ['Yağmur çizgilerini boyama; onlar yalnızca yağmuru gösterir.', 'Köprüyü kahverengi, nehri lacivert ve yeşilin karışımıyla boya.', 'Gökyüzünün üst kısmını koyu gri, alt kısmını açık gri yap; fırtına havası çıksın.']},
            'en': {'ad': 'Sudden Shower on the Bridge (Hiroshige)', 'h1': 'Hiroshige Sudden Shower over the Bridge coloring page',
                   'kisa': 'A wooden bridge running across the page, travelers with umbrellas and straw hats, thin rain lines and the far shore.',
                   'bilgi': 'The Japanese artist Utagawa Hiroshige (1797–1858) made Sudden Shower over the Ōhashi Bridge in 1857 for his series “One Hundred Famous Views of Edo.” It is a woodblock print: a separate carved wooden block is made for each color and printed onto the paper one after another. It is famous for showing rain with fine slanted lines; Van Gogh admired this print so much that he copied it in his own way.',
                   'adimlar': ['Don’t color the rain lines; they only show the rain.', 'Color the bridge brown and the river a mix of navy and green.', 'Make the top of the sky dark gray and the bottom light gray for stormy weather.']}}},
        {'slug': 'meyvelerden-yuz', 'en': 'fruit-face', 'eser': True, 'metin': {
            'tr': {'ad': 'Meyvelerden yüz (Arcimboldo, Yaz, 1563)', 'h1': 'Arcimboldo esinli meyvelerden yüz boyama sayfası',
                   'kisa': 'Arcimboldo’nun Yaz tablosundan esinlenen, meyve ve sebzelerden kurulmuş bir yüz: elma yanaklar, armut burun, kiraz dudaklar, üzüm saçlar.',
                   'bilgi': 'Giuseppe Arcimboldo (1526–1593) İtalyan bir ressamdı. Viyana ve Prag’daki saraylarda çalıştı. 1563’te Dört Mevsim adlı dizisini yaptı; Yaz tablosundaki baş, yazın yetişen meyve ve sebzelerden oluşur. Uzaktan bakınca bir yüz, yakından bakınca bir meyve sepeti görürsün. Bu sayfa tablonun kopyası değil, aynı fikirle sade çizgilerle yeniden çizildi.',
                   'adimlar': ['Önce meyveleri gerçek renkleriyle boya: kırmızı elma, sarı armut, mor üzüm.', 'Yüzün kalan kısmını açık bir renkle boya.', 'İstersen kendi meyveli yüzünü de çiz: burun için muz, göz için zeytin olabilir.']},
            'en': {'ad': 'Fruit face (Arcimboldo, Summer, 1563)', 'h1': 'Arcimboldo-inspired fruit face coloring page',
                   'kisa': 'A face made of fruit and vegetables, inspired by Arcimboldo’s Summer: apple cheeks, a pear nose, cherry lips and grape hair.',
                   'bilgi': 'Giuseppe Arcimboldo (1526–1593) was an Italian painter who worked at royal courts in Vienna and Prague. In 1563 he made a series called The Four Seasons; the head in Summer is built from fruit and vegetables that grow in summer. From far away you see a face; up close you see a fruit basket. This page is not a copy of the painting: it was redrawn with simple lines using the same idea.',
                   'adimlar': ['First color the fruit in their real colors: red apples, a yellow pear, purple grapes.', 'Color the rest of the face in a light color.', 'If you like, draw your own fruit face too: a banana could be a nose and olives could be eyes.']}}},
        {'slug': 'kirmizi-fuji', 'en': 'red-fuji', 'eser': True, 'metin': {
            'tr': {'ad': 'Kırmızı Fuji (Hokusai, yaklaşık 1831)', 'h1': 'Hokusai Kırmızı Fuji esinli boyama sayfası',
                   'kisa': 'Hokusai’nin Güzel Rüzgâr, Açık Sabah baskısından esinlenen büyük dağ, tepesinde kar, eteklerinde orman ve sıra sıra küçük bulutlar.',
                   'bilgi': 'Katsushika Hokusai (1760–1849) Japon bir ressam ve baskı ustasıydı. Yaklaşık 1830–1832 yıllarında Fuji Dağı’nın Otuz Altı Görünümü dizisini yaptı. Bu dizideki Güzel Rüzgâr, Açık Sabah baskısı “Kırmızı Fuji” diye de bilinir: açık bir sabah güneşin ilk ışıkları dağı kırmızıya boyar. Baskı tahta kalıplarla yapılırdı; her renk için ayrı kalıp oyulurdu. Bu sayfa kopya değil, sade çizgilerle yeniden çizildi.',
                   'adimlar': ['Dağı kırmızı ve kahverengi tonlarıyla boya, tepeye doğru koyulaştır.', 'Kar çizgilerini beyaz bırak.', 'Gökyüzünü mavi, küçük bulutları beyaz, eteklerdeki ormanı koyu yeşil yap.']},
            'en': {'ad': 'Red Fuji (Hokusai, about 1831)', 'h1': 'Hokusai Red Fuji–inspired coloring page',
                   'kisa': 'A big mountain inspired by Hokusai’s print Fine Wind, Clear Morning, with snow at the top, a forest at the bottom and rows of little clouds.',
                   'bilgi': 'Katsushika Hokusai (1760–1849) was a Japanese painter and printmaker. Around 1830–1832 he made the series Thirty-six Views of Mount Fuji. The print Fine Wind, Clear Morning from that series is also known as “Red Fuji”: on a clear morning the first rays of the sun turn the mountain red. The prints were made with wooden blocks, a separate carved block for each color. This page is not a copy; it was redrawn with simple lines.',
                   'adimlar': ['Color the mountain in shades of red and brown, darker toward the top.', 'Leave the snow lines white.', 'Make the sky blue, the little clouds white and the forest at the bottom dark green.']}}},
        {'slug': 'badem-cicekleri', 'en': 'almond-blossom', 'eser': True, 'metin': {
            'tr': {'ad': 'Badem çiçekleri (Van Gogh, 1890)', 'h1': 'Van Gogh esinli badem çiçekleri boyama sayfası',
                   'kisa': 'Van Gogh’un Badem Çiçekleri tablosundan esinlenen, gökyüzüne uzanan dallar, beş yapraklı beyaz çiçekler ve tomurcuklar.',
                   'bilgi': 'Vincent van Gogh (1853–1890) Hollandalı bir ressamdı. 1890’da Fransa’nın güneyinde, kardeşi Theo’nun oğlu doğduğunda yeğenine armağan olarak Badem Çiçekleri tablosunu yaptı. Badem ağacı kışın sonunda, baharın ilk günlerinde çiçek açar; bu yüzden tablo yeni bir hayatın başlangıcını anlatır. Bu sayfa tablonun kopyası değil, aynı fikirle sade çizgilerle yeniden çizildi.',
                   'adimlar': ['Gökyüzünü açık ya da turkuaz bir maviyle boya; Van Gogh da öyle yaptı.', 'Dalları kahverengi ve yeşil tonlarla boya.', 'Çiçekleri beyaz bırak ya da çok açık pembe yap, ortalarını sarı boya.']},
            'en': {'ad': 'Almond blossom (Van Gogh, 1890)', 'h1': 'Van Gogh-inspired almond blossom coloring page',
                   'kisa': 'Branches reaching across the sky, five-petal white flowers and buds, inspired by Van Gogh’s Almond Blossom.',
                   'bilgi': 'Vincent van Gogh (1853–1890) was a Dutch painter. In 1890, in the south of France, he painted Almond Blossom as a gift when his brother Theo’s baby son was born. Almond trees bloom at the very end of winter, in the first days of spring, so the painting is about the start of a new life. This page is not a copy of the painting: it was redrawn with simple lines using the same idea.',
                   'adimlar': ['Color the sky light blue or turquoise, as Van Gogh did.', 'Color the branches in browns and greens.', 'Leave the flowers white or make them very pale pink, with yellow centers.']}}},
        {'slug': 'karda-avcilar', 'en': 'hunters-in-the-snow', 'eser': True, 'metin': {
            'tr': {'ad': 'Karda avcılar (Bruegel, 1565)', 'h1': 'Bruegel esinli karda avcılar boyama sayfası',
                   'kisa': 'Bruegel’in Karda Avcılar tablosundan esinlenen kış manzarası: tepeden inen avcılar ve köpekler, çıplak ağaçlar, donmuş göllerde kayan küçük insanlar.',
                   'bilgi': 'Pieter Bruegel (yaklaşık 1525–1569), bugünkü Belçika’da yaşamış Flaman bir ressamdı. 1565’te yılın aylarını anlatan bir dizi resim yaptı; Karda Avcılar kış aylarını gösterir ve bugün Viyana’da bir müzededir. Resimde yorgun avcılar köye dönerken aşağıda insanlar buzda kayar ve oyun oynar. Bu sayfa tablonun kopyası değil, aynı fikirle sade çizgilerle yeniden çizildi.',
                   'adimlar': ['Karı beyaz bırak, gökyüzünü ve buzu soğuk yeşil-mavi tonlarla boya.', 'Avcıları, köpekleri ve ağaçları koyu kahverengi ve gri yap.', 'Evlere ve kayan insanlara küçük kırmızı ya da sarı lekeler ekle; kış resmi canlanır.']},
            'en': {'ad': 'Hunters in the snow (Bruegel, 1565)', 'h1': 'Bruegel-inspired hunters in the snow coloring page',
                   'kisa': 'A winter landscape inspired by Bruegel’s Hunters in the Snow: hunters and dogs coming down a hill, bare trees and tiny people skating on frozen ponds.',
                   'bilgi': 'Pieter Bruegel (about 1525–1569) was a Flemish painter who lived in what is now Belgium. In 1565 he painted a series about the months of the year; Hunters in the Snow shows the winter months and hangs today in a museum in Vienna. In the picture, tired hunters return to the village while people below skate and play on the ice. This page is not a copy of the painting: it was redrawn with simple lines using the same idea.',
                   'adimlar': ['Leave the snow white and color the sky and the ice in cold green-blue shades.', 'Make the hunters, dogs and trees dark brown and gray.', 'Add small red or yellow spots to the houses and skaters; the winter picture comes alive.']}}},
        {'slug': 'genc-tavsan', 'en': 'young-hare-durer', 'eser': True, 'metin': {
            'tr': {'ad': 'Genç Tavşan (Dürer, 1502)', 'h1': 'Genç Tavşan (Albrecht Dürer) boyama sayfası',
                   'kisa': 'Yere oturmuş, kulakları dik, tüyleri ince çizgili bir yaban tavşanı.',
                   'bilgi': 'Genç Tavşan, Alman ressam Albrecht Dürer’in 1502’de yaptığı suluboya ve guaş resimdir. Dürer tavşanın her tüyünü çok ince fırça darbeleriyle tek tek boyadı; gözünde pencereden yansıyan ışık bile görünür. Resim bugün Viyana’daki Albertina müzesindedir.',
                   'adimlar': ['Tavşanı kahverengi, bej ve gri tonlarla boya.', 'Tüy çizgilerinin üstünden koyu renkle kısa kısa çizgiler çek.', 'Gözü koyu boya, içindeki küçük beyaz parıltıyı boş bırak.']},
            'en': {'ad': 'Young Hare (Dürer, 1502)', 'h1': 'Young Hare (Albrecht Dürer) coloring page',
                   'kisa': 'A wild hare sitting on the ground with its ears up and fur drawn in fine lines.',
                   'bilgi': 'Young Hare is a watercolor and gouache painting by the German artist Albrecht Dürer from 1502. Dürer painted every hair of the hare with very fine brushstrokes; you can even see a window reflected in its eye. The painting is kept today at the Albertina museum in Vienna.',
                   'adimlar': ['Color the hare in browns, beiges and grays.', 'Draw short dark strokes over the fur lines.', 'Color the eye dark and leave the tiny white sparkle empty.']}}},
        {'slug': 'horoz-ve-ortanca', 'en': 'rooster-and-hydrangeas-jakuchu', 'eser': True, 'metin': {
            'tr': {'ad': 'Horoz ve Ortanca (Jakuçu, yak. 1759)', 'h1': 'Horoz ve Ortanca (Itō Jakuçu) boyama sayfası',
                   'kisa': 'Kuyruğu yay gibi kıvrılan bir horoz ve yanında top top ortanca çiçekleri.',
                   'bilgi': 'Itō Jakuçu, 1700’lerde Kyoto’da yaşamış bir Japon ressamdır. Bahçesinde horozlar besler, onları saatlerce izleyip çizerdi. Bu resim, otuz parçalık “Renkli Canlılar Dünyası” dizisindendir; her tüyü ve her çiçeği çok parlak renklerle boyadı.',
                   'adimlar': ['Horozun ibiğini ve sakalını kırmızıya boya.', 'Kuyruk tüylerini koyu yeşil, lacivert ve siyahla sırayla boya.', 'Ortanca toplarını mavi ve mor tonlarla, yaprakları yeşille boya.']},
            'en': {'ad': 'Rooster and Hydrangeas (Jakuchū, c. 1759)', 'h1': 'Rooster and Hydrangeas (Itō Jakuchū) coloring page',
                   'kisa': 'A rooster with a tail that curves like a bow, next to round clusters of hydrangea flowers.',
                   'bilgi': 'Itō Jakuchū was a Japanese painter who lived in Kyoto in the 1700s. He kept roosters in his garden and watched and drew them for hours. This picture belongs to his thirty-scroll series “Colorful Realm of Living Beings”, where he painted every feather and flower in very bright colors.',
                   'adimlar': ['Color the rooster’s comb and wattle red.', 'Color the tail feathers in turn with dark green, navy blue and black.', 'Color the hydrangea balls in blues and purples and the leaves green.']}}},
        {'slug': 'gelincikler', 'en': 'poppies-monet', 'eser': True, 'metin': {
            'tr': {'ad': 'Gelincikler (Monet, 1873)', 'h1': 'Gelincikler (Claude Monet) boyama sayfası',
                   'kisa': 'Tepeden inen bir gelincik tarlası, şemsiyeli bir kadın ile çocuk ve ufukta ağaç sırası.',
                   'bilgi': 'Gelincikler, Fransız ressam Claude Monet’nin 1873’te Argenteuil yakınında yaptığı bir yağlı boya resimdir. Önde ve yamaçta birer anne ile çocuk yürür; kırmızı gelincikler küçük fırça lekeleriyle boyanmıştır. Resim bugün Paris’teki Orsay Müzesi’ndedir.',
                   'adimlar': ['Gelincikleri kırmızıya, ortalarını siyaha boya; yakındakiler büyük, uzaktakiler küçük.', 'Çimeni yeşilin farklı tonlarıyla kısa kısa çizgilerle boya.', 'Gökyüzünü açık mavi, bulutları beyaz ve gri bırak; şemsiyeye bir renk seç.']},
            'en': {'ad': 'Poppies (Monet, 1873)', 'h1': 'Poppies (Claude Monet) coloring page',
                   'kisa': 'A field of poppies rolling down a hill, a woman with an umbrella and a child, and a line of trees on the horizon.',
                   'bilgi': 'Poppies is an oil painting by the French artist Claude Monet, made near Argenteuil in 1873. A mother and child walk in front and another pair on the slope, and the red poppies are painted with little dabs of the brush. The painting is kept today at the Musée d’Orsay in Paris.',
                   'adimlar': ['Color the poppies red with black centers; near ones are big, far ones small.', 'Color the grass with short strokes in different greens.', 'Make the sky light blue, leave the clouds white and gray, and pick a color for the umbrella.']}}},
        {'slug': 'balon', 'en': 'the-ball-vallotton', 'eser': True, 'metin': {
            'tr': {'ad': 'Balon (Vallotton, 1899)', 'h1': 'Balon (Félix Vallotton) boyama sayfası',
                   'kisa': 'Yukarıdan bakılan bir park: hasır şapkalı çocuk güneşli kumda topuna koşuyor, öbür yarı ağaç gölgesinde.',
                   'bilgi': 'Balon, İsviçreli ressam Félix Vallotton’un 1899’da yaptığı bir resimdir. Sahneye sanki bir ağacın tepesinden bakarız: bir yanda sıcak sarı kum, öbür yanda ağaçların koyu yeşil gölgesi vardır. Hasır şapkalı çocuk kırmızı topunu kovalarken uzakta iki küçük insan görünür. Resim bugün Paris’teki Orsay Müzesi’ndedir.',
                   'adimlar': ['Güneşli kumu sarı ve açık turuncuya boya.', 'Gölgeli tarafı koyu yeşil, ağaç tepelerini daha açık yeşil boya.', 'Topu kırmızı, çocuğun giysisini beyaz ve şapkasını sarıya boya.']},
            'en': {'ad': 'The Ball (Vallotton, 1899)', 'h1': 'The Ball (Félix Vallotton) coloring page',
                   'kisa': 'A park seen from above: a child in a straw hat runs to a ball on sunny sand, the other half in tree shade.',
                   'bilgi': 'The Ball is a painting by the Swiss artist Félix Vallotton from 1899. We look at the scene as if from the top of a tree: warm yellow sand on one side and the dark green shade of the trees on the other. A child in a straw hat chases a red ball while two tiny people stand far away. The painting is kept today at the Musée d’Orsay in Paris.',
                   'adimlar': ['Color the sunny sand yellow and light orange.', 'Color the shady side dark green and the treetops a lighter green.', 'Color the ball red, the child’s clothes white and the hat yellow.']}}},
        {'slug': 'elmalar-ve-portakallar', 'en': 'apples-and-oranges', 'eser': True, 'metin': {
            'tr': {'ad': 'Elmalar ve Portakallar (Cézanne)', 'h1': 'Cézanne Elmalar ve Portakallar boyama sayfası',
                   'kisa': 'Kıvrımlı beyaz örtü, ayaklı meyve tabağı, desenli sürahi, elmalar ve portakallar; arkada desenli perde.',
                   'bilgi': 'Paul Cézanne bu natürmortu yaklaşık 1899’da Fransa’da yaptı. Masadaki eşyaları defalarca yerleştirip aynı meyveleri farklı açılardan inceledi. Kıvrımlı beyaz örtü ile sıcak turuncu ve kırmızı meyveler arasındaki karşıtlık resmi canlı kılar.',
                   'adimlar': ['Meyveleri kırmızı, turuncu ve sarının farklı tonlarıyla boya.', 'Beyaz örtüye kıvrımlarda açık mavi ya da gri gölgeler ekle.', 'Arkadaki perdeyi koyu bir renkle boya ki meyveler öne çıksın.']},
            'en': {'ad': 'Apples and Oranges (Cézanne)', 'h1': 'Cézanne Apples and Oranges coloring page',
                   'kisa': 'A folded white cloth, a fruit stand, a patterned jug, apples and oranges, with a patterned curtain behind.',
                   'bilgi': 'Paul Cézanne painted this still life in France around 1899. He arranged the objects on the table again and again and studied the same fruit from different angles. The contrast between the folded white cloth and the warm orange and red fruit makes the picture lively.',
                   'adimlar': ['Color the fruit with different shades of red, orange and yellow.', 'Add light blue or gray shadows in the folds of the white cloth.', 'Color the curtain behind in a dark color so the fruit stands out.']}}},
        {'slug': 'mavi-koltukta-kiz', 'en': 'little-girl-in-a-blue-armchair', 'eser': True, 'metin': {
            'tr': {'ad': 'Mavi Koltukta Küçük Kız (Cassatt)', 'h1': 'Cassatt Mavi Koltukta Küçük Kız boyama sayfası',
                   'kisa': 'Desenli büyük koltuğa yayılmış bir kız çocuğu, yandaki koltukta uyuyan köpek, arkada pencereler.',
                   'bilgi': 'Mary Cassatt bu resmi 1878’de Paris’te yaptı. Çocukları süslü pozlarda değil, gerçekte oldukları gibi, burada yorgun ve sıkılmış hâlde gösterdi. Odayı dolduran iri mavi koltuklar resmin en dikkat çekici bölümüdür.',
                   'adimlar': ['Koltukları farklı mavi tonlarıyla boya; desenlere koyu mavi ver.', 'Kızın elbisesini beyaz bırakıp gölgelerini açık gri yap.', 'Köpeği ve pencereleri sıcak renklerle boya.']},
            'en': {'ad': 'Little Girl in a Blue Armchair (Cassatt)', 'h1': 'Cassatt Little Girl in a Blue Armchair coloring page',
                   'kisa': 'A girl sprawled on a big patterned armchair, a small dog asleep on the next chair and windows behind.',
                   'bilgi': 'Mary Cassatt painted this picture in Paris in 1878. She showed children not in fancy poses but as they really are, here tired and bored. The big blue armchairs that fill the room are the most striking part of the picture.',
                   'adimlar': ['Color the armchairs with different blues and give the patterns a dark blue.', 'Leave the girl’s dress white and make its shadows light gray.', 'Color the dog and the windows with warm colors.']}}},
        {'slug': 'susenler', 'en': 'irises-van-gogh', 'eser': True, 'metin': {
            'tr': {'ad': 'Süsenler (Van Gogh, 1889)', 'h1': 'Van Gogh Süsenler boyama sayfası',
                   'kisa': 'Kılıç gibi uzun yapraklar arasında süsen çiçekleri, arkada küçük turuncu çiçekler ve önde toprak. Van Gogh esinli yeniden çizim.',
                   'bilgi': 'Vincent van Gogh Süsenler’i 1889’da Fransa’da kaldığı bir hastanenin bahçesinde çizdi. Resimde mavi-mor süsenlerin arasında tek bir beyaz süsen dikkat çeker. Kalın, kıvrımlı çizgileri ve canlı renkleriyle bugün dünyanın en sevilen resimlerinden biridir.',
                   'adimlar': ['Süsenleri mavi ve mor tonlarıyla boya; birini beyaz bırak.', 'Uzun yaprakları farklı yeşillerle boya, bazılarına mavi kat.', 'Arkadaki çiçekleri turuncuya, toprağı kırmızımsı kahverengiye boya.']},
            'en': {'ad': 'Irises (Van Gogh, 1889)', 'h1': 'Van Gogh Irises coloring page',
                   'kisa': 'Iris flowers among long sword-like leaves, small orange flowers behind and soil in front. A redrawing inspired by Van Gogh.',
                   'bilgi': 'Vincent van Gogh painted Irises in 1889 in the garden of a hospital where he was staying in France. Among the blue-purple irises, a single white iris catches the eye. With its thick, curving lines and bright colors, it is one of the best-loved paintings in the world.',
                   'adimlar': ['Color the irises in shades of blue and purple; leave one white.', 'Color the long leaves in different greens and add blue to some.', 'Color the flowers in the back orange and the soil reddish brown.']}}},
        {'slug': 'mavi-dansculer', 'en': 'blue-dancers-degas', 'eser': True, 'metin': {
            'tr': {'ad': 'Mavi Dansçılar (Degas, yaklaşık 1897)', 'h1': 'Degas Mavi Dansçılar boyama sayfası',
                   'kisa': 'Sahne arkasında kostümlerini düzelten üç balerin, kabarık tütüler, saçlarda çiçekler ve arkada sahne dekoru. Degas esinli yeniden çizim.',
                   'bilgi': 'Edgar Degas balerinleri çizmeyi çok severdi; onları sahnede değil, çoğunlukla prova yaparken ya da sahne arkasında hazırlanırken çizdi. Mavi Dansçılar’ı yumuşak renkli pastel boyalarla yaptı. Balerinlerin kolları resme hareket ve ritim katar.',
                   'adimlar': ['Tütüleri ve kostümleri mavinin farklı tonlarıyla boya.', 'Saçlardaki çiçeklere ve dekora sıcak renkler (turuncu, sarı) kat.', 'Zemini yumuşak bir renkle boya; pastel boya varsa parmakla dağıt.']},
            'en': {'ad': 'Blue Dancers (Degas, around 1897)', 'h1': 'Degas Blue Dancers coloring page',
                   'kisa': 'Three ballerinas fixing their costumes backstage, fluffy tutus, flowers in their hair and painted scenery behind. A redrawing inspired by Degas.',
                   'bilgi': 'Edgar Degas loved drawing ballerinas; he usually showed them not on stage but rehearsing or getting ready backstage. He made Blue Dancers with soft-colored pastels. The dancers’ arms give the picture movement and rhythm.',
                   'adimlar': ['Color the tutus and costumes in different shades of blue.', 'Add warm colors (orange, yellow) to the hair flowers and the scenery.', 'Color the floor in a soft color; if you have pastels, blend with your finger.']}}},
        {'slug': 'saman-yiginlari', 'en': 'haystacks', 'eser': True, 'metin': {
            'tr': {'ad': 'Saman Yığınları (Monet)', 'h1': 'Saman Yığınları boyama sayfası (Monet esinli)',
                   'kisa': 'Claude Monet’nin Saman Yığınları dizisinden esinlenen tarla: alçak güneş, iki büyük saman yığını, uzun gölgeler, arkada ağaçlar ve evler.',
                   'bilgi': 'Claude Monet 1890 ve 1891’de evinin yakınındaki tarlada aynı saman yığınlarını defalarca boyadı. Sabah, akşam, karlı ve sisli günlerde ışık değiştikçe renkler de değişti. Bu dizi, ışığın renkleri nasıl değiştirdiğini gösterir. Bu sayfa eserin çocuklar için yeniden çizilmiş bir yorumudur.',
                   'adimlar': ['Önce bir zaman seç: sabah, öğle ya da gün batımı.', 'Gökyüzünü ve güneşi o saatin renkleriyle boya.', 'Saman yığınlarını ışık alan yanı açık, gölgesi koyu olacak şekilde boya.']},
            'en': {'ad': 'Haystacks (Monet)', 'h1': 'Haystacks coloring page (inspired by Monet)',
                   'kisa': 'A field inspired by Claude Monet’s Haystacks series: a low sun, two big haystacks, long shadows, trees and houses behind.',
                   'bilgi': 'In 1890 and 1891, Claude Monet painted the same haystacks in a field near his home again and again. In the morning, the evening, in snow and in fog, the colors changed as the light changed. The series shows how light changes colors. This page is a redrawn version of the painting for children.',
                   'adimlar': ['First choose a time: morning, noon or sunset.', 'Color the sky and the sun with the colors of that time.', 'Color the haystacks light on the sunny side and dark in the shade.']}}},
        {'slug': 'ruzgari-arkaya-almak', 'en': 'breezing-up', 'eser': True, 'metin': {
            'tr': {'ad': 'Rüzgârı Arkaya Almak (Homer)', 'h1': 'Rüzgârı Arkaya Almak boyama sayfası (Winslow Homer esinli)',
                   'kisa': 'Winslow Homer’ın tablosundan esinlenen dalgalı deniz: yana yatmış küçük yelkenli, dümende bir adam ve üç çocuk, büyük yelken ve uzakta bir gemi.',
                   'bilgi': 'Amerikalı ressam Winslow Homer bu tabloyu 1873 ile 1876 arasında yaptı. Rüzgâr yelkeni doldurunca tekne yana yatar ve hızla ilerler. Homer denizin, gökyüzünün ve rüzgârın hareketini göstermeyi severdi. Bu sayfa eserin çocuklar için yeniden çizilmiş bir yorumudur.',
                   'adimlar': ['Önce gökyüzünü ve bulutu boya.', 'Denizi dalgaların tepesi açık, aralarındaki yerler koyu olacak şekilde boya.', 'Yelkeni, tekneyi ve yolcuların kıyafetlerini boya.']},
            'en': {'ad': 'Breezing Up (Homer)', 'h1': 'Breezing Up coloring page (inspired by Winslow Homer)',
                   'kisa': 'A choppy sea inspired by Winslow Homer’s painting: a small sailboat leaning over, a man at the tiller and three boys, a big sail and a ship far away.',
                   'bilgi': 'The American painter Winslow Homer made this painting between 1873 and 1876. When the wind fills the sail, the boat leans over and moves fast. Homer loved to show the movement of the sea, the sky and the wind. This page is a redrawn version of the painting for children.',
                   'adimlar': ['First color the sky and the cloud.', 'Color the sea light on the wave tops and darker between them.', 'Color the sail, the boat and the passengers’ clothes.']}}},
        {'slug': 'elma-agaci', 'en': 'apple-tree', 'eser': True, 'metin': {
            'tr': {'ad': 'Elma Ağacı (Klimt)', 'h1': 'Elma Ağacı boyama sayfası (Klimt esinli)',
                   'kisa': 'Kâğıdın yarısını dolduran yuvarlak bir elma ağacı tacı, içinde elmalar ve küçük yapraklar; kısa gövde, arkada ince ağaçlar ve önde çiçekli çayır.',
                   'bilgi': 'Avusturyalı ressam Gustav Klimt bu tabloyu 1912 civarında yaptı. Ağacın tacı küçük renk noktalarından oluşan bir halı gibidir. Bu sayfa tablonun sade çizgilerle yeniden çizilmiş hâlidir.',
                   'adimlar': ['Ağacın tacını yeşilin farklı tonlarıyla boya.', 'Elmaları kırmızı, sarı ve turuncuyla boya.', 'Çayırdaki küçük çiçekleri rengârenk boya.']},
            'en': {'ad': 'The Apple Tree (Klimt)', 'h1': 'The Apple Tree coloring page (inspired by Klimt)',
                   'kisa': 'A round apple tree crown filling half the page, with apples and little leaves inside; a short trunk, thin trees behind and a meadow full of flowers in front.',
                   'bilgi': 'The Austrian painter Gustav Klimt made this painting around 1912. The crown of the tree looks like a carpet of tiny dots of color. This page is the painting redrawn with simple lines.',
                   'adimlar': ['Color the crown of the tree with different shades of green.', 'Color the apples red, yellow and orange.', 'Color the little flowers in the meadow in many colors.']}}},
        {'slug': 'erik-bahcesi', 'en': 'plum-garden', 'eser': True, 'metin': {
            'tr': {'ad': 'Erik Bahçesi (Hiroshige)', 'h1': 'Erik Bahçesi boyama sayfası (Hiroshige esinli)',
                   'kisa': 'Önde kâğıdı çaprazlama geçen kalın, eğri büğrü bir erik dalı ve çiçekleri; arkada küçük erik ağaçları, alçak bir çit ve gezinen insanlar.',
                   'bilgi': 'Japon ressam Utagawa Hiroshige bu resmi 1857’de tahta kalıpla bastı. Dalı çok yakından, ağaçları uzakta gösterdi; böylece resim derin görünür. Bu sayfa resmin sade çizgilerle yeniden çizilmiş hâlidir.',
                   'adimlar': ['Gökyüzünü kırmızıdan sarıya geçen renklerle boya.', 'Dalı koyu kahverengiyle, çiçekleri beyaz ve pembeyle boya.', 'Uzaktaki ağaçları ve çiti açık renklerle boya.']},
            'en': {'ad': 'Plum Garden (Hiroshige)', 'h1': 'Plum Garden coloring page (inspired by Hiroshige)',
                   'kisa': 'In front, a thick, crooked plum branch with blossoms crossing the page; behind it, small plum trees, a low fence and people taking a walk.',
                   'bilgi': 'The Japanese artist Utagawa Hiroshige printed this picture with wooden blocks in 1857. He showed the branch very close and the trees far away, so the picture looks deep. This page is the print redrawn with simple lines.',
                   'adimlar': ['Color the sky from red to yellow.', 'Color the branch dark brown and the blossoms white and pink.', 'Color the trees far away and the fence with light colors.']}}},
        {'slug': 'durer-gergedan', 'en': 'durers-rhinoceros', 'eser': True, 'metin': {
            'tr': {'ad': 'Dürer’in gergedanı', 'h1': 'Dürer’in gergedanı boyama sayfası (yeniden çizim)',
                   'kisa': 'Zırh plakalarıyla kaplı gibi görünen iri bir gergedan: burnunda büyük boynuz, sırtında küçük bükük bir boynuz, pullu bacaklar.',
                   'bilgi': 'Albrecht Dürer bu gergedanı 1515’te bir gravür olarak yaptı. Gergedanı hiç görmemişti; yalnızca bir mektup okumuş ve küçük bir çizime bakmıştı. Bu yüzden onu zırh giymiş gibi hayal etti. Bu sayfa o resimden esinlenip sade çizgilerle yeniden çizildi.',
                   'adimlar': ['Gergedanı gri ve kahverengi tonlarla boya.', 'Plakaların kenarlarını biraz daha koyu yap.', 'Zemini ve gökyüzünü açık renklerle boya.']},
            'en': {'ad': 'Dürer’s rhinoceros', 'h1': 'Dürer’s rhinoceros coloring page (redrawn)',
                   'kisa': 'A big rhinoceros that seems covered in armor plates: a large horn on its nose, a small twisted horn on its back and scaly legs.',
                   'bilgi': 'Albrecht Dürer made this rhinoceros as a woodcut print in 1515. He had never seen a rhinoceros; he had only read a letter and looked at a small sketch. So he imagined it wearing armor. This page was redrawn in simple lines, inspired by that picture.',
                   'adimlar': ['Color the rhinoceros in shades of gray and brown.', 'Make the edges of the plates a little darker.', 'Color the ground and the sky in light colors.']}}},
        {'slug': 'sari-inek', 'en': 'yellow-cow', 'eser': True, 'metin': {
            'tr': {'ad': 'Sarı inek', 'h1': 'Sarı inek boyama sayfası (yeniden çizim)',
                   'kisa': 'Benekli bir inek neşeyle havaya sıçrıyor; arkada sivri dağlar, yuvarlak tepeler ve iri bitkiler.',
                   'bilgi': 'Franz Marc bu resmi 1911’de yaptı. Hayvanları gerçek renklerinde değil, duygularına göre boyardı. Ona göre sarı neşe ve sıcaklık, mavi sakinlikti. Bu sayfa o resimden esinlenip sade çizgilerle yeniden çizildi.',
                   'adimlar': ['İneği parlak sarıyla, beneklerini maviyle boya.', 'Dağlara ve tepelere mavi, mor ve kırmızı ver.', 'Bitkileri yeşil yap; renkler gerçek olmak zorunda değil.']},
            'en': {'ad': 'The yellow cow', 'h1': 'The yellow cow coloring page (redrawn)',
                   'kisa': 'A spotted cow leaps happily into the air; behind it are pointed mountains, round hills and big plants.',
                   'bilgi': 'Franz Marc painted this picture in 1911. He colored animals not in their real colors but by their feelings. For him yellow meant joy and warmth, and blue meant calm. This page was redrawn in simple lines, inspired by that painting.',
                   'adimlar': ['Color the cow bright yellow and its spots blue.', 'Give the mountains and hills blue, purple and red.', 'Make the plants green; the colors do not have to be real.']}}},
        {'slug': 'gece-kafe-terasi', 'en': 'cafe-terrace-at-night', 'eser': True, 'metin': {
            'tr': {'ad': 'Gece Kafe Terası', 'h1': 'Gece Kafe Terası boyama sayfası (Van Gogh)',
                   'kisa': 'Van Gogh’un 1888 tarihli tablosundan esinli yeniden çizim: dar taş sokakta sarı tentenin altında masalar, iki yanda evler ve koyu mavi gökte iri yıldızlar.',
                   'bilgi': 'Vincent van Gogh bu resmi 1888’de Fransa’nın Arles kentinde, gece sokakta oturarak yaptı. Siyah boya kullanmadan geceyi göstermek istedi: gökyüzü koyu mavi, fener ışığı sarı ve turuncu. Burada tablonun sade bir yeniden çizimi var.',
                   'adimlar': ['Tenteyi ve terası parlak sarı ile turuncuya boya.', 'Gökyüzüne koyu mavi, yıldızlara açık sarı ver.', 'Taş sokağı mavi, mor ve turuncu tonlarla boya.']},
            'en': {'ad': 'Café Terrace at Night', 'h1': 'Café Terrace at Night coloring page (Van Gogh)',
                   'kisa': 'A redrawing inspired by Van Gogh’s 1888 painting: tables under a yellow awning on a narrow cobbled street, houses on both sides and big stars in a deep blue sky.',
                   'bilgi': 'Vincent van Gogh made this painting in 1888 in Arles, France, sitting in the street at night. He wanted to show the night without using black paint: the sky is deep blue and the lamp light is yellow and orange. Here is a simple redrawing of the painting.',
                   'adimlar': ['Color the awning and the terrace bright yellow and orange.', 'Give the sky deep blue and the stars light yellow.', 'Color the cobbled street with blue, purple and orange shades.']}}},
        {'slug': 'kedi-ve-kus', 'en': 'cat-and-bird', 'eser': True, 'metin': {
            'tr': {'ad': 'Kedi ve Kuş', 'h1': 'Kedi ve Kuş boyama sayfası (Paul Klee)',
                   'kisa': 'Paul Klee’nin 1928 tarihli tablosundan esinli yeniden çizim: sayfayı dolduran iri bir kedi yüzü, kocaman gözler, kalp burun, uzun bıyıklar ve alnında küçük bir kuş.',
                   'bilgi': 'Paul Klee bu resmi 1928’de yaptı. Kedinin alnındaki kuş, kedinin aklından geçeni gösterir: kedi kuşu düşünüyor. Klee çocukların çizimlerini çok severdi; çizgileri sade, renkleri cesurdu. Burada tablonun sade bir yeniden çizimi var.',
                   'adimlar': ['Kedinin yüzünü turuncu ve pembe tonlarla boya.', 'Gözlere yeşil, burna kırmızı ver.', 'Kuşa ve arka plana istediğin cesur renkleri seç.']},
            'en': {'ad': 'Cat and Bird', 'h1': 'Cat and Bird coloring page (Paul Klee)',
                   'kisa': 'A redrawing inspired by Paul Klee’s 1928 painting: a huge cat face filling the page, with enormous eyes, a heart-shaped nose, long whiskers and a little bird on its forehead.',
                   'bilgi': 'Paul Klee made this painting in 1928. The bird on the cat’s forehead shows what is on the cat’s mind: the cat is thinking about the bird. Klee loved children’s drawings; his lines were simple and his colors bold. Here is a simple redrawing of the painting.',
                   'adimlar': ['Color the cat’s face with orange and pink shades.', 'Give the eyes green and the nose red.', 'Pick any bold colors you like for the bird and the background.']}}},
        {'slug': 'vincentin-sandalyesi', 'en': 'vincents-chair', 'eser': True, 'metin': {
            'tr': {'ad': 'Vincent’in Sandalyesi', 'h1': 'Vincent’in Sandalyesi boyama sayfası (Van Gogh)',
                   'kisa': 'Vincent van Gogh’un 1888 tarihli tablosundan esinli yeniden çizim: karo döşemede hasır oturaklı tahta bir sandalye, oturakta pipo; arkada filizlenmiş soğanlı kutu ve kapı.',
                   'bilgi': 'Van Gogh bu resmi 1888’de, Arles’daki sarı evinde yaptı. Kendi basit sandalyesini, pipo ve tütün kesesiyle birlikte boyadı; sandalye onun sade yaşamını anlatır. Sarı sandalye kırmızı karolar ve yeşil-mavi duvarla canlı bir zıtlık yapar. Burada tablonun sade bir yeniden çizimi var.',
                   'adimlar': ['Sandalyeyi ve hasır oturağı sarı ve turuncuyla boya.', 'Karoları kırmızı ve kahverengi tonlarla doldur.', 'Duvarı ve kapıyı yeşil ya da mavi yap.']},
            'en': {'ad': 'Vincent’s Chair', 'h1': 'Vincent’s Chair coloring page (Van Gogh)',
                   'kisa': 'A redrawing inspired by Vincent van Gogh’s 1888 painting: a wooden chair with a straw seat on a tiled floor, a pipe on the seat, and a box of sprouting onions and a door behind it.',
                   'bilgi': 'Van Gogh made this painting in 1888 in his yellow house in Arles. He painted his own simple chair with his pipe and tobacco pouch; the chair tells about his plain life. The yellow chair makes a lively contrast with the red tiles and the green-blue wall. Here is a simple redrawing of the painting.',
                   'adimlar': ['Color the chair and its straw seat with yellow and orange.', 'Fill the tiles with shades of red and brown.', 'Make the wall and the door green or blue.']}}},
        {'slug': 'senecio', 'en': 'senecio', 'eser': True, 'metin': {
            'tr': {'ad': 'Senecio', 'h1': 'Senecio boyama sayfası (Paul Klee)',
                   'kisa': 'Paul Klee’nin 1922 tarihli tablosundan esinli yeniden çizim: renkli yamalara bölünmüş yuvarlak bir yüz, kemer gibi bir kaş, içinde kare ve üçgen olan gözler ve küçük bir ağız.',
                   'bilgi': 'Paul Klee bu resmi 1922’de yaptı. Yüzü daire, kare ve üçgen gibi basit şekillerden kurdu ve içini sıcak turuncu, sarı ve kırmızı yamalara böldü. Resim hem bir yüz hem de renkli bir kareler oyunu gibidir. Burada tablonun sade bir yeniden çizimi var.',
                   'adimlar': ['Yüzdeki yamaları turuncu, sarı ve açık kırmızıyla boya.', 'Gözleri ve ağzı koyu kırmızı ya da kahverengi yap.', 'Arka plan karelerine farklı sıcak tonlar ver.']},
            'en': {'ad': 'Senecio', 'h1': 'Senecio coloring page (Paul Klee)',
                   'kisa': 'A redrawing inspired by Paul Klee’s 1922 painting: a round face divided into colored patches, an eyebrow like an arch, eyes with a square and a triangle inside and a tiny mouth.',
                   'bilgi': 'Paul Klee made this painting in 1922. He built the face from simple shapes like a circle, squares and triangles and split it into warm orange, yellow and red patches. The picture is both a face and a colorful game of squares. Here is a simple redrawing of the painting.',
                   'adimlar': ['Color the patches on the face with orange, yellow and light red.', 'Make the eyes and mouth dark red or brown.', 'Give the background squares different warm shades.']}}},
        {'slug': 'kendi-yorumun', 'en': 'your-own-version', 'metin': {
            'tr': {'ad': 'Kendi yorumunu çiz', 'h1': 'Ünlü tabloyu kendi yorumunla çiz: boş müze çerçevesi',
                   'kisa': 'Müze duvarında süslü boş bir çerçeve ve altında eser adı etiketi.',
                   'bilgi': 'Ressamlar da birbirinden öğrenir: Van Gogh, Japon baskılarını kendi tarzıyla yeniden boyamıştı. '
                            'Bir tabloyu kendi yorumunla çizmek, onu kopyalamak değil, ondan esinlenmektir. Aynı konuyu '
                            'kendi renklerinle, kendi şehrinle ya da kendi hayvanınla çizebilirsin.',
                   'adimlar': ['Sevdiğin bir tabloyu seç ve ona bir süre bak.', 'Çerçevenin içine aynı konuyu kendi istediğin gibi çiz.',
                               'Etikete eserin adını ve kendi adını yaz.']},
            'en': {'ad': 'Draw your own version', 'h1': 'Draw a famous painting your own way: empty museum frame',
                   'kisa': 'An ornate empty frame on a museum wall with a label for the title below.',
                   'bilgi': 'Artists learn from each other too: Van Gogh repainted Japanese prints in his own style. Drawing '
                            'a painting your own way is not copying; it is being inspired. You can draw the same subject with '
                            'your own colors, your own town or your own pet.',
                   'adimlar': ['Choose a painting you like and look at it for a while.',
                               'Draw the same subject inside the frame, any way you like.',
                               'Write the title and your own name on the label.']}}},
     ]},
    {'slug': 'kagit-sanati', 'en': 'paper-crafts', 'yas': '4–10', 'renk': '#DDEBD9', 'metin': {
        'tr': {'ad': 'Kâğıt sanatı', 'h1': 'Kâğıt sanatı kalıpları: maske, parmak kuklası, pop-up kart, origami',
               'aciklama': 'Kes, katla, yapıştır: aslan maskesi, parmak kuklaları, açılır kart, origami köpek, kolaj ve '
                           'kâğıt taç kalıpları. Ücretsiz A4 PDF.',
               'giris': 'Makas, yapıştırıcı ve bir parça kâğıtla oyuncak, maske ve kart yap. Kesik çizgiler kesilecek, '
                        'mavi kesik-noktalı çizgiler katlanacak yerleri gösterir; ne yapılacağını her kâğıdın üstündeki küçük resim anlatır.',
               'rehber': 'Kâğıt işleri el kaslarını ve sıralı düşünmeyi geliştirir. Küçük çocuklar için ucu yuvarlak çocuk '
                         'makası kullanın; göz delikleri ve küçük kesikleri bir büyük açsın. Kalıpları ince karton ya da kalın '
                         'kâğıda yazdırırsanız daha dayanıklı olur. Bitince kuklalarla küçük bir gösteri ya da maskelerle bir '
                         'oyun kurmak, işi tamamlanmış hissettirir.'},
        'en': {'ad': 'Paper crafts', 'h1': 'Paper craft templates: mask, finger puppets, pop-up card, origami',
               'aciklama': 'Cut, fold and glue: lion mask, finger puppets, pop-up card, origami dog, collage and paper crown '
                           'templates. Free A4 PDF.',
               'giris': 'Make toys, masks and cards with scissors, glue and paper. Dashed lines show where to cut and blue '
                        'dash-dot lines show where to fold; the small picture at the top of each page shows what to do.',
               'rehber': 'Paper crafts build hand muscles and step-by-step thinking. Use round-tipped child scissors for '
                         'young children and let an adult cut eye holes and small slits. Printing on thin card or heavy paper '
                         'makes the crafts last longer. Finishing with a small puppet show or a mask game makes the work feel complete.'}},
     'ogeler': [
        {'slug': 'aslan-maskesi', 'en': 'lion-mask', 'metin': {
            'tr': {'ad': 'Aslan maskesi', 'h1': 'Aslan maskesi kalıbı (boya, kes, tak)',
                   'kisa': 'Yeleli aslan yüzü: boya, kes, gözleri aç, yanlardan lastik geçir.',
                   'bilgi': 'Maskeler dünyanın her yerinde oyunlarda, tiyatroda ve şenliklerde kullanılır. Kâğıt maske '
                            'yapmak hem boyama hem kesme hem de rol yapma oyunudur. Kalın kâğıda yazdırırsan maske daha '
                            'dayanıklı olur; yanlardaki deliklere lastik ya da ip bağlanır.',
                   'adimlar': ['Yeleyi turuncu ve sarı, yüzü açık sarı boya.', 'Kesik çizgiden maskeyi kes; gözleri bir büyük açsın.',
                               'Yanlardaki deliklere lastik bağla ve maskeyi tak.']},
            'en': {'ad': 'Lion mask', 'h1': 'Lion mask template (color, cut, wear)',
                   'kisa': 'A lion face with a mane: color it, cut it out, open the eyes and add elastic.',
                   'bilgi': 'Masks are used all over the world in games, theater and festivals. Making a paper mask is '
                            'coloring, cutting and pretend play in one. Printing on heavy paper makes the mask stronger; '
                            'elastic or string goes through the holes on each side.',
                   'adimlar': ['Color the mane orange and yellow and the face light yellow.',
                               'Cut along the dashed line; an adult should cut out the eyes.',
                               'Tie elastic through the side holes and wear your mask.']}}},
        {'slug': 'parmak-kuklalari', 'en': 'finger-puppets', 'metin': {
            'tr': {'ad': 'Parmak kuklaları', 'h1': 'Parmak kuklası kalıpları: kedi, tavşan, ayı, kurbağa',
                   'kisa': 'Dört hayvan kuklası: kes, şeridi parmağına sar, yapıştır.',
                   'bilgi': 'Parmak kuklaları küçük ama çok işe yarar: çocuk onlarla hikâye anlatır, duygularını oyuna '
                            'döker ve konuşma becerisini geliştirir. Her kuklanın şeridi parmağa sarılır ve gri yapıştırma '
                            'payından birleştirilir.',
                   'adimlar': ['Hayvanları istediğin renklere boya.', 'Kesik çizgiden kes.',
                               'Şeridi parmağına sar, gri paydan yapıştır ve hikâyeni anlat.']},
            'en': {'ad': 'Finger puppets', 'h1': 'Finger puppet templates: cat, bunny, bear, frog',
                   'kisa': 'Four animal puppets: cut, wrap the strip around your finger and glue.',
                   'bilgi': 'Finger puppets are small but very useful: children tell stories with them, act out feelings and '
                            'practice speaking. Each puppet\'s strip is wrapped around a finger and glued at the gray tab.',
                   'adimlar': ['Color the animals in any colors you like.', 'Cut along the dashed lines.',
                               'Wrap the strip around your finger, glue the gray tab and tell your story.']}}},
        {'slug': 'pop-up-kart', 'en': 'pop-up-card', 'metin': {
            'tr': {'ad': 'Açılır (pop-up) kart', 'h1': 'Pop-up doğum günü kartı kalıbı',
                   'kisa': 'Açınca içinden pasta çıkan kart: iki kısa kesik, iki katlama.',
                   'bilgi': 'Açılır kartlarda kâğıt kesilip katlanarak bir basamak yapılır; kart açılınca basamak öne çıkar '
                            've üstüne yapıştırılan resim ayağa kalkar. Bu basit yöntem, kitaplardaki karmaşık pop-up '
                            'sayfaların da temelidir.',
                   'adimlar': ['Kartı ortadaki mavi çizgiden ikiye katla ve ortadaki iki kısa çizgiyi kes.',
                               'Aradaki parçayı içe doğru it ve basamak yap.', 'Pastayı ve balonları boyayıp kes, basamağa yapıştır.']},
            'en': {'ad': 'Pop-up card', 'h1': 'Pop-up birthday card template',
                   'kisa': 'A card with a cake that pops up when opened: two short cuts and two folds.',
                   'bilgi': 'In pop-up cards, paper is cut and folded to make a step; when the card opens, the step comes '
                            'forward and the picture glued on it stands up. This simple method is also the basis of the complex '
                            'pop-up pages in books.',
                   'adimlar': ['Fold the card along the middle blue line and cut the two short lines in the center.',
                               'Push the part between them inward to make a step.',
                               'Color and cut out the cake and balloons, then glue them onto the step.']}}},
        {'slug': 'origami-kopek', 'en': 'origami-dog', 'metin': {
            'tr': {'ad': 'Origami köpek', 'h1': 'Kolay origami köpek yüzü (resimli adımlar)',
                   'kisa': 'Kare bir kâğıttan altı adımda köpek yüzü.',
                   'bilgi': 'Origami, Japoncada "kâğıt katlama" demektir. Makas ve yapıştırıcı kullanmadan, yalnız katlayarak '
                            'şekil yapılır. Köpek yüzü en kolay origamilerdendir: bir üçgen ve iki kulak yeter. Kare kâğıdın '
                            'yoksa A4 kâğıdın köşesini üçgen gibi katlayıp fazlasını kes.',
                   'adimlar': ['Kare kâğıdı köşeden köşeye katlayıp üçgen yap.', 'İki köşeyi aşağı katlayıp kulak yap, alt ucu yukarı katla.',
                               'Göz ve burun çiz; köpeğin hazır.']},
            'en': {'ad': 'Origami dog', 'h1': 'Easy origami dog face (picture steps)',
                   'kisa': 'A dog face from one square of paper in six steps.',
                   'bilgi': 'Origami means "paper folding" in Japanese. Shapes are made only by folding, with no scissors or '
                            'glue. The dog face is one of the easiest models: one triangle and two ears are enough. If you have '
                            'no square paper, fold the corner of an A4 sheet into a triangle and cut off the rest.',
                   'adimlar': ['Fold the square corner to corner to make a triangle.',
                               'Fold two corners down for ears, then fold the bottom tip up.',
                               'Draw the eyes and nose; your dog is ready.']}}},
        {'slug': 'kolaj-sekiller', 'en': 'shape-collage', 'metin': {
            'tr': {'ad': 'Şekillerle kolaj', 'h1': 'Geometrik şekillerle kolaj kâğıdı (kes, yapıştır)',
                   'kisa': 'Renkli daire, kare, üçgen ve yarım daireleri kes; evi, ağacı ve güneşi kendin kur.',
                   'bilgi': 'Kolaj, farklı kâğıt parçalarını yapıştırarak resim yapmaktır. Henri Matisse gibi ünlü ressamlar '
                            'da renkli kâğıtları keserek büyük kolajlar yapmıştır. Şekillerle kolaj, çocuğa her resmin basit '
                            'şekillerden oluştuğunu gösterir. Bu kâğıt renkli yazdırılmalıdır.',
                   'adimlar': ['Kâğıdı renkli yazdır ve şekilleri kes.', 'Alttaki kesik çizgili yerlere uygun şekilleri yapıştır.',
                               'Kalan parçalarla kendi resmini ekle.']},
            'en': {'ad': 'Shape collage', 'h1': 'Geometric shape collage sheet (cut and glue)',
                   'kisa': 'Cut out colored circles, squares, triangles and half circles and build a house, tree and sun.',
                   'bilgi': 'Collage means making a picture by gluing pieces of paper. Famous artists such as Henri Matisse '
                            'also made large collages from cut colored paper. A shape collage shows children that every '
                            'picture is made of simple shapes. This sheet should be printed in color.',
                   'adimlar': ['Print the sheet in color and cut out the shapes.',
                               'Glue matching shapes onto the dashed outlines below.', 'Add your own picture with the leftover pieces.']}}},
        {'slug': 'kagit-tac', 'en': 'paper-crown', 'metin': {
            'tr': {'ad': 'Kâğıt taç', 'h1': 'Kâğıt taç kalıbı (yazdır, boya, kes)',
                   'kisa': 'İki parçalı zigzag taç: taşları boya, kes, uçlarından birleştir.',
                   'bilgi': 'Kâğıt taç, doğum günlerinde ve rol yapma oyunlarında çocukların en sevdiği şeylerden biridir. '
                            'Taç iki parçadan oluşur; gri yapıştırma payıyla birleştirilince çocuğun başına göre uzar. Kalın '
                            'kâğıda yazdırmak tacı daha sağlam yapar.',
                   'adimlar': ['Taşları parlak renklere, tacı sarıya boya.', 'İki parçayı kesik çizgiden kes.',
                               'Gri paydan birleştir, başına göre ayarla ve yapıştır.']},
            'en': {'ad': 'Paper crown', 'h1': 'Paper crown template (print, color, cut)',
                   'kisa': 'A two-part zigzag crown: color the jewels, cut it out and join the ends.',
                   'bilgi': 'A paper crown is a favorite for birthdays and pretend play. The crown has two parts; joined with '
                            'the gray glue tab, it becomes long enough for a child\'s head. Printing on heavy paper makes it sturdier.',
                   'adimlar': ['Color the jewels in bright colors and the crown yellow.', 'Cut out both parts along the dashed lines.',
                               'Join them at the gray tab, fit the crown to your head and glue.']}}},
        {'slug': 'kagit-firildak', 'en': 'paper-pinwheel', 'metin': {
            'tr': {'ad': 'Kâğıt fırıldak', 'h1': 'Kâğıt fırıldak kalıbı (yazdır, boya, kes, katla)',
                   'kisa': 'Kareyi boya, köşelerden kes, noktalı uçları ortaya katla ve çubuğa tuttur.',
                   'bilgi': 'Fırıldak, rüzgâr ya da üflemeyle dönen basit bir oyuncaktır. Dört kanadın uçları ortada birleşince her kanat havayı bir yana iter ve fırıldak döner. Rüzgâr gülleri de aynı fikirle çalışır. Kalın kâğıda yazdırmak fırıldağı daha sağlam yapar.',
                   'adimlar': ['Kareyi boya, sonra dış kesik çizgiden kes.', 'Köşelerden ortaya doğru kesik çizgileri kes; ortaya kadar kesme.', 'Kırmızı noktalı uçları ortadaki noktaya katla, bir büyüğün yardımıyla raptiyeyle çubuğa tuttur.']},
            'en': {'ad': 'Paper pinwheel', 'h1': 'Paper pinwheel template (print, color, cut, fold)',
                   'kisa': 'Color the square, cut in from the corners, fold the dotted tips to the middle and pin it to a stick.',
                   'bilgi': 'A pinwheel is a simple toy that spins in the wind or when you blow on it. When the tips of its four blades meet in the middle, each blade pushes the air to one side and the pinwheel turns. Windmills work with the same idea. Printing on heavy paper makes the pinwheel sturdier.',
                   'adimlar': ['Color the square, then cut along the outer dashed line.', 'Cut the dashed lines from the corners toward the middle; do not cut all the way.', 'Fold the red-dot tips to the center dot and, with a grown-up, pin it to a stick.']}}},
        {'slug': 'kagit-fener', 'en': 'paper-lantern', 'metin': {
            'tr': {'ad': 'Kâğıt fener', 'h1': 'Kâğıt fener kalıbı (yazdır, boya, kes, yapıştır)',
                   'kisa': 'Kenarları boya, ortadan katla, çizgileri kes, boru yapıp tutamağı yapıştır.',
                   'bilgi': 'Kâğıt fenerler pek çok ülkede şenliklerde ve bahçe süslemelerinde kullanılır. Bu basit fener tek kâğıttan yapılır: katlanıp kesilen şeritler açılınca dışa doğru kabarır ve fener yuvarlak bir şekil alır. Fenerin içine gerçek mum konmaz; süs olarak asılır.',
                   'adimlar': ['Üst ve alt şeritteki daireleri boya.', 'Kâğıdı mavi çizgiden uzunlamasına katla ve siyah çizgileri katlı kenardan kes.', 'Açıp boru yap, gri paydan yapıştır; tutamak şeridini üste tuttur.']},
            'en': {'ad': 'Paper lantern', 'h1': 'Paper lantern template (print, color, cut, glue)',
                   'kisa': 'Color the borders, fold in half, cut the lines, roll it into a tube and glue on the handle.',
                   'bilgi': 'Paper lanterns are used at festivals and to decorate gardens in many countries. This simple lantern is made from one sheet: the folded and cut strips bend outward when opened, giving the lantern a round shape. Never put a real candle inside; hang it as a decoration.',
                   'adimlar': ['Color the circles on the top and bottom borders.', 'Fold the page lengthwise on the blue line and cut the black lines from the folded edge.', 'Open it, roll it into a tube and glue at the gray tab; attach the handle strip on top.']}}},
        {'slug': 'kagit-bebek-zinciri', 'en': 'paper-doll-chain', 'metin': {
            'tr': {'ad': 'Kâğıt bebek zinciri', 'h1': 'Kâğıt bebek zinciri kalıbı (yazdır, katla, kes)',
                   'kisa': 'Şeridi akordeon gibi katla, yarım çocuk şeklini kes, açınca el ele tutuşan dört çocuk çıksın.',
                   'bilgi': 'Kâğıt bebek zinciri, katlanmış kâğıttan tek seferde birçok aynı şekil kesmenin eğlenceli bir yoludur. Şerit akordeon gibi ileri geri katlanır ve şekil katın üstüne çizilir. Elin ve ayağın katlı kenara değmesi önemlidir; kesilmeyen bu yerler sayesinde çocuklar birbirine bağlı kalır.',
                   'adimlar': ['Şeridi kesip mavi çizgilerden ileri geri, akordeon gibi katla.', 'Üstteki kesik çizgiyi bütün katlardan birlikte kes; katlı kenarları kesme.', 'Zinciri aç ve her çocuğa farklı yüz ve kıyafet çiz.']},
            'en': {'ad': 'Paper doll chain', 'h1': 'Paper doll chain template (print, fold, cut)',
                   'kisa': 'Fold the strip like an accordion, cut out the half-child shape and open it to get four children holding hands.',
                   'bilgi': 'A paper doll chain is a fun way to cut many identical shapes at once from folded paper. The strip is folded back and forth like an accordion, and the shape is drawn on top. The hand and foot must touch the folded edge; because these places are not cut, the children stay joined together.',
                   'adimlar': ['Cut out the strip and fold it back and forth on the blue lines, like an accordion.', 'Cut the dashed line on top through all the layers at once; do not cut the folded edges.', 'Open the chain and draw a different face and clothes on each child.']}}},
        {'slug': 'spiral-kagit-yilan', 'en': 'paper-spiral-snake', 'metin': {
            'tr': {'ad': 'Spiral kâğıt yılan', 'h1': 'Spiral kâğıt yılan kalıbı (yazdır, boya, kes, as)',
                   'kisa': 'Daireyi boya, spiral çizgi boyunca dıştan içe kes; ortadaki baştan asınca yılan yaylanarak açılır.',
                   'bilgi': 'Bir daireyi spiral çizgi boyunca kesince uzun, kıvrımlı bir şerit elde edilir; ortasından asılınca yay gibi aşağı sarkar. Sıcak hava yükselir, bu yüzden spiral yılan sıcak bir kaloriferin üstünde yavaşça döner. Yılanı asla ateşin ya da mumun yanına asma.',
                   'adimlar': ['Daireyi ve pulları istediğin renklerle boya.', 'Dış kesik çizgiden daireyi kes, sonra spiral çizgiyi dıştan içe doğru kes.', 'Başın arkasından bir ip geçir ve yılanı as; yanına ateş yaklaştırma.']},
            'en': {'ad': 'Paper spiral snake', 'h1': 'Paper spiral snake template (print, color, cut, hang)',
                   'kisa': 'Color the circle and cut along the spiral from the outside in; hang it from the head and the snake springs open.',
                   'bilgi': 'Cutting a circle along a spiral line makes a long, curly strip; when you hang it from the middle, it drops down like a spring. Warm air rises, so a spiral snake slowly turns above a warm radiator. Never hang the snake near a fire or a candle.',
                   'adimlar': ['Color the circle and the scales any way you like.', 'Cut out the circle on the outer dashed line, then cut the spiral line from the outside in.', 'Thread a string behind the head and hang the snake; keep it away from flames.']}}},
        {'slug': 'kagit-kar-tanesi', 'en': 'paper-snowflake', 'metin': {
            'tr': {'ad': 'Kâğıt kar tanesi', 'h1': 'Kâğıt kar tanesi kesme kalıbı',
                   'kisa': 'Kare kâğıdın katlanma adımları, kesik çizgili kesme kalıbı ve açılınca çıkan altı kollu kar tanesi.',
                   'bilgi': 'Gerçek kar tanelerinin altı kolu vardır, çünkü su donarken molekülleri altıgen biçimde dizilir. Kâğıttan kar tanesi yapmak için kare kâğıt önce üçgen, sonra küçük üçgen olacak şekilde katlanır, ardından üçe katlanarak ince bir dilim elde edilir. Dilimin kenarlarından küçük şekiller kesilir; kâğıt açılınca kesikler altı kez tekrar eder. Her kesim farklı bir kar tanesi verir.',
                   'adimlar': ['Üstteki adımları izleyerek kare kâğıdı katla.', 'Kalıptaki dilimi katlı kâğıdının üstüne koy ve kesik çizgilerden bir büyüğünle birlikte kes.', 'Kâğıdı yavaşça aç; istersen camına yapıştır ya da iple as.']},
            'en': {'ad': 'Paper snowflake', 'h1': 'Paper snowflake cutting template',
                   'kisa': 'Folding steps for a square sheet, a cutting template with dashed lines and the six-armed snowflake you get when you open it.',
                   'bilgi': 'Real snowflakes have six arms because water molecules line up in a hexagon shape when they freeze. To make a paper snowflake, fold a square sheet into a triangle, then a smaller triangle, then into thirds to get a thin wedge. Cut small shapes from the edges of the wedge; when you open the paper, the cuts repeat six times. Every set of cuts gives a different snowflake.',
                   'adimlar': ['Fold the square sheet following the steps at the top.', 'Place the wedge template on your folded paper and cut along the dashed lines with a grown-up.', 'Open the paper slowly; stick it on a window or hang it on a string.']}}},
        {'slug': 'katla-kes-kelebek', 'en': 'fold-and-cut-butterfly', 'metin': {
            'tr': {'ad': 'Katla-kes kelebek', 'h1': 'Katla-kes kelebek kalıbı',
                   'kisa': 'Ortadan katlanacak kâğıtta katlı kenara yapışık yarım kelebek kalıbı ve altta açılmış, boyanacak kelebek.',
                   'bilgi': 'Kâğıt ortadan katlanıp yarım bir şekil kesilince, açıldığında iki yarısı tıpatıp aynı olur. Buna simetri denir. Kelebeklerin kanatları da simetriktir: sol kanattaki her lekenin sağ kanatta bir eşi vardır. Bu kalıpta katlı kenar kelebeğin gövdesi olur; bu yüzden kesim katlı kenara değmeli, yoksa iki kanat ayrılır.',
                   'adimlar': ['Kâğıdı mavi kesik çizgiden ikiye katla.', 'Siyah kesik çizgiden bir büyüğünle birlikte kes; katlı kenarı kesme.', 'Kelebeği aç ve iki kanadı aynı desenle boya.']},
            'en': {'ad': 'Fold-and-cut butterfly', 'h1': 'Fold-and-cut butterfly template',
                   'kisa': 'A half butterfly attached to the fold of a sheet folded in two, and an opened butterfly to color below.',
                   'bilgi': 'When you fold paper in half and cut out half a shape, the two halves match exactly when you open it. This is called symmetry. Butterfly wings are symmetrical too: every spot on the left wing has a twin on the right wing. In this template the folded edge becomes the butterfly’s body, so the cut must touch the fold, or the two wings will come apart.',
                   'adimlar': ['Fold the paper in half along the blue dashed line.', 'Cut along the black dashed line with a grown-up; don’t cut the folded edge.', 'Open the butterfly and color both wings with the same pattern.']}}},
        {'slug': 'akordeon-tirtil', 'en': 'accordion-caterpillar', 'metin': {
            'tr': {'ad': 'Akordeon tırtıl', 'h1': 'Kâğıttan akordeon tırtıl yapımı',
                   'kisa': 'İki uzun şerit sırayla birbirinin üstüne katlanır, yay gibi bir gövde olur; uca kesilen yüz ve antenler yapıştırılır.',
                   'bilgi': 'Bu katlama yöntemine “cadı merdiveni” ya da akordeon katlama denir. İki şerit birbirinin üstüne katlandıkça kâğıt yaylanır ve çekince uzayıp bırakınca kısalır. Kâğıt kesme, katlama ve yapıştırma; parmak kaslarını ve sabrı geliştirir. Makas kullanırken bir büyüğün yanında olması iyi olur.',
                   'adimlar': ['Şeritleri ve yüzü boya, sonra kesik çizgilerden kes.', 'İki şeridin uçlarını L şeklinde yapıştır, sonra sırayla birini öbürünün üstüne katla.', 'Şeritler bitince ucu yapıştır, başı ve antenleri ekle.']},
            'en': {'ad': 'Accordion caterpillar', 'h1': 'Paper accordion caterpillar craft',
                   'kisa': 'Two long strips are folded over each other in turn to make a springy body; the cut-out face and antennae are glued on the end.',
                   'bilgi': 'This way of folding is called a “witch’s ladder” or accordion fold. As the two strips are folded over each other, the paper becomes springy: it stretches when you pull it and shrinks when you let go. Cutting, folding and gluing paper strengthens finger muscles and builds patience. It’s a good idea to have a grown-up nearby when using scissors.',
                   'adimlar': ['Color the strips and the face, then cut along the dashed lines.', 'Glue the ends of the two strips in an L shape, then fold one over the other in turn.', 'When the strips run out, glue the end and add the head and antennae.']}}},
        {'slug': 'origami-tilki', 'en': 'origami-fox', 'metin': {
            'tr': {'ad': 'Origami tilki', 'h1': 'Origami tilki yüzü yapımı (adım adım)',
                   'kisa': 'Kare kâğıttan altı adımda tilki yüzü: üçgene katla, köşeleri yukarı kaldırıp kulak yap, ters çevir ve yüzü çiz.',
                   'bilgi': 'Origami, kâğıdı kesmeden ve yapıştırmadan yalnızca katlayarak şekil yapma sanatıdır; adı Japonca “katlamak” ve “kâğıt” sözcüklerinden gelir. Hayvan yüzleri en kolay origami modellerindendir. Katlarken kenarları tam üst üste getirip parmakla bastırmak, keskin ve düzgün çizgiler verir.',
                   'adimlar': ['Kare kâğıdı köşegenden katla, üçgen olsun; ucu aşağı baksın.', 'Üçgeni ortadan katlayıp aç, sonra iki yan köşeyi yukarı katla: kulaklar çıkar.', 'Ters çevir, gözleri ve burnu çiz, ağzın çevresini beyaz bırak.']},
            'en': {'ad': 'Origami fox', 'h1': 'Origami fox face (step by step)',
                   'kisa': 'A fox face from a square of paper in six steps: fold a triangle, lift the corners up to make ears, turn it over and draw the face.',
                   'bilgi': 'Origami is the art of making shapes only by folding paper, without cutting or gluing; its name comes from the Japanese words for “fold” and “paper”. Animal faces are among the easiest origami models. Lining the edges up exactly and pressing with your finger gives sharp, neat folds.',
                   'adimlar': ['Fold the square along the diagonal to make a triangle, with the point facing down.', 'Fold the triangle in half and open it, then fold the two side corners up: here are the ears.', 'Turn it over, draw the eyes and nose, and leave the area around the mouth white.']}}},
        {'slug': 'kagit-ucak', 'en': 'paper-airplane', 'metin': {
            'tr': {'ad': 'Kâğıt uçak', 'h1': 'Kâğıt uçak katlama: resimli adımlar',
                   'kisa': 'Dikdörtgen bir kâğıttan altı adımda kâğıt uçak; altta süsleyip boyayacağın büyük bir uçak çizimi.',
                   'bilgi': 'Kâğıt uçak katlamak hem bir kâğıt sanatı hem de küçük bir bilim deneyidir. Uçak ileri atılınca kanatların altından ve üstünden geçen hava onu bir süre havada tutar. Kanatlar iki yanda eşit olursa uçak dümdüz gider; biraz eğri olursa döner. Katlamadan önce kâğıdı boyarsan uçağın renkli olur.',
                   'adimlar': ['Kâğıdı uzun kenarından ortadan katla ve aç; üst iki köşeyi orta çizgiye indir.', 'Eğik kenarları yine ortaya katla, sonra kâğıdı ortadan ikiye kapat.', 'İki yandaki kanatları aşağı indir, uçağı hafifçe ileri at.']},
            'en': {'ad': 'Paper airplane', 'h1': 'Paper airplane folding: picture steps',
                   'kisa': 'A paper airplane from a rectangle of paper in six steps, with a big airplane drawing below to decorate and color.',
                   'bilgi': 'Folding a paper airplane is paper art and a little science experiment at the same time. When you throw the plane forward, the air moving under and over the wings keeps it up for a while. If both wings are the same, the plane flies straight; if they are a bit uneven, it turns. Color the paper before folding and your plane will be colorful.',
                   'adimlar': ['Fold the paper in half along its long side and open it; bring the top two corners to the middle line.', 'Fold the slanted edges to the middle again, then close the paper in half.', 'Fold both wings down and throw the plane gently forward.']}}},
        {'slug': 'kup-kalibi', 'en': 'cube-net', 'metin': {
            'tr': {'ad': 'Küp kalıbı', 'h1': 'Küp kalıbı: boya, kes, katla',
                   'kisa': 'Altı kareden oluşan haç biçimli küp açınımı; her yüzde güneş, balık, çiçek, yıldız, gülen yüz ve ağaç; kenarlarda yapıştırma dilleri.',
                   'bilgi': 'Bir küpün altı yüzü vardır ve hepsi eşit karelerdir. Küpü kesip açarsak düz bir kalıp çıkar; buna açınım denir. Bu kalıbı boyayıp keserek, katlama çizgilerinden katlayıp dilleri yapıştırarak kendi küpünü yaparsın. Küp zar, hediye kutusu ya da süs olarak kullanılabilir.',
                   'adimlar': ['Önce her yüzdeki resmi boya.', 'Dış kesik çizgiden kes; mavi çizgilerden içe doğru katla.', 'Yapıştırma dillerine yapıştırıcı sür ve küpü kapat.']},
            'en': {'ad': 'Cube net', 'h1': 'Cube net: color, cut and fold',
                   'kisa': 'A cross-shaped cube net of six squares with a sun, a fish, a flower, a star, a smiling face and a tree, plus glue tabs on the edges.',
                   'bilgi': 'A cube has six faces, and they are all equal squares. If we cut a cube open and lay it flat, we get a pattern called a net. Color this net, cut it out, fold it along the fold lines and glue the tabs to make your own cube. You can use it as a die, a gift box or a decoration.',
                   'adimlar': ['Color the picture on each face first.', 'Cut along the dashed outer line; fold inward along the blue lines.', 'Put glue on the tabs and close the cube.']}}},
        {'slug': 'origami-kurbaga', 'en': 'origami-jumping-frog', 'metin': {
            'tr': {'ad': 'Zıplayan origami kurbağa', 'h1': 'Zıplayan origami kurbağa: adım adım katlama',
                   'kisa': 'Dikdörtgen kâğıttan altı adımda zıplayan kurbağa; arkasına bastırınca sıçrar.',
                   'bilgi': 'Origami, kâğıdı kesmeden ve yapıştırmadan yalnızca katlayarak şekil yapma sanatıdır ve Japonya’da yüzyıllardır sevilir. Zıplayan kurbağa en eğlenceli origami oyuncaklarından biridir: alttaki z biçimli katlama küçük bir yay gibi çalışır. Kalın kâğıt ya da eski bir kartvizit daha iyi zıplar.',
                   'adimlar': ['Kâğıdın üst karesini çapraz katlayıp aç, sonra üçgen olacak biçimde içe bastır.', 'Üçgenin uçlarını yukarı katla, kenarları ortaya getir, alt kısmı z gibi katla.', 'Kurbağayı ters çevir, gözlerini çiz ve arkasına bastırıp zıplat; aşağıdaki kurbağayı da boya.']},
            'en': {'ad': 'Origami jumping frog', 'h1': 'Origami jumping frog: step-by-step folding',
                   'kisa': 'A jumping frog folded from a rectangle of paper in six steps; press its back and it leaps.',
                   'bilgi': 'Origami is the art of making shapes only by folding paper, without cutting or gluing, and it has been loved in Japan for centuries. The jumping frog is one of the most fun origami toys: the z-shaped fold at the bottom works like a little spring. Thick paper or an old business card jumps best.',
                   'adimlar': ['Fold the top square of the paper diagonally both ways and open it, then push it in to make a triangle.', 'Fold the points of the triangle up, bring the sides to the middle and fold the bottom like a z.', 'Turn the frog over, draw its eyes and press its back to make it jump; color the frog below too.']}}},
        {'slug': 'kese-kagidi-kukla', 'en': 'paper-bag-puppet', 'metin': {
            'tr': {'ad': 'Kese kâğıdı kukla (ayı)', 'h1': 'Kese kâğıdından ayı kukla kalıbı',
                   'kisa': 'Boyayıp kesilecek ayı başı, karın ve kollar; kese kâğıdına yapıştırınca konuşan kukla olur.',
                   'bilgi': 'Kese kâğıdı kukla, okullarda ve evlerde en kolay yapılan kuklalardan biridir. Kesenin katlı tabanı kuklanın ağzı olur: elini keseye sokup parmaklarını oynattığında ayı konuşuyormuş gibi görünür. Kuklayla hikâye anlatmak çocuğun konuşmasını ve hayal gücünü geliştirir.',
                   'adimlar': ['Ayının başını, karnını ve kollarını boya.', 'Parçaları kesik çizgilerden kes.', 'Başı kesenin katlı tabanına, karnı ve kolları gövdeye yapıştır; elini sokup ayıyı konuştur.']},
            'en': {'ad': 'Paper bag puppet (bear)', 'h1': 'Paper bag bear puppet template',
                   'kisa': 'A bear head, tummy and arms to color and cut; glue them on a paper bag to make a talking puppet.',
                   'bilgi': 'A paper bag puppet is one of the easiest puppets to make at school or at home. The folded bottom of the bag becomes the mouth: when you put your hand inside and move your fingers, the bear looks like it is talking. Telling stories with a puppet helps children build speaking skills and imagination.',
                   'adimlar': ['Color the bear’s head, tummy and arms.', 'Cut out the pieces along the dashed lines.', 'Glue the head on the folded bottom of the bag and the tummy and arms on the body; put your hand in and make the bear talk.']}}},
        {'slug': 'kagit-dokuma', 'en': 'paper-weaving', 'metin': {
            'tr': {'ad': 'Kâğıt dokuma', 'h1': 'Kâğıt dokuma kalıbı',
                   'kisa': 'Kesikleri olan bir dokuma tezgâhı ve altı desenli şerit: kes, şeritleri bir alttan bir üstten geçir.',
                   'bilgi': 'Kâğıt dokuma, gerçek dokumacılığın en kolay hâlidir: yan yana kesikleri olan bir kâğıt tezgâh olur, şeritler de iplik gibi araya geçirilir. Bir alttan bir üstten geçen şeritler dama gibi bir desen oluşturur. Bu oyun hem el becerisini hem de sıra takip etmeyi geliştirir.',
                   'adimlar': ['Tezgâhı ve şeritleri boya; şeritlerde farklı renkler kullan.', 'Tezgâhtaki kesik çizgileri kes, kenarları kesme; şeritleri de çizgilerinden kes.', 'Şeritleri sırayla bir alttan bir üstten geçir; sonraki şeridi ters sırayla başlat, uçları yapıştır.']},
            'en': {'ad': 'Paper weaving', 'h1': 'Paper weaving template',
                   'kisa': 'A weaving mat with slits and six patterned strips: cut them out and weave the strips over and under.',
                   'bilgi': 'Paper weaving is the easiest form of real weaving: a sheet with slits side by side becomes the loom, and paper strips go through like threads. Strips that go over and under make a checkerboard pattern. This activity builds hand skills and practice in following a sequence.',
                   'adimlar': ['Color the mat and the strips; use different colors for the strips.', 'Cut the dashed lines on the mat without cutting the edges, and cut out the strips along their lines.', 'Weave each strip over and under; start the next strip the opposite way and glue the ends.']}}},
        {'slug': 'origami-bardak', 'en': 'origami-cup', 'metin': {
            'tr': {'ad': 'Origami bardak', 'h1': 'Origami bardak katlama şeması',
                   'kisa': 'Kare kâğıttan altı adımda su tutan bir bardak; altta süslenecek bir bardak resmi.',
                   'bilgi': 'Origami bardak, Japon kâğıt katlama sanatının en eski ve en kolay modellerinden biridir. Hiç kesmeden ve yapıştırmadan katlanır; kalın bir kâğıtla yapılırsa bir süre su bile tutar. Katlarken köşeleri tam karşı kenara getirmek bardağı düzgün yapar.',
                   'adimlar': ['Kare kâğıdı çapraz katlayıp üçgen yap, uzun kenar üstte olsun.', 'Sağ köşeyi sol kenara, sol köşeyi sağ kenara katla.', 'Üstteki iki kanadı öne ve arkaya indir, bardağın ağzını aç; alttaki bardağı da boya.']},
            'en': {'ad': 'Origami cup', 'h1': 'Origami cup folding diagram',
                   'kisa': 'A cup that holds water, folded from a square sheet in six steps, plus a cup picture to decorate.',
                   'bilgi': 'The origami cup is one of the oldest and easiest models in the Japanese art of paper folding. It is folded without any cutting or glue, and if you use thick paper it can even hold water for a while. Bringing each corner exactly to the opposite edge makes a neat cup.',
                   'adimlar': ['Fold the square sheet diagonally into a triangle with the long side on top.', 'Fold the right corner to the left edge and the left corner to the right edge.', 'Fold the two top flaps down to the front and back, open the cup, and color the cup below.']}}},
        {'slug': 'origami-tekne', 'en': 'origami-paper-boat', 'metin': {
            'tr': {'ad': 'Origami tekne', 'h1': 'Origami tekne (kâğıttan gemi) yapımı sayfası',
                   'kisa': 'Dikdörtgen kâğıttan altı adımda katlanan kâğıt tekne; altta suda yüzen büyük tekne çizimi.',
                   'bilgi': 'Kâğıttan tekne dünyanın her yerinde çocukların bildiği en eski katlama oyunlarından biridir. Dikdörtgen bir kâğıt şapka biçimine, sonra kareye ve en sonunda tekneye dönüşür. Mumlu ya da boyalı kâğıt suda daha uzun süre yüzer.',
                   'adimlar': ['Kâğıdı ikiye katla, üst köşeleri ortaya indir ve alt kenarları yukarı kıvır.', 'Şapkayı açıp kare yap, alt köşeleri kaldır ve yeniden kare yap.', 'İki üst ucu yanlara çekip tekneyi aç; alttaki tekneyi de boya.']},
            'en': {'ad': 'Origami paper boat', 'h1': 'Origami paper boat instructions page',
                   'kisa': 'A paper boat folded from a rectangle in six steps, with a big boat floating on water at the bottom.',
                   'bilgi': 'The paper boat is one of the oldest folding games, known to children all over the world. A rectangle of paper turns into a hat, then a square and finally a boat. Waxed or crayon-colored paper floats longer on water.',
                   'adimlar': ['Fold the paper in half, fold the top corners to the middle and fold the bottom edges up.', 'Open the hat into a square, fold the bottom corners up and make a square again.', 'Pull the two top tips apart to open the boat, then color the boat at the bottom.']}}},
        {'slug': 'rulo-baykus', 'en': 'paper-roll-owl', 'metin': {
            'tr': {'ad': 'Rulo baykuş', 'h1': 'Kâğıt rulodan baykuş kalıbı',
                   'kisa': 'Ruloya sarılacak tüylü gövde şeridi, ayrı kesilecek gözler, gaga, kanatlar ve kulaklar; köşede bitmiş baykuş.',
                   'bilgi': 'Boş kâğıt havlu ruloları atmak yerine oyuncağa dönüştürmek, geri dönüşümün eğlenceli bir yoludur. Gövde şeridi ruloya sarılır, gözler ve kanatlar yapıştırılır. Birkaç baykuş yapıp onlara farklı renkler vererek bir baykuş ailesi kurabilirsin.',
                   'adimlar': ['Gövde şeridini, gözleri, gagayı, kanatları ve kulakları boya.', 'Kesik çizgilerden kes; büyüklerden yardım iste.', 'Şeridi ruloya sarıp yapıştır, sonra gözleri, gagayı, kanatları ve kulakları ekle.']},
            'en': {'ad': 'Paper roll owl', 'h1': 'Paper roll owl template',
                   'kisa': 'A feathered body strip to wrap around a roll, plus eyes, beak, wings and ears to cut out; a finished owl in the corner.',
                   'bilgi': 'Turning empty paper towel rolls into toys instead of throwing them away is a fun way to recycle. The body strip wraps around the roll, and the eyes and wings are glued on. Make a few owls in different colors to build an owl family.',
                   'adimlar': ['Color the body strip, eyes, beak, wings and ears.', 'Cut along the dashed lines; ask a grown-up for help.', 'Wrap and glue the strip around the roll, then add the eyes, beak, wings and ears.']}}},
        {'slug': 'kagit-yelpaze', 'en': 'paper-fan', 'metin': {
            'tr': {'ad': 'Kâğıt yelpaze', 'h1': 'Kâğıt yelpaze yapımı etkinlik sayfası',
                   'kisa': 'Desenli uzun şerit, mavi katlama çizgileri, adımları gösteren küçük resimler ve açılmış bir yelpaze.',
                   'bilgi': 'Yelpaze katlamak akordeon katlamanın en kolay örneğidir: kâğıt bir öne bir arkaya katlanır. Yelpazeler yüzyıllardır serinlemek ve süslenmek için kullanılır; Çin, Japonya ve İspanya’da çok sevilir. Katladıkça desenler yan yana dizilip yeni bir görüntü oluşturur.',
                   'adimlar': ['Şeridin desenlerini istediğin renklerle boya, sonra kesik çizgiden kes.', 'Mavi çizgilerden bir öne bir arkaya katla; her katı sıkıca bastır.', 'Alt ucu sıkıştırıp bant ya da ataçla tuttur, üstünü yelpaze gibi aç.']},
            'en': {'ad': 'Paper fan', 'h1': 'Paper fan craft activity page',
                   'kisa': 'A long patterned strip, blue fold lines, small pictures that show the steps and an open fan.',
                   'bilgi': 'Folding a fan is the easiest kind of accordion fold: the paper is folded forward and back again and again. People have used fans for centuries to keep cool and to look fancy; they are loved in China, Japan and Spain. As you fold, the patterns line up side by side and make a new picture.',
                   'adimlar': ['Color the patterns on the strip any way you like, then cut along the dashed line.', 'Fold forward and back along the blue lines; press each fold firmly.', 'Pinch the bottom and hold it with tape or a paper clip, then open the top like a fan.']}}},
        {'slug': 'kagit-halka-zincir', 'en': 'paper-ring-chain', 'metin': {
            'tr': {'ad': 'Kâğıt halka zincir', 'h1': 'Kâğıt halka zincir yapımı etkinlik sayfası',
                   'kisa': 'Farklı desenli on iki şerit, halkaların nasıl takıldığını gösteren küçük resim ve renkli bir zincir.',
                   'bilgi': 'Kâğıt halka zincir, şeritleri halka yapıp birbirinin içinden geçirerek yapılan kolay bir süstür. Odaları, sınıfları ve doğum günü partilerini süslemek için kullanılır. Halka sayısını sayarak zinciri bir takvim gibi de kullanabilirsin.',
                   'adimlar': ['Şeritlerin desenlerini farklı renklerle boya, kesik çizgilerden kes.', 'İlk şeridi halka yapıp uçlarını yapıştır ya da bantla.', 'Sonraki şeridi halkanın içinden geçirip kapat; böyle devam et.']},
            'en': {'ad': 'Paper ring chain', 'h1': 'Paper ring chain craft activity page',
                   'kisa': 'Twelve strips with different patterns, a small picture showing how the rings link and a colorful chain.',
                   'bilgi': 'A paper ring chain is an easy decoration made by looping strips into rings and linking them through each other. It is used to decorate rooms, classrooms and birthday parties. You can also count the rings and use the chain like a calendar.',
                   'adimlar': ['Color the patterns on the strips with different colors and cut along the dashed lines.', 'Make the first strip into a ring and glue or tape the ends.', 'Pass the next strip through the ring and close it; keep going.']}}},
        {'slug': 'kagit-helikopter', 'en': 'paper-helicopter', 'metin': {
            'tr': {'ad': 'Kâğıt helikopter', 'h1': 'Kâğıt helikopter kalıbı',
                   'kisa': 'Kesik ve katlama çizgileri olan uzun bir şerit, yanda katlanmış helikopter örneği ve altta tutturmak için bir ataş.',
                   'bilgi': 'Kâğıt helikopter, yüksekten bırakılınca kanatları rüzgârı yakalayıp döne döne yere iner. Ağırlık için altına bir ataş takılır. Kanatları biraz kısaltıp uzatarak dönüşün nasıl değiştiğini deneyebilirsin.',
                   'adimlar': ['Şeridi boya, sonra kesik çizgilerden bir yetişkinle kes.', 'Üstteki iki kanadı birini öne, birini arkaya katla; yanları içe katla.', 'Altını yukarı katlayıp ataşla tuttur ve yüksekten bırak.']},
            'en': {'ad': 'Paper helicopter', 'h1': 'Paper helicopter template',
                   'kisa': 'A long strip with cut and fold lines, a folded helicopter example on the side and a paper clip at the bottom to hold it.',
                   'bilgi': 'When you drop a paper helicopter from up high, its wings catch the air and it spins down to the ground. A paper clip at the bottom adds weight. Try making the wings a little shorter or longer to see how the spin changes.',
                   'adimlar': ['Color the strip, then cut along the dashed lines with an adult.', 'Fold one top wing forward and the other back; fold the sides in.', 'Fold the bottom up, hold it with a paper clip and drop it from up high.']}}},
        {'slug': 'taumatrop', 'en': 'thaumatrope', 'metin': {
            'tr': {'ad': 'Dönen resim diski (taumatrop)', 'h1': 'Taumatrop kalıbı: dönen resim diski',
                   'kisa': 'Biri balıklı, biri boş fanuslu iki daire, iplerin geçeceği delikler, nasıl döndürüleceğini gösteren şema ve fanusta balık sonucu.',
                   'bilgi': 'Taumatrop, 1800’lerde yapılan eski bir oyuncaktır. Disk hızla dönünce gözümüz iki yüzü ayrı ayrı göremez ve resimleri birleştirir. Çizgi filmler de aynı göz yanılmasıyla çalışır.',
                   'adimlar': ['İki daireyi boya ve bir yetişkinle kesik çizgilerden kes.', 'Daireleri sırt sırta yapıştır; birinin resmi ters dursun.', 'İki yandaki deliklere ip bağla, ipleri çevirip çek ve balığı fanusta gör.']},
            'en': {'ad': 'Spinning picture disc (thaumatrope)', 'h1': 'Thaumatrope template: spinning picture disc',
                   'kisa': 'Two circles, one with a fish and one with an empty fishbowl, holes for the strings, a diagram of how to spin it and the result: a fish in the bowl.',
                   'bilgi': 'The thaumatrope is an old toy from the 1800s. When the disc spins fast, our eyes cannot see the two sides separately, so they join the pictures together. Cartoons work with the same trick of the eye.',
                   'adimlar': ['Color both circles and cut them out along the dashed lines with an adult.', 'Glue the circles back to back; turn one picture upside down.', 'Tie strings to the side holes, twist them, pull and see the fish in the bowl.']}}},
        {'slug': 'kose-ayraci', 'en': 'corner-bookmark', 'metin': {
            'tr': {'ad': 'Canavar köşe ayracı', 'h1': 'Köşe kitap ayracı kalıbı: canavar',
                   'kisa': 'Gözleri, dişleri ve boynuzları hazır bir kare kalıp, katlama çizgileri ve dört adım. Bitince kitabın sayfa köşesine takılan bir canavar olur.',
                   'bilgi': 'Köşe ayracı tek kare kâğıttan katlanır, yapıştırıcı gerekmez. Üçgen cep sayfanın köşesine geçer ve kaldığın yeri tutar. Kâğıdın bir yüzü boyalı olursa ayraç daha güzel görünür.',
                   'adimlar': ['Canavarı boya ve kareyi kesik çizgiden kes.', 'Kareyi çapraz katlayıp üçgen yap; üst katı aşağı indir.', 'Yan köşeleri arkadan cebe sok ve ayracı sayfanın köşesine tak.']},
            'en': {'ad': 'Monster corner bookmark', 'h1': 'Corner bookmark template: monster',
                   'kisa': 'A square template with eyes, teeth and horns ready, fold lines and four steps. When it is done, it becomes a monster that sits on the corner of a book page.',
                   'bilgi': 'A corner bookmark is folded from one square of paper, with no glue. The triangle pocket slips over the corner of the page and keeps your place. If one side of the paper is colored, the bookmark looks even nicer.',
                   'adimlar': ['Color the monster and cut the square out along the dashed line.', 'Fold the square corner to corner into a triangle and bring the top layer down.', 'Tuck the side corners into the pocket from behind and slip the bookmark onto a page corner.']}}},
        {'slug': 'origami-lale', 'en': 'origami-tulip', 'metin': {
            'tr': {'ad': 'Origami lale', 'h1': 'Origami lale: adım adım katlama',
                   'kisa': 'Altı resimli adım: pembe kareden lale çiçeği, yeşil kareden yapraklı sap. Son kutuda bitmiş lale.',
                   'bilgi': 'Origami Japonca “kâğıt katlama” demektir. Bu lale iki kare kâğıttan yapılır ve makas gerekmez. Birkaç lale yapıp bir bardağa koyarsan kâğıttan bir buket olur.',
                   'adimlar': ['Pembe kareyi çapraz katla, sonra iki köşeyi yukarı kaldırıp çiçeği yap.', 'Yeşil kareyi uçurtma gibi katla, ikiye katlayıp yaprağı biraz aç.', 'Çiçeği sapın ucuna yapıştır.']},
            'en': {'ad': 'Origami tulip', 'h1': 'Origami tulip: step-by-step folding',
                   'kisa': 'Six picture steps: a tulip flower from a pink square and a stem with a leaf from a green square. The finished tulip is in the last box.',
                   'bilgi': 'Origami is Japanese for “folding paper”. This tulip is made from two paper squares and needs no scissors. Make a few tulips, put them in a cup and you have a paper bouquet.',
                   'adimlar': ['Fold the pink square corner to corner, then lift two corners up to make the flower.', 'Fold the green square like a kite, fold it in half and open the leaf a little.', 'Glue the flower to the top of the stem.']}}},
        {'slug': 'origami-balina', 'en': 'origami-whale', 'metin': {
            'tr': {'ad': 'Origami balina', 'h1': 'Origami balina yapımı: adım adım kalıp',
                   'kisa': 'Altı resimli adımda bir kare kâğıttan balina: çapraz katla, uçurtma yap, ucu geri katla, ikiye katla, kuyruğu kıvır.',
                   'bilgi': 'Balina, kolay origami modellerinden biridir; uçurtma katlamasıyla başlar. Altı adımı sırayla izle. Bitince göz çiz ve başının üstüne küçük bir su fışkırması ekle.',
                   'adimlar': ['Kare kâğıdı çapraz katlayıp aç; iki kenarı orta çizgiye katla.', 'Sivri ucu geri katla, sonra modeli ikiye katla.', 'Kuyruk ucunu yukarı kıvır; göz ve su fışkırması çiz.']},
            'en': {'ad': 'Origami whale', 'h1': 'How to make an origami whale: step-by-step template',
                   'kisa': 'A whale from one square of paper in six picture steps: fold diagonally, make a kite, fold the tip back, fold in half, bend up the tail.',
                   'bilgi': 'The whale is one of the easy origami models; it starts with a kite fold. Follow the six steps in order. When you finish, draw an eye and add a little water spout above its head.',
                   'adimlar': ['Fold the square diagonally and open it; fold two edges to the middle line.', 'Fold the pointed tip back, then fold the model in half.', 'Bend the tail tip up; draw an eye and a water spout.']}}},
        {'slug': 'sallanan-kagit-kus', 'en': 'rocking-paper-bird', 'metin': {
            'tr': {'ad': 'Sallanan kâğıt kuş', 'h1': 'Sallanan kâğıt kuş kalıbı: kes, katla, yapıştır',
                   'kisa': 'Daire kalıbı, kanat kalıbı, bitmiş kuş örneği ve üç küçük adım: daireyi kes, ikiye katla, kanadı yapıştır.',
                   'bilgi': 'Daireyi ortadan katlayınca yarım daire yere oturur ve kolayca sallanır. Kuşun başı ve kuyruğu iki yüzde aynı yere gelir. Kalın kâğıt ya da karton kullanırsan kuş daha iyi durur.',
                   'adimlar': ['Daireyi ve kanadı kesik çizgiden kes; ikisini de boya.', 'Daireyi ortadaki çizgiden ikiye katla.', 'Kanadı katın üstüne yapıştır ve kuşa hafifçe dokun.']},
            'en': {'ad': 'Rocking paper bird', 'h1': 'Rocking paper bird template: cut, fold, glue',
                   'kisa': 'A circle template, a wing template, a finished bird example and three small steps: cut the circle, fold it in half, glue on the wing.',
                   'bilgi': 'When you fold the circle in the middle, the half circle sits on the table and rocks easily. The bird’s head and tail line up on both sides. Use thick paper or card so the bird stands better.',
                   'adimlar': ['Cut out the circle and the wing on the dashed line; color both.', 'Fold the circle in half on the middle line.', 'Glue the wing on top of the fold and give the bird a gentle tap.']}}},
        {'slug': 'origami-kedi', 'en': 'origami-cat', 'metin': {
            'tr': {'ad': 'Origami kedi', 'h1': 'Origami kedi yüzü yapımı',
                   'kisa': 'Bir kare kâğıttan altı adımda kedi yüzü: üçgen yap, ortadan katla, iki köşeyi kulak olarak yukarı kaldır, tepeyi aşağı katla, yüzünü çiz.',
                   'bilgi': 'Origami, kâğıdı kesmeden ve yapıştırmadan yalnızca katlayarak şekil yapma sanatıdır. Kedi yüzü en kolay origami şekillerinden biridir ve dört yaşındaki çocuklar bile biraz yardımla yapabilir. Kulakların boyunu değiştirerek tilki ya da ayı da yapabilirsin.',
                   'adimlar': ['Kareyi köşeden köşeye katlayıp üçgen yap, sonra üçgeni ikiye katlayıp aç.', 'İki yan köşeyi yukarı katlayıp kulak yap, tepe ucunu aşağı katla.', 'Kâğıdı çevir; göz, burun ve bıyık çiz.']},
            'en': {'ad': 'Origami cat', 'h1': 'How to make an origami cat face',
                   'kisa': 'A cat face from a square of paper in six steps: make a triangle, fold it in half, lift two corners up as ears, fold the top point down and draw the face.',
                   'bilgi': 'Origami is the art of making shapes just by folding paper, without cutting or gluing. The cat face is one of the easiest origami shapes, and even four-year-olds can make it with a little help. Change the size of the ears to make a fox or a bear too.',
                   'adimlar': ['Fold the square corner to corner into a triangle, then fold the triangle in half and open it.', 'Fold the two side corners up as ears and fold the top point down.', 'Turn the paper over and draw the eyes, nose and whiskers.']}}},
        {'slug': 'kagit-tabak-balik', 'en': 'paper-plate-fish', 'metin': {
            'tr': {'ad': 'Kâğıt tabaktan balık', 'h1': 'Kâğıt tabaktan balık yapımı',
                   'kisa': 'Karton tabakta üçgen bir dilim kes: açılan boşluk ağız olur, kesilen üçgen karşı tarafa yapışınca kuyruk olur. Solda kalıp, sağda bitmiş balık, altta üç adım.',
                   'bilgi': 'Karton tabaklar yuvarlak ve sağlam olduğu için çocuk el işine çok uygundur. Tek bir makas kesiğiyle hem ağız hem kuyruk çıkar, hiçbir parça boşa gitmez. Bitmiş balıkları bir ipe dizersen odana bir akvaryum asabilirsin.',
                   'adimlar': ['Tabakta kalıptaki gibi üçgen bir dilimi bir büyükle birlikte kes.', 'Kesilen üçgeni ağzın karşı tarafına ters çevirip yapıştır: kuyruk oldu.', 'Göz, pul ve yüzgeç çiz; balığını istediğin renklere boya.']},
            'en': {'ad': 'Paper plate fish', 'h1': 'How to make a paper plate fish',
                   'kisa': 'Cut a triangle slice out of a paper plate: the gap becomes the mouth, and the cut triangle glued to the other side becomes the tail. Template on the left, finished fish on the right, three steps below.',
                   'bilgi': 'Paper plates are round and sturdy, so they are great for children’s crafts. One snip gives you both the mouth and the tail, and nothing goes to waste. String the finished fish on a thread and you can hang an aquarium in your room.',
                   'adimlar': ['With a grown-up, cut a triangle slice from the plate like the template.', 'Turn the cut triangle around and glue it on the side opposite the mouth: that is the tail.', 'Draw an eye, scales and a fin, then color your fish any colors you like.']}}},
        {'slug': 'origami-penguen', 'en': 'origami-penguin', 'metin': {
            'tr': {'ad': 'Origami penguen', 'h1': 'Origami penguen: adım adım katlama kalıbı',
                   'kisa': 'Bir yüzü siyah, bir yüzü beyaz kare kâğıttan altı adımda katlanan penguen; her adım ayrı kutuda.',
                   'bilgi': 'Origami, kâğıdı kesmeden ve yapıştırmadan yalnızca katlayarak şekil yapma sanatıdır. Bu penguende kâğıdın iki yüzünün farklı renkli olması önemlidir: siyah yüz sırtı, beyaz yüz göbeği oluşturur. Katlamadan önce kat izini parmağınla iyice bastır.',
                   'adimlar': ['Kareyi baklava gibi koy, ortadan katlayıp aç; iki yanı ortadaki çizgiye doğru katla.', 'Alt ucu yukarı katla, üst ucu aşağı katlayarak baş ve gaga yap.', 'Gözleri çiz, gagayı ve ayakları turuncuya boya.']},
            'en': {'ad': 'Origami penguin', 'h1': 'Origami penguin: step-by-step folding template',
                   'kisa': 'A penguin folded in six steps from a square of paper that is black on one side and white on the other; each step in its own box.',
                   'bilgi': 'Origami is the art of making shapes only by folding paper, with no cutting or gluing. For this penguin it matters that the two sides of the paper have different colors: the black side makes the back and the white side makes the tummy. Press each fold firmly with your finger.',
                   'adimlar': ['Place the square like a diamond, fold it in half and open it; fold both sides toward the middle line.', 'Fold the bottom tip up, then fold the top tip down to make the head and beak.', 'Draw the eyes and color the beak and feet orange.']}}},
        {'slug': 'yirtma-kolaj', 'en': 'torn-paper-collage', 'metin': {
            'tr': {'ad': 'Yırtma kolaj', 'h1': 'Yırtma kolaj: manzara kalıbı',
                   'kisa': 'Yırtılmış renkli kâğıt şeritler; altta yırtık kenarlı bölgelerden oluşan bir manzara kalıbı: güneş, bulut, iki dağ, tepeler, deniz ve tekne.',
                   'bilgi': 'Yırtma kolajda renkli kâğıtları makas kullanmadan elle yırtıp küçük parçaları yapıştırarak resim yaparsın. Yırtık kenarlar tüylü ve yumuşak görünür, bu da resme sıcak bir doku verir. Küçük parçaları üst üste bindirerek renkleri karıştırabilirsin.',
                   'adimlar': ['Her bölge için uygun renkte kâğıtları küçük parçalara yırt.', 'Parçaları kalıptaki bölgelerin içine üst üste bindirerek yapıştır.', 'Önce gökyüzünü ve denizi, en son güneşi ve tekneyi doldur.']},
            'en': {'ad': 'Torn paper collage', 'h1': 'Torn paper collage: landscape template',
                   'kisa': 'Torn strips of colored paper; below, a landscape template made of torn-edged areas: a sun, a cloud, two mountains, hills, the sea and a boat.',
                   'bilgi': 'In a torn paper collage, you tear colored paper by hand, with no scissors, and glue the little pieces down to make a picture. Torn edges look soft and fuzzy, which gives the picture a warm texture. You can mix colors by overlapping small pieces.',
                   'adimlar': ['Tear paper in the right color for each area into small pieces.', 'Glue the pieces inside the areas of the template, overlapping them.', 'Fill the sky and the sea first, and the sun and the boat last.']}}},
     ]},
]

_CEVIRI = pathlib.Path(__file__).resolve().parent / 'ceviri' / 'sanat'


def _yukle():
    """Diğer dillerin metinleri arac/ceviri/sanat/<dil>.json: {"ui": {...}, "alan": {slug: {...}}, "oge": {slug: {...}}}."""
    for dil in DILLER[2:]:
        yol = _CEVIRI / f'{dil}.json'
        if not yol.exists():
            continue
        v = json.loads(yol.read_text(encoding='utf-8'))
        UI[dil] = v['ui']
        for a in ALANLAR:
            if a['slug'] in v.get('alan', {}):
                a['metin'][dil] = v['alan'][a['slug']]
            for o in a['ogeler']:
                if o['slug'] in v.get('oge', {}):
                    o['metin'][dil] = v['oge'][o['slug']]


_yukle()


def tum_diller():
    return [d for d in DILLER if d in UI]


def alan_diller(alan):
    return [d for d in DILLER if d in alan['metin'] and d in UI]


def oge_diller(alan, oge):
    return [d for d in alan_diller(alan) if d in oge['metin']]


def hub_yol(dil):
    return f'/{KLASOR}/' if dil == 'tr' else f'/{dil}/{KOK[dil]}/'


def alan_yol(alan, dil):
    return hub_yol(dil) + (alan['slug'] if dil == 'tr' else alan['en']) + '/'


def oge_yol(alan, oge, dil):
    return alan_yol(alan, dil) + (oge['slug'] if dil == 'tr' else oge['en']) + '/'


def dosya_yolu(alan, oge, uzanti):
    return f'/{KLASOR}/{alan["slug"]}/{oge["slug"]}/{oge["slug"]}{uzanti}'


def toplu_yolu(alan):
    return f'/{KLASOR}/{alan["slug"]}/{alan["slug"]}-hepsi.pdf'


def alan_kartlari(dil, ozel=None):
    """Alanların büyük görselli kartları (Hazır Şablonlar'daki buyuk-kart biçimi): hub, alan sayfaları ve
    Hazır Şablonlar ana sayfası aynı kartı kullanır."""
    import html
    import ortak
    e = html.escape
    U = UI[dil]
    out = ''
    for a in ALANLAR:
        if dil not in alan_diller(a) or (ozel is not None and a is ozel):
            continue
        m = a['metin'][dil]
        ogs = [o for o in a['ogeler'] if dil in o['metin']]
        sec = [ogs[0], ogs[len(ogs) // 2], ogs[-1]] if len(ogs) > 2 else ogs
        yel = '<span class="yelpaze">' + ''.join(
            f'<img src="{dosya_yolu(a, o, "-kucuk.jpg")}" alt="" width="397" height="561" loading="lazy">' for o in sec) + '</span>'
        out += (f'<li class="buyuk-kart" style="--z: {a["renk"]}">'
                f'<a class="kapla" href="{alan_yol(a, dil)}" aria-label="{e(m["ad"])}"></a>'
                f'<span class="resim">{yel}</span><span class="yazi"><b>{e(m["ad"])}</b>'
                f'<small>{e(U["yas"])} {e(a["yas"])}</small><span class="acik">{e(m["giris"].split(". ")[0].rstrip(".") + ".")}</span>'
                f'<span class="ac-dugme">{e(U["kart_dugme"].format(n=len(ogs)))}{ortak.ikon("ok")}</span></span></li>')
    return out


def bant(dil):
    """Hazır Şablonlar ana sayfasında Sanat Kütüphanesi bölümü: başlık, kısa açıklama ve aynı büyük kartlar."""
    import html
    if dil not in tum_diller():
        return ''
    U = UI[dil]
    return (f'<section id="sanat" class="tur-grup"><h2>{html.escape(U["menu"])}</h2>'
            f'<p>{html.escape(U["bant_p"])}</p>\n<ul class="buyuk-izgara">{alan_kartlari(dil)}</ul></section>\n')
