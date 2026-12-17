"""Günlük parti 13 (17 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim14  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-17'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {}

PARTI = {
    'hayvan-boyama': [
        _b('fil-yavrusu', 'Fil yavrusu', 'Fil yavrusunu boya. Kulakları kocaman!', 'Kocaman kulaklı, minik bir fil yavrusu.'),
        _b('bal-yiyen-ayi', 'Bal yiyen ayı', 'Ayıyı boya. Bal kavanozu kucağında!', 'Kucağında bal kavanozuyla oturan bir ayı.'),
        _b('ari-kovani', 'Arı kovanı', 'Kovanı boya. Arılar vızıldıyor!', 'Daldan sarkan, arılı bir kovan.'),
        _b('istiridye', 'İstiridye', 'İstiridyeyi boya. İçinde inci var!', 'Kumda açılmış, incili bir istiridye.'),
        _b('esek', 'Eşek', 'Eşeği boya. Kulakları upuzun!', 'Uzun kulaklı, sevimli bir eşek.'),
        _b('ordek-yavrusu', 'Ördek yavrusu', 'Ördek yavrusunu boya. Suda yüzüyor!', 'Suda yüzen, perçemli bir ördek yavrusu.'),
        _b('kirpi-ailesi', 'Kirpi ailesi', 'Kirpileri boya. Anne ve yavrusu!', 'Dikenli bir anne kirpi ve yavrusu.'),
        _b('yavru-kedi', 'Sepetteki kedi', 'Kediyi boya. Sepete saklanmış!', 'Sepetten başını uzatan yavru bir kedi.'),
        _b('kaplumbaga-yavrusu', 'Kaplumbağa yavrusu', 'Kaplumbağayı boya. Yumurtadan yeni çıktı!', 'Kumda yumurtadan yeni çıkmış bir kaplumbağa.'),
        _b('ahtapot-yavrusu', 'Ahtapot yavrusu', 'Ahtapotu boya. Sekiz kolu var!', 'Yanakları pembe, gülen bir ahtapot yavrusu.'),
    ],
    'kis-boyama': [
        _b('kizakli-ayi', 'Kızaklı ayı', 'Ayıyı boya. Kızakla kayıyor!', 'Atkılı, kızakla kayan bir ayı.'),
        _b('kayakci-penguen', 'Kayakçı penguen', 'Pengueni boya. Kayak yapıyor!', 'Bereli, kayak yapan bir penguen.'),
        _b('kardan-at', 'Kardan at', 'Kardan atı boya. Atkısı var!', 'Kardan yapılmış, atkılı bir at.'),
        _b('kar-yagan-sehir', 'Kar yağan şehir', 'Şehri boya. Kar yağıyor!', 'Kar altında binalar ve sokak lambası.'),
        _b('kis-piknigi', 'Kış pikniği', 'Pikniği boya. Sıcak içecek var!', 'Karda battaniye, sepet ve sıcak bir içecek.'),
        _b('buzda-balikci-kedi', 'Buzda balık tutan kedi', 'Kediyi boya. Buzda balık tutuyor!', 'Buzdaki delikten balık tutan bereli bir kedi.'),
        _b('kar-gozluklu-baykus', 'Kar gözlüklü baykuş', 'Baykuşu boya. Kar gözlüğü takmış!', 'Karlı dalda, kar gözlüklü bir baykuş.'),
        _b('elma-sekeri', 'Elma şekeri', 'Elma şekerini boya. Fiyonku var!', 'Çubukta, fiyonklu parlak bir elma şekeri.'),
        _b('kartopu-yapan-cocuk', 'Kartopu yapan çocuk', 'Çocuğu boya. Kocaman kartopu yapıyor!', 'Koca bir kartopunu yuvarlayan çocuk.'),
        _b('karli-posta-kutusu', 'Karlı posta kutusu', 'Posta kutusunu boya. Üstü karlı!', 'Üstü karla kaplı bir posta kutusu.'),
    ],
    'tasit-boyama': [
        _b('sirk-treni', 'Sirk treni', 'Sirk trenini boya. Vagonda aslan var!', 'Kafes vagonunda aslan taşıyan bir sirk treni.'),
        _b('posta-ucagi', 'Posta uçağı', 'Uçağı boya. Mektup taşıyor!', 'Etrafında mektuplar uçuşan bir posta uçağı.'),
        _b('kanal-teknesi', 'Kanal teknesi', 'Tekneyi boya. Üstü çiçekli!', 'Çatısı saksı çiçekli uzun bir kanal teknesi.'),
        _b('tren-istasyonu', 'Tren istasyonu', 'İstasyonu boya. Saati var!', 'Saatli, banklı küçük bir tren istasyonu.'),
        _b('havaalani-otobusu', 'Havalimanı otobüsü', 'Otobüsü boya. Önden bakıyoruz!', 'Önden görünen bir havalimanı otobüsü.'),
        _b('itfaiye-helikopteri', 'Yangın helikopteri', 'Helikopteri boya. Su taşıyor!', 'Kovasıyla yangına su taşıyan bir helikopter.'),
        _b('arazi-motosikleti', 'Arazi motosikleti', 'Motosikleti boya. Tepeden geçiyor!', 'Kasklı sürücüsüyle bir arazi motosikleti.'),
        _b('ilaclama-ucagi', 'Tarla uçağı', 'Uçağı boya. Tarlayı suluyor!', 'Çift kanatlı, tarlayı sulayan bir uçak.'),
        _b('troleybus', 'Troleybüs', 'Troleybüsü boya. Tellere bağlı!', 'Tellerden güç alan bir troleybüs.'),
        _b('ekmek-kamyoneti', 'Ekmek kamyoneti', 'Kamyoneti boya. Ekmek taşıyor!', 'Tepesinde kocaman ekmek olan bir kamyonet.'),
    ],
    'meyve-sebze-boyama': [
        _b('incir-agaci', 'İncir ağacı', 'İncir ağacını boya. Yaprakları geniş!', 'Geniş yapraklı, incirli bir ağaç.'),
        _b('nar-agaci', 'Nar ağacı', 'Nar ağacını boya. Narlar kıpkırmızı!', 'Saksıda taçlı narları olan bir ağaç.'),
        _b('kavun-dilimi', 'Kavun dilimi', 'Kavunu boya. Çekirdekleri ortada!', 'Tabakta bir kavun dilimi ve bütün kavun.'),
        _b('uzum-sepeti', 'Üzüm sepeti', 'Sepeti boya. Üzüm dolu!', 'Salkım salkım üzüm dolu bir sepet.'),
        _b('erik-dali', 'Erik dalı', 'Erikleri boya. Daldan sarkıyorlar!', 'Yapraklı daldan sarkan erikler.'),
        _b('sebze-sandigi', 'Sebze sandığı', 'Sandığı boya. Sebze dolu!', 'Lahana, pırasa, havuç ve domates dolu bir sandık.'),
        _b('pazar-tezgahi', 'Pazar tezgâhı', 'Tezgâhı boya. Tentesi çizgili!', 'Tenteli, meyve sebze dolu bir pazar tezgâhı.'),
        _b('meyve-kasesi', 'Meyve kâsesi', 'Kâseyi boya. Elma, portakal, muz!', 'Ayaklı kâsede elma, portakal ve muz.'),
        _b('limonata-standi', 'Limonata standı', 'Standı boya. Limonata satılıyor!', 'Sürahi ve bardaklı bir limonata standı.'),
        _b('cilek-tarlasi', 'Çilek tarlası', 'Çilekleri boya. Sıra sıra!', 'Sıra sıra çilek dolu bir tarla.'),
    ],
    'dinozor-boyama': [
        _b('hemsire-dinozor', 'Hemşire dinozor', 'Dinozoru boya. Yara bandı getiriyor!', 'Başlıklı, elinde yara bandıyla bir hemşire dinozor.'),
        _b('coban-dinozor', 'Çoban dinozor', 'Dinozoru boya. Koyunları güdüyor!', 'Değneğiyle koyun güden bir dinozor.'),
        _b('mimar-dinozor', 'Mimar dinozor', 'Dinozoru boya. Ev planı çiziyor!', 'Baretli, elinde planla bir mimar dinozor.'),
        _b('bilgisayarci-dinozor', 'Bilgisayarcı dinozor', 'Dinozoru boya. Bilgisayarda çalışıyor!', 'Masada bilgisayar başında bir dinozor.'),
        _b('sekerci-dinozor', 'Şekerci dinozor', 'Dinozoru boya. Lolipop satıyor!', 'Şeker dolu tezgâhın önünde lolipoplu bir dinozor.'),
        _b('bekci-dinozor', 'Gece bekçisi dinozor', 'Dinozoru boya. Feneri yanıyor!', 'Ay ışığında fenerli bir gece bekçisi dinozor.'),
        _b('oyuncakci-dinozor', 'Oyuncakçı dinozor', 'Dinozoru boya. Oyuncak ayı tutuyor!', 'Oyuncak rafının önünde bir dinozor.'),
        _b('gozlukcu-dinozor', 'Gözlükçü dinozor', 'Dinozoru boya. Gözlüğü var!', 'Göz tablosunun önünde gözlüklü bir dinozor.'),
        _b('oduncu-dinozor', 'Oduncu dinozor', 'Dinozoru boya. Odun kesiyor!', 'Baltasıyla kütüklerin yanında bir dinozor.'),
        _b('seramikci-dinozor', 'Seramikçi dinozor', 'Dinozoru boya. Çömlek yapıyor!', 'Çarkta çömlek yapan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('lavanta-tarlasi', 'Lavanta tarlası', 'Lavantaları boya. Mor olsun!', 'Ufka uzanan sıralarıyla bir lavanta tarlası.'),
        _b('nilufer-golu', 'Nilüfer gölü', 'Gölü boya. Nilüferler açmış!', 'Nilüferli, kurbağalı bir göl.'),
        _b('cicekli-mum', 'Çiçekli mum', 'Mumu boya. Dibinde çiçekler var!', 'Çiçeklerle çevrili bir mum.'),
        _b('cicekli-yastik', 'Çiçekli yastık', 'Yastığı boya. Ortasında büyük çiçek!', 'Püsküllü, çiçek desenli bir yastık.'),
        _b('cicekli-sandik', 'Çiçekli sandık', 'Sandığı boya. Kilidi var!', 'Kilitli, çiçek desenli bir sandık.'),
        _b('cicekli-ev', 'Çiçekli ev', 'Evi boya. Pencerelerde çiçek var!', 'Pencereleri saksı çiçekli bir ev.'),
        _b('cicekli-kopru', 'Çiçekli köprü', 'Köprüyü boya. Korkuluk çiçekli!', 'Dere üstünde çiçekli bir kemer köprü.'),
        _b('kelebekli-bahce', 'Kelebekli bahçe', 'Bahçeyi boya. Kelebekler uçuyor!', 'Çiçeklerin üstünde uçan kelebekler.'),
        _b('cicekli-tekne', 'Çiçekli tekne', 'Tekneyi boya. Çiçek taşıyor!', 'Çiçek yüklü, yelkenli bir tekne.'),
        _b('cicekli-cerceve', 'Çiçekli çerçeve', 'Çerçeveyi boya. Köşelerde çiçek!', 'Köşeleri çiçekli, içinde güneş olan bir çerçeve.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 126) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 129 else 2 if i < 133 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 129 else 1 if i < 133 else 2])
        for i in range(126, 136)
    ],
    'noktalari-birlestir': [
        _n('nar-agaci', 'Nar ağacı', 12, 'ye', [0], [1, 2, 3], 'bir nar ağacı.'),
        _n('elma-sekeri', 'Elma şekeri', 14, 'e', [2], [1, 3, 4, 5, 6], 'bir elma şekeri.'),
        _n('ordek-yavrusu', 'Ördek yavrusu', 14, 'e', [1], [2, 3, 4, 5, 6], 'bir ördek yavrusu.'),
        _n('uzum-sepeti', 'Üzüm sepeti', 16, 'ya', [0], [1, 2, 3, 4], 'bir üzüm sepeti.'),
        _n('cicekli-mum', 'Çiçekli mum', 16, 'ya', [1], [0, 2, 3, 4, 5], 'çiçekli bir mum.'),
        _n('bal-yiyen-ayi', 'Bal yiyen ayı', 18, 'e', [2], [1, 3, 4, 5, 6, 7, 8, 9], 'bal yiyen bir ayı.'),
        _n('esek', 'Eşek', 18, 'e', [3], [1, 2, 4, 5, 6, 7], 'bir eşek.'),
        _n('havaalani-otobusu', 'Havalimanı otobüsü', 20, 'ye', [2], [1, 3, 4, 5, 6], 'bir havalimanı otobüsü.'),
        _n('troleybus', 'Troleybüs', 20, 'ye', [3], [4, 5, 6], 'bir troleybüs.'),
        _n('kardan-at', 'Kardan at', 22, 'ye', [2], [1, 3, 4, 5, 6, 7], 'bir kardan at.'),
    ],
    'sayilarla-boyama': [
        _s('havaalani-otobusu', 'Havalimanı otobüsü', [None, None, 2, 9, None, None, None], 'havalimanı otobüsü.'),
        _s('troleybus', 'Troleybüs', [None, None, None, 3, 9, None, None], 'troleybüs.'),
        _s('ekmek-kamyoneti', 'Ekmek kamyoneti', [None, None, 5, 3, 9, None, 7], 'ekmek kamyoneti.'),
        _s('nar-agaci', 'Nar ağacı', [7, None, None, 1, None], 'nar ağacı.'),
        _s('cicekli-ev', 'Çiçekli ev', [2, 1, 7, 9, None, None, None], 'çiçekli ev.'),
        _s('cicekli-yastik', 'Çiçekli yastık', [8, None, 6, None, None], 'çiçekli yastık.'),
        _s('cicekli-sandik', 'Çiçekli sandık', [7, 5, None, None, None, None], 'çiçekli sandık.'),
        _s('kar-gozluklu-baykus', 'Kar gözlüklü baykuş', [None, 7, 2, None, None, None, None, None], 'kar gözlüklü baykuş.'),
        _s('tren-istasyonu', 'Tren istasyonu', [None, 1, 7, None, 3, None, None], 'tren istasyonu.'),
        _s('cicekli-tekne', 'Çiçekli tekne', [3, 1, None, 2, None, None], 'çiçekli tekne.'),
    ],
    'labirent': [
        _l('yavru-kedi-kediye', 'Yavru kedi anneye', 'Yavru kediyi annesine götür.', 'yavru-kedi', 'kedi', 7, 8, 151, 'Kolay'),
        _l('bal-yiyen-ayi-kovana', 'Bal yiyen ayı kovana', 'Ayıyı arı kovanına götür.', 'bal-yiyen-ayi', 'ari-kovani', 7, 8, 152, 'Kolay'),
        _l('kirpi-ailesi-mantara', 'Kirpiler mantara', 'Kirpileri mantara götür.', 'kirpi-ailesi', 'mantar', 9, 10, 153, 'Kolay'),
        _l('ahtapot-yavrusu-istiridyeye', 'Ahtapot istiridyeye', 'Ahtapot yavrusunu istiridyeye götür.', 'ahtapot-yavrusu', 'istiridye', 9, 10, 154, 'Orta'),
        _l('kayakci-penguen-igloya', 'Kayakçı penguen igloya', 'Kayakçı pengueni igloya götür.', 'kayakci-penguen', 'iglo', 11, 12, 155, 'Orta'),
        _l('kizakli-ayi-karli-eve', 'Kızaklı ayı karlı eve', 'Kızaklı ayıyı karlı eve götür.', 'kizakli-ayi', 'karli-ev', 11, 12, 156, 'Orta'),
        _l('ekmek-kamyoneti-pazara', 'Ekmek kamyoneti pazara', 'Ekmek kamyonetini pazar tezgâhına götür.', 'ekmek-kamyoneti', 'pazar-tezgahi', 13, 14, 157, 'Zor'),
        _l('posta-ucagi-posta-kutusuna', 'Posta uçağı posta kutusuna', 'Posta uçağını posta kutusuna götür.', 'posta-ucagi', 'karli-posta-kutusu', 14, 15, 158, 'Zor'),
        _l('coban-dinozor-dinozor-yuvasina', 'Çoban dinozor yuvaya', 'Çoban dinozoru dinozor yuvasına götür.', 'coban-dinozor', 'dinozor-yuvasi', 16, 17, 159, 'En zor'),
        _l('oyuncakci-dinozor-okul-otobusune', 'Oyuncakçı dinozor okul otobüsüne', 'Oyuncakçı dinozoru okul otobüsüne götür.', 'oyuncakci-dinozor', 'okul-otobusu', 18, 19, 160, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('ari-kovani', 'Arı kovanı', 'Kovanın', 'Halkalar ve arılar.'),
            ('istiridye', 'İstiridye', 'İstiridyenin', 'Kabuk ve çizgiler.'),
            ('elma-sekeri', 'Elma şekeri', 'Elma şekerinin', 'Elma, yaprak ve fiyonk.'),
            ('karli-posta-kutusu', 'Karlı posta kutusu', 'Posta kutusunun', 'Kutu, kar ve direk.'),
            ('tren-istasyonu', 'Tren istasyonu', 'İstasyonun', 'Çatı, pencere ve bank.'),
            ('havaalani-otobusu', 'Havalimanı otobüsü', 'Otobüsün', 'Cam, far ve teker.'),
            ('meyve-kasesi', 'Meyve kâsesi', 'Kâsenin', 'Kâse ve meyveler.'),
            ('limonata-standi', 'Limonata standı', 'Standın', 'Tente, direk ve bardak.'),
            ('cicekli-mum', 'Çiçekli mum', 'Mumun', 'Mum, alev ve çiçekler.'),
            ('cicekli-cerceve', 'Çiçekli çerçeve', 'Çerçevenin', 'Köşe çiçekleri ve yüz.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('fil-yavrusu', 'Fil yavrusu', 'fil yavrusu'), ('ordek-yavrusu', 'Ördek yavrusu', 'ördek yavrusu'),
            ('kardan-at', 'Kardan at', 'kardan at'), ('kar-gozluklu-baykus', 'Kar gözlüklü baykuş', 'kar gözlüklü baykuş'),
            ('troleybus', 'Troleybüs', 'troleybüs'), ('arazi-motosikleti', 'Arazi motosikleti', 'arazi motosikleti'),
            ('nar-agaci', 'Nar ağacı', 'nar ağacı'), ('erik-dali', 'Erik dalı', 'erik dalı'),
            ('incir-agaci', 'İncir ağacı', 'incir ağacı'), ('cicekli-ev', 'Çiçekli ev', 'çiçekli ev'),
        ]
    ],
}
