"""Günlük parti 24 (27 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim24  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-27'
MANDALA_TOHUM = {226: 1226, 228: 1228}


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
        _b('manul', 'Manul', 'Manulu boya. Yüzü yassı!', 'Kayalıkta oturan, yassı yüzlü, kabarık tüylü bir manul (Pallas kedisi).'),
        _b('takin', 'Takin', 'Takini boya. Boynuzları kıvrık!', 'Dağların arasında duran, kıvrık boynuzlu iri bir takin.'),
        _b('ekidna', 'Ekidna', 'Ekidnayı boya. Sırtı dikenli!', 'Dikenli sırtı ve upuzun ince burnuyla bir ekidna.'),
        _b('koati', 'Koati', 'Koatiyi boya. Kuyruğu halkalı!', 'Dalda yürüyen, halkalı kuyruğunu dik tutan uzun burunlu bir koati.'),
        _b('turako', 'Turako', 'Turakoyu boya. Tepesi tüylü!', 'Dalda tünemiş, tepesi tüylü, uzun kuyruklu bir turako kuşu.'),
        _b('sekreter-kusu', 'Sekreter kuşu', 'Sekreter kuşunu boya. Tepesi tüylü!', 'Upuzun bacaklı, tepesinde tüy demeti olan bir sekreter kuşu.'),
        _b('yalicapkini', 'Yalıçapkını', 'Yalıçapkınını boya. Gagası sivri!', 'Suyun üstündeki dalda duran, sivri gagalı bir yalıçapkını.'),
        _b('bilbi', 'Bilbi', 'Bilbiyi boya. Kulakları upuzun!', 'Kumda duran, upuzun kulaklı ve sivri burunlu bir bilbi.'),
        _b('pabuc-gagali', 'Pabuç gagalı', 'Pabuç gagalıyı boya. Gagası pabuç gibi!', 'Bataklıkta duran, pabuç gibi kocaman gagalı bir kuş.'),
        _b('dikdik', 'Dikdik', 'Dikdiki boya. Gözleri kocaman!', 'İnce bacaklı, iri gözlü, minicik boynuzlu bir dikdik antilobu.'),
    ],
    'kis-boyama': [
        _b('kardan-hipopotam', 'Kardan hipopotam', 'Kardan hipopotamı boya. Atkısı var!', 'Geniş burunlu, atkılı, dal kollu bir kardan hipopotam.'),
        _b('kardan-horoz', 'Kardan horoz', 'Kardan horozu boya. İbiği kırmızı!', 'İbikli, gagalı, düğmeli bir kardan horoz.'),
        _b('kardan-salyangoz', 'Kardan salyangoz', 'Kardan salyangozu boya. Kabuğu kardan!', 'Kardan kabuğu ve atkısıyla gülümseyen bir salyangoz.'),
        _b('kardan-yengec', 'Kardan yengeç', 'Kardan yengeci boya. Bere takmış!', 'Bereli, kıskaçlı, dal bacaklı bir kardan yengeç.'),
        _b('kizakli-baykus', 'Kızaklı baykuş', 'Baykuşu boya. Kızakla kayıyor!', 'Atkısını takıp kızakla yokuştan kayan bir baykuş.'),
        _b('kayakci-maymun', 'Kayakçı maymun', 'Maymunu boya. Kayak yapıyor!', 'Ponponlu bereli, batonlarıyla kayak yapan bir maymun.'),
        _b('patenci-zurafa', 'Patenci zürafa', 'Zürafayı boya. Buzda kayıyor!', 'Atkılı, buz pateni yapan uzun boyunlu bir zürafa.'),
        _b('karli-kopek-kulubesi', 'Karlı köpek kulübesi', 'Kulübeyi boya. İçinde köpek var!', 'Çatısı karlı, kapısından bir köpeğin baktığı kulübe.'),
        _b('karli-bahce-kapisi', 'Karlı bahçe kapısı', 'Kapıyı boya. Direklerinde kar var!', 'Taş direkli, kemerli, üstü karlı bir bahçe kapısı.'),
        _b('karli-cit', 'Karlı çit', 'Çiti boya. Üstünde kuşlar var!', 'Uçları karlı tahta bir çit ve üstünde iki kuş.'),
    ],
    'tasit-boyama': [
        _b('gulet', 'Gulet', 'Guleti boya. İki direği var!', 'İki direkli, yelkenli, ahşap gövdeli bir gulet.'),
        _b('carpisan-araba', 'Çarpışan araba', 'Çarpışan arabayı boya. Lastik tamponu var!', 'Kalın lastik tamponlu, direği tavana değen bir çarpışan araba.'),
        _b('esek-arabasi', 'Eşek arabası', 'Eşek arabasını boya. Karpuz taşıyor!', 'Kasası karpuz dolu, tahta tekerlekli, eşeğin çektiği bir araba.'),
        _b('mars-gezgini', 'Mars gezgini', 'Gezgini boya. Kızıl gezegende geziyor!', 'Güneş panelli, kamera direkli, altı tekerlekli bir Mars gezgini.'),
        _b('kurek-teknesi', 'Kürek teknesi', 'Tekneyi boya. Üç kişi kürek çekiyor!', 'Üç kürekçinin birlikte kürek çektiği ince uzun bir tekne.'),
        _b('gunes-enerjili-araba', 'Güneş enerjili araba', 'Arabayı boya. Üstünde güneş paneli var!', 'Yassı gövdeli, üstü güneş panelli, damla kokpitli bir araba.'),
        _b('yatik-bisiklet', 'Yatık bisiklet', 'Bisikleti boya. Selesi yaslanmalı!', 'Alçak kadrolu, sırtlıklı selesi ve bayrağı olan bir yatık bisiklet.'),
        _b('tarak-gemisi', 'Tarak gemisi', 'Gemiyi boya. Kepçesi suda!', 'Kepçesiyle denizin dibini temizleyen bir tarak gemisi.'),
        _b('el-arabasi', 'El arabası', 'El arabasını boya. Kabak dolu!', 'Tek tekerlekli, kasası kabak dolu bir el arabası.'),
        _b('deniz-ambulansi', 'Deniz ambulansı', 'Deniz ambulansını boya. Lambası yanıyor!', 'Tepesinde lambası, yanında can simidi olan bir deniz ambulansı.'),
    ],
    'meyve-sebze-boyama': [
        _b('agac-domatesi', 'Ağaç domatesi', 'Ağaç domatesini boya. Yumurta gibi!', 'Dalda sallanan yumurta biçimli ağaç domatesi ve kesilmiş yarısı.'),
        _b('seker-elmasi', 'Şeker elması', 'Şeker elmasını boya. Kabuğu boğum boğum!', 'Tabakta duran, kabuğu boğum boğum bir şeker elması.'),
        _b('yilan-meyvesi', 'Yılan meyvesi', 'Yılan meyvesini boya. Kabuğu pul pul!', 'Pul pul kabuklu bir yılan meyvesi ve soyulmuş hâli.'),
        _b('kan-portakali', 'Kan portakalı', 'Kan portakalını boya. İçi kıpkırmızı!', 'Bütün ve kesilmiş yarısıyla içi kırmızı bir kan portakalı.'),
        _b('yenidunya', 'Yenidünya', 'Yenidünyaları boya. Salkım salkım!', 'Dalda salkım salkım yenidünyalar ve tabakta iri çekirdekli olanlar.'),
        _b('kocayemis', 'Kocayemiş', 'Kocayemişleri boya. Yuvarlak ve pütürlü!', 'Dalda ve kâsede yuvarlak, pütürlü kocayemiş meyveleri.'),
        _b('bambu-filizi', 'Bambu filizi', 'Bambu filizlerini boya. Topraktan çıkıyor!', 'Bambu saplarının arasında topraktan çıkan sivri bambu filizleri.'),
        _b('lotus-koku', 'Lotus kökü', 'Lotus kökünü boya. Dilimleri delikli!', 'Boğumlu uzun bir lotus kökü ve delikli dilimleri.'),
        _b('wasabi', 'Vasabi', 'Vasabiyi boya. Yaprakları yuvarlak!', 'Kalın kökü, uzun sapları ve yuvarlak yapraklarıyla vasabi bitkisi.'),
        _b('kestane-kabagi', 'Kestane kabağı', 'Kestane kabağını boya. Dilim dilim!', 'Basık, dilimli, yapraklı ve sapı kıvrık bir kestane kabağı.'),
    ],
    'dinozor-boyama': [
        _b('cicek-toplayan-dinozor', 'Çiçek toplayan dinozor', 'Dinozoru boya. Çiçek topluyor!', 'Çayırda çiçek toplayıp sepetine koyan bir dinozor.'),
        _b('tohum-eken-dinozor', 'Tohum eken dinozor', 'Dinozoru boya. Tohum ekiyor!', 'Toprağa tohum serpen ve fidesini izleyen bir dinozor.'),
        _b('kule-yapan-dinozor', 'Kule yapan dinozor', 'Dinozoru boya. Bloklardan kule yapıyor!', 'Oyuncak bloklardan kule yapan bir dinozor.'),
        _b('mektup-yazan-dinozor', 'Mektup yazan dinozor', 'Dinozoru boya. Mektup yazıyor!', 'Masasında kalemiyle mektup yazan bir dinozor.'),
        _b('balon-sisiren-dinozor', 'Balon şişiren dinozor', 'Dinozoru boya. Balon şişiriyor!', 'Pompasıyla kocaman bir balon şişiren dinozor.'),
        _b('bulut-izleyen-dinozor', 'Bulut izleyen dinozor', 'Dinozoru boya. Bulutlara bakıyor!', 'Tepede durup bulutları ve güneşi izleyen bir dinozor.'),
        _b('kus-besleyen-dinozor', 'Kuş besleyen dinozor', 'Dinozoru boya. Kuşlara yem veriyor!', 'Kuş yemliğinin yanında kuşları besleyen bir dinozor.'),
        _b('kalimbaci-dinozor', 'Kalimbacı dinozor', 'Dinozoru boya. Kalimba çalıyor!', 'Sahnede başparmaklarıyla kalimba çalan bir dinozor.'),
        _b('kastanyetci-dinozor', 'Kastanyetçi dinozor', 'Dinozoru boya. Kastanyet çalıyor!', 'Sahnede kastanyetlerini tıkırdatan bir dinozor.'),
        _b('resim-asan-dinozor', 'Resim asan dinozor', 'Dinozoru boya. Resmini duvara asıyor!', 'Çekiciyle duvara resim çerçevesi asan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('kaplan-zambagi', 'Kaplan zambağı', 'Kaplan zambaklarını boya. Benekli!', 'Geriye kıvrık benekli taç yaprakları olan kaplan zambakları.'),
        _b('kantaron', 'Kantaron', 'Kantaronu boya. Çiçekleri yıldız gibi!', 'Dallarında beş yapraklı küçük çiçekleri olan bir kantaron.'),
        _b('klivya', 'Klivya', 'Klivyayı boya. Çiçekleri küme küme!', 'Saksıda kayış yapraklı, tepesinde huni çiçek kümesi olan bir klivya.'),
        _b('mavi-top-dikeni', 'Mavi top dikeni', 'Top çiçekleri boya. Diken diken!', 'Top gibi yuvarlak, dikenli çiçek başları olan mavi top dikeni.'),
        _b('mum-cicegi', 'Mum çiçeği', 'Mum çiçeğini boya. Küme küme yıldızlar!', 'Saksıda sarılan dallarında yıldız çiçek kümeleri olan bir mum çiçeği.'),
        _b('zencefil-cicegi', 'Zencefil çiçeği', 'Zencefil çiçeğini boya. Koni gibi!', 'Uzun yapraklar arasında koni biçimli, pul pul çiçek başları.'),
        _b('kum-zambagi', 'Kum zambağı', 'Kum zambağını boya. Kumda açıyor!', 'Kumda açan, saçaklı taçlı yıldız biçimli bir kum zambağı.'),
        _b('penstemon', 'Penstemon', 'Penstemonu boya. Çiçekleri boru gibi!', 'Saplarında sıra sıra boru biçimli çiçekleri olan bir penstemon.'),
        _b('cicekli-at', 'Çiçekli at', 'Atı boya. Boynunda çiçek var!', 'Başında çiçek tacı, boynunda çiçek çelengi olan bir at.'),
        _b('cicekli-tilki', 'Çiçekli tilki', 'Tilkiyi boya. Kulaklarında çiçek var!', 'Kulaklarında ve kabarık kuyruğunda çiçekler olan oturan bir tilki.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 226) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 229 else 2 if i < 233 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 229 else 1 if i < 233 else 2])
        for i in range(226, 236)
    ],
    'noktalari-birlestir': [
        _n('seker-elmasi', 'Şeker elması', 12, 'ye', [2], [0, 1, 3, 4, 5, 6], 'bir şeker elması.'),
        _n('kestane-kabagi', 'Kestane kabağı', 12, 'ye', [1], [0, 2, 3, 4, 5], 'bir kestane kabağı.'),
        _n('bilbi', 'Bilbi', 12, 'ye', [3], [0, 1, 2, 4, 5, 6, 7], 'bir bilbi.'),
        _n('manul', 'Manul', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir manul.'),
        _n('kan-portakali', 'Kan portakalı', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir kan portakalı.'),
        _n('takin', 'Takin', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir takin.'),
        _n('koati', 'Koati', 16, 'ya', [4], [0, 1, 2, 3, 5, 6, 7], 'bir koati.'),
        _n('dikdik', 'Dikdik', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir dikdik.'),
        _n('kardan-hipopotam', 'Kardan hipopotam', 18, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'bir kardan hipopotam.'),
        _n('mars-gezgini', 'Mars gezgini', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'bir Mars gezgini.'),
    ],
    'sayilarla-boyama': [
        _s('gulet', 'Gulet', [3, 7, 2, None, 1, None, None, None], 'gulet.'),
        _s('esek-arabasi', 'Eşek arabası', [None, 7, 4, None, None, None, None, None], 'eşek arabası.'),
        _s('mars-gezgini', 'Mars gezgini', [5, 2, None, None, None, None, None, None], 'Mars gezgini.'),
        _s('deniz-ambulansi', 'Deniz ambulansı', [3, 1, 2, None, None, None, None, None], 'deniz ambulansı.'),
        _s('tarak-gemisi', 'Tarak gemisi', [3, 1, 2, None, None, None, None, None], 'tarak gemisi.'),
        _s('kestane-kabagi', 'Kestane kabağı', [None, 3, None, None, 4, None], 'kestane kabağı.'),
        _s('cicekli-at', 'Çiçekli at', [None, None, 6, 2, None, 2, None, None], 'çiçekli at.'),
        _s('kardan-salyangoz', 'Kardan salyangoz', [None, None, 3, None, 1, None, None, None], 'kardan salyangoz.'),
        _s('pabuc-gagali', 'Pabuç gagalı', [4, None, 3, None, 3, 2, None], 'pabuç gagalı kuş.'),
        _s('carpisan-araba', 'Çarpışan araba', [None, 1, 3, 4, None, None, None, 5], 'çarpışan araba.'),
    ],
    'labirent': [
        _l('ekidna-karincaya', 'Ekidna karıncaya', 'Ekidnayı karıncaya götür.', 'ekidna', 'karinca', 7, 8, 251, 'Kolay'),
        _l('koati-muza', 'Koati muza', 'Koatiyi muza götür.', 'koati', 'muz', 7, 8, 252, 'Kolay'),
        _l('yalicapkini-baliga', 'Yalıçapkını balığa', 'Yalıçapkınını balığa götür.', 'yalicapkini', 'balik', 9, 10, 253, 'Kolay'),
        _l('bilbi-havuca', 'Bilbi havuca', 'Bilbiyi havuca götür.', 'bilbi', 'havuc', 9, 10, 254, 'Orta'),
        _l('kayakci-maymun-kayak-evine', 'Kayakçı maymun kayak evine', 'Kayakçı maymunu kayak evine götür.', 'kayakci-maymun', 'kayak-evi', 11, 12, 255, 'Orta'),
        _l('el-arabasi-havuca', 'El arabası havuca', 'El arabasını havuca götür.', 'el-arabasi', 'havuc', 11, 12, 256, 'Orta'),
        _l('kurek-teknesi-limana', 'Kürek teknesi limana', 'Kürek teknesini limana götür.', 'kurek-teknesi', 'liman', 13, 14, 257, 'Zor'),
        _l('esek-arabasi-karpuza', 'Eşek arabası karpuza', 'Eşek arabasını karpuza götür.', 'esek-arabasi', 'karpuz', 14, 15, 258, 'Zor'),
        _l('cicek-toplayan-dinozor-ari-kovanina', 'Çiçek toplayan dinozor kovana', 'Çiçek toplayan dinozoru arı kovanına götür.', 'cicek-toplayan-dinozor', 'ari-kovani', 16, 17, 259, 'En zor'),
        _l('kus-besleyen-dinozor-kus-yuvasina', 'Kuş besleyen dinozor yuvaya', 'Kuş besleyen dinozoru kuş yuvasına götür.', 'kus-besleyen-dinozor', 'kus-yuvasi', 18, 19, 260, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('manul', 'Manul', 'Manulun', 'Kulaklar, gözler ve bıyıklar.'),
            ('takin', 'Takin', 'Takinin', 'Boynuzlar, kulaklar ve bacaklar.'),
            ('kardan-hipopotam', 'Kardan hipopotam', 'Kardan hipopotamın', 'Kulaklar, burun ve atkı.'),
            ('kardan-horoz', 'Kardan horoz', 'Kardan horozun', 'İbik, gaga ve dal kanatlar.'),
            ('karli-kopek-kulubesi', 'Karlı köpek kulübesi', 'Kulübenin', 'Çatı, kapı ve köpek.'),
            ('karli-bahce-kapisi', 'Karlı bahçe kapısı', 'Kapının', 'Direkler, parmaklıklar ve kemer.'),
            ('seker-elmasi', 'Şeker elması', 'Şeker elmasının', 'Boğumlar, sap ve yapraklar.'),
            ('kestane-kabagi', 'Kestane kabağı', 'Kabağın', 'Dilimler, sap ve yapraklar.'),
            ('mavi-top-dikeni', 'Mavi top dikeni', 'Mavi top dikeninin', 'Top çiçekler, saplar ve yapraklar.'),
            ('kum-zambagi', 'Kum zambağı', 'Kum zambağının', 'Taç yapraklar, saçaklar ve yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('ekidna', 'Ekidna', 'ekidna'), ('koati', 'Koati', 'koati'),
            ('yalicapkini', 'Yalıçapkını', 'yalıçapkını'), ('kardan-salyangoz', 'Kardan salyangoz', 'kardan salyangoz'),
            ('kizakli-baykus', 'Kızaklı baykuş', 'kızaklı baykuş'), ('kardan-horoz', 'Kardan horoz', 'kardan horoz'),
            ('gulet', 'Gulet', 'gulet'), ('kestane-kabagi', 'Kestane kabağı', 'kestane kabağı'),
            ('mavi-top-dikeni', 'Mavi top dikeni', 'mavi top dikeni'),
            ('kule-yapan-dinozor', 'Kule yapan dinozor', 'kule yapan dinozor'),
        ]
    ],
}
