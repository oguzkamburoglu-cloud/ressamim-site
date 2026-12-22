"""Günlük parti 19 (22 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim19  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-22'
MANDALA_TOHUM = {178: 1178}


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
        _b('beluga', 'Beluga', 'Belugayı boya. Bembeyaz ve gülüyor!', 'Yuvarlak alınlı, gülen bir beluga balinası.'),
        _b('gnu', 'Gnu', 'Gnuyu boya. Boynuzları kıvrık!', 'Savanda duran, kıvrık boynuzlu bir gnu.'),
        _b('deniz-inegi', 'Deniz ineği', 'Deniz ineğini boya. Suda süzülüyor!', 'Kaşık kuyruklu, tombul bir deniz ineği.'),
        _b('akbaba', 'Akbaba', 'Akbabayı boya. Dalda bekliyor!', 'Kuru dalda duran, tüylü yakalı bir akbaba.'),
        _b('albatros', 'Albatros', 'Albatrosu boya. Kanatları upuzun!', 'Denizin üstünde süzülen uzun kanatlı bir albatros.'),
        _b('oklu-kirpi', 'Oklu kirpi', 'Oklu kirpiyi boya. Okları upuzun!', 'Sırtı uzun oklarla dolu bir oklu kirpi.'),
        _b('ucan-sincap', 'Uçan sincap', 'Sincabı boya. Ağaçlar arasında süzülüyor!', 'İki ağaç arasında süzülen, kocaman gözlü bir sincap.'),
        _b('cekic-baligi', 'Çekiç balığı', 'Balığı boya. Başı çekiç gibi!', 'Başı çekiç biçimli bir köpek balığı.'),
        _b('ibibik', 'İbibik', 'İbibiği boya. Tepeliği tarak gibi!', 'Tarak tepelikli, çizgili kanatlı bir ibibik.'),
        _b('sinsila', 'Şinşila', 'Şinşilayı boya. Kulakları kocaman!', 'Kabarık kuyruklu, iri kulaklı bir şinşila.'),
    ],
    'kis-boyama': [
        _b('kardan-tilki', 'Kardan tilki', 'Kardan tilkiyi boya. Atkısı var!', 'Kar toplarından yapılmış, atkılı bir tilki.'),
        _b('kardan-koala', 'Kardan koala', 'Kardan koalayı boya. Kulakları kocaman!', 'Dal kollu, iri kulaklı bir kardan koala.'),
        _b('kayakci-kedi', 'Kayakçı kedi', 'Kediyi boya. Yokuştan kayıyor!', 'Bereli, batonlu, kayak yapan bir kedi.'),
        _b('kizakli-sincap', 'Kızaklı sincap', 'Sincabı boya. Kızakta ceviz taşıyor!', 'Kızağında cevizle kayan, atkılı bir sincap.'),
        _b('karli-otobus-duragi', 'Karlı otobüs durağı', 'Durağı boya. Çatısı karlı!', 'Bankı ve camı olan karlı bir otobüs durağı.'),
        _b('karli-tramvay', 'Karlı tramvay', 'Tramvayı boya. Kar yağıyor!', 'Çatısı karlı, raylarda giden bir tramvay.'),
        _b('kar-tanesi-yakalayan-cocuk', 'Kar tanesi yakalayan çocuk', 'Çocuğu boya. Kar tanelerini yakalıyor!', 'Kollarını açmış, kar tanelerini yakalayan bir çocuk.'),
        _b('kutup-ayisi-yavrusu', 'Kutup ayısı yavrusu', 'Yavruyu boya. Buzun üstünde oturuyor!', 'Buz kütlesinde oturan tombul bir kutup ayısı yavrusu.'),
        _b('karli-agac-evi', 'Karlı ağaç evi', 'Ağaç evini boya. Çatısı karlı!', 'İp merdivenli, çatısı karlı bir ağaç evi.'),
        _b('kar-botlu-ordek', 'Kar botlu ördek', 'Ördeği boya. Kar botları giymiş!', 'Atkılı, kar botları giymiş bir ördek.'),
    ],
    'tasit-boyama': [
        _b('tek-tekerlekli-bisiklet', 'Tek tekerlekli bisiklet', 'Bisikleti boya. Tek tekeri var!', 'Selesi ve pedalları olan tek tekerlekli bir bisiklet.'),
        _b('beton-pompasi', 'Beton pompası', 'Beton pompasını boya. Bomu katlanıyor!', 'Katlanır bomlu, hortumlu bir beton pompası kamyonu.'),
        _b('su-taksisi', 'Su taksisi', 'Su taksisini boya. Yolcu taşıyor!', 'Yuvarlak pencereli, tabelalı bir su taksisi.'),
        _b('yuruyen-merdiven', 'Yürüyen merdiven', 'Merdiveni boya. Kendi kendine çıkıyor!', 'Basamaklı, tırabzanlı bir yürüyen merdiven.'),
        _b('asansor', 'Asansör', 'Asansörü boya. Kapıları açılıyor!', 'İki kanatlı kapısı ve düğmeleri olan bir asansör.'),
        _b('itfaiye-istasyonu', 'İtfaiye istasyonu', 'İstasyonu boya. Kapıları kocaman!', 'Saatli, iki büyük kapılı bir itfaiye istasyonu.'),
        _b('buz-yelkenlisi', 'Buz yelkenlisi', 'Yelkenliyi boya. Buzda kayıyor!', 'Paten bıçaklı, iki yelkenli bir buz teknesi.'),
        _b('yol-cizgi-araci', 'Yol çizgi aracı', 'Aracı boya. Yola çizgi çekiyor!', 'Boya tanklı, yola çizgi çeken bir araç.'),
        _b('bisiklet-parki', 'Bisiklet parkı', 'Bisikletleri boya. Parkta duruyorlar!', 'Demir park yerinde iki bisiklet.'),
        _b('kanolu-araba', 'Kanolu araba', 'Arabayı boya. Üstünde kano var!', 'Tavanında kano taşıyan bir araba.'),
    ],
    'meyve-sebze-boyama': [
        _b('durian', 'Durian', 'Durianı boya. Dikenleri sivri!', 'Dikenli kabuklu iri bir durian ve dilimi.'),
        _b('mangostan', 'Mangostan', 'Mangostanı boya. İçi beyaz dilimli!', 'Yaprak taçlı bir mangostan ve açılmış yarısı.'),
        _b('sebze-pizzasi', 'Sebzeli pizza', 'Pizzayı boya. Üstü sebzeli!', 'Domates, biber ve zeytinli bir pizza.'),
        _b('meyveli-tart', 'Meyveli tart', 'Tartı boya. Üstü meyve dolu!', 'Çilekli, kivili, kremalı bir tart.'),
        _b('patlican-tarlasi', 'Patlıcan tarlası', 'Tarlayı boya. Patlıcanlar sarkıyor!', 'Güneşin altında sarkan patlıcanlar.'),
        _b('kuru-meyve-kasesi', 'Kuru meyve kasesi', 'Kaseyi boya. Kuru meyve dolu!', 'Kayısı, üzüm ve incir kurusuyla dolu bir kase.'),
        _b('biber-saksisi', 'Biber saksısı', 'Saksıyı boya. Biberler sarkıyor!', 'Biberleri sarkan bir saksı bitkisi.'),
        _b('sebze-cantasi', 'Sebze çantası', 'Çantayı boya. Sebze dolu!', 'Pırasa, domates ve havuç dolu bir file çanta.'),
        _b('karpuz-kayigi', 'Karpuz kayığı', 'Kayığı boya. Karpuzdan yapılmış!', 'Yarım karpuzdan, kavun yelkenli bir kayık.'),
        _b('avokado-ikizleri', 'Avokado ikizleri', 'Avokadoları boya. El ele tutuşuyorlar!', 'El ele tutuşan, gülen iki avokado yarısı.'),
    ],
    'dinozor-boyama': [
        _b('kurye-dinozor', 'Kurye dinozor', 'Dinozoru boya. Koli getiriyor!', 'Kepli, elinde koli olan bir kurye dinozor.'),
        _b('orgucu-dinozor', 'Örgücü dinozor', 'Dinozoru boya. Atkı örüyor!', 'Şişlerle atkı ören bir dinozor.'),
        _b('pamuk-sekerci-dinozor', 'Pamuk şekerci dinozor', 'Dinozoru boya. Pamuk şeker satıyor!', 'Tezgâh arabasında pamuk şeker satan bir dinozor.'),
        _b('fener-bekcisi-dinozor', 'Fener bekçisi dinozor', 'Dinozoru boya. Deniz fenerini bekliyor!', 'Elinde fenerle deniz fenerini bekleyen bir dinozor.'),
        _b('tubaci-dinozor', 'Tubacı dinozor', 'Dinozoru boya. Tuba çalıyor!', 'Kocaman tuba çalan bir dinozor.'),
        _b('cim-bicen-dinozor', 'Çim biçen dinozor', 'Dinozoru boya. Çim biçiyor!', 'Çim biçme makinesi iten bir dinozor.'),
        _b('yaprak-toplayan-dinozor', 'Yaprak toplayan dinozor', 'Dinozoru boya. Yaprak topluyor!', 'Tırmıkla sonbahar yapraklarını toplayan bir dinozor.'),
        _b('kabin-gorevlisi-dinozor', 'Kabin görevlisi dinozor', 'Dinozoru boya. İkram yapıyor!', 'Uçakta tepsiyle ikram yapan bir dinozor.'),
        _b('kus-gozlemcisi-dinozor', 'Kuş gözlemcisi dinozor', 'Dinozoru boya. Dürbünle bakıyor!', 'Dürbünle kuşları izleyen bir dinozor.'),
        _b('hokeyci-dinozor', 'Hokeyci dinozor', 'Dinozoru boya. Gol atıyor!', 'Buzda sopasıyla diske vuran bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('edelvays', 'Edelvays', 'Edelvaysı boya. Kayalıkta açmış!', 'Kayalıkta açan, yıldız biçimli bir edelvays.'),
        _b('husnuyusuf', 'Hüsnüyusuf', 'Çiçekleri boya. Küme küme açmış!', 'Küme küme açan üç hüsnüyusuf.'),
        _b('deve-tabani', 'Deve tabanı', 'Bitkiyi boya. Yaprakları delikli!', 'Saksıda delikli, iri yapraklı bir deve tabanı.'),
        _b('aloe', 'Aloe vera', 'Aloe verayı boya. Yaprakları kalın!', 'Saksıda kalın, kenarları dişli yapraklı bir aloe vera.'),
        _b('bonsai', 'Bonsai', 'Bonsaiyi boya. Minik bir ağaç!', 'Sığ saksıda kıvrık gövdeli minik bir ağaç.'),
        _b('sinekkapan', 'Sinekkapan', 'Bitkiyi boya. Ağızları kapanıyor!', 'Ağız gibi kapanan yapraklı bir sinekkapan.'),
        _b('cicekli-kedi', 'Çiçekli kedi', 'Kediyi boya. Başında çiçek tacı var!', 'Çimenlerde oturan, çiçek taçlı bir kedi.'),
        _b('tohum-paketi', 'Tohum paketi', 'Paketi boya. İçinden tohum dökülüyor!', 'Üstünde çiçek resmi olan bir tohum paketi.'),
        _b('cicekli-kurbaga', 'Çiçekli kurbağa', 'Kurbağayı boya. Başında çiçek var!', 'Nilüfer yaprağında oturan, çiçekli bir kurbağa.'),
        _b('dikey-bahce', 'Dikey bahçe', 'Bahçeyi boya. Duvarda büyüyor!', 'Duvar ceplerinde çiçek, yaprak ve çilek.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 176) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 179 else 2 if i < 183 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 179 else 1 if i < 183 else 2])
        for i in range(176, 186)
    ],
    'noktalari-birlestir': [
        _n('asansor', 'Asansör', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir asansör.'),
        _n('su-taksisi', 'Su taksisi', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir su taksisi.'),
        _n('beluga', 'Beluga', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir beluga.'),
        _n('gnu', 'Gnu', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir gnu.'),
        _n('karli-tramvay', 'Karlı tramvay', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'karlı bir tramvay.'),
        _n('beton-pompasi', 'Beton pompası', 18, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'bir beton pompası.'),
        _n('durian', 'Durian', 20, 'ye', [1], [0, 2, 3, 4], 'bir durian.'),
        _n('kardan-koala', 'Kardan koala', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'kardan bir koala.'),
        _n('deve-tabani', 'Deve tabanı', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir deve tabanı.'),
        _n('sinsila', 'Şinşila', 22, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir şinşila.'),
    ],
    'sayilarla-boyama': [
        _s('itfaiye-istasyonu', 'İtfaiye istasyonu', [None, 3, 2, None, 2, None, 6], 'itfaiye istasyonu.'),
        _s('asansor', 'Asansör', [None, 8, None, 9, 1, None, None], 'asansör.'),
        _s('karli-tramvay', 'Karlı tramvay', [None, None, 2, 9, 5, 3, None, None], 'karlı tramvay.'),
        _s('meyveli-tart', 'Meyveli tart', [None, 4, 9, 2, 5, None, None], 'meyveli tart.'),
        _s('gnu', 'Gnu', [None, None, None, 4, None, 8, None, None], 'gnu.'),
        _s('akbaba', 'Akbaba', [None, None, 4, 8, 9, None, 2, None], 'akbaba.'),
        _s('kardan-koala', 'Kardan koala', [None, 9, 7, 9, None, None, None, None], 'kardan koala.'),
        _s('cicekli-kurbaga', 'Çiçekli kurbağa', [3, 5, 5, None, None, 5, None], 'çiçekli kurbağa.'),
        _s('tohum-paketi', 'Tohum paketi', [None, 1, 6, 9, None, None], 'tohum paketi.'),
        _s('beton-pompasi', 'Beton pompası', [None, 1, 3, None, None, 6, None, None], 'beton pompası.'),
    ],
    'labirent': [
        _l('oklu-kirpi-elmaya', 'Oklu kirpi elmaya', 'Oklu kirpiyi elmaya götür.', 'oklu-kirpi', 'elma', 7, 8, 201, 'Kolay'),
        _l('ucan-sincap-cevize', 'Uçan sincap cevize', 'Uçan sincabı cevize götür.', 'ucan-sincap', 'ceviz', 7, 8, 202, 'Kolay'),
        _l('ibibik-kus-yuvasina', 'İbibik yuvaya', 'İbibiği kuş yuvasına götür.', 'ibibik', 'kus-yuvasi', 9, 10, 203, 'Kolay'),
        _l('kar-botlu-ordek-donmus-gole', 'Kar botlu ördek göle', 'Kar botlu ördeği donmuş göle götür.', 'kar-botlu-ordek', 'donmus-gol', 9, 10, 204, 'Orta'),
        _l('kayakci-kedi-kayak-evine', 'Kayakçı kedi kayak evine', 'Kayakçı kediyi kayak evine götür.', 'kayakci-kedi', 'kayak-evi', 11, 12, 205, 'Orta'),
        _l('kutup-ayisi-yavrusu-igloya', 'Ayı yavrusu igloya', 'Kutup ayısı yavrusunu igloya götür.', 'kutup-ayisi-yavrusu', 'iglo', 11, 12, 206, 'Orta'),
        _l('beluga-buzdagina', 'Beluga buzdağına', 'Belugayı buzdağına götür.', 'beluga', 'buzdagi', 13, 14, 207, 'Zor'),
        _l('su-taksisi-limana', 'Su taksisi limana', 'Su taksisini limana götür.', 'su-taksisi', 'liman', 14, 15, 208, 'Zor'),
        _l('pamuk-sekerci-dinozor-lunapark-trenine', 'Pamuk şekerci lunaparka', 'Pamuk şekerci dinozoru lunapark trenine götür.', 'pamuk-sekerci-dinozor', 'lunapark-treni', 16, 17, 209, 'En zor'),
        _l('kurye-dinozor-karli-posta-kutusuna', 'Kurye dinozor posta kutusuna', 'Kurye dinozoru karlı posta kutusuna götür.', 'kurye-dinozor', 'karli-posta-kutusu', 18, 19, 210, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('itfaiye-istasyonu', 'İtfaiye istasyonu', 'İstasyonun', 'Çatı, saat ve kapılar.'),
            ('asansor', 'Asansör', 'Asansörün', 'Kapılar, gösterge ve düğmeler.'),
            ('karli-otobus-duragi', 'Karlı otobüs durağı', 'Durağın', 'Çatı, cam ve bank.'),
            ('meyveli-tart', 'Meyveli tart', 'Tartın', 'Kap, krema ve meyveler.'),
            ('durian', 'Durian', 'Durianın', 'Dikenli kabuk ve sap.'),
            ('aloe', 'Aloe vera', 'Bitkinin', 'Saksı ve kalın yapraklar.'),
            ('edelvays', 'Edelvays', 'Çiçeğin', 'Taç yapraklar, sap ve yapraklar.'),
            ('tohum-paketi', 'Tohum paketi', 'Paketin', 'Paket, resim ve tohumlar.'),
            ('sebze-pizzasi', 'Sebzeli pizza', 'Pizzanın', 'Hamur, dilimler ve sebzeler.'),
            ('biber-saksisi', 'Biber saksısı', 'Saksının', 'Saksı, yapraklar ve biberler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('beluga', 'Beluga', 'beluga'), ('ibibik', 'İbibik', 'ibibik'), ('oklu-kirpi', 'Oklu kirpi', 'oklu kirpi'),
            ('kardan-tilki', 'Kardan tilki', 'kardan tilki'), ('kutup-ayisi-yavrusu', 'Kutup ayısı yavrusu', 'kutup ayısı yavrusu'),
            ('tek-tekerlekli-bisiklet', 'Tek tekerlekli bisiklet', 'tek tekerlekli bisiklet'),
            ('avokado-ikizleri', 'Avokado ikizleri', 'avokado ikizleri'), ('cicekli-kedi', 'Çiçekli kedi', 'çiçekli kedi'),
            ('sinekkapan', 'Sinekkapan', 'sinekkapan'), ('bonsai', 'Bonsai', 'bonsai'),
        ]
    ],
}
