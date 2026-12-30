"""Günlük parti 27 (30 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim27  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-30'
MANDALA_TOHUM = {}


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


PARTI = {
    'hayvan-boyama': [
        _b('agustos-bocegi', 'Ağustos böceği', 'Ağustos böceğini boya. Kanatları saydam!', 'Dalda duran, iri gözlü, saydam damarlı kanatları olan bir ağustos böceği.'),
        _b('sulun', 'Sülün', 'Sülünü boya. Kuyruğu upuzun!', 'Çimende yürüyen, kırmızı yüzlü, boyun halkalı ve upuzun kuyruklu bir sülün.'),
        _b('bulbul', 'Bülbül', 'Bülbülü boya. Şarkı söylüyor!', 'Gül dalına konmuş, gagasını açıp şakıyan küçük bir bülbül.'),
        _b('sigircik', 'Sığırcık', 'Sığırcığı boya. Tüyleri benekli!', 'Çimende solucan arayan, sivri gagalı ve benekli tüylü bir sığırcık.'),
        _b('yayin-baligi', 'Yayın balığı', 'Yayın balığını boya. Bıyıkları uzun!', 'Dere dibinde sazların yanında yüzen, uzun bıyıklı bir yayın balığı.'),
        _b('alabalik', 'Alabalık', 'Alabalığı boya. Üstü benekli!', 'Dereden suları sıçratarak zıplayan, benekli bir alabalık.'),
        _b('arap-tavsani', 'Arap tavşanı', 'Arap tavşanını boya. Kulakları kocaman!', 'Kumda duran, kocaman kulaklı, uzun arka bacaklı ve püsküllü kuyruklu bir Arap tavşanı.'),
        _b('kuyruksallayan', 'Kuyruksallayan', 'Kuyruksallayanı boya. Kuyruğu sallanıyor!', 'Suyun kenarındaki taşta duran, uzun kuyruklu ve siyah gerdanlı bir kuyruksallayan.'),
        _b('kar-maymunu', 'Kar maymunu', 'Kar maymununu boya. Sıcak suda ısınıyor!', 'Karlı bir günde dumanı tüten sıcak suda oturan tüylü bir kar maymunu.'),
        _b('midye', 'Midye', 'Midyeleri boya. Biri açık, biri kapalı!', 'Kumsaldaki kayanın üstünde duran bir kapalı ve bir açık midye.'),
    ],
    'kis-boyama': [
        _b('kardan-fok', 'Kardan fok', 'Kardan foku boya. Burnunda top var!', 'Karda uzanan, atkılı, burnunun ucunda top tutan bir kardan fok.'),
        _b('kardan-mors', 'Kardan mors', 'Kardan morsu boya. Dişleri uzun!', 'Uzun dişli, bıyıklı, şapkalı ve atkılı bir kardan mors.'),
        _b('kardan-karinca', 'Kardan karınca', 'Kardan karıncayı boya. Antenleri var!', 'Üç kartopundan yapılmış, antenli ve bereli bir kardan karınca.'),
        _b('kardan-denizati', 'Kardan denizatı', 'Kardan denizatını boya. Kuyruğu kıvrık!', 'Kıvrık kartopu kuyruklu, kar taçlı ve atkılı bir kardan denizatı.'),
        _b('kayakci-kirpi', 'Kayakçı kirpi', 'Kirpiyi boya. Yamaçtan kayıyor!', 'Bereli, batonlu, karlı yamaçtan kayakla kayan dikenli bir kirpi.'),
        _b('patenci-kaplumbaga', 'Patenci kaplumbağa', 'Kaplumbağayı boya. Buzda kayıyor!', 'Atkısını takmış, buzlu gölde paten kayan bir kaplumbağa.'),
        _b('karli-okul', 'Karlı okul', 'Okulu boya. Çatısı karlı!', 'Saat kuleli, çatısı ve pencere pervazları karla kaplı bir okul.'),
        _b('karli-pastane', 'Karlı pastane', 'Pastaneyi boya. Vitrinde pasta var!', 'Saçağı karlı, çizgili tenteli, vitrininde pasta ve kek olan bir pastane.'),
        _b('kizakli-ordek', 'Kızaklı ördek', 'Ördeği boya. Kızakla kayıyor!', 'Atkısı rüzgârda uçuşurken kızakla karlı yamaçtan kayan bir ördek.'),
        _b('kardan-tavuk', 'Kardan tavuk', 'Kardan tavuğu boya. İbiği var!', 'İbikli, havuç gagalı bir kardan tavuk ve yanında küçük bir kardan civciv.'),
    ],
    'tasit-boyama': [
        _b('konser-kamyonu', 'Konser kamyonu', 'Kamyonu boya. Sahnesi açık!', 'Yan kapağı sahneye dönüşen, hoparlörlü ve mikrofonlu bir konser kamyonu.'),
        _b('at-romorku', 'At römorku', 'Römorku boya. İçinde at var!', 'Bir arabanın çektiği, penceresinden at başı görünen bir at römorku.'),
        _b('gunes-enerjili-tekne', 'Güneş enerjili tekne', 'Tekneyi boya. Çatısı güneş paneli!', 'Çatısı güneş panelleriyle kaplı, can simidi olan bir tekne.'),
        _b('akrobasi-ucagi', 'Akrobasi uçağı', 'Uçağı boya. Dumanla taklalar atıyor!', 'Arkasında duman izi bırakıp gökyüzünde takla atan küçük bir akrobasi uçağı.'),
        _b('cift-rotorlu-helikopter', 'Çift rotorlu helikopter', 'Helikopteri boya. İki pervanesi var!', 'Önünde ve arkasında birer büyük pervanesi olan uzun bir helikopter.'),
        _b('dag-treni', 'Dağ treni', 'Treni boya. Dağa tırmanıyor!', 'Dişli raylarda karlı dağlara doğru tırmanan iki vagonlu bir dağ treni.'),
        _b('arastirma-gemisi', 'Araştırma gemisi', 'Gemiyi boya. Denize alet indiriyor!', 'Radar direği ve vinciyle denizin altına araştırma aracı indiren bir gemi.'),
        _b('bagaj-bandi-araci', 'Bagaj bandı aracı', 'Aracı boya. Bavulları uçağa taşıyor!', 'Eğik bandıyla bavulları uçağın kargo kapısına taşıyan bir havalimanı aracı.'),
        _b('teslimat-robotu', 'Teslimat robotu', 'Robotu boya. Paket getiriyor!', 'Bayraklı anteni ve altı tekerleğiyle kapıya paket getiren küçük bir teslimat robotu.'),
        _b('nostaljik-otobus', 'Nostaljik otobüs', 'Otobüsü boya. Tavanında bavullar var!', 'Yuvarlak burunlu, tavan rafında bavullar taşıyan eski model bir otobüs.'),
    ],
    'meyve-sebze-boyama': [
        _b('sakiz-kabagi', 'Sakız kabağı', 'Sakız kabağını boya. Ucunda çiçeği var!', 'Kesme tahtasında, ucunda çiçeği duran bir sakız kabağı ve dilimleri.'),
        _b('kuzugobegi-mantari', 'Kuzugöbeği mantarı', 'Mantarı boya. Şapkası petek gibi!', 'Yosunlu yerde, şapkası petek gibi çukurlu bir kuzugöbeği mantarı ve iki küçüğü.'),
        _b('yassi-seftali', 'Yassı şeftali', 'Yassı şeftaliyi boya. Basık ve yuvarlak!', 'Tabakta duran, iki yapraklı, basık yuvarlak bir yassı şeftali.'),
        _b('visne', 'Vişne', 'Vişneleri boya. Daldan sarkıyor!', 'Daldan çift çift sarkan vişneler ve vişne dolu bir kâse.'),
        _b('yulaf', 'Yulaf', 'Yulafları boya. Başakları sarkıyor!', 'Sarkık başakçıklı yulaf sapları ve yanında bir kâse yulaf lapası.'),
        _b('cay-bitkisi', 'Çay bitkisi', 'Çay bitkisini boya. Tepesinde iki yaprak var!', 'Tarlada yuvarlak bir çay çalısı, tepesinde tomurcuk ve iki yaprak, yanında sepet.'),
        _b('susam', 'Susam', 'Susamı ve simidi boya!', 'Çan çiçekli ve kapsüllü bir susam bitkisi, yanında susamlı bir simit.'),
        _b('agac-kavunu', 'Ağaç kavunu', 'Ağaç kavununu boya. Kabuğu yumru yumru!', 'Daldan sarkan, kabuğu yumru yumru kocaman bir ağaç kavunu ve kesik yarısı.'),
        _b('muz-cicegi', 'Muz çiçeği', 'Muz çiçeğini boya. Damla gibi!', 'Sapın ucunda damla gibi sarkan muz çiçeği ve üstünde küçük muz tarakları.'),
        _b('seker-pancari', 'Şeker pancarı', 'Şeker pancarını boya. Kökü beyaz!', 'Yapraklı, beyaz kökü halka halka bir şeker pancarı ve iki yanında şeker küpleri.'),
    ],
    'dinozor-boyama': [
        _b('odev-yapan-dinozor', 'Ödev yapan dinozor', 'Dinozoru boya. Ödevini yapıyor!', 'Lambalı çalışma masasında kalemiyle defterine ödev yazan bir dinozor.'),
        _b('toz-alan-dinozor', 'Toz alan dinozor', 'Dinozoru boya. Rafların tozunu alıyor!', 'Tüylü toz alıcısıyla kitaplı rafların tozunu alan bir dinozor.'),
        _b('kedi-besleyen-dinozor', 'Kedi besleyen dinozor', 'Dinozoru boya. Kediye mama veriyor!', 'Mama paketinden kedinin kabına mama döken bir dinozor ve bekleyen bir kedi.'),
        _b('akvaryum-temizleyen-dinozor', 'Akvaryum temizleyen dinozor', 'Dinozoru boya. Akvaryumu temizliyor!', 'Kepçesiyle balıklı akvaryumu temizleyen bir dinozor.'),
        _b('kurabiye-susleyen-dinozor', 'Kurabiye süsleyen dinozor', 'Dinozoru boya. Kurabiye süslüyor!', 'Krema torbasıyla yıldız, kalp ve yuvarlak kurabiyeleri süsleyen bir dinozor.'),
        _b('bavul-hazirlayan-dinozor', 'Bavul hazırlayan dinozor', 'Dinozoru boya. Bavulunu hazırlıyor!', 'Elinde tişörtüyle açık bavuluna giysilerini ve hasır şapkasını yerleştiren bir dinozor.'),
        _b('tren-bekleyen-dinozor', 'Tren bekleyen dinozor', 'Dinozoru boya. Treni bekliyor!', 'Elinde küçük bavuluyla peronda, saatin ve sinyal lambasının yanında treni bekleyen bir dinozor.'),
        _b('mantar-toplayan-dinozor', 'Mantar toplayan dinozor', 'Dinozoru boya. Mantar topluyor!', 'Ormanda sepetine mantar toplayan bir dinozor.'),
        _b('deniz-kabugu-toplayan-dinozor', 'Deniz kabuğu toplayan dinozor', 'Dinozoru boya. Kabuk topluyor!', 'Kumsalda kovasıyla deniz kabukları ve deniz yıldızı toplayan bir dinozor.'),
        _b('krep-yapan-dinozor', 'Krep yapan dinozor', 'Dinozoru boya. Krepi havaya attı!', 'Ocakta tavasındaki krepi havaya atıp çeviren, yanında krep yığını olan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('egrelti-otu', 'Eğrelti otu', 'Eğrelti otunu boya. Yaprakları tüy gibi!', 'Saksıda tüy gibi uzun yaprakları ve kıvrık filizleri olan bir eğrelti otu.'),
        _b('carkifelek-cicegi', 'Çarkıfelek çiçeği', 'Çarkıfelek çiçeğini boya. Ortası iplik iplik!', 'On taç yapraklı, ortasında iplik gibi bir halka olan büyük bir çarkıfelek çiçeği.'),
        _b('gun-guzeli', 'Gün güzeli', 'Gün güzelini boya. Çiçekleri yıldız gibi!', 'Şerit yapraklı, uzun saplarında altı yapraklı çiçekleri ve tomurcukları olan bir gün güzeli.'),
        _b('kiz-gozu', 'Kız gözü', 'Kız gözü çiçeklerini boya. Yaprak uçları dişli!', 'Çimende yaprak uçları dişli, ortaları koyu üç kız gözü çiçeği ve bir arı.'),
        _b('floks', 'Floks', 'Floksu boya. Çiçekleri küme küme!', 'Saksıda yuvarlak bir küme hâlinde açan küçük beş yapraklı floks çiçekleri.'),
        _b('papirus', 'Papirüs', 'Papirüsleri boya. Tepeleri şemsiye gibi!', 'Suda yetişen, tepeleri şemsiye gibi açılan papirüs sapları ve bir yusufçuk.'),
        _b('fener-cicegi', 'Fener çiçeği', 'Fener çiçeğini boya. Fenerleri sarkıyor!', 'Vazodaki kıvrık saplarından küçük fenerler sarkan, birinin içinde meyvesi görünen bir fener çiçeği.'),
        _b('cicekli-inek', 'Çiçekli inek', 'İneği boya. Başında çiçek tacı var!', 'Başında çiçek tacı olan, benekli, gülümseyen bir inek.'),
        _b('cicekli-hamak', 'Çiçekli hamak', 'Hamağı boya. Halatları çiçekli!', 'İki ağaç arasına kurulmuş, halatları çiçeklerle süslü, yastıklı bir hamak.'),
        _b('cicekli-denizyildizi', 'Çiçekli deniz yıldızı', 'Deniz yıldızını boya. Çiçek tacı takmış!', 'Kumda duran, benekli, gülümseyen ve çiçek tacı takmış bir deniz yıldızı.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 256) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 259 else 2 if i < 263 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 259 else 1 if i < 263 else 2])
        for i in range(256, 266)
    ],
    'noktalari-birlestir': [
        _n('sigircik', 'Sığırcık', 12, 'ye', [3], [0, 1, 2, 4, 5, 6, 7], 'bir sığırcık.'),
        _n('kuyruksallayan', 'Kuyruksallayan', 12, 'ye', [3], [0, 1, 2, 4, 5, 6], 'bir kuyruksallayan.'),
        _n('alabalik', 'Alabalık', 14, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir alabalık.'),
        _n('kardan-tavuk', 'Kardan tavuk', 14, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'bir kardan tavuk.'),
        _n('cift-rotorlu-helikopter', 'Çift rotorlu helikopter', 16, 'ya', [2], [0, 1, 3, 4, 5, 6, 7], 'bir çift rotorlu helikopter.'),
        _n('nostaljik-otobus', 'Nostaljik otobüs', 16, 'ya', [1], [0, 2, 3, 4, 5, 6, 7], 'bir nostaljik otobüs.'),
        _n('sakiz-kabagi', 'Sakız kabağı', 18, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir sakız kabağı.'),
        _n('agac-kavunu', 'Ağaç kavunu', 18, 'e', [2], [0, 1, 3, 4, 5], 'bir ağaç kavunu.'),
        _n('yassi-seftali', 'Yassı şeftali', 20, 'ye', [2], [0, 1, 3, 4, 5], 'bir yassı şeftali.'),
        _n('kardan-fok', 'Kardan fok', 20, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kardan fok.'),
    ],
    'sayilarla-boyama': [
        _s('kizakli-ordek', 'Kızaklı ördek', [9, None, 4, 6, 4, None, None, None], 'kızaklı ördek.'),
        _s('konser-kamyonu', 'Konser kamyonu', [None, 2, 5, None, None, 8, None, None], 'konser kamyonu.'),
        _s('at-romorku', 'At römorku', [None, 4, 1, 7, None, None, 2, None], 'at römorku.'),
        _s('gunes-enerjili-tekne', 'Güneş enerjili tekne', [3, 2, 6, None, None, None, None, None], 'güneş enerjili tekne.'),
        _s('teslimat-robotu', 'Teslimat robotu', [None, 4, 7, 5, None, None, None, None], 'teslimat robotu.'),
        _s('visne', 'Vişne', [6, 1, None, 4, None, 1, None], 'vişne.'),
        _s('seker-pancari', 'Şeker pancarı', [6, None, 8, None, 3, None], 'şeker pancarı.'),
        _s('cicekli-inek', 'Çiçekli inek', [4, 7, None, 5, 9, None, None, None], 'çiçekli inek.'),
        _s('floks', 'Floks', [6, None, 3, None, None, None], 'floks.'),
        _s('kardan-mors', 'Kardan mors', [4, 5, 2, None, None, None, None, None], 'kardan mors.'),
    ],
    'labirent': [
        _l('sulun-yuvaya', 'Sülün yuvaya', 'Sülünü kuş yuvasına götür.', 'sulun', 'kus-yuvasi', 7, 8, 281, 'Kolay'),
        _l('bulbul-gule', 'Bülbül güle', 'Bülbülü güle götür.', 'bulbul', 'gul', 7, 8, 282, 'Kolay'),
        _l('alabalik-nilufere', 'Alabalık nilüfere', 'Alabalığı nilüfere götür.', 'alabalik', 'nilufer', 9, 10, 283, 'Kolay'),
        _l('kardan-fok-igloya', 'Kardan fok igloya', 'Kardan foku igloya götür.', 'kardan-fok', 'iglo', 9, 10, 284, 'Orta'),
        _l('kizakli-ordek-kayak-evine', 'Kızaklı ördek kayak evine', 'Kızaklı ördeği kayak evine götür.', 'kizakli-ordek', 'kayak-evi', 11, 12, 285, 'Orta'),
        _l('teslimat-robotu-eve', 'Teslimat robotu eve', 'Teslimat robotunu eve götür.', 'teslimat-robotu', 'ev', 11, 12, 286, 'Orta'),
        _l('akrobasi-ucagi-balona', 'Akrobasi uçağı balona', 'Akrobasi uçağını sıcak hava balonuna götür.', 'akrobasi-ucagi', 'sicak-hava-balonu', 13, 14, 287, 'Zor'),
        _l('krep-yapan-dinozor-cilek-sepetine', 'Krep yapan dinozor çilek sepetine', 'Krep yapan dinozoru çilek sepetine götür.', 'krep-yapan-dinozor', 'cilek-sepeti', 14, 15, 288, 'Zor'),
        _l('dag-treni-istasyona', 'Dağ treni istasyona', 'Dağ trenini tren istasyonuna götür.', 'dag-treni', 'tren-istasyonu', 16, 17, 289, 'En zor'),
        _l('arap-tavsani-kaktuse', 'Arap tavşanı kaktüse', 'Arap tavşanını kaktüse götür.', 'arap-tavsani', 'kaktus', 18, 19, 290, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('agustos-bocegi', 'Ağustos böceği', 'Ağustos böceğinin', 'Kanatlar, bacaklar ve iri gözler.'),
            ('kar-maymunu', 'Kar maymunu', 'Kar maymununun', 'Kulaklar, yüz ve buhar.'),
            ('kardan-mors', 'Kardan mors', 'Kardan morsun', 'Dişler, yüzgeçler ve şapka.'),
            ('karli-okul', 'Karlı okul', 'Okulun', 'Pencereler, çatı ve saat kulesi.'),
            ('kuzugobegi-mantari', 'Kuzugöbeği mantarı', 'Mantarın', 'Petekli şapka, sap ve küçük mantarlar.'),
            ('yassi-seftali', 'Yassı şeftali', 'Yassı şeftalinin', 'Yapraklar, sap ve oluk.'),
            ('seker-pancari', 'Şeker pancarı', 'Şeker pancarının', 'Yapraklar, kök ve şeker küpleri.'),
            ('floks', 'Floks', 'Floksun', 'Çiçek kümesi, yapraklar ve saksı.'),
            ('cicekli-inek', 'Çiçekli inek', 'İneğin', 'Boynuzlar, kulaklar ve çiçek tacı.'),
            ('cicekli-denizyildizi', 'Çiçekli deniz yıldızı', 'Deniz yıldızının', 'Kollar, benekler ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('sulun', 'Sülün', 'sülün'), ('yayin-baligi', 'Yayın balığı', 'yayın balığı'),
            ('arap-tavsani', 'Arap tavşanı', 'Arap tavşanı'), ('kardan-fok', 'Kardan fok', 'kardan fok'),
            ('kayakci-kirpi', 'Kayakçı kirpi', 'kayakçı kirpi'), ('akrobasi-ucagi', 'Akrobasi uçağı', 'akrobasi uçağı'),
            ('dag-treni', 'Dağ treni', 'dağ treni'), ('agac-kavunu', 'Ağaç kavunu', 'ağaç kavunu'),
            ('carkifelek-cicegi', 'Çarkıfelek çiçeği', 'çarkıfelek çiçeği'), ('fener-cicegi', 'Fener çiçeği', 'fener çiçeği'),
        ]
    ],
}
