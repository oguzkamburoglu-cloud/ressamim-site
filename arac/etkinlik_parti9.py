"""Günlük parti 8 (12 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim9  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-12'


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
        _b('sinek-kusu', 'Sinek kuşu', 'Sinek kuşunu boya. Çiçeğe uçuyor!', 'Çiçeğe uçan minik bir sinek kuşu.'),
        _b('kizil-panda', 'Kızıl panda', 'Kızıl pandayı boya. Yanakları beyaz!', 'Önden bakan, sivri kulaklı bir kızıl panda.'),
        _b('deniz-kaplumbagasi', 'Deniz kaplumbağası', 'Kaplumbağayı boya. Denizde yüzüyor!', 'Yüzgeçli, desenli kabuklu bir deniz kaplumbağası.'),
        _b('leylek', 'Leylek', 'Leyleği boya. Gagası uzun!', 'Uzun bacaklı, uzun gagalı bir leylek.'),
        _b('porsuk', 'Porsuk', 'Porsuğu boya. Yüzünde şerit var!', 'Şeritli yüzlü, kısa bacaklı bir porsuk.'),
        _b('karga', 'Karga', 'Kargayı boya. Direkte duruyor!', 'Direğin üstünde duran bir karga.'),
        _b('ceylan', 'Ceylan', 'Ceylanı boya. Boynuzları kıvrık!', 'İnce bacaklı, kıvrık boynuzlu bir ceylan.'),
        _b('kanarya', 'Kanarya', 'Kanaryayı boya. Sarı mı olsun?', 'Kafeste tünekte duran bir kanarya.'),
        _b('orumcek', 'Örümcek', 'Örümceği boya. Sekiz bacağı var!', 'İpinden sarkan, gülen bir örümcek.'),
        _b('agackakan', 'Ağaçkakan', 'Ağaçkakanı boya. Ağacı tıklatıyor!', 'Ağaç gövdesinde duran bir ağaçkakan.'),
    ],
    'kis-boyama': [
        _b('yilbasi-susu', 'Yılbaşı süsü', 'Süsü boya. Yıldızları var!', 'Yıldızlı, şeritli bir yılbaşı süsü.'),
        _b('kis-uykusu', 'Kış uykusundaki ayı', 'Ayıyı boya. Mağarada uyuyor!', 'Mağarada uyuyan bir ayı.'),
        _b('kis-sincabi', 'Kovuktaki sincap', 'Sincabı boya. Palamudu var!', 'Ağaç kovuğunda palamutlu bir sincap.'),
        _b('kayak-teleferigi', 'Telesiyej', 'Telesiyeji boya. Dağa çıkıyor!', 'İki çocuklu bir telesiyej.'),
        _b('karli-orman', 'Karlı orman', 'Ormanı boya. Ay doğdu!', 'Karlı çamlar ve ay.'),
        _b('cay-bardagi', 'Çay bardağı', 'Çay bardağını boya. Sıcacık!', 'Tabakta buharı tüten bir çay bardağı.'),
        _b('kurklu-sapka', 'Kulaklı kürk şapka', 'Şapkayı boya. Kulakları ısıtır!', 'Kulaklı, kürklü bir kış şapkası.'),
        _b('kardan-penguen', 'Kardan penguen', 'Kardan pengueni boya.', 'Kardan yapılmış, bereli bir penguen.'),
        _b('kardan-tavsan', 'Kardan tavşan', 'Kardan tavşanı boya.', 'Kardan yapılmış, atkılı bir tavşan.'),
        _b('kis-cucesi', 'Kış cücesi', 'Cüceyi boya. Şapkası uzun!', 'Sakallı, sivri şapkalı bir cüce.'),
    ],
    'tasit-boyama': [
        _b('romorkor', 'Römorkör', 'Römorkörü boya. Gemileri çekiyor!', 'Bacalı, lastikli küçük bir römorkör.'),
        _b('carkli-vapur', 'Çarklı vapur', 'Vapuru boya. Çarkı dönüyor!', 'İki bacalı, çarklı bir vapur.'),
        _b('atv', 'Dört tekerli motor', 'Motoru boya. Dört tekeri var!', 'Büyük tekerli, dört tekerli bir motor.'),
        _b('klasik-araba', 'Klasik araba', 'Eski arabayı boya.', 'Çamurluklu, eski model bir araba.'),
        _b('itfaiye-botu', 'İtfaiye botu', 'Botu boya. Su püskürtüyor!', 'Su püskürten bir itfaiye botu.'),
        _b('sepetli-motor', 'Sepetli motosiklet', 'Motosikleti boya. Sepeti var!', 'Yanında sepeti olan bir motosiklet.'),
        _b('bebek-arabasi', 'Bebek arabası', 'Bebek arabasını boya.', 'Tenteli bir bebek arabası.'),
        _b('dizel-lokomotif', 'Lokomotif', 'Lokomotifi boya. Farları yanıyor!', 'Önden bakan bir lokomotif.'),
        _b('katamaran', 'Katamaran', 'Katamaranı boya. İki gövdesi var!', 'İki gövdeli, yelkenli bir tekne.'),
        _b('gezi-treni', 'Gezi treni', 'Gezi trenini boya. Vagonları var!', 'İki vagonlu küçük bir gezi treni.'),
    ],
    'meyve-sebze-boyama': [
        _b('zeytin', 'Zeytin', 'Zeytinleri boya. Yeşil mi, siyah mı?', 'Dalda zeytinler ve yapraklar.'),
        _b('aci-biber', 'Acı biber', 'Acı biberleri boya. Kırmızı olsun!', 'Kıvrık iki acı biber.'),
        _b('nane', 'Nane', 'Naneyi boya. Yaprakları yeşil!', 'Yaprakları karşılıklı bir nane dalı.'),
        _b('rezene', 'Rezene', 'Rezeneyi boya.', 'Saplı, tüylü yapraklı bir rezene.'),
        _b('pazi', 'Pazı', 'Pazıyı boya. Sapları renkli olsun!', 'Büyük yapraklı bir demet pazı.'),
        _b('frenk-uzumu', 'Frenk üzümü', 'Frenk üzümlerini boya. Kırmızı mı?', 'Dalda salkım salkım frenk üzümü.'),
        _b('musmula', 'Muşmula', 'Muşmulayı boya.', 'Taçlı, yuvarlak bir muşmula.'),
        _b('nohut', 'Nohut', 'Nohutları boya. Kasede!', 'Kasede nohutlar.'),
        _b('kiraz-domates', 'Çeri domates', 'Domatesleri boya. Minicikler!', 'Dalda minik domatesler.'),
        _b('limonata', 'Limonata', 'Limonatayı boya. Serinletir!', 'Limonlu bir sürahi ve bardak.'),
    ],
    'dinozor-boyama': [
        _b('kemanci-dinozor', 'Kemancı dinozor', 'Dinozoru boya. Keman çalıyor!', 'Keman çalan bir dinozor.'),
        _b('ogretmen-dinozor', 'Öğretmen dinozor', 'Dinozoru boya. Tahtada şekiller var!', 'Tahtayı gösteren bir dinozor.'),
        _b('firinci-dinozor', 'Fırıncı dinozor', 'Dinozoru boya. Ekmek pişiriyor!', 'Fırının yanında şapkalı bir dinozor.'),
        _b('basketbolcu-dinozor', 'Basketbolcu dinozor', 'Dinozoru boya. Potaya atıyor!', 'Potaya top atan bir dinozor.'),
        _b('insaatci-dinozor', 'İnşaatçı dinozor', 'Dinozoru boya. Duvar örüyor!', 'Baretli, tuğla duvarlı bir dinozor.'),
        _b('cicekci-dinozor', 'Çiçekçi dinozor', 'Dinozoru boya. Çiçek veriyor!', 'Çiçek kovasının yanında bir dinozor.'),
        _b('golfcu-dinozor', 'Golfçü dinozor', 'Dinozoru boya. Golf oynuyor!', 'Golf sopalı bir dinozor.'),
        _b('piyanist-dinozor', 'Piyanist dinozor', 'Dinozoru boya. Piyano çalıyor!', 'Piyano çalan bir dinozor.'),
        _b('okcu-dinozor', 'Okçu dinozor', 'Dinozoru boya. Ok hedefte!', 'Yay ve hedefli bir dinozor.'),
        _b('robotcu-dinozor', 'Robot yapan dinozor', 'Dinozoru boya. Robot yapıyor!', 'Robot yapan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('hercai-menekse', 'Hercai menekşe', 'Hercai menekşeyi boya.', 'Beş yapraklı bir hercai menekşe.'),
        _b('zakkum', 'Zakkum', 'Zakkum çiçeklerini boya.', 'Dallarında küme küme çiçekler.'),
        _b('hibiskus', 'Hibiskus', 'Hibiskusu boya. Kocaman!', 'Uzun başçıklı, büyük bir çiçek.'),
        _b('frangipani', 'Frangipani', 'Frangipani çiçeklerini boya.', 'Fırıldak gibi iki çiçek.'),
        _b('devedikeni', 'Devedikeni', 'Devedikenini boya. Mor mu?', 'Dikenli yapraklı bir devedikeni.'),
        _b('filiz', 'Tohumdan çiçeğe', 'Saksıları boya. Çiçek büyüyor!', 'Tohum, filiz ve çiçek.'),
        _b('sukulent', 'Sukulent', 'Sukulenti boya. Saksıda!', 'Saksıda etli yapraklı bir bitki.'),
        _b('cicekli-kupa', 'Çiçekli fincan', 'Fincanı boya. Çiçek açmış!', 'İçinden çiçekler çıkan bir fincan.'),
        _b('cicekli-kalp', 'Çiçekli kalp', 'Kalbi boya. Çiçeklerle süslü!', 'Çiçeklerle süslü bir kalp.'),
        _b('cicek-saati', 'Çiçek saat', 'Çiçek saati boya.', 'Ortasında saat olan bir çiçek.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 76) % 3],
         ('mandala', ({77: 1077, 84: 1084, 85: 1085}.get(i, i), 1 if i < 79 else 2 if i < 83 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 79 else 1 if i < 83 else 2])
        for i in range(76, 86)
    ],
    'noktalari-birlestir': [
        _n('musmula', 'Muşmula', 12, 'ye', [1], [0, 2, 3], 'bir muşmula.'),
        _n('yilbasi-susu', 'Yılbaşı süsü', 14, 'e', [2], [0, 1, 3, 4], 'bir yılbaşı süsü.'),
        _n('cay-bardagi', 'Çay bardağı', 14, 'e', [1], [0, 2, 3, 4, 5], 'bir çay bardağı.'),
        _n('kurklu-sapka', 'Kulaklı kürk şapka', 16, 'ya', [1], [0, 2, 3, 4, 5], 'kulaklı bir şapka.'),
        _n('deniz-kaplumbagasi', 'Deniz kaplumbağası', 16, 'ya', [2], [0, 1, 3, 4, 5], 'bir deniz kaplumbağası.'),
        _n('karga', 'Karga', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir karga.'),
        _n('kardan-tavsan', 'Kardan tavşan', 18, 'e', [0], [1, 2, 3, 4, 5, 6], 'kardan bir tavşan.'),
        _n('romorkor', 'Römorkör', 20, 'ye', [1], [0, 2, 3, 4, 5], 'bir römorkör.'),
        _n('bebek-arabasi', 'Bebek arabası', 20, 'ye', [2], [0, 1, 3, 4, 5], 'bir bebek arabası.'),
        _n('limonata', 'Limonata', 22, 'ye', [0], [1, 2, 3, 4, 5, 6], 'bir sürahi limonata.'),
    ],
    'sayilarla-boyama': [
        _s('kizil-panda', 'Kızıl panda', [7, 5, None, None, None], 'kızıl panda.'),
        _s('deniz-kaplumbagasi', 'Deniz kaplumbağası', [4, 4, 7, None, None, 9], 'deniz kaplumbağası.'),
        _s('kanarya', 'Kanarya', [None, None, None, 2, 2, 2, None, 3], 'sarı kanarya.'),
        _s('yilbasi-susu', 'Yılbaşı süsü', [None, 2, 1, None, None], 'yılbaşı süsü.'),
        _s('kurklu-sapka', 'Kulaklı kürk şapka', [7, 3, 9, None, None, None], 'kürk şapka.'),
        _s('klasik-araba', 'Klasik araba', [1, None, None, 9, None, None], 'klasik araba.'),
        _s('katamaran', 'Katamaran', [3, 1, 7, None, 2, None], 'katamaran.'),
        _s('aci-biber', 'Acı biber', [1, 4, 1, 4, None], 'kırmızı acı biber.'),
        _s('musmula', 'Muşmula', [None, 7, None, None], 'kahverengi muşmula.'),
        _s('hibiskus', 'Hibiskus', [4, 8, None, None], 'pembe hibiskus.'),
    ],
    'labirent': [
        _l('sinek-kusu-hibiskusa', 'Sinek kuşu hibiskusa', 'Sinek kuşunu çiçeğe götür.', 'sinek-kusu', 'hibiskus', 7, 8, 101, 'Kolay'),
        _l('kizil-panda-elmaya', 'Kızıl panda elmaya', 'Kızıl pandayı elmaya götür.', 'kizil-panda', 'elma', 7, 8, 102, 'Kolay'),
        _l('karga-misira', 'Karga mısıra', 'Kargayı mısıra götür.', 'karga', 'misir', 9, 10, 103, 'Kolay'),
        _l('porsuk-mantara', 'Porsuk mantara', 'Porsuğu mantara götür.', 'porsuk', 'mantar', 9, 10, 104, 'Orta'),
        _l('deniz-kaplumbagasi-deniz-yildizina', 'Deniz kaplumbağası deniz yıldızına', 'Kaplumbağayı deniz yıldızına götür.', 'deniz-kaplumbagasi', 'deniz-yildizi', 11, 12, 105, 'Orta'),
        _l('kis-sincabi-kestaneye', 'Sincap kestaneye', 'Sincabı kestaneye götür.', 'kis-sincabi', 'kestane', 11, 12, 106, 'Orta'),
        _l('kis-cucesi-yilbasi-agacina', 'Cüce yılbaşı ağacına', 'Cüceyi yılbaşı ağacına götür.', 'kis-cucesi', 'yilbasi-agaci', 13, 14, 107, 'Zor'),
        _l('romorkor-kargo-gemisine', 'Römorkör kargo gemisine', 'Römorkörü kargo gemisine götür.', 'romorkor', 'kargo-gemisi', 14, 15, 108, 'Zor'),
        _l('golfcu-dinozor-golf-arabasina', 'Golfçü dinozor golf arabasına', 'Golfçü dinozoru golf arabasına götür.', 'golfcu-dinozor', 'golf-arabasi', 16, 17, 109, 'En zor'),
        _l('insaatci-dinozor-beton-mikserine', 'İnşaatçı dinozor beton mikserine', 'İnşaatçı dinozoru beton mikserine götür.', 'insaatci-dinozor', 'beton-mikseri', 18, 19, 110, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('kizil-panda', 'Kızıl panda', 'Pandanın', 'Kulak, yanak ve göz.'),
            ('orumcek', 'Örümcek', 'Örümceğin', 'Bacaklar, göz ve desen.'),
            ('deniz-kaplumbagasi', 'Deniz kaplumbağası', 'Kaplumbağanın', 'Yüzgeçler ve kabuk.'),
            ('yilbasi-susu', 'Yılbaşı süsü', 'Süsün', 'Top, şeritler ve yıldızlar.'),
            ('kurklu-sapka', 'Kulaklı kürk şapka', 'Şapkanın', 'Kulaklık, kürk ve ip.'),
            ('kis-cucesi', 'Kış cücesi', 'Cücenin', 'Şapka, sakal ve eldiven.'),
            ('dizel-lokomotif', 'Lokomotif', 'Lokomotifin', 'Cam, far ve tekerlek.'),
            ('hercai-menekse', 'Hercai menekşe', 'Çiçeğin', 'Taç yaprakları ve yapraklar.'),
            ('sukulent', 'Sukulent', 'Bitkinin', 'Yapraklar ve saksı.'),
            ('cicekli-kalp', 'Çiçekli kalp', 'Kalbin', 'Kalp, çiçekler ve fiyonk.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('sinek-kusu', 'Sinek kuşu', '6 adımda sinek kuşu.'), ('karga', 'Karga', '5 adımda karga.'),
            ('porsuk', 'Porsuk', '5 adımda porsuk.'), ('ceylan', 'Ceylan', '5 adımda ceylan.'),
            ('leylek', 'Leylek', '5 adımda leylek.'), ('kardan-tavsan', 'Kardan tavşan', '6 adımda kardan tavşan.'),
            ('kardan-penguen', 'Kardan penguen', '6 adımda kardan penguen.'), ('klasik-araba', 'Klasik araba', '5 adımda klasik araba.'),
            ('sepetli-motor', 'Sepetli motosiklet', '5 adımda sepetli motosiklet.'), ('agackakan', 'Ağaçkakan', '5 adımda ağaçkakan.'),
        ]
    ],
}
