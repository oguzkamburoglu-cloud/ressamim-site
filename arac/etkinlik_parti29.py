"""Günlük parti 29 (1 Ocak 2027): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim29  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2027-01-01'
MANDALA_TOHUM = {277: 3277, 278: 1278, 279: 1279, 284: 1284, 285: 1285}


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
        _b('saz-kedisi', 'Saz kedisi', 'Saz kedisini boya. Kulakları püsküllü!', 'Sazların yanında duran, kulaklarının ucunda küçük püskülleri olan bir saz kedisi.'),
        _b('bal-porsugu', 'Bal porsuğu', 'Bal porsuğunu boya. Sırtında açık şerit var!', 'Yuvasının önünde duran, tıknaz gövdeli, sırtı açık renk şeritli bir bal porsuğu.'),
        _b('kizil-ibis', 'Kızıl ibis', 'Kızıl ibisi boya. Gagası kıvrık!', 'Sığ suda duran, uzun bacaklı ve kıvrık gagalı bir kızıl ibis.'),
        _b('dev-kalamar', 'Dev kalamar', 'Dev kalamarı boya. Kolları upuzun!', 'Derin denizde süzülen, sivri yüzgeçli, iri gözlü ve upuzun kollu bir dev kalamar.'),
        _b('kerkenez', 'Kerkenez', 'Kerkenezi boya. Direğin üstünde!', 'Tahta direğin üstünde duran, benekli, sivri gagalı küçük bir kerkenez.'),
        _b('guguk-kusu', 'Guguk kuşu', 'Guguk kuşunu boya. Kuyruğu uzun!', 'Dalda duran, uzun kuyruklu ve karnı çizgili bir guguk kuşu.'),
        _b('toy-kusu', 'Toy kuşu', 'Toy kuşunu boya. Bıyıkları var!', 'Çayırda yürüyen, uzun boyunlu, gagasının altında bıyık tüyleri olan iri bir toy kuşu.'),
        _b('sardalya', 'Sardalya', 'Sardalyaları boya. Sürü hâlinde yüzüyorlar!', 'Yosunların üstünde hep birlikte yüzen dört sardalya.'),
        _b('seker-planoru', 'Şeker planörü', 'Şeker planörünü boya. Gözleri kocaman!', 'Dalda oturan, iri gözlü, başı çizgili, kolları ile bacakları arasında uçma zarı olan bir şeker planörü.'),
        _b('mersin-baligi', 'Mersin balığı', 'Mersin balığını boya. Sırtı pullu!', 'Dipte yüzen, sivri burunlu, sırtında sıra sıra pulları olan bir mersin balığı.'),
    ],
    'kis-boyama': [
        _b('karli-kafe', 'Karlı kafe', 'Kafeyi boya. Fincanlar dumanı tütüyor!', 'Vitrininde dumanı tüten fincanlar, tabelasında fincan olan, çatısı karlı bir kafe.'),
        _b('karli-hastane', 'Karlı hastane', 'Hastaneyi boya. Tabelasında artı var!', 'Artı işaretli tabelası ve iki yan binasıyla çatısı karlı bir hastane.'),
        _b('karli-muze', 'Karlı müze', 'Müzeyi boya. Kubbesi var!', 'Kubbeli, kemerli pencereli, sütunlu kapısı olan karlı bir müze.'),
        _b('karli-eczane', 'Karlı eczane', 'Eczaneyi boya. Tabelası kapsül!', 'Kapsül tabelalı, raflarında şişeler olan, damı karlı bir eczane.'),
        _b('karli-market', 'Karlı market', 'Marketi boya. Tentesi çizgili!', 'Sepet işaretli tabelası, çizgili tentesi ve raflı vitriniyle karlı bir market.'),
        _b('karli-su-degirmeni', 'Karlı su değirmeni', 'Su değirmenini boya. Çarkı kocaman!', 'Derenin kenarında kocaman su çarkı olan, çatısı karlı taş bir değirmen.'),
        _b('kayakci-sincap', 'Kayakçı sincap', 'Sincabı boya. Yamaçtan kayıyor!', 'Atkısını takmış, kabarık kuyruklu, batonlarıyla yamaçtan kayan bir sincap.'),
        _b('kizakli-zurafa', 'Kızaklı zürafa', 'Zürafayı boya. Kızağa binmiş!', 'Atkılı, benekli, uzun boynuyla kızakta oturan bir zürafa.'),
        _b('patenci-kirpi', 'Patenci kirpi', 'Kirpiyi boya. Buzda kayıyor!', 'Beresini takmış, kollarını açmış, donmuş gölde paten kayan bir kirpi.'),
        _b('kardan-timsah', 'Kardan timsah', 'Kardan timsahı boya. Şapka takmış!', 'Uzun ağızlı, iri gözlü, şapkalı ve atkılı bir kardan timsah.'),
    ],
    'tasit-boyama': [
        _b('agac-kesme-makinesi', 'Ağaç kesme makinesi', 'Makineyi boya. Kütük taşıyor!', 'Uzun vinç koluyla kütük tutan, altı tekerlekli bir orman makinesi.'),
        _b('pulluklu-traktor', 'Pulluklu traktör', 'Traktörü boya. Tarlayı sürüyor!', 'Arkasındaki pullukla tarlayı süren, kocaman arka tekerlekli bir traktör.'),
        _b('hayvan-tasiyici', 'Hayvan taşıyıcı', 'Kamyonu boya. Pencereden bakan kim?', 'Pencerelerinden inek, koyun ve domuzun baktığı bir hayvan taşıyıcı kamyon.'),
        _b('cam-tasiyici', 'Cam taşıyıcı', 'Kamyonu boya. Cam levhalar taşıyor!', 'Sehpasına yaslanmış büyük cam levhaları taşıyan bir kamyon.'),
        _b('kablo-makarasi-kamyonu', 'Kablo makarası kamyonu', 'Kamyonu boya. Makarası kocaman!', 'Kasasında kablo sarılı kocaman bir makara taşıyan kamyon.'),
        _b('mini-ekskavator', 'Mini ekskavatör', 'Ekskavatörü boya. Toprak kazıyor!', 'Paletli, küçük kabinli, kovasıyla toprak kazan bir mini ekskavatör.'),
        _b('sondaj-kamyonu', 'Sondaj kamyonu', 'Kamyonu boya. Kulesi yeri deliyor!', 'Uzun sondaj kulesi ve matkabıyla yeri delen bir kamyon.'),
        _b('bob-kizagi', 'Bob kızağı', 'Bob kızağını boya. Buz pistinde!', 'Kasklı üç sporcunun buz pistinde hızla kaydığı bir bob kızağı.'),
        _b('pankartli-ucak', 'Pankartlı uçak', 'Uçağı boya. Arkasında pankart var!', 'Bulutların üstünde uçan, ipine bağlı boş bir pankart çeken küçük bir uçak. Pankarta istediğini çiz!'),
        _b('hendek-kazici', 'Hendek kazıcı', 'Hendek kazıcıyı boya. Zinciri dönüyor!', 'Paletli, zincirli uzun koluyla toprağı kazan bir hendek makinesi.'),
    ],
    'meyve-sebze-boyama': [
        _b('kimyon', 'Kimyon', 'Kimyonu boya. Taneleri küçücük!', 'Kâsede kimyon taneleri ve yanında şemsiye gibi çiçek açmış kimyon bitkisi.'),
        _b('safran', 'Safran', 'Safran çiğdemlerini boya. Telleri kırmızı!', 'Kırmızı telli iki safran çiğdemi ve safran telleriyle dolu bir kavanoz.'),
        _b('cavdar', 'Çavdar', 'Çavdarı boya. Başakları kılçıklı!', 'Uzun saplı iki çavdar başağı ve tahtanın üstünde yuvarlak bir çavdar ekmeği.'),
        _b('kisnis', 'Kişniş', 'Kişnişi boya. Yaprakları yuvarlak!', 'Saksıda yuvarlak yapraklı bir kişniş ve tabakta kişniş tohumları.'),
        _b('sumak', 'Sumak', 'Sumağı boya. Salkımı kıpkırmızı!', 'Dalında sivri salkımı olan bir sumak ve kâsede toz sumak.'),
        _b('kapari', 'Kapari', 'Kapari kavanozunu boya. İçi kapari dolu!', 'Kapari dolu bir kavanoz ve iki yanında çiçek açmış kapari dalları.'),
        _b('kuru-dut', 'Kuru dut', 'Kuru dutları boya. Kâse dolu!', 'Dalda sarkan taze dutlar, kâsede kuru dutlar ve bir tahta kaşık.'),
        _b('muskat', 'Muskat', 'Muskatı boya. İçinde kırmızı ağ var!', 'İkiye bölünmüş bir muskat meyvesi, içindeki tohumu ve yanında bir rende.'),
        _b('yenibahar', 'Yenibahar', 'Yenibaharı boya. Havanda dövülüyor!', 'Dalda tane salkımı ve yenibahar taneleri dövülen bir havan.'),
        _b('karabiber', 'Karabiber', 'Karabiberi boya. Taneleri salkım salkım!', 'Sarmaşıktan sarkan karabiber salkımları ve yanında bir biber değirmeni.'),
    ],
    'dinozor-boyama': [
        _b('esneyen-dinozor', 'Esneyen dinozor', 'Dinozoru boya. Uykusu gelmiş!', 'Dolunay pencereden bakarken oyuncak ayısının yanında esneyen bir dinozor.'),
        _b('kizak-ceken-dinozor', 'Kızak çeken dinozor', 'Dinozoru boya. Kızak çekiyor!', 'Karlı yolda odun dolu kızağı ipiyle çeken bir dinozor.'),
        _b('bulmaca-cozen-dinozor', 'Bulmaca çözen dinozor', 'Dinozoru boya. Bulmaca çözüyor!', 'Masasında kalemiyle kare kare bulmaca çözen bir dinozor.'),
        _b('kahvalti-yapan-dinozor', 'Kahvaltı yapan dinozor', 'Dinozoru boya. Kahvaltı vakti!', 'Sofrasında yumurta, kızarmış ekmek ve fincanla kahvaltı yapan bir dinozor.'),
        _b('saksi-degistiren-dinozor', 'Saksı değiştiren dinozor', 'Dinozoru boya. Bitkisini büyük saksıya koyuyor!', 'Bahçede bitkisini küçük saksıdan büyük saksıya aktaran bir dinozor.'),
        _b('bebek-arabasi-iten-dinozor', 'Bebek arabası iten dinozor', 'Dinozoru boya. Yavrusunu gezdiriyor!', 'Tenteli bebek arabasında minik yavrusunu gezdiren bir dinozor.'),
        _b('aynaya-bakan-dinozor', 'Aynaya bakan dinozor', 'Dinozoru boya. Aynaya bakıyor!', 'Ayaklı büyük bir aynanın karşısında kendine bakan bir dinozor.'),
        _b('tavsan-besleyen-dinozor', 'Tavşan besleyen dinozor', 'Dinozoru boya. Tavşana havuç veriyor!', 'Kulübenin önünde tavşana havuç uzatan bir dinozor.'),
        _b('yildiz-sayan-dinozor', 'Yıldız sayan dinozor', 'Dinozoru boya. Yıldızları sayıyor!', 'Tepede fenerinin yanında durup gökteki yıldızları sayan bir dinozor.'),
        _b('kagit-ucak-atan-dinozor', 'Kâğıt uçak atan dinozor', 'Dinozoru boya. Uçağı uçuyor!', 'Çimende kâğıt uçağını gökyüzüne fırlatan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('pentas', 'Pentas', 'Pentasları boya. Yıldız gibi küçük çiçekler!', 'Saksıda yıldız gibi küçük çiçeklerden kümeler hâlinde açmış pentaslar.'),
        _b('cilek-cicegi', 'Çilek çiçeği', 'Çilek çiçeklerini boya. Yanlarında çilekler var!', 'Üç beyaz çilek çiçeği, yerdeki iki çilek ve iki kelebek.'),
        _b('asili-saksi', 'Asılı saksı', 'Asılı saksıyı boya. Çiçekler sarkıyor!', 'Zincirlerle asılmış bir saksı ve dallarından sarkan çan gibi çiçekler.'),
        _b('ters-lale', 'Ters lale', 'Ters laleyi boya. Çiçekleri aşağı bakıyor!', 'Uzun sapının ucunda çanları aşağı sarkan, tepesinde yaprak demeti olan bir ters lale.'),
        _b('agerat', 'Agerat', 'Ageratları boya. Çiçekleri ponpon gibi!', 'Saksıda ponpon gibi kabarık çiçek kümeleri açmış bir agerat.'),
        _b('elma-cicegi', 'Elma çiçeği', 'Elma çiçeklerini boya. Dallar çiçek açmış!', 'Vazodaki elma dallarında açmış beş yapraklı çiçekler ve tomurcuklar.'),
        _b('cicekli-yunus', 'Çiçekli yunus', 'Yunusu boya. Başında çiçek tacı var!', 'Denizden zıplayan, başında çiçek tacı olan gülümseyen bir yunus.'),
        _b('cicekli-aslan', 'Çiçekli aslan', 'Aslanı boya. Yelesi çiçekli!', 'Yelesi bir çember çiçekle süslenmiş gülen bir aslan.'),
        _b('cicekli-tavuk', 'Çiçekli tavuk', 'Tavuğu boya. İbiğinde çiçek var!', 'Çimende duran, ibiğine çiçek takmış tombul bir tavuk.'),
        _b('cicekli-helikopter', 'Çiçekli helikopter', 'Helikopteri boya. Üstü çiçekli!', 'Bulutların üstünde uçan, gövdesi çiçeklerle süslü bir helikopter.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 276) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 279 else 2 if i < 283 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 279 else 1 if i < 283 else 2])
        for i in range(276, 286)
    ],
    'noktalari-birlestir': [
        _n('bal-porsugu', 'Bal porsuğu', 12, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir bal porsuğu.'),
        _n('kizil-ibis', 'Kızıl ibis', 12, 'ye', [2], [0, 1, 3, 4, 5, 6, 7, 8], 'bir kızıl ibis.'),
        _n('dev-kalamar', 'Dev kalamar', 14, 'e', [4], [0, 1, 2, 3, 5, 6, 7], 'bir dev kalamar.'),
        _n('mersin-baligi', 'Mersin balığı', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir mersin balığı.'),
        _n('karli-su-degirmeni', 'Karlı su değirmeni', 16, 'ya', [2], [0, 1, 3, 4, 5, 6, 7, 8], 'bir karlı su değirmeni.'),
        _n('kardan-timsah', 'Kardan timsah', 16, 'ya', [2], [0, 1, 3, 4, 5, 6, 7, 8, 9], 'bir kardan timsah.'),
        _n('pankartli-ucak', 'Pankartlı uçak', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7, 8], 'bir pankartlı uçak.'),
        _n('cicekli-yunus', 'Çiçekli yunus', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir çiçekli yunus.'),
        _n('cicekli-tavuk', 'Çiçekli tavuk', 20, 'ye', [3], [0, 1, 2, 4, 5, 6, 7, 8, 9], 'bir çiçekli tavuk.'),
        _n('cicekli-helikopter', 'Çiçekli helikopter', 20, 'ye', [2], [0, 1, 3, 4, 5, 6], 'bir çiçekli helikopter.'),
    ],
    'sayilarla-boyama': [
        _s('kayakci-sincap', 'Kayakçı sincap', [7, None, 6, 6, None, 6, None, None, None, None, None], 'kayakçı sincap.'),
        _s('karli-kafe', 'Karlı kafe', [None, 5, 2, None, 3, None, 8, None, 4, None], 'karlı kafe.'),
        _s('hayvan-tasiyici', 'Hayvan taşıyıcı', [None, None, 2, None, None, None, 4, 5, None], 'hayvan taşıyıcı.'),
        _s('bob-kizagi', 'Bob kızağı', [5, None, 1, 3, None, None, None, None], 'bob kızağı.'),
        _s('sondaj-kamyonu', 'Sondaj kamyonu', [None, None, 6, None, 2, None, 1, 5, None], 'sondaj kamyonu.'),
        _s('sumak', 'Sumak', [None, None, None, 1, None, 7, 1, None], 'sumak.'),
        _s('muskat', 'Muskat', [None, 7, 6, 8, None, 5, None, None], 'muskat.'),
        _s('cilek-cicegi', 'Çilek çiçeği', [3, None, None, 1, 8, 2, 6], 'çilek çiçeği.'),
        _s('agerat', 'Agerat', [None, 7, None, 3, 1, 2], 'agerat.'),
        _s('kizakli-zurafa', 'Kızaklı zürafa', [7, 1, 2, 2, 2, None, None, None, None, None], 'kızaklı zürafa.'),
    ],
    'labirent': [
        _l('guguk-kusu-yuvaya', 'Guguk kuşu yuvaya', 'Guguk kuşunu kuş yuvasına götür.', 'guguk-kusu', 'kus-yuvasi', 7, 8, 301, 'Kolay'),
        _l('dev-kalamar-deniz-yildizina', 'Dev kalamar deniz yıldızına', 'Dev kalamarı deniz yıldızına götür.', 'dev-kalamar', 'deniz-yildizi', 7, 8, 302, 'Kolay'),
        _l('bal-porsugu-kovana', 'Bal porsuğu kovana', 'Bal porsuğunu arı kovanına götür.', 'bal-porsugu', 'ari-kovani', 9, 10, 303, 'Kolay'),
        _l('kayakci-sincap-kayak-evine', 'Kayakçı sincap kayak evine', 'Kayakçı sincabı kayak evine götür.', 'kayakci-sincap', 'kayak-evi', 9, 10, 304, 'Orta'),
        _l('patenci-kirpi-igloya', 'Patenci kirpi igloya', 'Patenci kirpiyi igloya götür.', 'patenci-kirpi', 'iglo', 11, 12, 305, 'Orta'),
        _l('hayvan-tasiyici-ahira', 'Hayvan taşıyıcı ahıra', 'Hayvan taşıyıcıyı ahıra götür.', 'hayvan-tasiyici', 'ahirdaki-at', 11, 12, 306, 'Orta'),
        _l('bob-kizagi-kardan-adama', 'Bob kızağı kardan adama', 'Bob kızağını kardan adama götür.', 'bob-kizagi', 'kardan-adam', 13, 14, 307, 'Zor'),
        _l('tavsan-besleyen-dinozor-havuca', 'Tavşan besleyen dinozor havuca', 'Tavşan besleyen dinozoru havuca götür.', 'tavsan-besleyen-dinozor', 'havuc', 14, 15, 308, 'Zor'),
        _l('pankartli-ucak-fenere', 'Pankartlı uçak fenere', 'Pankartlı uçağı fenere götür.', 'pankartli-ucak', 'fener', 16, 17, 309, 'En zor'),
        _l('cicekli-yunus-balinaya', 'Çiçekli yunus balinaya', 'Çiçekli yunusu balinaya götür.', 'cicekli-yunus', 'balina', 18, 19, 310, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('seker-planoru', 'Şeker planörü', 'Şeker planörünün', 'Kulaklar, gözler ve uçma zarı.'),
            ('dev-kalamar', 'Dev kalamar', 'Dev kalamarın', 'Yüzgeçler, kollar ve gözler.'),
            ('karli-hastane', 'Karlı hastane', 'Hastanenin', 'Yan binalar, pencereler ve kapı.'),
            ('karli-muze', 'Karlı müze', 'Müzenin', 'Kubbe, pencereler ve sütunlar.'),
            ('karli-eczane', 'Karlı eczane', 'Eczanenin', 'Vitrinler, şişeler ve tabela.'),
            ('kapari', 'Kapari', 'Kapari kavanozunun', 'Kavanoz, kaparilar ve dallar.'),
            ('agerat', 'Agerat', 'Ageratın', 'Ponpon çiçekler, yapraklar ve saksı.'),
            ('cilek-cicegi', 'Çilek çiçeği', 'Çilek çiçeklerinin', 'Çiçekler, çilekler ve kelebekler.'),
            ('pentas', 'Pentas', 'Pentasın', 'Çiçek kümeleri, yapraklar ve saksı.'),
            ('cicekli-aslan', 'Çiçekli aslan', 'Aslanın', 'Kulaklar, gözler ve çiçekli yele.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('dev-kalamar', 'Dev kalamar', 'dev kalamar'), ('guguk-kusu', 'Guguk kuşu', 'guguk kuşu'),
            ('toy-kusu', 'Toy kuşu', 'toy kuşu'), ('kerkenez', 'Kerkenez', 'kerkenez'),
            ('kayakci-sincap', 'Kayakçı sincap', 'kayakçı sincap'), ('kardan-timsah', 'Kardan timsah', 'kardan timsah'),
            ('pankartli-ucak', 'Pankartlı uçak', 'pankartlı uçak'), ('mini-ekskavator', 'Mini ekskavatör', 'mini ekskavatör'),
            ('cicekli-tavuk', 'Çiçekli tavuk', 'çiçekli tavuk'), ('ters-lale', 'Ters lale', 'ters lale'),
        ]
    ],
}
