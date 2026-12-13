"""Günlük parti 9 (13 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim10  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-13'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {88: 1088, 92: 1092}

PARTI = {
    'hayvan-boyama': [
        _b('murekkep-baligi', 'Mürekkep balığı', 'Mürekkep balığını boya. Kolları çok!', 'Uzun kollu, iri gözlü bir mürekkep balığı.'),
        _b('su-samuru', 'Su samuru', 'Su samurunu boya. Elinde kabuk var!', 'Elinde deniz kabuğu tutan bir su samuru.'),
        _b('serce', 'Serçe', 'Serçeyi boya. Dalda duruyor!', 'Dalda duran minik bir serçe.'),
        _b('marti', 'Martı', 'Martıyı boya. Denizin üstünde uçuyor!', 'Denizin üstünde uçan bir martı.'),
        _b('yaban-domuzu', 'Yaban domuzu', 'Yaban domuzunu boya. Dişleri var!', 'Dişli, yeleli bir yaban domuzu.'),
        _b('tapir', 'Tapir', 'Tapiri boya. Burnu uzun!', 'Uzun burunlu, sırtı açık renk bir tapir.'),
        _b('japon-baligi', 'Japon balığı', 'Japon balığını boya. Kavanozda yüzüyor!', 'Kavanozda yüzen bir japon balığı.'),
        _b('ates-bocegi', 'Ateş böceği', 'Ateş böceğini boya. Kuyruğu parlıyor!', 'Kuyruğu ışıl ışıl parlayan bir ateş böceği.'),
        _b('karides', 'Karides', 'Karidesi boya. Bıyıkları uzun!', 'Kıvrık gövdeli, uzun bıyıklı bir karides.'),
        _b('karincayiyen', 'Karıncayiyen', 'Karıncayiyeni boya. Burnu upuzun!', 'Upuzun burunlu, kabarık kuyruklu bir karıncayiyen.'),
    ],
    'kis-boyama': [
        _b('kar-melegi', 'Kar meleği', 'Kar meleğini boya. Karda yatıyor!', 'Karda kol ve bacak açarak melek yapan bir çocuk.'),
        _b('yilbasi-corabi', 'Yılbaşı çorabı', 'Çorabı boya. İçinde şeker var!', 'Yıldızlı, kürklü bir yılbaşı çorabı.'),
        _b('zencefilli-ev', 'Kurabiye ev', 'Kurabiye evi boya. Şekerleri var!', 'Şekerlerle süslü bir zencefilli kurabiye ev.'),
        _b('yilbasi-celengi', 'Yılbaşı çelengi', 'Çelengi boya. Kurdelesi var!', 'Yapraklı, kurdeleli bir kapı çelengi.'),
        _b('kar-leopari', 'Kar leoparı', 'Kar leoparını boya. Benekleri var!', 'Kayanın üstünde yatan benekli bir kar leoparı.'),
        _b('kardan-ayi', 'Kardan ayı', 'Kardan ayıyı boya. Atkısı var!', 'Kardan yapılmış, atkılı bir ayı.'),
        _b('kar-kaykayi', 'Kar kaykaycısı', 'Kaykaycıyı boya. Karda kayıyor!', 'Karlı yamaçta kayan, bereli bir çocuk.'),
        _b('yilbasi-yildizi', 'Yılbaşı yıldızı', 'Yıldızı boya. Ağacın tepesinde!', 'Ağacın tepesinde gülen bir yıldız.'),
        _b('uyuyan-kirpi', 'Uyuyan kirpi', 'Kirpiyi boya. Yapraklarda uyuyor!', 'Yaprakların üstünde uyuyan bir kirpi.'),
        _b('kardan-baykus', 'Kardan baykuş', 'Kardan baykuşu boya.', 'Kardan yapılmış, iri gözlü bir baykuş.'),
    ],
    'tasit-boyama': [
        _b('limuzin', 'Limuzin', 'Limuzini boya. Çok uzun!', 'Upuzun, çok kapılı bir limuzin.'),
        _b('uzay-istasyonu', 'Uzay istasyonu', 'Uzay istasyonunu boya.', 'Güneş panelli bir uzay istasyonu.'),
        _b('yuk-treni', 'Yük treni', 'Yük trenini boya. Vagonları dolu!', 'Kömür ve sandık taşıyan bir yük treni.'),
        _b('cift-kanatli-ucak', 'Çift kanatlı uçak', 'Uçağı boya. İki kanadı var!', 'Pervaneli, çift kanatlı eski bir uçak.'),
        _b('karting', 'Go-kart', 'Go-kartı boya. Yarışa hazır!', 'Kasklı sürücüsüyle bir go-kart.'),
        _b('ambulans-helikopteri', 'Ambulans helikopteri', 'Helikopteri boya. Yardıma gidiyor!', 'Artı işaretli bir ambulans helikopteri.'),
        _b('kitap-otobusu', 'Kitap otobüsü', 'Kitap otobüsünü boya. İçi kitap dolu!', 'İçi raf dolu kitap olan bir otobüs.'),
        _b('feribot', 'Feribot', 'Feribotu boya. Arabaları taşıyor!', 'Arabaları taşıyan bir feribot.'),
        _b('drone', 'Dron', 'Dronu boya. Dört pervanesi var!', 'Dört pervaneli, kameralı bir dron.'),
        _b('pedalli-araba', 'Pedallı araba', 'Arabayı boya. Çocuk pedal çeviriyor!', 'İçinde çocuk olan pedallı bir oyuncak araba.'),
    ],
    'meyve-sebze-boyama': [
        _b('roka', 'Roka', 'Rokayı boya. Yaprakları dişli!', 'Dişli yapraklı bir demet roka.'),
        _b('dereotu', 'Dereotu', 'Dereotunu boya. Tüy gibi!', 'Tüy gibi yapraklı bir demet dereotu.'),
        _b('bakla', 'Bakla', 'Baklayı boya. Taneleri büyük!', 'Açık bir kabuk ve iri bakla taneleri.'),
        _b('salgam', 'Şalgam', 'Şalgamı boya. Üstü mor!', 'Yapraklı, yuvarlak bir şalgam.'),
        _b('yer-elmasi', 'Yer elması', 'Yer elmasını boya. Çiçeği sarı!', 'Toprak altındaki yumrular ve sarı çiçeği.'),
        _b('portakal-suyu', 'Portakal suyu', 'Portakal suyunu boya. Buzlu!', 'Buzlu, pipetli bir bardak portakal suyu.'),
        _b('meyve-agaci', 'Elma ağacı', 'Elma ağacını boya. Elmalar olgun!', 'Dalları elma dolu bir ağaç.'),
        _b('kusburnu', 'Kuşburnu', 'Kuşburnunu boya. Kırmızı olsun!', 'Dikenli dalda kırmızı kuşburnu meyveleri.'),
        _b('kaju', 'Kaju', 'Kajuları boya. Kasede!', 'Kasede kıvrık kaju fıstıkları.'),
        _b('tere', 'Tere', 'Tereyi boya. Yumurta kabuğunda büyüyor!', 'Gülen yumurta kabuğunda büyüyen tere.'),
    ],
    'dinozor-boyama': [
        _b('berber-dinozor', 'Berber dinozor', 'Dinozoru boya. Makası var!', 'Berber direğinin yanında makaslı bir dinozor.'),
        _b('veteriner-dinozor', 'Veteriner dinozor', 'Dinozoru boya. Kediye bakıyor!', 'Steteskoplu, kediye bakan bir dinozor.'),
        _b('kutuphaneci-dinozor', 'Kütüphaneci dinozor', 'Dinozoru boya. Kitap okuyor!', 'Kitaplığın yanında gözlüklü bir dinozor.'),
        _b('terzi-dinozor', 'Terzi dinozor', 'Dinozoru boya. Elbise dikiyor!', 'Mankenin yanında mezuralı bir dinozor.'),
        _b('voleybolcu-dinozor', 'Voleybolcu dinozor', 'Dinozoru boya. Top filede!', 'Filenin yanında voleybol oynayan bir dinozor.'),
        _b('yogaci-dinozor', 'Yoga yapan dinozor', 'Dinozoru boya. Yoga yapıyor!', 'Matın üstünde yoga yapan bir dinozor.'),
        _b('kasif-dinozor', 'Kâşif dinozor', 'Dinozoru boya. Haritası var!', 'Şapkalı, dürbünlü, haritalı bir dinozor.'),
        _b('satranc-dinozor', 'Satranç oynayan dinozor', 'Dinozoru boya. Satranç oynuyor!', 'Masada satranç oynayan bir dinozor.'),
        _b('arkeolog-dinozor', 'Arkeolog dinozor', 'Dinozoru boya. Kemik buldu!', 'Topraktaki kemikleri fırçalayan bir dinozor.'),
        _b('dondurmaci-dinozor', 'Dondurmacı dinozor', 'Dinozoru boya. Dondurma satıyor!', 'Dondurma arabasının yanında bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('fulya', 'Fulya', 'Fulyayı boya. Çiçekleri minik!', 'Bir sapta üç minik fulya çiçeği.'),
        _b('sebboy', 'Şebboy', 'Şebboyu boya. Çiçekleri sapta dizili!', 'Sapı boyunca dizili çiçekleriyle bir şebboy.'),
        _b('nar-cicegi', 'Nar çiçeği', 'Nar çiçeğini boya. Kırmızı olsun!', 'Kıvrım kıvrım yapraklı bir nar çiçeği.'),
        _b('pamuk', 'Pamuk', 'Pamukları boya. Yumuşacık!', 'Dalda açmış pamuk kozaları.'),
        _b('gul-goncasi', 'Gül goncası', 'Goncayı boya. Henüz açmadı!', 'Yapraklı sapında bir gül goncası.'),
        _b('cennet-kusu-cicegi', 'Cennet kuşu çiçeği', 'Çiçeği boya. Kuşa benziyor!', 'Kuş başına benzeyen turuncu bir çiçek.'),
        _b('erguvan', 'Erguvan ağacı', 'Erguvanı boya. Pembe olsun!', 'Dalları çiçek dolu bir erguvan ağacı.'),
        _b('cicekli-kus-evi', 'Çiçekli kuş evi', 'Kuş evini boya. Çiçekler açmış!', 'Altı çiçekli bir kuş evi.'),
        _b('cicekli-kova', 'Çiçekli kova', 'Kovayı boya. Çiçek dolu!', 'Çiçek dolu bir kova.'),
        _b('sarmasik-cicegi', 'Sarmaşık çiçeği', 'Sarmaşığı boya. Çubuğa sarılmış!', 'Çubuğa sarılan, kalp yapraklı bir sarmaşık.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 86) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 89 else 2 if i < 93 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 89 else 1 if i < 93 else 2])
        for i in range(86, 96)
    ],
    'noktalari-birlestir': [
        _n('salgam', 'Şalgam', 12, 'ye', [1], [0, 2, 3], 'bir şalgam.'),
        _n('yilbasi-corabi', 'Yılbaşı çorabı', 14, 'e', [2], [0, 1, 3, 4, 5], 'bir yılbaşı çorabı.'),
        _n('kardan-baykus', 'Kardan baykuş', 14, 'e', [2], [0, 1, 3, 4, 5, 6], 'kardan bir baykuş.'),
        _n('gul-goncasi', 'Gül goncası', 16, 'ya', [2], [0, 1, 3, 4], 'bir gül goncası.'),
        _n('portakal-suyu', 'Portakal suyu', 16, 'ya', [0], [1, 2, 3, 4, 5], 'bir bardak portakal suyu.'),
        _n('japon-baligi', 'Japon balığı', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir japon balığı.'),
        _n('kardan-ayi', 'Kardan ayı', 18, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'kardan bir ayı.'),
        _n('limuzin', 'Limuzin', 20, 'ye', [0], [1, 2, 3, 4], 'bir limuzin.'),
        _n('kitap-otobusu', 'Kitap otobüsü', 20, 'ye', [2], [0, 1, 3, 4, 5], 'bir kitap otobüsü.'),
        _n('tapir', 'Tapir', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir tapir.'),
    ],
    'sayilarla-boyama': [
        _s('murekkep-baligi', 'Mürekkep balığı', [6, None, 8, None, None], 'pembe mürekkep balığı.'),
        _s('japon-baligi', 'Japon balığı', [9, None, 5, 5, None, None, None], 'turuncu japon balığı.'),
        _s('yilbasi-corabi', 'Yılbaşı çorabı', [None, None, 1, 2, 4, None], 'yılbaşı çorabı.'),
        _s('yilbasi-celengi', 'Yılbaşı çelengi', [None, 4, None, 1, None], 'kurdeleli çelenk.'),
        _s('kar-melegi', 'Kar meleği', [9, 1, 3, 1, None, 6, None], 'kar meleği.'),
        _s('limuzin', 'Limuzin', [3, 9, None, None, None], 'mavi limuzin.'),
        _s('feribot', 'Feribot', [1, 2, None, None, None, 3], 'feribot.'),
        _s('uzay-istasyonu', 'Uzay istasyonu', [3, None, 9, None, None, None], 'uzay istasyonu.'),
        _s('salgam', 'Şalgam', [4, None, 6, None], 'mor şalgam.'),
        _s('cicekli-kova', 'Çiçekli kova', [None, None, None, None, 3, 1], 'çiçekli kova.'),
    ],
    'labirent': [
        _l('serce-misira', 'Serçe mısıra', 'Serçeyi mısıra götür.', 'serce', 'misir', 7, 8, 111, 'Kolay'),
        _l('ates-bocegi-fenere', 'Ateş böceği fenere', 'Ateş böceğini fenere götür.', 'ates-bocegi', 'fener', 7, 8, 112, 'Kolay'),
        _l('su-samuru-deniz-yildizina', 'Su samuru deniz yıldızına', 'Su samurunu deniz yıldızına götür.', 'su-samuru', 'deniz-yildizi', 9, 10, 113, 'Kolay'),
        _l('kar-leopari-karli-daga', 'Kar leoparı karlı dağa', 'Kar leoparını karlı dağa götür.', 'kar-leopari', 'karli-dag', 9, 10, 114, 'Orta'),
        _l('tapir-kavuna', 'Tapir kavuna', 'Tapiri kavuna götür.', 'tapir', 'kavun', 11, 12, 115, 'Orta'),
        _l('kar-kaykayi-kis-kulubesine', 'Kaykaycı kulübeye', 'Kaykaycıyı kulübeye götür.', 'kar-kaykayi', 'kis-kulubesi', 11, 12, 116, 'Orta'),
        _l('cift-kanatli-ucak-balona', 'Çift kanatlı uçak balona', 'Uçağı sıcak hava balonuna götür.', 'cift-kanatli-ucak', 'sicak-hava-balonu', 13, 14, 117, 'Zor'),
        _l('drone-hediyeye', 'Dron hediyeye', 'Dronu hediyeye götür.', 'drone', 'hediye', 14, 15, 118, 'Zor'),
        _l('arkeolog-dinozor-fosile', 'Arkeolog dinozor fosile', 'Arkeolog dinozoru fosile götür.', 'arkeolog-dinozor', 'fosil', 16, 17, 119, 'En zor'),
        _l('dondurmaci-dinozor-yavruya', 'Dondurmacı dinozor yavruya', 'Dondurmacı dinozoru yavruya götür.', 'dondurmaci-dinozor', 'dinozor-yavrusu', 18, 19, 120, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('murekkep-baligi', 'Mürekkep balığı', 'Mürekkep balığının', 'Yüzgeç, kollar ve göz.'),
            ('kar-melegi', 'Kar meleği', 'Kar meleğinin', 'Kanat, kol ve bacak.'),
            ('zencefilli-ev', 'Kurabiye ev', 'Evin', 'Çatı, pencere ve şekerler.'),
            ('yilbasi-celengi', 'Yılbaşı çelengi', 'Çelengin', 'Yapraklar, meyveler ve kurdele.'),
            ('kardan-baykus', 'Kardan baykuş', 'Baykuşun', 'Kulak, göz ve kanat.'),
            ('uzay-istasyonu', 'Uzay istasyonu', 'İstasyonun', 'Panel ve yıldızlar.'),
            ('drone', 'Dron', 'Dronun', 'Kollar, motorlar ve pervaneler.'),
            ('meyve-agaci', 'Elma ağacı', 'Ağacın', 'Taç, elmalar ve dallar.'),
            ('cicekli-kus-evi', 'Çiçekli kuş evi', 'Kuş evinin', 'Çatı, duvar ve çiçekler.'),
            ('gul-goncasi', 'Gül goncası', 'Goncanın', 'Yaprak, çanak ve diken.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('serce', 'Serçe', 'serçe'), ('marti', 'Martı', 'martı'), ('tapir', 'Tapir', 'tapir'),
            ('japon-baligi', 'Japon balığı', 'japon balığı'), ('su-samuru', 'Su samuru', 'su samuru'),
            ('kardan-ayi', 'Kardan ayı', 'kardan ayı'), ('karting', 'Go-kart', 'go-kart'),
            ('cift-kanatli-ucak', 'Çift kanatlı uçak', 'çift kanatlı uçak'), ('limuzin', 'Limuzin', 'limuzin'),
            ('fulya', 'Fulya', 'fulya'),
        ]
    ],
}
