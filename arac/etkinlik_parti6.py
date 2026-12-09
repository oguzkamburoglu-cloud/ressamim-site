"""Günlük parti 5 (9 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim6  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-09'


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
        _b('koala', 'Koala', 'Koalayı boya. Kulakları tüylü!', 'Dalda oturan, iri burunlu bir koala.'),
        _b('devekusu', 'Deve kuşu', 'Deve kuşunu boya. Boynu çok uzun!', 'Uzun boyunlu, uzun bacaklı bir deve kuşu.'),
        _b('yarasa', 'Yarasa', 'Yarasayı boya. Gece uçuyor!', 'Kanatlarını açmış bir yarasa.'),
        _b('hamster', 'Hamster', 'Hamsteri boya. Yanakları dolu!', 'Tombul yanaklı, çekirdek tutan bir hamster.'),
        _b('kaz', 'Kaz', 'Kazı boya. Gagası turuncu mu?', 'Uzun boyunlu bir kaz.'),
        _b('yilan', 'Yılan', 'Yılanı boya. Beneklerini say!', 'Kıvrılmış, benekli bir yılan.'),
        _b('deniz-yildizi', 'Deniz yıldızı', 'Deniz yıldızını boya. Beş kolu var!', 'Gülen, benekli bir deniz yıldızı.'),
        _b('denizati', 'Denizatı', 'Denizatını boya. Kuyruğu kıvrık!', 'Kıvrık kuyruklu bir denizatı.'),
        _b('karinca', 'Karınca', 'Karıncayı boya. Altı bacağı var!', 'Antenli, altı bacaklı bir karınca.'),
        _b('bukalemun', 'Bukalemun', 'Bukalemunu boya. Rengini sen seç!', 'Dalda duran, kıvrık kuyruklu bir bukalemun.'),
    ],
    'kis-boyama': [
        _b('kardan-adam-ailesi', 'Kardan adam ailesi', 'Kardan adamları boya. Büyük ve küçük!', 'Şapkalı büyük ve bereli küçük kardan adam.'),
        _b('kayakci-ayi', 'Kayakçı ayı', 'Ayıyı boya. Kayak yapıyor!', 'Bereli, atkılı, kayak yapan bir ayı.'),
        _b('buz-sarkitli-ev', 'Buz sarkıtlı ev', 'Evi boya. Çatıda buz var!', 'Çatısından buz sarkan bir ev.'),
        _b('sicak-su-torbasi', 'Sıcak su torbası', 'Torbayı boya. Kalbi var!', 'Kalpli bir sıcak su torbası.'),
        _b('kar-motosikleti', 'Kar motosikleti', 'Kar motosikletini boya. Karda hızlı!', 'Kayaklı, paletli bir kar motosikleti.'),
        _b('buz-balikcisi', 'Buzda balık tutan penguen', 'Pengueni boya. Balık tutuyor!', 'Buzda oltayla balık tutan bir penguen.'),
        _b('kar-ayakkabisi', 'Kar ayakkabısı', 'Kar ayakkabılarını boya.', 'Bir çift ağ örgülü kar ayakkabısı.'),
        _b('battaniye', 'Battaniye ve kitap', 'Battaniyeyi boya. Kitap okuma zamanı!', 'Battaniye, açık kitap ve sıcak bir fincan.'),
        _b('havai-fisek', 'Havai fişek', 'Havai fişekleri boya. Gökyüzü renkli!', 'Gökyüzünde patlayan havai fişekler.'),
        _b('kurabiye-tabagi', 'Kurabiye tabağı', 'Kurabiyeleri boya. Süt de var!', 'Bir bardak süt ve üç kurabiye.'),
    ],
    'tasit-boyama': [
        _b('ay-araci', 'Ay aracı', 'Ay aracını boya. Ayda geziyor!', 'Ayda gezen, altı tekerli bir araç.'),
        _b('tir', 'Tır', 'Tırı boya. Dorsesi uzun!', 'Uzun dorseli bir tır.'),
        _b('jip', 'Cip', 'Cipi boya. Yedek tekeri var!', 'Yedek tekerli bir cip.'),
        _b('kamyonet', 'Kamyonet', 'Kamyoneti boya. Kutu taşıyor!', 'Kasasında kutular olan bir kamyonet.'),
        _b('kar-kureme-araci', 'Kar küreme aracı', 'Aracı boya. Karı itiyor!', 'Bıçağıyla karı iten bir araç.'),
        _b('planor', 'Planör', 'Planörü boya. Rüzgârla uçuyor!', 'Uzun kanatlı bir planör.'),
        _b('elektrikli-araba', 'Elektrikli araba', 'Arabayı boya. Şarj oluyor!', 'Şarj olan bir elektrikli araba.'),
        _b('hizli-tren', 'Hızlı tren', 'Treni boya. Çok hızlı!', 'Önden bakınca burnu sivri bir hızlı tren.'),
        _b('posta-arabasi', 'Posta arabası', 'Posta arabasını boya. Mektup getiriyor!', 'Zarf resimli bir posta arabası.'),
        _b('yat', 'Yat', 'Yatı boya. Bayrağı var!', 'İki katlı, bayraklı bir yat.'),
    ],
    'meyve-sebze-boyama': [
        _b('hurma', 'Hurma', 'Hurmaları boya. Kahverengi mi?', 'Dalda sallanan hurmalar.'),
        _b('papaya', 'Papaya', 'Papayayı boya. İçi turuncu!', 'Ortadan kesilmiş, çekirdekli bir papaya.'),
        _b('karambola', 'Yıldız meyvesi', 'Yıldız meyvesini boya. Dilimi yıldız gibi!', 'Bir yıldız meyvesi ve yıldız dilimi.'),
        _b('bamya', 'Bamya', 'Bamyaları boya. Yeşil olsun!', 'Üç taze bamya.'),
        _b('kuskonmaz', 'Kuşkonmaz', 'Kuşkonmazları boya.', 'Bağlanmış bir demet kuşkonmaz.'),
        _b('kereviz', 'Kereviz sapı', 'Kerevizi boya. Yaprakları var!', 'Yapraklı kereviz sapları.'),
        _b('findik', 'Fındık', 'Fındıkları boya.', 'Kabuk yapraklı fındıklar.'),
        _b('ceviz', 'Ceviz', 'Cevizi boya. İçi kıvrım kıvrım!', 'Ortadan açılmış bir ceviz.'),
        _b('yer-fistigi', 'Yer fıstığı', 'Fıstıkları boya.', 'İki yer fıstığı ve açık bir kabuk.'),
        _b('ispanak', 'Ispanak', 'Ispanağı boya. Yaprakları büyük!', 'Bağlanmış bir demet ıspanak.'),
    ],
    'dinozor-boyama': [
        _b('davulcu-dinozor', 'Davulcu dinozor', 'Dinozoru boya. Davul çalıyor!', 'Davul çalan bir dinozor.'),
        _b('kardan-adam-yapan-dinozor', 'Kardan adam yapan dinozor', 'Dinozoru boya. Kardan adam yapıyor!', 'Kardan adam yapan bir dinozor.'),
        _b('kayakci-dinozor', 'Kayakçı dinozor', 'Dinozoru boya. Kayak yapıyor!', 'Bereli, kayak yapan bir dinozor.'),
        _b('pilot-dinozor', 'Pilot dinozor', 'Dinozoru boya. Gözlüğü var!', 'Pilot gözlüklü, atkılı bir dinozor.'),
        _b('doktor-dinozor', 'Doktor dinozor', 'Dinozoru boya. Doktor oldu!', 'Steteskoplu, çantalı bir dinozor.'),
        _b('postaci-dinozor', 'Postacı dinozor', 'Dinozoru boya. Mektup getiriyor!', 'Çantalı, şapkalı bir postacı dinozor.'),
        _b('tacli-dinozor', 'Taçlı dinozor', 'Dinozoru boya. Tacı var!', 'Taçlı, pelerinli bir dinozor.'),
        _b('piknikci-dinozor', 'Piknikçi dinozor', 'Dinozoru boya. Piknik yapıyor!', 'Sepetli, örtülü piknik yapan bir dinozor.'),
        _b('sarkici-dinozor', 'Şarkıcı dinozor', 'Dinozoru boya. Şarkı söylüyor!', 'Mikrofonla şarkı söyleyen bir dinozor.'),
        _b('okula-giden-dinozor', 'Okula giden dinozor', 'Dinozoru boya. Okula gidiyor!', 'Sırt çantalı, kitaplı bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('mimoza', 'Mimoza', 'Mimozayı boya. Ponponları sarı!', 'Ponpon çiçekli bir mimoza dalı.'),
        _b('begonya', 'Begonya', 'Begonyayı boya. Saksıda!', 'Saksıda çiçekli bir begonya.'),
        _b('leylak', 'Leylak', 'Leylağı boya. Mor mu olsun?', 'Salkım çiçekli bir leylak.'),
        _b('gerbera', 'Gerbera', 'Gerberayı boya.', 'Uzun yapraklı bir gerbera.'),
        _b('latin-cicegi', 'Latin çiçeği', 'Latin çiçeğini boya. Yaprakları yuvarlak!', 'Yuvarlak yapraklı latin çiçekleri.'),
        _b('salkim', 'Mor salkım', 'Salkımları boya. Çardaktan sarkıyor!', 'Çardaktan sarkan mor salkımlar.'),
        _b('anemon', 'Anemon', 'Anemonu boya. Ortası koyu!', 'Altı yapraklı bir anemon.'),
        _b('cicekli-bisiklet', 'Çiçekli bisiklet', 'Bisikleti boya. Sepette çiçek var!', 'Sepeti çiçek dolu bir bisiklet.'),
        _b('arili-cicek', 'Arılı çiçek', 'Çiçeği ve arıyı boya.', 'Büyük bir çiçek ve vızıldayan arı.'),
        _b('cicekli-pencere', 'Çiçekli pencere', 'Pencereyi boya. Saksıda çiçekler var!', 'Perdeli, saksılı bir pencere.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 46) % 3],
         ('mandala', ({46: 1046, 49: 1049}.get(i, i), 1 if i < 49 else 2 if i < 53 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 49 else 1 if i < 53 else 2])
        for i in range(46, 56)
    ],
    'noktalari-birlestir': [
        _n('ceviz', 'Ceviz', 12, 'ye', [0], [1, 2, 3], 'açık bir ceviz.'),
        _n('deniz-yildizi', 'Deniz yıldızı', 14, 'e', [0], [1, 2], 'gülen bir deniz yıldızı.'),
        _n('papaya', 'Papaya', 16, 'ya', [0], [1, 2, 3], 'kesilmiş bir papaya.'),
        _n('kaz', 'Kaz', 16, 'ya', [1, 2], [0, 3, 4, 5], 'uzun boyunlu bir kaz.'),
        _n('sicak-su-torbasi', 'Sıcak su torbası', 18, 'e', [0, 1], [2, 3, 4], 'kalpli bir torba.'),
        _n('jip', 'Cip', 18, 'e', [0], [1, 2, 3, 4, 5], 'bir cip.'),
        _n('yat', 'Yat', 20, 'ye', [0, 1], [2, 3, 4, 5], 'bayraklı bir yat.'),
        _n('koala', 'Koala', 20, 'ye', [0, 1, 3], [2, 4, 5, 6], 'dalda bir koala.'),
        _n('kamyonet', 'Kamyonet', 22, 'ye', [0], [1, 2, 3, 4, 5], 'kutulu bir kamyonet.'),
        _n('devekusu', 'Deve kuşu', 24, 'e', [2, 4, 5], [0, 1, 3, 6], 'uzun boyunlu bir deve kuşu.'),
    ],
    'sayilarla-boyama': [
        _s('koala', 'Koala', [7, 7, 7, 7, None, None, 4], 'dalda koala.'),
        _s('tir', 'Tır', [1, 3, 9, None, None], 'uzun tır.'),
        _s('jip', 'Cip', [4, 9, None, 7, None, None], 'yeşil cip.'),
        _s('yat', 'Yat', [1, 9, None, None, None, 3], 'denizde yat.'),
        _s('papaya', 'Papaya', [4, 5, 1, None], 'kesilmiş papaya.'),
        _s('kardan-adam-ailesi', 'Kardan adam ailesi', [9, 9, 6, 9, 1, None, None], 'kardan adamlar.'),
        _s('ay-araci', 'Ay aracı', [7, 6, 9, 2, 3, None], 'ay aracı.'),
        _s('bukalemun', 'Bukalemun', [None, None, None, 4, 7, None, None], 'dalda bukalemun.'),
        _s('kamyonet', 'Kamyonet', [1, 9, None, 7, None, None], 'kırmızı kamyonet.'),
        _s('cicekli-bisiklet', 'Çiçekli bisiklet', [6, None, None, 1, None], 'çiçekli bisiklet.'),
    ],
    'labirent': [
        _l('hamster-misira', 'Hamster mısıra', 'Hamsteri mısıra götür.', 'hamster', 'misir', 7, 8, 71, 'Kolay'),
        _l('karinca-elmaya', 'Karınca elmaya', 'Karıncayı elmaya götür.', 'karinca', 'elma', 7, 8, 72, 'Kolay'),
        _l('denizati-deniz-yildizina', 'Denizatı deniz yıldızına', 'Denizatını deniz yıldızına götür.', 'denizati', 'deniz-yildizi', 9, 10, 73, 'Kolay'),
        _l('kaz-nilufere', 'Kaz nilüfere', 'Kazı nilüfere götür.', 'kaz', 'nilufer', 9, 10, 74, 'Orta'),
        _l('koala-agaca', 'Koala ağaca', 'Koalayı ağaca götür.', 'koala', 'kis-agaci', 11, 12, 75, 'Orta'),
        _l('kayakci-ayi-kulubeye', 'Kayakçı ayı kulübeye', 'Ayıyı kulübeye götür.', 'kayakci-ayi', 'kis-kulubesi', 11, 12, 76, 'Orta'),
        _l('kar-motosikleti-igloya', 'Kar motosikleti igloya', 'Kar motosikletini igloya götür.', 'kar-motosikleti', 'iglo', 13, 14, 77, 'Zor'),
        _l('posta-arabasi-eve', 'Posta arabası eve', 'Posta arabasını eve götür.', 'posta-arabasi', 'ev', 14, 15, 78, 'Zor'),
        _l('ay-araci-rokete', 'Ay aracı rokete', 'Ay aracını rokete götür.', 'ay-araci', 'roket', 16, 17, 79, 'En zor'),
        _l('pilot-dinozor-yildiza', 'Pilot dinozor yıldıza', 'Pilot dinozoru yıldıza götür.', 'pilot-dinozor', 'yildiz', 18, 19, 80, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('deniz-yildizi', 'Deniz yıldızı', 'Deniz yıldızının', 'Kollar, benekler ve yüz.'),
            ('koala', 'Koala', 'Koalanın', 'Kulaklar, burun ve kollar.'),
            ('yarasa', 'Yarasa', 'Yarasanın', 'Kanatlar, kulaklar ve yıldızlar.'),
            ('sicak-su-torbasi', 'Sıcak su torbası', 'Torbanın', 'Kapak, kalp ve çizgiler.'),
            ('hizli-tren', 'Hızlı tren', 'Trenin', 'Cam, farlar ve ray.'),
            ('kar-ayakkabisi', 'Kar ayakkabısı', 'Kar ayakkabılarının', 'Çerçeve, ağ ve kayışlar.'),
            ('ceviz', 'Ceviz', 'Cevizin', 'Kabuk ve kıvrımlar.'),
            ('havai-fisek', 'Havai fişek', 'Havai fişeğin', 'Işınlar ve yıldızlar.'),
            ('papaya', 'Papaya', 'Papayanın', 'Kabuk ve çekirdekler.'),
            ('kurabiye-tabagi', 'Kurabiye tabağı', 'Tabağın', 'Bardak, tabak ve kurabiyeler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('koala', 'Koala', '6 adımda koala.'), ('devekusu', 'Deve kuşu', '6 adımda deve kuşu.'),
            ('yarasa', 'Yarasa', '5 adımda yarasa.'), ('hamster', 'Hamster', '5 adımda hamster.'),
            ('kaz', 'Kaz', '5 adımda kaz.'), ('yilan', 'Yılan', '5 adımda yılan.'),
            ('denizati', 'Denizatı', '6 adımda denizatı.'), ('bukalemun', 'Bukalemun', '6 adımda bukalemun.'),
            ('jip', 'Cip', '6 adımda cip.'), ('davulcu-dinozor', 'Davulcu dinozor', '6 adımda dinozor.'),
        ]
    ],
}
