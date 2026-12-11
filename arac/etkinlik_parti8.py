"""Günlük parti 7 (11 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim8  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-11'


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
        _b('vatoz', 'Vatoz', 'Vatozu boya. Kanat gibi yüzüyor!', 'Gülen, benekli bir vatoz.'),
        _b('balon-baligi', 'Balon balığı', 'Balon balığını boya. Şişmiş!', 'Dikenli, şişmiş bir balon balığı.'),
        _b('kakadu', 'Kakadu', 'Kakaduyu boya. Tepeliği var!', 'Dalda duran, tepelikli bir kakadu.'),
        _b('goril', 'Goril', 'Gorili boya. Kolları uzun!', 'Önden bakan, uzun kollu bir goril.'),
        _b('rakun', 'Rakun', 'Rakunu boya. Maskesi var!', 'Gözleri maskeli bir rakun.'),
        _b('solucan', 'Solucan', 'Solucanı boya. Topraktan çıktı!', 'Topraktan çıkan, gülen bir solucan.'),
        _b('yusufcuk', 'Yusufçuk', 'Yusufçuğu boya. Dört kanadı var!', 'Dört kanatlı bir yusufçuk.'),
        _b('kostebek', 'Köstebek', 'Köstebeği boya. Topraktan baktı!', 'Toprak tepesinden bakan bir köstebek.'),
        _b('armadillo', 'Armadillo', 'Armadilloyu boya. Kabuğu var!', 'Bantlı kabuklu bir armadillo.'),
        _b('cekirge', 'Çekirge', 'Çekirgeyi boya. Zıplamaya hazır!', 'Uzun bacaklı, antenli bir çekirge.'),
    ],
    'kis-boyama': [
        _b('caydanlik', 'Çaydanlık', 'Çaydanlığı boya. Buhar çıkıyor!', 'Buharı tüten bir çaydanlık.'),
        _b('kestane-arabasi', 'Kestane arabası', 'Kestane arabasını boya.', 'Kestane kızartan tenteli bir araba.'),
        _b('kizakta-penguen', 'Kızakta penguen', 'Pengueni boya. Kızakla kayıyor!', 'Bereli, kızakta bir penguen.'),
        _b('kus-yemligi', 'Kuş yemliği', 'Yemliği boya. Kuşlar geldi!', 'İki kuşlu, karlı bir kuş yemliği.'),
        _b('kayakci-tilki', 'Kayakçı tilki', 'Tilkiyi boya. Kayak yapıyor!', 'Atkılı, kayak yapan bir tilki.'),
        _b('battaniyeli-kedi', 'Battaniyeli kedi', 'Kediyi boya. Battaniyede uyuyor!', 'Battaniyeye sarılı, uyuyan bir kedi.'),
        _b('buzdagi', 'Buzdağı', 'Buzdağını boya. Penguen de var!', 'Denizde bir buzdağı ve penguen.'),
        _b('kartopu-atan-ayi', 'Kartopu atan ayı', 'Ayıyı boya. Kartopu atıyor!', 'Atkılı, kartopu atan bir ayı.'),
        _b('kardinal-kusu', 'Kardinal kuşu', 'Kuşu boya. Kırmızı mı olsun?', 'Karlı dalda tepelikli bir kuş.'),
        _b('terlik', 'Kış terliği', 'Terlikleri boya. Ponponları var!', 'Ponponlu, kürklü bir çift terlik.'),
    ],
    'tasit-boyama': [
        _b('hava-yastikli-tekne', 'Hava yastıklı tekne', 'Tekneyi boya. Pervanesi var!', 'Pervaneli, hava yastıklı bir tekne.'),
        _b('monoray', 'Monoray', 'Monorayı boya. Tek rayda gidiyor!', 'Önden bakan, tek raylı bir tren.'),
        _b('tuk-tuk', 'Tuk tuk', 'Tuk tuku boya. Üç tekerli!', 'Tenteli, üç tekerli bir taksi.'),
        _b('cim-bicme-makinesi', 'Çim biçme makinesi', 'Makineyi boya. Çim biçiyor!', 'Üstüne binilen bir çim biçme makinesi.'),
        _b('yol-supurgesi', 'Yol süpürme aracı', 'Aracı boya. Yolu temizliyor!', 'Fırçalı bir yol süpürme aracı.'),
        _b('su-bisikleti', 'Deniz bisikleti', 'Deniz bisikletini boya.', 'Pedallı, iki kişilik bir deniz bisikleti.'),
        _b('oto-tasiyici', 'Araba taşıyıcı', 'Tırı boya. Arabalar taşıyor!', 'İki katlı, arabalar taşıyan bir tır.'),
        _b('kurye-motoru', 'Kurye motoru', 'Motoru boya. Paket getiriyor!', 'Arkasında kutu olan bir motor.'),
        _b('buzkiran-gemi', 'Buzkıran gemi', 'Gemiyi boya. Buzu kırıyor!', 'Buz parçaları arasında bir gemi.'),
        _b('yangin-ucagi', 'Yangın söndürme uçağı', 'Uçağı boya. Su döküyor!', 'Ateşe su döken bir uçak.'),
    ],
    'meyve-sebze-boyama': [
        _b('greyfurt', 'Greyfurt', 'Greyfurdu boya. Dilimlerini say!', 'Ortadan kesilmiş bir greyfurt.'),
        _b('misket-limonu', 'Misket limonu', 'Limonları boya. Yeşil olsun!', 'Bir misket limonu ve dilimi.'),
        _b('brukselahanasi', 'Brüksel lahanası', 'Lahanaları boya. Minicikler!', 'Sapında küçük lahanalar.'),
        _b('kizilcik', 'Kızılcık', 'Kızılcıkları boya.', 'Dalda kızılcıklar.'),
        _b('trabzon-hurmasi', 'Trabzon hurması', 'Hurmayı boya. Turuncu mu?', 'Yapraklı bir Trabzon hurması.'),
        _b('guava', 'Guava', 'Guavayı boya. İçi pembe!', 'Bir guava ve yarısı.'),
        _b('yesil-sogan', 'Yeşil soğan', 'Yeşil soğanları boya.', 'Bağlanmış dört yeşil soğan.'),
        _b('maydanoz', 'Maydanoz', 'Maydanozu boya.', 'Bağlanmış bir demet maydanoz.'),
        _b('kumkat', 'Kamkat', 'Kamkatları boya. Minik portakal gibi!', 'Dalda minik kamkatlar ve bir dilim.'),
        _b('carkifelek', 'Çarkıfelek meyvesi', 'Meyveyi boya. Çekirdekleri çok!', 'Bir çarkıfelek meyvesi ve yarısı.'),
    ],
    'dinozor-boyama': [
        _b('polis-dinozor', 'Polis dinozor', 'Dinozoru boya. Düdüğü var!', 'Şapkalı, düdüklü bir polis dinozor.'),
        _b('ciftci-dinozor', 'Çiftçi dinozor', 'Dinozoru boya. Saman topluyor!', 'Hasır şapkalı, dirgenli bir dinozor.'),
        _b('yuzucu-dinozor', 'Yüzücü dinozor', 'Dinozoru boya. Denizde yüzüyor!', 'Simitle yüzen bir dinozor.'),
        _b('trompetci-dinozor', 'Trompetçi dinozor', 'Dinozoru boya. Trompet çalıyor!', 'Trompet çalan bir dinozor.'),
        _b('fotografci-dinozor', 'Fotoğrafçı dinozor', 'Dinozoru boya. Fotoğraf çekiyor!', 'Fotoğraf makineli bir dinozor.'),
        _b('garson-dinozor', 'Garson dinozor', 'Dinozoru boya. Tepsi taşıyor!', 'Papyonlu, tepsili bir dinozor.'),
        _b('marangoz-dinozor', 'Marangoz dinozor', 'Dinozoru boya. Çekici var!', 'Tezgâhta çalışan bir dinozor.'),
        _b('dagci-dinozor', 'Dağcı dinozor', 'Dinozoru boya. Dağa tırmanıyor!', 'Dağa tırmanan bir dinozor.'),
        _b('tenisci-dinozor', 'Tenisçi dinozor', 'Dinozoru boya. Raketi var!', 'Raketli, tenis oynayan bir dinozor.'),
        _b('kaptan-dinozor', 'Kaptan dinozor', 'Dinozoru boya. Gemiyi sürüyor!', 'Gemide dümenli bir kaptan dinozor.'),
    ],
    'cicek-boyama': [
        _b('cigdem', 'Çiğdem', 'Çiğdemleri boya. Bahar geliyor!', 'Topraktan çıkan üç çiğdem.'),
        _b('gardenya', 'Gardenya', 'Gardenyayı boya.', 'Kat kat yapraklı bir gardenya.'),
        _b('mine-cicegi', 'Mine çiçeği', 'Mine çiçeklerini boya.', 'Küme küme küçük çiçekler.'),
        _b('kahkaha-cicegi', 'Kahkaha çiçeği', 'Kahkaha çiçeklerini boya.', 'Sarmaşıkta boru gibi çiçekler.'),
        _b('protea', 'Protea', 'Proteayı boya. Çok ilginç!', 'Sivri yapraklı bir protea.'),
        _b('cicekli-salincak', 'Çiçekli salıncak', 'Salıncağı boya. Çiçeklerle süslü!', 'Halatları çiçekli bir salıncak.'),
        _b('cicekli-cit', 'Çiçekli çit', 'Çiti boya. Çiçekler açmış!', 'Önünde çiçekler olan bir çit.'),
        _b('cicekli-semsiye', 'Çiçekli şemsiye', 'Şemsiyeyi boya. Çiçek desenli!', 'Çiçek desenli bir şemsiye.'),
        _b('kovanli-cicek', 'Kovan ve çiçek', 'Kovanı ve çiçeği boya.', 'Bir arı kovanı, çiçek ve arılar.'),
        _b('acelya', 'Açelya', 'Açelyayı boya. Saksıda!', 'Saksıda çiçek dolu bir açelya.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 66) % 3],
         ('mandala', (i, 1 if i < 69 else 2 if i < 73 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 69 else 1 if i < 73 else 2])
        for i in range(66, 76)
    ],
    'noktalari-birlestir': [
        _n('greyfurt', 'Greyfurt', 12, 'ye', [0], [1, 2, 3], 'kesilmiş bir greyfurt.'),
        _n('misket-limonu', 'Misket limonu', 14, 'e', [0], [1, 2, 3, 4], 'bir misket limonu.'),
        _n('balon-baligi', 'Balon balığı', 14, 'e', [1], [0, 2, 3, 4, 5], 'şişmiş bir balon balığı.'),
        _n('vatoz', 'Vatoz', 16, 'ya', [0], [1, 2, 3, 4], 'gülen bir vatoz.'),
        _n('caydanlik', 'Çaydanlık', 16, 'ya', [0], [1, 2, 3, 4, 5], 'bir çaydanlık.'),
        _n('goril', 'Goril', 18, 'e', [4], [0, 1, 2, 3, 5, 6], 'bir goril.'),
        _n('tuk-tuk', 'Tuk tuk', 18, 'e', [0], [1, 2, 3, 4, 5], 'üç tekerli bir tuk tuk.'),
        _n('rakun', 'Rakun', 20, 'ye', [2], [0, 1, 3, 4, 5, 6], 'maskeli bir rakun.'),
        _n('monoray', 'Monoray', 20, 'ye', [2], [0, 1, 3, 4, 5], 'tek raylı bir tren.'),
        _n('kakadu', 'Kakadu', 22, 'ye', [2], [0, 1, 3, 4, 5, 6], 'tepelikli bir kakadu.'),
    ],
    'sayilarla-boyama': [
        _s('balon-baligi', 'Balon balığı', [3, 4, None, None, None, None], 'balon balığı.'),
        _s('kizilcik', 'Kızılcık', [None, 4, 1, 1, None], 'kırmızı kızılcık.'),
        _s('tuk-tuk', 'Tuk tuk', [3, None, None, 9, None, None], 'renkli tuk tuk.'),
        _s('kakadu', 'Kakadu', [None, 9, 9, 3, 9, None, 7], 'tepelikli kakadu.'),
        _s('hava-yastikli-tekne', 'Hava yastıklı tekne', [6, 9, 1, None, None], 'hava yastıklı tekne.'),
        _s('su-bisikleti', 'Deniz bisikleti', [6, 1, None, 3, None, None], 'deniz bisikleti.'),
        _s('rakun', 'Rakun', [7, 7, 7, 9, None, None, None], 'maskeli rakun.'),
        _s('guava', 'Guava', [4, None, None, 1, None], 'yeşil guava.'),
        _s('kardinal-kusu', 'Kardinal kuşu', [7, 1, 1, 1, None, None], 'kırmızı kuş.'),
        _s('buzkiran-gemi', 'Buzkıran gemi', [1, 9, None, None, 6, None], 'buzkıran gemi.'),
    ],
    'labirent': [
        _l('kostebek-havuca', 'Köstebek havuca', 'Köstebeği havuca götür.', 'kostebek', 'havuc', 7, 8, 91, 'Kolay'),
        _l('rakun-cilege', 'Rakun çileğe', 'Rakunu çileğe götür.', 'rakun', 'cilek', 7, 8, 92, 'Kolay'),
        _l('yusufcuk-nilufere', 'Yusufçuk nilüfere', 'Yusufçuğu nilüfere götür.', 'yusufcuk', 'nilufer', 9, 10, 93, 'Kolay'),
        _l('kakadu-ananasa', 'Kakadu ananasa', 'Kakaduyu ananasa götür.', 'kakadu', 'ananas', 9, 10, 94, 'Orta'),
        _l('cekirge-yoncaya', 'Çekirge yoncaya', 'Çekirgeyi yoncaya götür.', 'cekirge', 'yonca', 11, 12, 95, 'Orta'),
        _l('kayakci-tilki-kulubeye', 'Kayakçı tilki kulübeye', 'Tilkiyi kulübeye götür.', 'kayakci-tilki', 'kis-kulubesi', 11, 12, 96, 'Orta'),
        _l('kizakta-penguen-igloya', 'Kızakta penguen igloya', 'Pengueni igloya götür.', 'kizakta-penguen', 'iglo', 13, 14, 97, 'Zor'),
        _l('tuk-tuk-karpuza', 'Tuk tuk karpuza', 'Tuk tuku karpuza götür.', 'tuk-tuk', 'karpuz', 14, 15, 98, 'Zor'),
        _l('polis-dinozor-arabaya', 'Polis dinozor arabaya', 'Polis dinozoru arabasına götür.', 'polis-dinozor', 'polis-arabasi', 16, 17, 99, 'En zor'),
        _l('kaptan-dinozor-vapura', 'Kaptan dinozor vapura', 'Kaptan dinozoru vapura götür.', 'kaptan-dinozor', 'vapur', 18, 19, 100, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('vatoz', 'Vatoz', 'Vatozun', 'Kanat, benekler ve yüzgeç.'),
            ('balon-baligi', 'Balon balığı', 'Balığın', 'Dikenler, göz ve yüzgeç.'),
            ('yusufcuk', 'Yusufçuk', 'Yusufçuğun', 'Kanatlar ve göz.'),
            ('goril', 'Goril', 'Gorilin', 'Kulak, kol ve yüz.'),
            ('rakun', 'Rakun', 'Rakunun', 'Kulak, maske ve göz.'),
            ('greyfurt', 'Greyfurt', 'Greyfurdun', 'Kabuk ve dilimler.'),
            ('cicekli-semsiye', 'Çiçekli şemsiye', 'Şemsiyenin', 'Kenar, çiçekler ve damlalar.'),
            ('cicekli-cit', 'Çiçekli çit', 'Çitin', 'Tahtalar, çiçekler ve yapraklar.'),
            ('monoray', 'Monoray', 'Trenin', 'Cam, farlar ve tutucular.'),
            ('kus-yemligi', 'Kuş yemliği', 'Yemliğin', 'Çatı, kuş ve kar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('kakadu', 'Kakadu', '6 adımda kakadu.'), ('cekirge', 'Çekirge', '5 adımda çekirge.'),
            ('kostebek', 'Köstebek', '5 adımda köstebek.'), ('armadillo', 'Armadillo', '5 adımda armadillo.'),
            ('kayakci-tilki', 'Kayakçı tilki', '6 adımda tilki.'), ('tuk-tuk', 'Tuk tuk', '6 adımda tuk tuk.'),
            ('kardinal-kusu', 'Kardinal kuşu', '5 adımda kuş.'), ('solucan', 'Solucan', '5 adımda solucan.'),
            ('vatoz', 'Vatoz', '5 adımda vatoz.'), ('balon-baligi', 'Balon balığı', '5 adımda balon balığı.'),
        ]
    ],
}
