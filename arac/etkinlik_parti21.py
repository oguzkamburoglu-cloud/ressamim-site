"""Günlük parti 21 (24 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim21  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-24'
MANDALA_TOHUM = {196: 1196, 197: 1197, 199: 2199}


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
        _b('kara-panter', 'Kara panter', 'Panteri boya. Kuyruğu kıvrık!', 'Uzun gövdeli, kıvrık kuyruklu bir kara panter.'),
        _b('komodo-ejderi', 'Komodo ejderi', 'Ejderi boya. Dili çatallı!', 'Pullu, uzun kuyruklu bir Komodo ejderi.'),
        _b('babun', 'Babun', 'Babunu boya. Kayada oturuyor!', 'Uzun burunlu, kayada oturan bir babun.'),
        _b('misk-okuzu', 'Misk öküzü', 'Öküzü boya. Tüyleri upuzun!', 'Uzun tüylü, kıvrık boynuzlu bir misk öküzü.'),
        _b('ay-baligi', 'Ay balığı', 'Balığı boya. Yuvarlacık!', 'Yuvarlak gövdeli, uzun yüzgeçli bir ay balığı.'),
        _b('fener-baligi', 'Fener balığı', 'Balığı boya. Feneri parlıyor!', 'Başında ışıklı oltası olan bir fener balığı.'),
        _b('ucan-balik', 'Uçan balık', 'Balığı boya. Denizden uçuyor!', 'Kanat gibi yüzgeçleriyle sudan sıçrayan bir balık.'),
        _b('akrep', 'Akrep', 'Akrebi boya. Kıskaçları büyük!', 'Kumda duran, kıskaçlı ve kuyruklu bir akrep.'),
        _b('sumru', 'Sumru', 'Sumruyu boya. Kuyruğu çatallı!', 'Denizin üstünde uçan, çatal kuyruklu bir sumru.'),
        _b('lori', 'Lori', 'Loriyi boya. Gözleri kocaman!', 'Dala tutunan, iri gözlü bir lori.'),
    ],
    'kis-boyama': [
        _b('kardan-maymun', 'Kardan maymun', 'Kardan maymunu boya. Beresi var!', 'Bereli, dal kollu bir kardan maymun.'),
        _b('kardan-ordek', 'Kardan ördek', 'Kardan ördeği boya. Atkısı var!', 'Atkılı, bereli bir kardan ördek.'),
        _b('kardan-kanguru', 'Kardan kanguru', 'Kardan kanguruyu boya. Kesesinde yavru var!', 'Kesesinde yavrusu olan bir kardan kanguru.'),
        _b('patenci-ayi', 'Patenci ayı', 'Ayıyı boya. Buzda kayıyor!', 'Atkılı, buz pateni yapan bir ayı.'),
        _b('karli-cesme', 'Karlı çeşme', 'Çeşmeyi boya. Buz sarkıtları var!', 'Kar yağmış, buz sarkıtlı bir meydan çeşmesi.'),
        _b('karli-kamyonet', 'Karlı kamyonet', 'Kamyoneti boya. Kasası karlı!', 'Tavanında ve kasasında kar olan bir kamyonet.'),
        _b('kizakli-kurbaga', 'Kızaklı kurbağa', 'Kurbağayı boya. Kızakla kayıyor!', 'Atkılı, kızakla yokuştan kayan bir kurbağa.'),
        _b('kartopu-yapan-penguen', 'Kartopu yapan penguen', 'Pengueni boya. Kartopunu itiyor!', 'Bereli, kocaman bir kartopu yuvarlayan penguen.'),
        _b('karli-tren-istasyonu', 'Karlı tren istasyonu', 'İstasyonu boya. Çatısı karlı!', 'Saatli, lambalı, karlı bir tren istasyonu.'),
        _b('atli-kizak', 'Atlı kızak', 'Kızağı boya. At çekiyor!', 'Çıngıraklı bir atın çektiği kızak.'),
    ],
    'tasit-boyama': [
        _b('tunel-acma-makinesi', 'Tünel açma makinesi', 'Makineyi boya. Kafası dönüyor!', 'Dişli kesici kafasıyla tünel kazan dev bir makine.'),
        _b('balya-makinesi', 'Balya makinesi', 'Makineyi boya. Rulo balya yapıyor!', 'Tarlada rulo saman balyası yapan bir makine.'),
        _b('tanker-gemisi', 'Tanker gemisi', 'Gemiyi boya. Güvertesi borulu!', 'Güvertesi borulu, bacalı uzun bir tanker gemisi.'),
        _b('kablolu-tramvay', 'Kablolu tramvay', 'Tramvayı boya. Zili var!', 'Açık bölmeli, zilli eski bir kablolu tramvay.'),
        _b('drezin', 'Drezin', 'Drezini boya. Kolu inip kalkıyor!', 'Raylarda pompa koluyla giden küçük bir drezin.'),
        _b('hidrofoil', 'Hidrofoil', 'Tekneyi boya. Suyun üstünde gidiyor!', 'Su kanatlarıyla sudan yükselen hızlı bir tekne.'),
        _b('kayakli-ucak', 'Kayaklı uçak', 'Uçağı boya. Tekerlek yerine kayak!', 'Kara inen, kayaklı küçük bir uçak.'),
        _b('girokopter', 'Girokopter', 'Girokopteri boya. Pervanesi üstte!', 'Üstte büyük pervaneli, arkada itici pervaneli bir girokopter.'),
        _b('ucak-cekici', 'Uçak çekici', 'Çekiciyi boya. Uçağı itiyor!', 'Havalimanında uçağı iten küçük bir çekici.'),
        _b('sisme-bot', 'Şişme bot', 'Botu boya. Motoru var!', 'Motorlu, can yelekli bir çocuğun bindiği şişme bot.'),
    ],
    'meyve-sebze-boyama': [
        _b('alabas', 'Alabaş', 'Alabaşı boya. Yaprakları yukarıda!', 'Yuvarlak yumrulu, uzun saplı bir alabaş.'),
        _b('hindiba', 'Hindiba', 'Hindibayı boya. Çiçeği mavi!', 'Bir hindiba başı, yarısı ve mavi çiçeği.'),
        _b('zerdecal', 'Zerdeçal', 'Zerdeçalı boya. Kökü turuncu!', 'Yapraklı bir zerdeçal kökü ve bir kase toz.'),
        _b('bektasi-uzumu', 'Bektaşi üzümü', 'Üzümleri boya. Çizgili çizgili!', 'Dalda çizgili bektaşi üzümleri ve bir kase.'),
        _b('alic', 'Alıç', 'Alıçları boya. Kıpkırmızı!', 'Dilimli yapraklı bir dalda küçük alıçlar.'),
        _b('igde', 'İğde', 'İğdeleri boya. Yaprakları gümüş gibi!', 'Dar yapraklı bir dalda oval iğdeler ve bir kase.'),
        _b('keciboynuzu', 'Keçiboynuzu', 'Keçiboynuzunu boya. Kabuğu uzun!', 'Dalda sarkan uzun keçiboynuzu kabukları.'),
        _b('altin-cilek', 'Altın çilek', 'Altın çileği boya. Fener gibi kabuğu var!', 'Fener gibi kabuğu açılmış bir altın çilek.'),
        _b('kivano', 'Kivano', 'Kivanoyu boya. Boynuzlu!', 'Boynuzlu kabuklu bir kivano ve kesilmiş yarısı.'),
        _b('pomelo', 'Pomelo', 'Pomeloyu boya. Kocaman!', 'Yapraklı, iri bir pomelo ve dilimleri.'),
    ],
    'dinozor-boyama': [
        _b('kriketci-dinozor', 'Kriketçi dinozor', 'Dinozoru boya. Sopası hazır!', 'Kepli, sopasıyla topa vuracak bir dinozor.'),
        _b('ragbici-dinozor', 'Ragbici dinozor', 'Dinozoru boya. Oval topla koşuyor!', 'Çizgili formalı, oval topla koşan bir dinozor.'),
        _b('uzun-atlayan-dinozor', 'Uzun atlayan dinozor', 'Dinozoru boya. Kuma atlıyor!', 'Kum havuzuna doğru uçan bir dinozor.'),
        _b('sirikla-atlayan-dinozor', 'Sırıkla atlayan dinozor', 'Dinozoru boya. Çıtanın üstünde!', 'Sırıkla çıtanın üstüne yükselen bir dinozor.'),
        _b('origamici-dinozor', 'Origamici dinozor', 'Dinozoru boya. Kâğıt katlıyor!', 'Masasında kâğıttan turna katlayan bir dinozor.'),
        _b('hayvan-bakicisi-dinozor', 'Hayvan bakıcısı dinozor', 'Dinozoru boya. Penguene balık getirdi!', 'Kovayla penguene balık getiren bir dinozor.'),
        _b('ukuleleci-dinozor', 'Ukuleleci dinozor', 'Dinozoru boya. Ukulele çalıyor!', 'Sahnede ukulele çalan bir dinozor.'),
        _b('dis-fircalayan-dinozor', 'Diş fırçalayan dinozor', 'Dinozoru boya. Dişlerini fırçalıyor!', 'Lavabonun önünde diş fırçalayan bir dinozor.'),
        _b('banyo-yapan-dinozor', 'Banyo yapan dinozor', 'Dinozoru boya. Köpükler her yerde!', 'Köpüklü küvette ördeğiyle yıkanan bir dinozor.'),
        _b('camasir-asan-dinozor', 'Çamaşır asan dinozor', 'Dinozoru boya. Çamaşırları asıyor!', 'İpe mandalla çamaşır asan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('hezaren', 'Hezaren', 'Hezareni boya. Çiçekleri başak gibi!', 'Saksıda başak gibi dizili çiçekleri olan bir hezaren.'),
        _b('lisyantus', 'Lisyantus', 'Çiçekleri boya. Gül gibi açmış!', 'Vazoda gül gibi açmış üç lisyantus.'),
        _b('jakaranda', 'Jakaranda', 'Ağacı boya. Çiçekleri mor!', 'Tacı mor çiçeklerle dolu bir jakaranda ağacı.'),
        _b('sus-sogani', 'Süs soğanı', 'Çiçekleri boya. Top top!', 'Uzun saplı, top biçimli süs soğanı çiçekleri.'),
        _b('pampas-otu', 'Pampas otu', 'Otu boya. Püskülleri kabarık!', 'Kabarık püsküllü, uzun saplı bir pampas otu.'),
        _b('aster', 'Aster', 'Asterleri boya. Yaprakları çok!', 'Çok yapraklı, sarı göbekli üç aster.'),
        _b('cicekli-penguen', 'Çiçekli penguen', 'Pengueni boya. Başında çiçek tacı var!', 'Çiçek taçlı, elinde çiçek tutan bir penguen.'),
        _b('cicekli-sincap', 'Çiçekli sincap', 'Sincabı boya. Elinde çiçek var!', 'Kuyruğu çiçekli, elinde çiçek tutan bir sincap.'),
        _b('cicekli-roket', 'Çiçekli roket', 'Roketi boya. Çiçeklerle süslü!', 'Gövdesi ve tepesi çiçekli bir roket.'),
        _b('cicekli-sandalye', 'Çiçekli sandalye', 'Sandalyeyi boya. Arkalığı çiçekli!', 'Arkalığında büyük bir çiçek olan bir sandalye.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 196) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 199 else 2 if i < 203 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 199 else 1 if i < 203 else 2])
        for i in range(196, 206)
    ],
    'noktalari-birlestir': [
        _n('kivano', 'Kivano', 12, 'ye', [1], [0, 2, 3, 4, 5], 'bir kivano.'),
        _n('pomelo', 'Pomelo', 14, 'e', [1], [0, 2, 3, 4], 'bir pomelo.'),
        _n('ay-baligi', 'Ay balığı', 14, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir ay balığı.'),
        _n('fener-baligi', 'Fener balığı', 16, 'ya', [2], [0, 1, 3, 4, 5, 6, 7], 'bir fener balığı.'),
        _n('ucan-balik', 'Uçan balık', 16, 'ya', [3], [0, 1, 2, 4, 5, 6], 'bir uçan balık.'),
        _n('lori', 'Lori', 18, 'e', [4], [0, 1, 2, 3, 5, 6, 7], 'bir lori.'),
        _n('misk-okuzu', 'Misk öküzü', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir misk öküzü.'),
        _n('kardan-kanguru', 'Kardan kanguru', 20, 'ye', [3], [0, 1, 2, 4, 5, 6, 7, 8], 'kardan bir kanguru.'),
        _n('cicekli-penguen', 'Çiçekli penguen', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'çiçekli bir penguen.'),
        _n('hidrofoil', 'Hidrofoil', 22, 'ye', [3], [0, 1, 2, 4, 5, 6, 7], 'bir hidrofoil.'),
    ],
    'sayilarla-boyama': [
        _s('tanker-gemisi', 'Tanker gemisi', [4, 1, None, 3, None, 2, None, None, None], 'tanker gemisi.'),
        _s('kablolu-tramvay', 'Kablolu tramvay', [None, 3, 1, None, None, None, None, None], 'kablolu tramvay.'),
        _s('drezin', 'Drezin', [None, 2, None, None, None, None, None, 6], 'drezin.'),
        _s('ucak-cekici', 'Uçak çekici', [None, 5, 6, None, 2, None, None, None], 'uçak çekici.'),
        _s('balya-makinesi', 'Balya makinesi', [None, 1, 2, None, None, None, 6, 3], 'balya makinesi.'),
        _s('kayakli-ucak', 'Kayaklı uçak', [None, None, 1, None, None, None, 3], 'kayaklı uçak.'),
        _s('karli-kamyonet', 'Karlı kamyonet', [None, 1, 4, None, None, None, None, None], 'karlı kamyonet.'),
        _s('kardan-ordek', 'Kardan ördek', [None, None, None, None, 2, None, None, 3], 'kardan ördek.'),
        _s('altin-cilek', 'Altın çilek', [7, 3, None, 3, 2, None, None], 'altın çilek.'),
        _s('cicekli-sandalye', 'Çiçekli sandalye', [None, None, 1, None, 2, None, None], 'çiçekli sandalye.'),
    ],
    'labirent': [
        _l('babun-muza', 'Babun muza', 'Babunu muza götür.', 'babun', 'muz', 7, 8, 221, 'Kolay'),
        _l('sumru-baliga', 'Sumru balığa', 'Sumruyu balığa götür.', 'sumru', 'balik', 7, 8, 222, 'Kolay'),
        _l('lori-uzume', 'Lori üzüme', 'Loriyi üzüme götür.', 'lori', 'uzum', 9, 10, 223, 'Kolay'),
        _l('patenci-ayi-donmus-gole', 'Patenci ayı göle', 'Patenci ayıyı donmuş göle götür.', 'patenci-ayi', 'donmus-gol', 9, 10, 224, 'Orta'),
        _l('kizakli-kurbaga-kis-kulubesine', 'Kızaklı kurbağa kulübeye', 'Kızaklı kurbağayı kış kulübesine götür.', 'kizakli-kurbaga', 'kis-kulubesi', 11, 12, 225, 'Orta'),
        _l('kartopu-yapan-penguen-baliga', 'Penguen balığa', 'Kartopu yapan pengueni balığa götür.', 'kartopu-yapan-penguen', 'balik', 11, 12, 226, 'Orta'),
        _l('ucan-balik-yelkenliye', 'Uçan balık yelkenliye', 'Uçan balığı yelkenliye götür.', 'ucan-balik', 'yelkenli', 13, 14, 227, 'Zor'),
        _l('drezin-tren-istasyonuna', 'Drezin istasyona', 'Drezini tren istasyonuna götür.', 'drezin', 'tren-istasyonu', 14, 15, 228, 'Zor'),
        _l('origamici-dinozor-kagit-ucaga', 'Origamici dinozor kâğıt uçağa', 'Origamici dinozoru kâğıt uçağa götür.', 'origamici-dinozor', 'kagit-ucak', 16, 17, 229, 'En zor'),
        _l('hayvan-bakicisi-dinozor-file', 'Hayvan bakıcısı dinozor file', 'Hayvan bakıcısı dinozoru file götür.', 'hayvan-bakicisi-dinozor', 'fil', 18, 19, 230, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('akrep', 'Akrep', 'Akrebin', 'Kıskaçlar, bacaklar ve kuyruk.'),
            ('karli-cesme', 'Karlı çeşme', 'Çeşmenin', 'Havuz, sütun ve buz sarkıtları.'),
            ('karli-tren-istasyonu', 'Karlı tren istasyonu', 'İstasyonun', 'Çatı, saat ve pencereler.'),
            ('sus-sogani', 'Süs soğanı', 'Çiçeklerin', 'Top çiçekler, saplar ve yapraklar.'),
            ('cicekli-roket', 'Çiçekli roket', 'Roketin', 'Gövde, pencere ve kanatçıklar.'),
            ('cicekli-sandalye', 'Çiçekli sandalye', 'Sandalyenin', 'Arkalık, oturak ve ayaklar.'),
            ('alabas', 'Alabaş', 'Alabaşın', 'Yumru, saplar ve yapraklar.'),
            ('pomelo', 'Pomelo', 'Pomelonun', 'Meyve, yapraklar ve dilimler.'),
            ('jakaranda', 'Jakaranda', 'Ağacın', 'Taç, dallar ve çiçekler.'),
            ('kardan-maymun', 'Kardan maymun', 'Kardan maymunun', 'Kulaklar, bere ve kollar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('cicekli-roket', 'Çiçekli roket', 'çiçekli roket'), ('komodo-ejderi', 'Komodo ejderi', 'Komodo ejderi'),
            ('ay-baligi', 'Ay balığı', 'ay balığı'), ('sumru', 'Sumru', 'sumru'),
            ('kardan-ordek', 'Kardan ördek', 'kardan ördek'), ('girokopter', 'Girokopter', 'girokopter'),
            ('alic', 'Alıç', 'alıç'), ('hezaren', 'Hezaren', 'hezaren'),
            ('cicekli-sincap', 'Çiçekli sincap', 'çiçekli sincap'),
            ('ukuleleci-dinozor', 'Ukuleleci dinozor', 'ukuleleci dinozor'),
        ]
    ],
}
