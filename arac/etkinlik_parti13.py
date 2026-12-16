"""Günlük parti 12 (16 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim13  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-16'


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


MANDALA_TOHUM = {119: 1119, 125: 1125}

PARTI = {
    'hayvan-boyama': [
        _b('kokarca', 'Kokarca', 'Kokarcayı boya. Kuyruğu kabarık!', 'Kabarık kuyruklu, şeritli bir kokarca.'),
        _b('manda', 'Manda', 'Mandayı boya. Boynuzları geniş!', 'Geniş boynuzlu, iri bir manda.'),
        _b('kumru', 'Kumru', 'Kumruyu boya. Boynunda halka var!', 'Dalda oturan, boyun halkalı bir kumru.'),
        _b('saksagan', 'Saksağan', 'Saksağanı boya. Kuyruğu upuzun!', 'Uzun kuyruklu, alaca kanatlı bir saksağan.'),
        _b('kilic-baligi', 'Kılıç balığı', 'Kılıç balığını boya. Burnu kılıç gibi!', 'Burnu kılıç gibi uzun bir balık.'),
        _b('yak', 'Yak', 'Yakı boya. Tüyleri uzun!', 'Uzun tüylü, boynuzlu bir yak.'),
        _b('civciv', 'Civciv', 'Civcivi boya. Minicik ve tombul!', 'Tombul, perçemli bir civciv.'),
        _b('kuzu', 'Kuzu', 'Kuzuyu boya. Yünü kıvır kıvır!', 'Kıvırcık yünlü sevimli bir kuzu.'),
        _b('kangal-kopegi', 'Kangal köpeği', 'Kangalı boya. Yüzü koyu!', 'Koyu yüzlü, kıvrık kuyruklu bir Kangal köpeği.'),
        _b('cakal', 'Çakal', 'Çakalı boya. Kulakları sivri!', 'Sivri kulaklı, kabarık kuyruklu bir çakal.'),
    ],
    'kis-boyama': [
        _b('kizakli-kopek', 'Köpek kızağı', 'Köpeği boya. Kızağı çekiyor!', 'Çocuğu kızakta çeken bir köpek.'),
        _b('yilbasi-pazari', 'Yılbaşı pazarı', 'Pazarı boya. Işıklar yanıyor!', 'Işıklı, süslü bir yılbaşı pazarı tezgâhı.'),
        _b('karli-tren', 'Karlı tren', 'Treni boya. Üstü karla kaplı!', 'Karda ilerleyen, dumanı tüten bir tren.'),
        _b('kardan-dinozor', 'Kardan dinozor', 'Kardan dinozoru boya. Atkısı var!', 'Kardan yapılmış, atkılı bir dinozor.'),
        _b('kayak-evi', 'Kayak evi', 'Kayak evini boya. Kayaklar duvarda!', 'Karlı dağlarda, kayaklı bir ahşap ev.'),
        _b('kar-kureyen-cocuk', 'Kar küreyen çocuk', 'Çocuğu boya. Karı küreyle atıyor!', 'Küreğiyle kar temizleyen bir çocuk.'),
        _b('yilbasi-feneri', 'Yılbaşı feneri', 'Feneri boya. İçinde mum var!', 'İçinde mum yanan bir yılbaşı feneri.'),
        _b('kardan-kaplumbaga', 'Kardan kaplumbağa', 'Kardan kaplumbağayı boya. Beresi var!', 'Kardan yapılmış, bereli bir kaplumbağa.'),
        _b('karli-koy', 'Karlı köy', 'Köyü boya. Her yer karlı!', 'Kar yağan küçük bir köy.'),
        _b('kis-perisi', 'Kış perisi', 'Kış perisini boya. Asası yıldızlı!', 'Taçlı, yıldız asalı bir kış perisi.'),
    ],
    'tasit-boyama': [
        _b('polis-helikopteri', 'Polis helikopteri', 'Helikopteri boya. Tepe lambası var!', 'Tepe lambalı bir polis helikopteri.'),
        _b('tahta-araba', 'Tahta araba', 'Tahta arabayı boya. Yokuştan iniyor!', 'Yokuştan inen tahta bir yarış arabası.'),
        _b('buz-pisti-araci', 'Buz pisti aracı', 'Aracı boya. Buzu düzeltiyor!', 'Buz pistini düzelten bir araç.'),
        _b('asfalt-makinesi', 'Asfalt makinesi', 'Asfalt makinesini boya. Yolu yapıyor!', 'Yeni yol yapan bir asfalt makinesi.'),
        _b('cekcek', 'Çekçek', 'Çekçeği boya. İçi oyuncak dolu!', 'Oyuncak dolu, kollu bir çekçek.'),
        _b('dondurma-bisikleti', 'Dondurma bisikleti', 'Bisikleti boya. Dondurma satıyor!', 'Şemsiyeli bir dondurma bisikleti.'),
        _b('itfaiye-motoru', 'İtfaiye motosikleti', 'Motosikleti boya. Su tankı var!', 'Su tankı ve sirenleri olan bir itfaiye motosikleti.'),
        _b('lunapark-treni', 'Lunapark treni', 'Treni boya. Herkes kollarını kaldırmış!', 'Rayların tepesinde bir lunapark treni.'),
        _b('maden-arabasi', 'Maden arabası', 'Arabayı boya. Taş dolu!', 'Raylarda taş dolu bir maden arabası.'),
        _b('merdiven-araci', 'Merdiven aracı', 'Aracı boya. Uçağa merdiven uzatıyor!', 'Uçağa merdiven uzatan bir havalimanı aracı.'),
    ],
    'meyve-sebze-boyama': [
        _b('muz-salkimi', 'Muz salkımı', 'Muzları boya. Salkım salkım!', 'Saptan sarkan bir muz salkımı.'),
        _b('karpuz-dilimi', 'Karpuz dilimi', 'Karpuzu boya. Çekirdekleri var!', 'Tabakta çekirdekli bir karpuz dilimi.'),
        _b('elma-sepeti', 'Elma sepeti', 'Sepeti boya. Elma dolu!', 'Elma dolu, saplı bir sepet.'),
        _b('armut-agaci', 'Armut ağacı', 'Armut ağacını boya. Armutlar olgun!', 'Dallarında armutlar olan bir ağaç.'),
        _b('portakal-agaci', 'Portakal ağacı', 'Ağacı boya. Portakallar turuncu!', 'Saksıda portakallı bir ağaç.'),
        _b('kiraz-dali', 'Kiraz dalı', 'Kirazları boya. Çift çift!', 'Daldan sarkan çift kirazlar.'),
        _b('havuc-tarlasi', 'Havuç tarlası', 'Havuçları boya. Topraktan çıkıyorlar!', 'Topraktan başını uzatan havuçlar.'),
        _b('biber-dizisi', 'Biber dizisi', 'Biberleri boya. İpe dizilmiş!', 'İpe dizilip kurutulan biberler.'),
        _b('kabak-arabasi', 'Kabak araba', 'Kabak arabayı boya. Tekerleri var!', 'Tekerlekli, penceresi olan bir kabak araba.'),
        _b('tropik-meyveler', 'Tropik meyveler', 'Meyveleri boya. Ananas, mango, kivi!', 'Ananas, mango ve kivi dolu bir tabak.'),
    ],
    'dinozor-boyama': [
        _b('palyaco-dinozor', 'Palyaço dinozor', 'Dinozoru boya. Burnu kırmızı!', 'Külahlı, kırmızı burunlu bir palyaço dinozor.'),
        _b('dis-hekimi-dinozor', 'Diş hekimi dinozor', 'Dinozoru boya. Dişlere bakıyor!', 'Diş fırçası ve aynasıyla bir diş hekimi dinozor.'),
        _b('otobus-soforu-dinozor', 'Otobüs şoförü dinozor', 'Dinozoru boya. Otobüsü sürüyor!', 'Kasketiyle otobüs süren bir dinozor.'),
        _b('kasiyer-dinozor', 'Kasiyer dinozor', 'Dinozoru boya. Kasada çalışıyor!', 'Yazar kasanın başında bir dinozor.'),
        _b('balon-satici-dinozor', 'Balon satıcısı dinozor', 'Dinozoru boya. Balon satıyor!', 'Bir demet balon satan dinozor.'),
        _b('kopek-gezdiren-dinozor', 'Köpek gezdiren dinozor', 'Dinozoru boya. Köpeğini gezdiriyor!', 'Köpeğini yürüyüşe çıkaran bir dinozor.'),
        _b('kayikci-dinozor', 'Kayıkçı dinozor', 'Dinozoru boya. Kürek çekiyor!', 'Kayıkta kürek çeken bir dinozor.'),
        _b('dans-eden-dinozor', 'Dans eden dinozor', 'Dinozoru boya. Dans ediyor!', 'Etekli, dans eden bir dinozor.'),
        _b('eczaci-dinozor', 'Eczacı dinozor', 'Dinozoru boya. İlaç veriyor!', 'Rafların önünde ilaç kutusuyla bir dinozor.'),
        _b('geri-donusumcu-dinozor', 'Geri dönüşümcü dinozor', 'Dinozoru boya. Şişeyi kutuya atıyor!', 'Şişeyi geri dönüşüm kutusuna atan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('inci-cicegi', 'İnci çiçeği', 'İnci çiçeğini boya. Çiçekleri çan gibi!', 'Çan gibi minik çiçekleriyle bir inci çiçeği.'),
        _b('akasma', 'Akasma', 'Akasmayı boya. Kafese sarılıyor!', 'Kafese sarılan, altı yapraklı çiçekler.'),
        _b('funda', 'Funda', 'Fundayı boya. Çiçekleri minicik!', 'Minik çiçek dolu bir funda çalısı.'),
        _b('aycicegi-tarlasi', 'Ayçiçeği tarlası', 'Ayçiçeklerini boya. Güneşe bakıyorlar!', 'Güneşe dönen ayçiçekleriyle bir tarla.'),
        _b('gelincik-tarlasi', 'Gelincik tarlası', 'Gelincikleri boya. Kırmızı olsun!', 'Çayırda açmış gelincikler.'),
        _b('cicekli-araba', 'Çiçekli araba', 'Arabayı boya. Her yeri çiçek!', 'Çiçeklerle süslenmiş bir araba.'),
        _b('cicekli-ayakkabi', 'Çiçekli ayakkabı', 'Ayakkabıyı boya. Fiyonku var!', 'Fiyonklu, çiçek desenli bir ayakkabı.'),
        _b('cicekli-mektup', 'Çiçekli mektup', 'Mektubu boya. Çiçeklerle gelmiş!', 'Kalp mühürlü, çiçekli bir mektup.'),
        _b('cicekli-elbise', 'Çiçekli elbise', 'Elbiseyi boya. Çiçek desenli!', 'Askıda çiçek desenli bir elbise.'),
        _b('cicekli-fener', 'Çiçekli fener', 'Feneri boya. Çiçekleri var!', 'Çiçek desenli bir kâğıt fener.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 116) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 119 else 2 if i < 123 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 119 else 1 if i < 123 else 2])
        for i in range(116, 126)
    ],
    'noktalari-birlestir': [
        _n('karpuz-dilimi', 'Karpuz dilimi', 12, 'ye', [1], [2, 3, 4], 'bir karpuz dilimi.'),
        _n('civciv', 'Civciv', 14, 'e', [2], [1, 3, 4, 5, 6], 'bir civciv.'),
        _n('elma-sepeti', 'Elma sepeti', 14, 'e', [0], [1, 2, 3, 4], 'bir elma sepeti.'),
        _n('kumru', 'Kumru', 16, 'ya', [2], [1, 3, 4, 5, 6], 'bir kumru.'),
        _n('cicekli-fener', 'Çiçekli fener', 16, 'ya', [2], [0, 1, 3, 4, 5], 'çiçekli bir fener.'),
        _n('manda', 'Manda', 18, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir manda.'),
        _n('kilic-baligi', 'Kılıç balığı', 18, 'e', [2], [1, 3, 4, 5], 'bir kılıç balığı.'),
        _n('polis-helikopteri', 'Polis helikopteri', 20, 'ye', [3], [1, 2, 4, 5, 6], 'bir polis helikopteri.'),
        _n('kabak-arabasi', 'Kabak araba', 20, 'ye', [2], [1, 3, 4, 5], 'bir kabak araba.'),
        _n('kangal-kopegi', 'Kangal köpeği', 22, 'ye', [3], [1, 2, 4, 5, 6, 7], 'bir Kangal köpeği.'),
    ],
    'sayilarla-boyama': [
        _s('tropik-meyveler', 'Tropik meyveler', [None, 2, 4, 5, None, None], 'tropik meyveler.'),
        _s('polis-helikopteri', 'Polis helikopteri', [None, None, None, 3, 9, 1, None], 'polis helikopteri.'),
        _s('kabak-arabasi', 'Kabak araba', [None, None, 5, None, 2, None], 'kabak araba.'),
        _s('elma-sepeti', 'Elma sepeti', [7, 1, None, None, None], 'elma sepeti.'),
        _s('portakal-agaci', 'Portakal ağacı', [7, None, 4, 5, None], 'portakal ağacı.'),
        _s('yilbasi-pazari', 'Yılbaşı pazarı', [None, 1, 3, 7, None, None, None, None], 'yılbaşı pazarı.'),
        _s('karli-tren', 'Karlı tren', [None, None, 1, 3, None, None, None, None], 'karlı tren.'),
        _s('cicekli-araba', 'Çiçekli araba', [None, None, 8, 9, None, None], 'çiçekli araba.'),
        _s('gelincik-tarlasi', 'Gelincik tarlası', [4, None, 1, None, None, None], 'gelincik tarlası.'),
        _s('dondurma-bisikleti', 'Dondurma bisikleti', [None, None, 8, 3, None, None, None], 'dondurma bisikleti.'),
    ],
    'labirent': [
        _l('civciv-tavuga', 'Civciv tavuğa', 'Civcivi tavuğa götür.', 'civciv', 'tavuk', 7, 8, 141, 'Kolay'),
        _l('kuzu-koyuna', 'Kuzu koyuna', 'Kuzuyu koyuna götür.', 'kuzu', 'koyun', 7, 8, 142, 'Kolay'),
        _l('kokarca-mantara', 'Kokarca mantara', 'Kokarcayı mantara götür.', 'kokarca', 'mantar', 9, 10, 143, 'Kolay'),
        _l('kilic-baligi-denizaltiya', 'Kılıç balığı denizaltıya', 'Kılıç balığını denizaltıya götür.', 'kilic-baligi', 'denizalti', 9, 10, 144, 'Orta'),
        _l('kangal-kopegi-kemige', 'Kangal köpeği kemiğe', 'Kangal köpeğini kemiğe götür.', 'kangal-kopegi', 'kemik', 11, 12, 145, 'Orta'),
        _l('kizakli-kopek-igloya', 'Köpek kızağı igloya', 'Köpek kızağını igloya götür.', 'kizakli-kopek', 'iglo', 11, 12, 146, 'Orta'),
        _l('kardan-kaplumbaga-kardan-adama', 'Kardan kaplumbağa kardan adama', 'Kardan kaplumbağayı kardan adama götür.', 'kardan-kaplumbaga', 'kardan-adam', 13, 14, 147, 'Zor'),
        _l('tahta-araba-eve', 'Tahta araba eve', 'Tahta arabayı eve götür.', 'tahta-araba', 'ev', 14, 15, 148, 'Zor'),
        _l('otobus-soforu-dinozor-okul-otobusune', 'Şoför dinozor okul otobüsüne', 'Şoför dinozoru okul otobüsüne götür.', 'otobus-soforu-dinozor', 'okul-otobusu', 16, 17, 149, 'En zor'),
        _l('kopek-gezdiren-dinozor-dinozor-yuvasina', 'Köpekli dinozor yuvaya', 'Köpekli dinozoru dinozor yuvasına götür.', 'kopek-gezdiren-dinozor', 'dinozor-yuvasi', 18, 19, 150, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('manda', 'Manda', 'Mandanın', 'Boynuz, kulak ve bacak.'),
            ('civciv', 'Civciv', 'Civcivin', 'Kanat, göz ve ayak.'),
            ('yilbasi-feneri', 'Yılbaşı feneri', 'Fenerin', 'Gövde, tepe ve yıldız.'),
            ('kayak-evi', 'Kayak evi', 'Evin', 'Çatı, pencere ve kayak.'),
            ('polis-helikopteri', 'Polis helikopteri', 'Helikopterin', 'Pervane, cam ve kızak.'),
            ('karpuz-dilimi', 'Karpuz dilimi', 'Karpuzun', 'Kabuk ve çekirdekler.'),
            ('yilbasi-pazari', 'Yılbaşı pazarı', 'Pazarın', 'Çatı, tezgâh ve ışıklar.'),
            ('kiraz-dali', 'Kiraz dalı', 'Dalın', 'Yaprak ve kirazlar.'),
            ('cicekli-elbise', 'Çiçekli elbise', 'Elbisenin', 'Kol, etek ve çiçekler.'),
            ('cicekli-mektup', 'Çiçekli mektup', 'Mektubun', 'Zarf ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('kokarca', 'Kokarca', 'kokarca'), ('civciv', 'Civciv', 'civciv'), ('kumru', 'Kumru', 'kumru'),
            ('kardan-kaplumbaga', 'Kardan kaplumbağa', 'kardan kaplumbağa'), ('karli-tren', 'Karlı tren', 'karlı tren'),
            ('cekcek', 'Çekçek', 'çekçek'), ('maden-arabasi', 'Maden arabası', 'maden arabası'),
            ('karpuz-dilimi', 'Karpuz dilimi', 'karpuz dilimi'), ('kiraz-dali', 'Kiraz dalı', 'kiraz dalı'),
            ('cicekli-fener', 'Çiçekli fener', 'çiçekli fener'),
        ]
    ],
}
