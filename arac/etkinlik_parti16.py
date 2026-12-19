"""Günlük parti 15 (19 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim16  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-19'
MANDALA_TOHUM = {154: 1154}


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
        _b('dalmacyali', 'Dalmaçyalı', 'Dalmaçyalıyı boya. Benekleri siyah!', 'Benekli, tasmalı bir Dalmaçyalı köpek.'),
        _b('ankara-kedisi', 'Ankara kedisi', 'Ankara kedisini boya. Gözleri iki renk!', 'Kabarık tüylü, iki renk gözlü bir Ankara kedisi.'),
        _b('mandril', 'Mandril', 'Mandrili boya. Burnu rengârenk!', 'Yeleli, rengârenk burunlu bir mandril.'),
        _b('sahin', 'Şahin', 'Şahini boya. Gagası kıvrık!', 'Kütükte duran, kıvrık gagalı bir şahin.'),
        _b('karaca', 'Karaca', 'Karacayı boya. Sırtında benekler var!', 'Çimende yatan benekli bir karaca.'),
        _b('ispinoz', 'İspinoz', 'İspinozu boya. Dalda ötüyor!', 'Dalda oturan küçük bir ispinoz.'),
        _b('pangolin', 'Pangolin', 'Pangolini boya. Pulları var!', 'Pullu sırtı ve uzun burnuyla bir pangolin.'),
        _b('col-tilkisi', 'Çöl tilkisi', 'Çöl tilkisini boya. Kulakları kocaman!', 'Kumda oturan, kocaman kulaklı bir çöl tilkisi.'),
        _b('kopek-kulubesi', 'Köpek kulübesi', 'Kulübeyi boya. Köpek kapıdan bakıyor!', 'Kapısından köpek bakan bir kulübe.'),
        _b('akvaryum', 'Akvaryum', 'Akvaryumu boya. İçinde balıklar var!', 'Balıklı, yosunlu bir akvaryum.'),
    ],
    'kis-boyama': [
        _b('donmus-gol', 'Donmuş göl', 'Gölü boya. Ördekler buzda!', 'Çamlar arasında, ördekli donmuş bir göl.'),
        _b('kardan-balina', 'Kardan balina', 'Kardan balinayı boya. Atkısı var!', 'Kardan yapılmış, atkılı bir balina.'),
        _b('orgu-oren-nine', 'Örgü ören nine', 'Nineyi boya. Şöminenin yanında örgü örüyor!', 'Şömine başında örgü ören gözlüklü bir nine.'),
        _b('patenci-tavsan', 'Patenci tavşan', 'Tavşanı boya. Buzda kayıyor!', 'Buz pistinde patenle kayan bir tavşan.'),
        _b('kardan-ahtapot', 'Kardan ahtapot', 'Kardan ahtapotu boya. Şapkası var!', 'Kardan yapılmış, şapkalı bir ahtapot.'),
        _b('karda-kopek', 'Karda köpek', 'Köpeği boya. Kar yakalıyor!', 'Dilini çıkarıp kar tanesi yakalayan bir köpek.'),
        _b('kizak-yarisi', 'Kızak yarışı', 'Kızakları boya. Kim önce varacak?', 'Yokuştan kızakla yarışan iki çocuk.'),
        _b('buz-cicekleri', 'Buz çiçekleri', 'Pencereyi boya. Camda buz çiçekleri var!', 'Camında buz desenleri olan bir pencere.'),
        _b('kardan-adam-yapan-ayi', 'Kardan adam yapan ayı', 'Ayıyı boya. Kardan adam yapıyor!', 'Kardan adamın yanında kartopu tutan bir ayı.'),
        _b('kayakci-kurbaga', 'Kayakçı kurbağa', 'Kurbağayı boya. Kayak yapıyor!', 'Atkılı, kayak yapan bir kurbağa.'),
    ],
    'tasit-boyama': [
        _b('amfibi-arac', 'Amfibi araç', 'Aracı boya. Hem karada hem suda!', 'Tekerlekli, pervaneli bir amfibi araç.'),
        _b('sepetli-vinc', 'Sepetli vinç', 'Vinci boya. Sepet yukarıda!', 'Sepetinde işçi olan bir vinç kamyonu.'),
        _b('yardimci-tekerlekli-bisiklet', 'Yardımcı tekerlekli bisiklet', 'Bisikleti boya. Yardımcı tekeri var!', 'Püsküllü, sepetli, yardımcı tekerlekli bir bisiklet.'),
        _b('kagit-ucak', 'Kâğıt uçak', 'Kâğıt uçağı boya. Uçuyor!', 'Bulutların arasında süzülen bir kâğıt uçak.'),
        _b('kagit-gemi', 'Kâğıt gemi', 'Kâğıt gemiyi boya. Suda yüzüyor!', 'Suda yüzen bir kâğıt gemi.'),
        _b('benzin-istasyonu', 'Benzin istasyonu', 'İstasyonu boya. Araba yakıt alıyor!', 'Pompası ve arabasıyla bir benzin istasyonu.'),
        _b('oto-yikama', 'Oto yıkama', 'Arabayı boya. Köpükler içinde!', 'Fırçaların arasında yıkanan bir araba.'),
        _b('simit-arabasi', 'Simit arabası', 'Simit arabasını boya. Simitler sıcak!', 'Camlı kasasında simitler olan bir simit arabası.'),
        _b('tunele-giren-tren', 'Tünele giren tren', 'Treni boya. Tünele giriyor!', 'Dağdaki tünele giren bir tren.'),
        _b('polis-botu', 'Polis botu', 'Polis botunu boya. Sireni var!', 'Sirenli, can simitli bir polis botu.'),
    ],
    'meyve-sebze-boyama': [
        _b('kabak-tarlasi', 'Kabak tarlası', 'Kabakları boya. Kocamanlar!', 'Asmalarında kocaman kabaklar olan bir tarla.'),
        _b('misir-tarlasi', 'Mısır tarlası', 'Mısırları boya. Püsküllü koçanlar!', 'Sıra sıra koçanlı mısır sapları.'),
        _b('sebze-treni', 'Sebze treni', 'Sebze trenini boya. Vagonlar sebze!', 'Patlıcan, domates ve biberden bir tren.'),
        _b('ananas-evi', 'Ananas ev', 'Ananas evi boya. Kapısı var!', 'Kapılı, pencereli bir ananas ev.'),
        _b('ceviz-agaci', 'Ceviz ağacı', 'Ceviz ağacını boya. Cevizler dökülüyor!', 'Cevizli, yere ceviz dökülen bir ağaç.'),
        _b('hurma-agaci', 'Hurma ağacı', 'Hurma ağacını boya. Salkımlar sarkıyor!', 'Kumda, hurma salkımlı bir palmiye.'),
        _b('sebze-kamyonu', 'Sebze kamyonu', 'Kamyonu boya. Sebze taşıyor!', 'Kasası lahana, kabak ve domates dolu bir kamyon.'),
        _b('sebze-adam', 'Sebze adam', 'Sebze adamı boya. Başı domates!', 'Domates başlı, havuç kollu bir sebze adam.'),
        _b('domates-sepeti', 'Domates sepeti', 'Sepeti boya. Domates dolu!', 'Kırmızı domateslerle dolu bir sepet.'),
        _b('elma-toplama', 'Elma toplama', 'Çocuğu boya. Merdivenle elma topluyor!', 'Merdivene çıkıp elma toplayan bir çocuk.'),
    ],
    'dinozor-boyama': [
        _b('saksafoncu-dinozor', 'Saksafoncu dinozor', 'Dinozoru boya. Saksafon çalıyor!', 'Sahnede saksafon çalan bir dinozor.'),
        _b('arpci-dinozor', 'Arp çalan dinozor', 'Dinozoru boya. Arp çalıyor!', 'Büyük bir arpın yanında bir dinozor.'),
        _b('badmintoncu-dinozor', 'Badmintoncu dinozor', 'Dinozoru boya. Raketi var!', 'Filenin yanında raketli bir dinozor.'),
        _b('halterci-dinozor', 'Halterci dinozor', 'Dinozoru boya. Halter kaldırıyor!', 'Başının üstüne halter kaldıran bir dinozor.'),
        _b('beyzbolcu-dinozor', 'Beyzbolcu dinozor', 'Dinozoru boya. Sopası hazır!', 'Şapkalı, sopasıyla topu bekleyen bir dinozor.'),
        _b('parasutcu-dinozor', 'Paraşütçü dinozor', 'Dinozoru boya. Paraşütle iniyor!', 'Paraşütle süzülen bir dinozor.'),
        _b('taksici-dinozor', 'Taksici dinozor', 'Dinozoru boya. Taksisi bekliyor!', 'Şoför şapkalı, taksisinin yanında bir dinozor.'),
        _b('dokumaci-dinozor', 'Dokumacı dinozor', 'Dinozoru boya. Halı dokuyor!', 'Dokuma tezgâhının önünde bir dinozor.'),
        _b('ormanci-dinozor', 'Ormancı dinozor', 'Dinozoru boya. Dürbünle bakıyor!', 'Şapkalı, dürbünlü bir orman korucusu dinozor.'),
        _b('pastaci-dinozor', 'Pastacı dinozor', 'Dinozoru boya. Katlı pasta yaptı!', 'Aşçı şapkalı, katlı pastanın yanında bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('ates-cicegi', 'Ateş çiçeği', 'Ateş çiçeğini boya. Kıpkırmızı olsun!', 'Saksıda başak başak kırmızı çiçekler.'),
        _b('bromelya', 'Bromelya', 'Bromelyayı boya. Ortası renkli!', 'Uzun yapraklı, ortası renkli bir bromelya.'),
        _b('flamingo-cicegi', 'Flamingo çiçeği', 'Çiçeği boya. Yaprakları kalp gibi!', 'Kalp biçimli parlak çiçekleriyle bir flamingo çiçeği.'),
        _b('cicekli-merdiven', 'Çiçekli merdiven', 'Merdiveni boya. Her basamakta çiçek var!', 'Her basamağında saksı çiçeği olan bir merdiven.'),
        _b('cicekli-teraryum', 'Çiçekli teraryum', 'Teraryumu boya. İçinde çiçek var!', 'Cam fanus içinde çiçek ve sukulentler.'),
        _b('cicekli-hediye-kutusu', 'Çiçekli hediye kutusu', 'Kutuyu boya. Fiyonku var!', 'Çiçek desenli, fiyonklu bir hediye kutusu.'),
        _b('cicekli-posta-kutusu', 'Çiçekli posta kutusu', 'Posta kutusunu boya. Mektup gelmiş!', 'Dibi çiçekli, mektuplu bir posta kutusu.'),
        _b('cicekli-ayi', 'Çiçekli ayı', 'Ayıyı boya. Elinde çiçek var!', 'Kucağında çiçek buketi tutan bir ayı.'),
        _b('cicekli-fil', 'Çiçekli fil', 'Fili boya. Hortumunda çiçek var!', 'Hortumunda çiçek, başında çiçek tacı olan bir fil.'),
        _b('cicekli-salyangoz', 'Çiçekli salyangoz', 'Salyangozu boya. Kabuğunda çiçekler var!', 'Kabuğunda çiçekler taşıyan bir salyangoz.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 146) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 149 else 2 if i < 153 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 149 else 1 if i < 153 else 2])
        for i in range(146, 156)
    ],
    'noktalari-birlestir': [
        _n('ankara-kedisi', 'Ankara kedisi', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir Ankara kedisi.'),
        _n('col-tilkisi', 'Çöl tilkisi', 14, 'e', [5], [0, 1, 2, 3, 4, 6, 7], 'bir çöl tilkisi.'),
        _n('kopek-kulubesi', 'Köpek kulübesi', 16, 'ya', [1], [0, 2, 3, 4, 5, 6, 7], 'bir köpek kulübesi.'),
        _n('akvaryum', 'Akvaryum', 16, 'ya', [1], [0, 2, 3, 4, 5, 6, 7], 'bir akvaryum.'),
        _n('kagit-gemi', 'Kâğıt gemi', 18, 'e', [1], [0, 2, 3, 4, 5], 'bir kâğıt gemi.'),
        _n('simit-arabasi', 'Simit arabası', 18, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir simit arabası.'),
        _n('ceviz-agaci', 'Ceviz ağacı', 20, 'ye', [2], [0, 1, 3, 4, 5], 'bir ceviz ağacı.'),
        _n('domates-sepeti', 'Domates sepeti', 20, 'ye', [4], [0, 1, 2, 3, 5], 'bir domates sepeti.'),
        _n('cicekli-hediye-kutusu', 'Çiçekli hediye kutusu', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'çiçekli bir hediye kutusu.'),
        _n('cicekli-teraryum', 'Çiçekli teraryum', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'çiçekli bir teraryum.'),
    ],
    'sayilarla-boyama': [
        _s('amfibi-arac', 'Amfibi araç', [None, 5, 2, None, None, 1, None], 'amfibi araç.'),
        _s('benzin-istasyonu', 'Benzin istasyonu', [None, 3, 1, None, 5, None, 8], 'benzin istasyonu.'),
        _s('oto-yikama', 'Oto yıkama', [None, 7, 9, None, 1, None, None], 'oto yıkama.'),
        _s('polis-botu', 'Polis botu', [5, 1, 3, None, None, None, None], 'polis botu.'),
        _s('simit-arabasi', 'Simit arabası', [None, 9, 1, None, None, None, 3], 'simit arabası.'),
        _s('sebze-kamyonu', 'Sebze kamyonu', [None, 6, 3, None, None, None, None], 'sebze kamyonu.'),
        _s('ananas-evi', 'Ananas ev', [None, 2, None, 4, 6, None, None], 'ananas ev.'),
        _s('cicekli-hediye-kutusu', 'Çiçekli hediye kutusu', [None, 1, 3, None, 2, None, None], 'çiçekli hediye kutusu.'),
        _s('cicekli-posta-kutusu', 'Çiçekli posta kutusu', [None, 3, 5, None, 4, None, None], 'çiçekli posta kutusu.'),
        _s('kopek-kulubesi', 'Köpek kulübesi', [None, 7, 1, None, None, None, 3, None], 'köpek kulübesi.'),
    ],
    'labirent': [
        _l('dalmacyali-kopek-kulubesine', 'Dalmaçyalı kulübeye', 'Dalmaçyalıyı kulübesine götür.', 'dalmacyali', 'kopek-kulubesi', 7, 8, 171, 'Kolay'),
        _l('ankara-kedisi-baliga', 'Ankara kedisi balığa', 'Ankara kedisini balığa götür.', 'ankara-kedisi', 'balik', 7, 8, 172, 'Kolay'),
        _l('sahin-kus-yuvasina', 'Şahin yuvaya', 'Şahini kuş yuvasına götür.', 'sahin', 'kus-yuvasi', 9, 10, 173, 'Kolay'),
        _l('col-tilkisi-kaktuse', 'Çöl tilkisi kaktüse', 'Çöl tilkisini kaktüse götür.', 'col-tilkisi', 'kaktus', 9, 10, 174, 'Orta'),
        _l('karda-kopek-kopek-kulubesine', 'Karda köpek kulübeye', 'Karda oynayan köpeği kulübesine götür.', 'karda-kopek', 'kopek-kulubesi', 11, 12, 175, 'Orta'),
        _l('patenci-tavsan-havuca', 'Patenci tavşan havuca', 'Patenci tavşanı havuca götür.', 'patenci-tavsan', 'havuc', 11, 12, 176, 'Orta'),
        _l('simit-arabasi-tren-istasyonuna', 'Simit arabası istasyona', 'Simit arabasını tren istasyonuna götür.', 'simit-arabasi', 'tren-istasyonu', 13, 14, 177, 'Zor'),
        _l('sebze-kamyonu-pazar-tezgahina', 'Sebze kamyonu pazara', 'Sebze kamyonunu pazar tezgâhına götür.', 'sebze-kamyonu', 'pazar-tezgahi', 14, 15, 178, 'Zor'),
        _l('taksici-dinozor-benzin-istasyonuna', 'Taksici dinozor benzinliğe', 'Taksici dinozoru benzin istasyonuna götür.', 'taksici-dinozor', 'benzin-istasyonu', 16, 17, 179, 'En zor'),
        _l('ormanci-dinozor-ceviz-agacina', 'Ormancı dinozor ağaca', 'Ormancı dinozoru ceviz ağacına götür.', 'ormanci-dinozor', 'ceviz-agaci', 18, 19, 180, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('kopek-kulubesi', 'Köpek kulübesi', 'Kulübenin', 'Çatı, kapı ve köpek.'),
            ('akvaryum', 'Akvaryum', 'Akvaryumun', 'Cam, yosun ve balıklar.'),
            ('buz-cicekleri', 'Buz çiçekleri', 'Pencerenin', 'Çerçeve ve buz desenleri.'),
            ('kagit-gemi', 'Kâğıt gemi', 'Kâğıt geminin', 'Gövde, yelken ve bulutlar.'),
            ('oto-yikama', 'Oto yıkama', 'Oto yıkamanın', 'Fırçalar, araba ve köpükler.'),
            ('ananas-evi', 'Ananas ev', 'Ananas evin', 'Yapraklar, kapı ve pencereler.'),
            ('ceviz-agaci', 'Ceviz ağacı', 'Ağacın', 'Taç, dallar ve cevizler.'),
            ('bromelya', 'Bromelya', 'Bromelyanın', 'Saksı, yapraklar ve çiçek.'),
            ('cicekli-teraryum', 'Çiçekli teraryum', 'Teraryumun', 'Fanus, toprak ve çiçekler.'),
            ('cicekli-hediye-kutusu', 'Çiçekli hediye kutusu', 'Kutunun', 'Kutu, fiyonk ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('dalmacyali', 'Dalmaçyalı', 'Dalmaçyalı'), ('akvaryum', 'Akvaryum', 'akvaryum'),
            ('mandril', 'Mandril', 'mandril'), ('karaca', 'Karaca', 'karaca'), ('col-tilkisi', 'Çöl tilkisi', 'çöl tilkisi'),
            ('patenci-tavsan', 'Patenci tavşan', 'patenci tavşan'), ('sebze-adam', 'Sebze adam', 'sebze adam'),
            ('cicekli-ayi', 'Çiçekli ayı', 'çiçekli ayı'), ('kagit-ucak', 'Kâğıt uçak', 'kâğıt uçak'),
            ('flamingo-cicegi', 'Flamingo çiçeği', 'flamingo çiçeği'),
        ]
    ],
}
