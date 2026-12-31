"""Günlük parti 28 (31 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim28  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-31'
MANDALA_TOHUM = {267: 1267, 269: 2269, 270: 1270, 272: 1272}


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
        _b('tarla-kusu', 'Tarla kuşu', 'Tarla kuşunu boya. Tepeliği var!', 'Ekin saplarının yanında duran, başında küçük tepeliği olan bir tarla kuşu.'),
        _b('bildircin', 'Bıldırcın', 'Bıldırcını boya. Başında tüy damlası var!', 'Tombul, benekli, başında damla gibi tüyü sallanan bir bıldırcın.'),
        _b('cali-kusu', 'Çalı kuşu', 'Çalı kuşunu boya. Kuyruğu dimdik!', 'Dalda duran, yuvarlacık gövdeli ve kuyruğu dimdik minik bir çalı kuşu.'),
        _b('kara-kurbagasi', 'Kara kurbağası', 'Kara kurbağasını boya. Sırtı kabarcıklı!', 'Taşların arasında oturan, iri gözlü ve sırtı kabarcık kabarcık bir kara kurbağası.'),
        _b('kalkan-baligi', 'Kalkan balığı', 'Kalkan balığını boya. İki gözü aynı yanda!', 'Kumlu dipte yüzen, yassı gövdeli, iki gözü aynı yanda olan benekli bir kalkan balığı.'),
        _b('levrek', 'Levrek', 'Levreği boya. Sırtı dikenli!', 'Deniz dibinin üstünde yüzen, sırt yüzgeci dikenli bir levrek.'),
        _b('mercan', 'Mercan', 'Mercanı boya. Dalları var!', 'Deniz dibinde dal dal uzanan bir mercan ve yanında iki küçük balık.'),
        _b('marabu', 'Marabu', 'Marabuyu boya. Gagası kocaman!', 'Uzun bacaklı, kocaman gagalı ve boynunda kesesi olan bir marabu leyleği.'),
        _b('panda-yavrusu', 'Panda yavrusu', 'Panda yavrusunu boya. Kucağında bambu var!', 'Bambuların arasında oturan, kucağında bambu tutan tombul bir panda yavrusu.'),
        _b('kum-kedisi', 'Kum kedisi', 'Kum kedisini boya. Kulakları kocaman!', 'Kum tepesinde oturan, kocaman kulaklı ve halkalı kuyruklu küçük bir kum kedisi.'),
    ],
    'kis-boyama': [
        _b('kardan-fare', 'Kardan fare', 'Kardan fareyi boya. Kulakları yuvarlak!', 'Yuvarlak kulaklı, bıyıklı, atkılı ve uzun kuyruklu bir kardan fare.'),
        _b('kardan-karga', 'Kardan karga', 'Kardan kargayı boya. Şapkası var!', 'Çitin yanında duran, şapkalı ve atkılı, sivri gagalı bir kardan karga.'),
        _b('kardan-balik', 'Kardan balık', 'Kardan balığı boya. Şapka takmış!', 'Karda yatan, yüzgeçli, atkılı ve şapkalı gülen bir kardan balık.'),
        _b('kardan-kertenkele', 'Kardan kertenkele', 'Kardan kertenkeleyi boya. Beresi var!', 'Uzun gövdeli, kıvrık kuyruklu, bereli ve atkılı bir kardan kertenkele.'),
        _b('kayakci-ordek', 'Kayakçı ördek', 'Ördeği boya. Kayakla kayıyor!', 'Bereli, batonlu, karlı yamaçtan kayakla kayan bir ördek.'),
        _b('patenci-kurbaga', 'Patenci kurbağa', 'Kurbağayı boya. Buzda kayıyor!', 'Kollarını açmış, atkılı, donmuş gölde paten kayan bir kurbağa.'),
        _b('kizakli-koala', 'Kızaklı koala', 'Koalayı boya. Kızakla kayıyor!', 'Atkısını takmış, karlı yamaçtan kızakla kayan tüylü kulaklı bir koala.'),
        _b('karli-kutuphane', 'Karlı kütüphane', 'Kütüphaneyi boya. Çatısı karlı!', 'Sütunlu, yuvarlak pencereli, çatısı karla kaplı bir kütüphane.'),
        _b('karli-itfaiye', 'Karlı itfaiye istasyonu', 'İtfaiye istasyonunu boya. Kulesi var!', 'Garaj kapılı, çanlı kulesi olan, çatısı karlı bir itfaiye istasyonu.'),
        _b('karli-postane', 'Karlı postane', 'Postaneyi boya. Tabelası zarf!', 'Zarf tabelalı, önünde posta kutusu olan, çatısı karlı bir postane.'),
    ],
    'tasit-boyama': [
        _b('cift-katli-tramvay', 'Çift katlı tramvay', 'Tramvayı boya. İki katı var!', 'Raylarda giden, iki katında da pencereleri olan bir çift katlı tramvay.'),
        _b('havalimani-itfaiye-araci', 'Havalimanı itfaiye aracı', 'İtfaiye aracını boya. Tavanından su fışkırıyor!', 'Pistte duran, iri tekerlekli, tavanındaki su topundan su fışkırtan bir havalimanı itfaiye aracı.'),
        _b('yuzen-pazar-teknesi', 'Yüzen pazar teknesi', 'Tekneyi boya. Meyve satıyor!', 'Kanalda süzülen, meyve ve sebze dolu, hasır şapkalı satıcısıyla bir pazar teknesi.'),
        _b('frigorifik-kamyon', 'Frigorifik kamyon', 'Kamyonu boya. Kasası soğuk!', 'Kasasında kar tanesi işareti ve soğutucu ünitesi olan bir frigorifik kamyon.'),
        _b('ilaclama-traktoru', 'İlaçlama traktörü', 'Traktörü boya. Tarlayı suluyor!', 'Önünde tankı, yanında uzun püskürtme kolu olan bir tarla traktörü.'),
        _b('dort-kisilik-bisiklet', 'Dört kişilik bisiklet', 'Bisikleti boya. Dört kişi pedal çeviriyor!', 'Tenteli, iki sıra koltuklu, dört kişinin birlikte sürdüğü bir gezi bisikleti.'),
        _b('capa-makinesi', 'Çapa makinesi', 'Çapa makinesini boya. Toprağı karıştırıyor!', 'Uzun saplı, motorlu, dönen bıçaklarıyla toprağı karıştıran bir çapa makinesi.'),
        _b('arazoz', 'Arazöz', 'Arazözü boya. Yola su serpiyor!', 'Yuvarlak tankından yola su serpen bir arazöz.'),
        _b('surucusuz-araba', 'Sürücüsüz araba', 'Arabayı boya. Tavanında algılayıcı var!', 'Tavanındaki algılayıcısından sinyal halkaları çıkan bir sürücüsüz araba.'),
        _b('hava-kizagi', 'Hava kızağı', 'Hava kızağını boya. Arkasında pervane var!', 'Karlı düzlükte arkasındaki büyük pervaneyle kayan bir hava kızağı.'),
    ],
    'meyve-sebze-boyama': [
        _b('kakule', 'Kakule', 'Kakuleleri boya. Kabukları yeşil!', 'Tahtada duran kakule kapsülleri, açılmış birinin içinde tohumlar ve bir dal.'),
        _b('tarcin', 'Tarçın', 'Tarçın çubuklarını boya. Kıvrım kıvrım!', 'Masada kıvrık iki tarçın çubuğu ve toz tarçın dolu bir kâse.'),
        _b('hardal', 'Hardal', 'Hardal bitkisini boya. Çiçekleri sarı!', 'Küçük sarı çiçekli bir hardal bitkisi ve yanında hardal kavanozu.'),
        _b('kolza', 'Kolza', 'Kolza tarlasını boya. Her yer sapsarı!', 'Güneşli bir günde sarı çiçek salkımları açmış bir kolza tarlası.'),
        _b('arpa', 'Arpa', 'Arpa başaklarını boya. Kılçıkları uzun!', 'Uzun kılçıklı üç arpa başağı ve yanında arpa çuvalı.'),
        _b('dari', 'Darı', 'Darıyı boya. Salkımları sarkıyor!', 'Eğik saplarında taneli salkımlar sarkan darı ve yakınında küçük bir kuş.'),
        _b('kinoa', 'Kinoa', 'Kinoa bitkisini boya. Tepesi salkım salkım!', 'Tepesinde taneli salkımlar olan bir kinoa bitkisi ve kinoa kâsesi.'),
        _b('melisa', 'Melisa', 'Melisayı boya. Yaprakları dişli!', 'Saksıda dişli yapraklı bir melisa ve yanında bir fincan çay.'),
        _b('ekmek-agaci', 'Ekmek ağacı meyvesi', 'Ekmek ağacı meyvesini boya. Kabuğu pütürlü!', 'Kocaman yapraklı, pütürlü kabuklu yuvarlak bir ekmek ağacı meyvesi ve dilimleri.'),
        _b('kuru-erik', 'Kuru erik', 'Kuru erikleri boya. Buruş buruş!', 'Kâsede buruşuk kuru erikler ve yanında taze bir erik.'),
    ],
    'dinozor-boyama': [
        _b('yatak-toplayan-dinozor', 'Yatağını toplayan dinozor', 'Dinozoru boya. Yatağını topluyor!', 'Sabah yorganını düzeltip yastığını yerleştiren bir dinozor.'),
        _b('oyuncak-toplayan-dinozor', 'Oyuncak toplayan dinozor', 'Dinozoru boya. Oyuncaklarını kutuya koyuyor!', 'Yere dağılmış topu ve blokları oyuncak kutusuna toplayan bir dinozor.'),
        _b('ordek-besleyen-dinozor', 'Ördek besleyen dinozor', 'Dinozoru boya. Ördeklere yem veriyor!', 'Gölet kenarında ördeğe yem atan bir dinozor.'),
        _b('el-yikayan-dinozor', 'El yıkayan dinozor', 'Dinozoru boya. Ellerini yıkıyor!', 'Lavaboda köpük köpük sabunla ellerini yıkayan bir dinozor.'),
        _b('alisveris-yapan-dinozor', 'Alışveriş yapan dinozor', 'Dinozoru boya. Arabası dolu!', 'Karpuz, şişe ve kutularla dolu alışveriş arabasını iten bir dinozor.'),
        _b('kar-tanesi-yakalayan-dinozor', 'Kar tanesi yakalayan dinozor', 'Dinozoru boya. Diliyle kar yakalıyor!', 'Atkısını takmış, dilini çıkarıp kar tanesi yakalamaya çalışan bir dinozor.'),
        _b('model-ucak-yapan-dinozor', 'Maket uçak yapan dinozor', 'Dinozoru boya. Maket uçak yapıyor!', 'Masasında yapıştırıcı ve boyalarıyla maket uçak yapan bir dinozor.'),
        _b('pijama-giyen-dinozor', 'Pijamalı dinozor', 'Dinozoru boya. Uyku vakti!', 'Çizgili pijaması ve gece külahıyla yatmaya hazırlanan bir dinozor.'),
        _b('ruzgar-gulu-tutan-dinozor', 'Rüzgâr gülü tutan dinozor', 'Dinozoru boya. Rüzgâr gülü dönüyor!', 'Çimende elindeki rüzgâr gülünü rüzgâra tutan bir dinozor.'),
        _b('domates-toplayan-dinozor', 'Domates toplayan dinozor', 'Dinozoru boya. Domates topluyor!', 'Bahçede sırıklara sarılmış fidelerden sepetine domates toplayan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('afrika-papatyasi', 'Afrika papatyası', 'Afrika papatyalarını boya. Ortaları koyu!', 'Saksıda açmış, ortaları koyu renkli üç Afrika papatyası.'),
        _b('afrika-menekse', 'Afrika menekşesi', 'Afrika menekşesini boya. Yaprakları tüylü!', 'Saksıda tüylü yuvarlak yaprakların arasında açan küçük Afrika menekşeleri.'),
        _b('badem-cicegi', 'Badem çiçeği', 'Badem çiçeklerini boya. Dallar çiçek açmış!', 'Vazodaki dallarda açmış badem çiçekleri ve tomurcuklar.'),
        _b('gulibrisim', 'Gülibrişim', 'Gülibrişim ağacını boya. Çiçekleri püskül gibi!', 'Yayvan tepeli, ipek püskül gibi çiçekleri olan bir gülibrişim ağacı ve bank.'),
        _b('altin-yagmur', 'Altın yağmur', 'Altın yağmur ağacını boya. Çiçekleri sarkıyor!', 'Dallarından sarı çiçek salkımları sarkan bir altın yağmur ağacı.'),
        _b('cicekli-ahtapot', 'Çiçekli ahtapot', 'Ahtapotu boya. Çiçek tacı takmış!', 'Deniz dibinde gülümseyen, başında çiçek tacı olan bir ahtapot.'),
        _b('cicekli-papagan', 'Çiçekli papağan', 'Papağanı boya. Başında çiçekler var!', 'Tünekte duran, başını çiçeklerle süslemiş uzun kuyruklu bir papağan.'),
        _b('cicekli-fare', 'Çiçekli fare', 'Fareyi boya. Elinde çiçek var!', 'Çimende elinde çiçek tutan, kulakları kocaman bir fare.'),
        _b('cicekli-yengec', 'Çiçekli yengeç', 'Yengeci boya. Kabuğu çiçekli!', 'Kumda duran, kıskaçlarını kaldırmış, kabuğu çiçeklerle süslü bir yengeç.'),
        _b('cicekli-ucak', 'Çiçekli uçak', 'Uçağı boya. Üstü çiçekli!', 'Bulutların üstünde uçan, gövdesi ve kanatları çiçeklerle süslü bir uçak.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 266) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 269 else 2 if i < 273 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 269 else 1 if i < 273 else 2])
        for i in range(266, 276)
    ],
    'noktalari-birlestir': [
        _n('bildircin', 'Bıldırcın', 12, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir bıldırcın.'),
        _n('cali-kusu', 'Çalı kuşu', 12, 'ye', [3], [0, 1, 2, 4, 5, 6], 'bir çalı kuşu.'),
        _n('kalkan-baligi', 'Kalkan balığı', 14, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir kalkan balığı.'),
        _n('kardan-karga', 'Kardan karga', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kardan karga.'),
        _n('frigorifik-kamyon', 'Frigorifik kamyon', 16, 'ya', [1], [0, 2, 3, 4, 5, 6], 'bir frigorifik kamyon.'),
        _n('cift-katli-tramvay', 'Çift katlı tramvay', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir çift katlı tramvay.'),
        _n('ekmek-agaci', 'Ekmek ağacı meyvesi', 18, 'e', [3], [0, 1, 2, 4, 5], 'bir ekmek ağacı meyvesi.'),
        _n('marabu', 'Marabu', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir marabu.'),
        _n('kardan-fare', 'Kardan fare', 20, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kardan fare.'),
        _n('cicekli-yengec', 'Çiçekli yengeç', 20, 'ye', [3], [0, 1, 2, 4, 5, 6], 'bir çiçekli yengeç.'),
    ],
    'sayilarla-boyama': [
        _s('kayakci-ordek', 'Kayakçı ördek', [None, None, None, 3, 6, 9, None], 'kayakçı ördek.'),
        _s('karli-itfaiye', 'Karlı itfaiye istasyonu', [None, 2, 1, 5, 2, None, None], 'karlı itfaiye istasyonu.'),
        _s('ilaclama-traktoru', 'İlaçlama traktörü', [None, 2, 5, 4, None, None, None], 'ilaçlama traktörü.'),
        _s('yuzen-pazar-teknesi', 'Yüzen pazar teknesi', [7, 3, 2, 6, None, 5, None, None], 'yüzen pazar teknesi.'),
        _s('dort-kisilik-bisiklet', 'Dört kişilik bisiklet', [None, None, None, 6, 4, 8, None], 'dört kişilik bisiklet.'),
        _s('kolza', 'Kolza', [5, None, 3, None, 8, None, None], 'kolza.'),
        _s('cicekli-ucak', 'Çiçekli uçak', [None, 4, 1, 6, None, None, None], 'çiçekli uçak.'),
        _s('gulibrisim', 'Gülibrişim', [None, 8, 5, None, None, None], 'gülibrişim.'),
        _s('kizakli-koala', 'Kızaklı koala', [6, 1, 7, 4, 7, 2, None, None], 'kızaklı koala.'),
        _s('havalimani-itfaiye-araci', 'Havalimanı itfaiye aracı', [None, 2, 1, 4, None, None, None, None], 'havalimanı itfaiye aracı.'),
    ],
    'labirent': [
        _l('tarla-kusu-basaga', 'Tarla kuşu başağa', 'Tarla kuşunu buğday başağına götür.', 'tarla-kusu', 'bugday-basagi', 7, 8, 291, 'Kolay'),
        _l('bildircin-yuvaya', 'Bıldırcın yuvaya', 'Bıldırcını kuş yuvasına götür.', 'bildircin', 'kus-yuvasi', 7, 8, 292, 'Kolay'),
        _l('levrek-deniz-yildizina', 'Levrek deniz yıldızına', 'Levreği deniz yıldızına götür.', 'levrek', 'deniz-yildizi', 9, 10, 293, 'Kolay'),
        _l('kardan-fare-kardan-adama', 'Kardan fare kardan adama', 'Kardan fareyi kardan adama götür.', 'kardan-fare', 'kardan-adam', 9, 10, 294, 'Orta'),
        _l('kayakci-ordek-kayak-evine', 'Kayakçı ördek kayak evine', 'Kayakçı ördeği kayak evine götür.', 'kayakci-ordek', 'kayak-evi', 11, 12, 295, 'Orta'),
        _l('frigorifik-kamyon-dondurma-arabasina', 'Frigorifik kamyon dondurma arabasına', 'Frigorifik kamyonu dondurma arabasına götür.', 'frigorifik-kamyon', 'dondurma-arabasi', 11, 12, 296, 'Orta'),
        _l('hava-kizagi-igloya', 'Hava kızağı igloya', 'Hava kızağını igloya götür.', 'hava-kizagi', 'iglo', 13, 14, 297, 'Zor'),
        _l('oyuncak-toplayan-dinozor-oyuncak-trene', 'Oyuncak toplayan dinozor oyuncak trene', 'Oyuncak toplayan dinozoru oyuncak trene götür.', 'oyuncak-toplayan-dinozor', 'oyuncak-tren', 14, 15, 298, 'Zor'),
        _l('dort-kisilik-bisiklet-bisiklet-parkina', 'Dört kişilik bisiklet bisiklet parkına', 'Dört kişilik bisikleti bisiklet parkına götür.', 'dort-kisilik-bisiklet', 'bisiklet-parki', 16, 17, 299, 'En zor'),
        _l('panda-yavrusu-bambuya', 'Panda yavrusu bambuya', 'Panda yavrusunu bambu filizine götür.', 'panda-yavrusu', 'bambu-filizi', 18, 19, 300, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('panda-yavrusu', 'Panda yavrusu', 'Panda yavrusunun', 'Kulaklar, göz lekeleri ve kollar.'),
            ('mercan', 'Mercan', 'Mercanın', 'Dallar, yumrular ve balıklar.'),
            ('kara-kurbagasi', 'Kara kurbağası', 'Kara kurbağasının', 'Gözler, bacaklar ve kabarcıklar.'),
            ('kardan-fare', 'Kardan fare', 'Kardan farenin', 'Kulaklar, bıyıklar ve atkı.'),
            ('karli-kutuphane', 'Karlı kütüphane', 'Kütüphanenin', 'Sütunlar, çatı ve kapı.'),
            ('ekmek-agaci', 'Ekmek ağacı meyvesi', 'Ekmek ağacı meyvesinin', 'Yapraklar, kabuk ve dilimler.'),
            ('afrika-papatyasi', 'Afrika papatyası', 'Afrika papatyasının', 'Çiçekler, yapraklar ve saksı.'),
            ('afrika-menekse', 'Afrika menekşesi', 'Afrika menekşesinin', 'Yapraklar, çiçekler ve saksı.'),
            ('cicekli-ahtapot', 'Çiçekli ahtapot', 'Ahtapotun', 'Kollar, gözler ve çiçek tacı.'),
            ('cicekli-yengec', 'Çiçekli yengeç', 'Yengecin', 'Kıskaçlar, bacaklar ve gözler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('tarla-kusu', 'Tarla kuşu', 'tarla kuşu'), ('levrek', 'Levrek', 'levrek'),
            ('marabu', 'Marabu', 'marabu'), ('kardan-balik', 'Kardan balık', 'kardan balık'),
            ('kayakci-ordek', 'Kayakçı ördek', 'kayakçı ördek'), ('hava-kizagi', 'Hava kızağı', 'hava kızağı'),
            ('surucusuz-araba', 'Sürücüsüz araba', 'sürücüsüz araba'), ('kardan-karga', 'Kardan karga', 'kardan karga'),
            ('cicekli-papagan', 'Çiçekli papağan', 'çiçekli papağan'), ('cicekli-fare', 'Çiçekli fare', 'çiçekli fare'),
        ]
    ],
}
