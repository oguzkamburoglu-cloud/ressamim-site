"""Günlük parti 16 (20 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim17  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-20'
MANDALA_TOHUM = {156: 1156, 157: 1157, 158: 1158}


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
        _b('puma', 'Puma', 'Pumayı boya. Kuyruğu upuzun!', 'Uzun kuyruklu, yürüyen bir puma.'),
        _b('karakulak', 'Karakulak', 'Karakulağı boya. Kulaklarında püskül var!', 'Kulakları püsküllü, oturan bir karakulak.'),
        _b('gibon', 'Gibon', 'Gibonu boya. Daldan sallanıyor!', 'Uzun kollarıyla daldan sarkan bir gibon.'),
        _b('saka-kusu', 'Saka kuşu', 'Saka kuşunu boya. Yüzü kırmızı!', 'Dalda duran, kırmızı yüzlü bir saka kuşu.'),
        _b('turna', 'Turna', 'Turnayı boya. Bacakları uzun!', 'Sazların arasında duran uzun bacaklı bir turna.'),
        _b('yumakla-oynayan-kedi', 'Yumakla oynayan kedi', 'Kediyi boya. Yün yumağıyla oynuyor!', 'Yün yumağını yuvarlayan bir kedi.'),
        _b('kus-banyosu', 'Kuş banyosu', 'Kuş banyosunu boya. Kuşlar su içiyor!', 'Kenarında iki kuş olan bir kuş banyosu.'),
        _b('pirana', 'Pirana', 'Piranayı boya. Dişleri sivri!', 'Sivri dişli, yüzgeçli bir pirana.'),
        _b('kaplan-yavrusu', 'Kaplan yavrusu', 'Kaplan yavrusunu boya. Çizgileri var!', 'Çizgili, oturan sevimli bir kaplan yavrusu.'),
        _b('ahirdaki-at', 'Ahırdaki at', 'Ahırı ve atı boya. At kapıdan bakıyor!', 'Ahır kapısından başını uzatan bir at.'),
    ],
    'kis-boyama': [
        _b('kardan-sincap', 'Kardan sincap', 'Kardan sincabı boya. Atkısı var!', 'Kardan yapılmış, kabarık kuyruklu bir sincap.'),
        _b('kizakli-tavsan', 'Kızaklı tavşan', 'Tavşanı boya. Kızakla kayıyor!', 'Yokuştan kızakla kayan atkılı bir tavşan.'),
        _b('kayakci-kopek', 'Kayakçı köpek', 'Köpeği boya. Bereli kayak yapıyor!', 'Bereli, eldivenli, kayak yapan bir köpek.'),
        _b('kakao-icen-ayi', 'Kakao içen ayı', 'Ayıyı boya. Sıcak kakao içiyor!', 'Elinde marşmelovlu sıcak kakao tutan bir ayı.'),
        _b('buz-magarasi', 'Buz mağarası', 'Mağarayı boya. Buz sarkıtları var!', 'Sarkıtlı, kristalli bir buz mağarası.'),
        _b('kutup-kurdu', 'Kutup kurdu', 'Kutup kurdunu boya. Karda yürüyor!', 'Karda yürüyen kabarık kuyruklu bir kutup kurdu.'),
        _b('kizakta-kardan-adam', 'Kızakta kardan adam', 'Kardan adamı boya. Kızakla kayıyor!', 'Silindir şapkalı, kızakla kayan bir kardan adam.'),
        _b('kardan-kurbaga', 'Kardan kurbağa', 'Kardan kurbağayı boya. Atkısı var!', 'Kardan yapılmış, atkılı bir kurbağa.'),
        _b('karli-degirmen', 'Karlı değirmen', 'Değirmeni boya. Üstü kar dolu!', 'Kubbesi karla kaplı bir yel değirmeni.'),
        _b('karli-bank', 'Karlı bank', 'Bankı boya. Üstünde kuş var!', 'Sokak lambasının yanında karlı bir bank.'),
    ],
    'tasit-boyama': [
        _b('kagni', 'Kağnı', 'Kağnıyı boya. Öküz çekiyor!', 'Öküzün çektiği tahta tekerlekli bir kağnı.'),
        _b('otopark', 'Otopark', 'Otoparkı boya. Arabalar park etmiş!', 'İki arabanın park ettiği bir otopark.'),
        _b('trafik-isigi', 'Trafik ışığı', 'Trafik ışığını boya. Kırmızı, sarı, yeşil!', 'Üç lambalı bir trafik ışığı.'),
        _b('batiskaf', 'Batiskaf', 'Batiskafı boya. Denizin dibinde!', 'Lombozlu, ışıklı bir derin deniz aracı.'),
        _b('yolcu-vagonu', 'Yolcu vagonu', 'Vagonu boya. Pencereleri var!', 'Raylarda duran, pencereli bir yolcu vagonu.'),
        _b('otobus-duragi', 'Otobüs durağı', 'Durağı boya. Çocuk otobüs bekliyor!', 'Bankında çocuk bekleyen bir otobüs durağı.'),
        _b('konteyner-vinci', 'Konteyner vinci', 'Vinci boya. Konteyner taşıyor!', 'Limanda konteyner kaldıran bir vinç.'),
        _b('koprudeki-tren', 'Köprüdeki tren', 'Treni boya. Köprüden geçiyor!', 'Kemerli köprüden geçen bir tren.'),
        _b('kontrol-kulesi', 'Kontrol kulesi', 'Kuleyi boya. Uçakları yönetiyor!', 'Havalimanında camlı bir kontrol kulesi.'),
        _b('elektrikli-scooter', 'Elektrikli scooter', 'Scooterı boya. Şarjı dolu!', 'Bataryalı, farlı bir elektrikli scooter.'),
    ],
    'meyve-sebze-boyama': [
        _b('mandalina-sepeti', 'Mandalina sepeti', 'Sepeti boya. Mandalina dolu!', 'Yapraklı mandalinalarla dolu bir sepet.'),
        _b('nar-kasesi', 'Nar kasesi', 'Narları boya. Taneleri parlıyor!', 'Kasede iki nar ve dökülen taneler.'),
        _b('havuc-yiyen-tavsan', 'Havuç yiyen tavşan', 'Tavşanı boya. Havucu çok büyük!', 'Kocaman bir havucun yanında bir tavşan.'),
        _b('mantar-evi', 'Mantar ev', 'Mantar evi boya. Şapkası benekli!', 'Benekli şapkalı, kapılı bir mantar ev.'),
        _b('kayisi-agaci', 'Kayısı ağacı', 'Kayısı ağacını boya. Kayısılar turuncu!', 'Kayısılarla dolu bir ağaç ve kasa.'),
        _b('patates-tarlasi', 'Patates tarlası', 'Tarlayı boya. Patatesler toprağın altında!', 'Toprağın altında patatesler olan bir tarla.'),
        _b('bogurtlen-calisi', 'Böğürtlen çalısı', 'Çalıyı boya. Böğürtlenler olgun!', 'Yapraklı, böğürtlenli bir çalı ve kova.'),
        _b('ananas-tarlasi', 'Ananas tarlası', 'Ananasları boya. Güneş parlıyor!', 'Sıra sıra ananasların yetiştiği bir tarla.'),
        _b('sebze-el-arabasi', 'Sebze el arabası', 'El arabasını boya. Sebze dolu!', 'Domates, lahana ve havuç dolu bir el arabası.'),
        _b('limonlu-surahi', 'Limonlu sürahi', 'Sürahiyi boya. İçinde limon var!', 'Limon dilimli, naneli bir su sürahisi.'),
    ],
    'dinozor-boyama': [
        _b('trambolinci-dinozor', 'Trambolinci dinozor', 'Dinozoru boya. Trambolinde zıplıyor!', 'Trambolinde havaya zıplayan bir dinozor.'),
        _b('eskrimci-dinozor', 'Eskrimci dinozor', 'Dinozoru boya. Kılıcı hazır!', 'Eskrim kılıcıyla duran bir dinozor.'),
        _b('hentbolcu-dinozor', 'Hentbolcu dinozor', 'Dinozoru boya. Topu kaleye atıyor!', 'Topu kaleye atan bir dinozor.'),
        _b('ksilofoncu-dinozor', 'Ksilofoncu dinozor', 'Dinozoru boya. Ksilofon çalıyor!', 'Tokmaklarla ksilofon çalan bir dinozor.'),
        _b('viyolonselci-dinozor', 'Viyolonselci dinozor', 'Dinozoru boya. Viyolonsel çalıyor!', 'Yayıyla viyolonsel çalan bir dinozor.'),
        _b('simitci-dinozor', 'Simitçi dinozor', 'Dinozoru boya. Simit satıyor!', 'Simit tablası taşıyan bir dinozor.'),
        _b('cayci-dinozor', 'Çaycı dinozor', 'Dinozoru boya. Çay getiriyor!', 'Askılı tepside çay taşıyan bir dinozor.'),
        _b('yonetmen-dinozor', 'Yönetmen dinozor', 'Dinozoru boya. Film çekiyor!', 'Klaket ve yönetmen sandalyesiyle bir dinozor.'),
        _b('kuklaci-dinozor', 'Kuklacı dinozor', 'Dinozoru boya. Kukla oynatıyor!', 'Kukla sahnesinde ipli kukla oynatan bir dinozor.'),
        _b('kitapci-dinozor', 'Kitapçı dinozor', 'Dinozoru boya. Kitap satıyor!', 'Kitap rafının önünde kitap tutan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('gazanya', 'Gazanya', 'Gazanyayı boya. Yapraklarında desen var!', 'Desenli yapraklı, güneş gibi bir gazanya.'),
        _b('helikonya', 'Helikonya', 'Helikonyayı boya. Gaga gibi çiçekleri var!', 'Zikzak sapında gaga biçimli çiçekler.'),
        _b('gloksinya', 'Gloksinya', 'Gloksinyayı boya. Kadife çiçekleri var!', 'Saksıda kadife yapraklı, çan çiçekli bir gloksinya.'),
        _b('inka-zambagi', 'İnka zambağı', 'Çiçekleri boya. Yapraklarında çizgiler var!', 'Vazoda çizgili yapraklı inka zambakları.'),
        _b('cicekli-kaplumbaga', 'Çiçekli kaplumbağa', 'Kaplumbağayı boya. Sırtında çiçekler var!', 'Kabuğunda çiçekler taşıyan bir kaplumbağa.'),
        _b('cicekli-tirtil', 'Çiçekli tırtıl', 'Tırtılı boya. Antenleri çiçek!', 'Anteninde ve sırtında çiçekler olan bir tırtıl.'),
        _b('cicekli-agac-evi', 'Çiçekli ağaç ev', 'Ağaç evi boya. Her yer çiçek!', 'Çiçekli bir ağacın üstünde merdivenli bir ev.'),
        _b('cicekli-zurafa', 'Çiçekli zürafa', 'Zürafayı boya. Başında çiçek tacı var!', 'Başında çiçek tacı olan benekli bir zürafa.'),
        _b('cicekli-tavsan', 'Çiçekli tavşan', 'Tavşanı boya. Elinde çiçek var!', 'Çiçek taçlı, elinde çiçek tutan bir tavşan.'),
        _b('cicekli-deniz-feneri', 'Çiçekli deniz feneri', 'Feneri boya. Kayalar çiçekli!', 'Çiçekli kayaların üstünde bir deniz feneri.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 156) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 159 else 2 if i < 163 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 159 else 1 if i < 163 else 2])
        for i in range(156, 166)
    ],
    'noktalari-birlestir': [
        _n('mantar-evi', 'Mantar ev', 14, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir mantar ev.'),
        _n('kus-banyosu', 'Kuş banyosu', 14, 'e', [2], [0, 1, 3, 4, 5], 'bir kuş banyosu.'),
        _n('batiskaf', 'Batiskaf', 16, 'ya', [1], [0, 2, 3, 4, 5, 6], 'bir batiskaf.'),
        _n('yolcu-vagonu', 'Yolcu vagonu', 16, 'ya', [1], [0, 2, 3, 4, 5], 'bir yolcu vagonu.'),
        _n('pirana', 'Pirana', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir pirana.'),
        _n('limonlu-surahi', 'Limonlu sürahi', 18, 'e', [1], [0, 2, 3, 4, 5], 'limonlu bir sürahi.'),
        _n('kontrol-kulesi', 'Kontrol kulesi', 20, 'ye', [2], [0, 1, 3, 4, 5], 'bir kontrol kulesi.'),
        _n('mandalina-sepeti', 'Mandalina sepeti', 20, 'ye', [4], [0, 1, 2, 3, 5], 'bir mandalina sepeti.'),
        _n('cicekli-kaplumbaga', 'Çiçekli kaplumbağa', 22, 'ye', [3], [0, 1, 2, 4, 5], 'çiçekli bir kaplumbağa.'),
        _n('kardan-kurbaga', 'Kardan kurbağa', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'kardan bir kurbağa.'),
    ],
    'sayilarla-boyama': [
        _s('trafik-isigi', 'Trafik ışığı', [None, 8, 9, 2, None, None], 'trafik ışığı.'),
        _s('mantar-evi', 'Mantar ev', [None, 2, 1, None, 6, 3, None], 'mantar ev.'),
        _s('otobus-duragi', 'Otobüs durağı', [None, 6, 3, None, None, None], 'otobüs durağı.'),
        _s('yolcu-vagonu', 'Yolcu vagonu', [None, 5, 1, 3, None, None], 'yolcu vagonu.'),
        _s('batiskaf', 'Batiskaf', [None, 2, 6, 3, None, None, None], 'batiskaf.'),
        _s('konteyner-vinci', 'Konteyner vinci', [None, 2, None, None, 3, None, 6], 'konteyner vinci.'),
        _s('kardan-kurbaga', 'Kardan kurbağa', [None, 3, None, 5, None, None, None], 'kardan kurbağa.'),
        _s('cicekli-agac-evi', 'Çiçekli ağaç ev', [None, 7, 5, 2, None, None, None], 'çiçekli ağaç ev.'),
        _s('gloksinya', 'Gloksinya', [None, 7, 5, None, None, None], 'gloksinya.'),
        _s('kayisi-agaci', 'Kayısı ağacı', [None, 7, 5, None, None, 3], 'kayısı ağacı.'),
    ],
    'labirent': [
        _l('karakulak-fareye', 'Karakulak fareye', 'Karakulağı fareye götür.', 'karakulak', 'fare', 7, 8, 181, 'Kolay'),
        _l('gibon-muza', 'Gibon muza', 'Gibonu muza götür.', 'gibon', 'muz', 7, 8, 182, 'Kolay'),
        _l('saka-kusu-kus-banyosuna', 'Saka kuşu kuş banyosuna', 'Saka kuşunu kuş banyosuna götür.', 'saka-kusu', 'kus-banyosu', 9, 10, 183, 'Kolay'),
        _l('kutup-kurdu-igloya', 'Kutup kurdu igloya', 'Kutup kurdunu igloya götür.', 'kutup-kurdu', 'iglo', 9, 10, 184, 'Orta'),
        _l('kardan-sincap-kozalaga', 'Kardan sincap kozalağa', 'Kardan sincabı kozalağa götür.', 'kardan-sincap', 'kozalak', 11, 12, 185, 'Orta'),
        _l('kizakli-tavsan-karli-eve', 'Kızaklı tavşan eve', 'Kızaklı tavşanı karlı eve götür.', 'kizakli-tavsan', 'karli-ev', 11, 12, 186, 'Orta'),
        _l('kagni-ahira', 'Kağnı ahıra', 'Kağnıyı ahıra götür.', 'kagni', 'ahirdaki-at', 13, 14, 187, 'Zor'),
        _l('yolcu-vagonu-tren-istasyonuna', 'Yolcu vagonu istasyona', 'Yolcu vagonunu tren istasyonuna götür.', 'yolcu-vagonu', 'tren-istasyonu', 14, 15, 188, 'Zor'),
        _l('simitci-dinozor-simit-arabasina', 'Simitçi dinozor simit arabasına', 'Simitçi dinozoru simit arabasına götür.', 'simitci-dinozor', 'simit-arabasi', 16, 17, 189, 'En zor'),
        _l('kitapci-dinozor-kitap-otobusune', 'Kitapçı dinozor kitap otobüsüne', 'Kitapçı dinozoru kitap otobüsüne götür.', 'kitapci-dinozor', 'kitap-otobusu', 18, 19, 190, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('kus-banyosu', 'Kuş banyosu', 'Kuş banyosunun', 'Çanak, sütun ve kuşlar.'),
            ('buz-magarasi', 'Buz mağarası', 'Mağaranın', 'Kaya, sarkıtlar ve kristaller.'),
            ('karli-degirmen', 'Karlı değirmen', 'Değirmenin', 'Kanatlar, kule ve kar.'),
            ('trafik-isigi', 'Trafik ışığı', 'Trafik ışığının', 'Kutu, lambalar ve siperlikler.'),
            ('kontrol-kulesi', 'Kontrol kulesi', 'Kulenin', 'Cam kabin, gövde ve anten.'),
            ('nar-kasesi', 'Nar kasesi', 'Kasenin', 'Kase, narlar ve taneler.'),
            ('mantar-evi', 'Mantar ev', 'Mantar evin', 'Şapka, kapı ve pencereler.'),
            ('mandalina-sepeti', 'Mandalina sepeti', 'Sepetin', 'Sepet, sap ve mandalinalar.'),
            ('cicekli-agac-evi', 'Çiçekli ağaç ev', 'Ağaç evin', 'Taç, kulübe ve merdiven.'),
            ('gloksinya', 'Gloksinya', 'Saksının', 'Saksı, yapraklar ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('gibon', 'Gibon', 'gibon'), ('turna', 'Turna', 'turna'), ('saka-kusu', 'Saka kuşu', 'saka kuşu'),
            ('kardan-sincap', 'Kardan sincap', 'kardan sincap'), ('mantar-evi', 'Mantar ev', 'mantar ev'),
            ('batiskaf', 'Batiskaf', 'batiskaf'), ('yolcu-vagonu', 'Yolcu vagonu', 'yolcu vagonu'),
            ('kayisi-agaci', 'Kayısı ağacı', 'kayısı ağacı'), ('cicekli-kaplumbaga', 'Çiçekli kaplumbağa', 'çiçekli kaplumbağa'),
            ('helikonya', 'Helikonya', 'helikonya'),
        ]
    ],
}
