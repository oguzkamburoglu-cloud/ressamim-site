"""Günlük parti 10 (14 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim11  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-14'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {98: 1098, 100: 1100}

PARTI = {
    'hayvan-boyama': [
        _b('ornitorenk', 'Ornitorenk', 'Ornitorengi boya. Gagası ördek gibi!', 'Ördek gagalı, kunduz kuyruklu bir ornitorenk.'),
        _b('alpaka', 'Alpaka', 'Alpakayı boya. Yünü kabarık!', 'Kabarık yünlü, uzun boyunlu bir alpaka.'),
        _b('hindi', 'Hindi', 'Hindiyi boya. Kuyruğu yelpaze gibi!', 'Kuyruğunu yelpaze gibi açmış bir hindi.'),
        _b('kirlangic', 'Kırlangıç', 'Kırlangıcı boya. Kuyruğu çatal!', 'Tele konmak üzere olan çatal kuyruklu bir kırlangıç.'),
        _b('okapi', 'Okapi', 'Okapiyi boya. Bacakları çizgili!', 'Bacakları zebra gibi çizgili bir okapi.'),
        _b('deniz-aslani', 'Deniz aslanı', 'Deniz aslanını boya. Burnunda top var!', 'Burnunda top tutan bir deniz aslanı.'),
        _b('kirkayak', 'Kırkayak', 'Kırkayağı boya. Bacakları çok!', 'Gülümseyen, çok bacaklı bir kırkayak.'),
        _b('cita', 'Çita', 'Çitayı boya. Benekleri var!', 'Benekli, uzun bacaklı bir çita.'),
        _b('semender', 'Semender', 'Semenderi boya. Benekleri var!', 'Benekli sırtıyla bir semender.'),
        _b('mirket', 'Mirket', 'Mirketi boya. Dimdik duruyor!', 'Arka ayakları üstünde dimdik duran bir mirket.'),
    ],
    'kis-boyama': [
        _b('kardan-robot', 'Kardan robot', 'Kardan robotu boya. Antenleri var!', 'Kardan yapılmış, antenli bir robot.'),
        _b('kizakta-cocuk', 'Kızakla kayan çocuk', 'Çocuğu boya. Kızakla kayıyor!', 'Karlı yamaçtan kızakla kayan bir çocuk.'),
        _b('karli-kopru', 'Karlı köprü', 'Köprüyü boya. Üstü kar dolu!', 'Donmuş derenin üstünde karlı bir köprü.'),
        _b('kardan-tirtil', 'Kardan tırtıl', 'Kardan tırtılı boya. Atkısı var!', 'Kar toplarından yapılmış, atkılı bir tırtıl.'),
        _b('yilbasi-treni', 'Yılbaşı treni', 'Treni boya. Vagonlar hediye dolu!', 'Vagonları hediye dolu bir yılbaşı treni.'),
        _b('kartopu-savasi', 'Kartopu oyunu', 'Çocukları boya. Kartopu oynuyorlar!', 'Kar siperlerinin arkasında kartopu oynayan iki çocuk.'),
        _b('kardan-kopek', 'Kardan köpek', 'Kardan köpeği boya. Kulakları uzun!', 'Kardan yapılmış, atkılı bir köpek.'),
        _b('buz-sarayi', 'Buz sarayı', 'Buz sarayını boya. Kuleleri var!', 'Kuleli, yıldızlı bir buz sarayı.'),
        _b('kardan-fil', 'Kardan fil', 'Kardan fili boya. Beresi var!', 'Kardan yapılmış, bereli bir fil.'),
        _b('kar-semsiyesi', 'Kar altında şemsiye', 'Şemsiyeyi boya. Kar yağıyor!', 'Kar yağarken şemsiye tutan bir çocuk.'),
    ],
    'tasit-boyama': [
        _b('parasut', 'Paraşüt', 'Paraşütü boya. Yavaşça iniyor!', 'Paraşütle yavaşça inen bir çocuk.'),
        _b('yelken-sorfu', 'Rüzgâr sörfü', 'Sörf tahtasını boya. Yelkeni var!', 'Yelkenli bir sörf tahtası ve sörfçüsü.'),
        _b('kurtarma-botu', 'Kurtarma botu', 'Botu boya. Can simitleri var!', 'Can simitli bir kurtarma botu.'),
        _b('uzay-kapsulu', 'Uzay kapsülü', 'Kapsülü boya. Uzaya gidiyor!', 'Yıldızların arasında bir uzay kapsülü.'),
        _b('ucan-araba', 'Uçan araba', 'Uçan arabayı boya. Havada gidiyor!', 'Bulutların üstünde uçan bir araba.'),
        _b('kum-arabasi', 'Kum arabası', 'Kum arabasını boya. Tekerleri büyük!', 'Kum tepesinde iri tekerlekli bir araba.'),
        _b('yemek-kamyonu', 'Yemek kamyonu', 'Yemek kamyonunu boya. Penceresi açık!', 'Tenteli, servis pencereli bir yemek kamyonu.'),
        _b('bagaj-arabasi', 'Bagaj arabası', 'Bagaj arabasını boya. Valizleri taşıyor!', 'Havalimanında valiz taşıyan bir araç.'),
        _b('oyuncak-tren', 'Oyuncak tren', 'Oyuncak treni boya. Halıda gidiyor!', 'Halının üstünde küçük bir oyuncak tren.'),
        _b('tekerlekli-paten', 'Tekerlekli paten', 'Pateni boya. Dört tekeri var!', 'Yıldızlı, dört tekerlekli bir paten.'),
    ],
    'meyve-sebze-boyama': [
        _b('seker-kamisi', 'Şeker kamışı', 'Şeker kamışlarını boya. Boyları uzun!', 'Boğum boğum, uzun şeker kamışları.'),
        _b('meyve-sisi', 'Meyve şişi', 'Meyve şişini boya. Her meyve ayrı renk!', 'Şişe dizili renk renk meyveler.'),
        _b('feslegen', 'Fesleğen', 'Fesleğeni boya. Yaprakları yeşil!', 'Saksıda büyüyen bir fesleğen.'),
        _b('biberiye', 'Biberiye', 'Biberiyeyi boya. Yaprakları iğne gibi!', 'Saksıda iğne yapraklı bir biberiye.'),
        _b('rambutan', 'Rambutan', 'Rambutanı boya. Tüyleri var!', 'Tüylü kabuklu rambutan ve açılmış hâli.'),
        _b('sebze-bahcesi', 'Sebze bahçesi', 'Bahçeyi boya. Korkuluk bekliyor!', 'Havuç, lahana ve bostan korkuluğuyla bir bahçe.'),
        _b('domates-fidesi', 'Domates fidesi', 'Fideyi boya. Domatesler kırmızı!', 'Saksıda domates veren bir fide.'),
        _b('adacayi', 'Adaçayı', 'Adaçayını boya. Yaprakları yumuşak!', 'Kasede büyüyen bir adaçayı.'),
        _b('meyve-sandigi', 'Meyve kasası', 'Kasayı boya. Meyve dolu!', 'Meyve dolu tahta bir kasa.'),
        _b('kabak-cicegi', 'Kabak çiçeği', 'Kabağı boya. Çiçeği sarı!', 'Yaprağı ve sarı çiçeğiyle bir kabak.'),
    ],
    'dinozor-boyama': [
        _b('heykeltiras-dinozor', 'Heykeltıraş dinozor', 'Dinozoru boya. Heykel yapıyor!', 'Taştan heykel yontan bir dinozor.'),
        _b('makinist-dinozor', 'Makinist dinozor', 'Dinozoru boya. Treni sürüyor!', 'Kasketiyle tren süren bir dinozor.'),
        _b('supurgeci-dinozor', 'Süpürgeci dinozor', 'Dinozoru boya. Yaprakları süpürüyor!', 'Yaprakları süpüren bir dinozor.'),
        _b('hokkabaz-dinozor', 'Hokkabaz dinozor', 'Dinozoru boya. Top çeviriyor!', 'Külah şapkalı, top çeviren bir dinozor.'),
        _b('tamirci-dinozor', 'Tamirci dinozor', 'Dinozoru boya. Arabayı tamir ediyor!', 'Anahtarıyla araba tamir eden bir dinozor.'),
        _b('arici-dinozor', 'Arıcı dinozor', 'Dinozoru boya. Bal topluyor!', 'Kovanın yanında bal kavanozlu bir dinozor.'),
        _b('yazar-dinozor', 'Yazar dinozor', 'Dinozoru boya. Hikâye yazıyor!', 'Masasında hikâye yazan bir dinozor.'),
        _b('boyaci-dinozor', 'Boyacı dinozor', 'Dinozoru boya. Duvarı boyuyor!', 'Rulo fırçayla duvar boyayan bir dinozor.'),
        _b('jimnastikci-dinozor', 'Jimnastikçi dinozor', 'Dinozoru boya. Zıplıyor!', 'Kurdeleyle zıplayan bir dinozor.'),
        _b('pizzaci-dinozor', 'Pizzacı dinozor', 'Dinozoru boya. Pizza pişiriyor!', 'Fırının önünde pizza pişiren bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('unutmabeni', 'Unutmabeni', 'Unutmabeni çiçeklerini boya. Minicikler!', 'Minicik beş yapraklı unutmabeni çiçekleri.'),
        _b('peygamber-cicegi', 'Peygamber çiçeği', 'Çiçeği boya. Yaprakları dişli!', 'Dişli yapraklı bir peygamber çiçeği.'),
        _b('ihlamur-cicegi', 'Ihlamur çiçeği', 'Ihlamuru boya. Çiçekleri sarkıyor!', 'Daldan sarkan ıhlamur çiçekleri.'),
        _b('kina-cicegi', 'Kına çiçeği', 'Kına çiçeğini boya. Saksıda!', 'Saksıda açmış kına çiçekleri.'),
        _b('portakal-cicegi', 'Portakal çiçeği', 'Portakal çiçeklerini boya. Beyaz olsun!', 'Dalda beyaz portakal çiçekleri ve bir portakal.'),
        _b('yuksuk-otu', 'Yüksük otu', 'Yüksük otunu boya. Çiçekleri çan gibi!', 'Sapı boyunca çan gibi çiçekleri olan bir bitki.'),
        _b('cicekli-balkon', 'Çiçekli balkon', 'Balkonu boya. Saksılar çiçek dolu!', 'Saksıları çiçek dolu bir balkon.'),
        _b('cicekli-canta', 'Çiçekli çanta', 'Çantayı boya. Çiçek desenli!', 'Çiçek desenli bir el çantası.'),
        _b('cicek-kolye', 'Çiçek kolye', 'Kolyeyi boya. Çiçeklerden yapılmış!', 'Çiçeklerden yapılmış bir kolye.'),
        _b('cicekli-tren', 'Çiçekli tren', 'Treni boya. Vagonlar çiçek dolu!', 'Vagonları çiçek dolu bir tren.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 96) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 99 else 2 if i < 103 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 99 else 1 if i < 103 else 2])
        for i in range(96, 106)
    ],
    'noktalari-birlestir': [
        _n('rambutan', 'Rambutan', 12, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir rambutan.'),
        _n('kardan-fil', 'Kardan fil', 14, 'e', [4], [0, 1, 2, 3, 5, 6], 'kardan bir fil.'),
        _n('mirket', 'Mirket', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir mirket.'),
        _n('cicekli-canta', 'Çiçekli çanta', 16, 'ya', [1], [0, 2, 3, 4], 'çiçekli bir çanta.'),
        _n('uzay-kapsulu', 'Uzay kapsülü', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir uzay kapsülü.'),
        _n('kardan-kopek', 'Kardan köpek', 18, 'e', [5], [0, 1, 2, 3, 4, 6, 7], 'kardan bir köpek.'),
        _n('deniz-aslani', 'Deniz aslanı', 18, 'e', [3], [0, 1, 2, 4, 5, 6, 7], 'bir deniz aslanı.'),
        _n('yemek-kamyonu', 'Yemek kamyonu', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'bir yemek kamyonu.'),
        _n('tekerlekli-paten', 'Tekerlekli paten', 20, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir tekerlekli paten.'),
        _n('alpaka', 'Alpaka', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir alpaka.'),
    ],
    'sayilarla-boyama': [
        _s('cita', 'Çita', [None, None, 2, 5, None, None, None], 'sarı çita.'),
        _s('kardan-robot', 'Kardan robot', [None, 9, 3, None, None, None], 'kardan robot.'),
        _s('yilbasi-treni', 'Yılbaşı treni', [None, 1, None, 3, None, None, None], 'yılbaşı treni.'),
        _s('buz-sarayi', 'Buz sarayı', [None, 9, 3, 8, None, 6, None, None], 'buz sarayı.'),
        _s('parasut', 'Paraşüt', [None, 1, None, None, 3, None, None], 'kırmızı paraşüt.'),
        _s('kurtarma-botu', 'Kurtarma botu', [9, 1, 2, None, None, None, None], 'kurtarma botu.'),
        _s('ucan-araba', 'Uçan araba', [None, 3, 9, None, None, None, None], 'uçan araba.'),
        _s('meyve-sandigi', 'Meyve kasası', [7, None, 5, None, None], 'meyve kasası.'),
        _s('cicekli-canta', 'Çiçekli çanta', [None, 8, 6, None, None], 'çiçekli çanta.'),
        _s('kardan-fil', 'Kardan fil', [None, None, 9, 8, 9, None, None], 'kardan fil.'),
    ],
    'labirent': [
        _l('hindi-misira', 'Hindi mısıra', 'Hindiyi mısıra götür.', 'hindi', 'misir', 7, 8, 121, 'Kolay'),
        _l('kirkayak-mantara', 'Kırkayak mantara', 'Kırkayağı mantara götür.', 'kirkayak', 'mantar', 7, 8, 122, 'Kolay'),
        _l('deniz-aslani-baliga', 'Deniz aslanı balığa', 'Deniz aslanını balığa götür.', 'deniz-aslani', 'balik', 9, 10, 123, 'Kolay'),
        _l('ornitorenk-yengece', 'Ornitorenk yengece', 'Ornitorengi yengece götür.', 'ornitorenk', 'yengec', 9, 10, 124, 'Orta'),
        _l('kardan-kopek-kardan-adama', 'Kardan köpek kardan adama', 'Kardan köpeği kardan adama götür.', 'kardan-kopek', 'kardan-adam', 11, 12, 125, 'Orta'),
        _l('kizakta-cocuk-karli-eve', 'Kızaklı çocuk karlı eve', 'Kızaklı çocuğu karlı eve götür.', 'kizakta-cocuk', 'karli-ev', 11, 12, 126, 'Orta'),
        _l('parasut-cicek-bahcesine', 'Paraşüt çiçek bahçesine', 'Paraşütü çiçek bahçesine indir.', 'parasut', 'cicek-bahcesi', 13, 14, 127, 'Zor'),
        _l('uzay-kapsulu-ay-aracina', 'Uzay kapsülü ay aracına', 'Uzay kapsülünü ay aracına götür.', 'uzay-kapsulu', 'ay-araci', 14, 15, 128, 'Zor'),
        _l('pizzaci-dinozor-dinozor-ailesine', 'Pizzacı dinozor aileye', 'Pizzacı dinozoru dinozor ailesine götür.', 'pizzaci-dinozor', 'dinozor-ailesi', 16, 17, 129, 'En zor'),
        _l('arici-dinozor-ariya', 'Arıcı dinozor arıya', 'Arıcı dinozoru arıya götür.', 'arici-dinozor', 'ari', 18, 19, 130, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('mirket', 'Mirket', 'Mirketin', 'Kulak, göz ve kol.'),
            ('kardan-robot', 'Kardan robot', 'Robotun', 'Anten, göz ve dal kol.'),
            ('buz-sarayi', 'Buz sarayı', 'Sarayın', 'Kule, pencere ve sarkıtlar.'),
            ('uzay-kapsulu', 'Uzay kapsülü', 'Kapsülün', 'İtici, pencere ve yıldızlar.'),
            ('parasut', 'Paraşüt', 'Paraşütün', 'Kubbe, ipler ve bacak.'),
            ('feslegen', 'Fesleğen', 'Fesleğenin', 'Yapraklar ve damarlar.'),
            ('domates-fidesi', 'Domates fidesi', 'Fidenin', 'Dal, yaprak ve domatesler.'),
            ('cicekli-balkon', 'Çiçekli balkon', 'Balkonun', 'Kapı, korkuluk ve çiçekler.'),
            ('cicek-kolye', 'Çiçek kolye', 'Kolyenin', 'Çiçekler ve yapraklar.'),
            ('peygamber-cicegi', 'Peygamber çiçeği', 'Çiçeğin', 'Taç yaprak ve yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('hindi', 'Hindi', 'hindi'), ('kirlangic', 'Kırlangıç', 'kırlangıç'), ('alpaka', 'Alpaka', 'alpaka'),
            ('deniz-aslani', 'Deniz aslanı', 'deniz aslanı'), ('kardan-tirtil', 'Kardan tırtıl', 'kardan tırtıl'),
            ('tekerlekli-paten', 'Tekerlekli paten', 'tekerlekli paten'), ('ucan-araba', 'Uçan araba', 'uçan araba'),
            ('yemek-kamyonu', 'Yemek kamyonu', 'yemek kamyonu'), ('rambutan', 'Rambutan', 'rambutan'),
            ('unutmabeni', 'Unutmabeni', 'unutmabeni'),
        ]
    ],
}
