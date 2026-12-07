"""Günlük parti 3 (7 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim4  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-07'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


PARTI = {
    'hayvan-boyama': [
        _b('zebra', 'Zebra', 'Zebrayı boya. Çizgilerini unutma!', 'Çizgili, yeleli bir zebra.'),
        _b('panda', 'Panda', 'Pandayı boya. Gözleri siyah!', 'Oturan, tombul bir panda.'),
        _b('kanguru', 'Kanguru', 'Kanguruyu boya. Kesesi var!', 'Keseli, uzun kuyruklu bir kanguru.'),
        _b('deve', 'Deve', 'Deveyi boya. Kaç hörgücü var?', 'İki hörgüçlü, uzun boyunlu bir deve.'),
        _b('keci', 'Keçi', 'Keçiyi boya. Sakalı var!', 'Boynuzlu, sakallı bir keçi.'),
        _b('yunus', 'Yunus', 'Yunusu boya. Sudan zıplıyor!', 'Sudan zıplayan bir yunus.'),
        _b('papagan', 'Papağan', 'Papağanı boya. Çok renkli olsun!', 'Dalda oturan, iri gagalı bir papağan.'),
        _b('flamingo', 'Flamingo', 'Flamingoyu boya. Pembe mi?', 'Tek ayak üstünde duran bir flamingo.'),
        _b('ugur-bocegi', 'Uğur böceği', 'Uğur böceğini boya. Beneklerini say!', 'Benekli, antenli bir uğur böceği.'),
        _b('tavus-kusu', 'Tavus kuşu', 'Tavus kuşunu boya. Kuyruğu açık!', 'Kuyruğunu açmış bir tavus kuşu.'),
    ],
    'kis-boyama': [
        _b('yun-corap', 'Yün çorap', 'Çorabı boya. Kalbi ne renk?', 'Kalpli, desenli bir yün çorap.'),
        _b('kar-kuregi', 'Kar küreği', 'Küreği boya. Karı temizle!', 'Kar yığınlarının yanında bir kürek.'),
        _b('fok', 'Fok', 'Foku boya. Burnunda top var!', 'Burnunda top tutan bir fok.'),
        _b('kutup-tilkisi', 'Kutup tilkisi', 'Kutup tilkisini boya.', 'Kıvrılıp yatan bir kutup tilkisi.'),
        _b('kis-kulubesi', 'Kış kulübesi', 'Kulübeyi boya. Bacası tütüyor!', 'Kütükten yapılmış, bacası tüten bir kulübe.'),
        _b('mum', 'Mum', 'Mumu boya. Alevi sıcak!', 'Tabakta yanan bir mum.'),
        _b('kazak', 'Kazak', 'Kazağı boya. Bir desen yap!', 'Kar tanesi desenli bir kazak.'),
        _b('kardan-kale', 'Kardan kale', 'Kaleyi boya. Bayrakları var!', 'İki kuleli, bayraklı bir kardan kale.'),
        _b('sicak-corba', 'Sıcak çorba', 'Çorbayı boya. Dumanı tütüyor!', 'Buharı tüten bir kase çorba.'),
        _b('ziller', 'Ziller', 'Zilleri boya. Kurdelesi var!', 'Kurdeleli iki zil.'),
    ],
    'tasit-boyama': [
        _b('uzay-mekigi', 'Uzay mekiği', 'Uzay mekiğini boya. Uzaya gidiyor!', 'Kanatlı, uzaya giden bir mekik.'),
        _b('balikci-teknesi', 'Balıkçı teknesi', 'Tekneyi boya. Ağı da var!', 'Ağlı, kabinli bir balıkçı teknesi.'),
        _b('forklift', 'Forklift', 'Forklifti boya. Kutu taşıyor!', 'Kutu kaldıran bir forklift.'),
        _b('beton-mikseri', 'Beton mikseri', 'Mikseri boya. Tamburu dönüyor!', 'Dönen tamburlu bir beton mikseri.'),
        _b('vinc', 'Vinç', 'Vinci boya. Yük kaldırıyor!', 'Yük kaldıran uzun bir vinç.'),
        _b('scooter', 'Scooter', 'Scooterı boya.', 'İki tekerli bir scooter.'),
        _b('fayton', 'Fayton', 'Faytonu boya. Masaldaki gibi!', 'Fenerli, büyük tekerli bir fayton.'),
        _b('zeplin', 'Zeplin', 'Zeplini boya. Bulutların üstünde!', 'Bulutların üstünde uçan bir zeplin.'),
        _b('cekici', 'Çekici', 'Çekiciyi boya. Kancası var!', 'Kancalı, lambalı bir çekici.'),
        _b('jet-ski', 'Jet ski', 'Jet skiyi boya. Suda hızlı!', 'Suda giden bir jet ski.'),
    ],
    'meyve-sebze-boyama': [
        _b('hindistan-cevizi', 'Hindistan cevizi', 'Hindistan cevizini boya.', 'Bütün ve yarım iki hindistan cevizi.'),
        _b('kivi', 'Kivi', 'Kiviyi boya. İçi yeşil!', 'Tüylü bir kivi ve bir dilim.'),
        _b('incir', 'İncir', 'İnciri boya. Mor mu olsun?', 'Yapraklı, saplı bir incir.'),
        _b('mango', 'Mango', 'Mangoyu boya.', 'Yapraklı, sulu bir mango.'),
        _b('lahana', 'Lahana', 'Lahanayı boya. Yaprakları çok!', 'Yaprakları açılmış bir lahana.'),
        _b('sarimsak', 'Sarımsak', 'Sarımsağı boya.', 'Bir baş sarımsak ve bir diş.'),
        _b('ahududu', 'Ahududu', 'Ahududuyu boya. Taneleri say!', 'Tane tane bir ahududu.'),
        _b('kestane', 'Kestane', 'Kestaneleri boya.', 'Dikenli kabuğunda ve dışında kestaneler.'),
        _b('ayva', 'Ayva', 'Ayvayı boya. Sarı mı olsun?', 'Yapraklı, iri bir ayva.'),
        _b('fasulye', 'Fasulye', 'Fasulyeleri boya. Yeşil mi?', 'Üç taze fasulye ve taneler.'),
    ],
    'dinozor-boyama': [
        _b('dinozor-iskeleti', 'Dinozor iskeleti', 'İskeleti boya. Müzede duruyor!', 'Müzede duran bir dinozor iskeleti.'),
        _b('kaykayli-dinozor', 'Kaykaylı dinozor', 'Dinozoru boya. Kaykay yapıyor!', 'Kaykayla kayan bir dinozor.'),
        _b('toplu-dinozor', 'Toplu dinozor', 'Dinozoru boya. Topa vuruyor!', 'Topa vuran futbolcu bir dinozor.'),
        _b('kitap-okuyan-dinozor', 'Kitap okuyan dinozor', 'Dinozoru boya. Kitap okuyor!', 'Oturup kitap okuyan bir dinozor.'),
        _b('dondurmali-dinozor', 'Dondurmalı dinozor', 'Dinozoru boya. Dondurması var!', 'Külah dondurma tutan bir dinozor.'),
        _b('parti-sapkali-dinozor', 'Parti şapkalı dinozor', 'Dinozoru boya. Parti var!', 'Parti şapkalı, konfetili bir dinozor.'),
        _b('ucurtmali-dinozor', 'Uçurtmalı dinozor', 'Dinozoru boya. Uçurtma uçuruyor!', 'Uçurtma uçuran bir dinozor.'),
        _b('simitli-dinozor', 'Simitli dinozor', 'Dinozoru boya. Denizde yüzüyor!', 'Can simidiyle yüzen bir dinozor.'),
        _b('astronot-dinozor', 'Astronot dinozor', 'Dinozoru boya. Uzayda!', 'Kasklı, uzayda bir astronot dinozor.'),
        _b('bahcivan-dinozor', 'Bahçıvan dinozor', 'Dinozoru boya. Çiçek suluyor!', 'Çiçek sulayan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('susen', 'Süsen', 'Süseni boya. Mor olsun mu?', 'Sarkık yapraklı bir süsen.'),
        _b('manolya', 'Manolya', 'Manolyayı boya.', 'Dalda açmış bir manolya.'),
        _b('yasemin', 'Yasemin', 'Yasemini boya. Çiçekleri minik!', 'Minik çiçekli bir yasemin dalı.'),
        _b('cuha-cicegi', 'Çuha çiçeği', 'Çuha çiçeklerini boya.', 'Üç çiçekli bir çuha çiçeği.'),
        _b('kalla', 'Gala çiçeği', 'Gala çiçeğini boya.', 'Kıvrık yapraklı bir gala çiçeği.'),
        _b('yildiz-cicegi', 'Yıldız çiçeği', 'Yıldız çiçeğini boya.', 'Sivri yapraklı bir yıldız çiçeği.'),
        _b('cicekli-vazo', 'Çiçekli vazo', 'Vazoyu ve çiçekleri boya.', 'Beş çiçekli bir vazo.'),
        _b('sardunya', 'Sardunya', 'Sardunyayı boya. Saksıda!', 'Saksıda çiçek kümeli bir sardunya.'),
        _b('cicek-sepeti', 'Çiçek sepeti', 'Sepeti boya. Çiçekler dolu!', 'Çiçeklerle dolu bir sepet.'),
        _b('sulama-kabi', 'Sulama kabı', 'Sulama kabını boya. Laleleri sula!', 'Kalpli bir sulama kabı ve laleler.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 26) % 3],
         ('mandala', (i + 1000 if i in (27, 34) else i, 1 if i < 29 else 2 if i < 33 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 29 else 1 if i < 33 else 2])
        for i in range(26, 36)
    ],
    'noktalari-birlestir': [
        _n('mango', 'Mango', 12, 'ye', [0, 1], [2, 3], 'yapraklı bir mango.'),
        _n('yunus', 'Yunus', 14, 'e', [0, 1, 2], [3], 'zıplayan bir yunus.'),
        _n('ayva', 'Ayva', 16, 'ya', [0], [1, 2, 3], 'iri bir ayva.'),
        _n('incir', 'İncir', 16, 'ya', [0, 1], [2, 3], 'yapraklı bir incir.'),
        _n('fok', 'Fok', 18, 'e', [1, 2], [3, 4], 'top tutan bir fok.'),
        _n('mum', 'Mum', 18, 'e', [0, 1], [2, 3, 4, 5], 'yanan bir mum.'),
        _n('zeplin', 'Zeplin', 20, 'ye', [0, 1], [2, 3, 4], 'uçan bir zeplin.'),
        _n('kalla', 'Gala çiçeği', 20, 'ye', [0, 1], [2, 3], 'kıvrık bir gala çiçeği.'),
        _n('kazak', 'Kazak', 22, 'ye', [0], [1, 2, 3], 'desenli bir kazak.'),
        _n('kutup-tilkisi', 'Kutup tilkisi', 24, 'e', [0, 1, 2, 3], [4, 5], 'yatan bir kutup tilkisi.'),
    ],
    'sayilarla-boyama': [
        _s('mango', 'Mango', [5, 4, None, None], 'sulu mango.'),
        _s('kazak', 'Kazak', [1, 2, None, None], 'yakalı kazak.'),
        _s('ziller', 'Ziller', [None, 2, 2, 1, None], 'kurdeleli ziller.'),
        _s('flamingo', 'Flamingo', [None, 8, 6, None, 8, None], 'pembe flamingo.'),
        _s('ugur-bocegi', 'Uğur böceği', [None, None, 7, 1, 7, None], 'benekli uğur böceği.'),
        _s('yun-corap', 'Yün çorap', [1, 2, 3, None], 'kalpli çorap.'),
        _s('forklift', 'Forklift', [None, 7, 2, 9, None], 'kutulu forklift.'),
        _s('kis-kulubesi', 'Kış kulübesi', [1, 7, None, 1, 5, 9, None], 'karlı kulübe.'),
        _s('sardunya', 'Sardunya', [None, 4, 5, None], 'saksıda sardunya.'),
        _s('papagan', 'Papağan', [3, None, 1, 4, 1, 2, None, None], 'renkli papağan.'),
    ],
    'labirent': [
        ('keci-lahanaya', 'Keçi lahanaya', 'Keçiyi lahanaya götür.', ('labirent', ('keci', 'lahana', 7, 8, 51)), 'Kolay: 7×8 kare.'),
        ('ugur-bocegi-papatyaya', 'Uğur böceği papatyaya', 'Uğur böceğini papatyaya götür.', ('labirent', ('ugur-bocegi', 'papatya', 7, 8, 52)), 'Kolay: 7×8 kare.'),
        ('fok-baliga', 'Fok balığa', 'Foku balığa götür.', ('labirent', ('fok', 'balik', 9, 10, 53)), 'Kolay: 9×10 kare.'),
        ('papagan-mangoya', 'Papağan mangoya', 'Papağanı mangoya götür.', ('labirent', ('papagan', 'mango', 9, 10, 54)), 'Orta: 9×10 kare.'),
        ('deve-kaktuse', 'Deve kaktüse', 'Deveyi kaktüse götür.', ('labirent', ('deve', 'kaktus', 11, 12, 55)), 'Orta: 11×12 kare.'),
        ('kutup-tilkisi-kulubeye', 'Kutup tilkisi kulübeye', 'Kutup tilkisini kulübeye götür.', ('labirent', ('kutup-tilkisi', 'kis-kulubesi', 11, 12, 56)), 'Orta: 11×12 kare.'),
        ('cekici-arabaya', 'Çekici arabaya', 'Çekiciyi arabaya götür.', ('labirent', ('cekici', 'araba', 13, 14, 57)), 'Zor: 13×14 kare.'),
        ('forklift-hediyeye', 'Forklift hediyeye', 'Forklifti hediyeye götür.', ('labirent', ('forklift', 'hediye', 14, 15, 58)), 'Zor: 14×15 kare.'),
        ('astronot-dinozor-rokete', 'Astronot dinozor rokete', 'Astronot dinozoru rokete götür.', ('labirent', ('astronot-dinozor', 'roket', 16, 17, 59)), 'En zor: 16×17 kare.'),
        ('jet-ski-vapura', 'Jet ski vapura', 'Jet skiyi vapura götür.', ('labirent', ('jet-ski', 'vapur', 18, 19, 60)), 'En zor: 18×19 kare.'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('ziller', 'Ziller', 'Zillerin', 'Çan, kurdele ve parıltı.'),
            ('ugur-bocegi', 'Uğur böceği', 'Uğur böceğinin', 'Benekler, bacaklar ve anten.'),
            ('kazak', 'Kazak', 'Kazağın', 'Kol, yaka ve desen.'),
            ('mum', 'Mum', 'Mumun', 'Alev ve eriyen damlalar.'),
            ('kardan-kale', 'Kardan kale', 'Kalenin', 'Kule, bayrak ve kapı.'),
            ('uzay-mekigi', 'Uzay mekiği', 'Mekiğin', 'Kanat, cam ve yıldızlar.'),
            ('sicak-corba', 'Sıcak çorba', 'Kasenin', 'Kase, buhar ve desen.'),
            ('lahana', 'Lahana', 'Lahananın', 'Yapraklar ve damarlar.'),
            ('yildiz-cicegi', 'Yıldız çiçeği', 'Çiçeğin', 'Sivri yapraklar ve göbek.'),
            ('cuha-cicegi', 'Çuha çiçeği', 'Çuha çiçeğinin', 'Çiçekler ve yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('panda', 'Panda', '6 adımda panda.'), ('yunus', 'Yunus', '5 adımda yunus.'),
            ('papagan', 'Papağan', '6 adımda papağan.'), ('fok', 'Fok', '5 adımda fok.'),
            ('deve', 'Deve', '5 adımda deve.'), ('ugur-bocegi', 'Uğur böceği', '5 adımda uğur böceği.'),
            ('tavus-kusu', 'Tavus kuşu', '5 adımda tavus kuşu.'), ('forklift', 'Forklift', '5 adımda forklift.'),
            ('kitap-okuyan-dinozor', 'Kitap okuyan dinozor', '5 adımda dinozor.'), ('sardunya', 'Sardunya', '4 adımda sardunya.'),
        ]
    ],
}
