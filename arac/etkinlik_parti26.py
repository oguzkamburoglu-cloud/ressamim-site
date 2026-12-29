"""Günlük parti 26 (29 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim26  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-29'
MANDALA_TOHUM = {247: 1247, 250: 1250, 252: 1252}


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
        _b('geyik-bocegi', 'Geyik böceği', 'Geyik böceğini boya. Çeneleri boynuz gibi!', 'Yaprakların arasında, geyik boynuzu gibi kocaman çeneleri olan bir geyik böceği.'),
        _b('nautilus', 'Nautilus', 'Nautilusu boya. Kabuğu helezon gibi!', 'Deniz dibinde, helezon kabuğu ve ince dokunaçlarıyla yüzen bir nautilus.'),
        _b('kakim', 'Kakım', 'Kakımı boya. Kuyruğunun ucu siyah!', 'Çimende duran, uzun gövdeli, kuyruğunun ucu siyah bir kakım.'),
        _b('sansar', 'Sansar', 'Sansarı boya. Gerdanı açık renkli!', 'Dalda uzanan, gür kuyruklu ve açık renk gerdanlı bir sansar.'),
        _b('bastankara', 'Baştankara', 'Baştankarayı boya. Yanakları beyaz!', 'Dalda tüneyen, beyaz yanaklı ve göğsünde şerit olan bir baştankara.'),
        _b('culluk', 'Çulluk', 'Çulluğu boya. Gagası upuzun!', 'Orman tabanında, yaprakların arasında yürüyen upuzun gagalı bir çulluk.'),
        _b('kasikci-kusu', 'Kaşıkçı kuşu', 'Kaşıkçı kuşunu boya. Gagası kaşık gibi!', 'Suda uzun bacaklarıyla duran, kaşık biçimli gagalı bir kaşıkçı kuşu.'),
        _b('muren', 'Müren balığı', 'Müren balığını boya. Kayadan çıkıyor!', 'Kayadaki kovuğundan başını uzatan, benekli uzun gövdeli bir müren balığı.'),
        _b('testere-baligi', 'Testere balığı', 'Testere balığını boya. Burnu testere gibi!', 'Kumlu dipte yüzen, burnu dişli bir testere gibi uzun bir testere balığı.'),
        _b('dodo', 'Dodo', 'Dodoyu boya. Gagası kocaman!', 'Tombul gövdeli, kocaman kanca gagalı, kıvrık kuyruk tüylü bir dodo kuşu.'),
    ],
    'kis-boyama': [
        _b('kardan-kugu', 'Kardan kuğu', 'Kardan kuğuyu boya. Boynu kıvrık!', 'Kıvrık boyunlu, havuç gagalı, atkılı bir kardan kuğu.'),
        _b('kardan-koyun', 'Kardan koyun', 'Kardan koyunu boya. Yünü kabarık!', 'Kabarık kar yünlü, kömür gözlü, atkılı bir kardan koyun.'),
        _b('kardan-ugur-bocegi', 'Kardan uğur böceği', 'Kardan uğur böceğini boya. Benekleri var!', 'Kömür benekli, antenli, bereli bir kardan uğur böceği.'),
        _b('kizakli-lama', 'Kızaklı lama', 'Lamayı boya. Kızakla kayıyor!', 'Atkısını takıp kızağına oturan uzun boyunlu bir lama.'),
        _b('patenci-tilki', 'Patenci tilki', 'Tilkiyi boya. Buzda kayıyor!', 'Kollarını açıp buz pateni yapan, atkılı bir tilki.'),
        _b('karli-balkon', 'Karlı balkon', 'Balkonu boya. Saksılar karlı!', 'Korkuluğu ve saksıları karla kaplı, kapılı bir balkon.'),
        _b('kayakci-koala', 'Kayakçı koala', 'Koalayı boya. Yamaçtan kayıyor!', 'Bereli, batonlu, karlı yamaçtan kayan bir koala.'),
        _b('kar-kureyen-tavsan', 'Kar küreyen tavşan', 'Tavşanı boya. Kar küreyor!', 'Atkısını takmış, küreğiyle karı yığına atan bir tavşan.'),
        _b('kardan-kartal', 'Kardan kartal', 'Kardan kartalı boya. Kanatları açık!', 'Kanatlarını açmış, şapkalı, kıvrık havuç gagalı bir kardan kartal.'),
        _b('kardan-kelebek', 'Kardan kelebek', 'Kardan kelebeği boya. Kanatları benekli!', 'Benekli dört kanatlı, antenli, atkılı bir kardan kelebek.'),
    ],
    'tasit-boyama': [
        _b('cicek-kamyoneti', 'Çiçek kamyoneti', 'Kamyoneti boya. Kovalar çiçek dolu!', 'Kasasının üstündeki kovalarda çiçekler taşıyan bir çiçekçi kamyoneti.'),
        _b('sinema-kamyoneti', 'Sinema kamyoneti', 'Kamyoneti boya. Perdesi açık!', 'Üstünde açık hava perdesi, yanında film makaraları olan bir sinema kamyoneti.'),
        _b('dalgic-teknesi', 'Dalgıç teknesi', 'Tekneyi boya. Bayrağı var!', 'Dalgıç bayrağı, hava tüpleri ve suya inen merdiveni olan bir dalgıç teknesi.'),
        _b('ekim-makinesi', 'Ekim makinesi', 'Traktörü boya. Tohum ekiyor!', 'Arkasındaki ekim makinesiyle tarlaya tohum eken bir traktör.'),
        _b('muz-botu', 'Muz botu', 'Muz botunu boya. Çocuklar biniyor!', 'Can yelekli çocukların bindiği, denizde çekilen şişme bir muz botu.'),
        _b('pazar-arabasi', 'Pazar arabası', 'Pazar arabasını boya. Sebze dolu!', 'Kareli çantası havuç, domates ve pırasayla dolu tekerlekli bir pazar arabası.'),
        _b('korsan-gemisi', 'Korsan gemisi', 'Gemiyi boya. Yelkenleri dolu!', 'Bayraklı direği, gözcü sepeti ve çapasıyla dalgalarda giden bir korsan gemisi.'),
        _b('saman-arabasi', 'Saman arabası', 'Arabayı boya. Saman yüklü!', 'Tepeleme saman yüklü, yabası saplı, yanında saman balyası olan bir araba.'),
        _b('iskele', 'İskele', 'İskeleyi boya. Kayık bağlı!', 'Ahşap kazıklı, fenerli, ucunda bir kayık bağlı deniz iskelesi.'),
        _b('sarj-istasyonu', 'Şarj istasyonu', 'İstasyonu boya. Araba şarj oluyor!', 'Kablosuyla elektrikli bir arabayı şarj eden şimşek işaretli şarj istasyonu.'),
    ],
    'meyve-sebze-boyama': [
        _b('noni', 'Noni', 'Noniyi boya. Kabuğu gözenekli!', 'Yapraklı sapında duran, kabuğu küçük gözeneklerle dolu bir noni meyvesi.'),
        _b('aki-meyvesi', 'Aki meyvesi', 'Aki meyvesini boya. Çekirdekleri siyah!', 'Üç dilime açılmış, içinde krem renkli kabuklar ve siyah çekirdekler olan bir aki.'),
        _b('pitanga', 'Pitanga', 'Pitangaları boya. Dilim dilim!', 'Daldan sarkan, dilim dilim kabuklu, yuvarlak üç pitanga.'),
        _b('aronya', 'Aronya', 'Aronyaları boya. Salkım salkım!', 'Yapraklı dalında salkım hâlinde duran küçük yuvarlak aronya yemişleri.'),
        _b('goji', 'Goji', 'Goji meyvelerini boya. Kâse dolu!', 'İnce yapraklı dalda sarkan ve kâsede duran uzunca goji meyveleri.'),
        _b('gul-elmasi', 'Gül elması', 'Gül elmalarını boya. Çan gibi!', 'Tabakta duran, çan biçimli, uçları fırfırlı iki gül elması.'),
        _b('kuzukulagi', 'Kuzukulağı', 'Kuzukulağını boya. Yaprakları ok gibi!', 'Fiyonkla bağlanmış, ok biçimli yaprakları olan bir demet kuzukulağı.'),
        _b('pirinc-basagi', 'Pirinç başağı', 'Pirinç başaklarını boya. Taneleri sarkıyor!', 'Çeltik suyunda yetişen sarkık pirinç başakları ve bir kâse pirinç.'),
        _b('bugday-basagi', 'Buğday başağı', 'Buğday başaklarını boya. Kılçıkları var!', 'Kılçıklı üç buğday başağı ve yanında bir somun ekmek.'),
        _b('vanilya', 'Vanilya', 'Vanilyayı boya. Çiçeği ve çubukları var!', 'Sarmaşığında açan vanilya çiçeği, yeşil çubukları ve bağlanmış kuru vanilya çubukları.'),
    ],
    'dinozor-boyama': [
        _b('bulasik-yikayan-dinozor', 'Bulaşık yıkayan dinozor', 'Dinozoru boya. Bulaşık yıkıyor!', 'Köpüklü lavaboda tabakları yıkayıp üst üste dizen bir dinozor.'),
        _b('agac-susleyen-dinozor', 'Ağaç süsleyen dinozor', 'Dinozoru boya. Ağacı süslüyor!', 'Çam ağacına süs takan, tepesinde yıldız olan ağacın yanındaki bir dinozor.'),
        _b('elma-toplayan-dinozor', 'Elma toplayan dinozor', 'Dinozoru boya. Elma topluyor!', 'Elma ağacından topladığı elmaları sepetine koyan bir dinozor.'),
        _b('utu-yapan-dinozor', 'Ütü yapan dinozor', 'Dinozoru boya. Ütü yapıyor!', 'Ütü masasında buharlı ütüyle tişört ütüleyen bir dinozor.'),
        _b('su-birikintisinde-ziplayan-dinozor', 'Su birikintisinde zıplayan dinozor', 'Dinozoru boya. Su sıçrıyor!', 'Yağmurdan sonra su birikintisine zıplayıp suları sıçratan bir dinozor.'),
        _b('ayakkabi-baglayan-dinozor', 'Ayakkabı bağlayan dinozor', 'Dinozoru boya. Bağcıklarını bağlıyor!', 'Yeni spor ayakkabılarının bağcıklarını bağlayan, yanında ayakkabı kutusu olan bir dinozor.'),
        _b('telefonla-konusan-dinozor', 'Telefonla konuşan dinozor', 'Dinozoru boya. Telefonla konuşuyor!', 'Sehpadaki kablolu telefonun ahizesiyle konuşan bir dinozor.'),
        _b('corba-icen-dinozor', 'Çorba içen dinozor', 'Dinozoru boya. Çorba içiyor!', 'Masada buharı tüten kâseden kaşıkla çorba içen bir dinozor.'),
        _b('sac-tarayan-dinozor', 'Saç tarayan dinozor', 'Dinozoru boya. Perçemini tarıyor!', 'Boy aynasının önünde kıvırcık perçemini tarakla tarayan bir dinozor.'),
        _b('sofra-kuran-dinozor', 'Sofra kuran dinozor', 'Dinozoru boya. Sofrayı kuruyor!', 'Örtülü masaya tabakları dizip vazoya çiçek koyan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('sumbulteber', 'Sümbülteber', 'Sümbülteberi boya. Çiçekleri boru gibi!', 'Saksıda upuzun sapında boru gibi beyaz çiçekleri olan kokulu bir sümbülteber.'),
        _b('aksam-sefasi', 'Akşam sefası', 'Akşam sefasını boya. Akşam açıyor!', 'Dolunayın altında saksıda borazan gibi çiçekleri açan bir akşam sefası.'),
        _b('ates-topu-zambagi', 'Ateş topu zambağı', 'Çiçeği boya. Top gibi yuvarlak!', 'Kalın sapının ucunda incecik çiçeklerden yuvarlak bir top açan ateş topu zambağı.'),
        _b('cezayir-menekse', 'Cezayir menekşesi', 'Çiçekleri boya. Fırıldak gibi!', 'Parlak yapraklı, fırıldak gibi beş yapraklı çiçekleri olan bir Cezayir menekşesi.'),
        _b('olmez-cicek', 'Ölmez çiçek', 'Ölmez çiçeği boya. Yaprakları kâğıt gibi!', 'Saksıda dar yaprakları ve kâğıt gibi hışırdayan fırfırlı çiçekleri olan bir ölmez çiçek.'),
        _b('su-sumbulu', 'Su sümbülü', 'Su sümbülünü boya. Suda yüzüyor!', 'Şişkin yaprak saplarıyla suda yüzen, çiçek başağı olan bir su sümbülü.'),
        _b('keten-cicegi', 'Keten çiçeği', 'Keten çiçeklerini boya. Sapları ince!', 'Tarlada ince saplarının ucunda mavi beş yapraklı çiçekleri olan ketenler.'),
        _b('cicekli-kugu', 'Çiçekli kuğu', 'Kuğuyu boya. Başında çiçek tacı var!', 'Başında çiçek tacıyla, çiçekli gölde yüzen bir kuğu.'),
        _b('cicekli-koala', 'Çiçekli koala', 'Koalayı boya. Elinde çiçek var!', 'Başında çiçek tacı, elinde bir çiçek tutan tombul bir koala.'),
        _b('cicekli-karavan', 'Çiçekli karavan', 'Karavanı boya. Pencereleri çiçekli!', 'Pencere kutuları ve yanları çiçeklerle süslü bir karavan.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 246) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 249 else 2 if i < 253 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 249 else 1 if i < 253 else 2])
        for i in range(246, 256)
    ],
    'noktalari-birlestir': [
        _n('noni', 'Noni', 12, 'ye', [3], [0, 1, 2, 4], 'bir noni.'),
        _n('pitanga', 'Pitanga', 12, 'ye', [1], [0, 2, 3, 4, 5], 'bir pitanga.'),
        _n('gul-elmasi', 'Gül elması', 12, 'ye', [1], [0, 2, 3, 4], 'bir gül elması.'),
        _n('dodo', 'Dodo', 14, 'e', [3], [0, 1, 2, 4, 5, 6, 7], 'bir dodo.'),
        _n('bastankara', 'Baştankara', 14, 'e', [3], [0, 1, 2, 4, 5, 6, 7], 'bir baştankara.'),
        _n('testere-baligi', 'Testere balığı', 16, 'ya', [3], [0, 1, 2, 4, 5, 6], 'bir testere balığı.'),
        _n('kakim', 'Kakım', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir kakım.'),
        _n('kardan-kugu', 'Kardan kuğu', 18, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'bir kardan kuğu.'),
        _n('kardan-kartal', 'Kardan kartal', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kardan kartal.'),
        _n('muz-botu', 'Muz botu', 20, 'ye', [1], [0, 2, 3, 4, 5], 'bir muz botu.'),
    ],
    'sayilarla-boyama': [
        _s('cicek-kamyoneti', 'Çiçek kamyoneti', [None, 4, 3, 9, None, None, None, None], 'çiçek kamyoneti.'),
        _s('sinema-kamyoneti', 'Sinema kamyoneti', [None, 8, 2, 5, 9, None, None, None], 'sinema kamyoneti.'),
        _s('dalgic-teknesi', 'Dalgıç teknesi', [3, 1, 7, None, None, None, None, None], 'dalgıç teknesi.'),
        _s('korsan-gemisi', 'Korsan gemisi', [3, 6, None, None, 7, None, None, None], 'korsan gemisi.'),
        _s('sarj-istasyonu', 'Şarj istasyonu', [None, 5, 9, None, None, 2, 9, None], 'şarj istasyonu.'),
        _s('noni', 'Noni', [None, 4, None, 2, None], 'noni.'),
        _s('aki-meyvesi', 'Aki meyvesi', [4, 1, 1, 8, None], 'aki meyvesi.'),
        _s('cicekli-karavan', 'Çiçekli karavan', [None, 6, 9, 4, None, 7, None, None], 'çiçekli karavan.'),
        _s('dodo', 'Dodo', [None, None, None, 8, 5, 8, 4, None], 'dodo.'),
        _s('kayakci-koala', 'Kayakçı koala', [9, None, 8, None, None, 8, 8, None], 'kayakçı koala.'),
    ],
    'labirent': [
        _l('bastankara-yuvaya', 'Baştankara yuvaya', 'Baştankarayı kuş yuvasına götür.', 'bastankara', 'kus-yuvasi', 7, 8, 271, 'Kolay'),
        _l('kasikci-kusu-nilufere', 'Kaşıkçı kuşu nilüfere', 'Kaşıkçı kuşunu nilüfere götür.', 'kasikci-kusu', 'nilufer', 7, 8, 272, 'Kolay'),
        _l('nautilus-deniz-yildizina', 'Nautilus deniz yıldızına', 'Nautilusu deniz yıldızına götür.', 'nautilus', 'deniz-yildizi', 9, 10, 273, 'Kolay'),
        _l('kizakli-lama-kayak-evine', 'Kızaklı lama kayak evine', 'Kızaklı lamayı kayak evine götür.', 'kizakli-lama', 'kayak-evi', 9, 10, 274, 'Orta'),
        _l('patenci-tilki-igloya', 'Patenci tilki igloya', 'Patenci tilkiyi igloya götür.', 'patenci-tilki', 'iglo', 11, 12, 275, 'Orta'),
        _l('cicek-kamyoneti-cicekciye', 'Çiçek kamyoneti çiçekçiye', 'Çiçek kamyonetini çiçek dükkânına götür.', 'cicek-kamyoneti', 'cicek-dukkani', 11, 12, 276, 'Orta'),
        _l('korsan-gemisi-hazineye', 'Korsan gemisi hazineye', 'Korsan gemisini hazine sandığına götür.', 'korsan-gemisi', 'hazine-sandigi', 13, 14, 277, 'Zor'),
        _l('elma-toplayan-dinozor-elma-toplamaya', 'Elma toplayan dinozor bahçeye', 'Elma toplayan dinozoru elma bahçesine götür.', 'elma-toplayan-dinozor', 'elma-toplama', 14, 15, 278, 'Zor'),
        _l('saman-arabasi-traktore', 'Saman arabası traktöre', 'Saman arabasını traktöre götür.', 'saman-arabasi', 'traktor', 16, 17, 279, 'En zor'),
        _l('sofra-kuran-dinozor-pastaya', 'Sofra kuran dinozor pastaya', 'Sofra kuran dinozoru doğum günü pastasına götür.', 'sofra-kuran-dinozor', 'dogum-gunu-pastasi', 18, 19, 280, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('geyik-bocegi', 'Geyik böceği', 'Geyik böceğinin', 'Çeneler, bacaklar ve kanat kabuğu.'),
            ('kardan-koyun', 'Kardan koyun', 'Kardan koyunun', 'Kabarık yün, kulaklar ve atkı.'),
            ('kardan-ugur-bocegi', 'Kardan uğur böceği', 'Kardan uğur böceğinin', 'Benekler, antenler ve bacaklar.'),
            ('kardan-kelebek', 'Kardan kelebek', 'Kardan kelebeğin', 'Kanatlar, benekler ve antenler.'),
            ('karli-balkon', 'Karlı balkon', 'Balkonun', 'Kapı, korkuluk ve karlı saksılar.'),
            ('noni', 'Noni', 'Noninin', 'Yapraklar, sap ve gözenekler.'),
            ('aki-meyvesi', 'Aki meyvesi', 'Aki meyvesinin', 'Dilimler, kabuklar ve çekirdekler.'),
            ('ates-topu-zambagi', 'Ateş topu zambağı', 'Ateş topu zambağının', 'Yapraklar, sap ve top çiçek.'),
            ('olmez-cicek', 'Ölmez çiçek', 'Ölmez çiçeğin', 'Yapraklar, saplar ve fırfırlı çiçekler.'),
            ('cicekli-koala', 'Çiçekli koala', 'Koalanın', 'Kulaklar, çiçek tacı ve kollar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('kakim', 'Kakım', 'kakım'), ('bastankara', 'Baştankara', 'baştankara'),
            ('testere-baligi', 'Testere balığı', 'testere balığı'), ('dodo', 'Dodo', 'dodo'),
            ('kardan-kugu', 'Kardan kuğu', 'kardan kuğu'), ('kayakci-koala', 'Kayakçı koala', 'kayakçı koala'),
            ('muz-botu', 'Muz botu', 'muz botu'), ('korsan-gemisi', 'Korsan gemisi', 'korsan gemisi'),
            ('sumbulteber', 'Sümbülteber', 'sümbülteber'),
            ('sansar', 'Sansar', 'sansar'),
        ]
    ],
}
