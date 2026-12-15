"""Günlük parti 11 (15 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim12  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-15'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {106: 1106, 107: 1107, 108: 1108, 110: 1110, 114: 1114}

PARTI = {
    'hayvan-boyama': [
        _b('narval', 'Narval', 'Narvalı boya. Boynuzu uzun!', 'Uzun sivri boynuzlu, benekli bir narval.'),
        _b('bizon', 'Bizon', 'Bizonu boya. Başı kabarık!', 'Kabarık başlı, boynuzlu bir bizon.'),
        _b('sirtlan', 'Sırtlan', 'Sırtlanı boya. Benekleri var!', 'Benekli, gülümseyen bir sırtlan.'),
        _b('kivi-kusu', 'Kivi kuşu', 'Kivi kuşunu boya. Gagası upuzun!', 'Uzun gagalı, yuvarlak bir kivi kuşu.'),
        _b('keklik', 'Keklik', 'Kekliği boya. Tüyleri benekli!', 'Çimenlerde yürüyen tombul bir keklik.'),
        _b('deniz-kestanesi', 'Deniz kestanesi', 'Deniz kestanesini boya. Dikenleri var!', 'Kumda dikenli bir deniz kestanesi.'),
        _b('palyaco-baligi', 'Palyaço balığı', 'Palyaço balığını boya. Şeritleri beyaz!', 'Deniz şakayığının yanında bir palyaço balığı.'),
        _b('vasak', 'Vaşak', 'Vaşağı boya. Kulakları püsküllü!', 'Püsküllü kulaklı, kısa kuyruklu bir vaşak.'),
        _b('lemur', 'Lemur', 'Lemuru boya. Kuyruğu halka halka!', 'Dalda oturan, halkalı kuyruklu bir lemur.'),
        _b('yaban-kecisi', 'Yaban keçisi', 'Yaban keçisini boya. Boynuzları kıvrık!', 'Kayalıkta duran, kıvrık boynuzlu bir yaban keçisi.'),
    ],
    'kis-boyama': [
        _b('patenci-cocuk', 'Buz pateni yapan çocuk', 'Çocuğu boya. Buzda kayıyor!', 'Donmuş gölde paten yapan bir çocuk.'),
        _b('geyikli-kizak', 'Geyikli kızak', 'Kızağı boya. Geyik çekiyor!', 'Hediye yüklü kızağı çeken bir geyik.'),
        _b('kayak-atlama', 'Kayakla atlama', 'Kayakçıyı boya. Havada uçuyor!', 'Rampadan havaya sıçrayan bir kayakçı.'),
        _b('hediye-acan-cocuk', 'Hediye açan çocuk', 'Çocuğu boya. Hediyesini açıyor!', 'Yıldızlı hediye kutusunu açan bir çocuk.'),
        _b('sut-ve-kurabiye', 'Süt ve kurabiye', 'Sütü ve kurabiyeleri boya!', 'Bir bardak süt ve iki kurabiye.'),
        _b('yilbasi-mektubu', 'Yılbaşı mektubu', 'Mektubu boya. Pulu var!', 'Pullu zarfından çıkan bir yılbaşı mektubu.'),
        _b('kardan-zurafa', 'Kardan zürafa', 'Kardan zürafayı boya. Boynu uzun!', 'Kardan yapılmış, atkılı bir zürafa.'),
        _b('karda-yuruyus', 'Karda yürüyüş', 'Çocuğu boya. Karda yürüyor!', 'Kar yağarken yürüyüşe çıkan bir çocuk.'),
        _b('yilbasi-cicegi', 'Atatürk çiçeği', 'Çiçeği boya. Yaprakları kırmızı!', 'Saksıda kırmızı yapraklı bir Atatürk çiçeği.'),
        _b('karli-deniz-feneri', 'Karlı deniz feneri', 'Feneri boya. Üstü kar dolu!', 'Karlı kayalıkta ışık saçan bir deniz feneri.'),
    ],
    'tasit-boyama': [
        _b('polis-motoru', 'Polis motosikleti', 'Motosikleti boya. Tepe lambası var!', 'Tepe lambalı bir polis motosikleti.'),
        _b('ucurtma-sorfu', 'Uçurtma sörfü', 'Sörfçüyü boya. Uçurtma çekiyor!', 'Uçurtmayla dalgalarda kayan bir sörfçü.'),
        _b('yamac-parasutu', 'Yamaç paraşütü', 'Paraşütü boya. Dağların üstünde!', 'Dağların üstünde süzülen bir yamaç paraşütü.'),
        _b('kar-paletlisi', 'Kar paletlisi', 'Kar aracını boya. Paletleri var!', 'Önünde kar küreği olan paletli bir araç.'),
        _b('canavar-kamyon', 'Canavar kamyon', 'Kamyonu boya. Tekerleri kocaman!', 'Kocaman tekerlekli, yıldızlı bir kamyon.'),
        _b('funikuler', 'Füniküler', 'Füniküleri boya. Yokuş çıkıyor!', 'Dik raylarda yokuş çıkan bir füniküler.'),
        _b('kargo-ucagi', 'Kargo uçağı', 'Kargo uçağını boya. Gövdesi geniş!', 'Bulutların arasında geniş gövdeli bir kargo uçağı.'),
        _b('roket-rampasi', 'Roket rampası', 'Roketi boya. Kalkışa hazır!', 'Rampada kalkışa hazır bir roket.'),
        _b('yolcu-gemisi', 'Yolcu gemisi', 'Gemiyi boya. Katları var!', 'Katlı, bacalı büyük bir yolcu gemisi.'),
        _b('yuk-bisikleti', 'Yük bisikleti', 'Bisikleti boya. Sepeti dolu!', 'Önünde dolu sepeti olan bir yük bisikleti.'),
    ],
    'meyve-sebze-boyama': [
        _b('frenk-inciri', 'Frenk inciri', 'Frenk incirini boya. Dikenli!', 'Dikenli yapraklarında meyveleriyle bir frenk inciri.'),
        _b('uzum-asmasi', 'Üzüm asması', 'Asmayı boya. Salkımlar sarkıyor!', 'Çardaktan sarkan üzüm salkımları.'),
        _b('recel-kavanozu', 'Reçel kavanozu', 'Kavanozu boya. Çilek reçeli!', 'Kumaş kapaklı bir çilek reçeli kavanozu.'),
        _b('salata-kasesi', 'Salata kasesi', 'Salatayı boya. Sebzeler taze!', 'Domates ve salatalık dolu bir salata kasesi.'),
        _b('tursu-kavanozu', 'Turşu kavanozu', 'Turşuyu boya. Salatalıklar yeşil!', 'Salatalık ve biber dolu bir turşu kavanozu.'),
        _b('patlamis-misir', 'Patlamış mısır', 'Patlamış mısırı boya. Kutusu çizgili!', 'Çizgili kutuda patlamış mısır.'),
        _b('limon-agaci', 'Limon ağacı', 'Limon ağacını boya. Limonlar sarı!', 'Saksıda limonlu küçük bir ağaç.'),
        _b('cilek-sepeti', 'Çilek sepeti', 'Sepeti boya. Çilek dolu!', 'Çilek dolu örgü bir sepet.'),
        _b('sebze-corbasi', 'Sebze çorbası', 'Çorbayı boya. Dumanı tütüyor!', 'Kepçeli, dumanı tüten bir sebze çorbası.'),
        _b('fasulye-sirigi', 'Fasulye sırığı', 'Fasulyeyi boya. Sırığa sarılıyor!', 'Sırıklara sarılan bir fasulye bitkisi.'),
    ],
    'dinozor-boyama': [
        _b('cankurtaran-dinozor', 'Cankurtaran dinozor', 'Dinozoru boya. Denizi gözlüyor!', 'Can simidi ve düdüğüyle bir cankurtaran dinozor.'),
        _b('akordeoncu-dinozor', 'Akordeoncu dinozor', 'Dinozoru boya. Akordeon çalıyor!', 'Sahnede akordeon çalan bir dinozor.'),
        _b('manav-dinozor', 'Manav dinozor', 'Dinozoru boya. Meyve satıyor!', 'Tezgâhında meyve satan bir dinozor.'),
        _b('saatci-dinozor', 'Saatçi dinozor', 'Dinozoru boya. Saat tamir ediyor!', 'Büyüteçle saat tamir eden bir dinozor.'),
        _b('elektrikci-dinozor', 'Elektrikçi dinozor', 'Dinozoru boya. Lambayı yakıyor!', 'Kasklı, tornavidalı bir elektrikçi dinozor.'),
        _b('tesisatci-dinozor', 'Tesisatçı dinozor', 'Dinozoru boya. Musluğu onarıyor!', 'Damlayan musluğu onaran bir dinozor.'),
        _b('hakem-dinozor', 'Hakem dinozor', 'Dinozoru boya. Düdük çalıyor!', 'Düdüğü ve kartıyla maç yöneten bir dinozor.'),
        _b('hava-durumu-dinozor', 'Hava durumu sunan dinozor', 'Dinozoru boya. Haritayı gösteriyor!', 'Hava haritasını gösteren bir dinozor.'),
        _b('nakliyeci-dinozor', 'Nakliyeci dinozor', 'Dinozoru boya. Koli taşıyor!', 'Kolileri taşıyan bir dinozor.'),
        _b('kaleci-dinozor', 'Kaleci dinozor', 'Dinozoru boya. Kaleyi koruyor!', 'Eldivenli, kaleyi koruyan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('lale-tarlasi', 'Lale tarlası', 'Laleleri boya. Sıra sıra!', 'Sıra sıra açmış lalelerle bir tarla.'),
        _b('papatya-zinciri', 'Papatya taç', 'Papatyaları boya. Halka olmuşlar!', 'Papatyalardan yapılmış bir taç.'),
        _b('ebegumeci', 'Ebegümeci', 'Ebegümecini boya. Yaprakları yuvarlak!', 'Yuvarlak yapraklı, pembe çiçekli bir ebegümeci.'),
        _b('lupin', 'Acı bakla çiçeği', 'Çiçekleri boya. Başak gibi dizilmiş!', 'Başak gibi dizili çiçekleriyle acı bakla.'),
        _b('dugun-cicegi', 'Halkalı çiçek', 'Çiçeği boya. Halka halka!', 'İç içe halkalı, yuvarlak bir çiçek.'),
        _b('aynisefa', 'Aynısefa', 'Aynısefaları boya. Turuncu olsun!', 'Saksıda açmış aynısefa çiçekleri.'),
        _b('cicekli-caydanlik', 'Çiçekli çaydanlık', 'Çaydanlığı boya. Çiçek desenli!', 'Çiçek desenli bir çaydanlık.'),
        _b('cicekli-ucurtma', 'Çiçekli uçurtma', 'Uçurtmayı boya. Çiçekleri var!', 'Fiyonklu kuyruğuyla çiçekli bir uçurtma.'),
        _b('cicekli-kitap', 'Çiçekli kitap', 'Kitabı boya. Çiçekler açmış!', 'Sayfalarından çiçekler çıkan açık bir kitap.'),
        _b('cicekli-pasta', 'Çiçekli pasta', 'Pastayı boya. Çiçeklerle süslü!', 'Çiçeklerle süslenmiş iki katlı bir pasta.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 106) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 109 else 2 if i < 113 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 109 else 1 if i < 113 else 2])
        for i in range(106, 116)
    ],
    'noktalari-birlestir': [
        _n('recel-kavanozu', 'Reçel kavanozu', 12, 'ye', [0], [1, 2, 3, 4, 5], 'bir reçel kavanozu.'),
        _n('kivi-kusu', 'Kivi kuşu', 14, 'e', [2], [1, 3, 4, 5], 'bir kivi kuşu.'),
        _n('yilbasi-mektubu', 'Yılbaşı mektubu', 14, 'e', [0], [1, 2, 3, 4, 5], 'bir yılbaşı mektubu.'),
        _n('bizon', 'Bizon', 16, 'ya', [1], [0, 2, 3, 4, 5], 'bir bizon.'),
        _n('cicekli-caydanlik', 'Çiçekli çaydanlık', 16, 'ya', [2], [0, 1, 3, 4, 5], 'çiçekli bir çaydanlık.'),
        _n('narval', 'Narval', 18, 'e', [2], [1, 3, 4, 5], 'bir narval.'),
        _n('palyaco-baligi', 'Palyaço balığı', 18, 'e', [2], [1, 3, 4, 5, 6], 'bir palyaço balığı.'),
        _n('roket-rampasi', 'Roket rampası', 20, 'ye', [3], [0, 1, 2, 4, 5, 6], 'bir roket rampası.'),
        _n('kargo-ucagi', 'Kargo uçağı', 20, 'ye', [2], [1, 3, 4, 5, 6], 'bir kargo uçağı.'),
        _n('vasak', 'Vaşak', 22, 'ye', [2], [0, 1, 3, 4, 5, 6], 'bir vaşak.'),
    ],
    'sayilarla-boyama': [
        _s('palyaco-baligi', 'Palyaço balığı', [8, 5, 5, None, 5, None, None], 'turuncu palyaço balığı.'),
        _s('yilbasi-cicegi', 'Atatürk çiçeği', [7, 4, 1, None, None], 'Atatürk çiçeği.'),
        _s('roket-rampasi', 'Roket rampası', [None, None, None, 9, 3, 1, None], 'roket rampası.'),
        _s('yolcu-gemisi', 'Yolcu gemisi', [9, 3, None, None, 1, None, None], 'yolcu gemisi.'),
        _s('yamac-parasutu', 'Yamaç paraşütü', [4, 5, None, None, None, None], 'yamaç paraşütü.'),
        _s('recel-kavanozu', 'Reçel kavanozu', [1, None, None, 8, None, None], 'reçel kavanozu.'),
        _s('cilek-sepeti', 'Çilek sepeti', [None, 1, None, 7, None], 'çilek sepeti.'),
        _s('karli-deniz-feneri', 'Karlı deniz feneri', [3, None, None, 1, 2, None, None, None], 'karlı deniz feneri.'),
        _s('lemur', 'Lemur', [None, None, 4, 7, None, None, None], 'lemur.'),
        _s('tursu-kavanozu', 'Turşu kavanozu', [None, 1, 4, 5, None, None], 'turşu kavanozu.'),
    ],
    'labirent': [
        _l('keklik-misira', 'Keklik mısıra', 'Kekliği mısıra götür.', 'keklik', 'misir', 7, 8, 131, 'Kolay'),
        _l('palyaco-baligi-yengece', 'Palyaço balığı yengece', 'Palyaço balığını yengece götür.', 'palyaco-baligi', 'yengec', 7, 8, 132, 'Kolay'),
        _l('narval-baliga', 'Narval balığa', 'Narvalı balığa götür.', 'narval', 'balik', 9, 10, 133, 'Kolay'),
        _l('kivi-kusu-elmaya', 'Kivi kuşu elmaya', 'Kivi kuşunu elmaya götür.', 'kivi-kusu', 'elma', 9, 10, 134, 'Orta'),
        _l('kardan-zurafa-kardan-adama', 'Kardan zürafa kardan adama', 'Kardan zürafayı kardan adama götür.', 'kardan-zurafa', 'kardan-adam', 11, 12, 135, 'Orta'),
        _l('geyikli-kizak-karli-eve', 'Geyikli kızak karlı eve', 'Geyikli kızağı karlı eve götür.', 'geyikli-kizak', 'karli-ev', 11, 12, 136, 'Orta'),
        _l('yuk-bisikleti-cilege', 'Yük bisikleti çileğe', 'Yük bisikletini çileğe götür.', 'yuk-bisikleti', 'cilek', 13, 14, 137, 'Zor'),
        _l('roket-rampasi-ay-aracina', 'Roket ay aracına', 'Roketi ay aracına götür.', 'roket-rampasi', 'ay-araci', 14, 15, 138, 'Zor'),
        _l('manav-dinozor-limona', 'Manav dinozor limona', 'Manav dinozoru limona götür.', 'manav-dinozor', 'limon', 16, 17, 139, 'En zor'),
        _l('nakliyeci-dinozor-dinozor-ailesine', 'Nakliyeci dinozor aileye', 'Nakliyeci dinozoru dinozor ailesine götür.', 'nakliyeci-dinozor', 'dinozor-ailesi', 18, 19, 140, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('bizon', 'Bizon', 'Bizonun', 'Boynuz, kabarık baş ve bacak.'),
            ('sut-ve-kurabiye', 'Süt ve kurabiye', 'Resmin', 'Kurabiye ve yıldız.'),
            ('yilbasi-cicegi', 'Atatürk çiçeği', 'Çiçeğin', 'Yapraklar ve saksı.'),
            ('roket-rampasi', 'Roket rampası', 'Rampanın', 'Kule, kol ve kanatçık.'),
            ('recel-kavanozu', 'Reçel kavanozu', 'Kavanozun', 'Örtü, etiket ve çilek.'),
            ('salata-kasesi', 'Salata kasesi', 'Kasenin', 'Yapraklar ve sebzeler.'),
            ('papatya-zinciri', 'Papatya taç', 'Tacın', 'Papatyalar ve sarkan zincir.'),
            ('cicekli-pasta', 'Çiçekli pasta', 'Pastanın', 'Krema ve çiçekler.'),
            ('dugun-cicegi', 'Halkalı çiçek', 'Çiçeğin', 'Yan çiçek, sap ve yaprak.'),
            ('karli-deniz-feneri', 'Karlı deniz feneri', 'Fenerin', 'Kule, ışık ve kar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('kivi-kusu', 'Kivi kuşu', 'kivi kuşu'), ('narval', 'Narval', 'narval'), ('lemur', 'Lemur', 'lemur'),
            ('deniz-kestanesi', 'Deniz kestanesi', 'deniz kestanesi'), ('kardan-zurafa', 'Kardan zürafa', 'kardan zürafa'),
            ('funikuler', 'Füniküler', 'füniküler'), ('kargo-ucagi', 'Kargo uçağı', 'kargo uçağı'),
            ('patlamis-misir', 'Patlamış mısır', 'patlamış mısır'), ('cicekli-ucurtma', 'Çiçekli uçurtma', 'çiçekli uçurtma'),
            ('lupin', 'Acı bakla çiçeği', 'acı bakla çiçeği'),
        ]
    ],
}
