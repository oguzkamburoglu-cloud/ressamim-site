"""Günlük parti 23 (26 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim23  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-26'
MANDALA_TOHUM = {220: 1220, 224: 1224, 225: 2225}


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
        _b('binturong', 'Binturong', 'Binturongu boya. Kuyruğu dala dolanmış!', 'Kalın kuyruğunu dala dolamış, püsküllü kulaklı bir binturong.'),
        _b('galago', 'Galago', 'Galagoyu boya. Gözleri kocaman!', 'Dalda oturan, kocaman gözlü ve kulaklı bir galago.'),
        _b('numbat', 'Numbat', 'Numbatı boya. Sırtı çizgili!', 'Sırtı çizgili, sivri burunlu ve püsküllü kuyruklu bir numbat.'),
        _b('saiga', 'Saiga antilobu', 'Saigayı boya. Burnu sarkık!', 'Sarkık burunlu, halkalı boynuzlu bir saiga antilobu.'),
        _b('mavi-ayakli-sumsuk', 'Mavi ayaklı sümsük', 'Sümsüğü boya. Ayakları mavi!', 'Kayada duran, perdeli ayaklı ve uzun gagalı bir sümsük kuşu.'),
        _b('pika', 'Pika', 'Pikayı boya. Ağzında otlar var!', 'Kayaların arasında ağzında otlarla duran tombul bir pika.'),
        _b('fossa', 'Fossa', 'Fossayı boya. Kuyruğu upuzun!', 'Uzun gövdeli, upuzun kuyruklu bir Madagaskar fossası.'),
        _b('tazmanya-canavari', 'Tazmanya canavarı', 'Tazmanya canavarını boya. Ağzı açık!', 'İri başlı, kısa bacaklı, ağzını açmış bir Tazmanya canavarı.'),
        _b('gerenuk', 'Gerenuk', 'Gerenuğu boya. Boynu çok uzun!', 'Upuzun boynuyla akasya yapraklarına uzanan bir gerenuk.'),
        _b('kizilgerdan', 'Kızılgerdan', 'Kızılgerdanı boya. Göğsü kızıl!', 'Dalda tünemiş, göğsü kızıl, tombul bir kızılgerdan.'),
    ],
    'kis-boyama': [
        _b('kardan-gergedan', 'Kardan gergedan', 'Kardan gergedanı boya. İki boynuzu var!', 'İki boynuzlu, atkılı, dal kollu bir kardan gergedan.'),
        _b('kardan-kopekbaligi', 'Kardan köpekbalığı', 'Kardan köpekbalığını boya. Bere takmış!', 'Bereli, gülümseyen, yüzgeçli bir kardan köpekbalığı.'),
        _b('kardan-kaplan', 'Kardan kaplan', 'Kardan kaplanı boya. Çizgileri var!', 'Çizgili yüzlü, dal kollu bir kardan kaplan.'),
        _b('kardan-papagan', 'Kardan papağan', 'Kardan papağanı boya. Tepesi tüylü!', 'Tepe tüylü, kıvrık gagalı, atkılı bir kardan papağan.'),
        _b('kizakli-kaplumbaga', 'Kızaklı kaplumbağa', 'Kaplumbağayı boya. Kızakla kayıyor!', 'Atkısını takıp kızakla yokuştan kayan bir kaplumbağa.'),
        _b('kayakci-kanguru', 'Kayakçı kanguru', 'Kanguruyu boya. Kayak yapıyor!', 'Atkılı, batonlarıyla kayak yapan bir kanguru.'),
        _b('patenci-ordek', 'Patenci ördek', 'Ördeği boya. Buzda kayıyor!', 'Atkılı, buz pateni yapan bir ördek.'),
        _b('karli-karavan', 'Karlı karavan', 'Karavanı boya. Çatısı karlı!', 'Çatısı karla örtülü, bacası tüten bir karavan.'),
        _b('karli-kuyu', 'Karlı kuyu', 'Kuyuyu boya. Çatısında kar var!', 'Çatısı ve ağzı karlı, kovalı bir taş kuyu.'),
        _b('karli-sera', 'Karlı sera', 'Serayı boya. İçinde çiçekler var!', 'Üstü karlı, içinde çiçekler açan cam bir sera.'),
    ],
    'tasit-boyama': [
        _b('vidanjor', 'Vidanjör', 'Vidanjörü boya. Hortumu kıvrık!', 'Silindir tanklı, kıvrık hortumlu bir vidanjör.'),
        _b('bataklik-teknesi', 'Bataklık teknesi', 'Tekneyi boya. Pervanesi arkada!', 'Arkasında kocaman pervanesi olan düz bir bataklık teknesi.'),
        _b('pamuk-toplama-makinesi', 'Pamuk toplama makinesi', 'Makineyi boya. Sepeti pamuk dolu!', 'Sepeti pamukla dolan büyük bir pamuk toplama makinesi.'),
        _b('rayli-bisiklet', 'Raylı bisiklet', 'Bisikleti boya. Rayda gidiyor!', 'Eski tren rayında giden iki selelik bir raylı bisiklet.'),
        _b('jonk', 'Jonk', 'Jonku boya. Yelkenleri çıtalı!', 'Çıtalı yelkenleri ve kıvrık gövdesiyle bir jonk gemisi.'),
        _b('kar-kureme-treni', 'Kar küreme treni', 'Treni boya. Karı fışkırtıyor!', 'Önündeki dönen küreğiyle karı fışkırtan bir kar küreme treni.'),
        _b('yelkenkanat', 'Yelkenkanat', 'Yelkenkanadı boya. Tepelerin üstünde süzülüyor!', 'Üçgen kanadıyla tepelerin üstünde süzülen bir yelkenkanat.'),
        _b('atli-tramvay', 'Atlı tramvay', 'Tramvayı boya. Atı önde!', 'Rayda bir atın çektiği eski usul bir tramvay.'),
        _b('hava-taksisi', 'Hava taksisi', 'Hava taksisini boya. Pervaneleri dönüyor!', 'Pervaneli kollarıyla pistten havalanan yolcu kabinli bir hava taksisi.'),
        _b('cop-toplama-teknesi', 'Çöp toplama teknesi', 'Tekneyi boya. Denizi temizliyor!', 'Önündeki rampayla denizdeki çöpleri toplayan bir tekne.'),
    ],
    'meyve-sebze-boyama': [
        _b('romanesko', 'Romanesko', 'Romaneskoyu boya. Sivri sivri!', 'Sivri tepeciklerle dolu, yapraklı bir romanesko.'),
        _b('acur', 'Acur', 'Acuru boya. Upuzun ve kıvrık!', 'Upuzun kıvrık bir acur ve kesilmiş dilimi.'),
        _b('murver', 'Mürver', 'Mürveri boya. Salkım salkım!', 'Dallarda salkım salkım mürver meyveleri ve bir kâse.'),
        _b('uvez', 'Üvez', 'Üvezleri boya. Dalda sallanıyor!', 'Dalda sallanan üvez meyveleri ve bir tabak.'),
        _b('sapodilla', 'Sapodilla', 'Sapodillayı boya. İçi tohumlu!', 'Bütün ve kesilmiş yarısıyla tohumlu bir sapodilla.'),
        _b('golevez', 'Gölevez', 'Gölevezi boya. Yaprağı kalp gibi!', 'Kalp biçimli yaprağı ve halkalı yumrusuyla gölevez.'),
        _b('manyok', 'Manyok', 'Manyoku boya. Kökü upuzun!', 'Upuzun bir manyok kökü, kesilmiş parçası ve yaprağı.'),
        _b('makadamya', 'Makadamya', 'Makadamyaları boya. Kabukları sert!', 'Kabuklu ve kırılmış makadamya cevizleriyle dolu bir kâse.'),
        _b('kahve-meyvesi', 'Kahve meyvesi', 'Kahve meyvelerini boya. Kiraz gibi!', 'Dalda kiraz gibi kahve meyveleri ve kahve çekirdekleri.'),
        _b('bergamot', 'Bergamot', 'Bergamotu boya. İçi dilim dilim!', 'Bütün ve kesilmiş yarısıyla dilimli bir bergamot.'),
    ],
    'dinozor-boyama': [
        _b('gokkusagi-cizen-dinozor', 'Gökkuşağı çizen dinozor', 'Dinozoru boya. Gökkuşağı çiziyor!', 'Tebeşiriyle duvara gökkuşağı çizen bir dinozor.'),
        _b('su-kayakcisi-dinozor', 'Su kayakçısı dinozor', 'Dinozoru boya. Su kayağı yapıyor!', 'İpe tutunup dalgaların üstünde su kayağı yapan bir dinozor.'),
        _b('yoyo-oynayan-dinozor', 'Yoyo oynayan dinozor', 'Dinozoru boya. Yoyo oynuyor!', 'Yoyosunu aşağı yukarı oynatan bir dinozor.'),
        _b('topac-ceviren-dinozor', 'Topaç çeviren dinozor', 'Dinozoru boya. Topaç dönüyor!', 'İpiyle yerde topaç çeviren bir dinozor.'),
        _b('seksek-oynayan-dinozor', 'Seksek oynayan dinozor', 'Dinozoru boya. Seksek oynuyor!', 'Taşını atıp seksek oynayan bir dinozor.'),
        _b('kontrbasci-dinozor', 'Kontrbasçı dinozor', 'Dinozoru boya. Kontrbas çalıyor!', 'Sahnede kocaman kontrbasını çalan bir dinozor.'),
        _b('marakasci-dinozor', 'Marakasçı dinozor', 'Dinozoru boya. Marakas sallıyor!', 'Kaktüsün yanında marakaslarını sallayan bir dinozor.'),
        _b('kahveci-dinozor', 'Kahveci dinozor', 'Dinozoru boya. Kahve hazırlıyor!', 'Tezgâhta kahve makinesiyle sıcak bir fincan hazırlayan dinozor.'),
        _b('kus-evi-yapan-dinozor', 'Kuş evi yapan dinozor', 'Dinozoru boya. Kuş evi çakıyor!', 'Çekiciyle ağaca kuş evi çakan bir dinozor.'),
        _b('kelebek-izleyen-dinozor', 'Kelebek izleyen dinozor', 'Dinozoru boya. Büyüteçle bakıyor!', 'Çayırda büyüteçle kelebekleri izleyen bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('lobelya', 'Lobelya', 'Lobelyayı boya. Çiçekleri minicik!', 'Saksıdan taşan minicik çiçekli bir lobelya.'),
        _b('banksiya', 'Banksiya', 'Banksiyayı boya. Çiçeği silindir gibi!', 'Silindir biçimli çiçek başağı olan bir banksiya.'),
        _b('kanguru-pencesi', 'Kanguru pençesi', 'Çiçekleri boya. Pençe gibi!', 'Pençe biçimli tüylü çiçekleri olan bir kanguru pençesi.'),
        _b('kalp-cicegi', 'Kalp çiçeği', 'Çiçekleri boya. Kalp biçiminde!', 'Kavisli sapında sıra sıra kalp biçimli çiçekler.'),
        _b('hasekikupesi', 'Hasekiküpesi', 'Çiçekleri boya. Mahmuzları kıvrık!', 'Kıvrık mahmuzlu, yıldız taç yapraklı hasekiküpesi çiçekleri.'),
        _b('limonyum', 'Limonyum', 'Limonyumu boya. Küme küme!', 'Vazoda kâğıt gibi küçük çiçek kümeleri olan limonyum.'),
        _b('mesale-cicegi', 'Meşale çiçeği', 'Çiçekleri boya. Meşale gibi!', 'Meşale gibi dik duran renk bantlı çiçek başakları.'),
        _b('firca-calisi', 'Fırça çalısı', 'Çiçekleri boya. Fırça gibi!', 'Şişe fırçasına benzeyen çiçekleri olan bir fırça çalısı.'),
        _b('cicekli-panda', 'Çiçekli panda', 'Pandayı boya. Çiçek taçlı!', 'Başında çiçek tacı, göğsünde çiçek olan bir panda.'),
        _b('cicekli-deve', 'Çiçekli deve', 'Deveyi boya. Hörgüçlerinde çiçek var!', 'Hörgüçlerinde çiçekler, sırtında örtü olan bir deve.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 216) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 219 else 2 if i < 223 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 219 else 1 if i < 223 else 2])
        for i in range(216, 226)
    ],
    'noktalari-birlestir': [
        _n('sapodilla', 'Sapodilla', 12, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir sapodilla.'),
        _n('golevez', 'Gölevez', 12, 'ye', [4], [0, 1, 2, 3, 5, 6], 'bir gölevez.'),
        _n('pika', 'Pika', 12, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir pika.'),
        _n('bergamot', 'Bergamot', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir bergamot.'),
        _n('kizilgerdan', 'Kızılgerdan', 14, 'e', [3], [0, 1, 2, 4, 5, 6, 7], 'bir kızılgerdan.'),
        _n('numbat', 'Numbat', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir numbat.'),
        _n('tazmanya-canavari', 'Tazmanya canavarı', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir Tazmanya canavarı.'),
        _n('fossa', 'Fossa', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir fossa.'),
        _n('gerenuk', 'Gerenuk', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir gerenuk.'),
        _n('karli-karavan', 'Karlı karavan', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'karlı bir karavan.'),
    ],
    'sayilarla-boyama': [
        _s('vidanjor', 'Vidanjör', [None, 1, 2, 3, None, None, None, None], 'vidanjör.'),
        _s('bataklik-teknesi', 'Bataklık teknesi', [5, 1, 2, None, None, None, None], 'bataklık teknesi.'),
        _s('jonk', 'Jonk', [5, 4, None, 1, 2, None, None], 'jonk gemisi.'),
        _s('atli-tramvay', 'Atlı tramvay', [None, 1, None, None, None, 6, 6, None], 'atlı tramvay.'),
        _s('cop-toplama-teknesi', 'Çöp toplama teknesi', [5, 1, 3, None, 2, None, None, None], 'çöp toplama teknesi.'),
        _s('kar-kureme-treni', 'Kar küreme treni', [None, 1, 2, None, None, None, None], 'kar küreme treni.'),
        _s('karli-karavan', 'Karlı karavan', [None, 1, None, None, 3, None, None, None], 'karlı karavan.'),
        _s('kizakli-kaplumbaga', 'Kızaklı kaplumbağa', [6, None, None, None, 1, None, None, None], 'kızaklı kaplumbağa.'),
        _s('cicekli-deve', 'Çiçekli deve', [None, None, 6, 6, None, None, None, 2], 'çiçekli deve.'),
        _s('pamuk-toplama-makinesi', 'Pamuk toplama makinesi', [None, None, None, 2, 1, 4, None, None], 'pamuk toplama makinesi.'),
    ],
    'labirent': [
        _l('binturong-muza', 'Binturong muza', 'Binturongu muza götür.', 'binturong', 'muz', 7, 8, 241, 'Kolay'),
        _l('pika-kir-ciceklerine', 'Pika kır çiçeklerine', 'Pikayı kır çiçeklerine götür.', 'pika', 'kir-cicekleri', 7, 8, 242, 'Kolay'),
        _l('numbat-karincaya', 'Numbat karıncaya', 'Numbatı karıncaya götür.', 'numbat', 'karinca', 9, 10, 243, 'Kolay'),
        _l('galago-ates-bocegine', 'Galago ateş böceğine', 'Galagoyu ateş böceğine götür.', 'galago', 'ates-bocegi', 9, 10, 244, 'Orta'),
        _l('kayakci-kanguru-kayak-evine', 'Kayakçı kanguru kayak evine', 'Kayakçı kanguruyu kayak evine götür.', 'kayakci-kanguru', 'kayak-evi', 11, 12, 245, 'Orta'),
        _l('patenci-ordek-ordek-yavrusuna', 'Patenci ördek yavrusuna', 'Patenci ördeği ördek yavrusuna götür.', 'patenci-ordek', 'ordek-yavrusu', 11, 12, 246, 'Orta'),
        _l('jonk-limana', 'Jonk limana', 'Jonku limana götür.', 'jonk', 'liman', 13, 14, 247, 'Zor'),
        _l('atli-tramvay-tren-istasyonuna', 'Atlı tramvay istasyona', 'Atlı tramvayı tren istasyonuna götür.', 'atli-tramvay', 'tren-istasyonu', 14, 15, 248, 'Zor'),
        _l('kus-evi-yapan-dinozor-kus-yuvasina', 'Kuş evi yapan dinozor yuvaya', 'Kuş evi yapan dinozoru kuş yuvasına götür.', 'kus-evi-yapan-dinozor', 'kus-yuvasi', 16, 17, 249, 'En zor'),
        _l('kahveci-dinozor-kahve-kamyonetine', 'Kahveci dinozor kamyonete', 'Kahveci dinozoru kahve kamyonetine götür.', 'kahveci-dinozor', 'kahve-kamyoneti', 18, 19, 250, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('mavi-ayakli-sumsuk', 'Mavi ayaklı sümsük', 'Sümsüğün', 'Kanatlar, ayaklar ve gaga.'),
            ('galago', 'Galago', 'Galagonun', 'Kulaklar, gözler ve kollar.'),
            ('kardan-kaplan', 'Kardan kaplan', 'Kardan kaplanın', 'Kulaklar, çizgiler ve dal kollar.'),
            ('kardan-papagan', 'Kardan papağan', 'Kardan papağanın', 'Kanatlar, tepe tüyleri ve atkı.'),
            ('karli-kuyu', 'Karlı kuyu', 'Kuyunun', 'Çatı, direkler ve taşlar.'),
            ('karli-sera', 'Karlı sera', 'Seranın', 'Camlar, saksılar ve çiçekler.'),
            ('romanesko', 'Romanesko', 'Romaneskonun', 'Tepecikler, yapraklar ve spiraller.'),
            ('mesale-cicegi', 'Meşale çiçeği', 'Çiçeğin', 'Başaklar, saplar ve yapraklar.'),
            ('lobelya', 'Lobelya', 'Saksının', 'Çiçekler, yapraklar ve sarkan dallar.'),
            ('cicekli-panda', 'Çiçekli panda', 'Pandanın', 'Kulaklar, göz lekeleri ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('binturong', 'Binturong', 'binturong'), ('saiga', 'Saiga antilobu', 'saiga antilobu'),
            ('pika', 'Pika', 'pika'), ('kizilgerdan', 'Kızılgerdan', 'kızılgerdan'),
            ('kizakli-kaplumbaga', 'Kızaklı kaplumbağa', 'kızaklı kaplumbağa'), ('jonk', 'Jonk', 'jonk'),
            ('atli-tramvay', 'Atlı tramvay', 'atlı tramvay'), ('uvez', 'Üvez', 'üvez'),
            ('banksiya', 'Banksiya', 'banksiya'),
            ('yoyo-oynayan-dinozor', 'Yoyo oynayan dinozor', 'yoyo oynayan dinozor'),
        ]
    ],
}
