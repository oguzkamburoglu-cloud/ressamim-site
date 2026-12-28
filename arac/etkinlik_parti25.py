"""Günlük parti 25 (28 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim25  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-28'
MANDALA_TOHUM = {236: 1236, 237: 2237}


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
        _b('ay-ay', 'Ay-ay', 'Ay-ayı boya. Kulakları kocaman!', 'Dalda duran, kocaman kulaklı, iri gözlü ve ince parmaklı bir ay-ay.'),
        _b('saki-maymunu', 'Saki maymunu', 'Saki maymununu boya. Tüyleri kabarık!', 'Dala tutunan, yüzü açık renkli, kabarık tüylü bir saki maymunu.'),
        _b('kuskus', 'Kuskus', 'Kuskusu boya. Kuyruğu dala dolanmış!', 'Kuyruğunu dala dolamış, iri gözlü, tombul bir kuskus.'),
        _b('markhor', 'Markhor', 'Markhoru boya. Boynuzları burgu gibi!', 'Burgu gibi boynuzları ve uzun sakalıyla bir dağ keçisi: markhor.'),
        _b('hoatzin', 'Hoatzin', 'Hoatzini boya. Tepesi dikenli!', 'Suyun üstündeki dalda duran, dikenli tepelikli bir hoatzin kuşu.'),
        _b('kakapo', 'Kakapo', 'Kakapoyu boya. Yüzü baykuş gibi!', 'Baykuş gibi yüzü ve tombul gövdesiyle uçamayan bir papağan: kakapo.'),
        _b('mandarin-ordegi', 'Mandarin ördeği', 'Mandarin ördeğini boya. Yelken tüyleri var!', 'Suda yüzen, sırtında yelken gibi tüyleri olan bir mandarin ördeği.'),
        _b('yer-domuzu', 'Yer domuzu', 'Yer domuzunu boya. Burnu upuzun!', 'Uzun burunlu, uzun kulaklı ve karınca tepesinin yanında duran bir yer domuzu.'),
        _b('agac-kangurusu', 'Ağaç kangurusu', 'Ağaç kangurusunu boya. Kuyruğu sarkıyor!', 'Dalda oturan, upuzun kuyruğu aşağı sarkan bir ağaç kangurusu.'),
        _b('kalao', 'Kalao', 'Kalaoyu boya. Gagası kocaman!', 'Dalda tüneyen, gagasının üstünde boynuz olan bir kalao kuşu.'),
    ],
    'kis-boyama': [
        _b('kardan-pelikan', 'Kardan pelikan', 'Kardan pelikanı boya. Gagası torbalı!', 'Şapkalı, torbalı uzun gagalı, dal kanatlı bir kardan pelikan.'),
        _b('kardan-ari', 'Kardan arı', 'Kardan arıyı boya. Çizgileri var!', 'Çizgili gövdeli, antenli, atkılı bir kardan arı.'),
        _b('kardan-inek', 'Kardan inek', 'Kardan ineği boya. Çanı var!', 'Boynuzlu, çanlı, geniş burunlu bir kardan inek.'),
        _b('kardan-ejderha', 'Kardan ejderha', 'Kardan ejderhayı boya. Sırtı dikenli!', 'Uzun boyunlu, sırtı dikenli, kanatlı bir kardan ejderha.'),
        _b('kartopu-yuvarlayan-ayi', 'Kartopu yuvarlayan ayı', 'Ayıyı boya. Kocaman kartopu yuvarlıyor!', 'Karda kocaman bir kartopunu iterek büyüten bir ayı.'),
        _b('patenci-fil', 'Patenci fil', 'Fili boya. Buzda kayıyor!', 'Atkısını takıp buz pateni yapan bir fil.'),
        _b('karli-kameriye', 'Karlı kameriye', 'Kameriyeyi boya. Çatısı karlı!', 'Çamların arasında, içinde bank olan, çatısı karla kaplı bir kameriye.'),
        _b('buz-fenerleri', 'Buz fenerleri', 'Buz fenerlerini boya. İçlerinde mum yanıyor!', 'Karın üstünde içinde mum yanan üç buz feneri.'),
        _b('karli-mantarlar', 'Karlı mantarlar', 'Mantarları boya. Şapkaları karlı!', 'Şapkalarının üstü karla kaplı, benekli üç mantar.'),
        _b('kardan-tavus', 'Kardan tavus', 'Kardan tavusu boya. Kuyruğu yelpaze gibi!', 'Yelpaze kuyruklu, taç tüylü, dal kanatlı bir kardan tavus.'),
    ],
    'tasit-boyama': [
        _b('kutuphane-teknesi', 'Kütüphane teknesi', 'Tekneyi boya. Kitap dolu!', 'Kamarasının rafları kitap dolu, kıyı kıyı gezen bir kütüphane teknesi.'),
        _b('pasta-kamyoneti', 'Pasta kamyoneti', 'Kamyoneti boya. Üstünde pasta var!', 'Çatısında kocaman iki katlı pasta olan bir pastane kamyoneti.'),
        _b('pamuk-seker-arabasi', 'Pamuk şeker arabası', 'Arabayı boya. Pamuk şekerler hazır!', 'Şemsiyeli, makineli, çubukta pamuk şekerleri olan bir satış arabası.'),
        _b('kurtarma-cipi', 'Kurtarma cipi', 'Cipi boya. Tepesinde lamba var!', 'Tepe lambalı, vinçli, yedek lastikli bir kurtarma cipi.'),
        _b('su-alti-scooteri', 'Su altı scooterı', 'Scooterı boya. Dalgıç yüzüyor!', 'Dalgıcı su altında çeken, ışıklı bir su altı scooterı.'),
        _b('fener-gemisi', 'Fener gemisi', 'Fener gemisini boya. Işığı parlıyor!', 'Ortasında fener kulesi olan ve denizde yol gösteren bir gemi.'),
        _b('hastane-gemisi', 'Hastane gemisi', 'Hastane gemisini boya. Kalbi var!', 'Gövdesinde kalp işareti olan, pencereli büyük beyaz bir gemi.'),
        _b('kitap-bisikleti', 'Kitap bisikleti', 'Bisikleti boya. Kasası kitap dolu!', 'Önündeki kasası kitap dolu, mahalle mahalle gezen bir bisiklet.'),
        _b('piknik-arabasi', 'Piknik arabası', 'Çekme arabasını boya. Piknik sepeti var!', 'Kasasında piknik sepeti ve dürülmüş örtü olan bir çekme arabası.'),
        _b('kazik-cakma-makinesi', 'Kazık çakma makinesi', 'Makineyi boya. Kazığı yere çakıyor!', 'Uzun direğindeki ağır tokmakla kazığı yere çakan paletli bir iş makinesi.'),
    ],
    'meyve-sebze-boyama': [
        _b('cherimoya', 'Çerimoya', 'Çerimoyayı boya. Kabuğu pul pul!', 'Tabakta duran, kalp biçimli, pul desenli bir çerimoya.'),
        _b('pepino', 'Pepino', 'Pepinoyu boya. Çizgili!', 'Mor çizgili bir pepino ve çekirdekli kesilmiş yarısı.'),
        _b('jabutikaba', 'Jabutikaba', 'Jabutikabaları boya. Gövdede büyüyor!', 'Meyveleri doğrudan ağaç gövdesinde büyüyen jabutikaba ve bir kâse meyve.'),
        _b('lukuma', 'Lükuma', 'Lükumaları boya. İçi sapsarı!', 'Ucu sivri bir lükuma ve iri çekirdeği görünen kesik yarısı.'),
        _b('mirabel', 'Mirabel eriği', 'Mirabel eriklerini boya. Minik ve yuvarlak!', 'Dalda sallanan ve kâsede duran minik yuvarlak mirabel erikleri.'),
        _b('yuzu', 'Yuzu', 'Yuzuyu boya. Kabuğu pütürlü!', 'Pütürlü kabuklu, yapraklı bir yuzu ve dilimli kesilmiş yarısı.'),
        _b('chayote', 'Çayote', 'Çayoteyi boya. Armut gibi!', 'Armut biçimli, boğumlu, yapraklı ve sülüklü bir çayote.'),
        _b('asai', 'Açai', 'Açai meyvelerini boya. Kâse dolu!', 'Palmiyede salkım salkım ve kâsede dolu dolu açai meyveleri.'),
        _b('baobab-meyvesi', 'Baobab meyvesi', 'Baobab meyvelerini boya. Daldan sarkıyor!', 'Uzun saplarla daldan sarkan kadife kabuklu baobab meyveleri.'),
        _b('marula', 'Marula', 'Marulaları boya. Sarı ve yuvarlak!', 'Dalda ve tabakta yuvarlak marulalar ve çekirdekli kesilmiş yarısı.'),
    ],
    'dinozor-boyama': [
        _b('salata-yapan-dinozor', 'Salata yapan dinozor', 'Dinozoru boya. Salata karıştırıyor!', 'Masada kâsedeki marul salatasını kaşıklarla karıştıran bir dinozor.'),
        _b('karahindiba-ufleyen-dinozor', 'Karahindiba üfleyen dinozor', 'Dinozoru boya. Tohumlar uçuyor!', 'Çimende karahindibayı üfleyip tohumlarını uçuran bir dinozor.'),
        _b('cicek-sulayan-dinozor', 'Çiçek sulayan dinozor', 'Dinozoru boya. Çiçekleri suluyor!', 'Bahçede emzikli kovasıyla çiçekleri sulayan bir dinozor.'),
        _b('mum-ufleyen-dinozor', 'Mum üfleyen dinozor', 'Dinozoru boya. Doğum günü pastası var!', 'Parti şapkasıyla doğum günü pastasının mumlarını üfleyen bir dinozor.'),
        _b('tebesirle-cizen-dinozor', 'Tebeşirle çizen dinozor', 'Dinozoru boya. Yere resim çiziyor!', 'Kaldırıma tebeşirle güneş ve ev çizen bir dinozor.'),
        _b('sapka-deneyen-dinozor', 'Şapka deneyen dinozor', 'Dinozoru boya. Şapka deniyor!', 'Boy aynasının önünde silindir şapka deneyen bir dinozor.'),
        _b('durbunlu-dinozor', 'Dürbünlü dinozor', 'Dinozoru boya. Dürbünle kuşa bakıyor!', 'Dürbünüyle ağaçtaki kuşu izleyen bir dinozor.'),
        _b('harita-okuyan-dinozor', 'Harita okuyan dinozor', 'Dinozoru boya. Haritaya bakıyor!', 'Yön tabelasının yanında haritasını açıp yolu bulan bir dinozor.'),
        _b('kar-kureyen-dinozor', 'Kar küreyen dinozor', 'Dinozoru boya. Kar küreyor!', 'Kar yağarken küreğiyle yolu temizleyen bir dinozor.'),
        _b('cay-icen-dinozor', 'Çay içen dinozor', 'Dinozoru boya. Çay içiyor!', 'Masada demliğin yanında sıcak çayını içen bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('kalanso', 'Kalanşo', 'Kalanşoyu boya. Çiçekleri küme küme!', 'Saksıda etli yaprakları ve küme küme küçük çiçekleri olan bir kalanşo.'),
        _b('itir', 'Itır', 'Itırı boya. Yaprakları dilimli!', 'Saksıda dilimli yaprakları ve küçük çiçek kümeleri olan kokulu bir ıtır.'),
        _b('nemesia', 'Nemesia', 'Nemesiaları boya. Çiçekleri iki dudaklı!', 'İnce saplarında iki dudaklı küçük çiçekleri olan nemesialar.'),
        _b('battaniye-cicegi', 'Battaniye çiçeği', 'Battaniye çiçeğini boya. Taç yaprakları bantlı!', 'Taç yaprakları iki renk bantlı, papatyaya benzeyen battaniye çiçekleri.'),
        _b('corekotu-cicegi', 'Çörekotu çiçeği', 'Çiçekleri boya. Tüy gibi yaprakları var!', 'Vazoda, tüy gibi ince yaprakların ortasında açan beş yapraklı çörekotu çiçekleri.'),
        _b('kana-cicegi', 'Kana çiçeği', 'Kana çiçeğini boya. Yaprakları kocaman!', 'Geniş yapraklarının arasında uzun sapında kırmızı çiçeği olan bir kana.'),
        _b('muskari', 'Müskari', 'Müskarileri boya. Üzüm salkımı gibi!', 'Sapında üzüm salkımı gibi minik çan çiçekleri olan müskariler.'),
        _b('ciris', 'Çiriş otu', 'Çiriş otlarını boya. Başakları upuzun!', 'Tilki kuyruğu gibi upuzun çiçek başakları olan çiriş otları.'),
        _b('kediotu', 'Kediotu', 'Kediotunu boya. Çiçekleri şemsiye gibi!', 'Saplarının ucunda şemsiye gibi minik çiçek kümeleri olan bir kediotu.'),
        _b('cicekli-geyik', 'Çiçekli geyik', 'Geyiği boya. Boynuzlarında çiçek var!', 'Boynuzlarında ve boynunda çiçekler olan, çayırda duran bir geyik.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 236) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 239 else 2 if i < 243 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 239 else 1 if i < 243 else 2])
        for i in range(236, 246)
    ],
    'noktalari-birlestir': [
        _n('yuzu', 'Yuzu', 12, 'ye', [1], [0, 2, 3, 4, 5], 'bir yuzu.'),
        _n('chayote', 'Çayote', 12, 'ye', [1], [0, 2, 3, 4], 'bir çayote.'),
        _n('cherimoya', 'Çerimoya', 12, 'ye', [1], [0, 2, 3, 4], 'bir çerimoya.'),
        _n('kakapo', 'Kakapo', 14, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kakapo.'),
        _n('mandarin-ordegi', 'Mandarin ördeği', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir mandarin ördeği.'),
        _n('yer-domuzu', 'Yer domuzu', 16, 'ya', [3], [0, 1, 2, 4, 5, 6, 7], 'bir yer domuzu.'),
        _n('agac-kangurusu', 'Ağaç kangurusu', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir ağaç kangurusu.'),
        _n('kardan-pelikan', 'Kardan pelikan', 18, 'e', [1], [0, 2, 3, 4, 5, 6, 7], 'bir kardan pelikan.'),
        _n('kardan-ari', 'Kardan arı', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kardan arı.'),
        _n('pasta-kamyoneti', 'Pasta kamyoneti', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7], 'bir pasta kamyoneti.'),
    ],
    'sayilarla-boyama': [
        _s('kurtarma-cipi', 'Kurtarma cipi', [None, 3, 7, 1, None, None, None], 'kurtarma cipi.'),
        _s('pasta-kamyoneti', 'Pasta kamyoneti', [None, 6, 7, 2, None, None, None, None], 'pasta kamyoneti.'),
        _s('hastane-gemisi', 'Hastane gemisi', [3, 9, 7, 7, 1, None, None], 'hastane gemisi.'),
        _s('kutuphane-teknesi', 'Kütüphane teknesi', [3, 5, 2, 1, None, None, None], 'kütüphane teknesi.'),
        _s('kazik-cakma-makinesi', 'Kazık çakma makinesi', [None, None, 2, 4, None, None, 2, None], 'kazık çakma makinesi.'),
        _s('pepino', 'Pepino', [None, 2, None, None, 4, None], 'pepino.'),
        _s('kardan-inek', 'Kardan inek', [None, 3, None, None, None, None, None, None, 2], 'kardan inek.'),
        _s('mandarin-ordegi', 'Mandarin ördeği', [3, 4, 2, 1, None, None, None], 'mandarin ördeği.'),
        _s('cicekli-geyik', 'Çiçekli geyik', [None, None, 4, None, None, 4, None, None], 'çiçekli geyik.'),
        _s('kakapo', 'Kakapo', [None, None, 5, 5, 2, None, None, None], 'kakapo.'),
    ],
    'labirent': [
        _l('yer-domuzu-karincaya', 'Yer domuzu karıncaya', 'Yer domuzunu karıncaya götür.', 'yer-domuzu', 'karinca', 7, 8, 261, 'Kolay'),
        _l('saki-maymunu-muza', 'Saki maymunu muza', 'Saki maymununu muza götür.', 'saki-maymunu', 'muz', 7, 8, 262, 'Kolay'),
        _l('mandarin-ordegi-nilufere', 'Mandarin ördeği nilüfere', 'Mandarin ördeğini nilüfere götür.', 'mandarin-ordegi', 'nilufer', 9, 10, 263, 'Kolay'),
        _l('kalao-kus-yuvasina', 'Kalao yuvaya', 'Kalaoyu kuş yuvasına götür.', 'kalao', 'kus-yuvasi', 9, 10, 264, 'Orta'),
        _l('kartopu-yuvarlayan-ayi-igloya', 'Kartopu yuvarlayan ayı igloya', 'Kartopu yuvarlayan ayıyı igloya götür.', 'kartopu-yuvarlayan-ayi', 'iglo', 11, 12, 265, 'Orta'),
        _l('pasta-kamyoneti-dogum-gunune', 'Pasta kamyoneti doğum gününe', 'Pasta kamyonetini doğum günü pastasına götür.', 'pasta-kamyoneti', 'dogum-gunu-pastasi', 11, 12, 266, 'Orta'),
        _l('fener-gemisi-limana', 'Fener gemisi limana', 'Fener gemisini limana götür.', 'fener-gemisi', 'liman', 13, 14, 267, 'Zor'),
        _l('harita-okuyan-dinozor-hazineye', 'Harita okuyan dinozor hazineye', 'Harita okuyan dinozoru hazine sandığına götür.', 'harita-okuyan-dinozor', 'hazine-sandigi', 14, 15, 268, 'Zor'),
        _l('cicek-sulayan-dinozor-ari-kovanina', 'Çiçek sulayan dinozor kovana', 'Çiçek sulayan dinozoru arı kovanına götür.', 'cicek-sulayan-dinozor', 'ari-kovani', 16, 17, 269, 'En zor'),
        _l('kar-kureyen-dinozor-kayak-evine', 'Kar küreyen dinozor kayak evine', 'Kar küreyen dinozoru kayak evine götür.', 'kar-kureyen-dinozor', 'kayak-evi', 18, 19, 270, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('markhor', 'Markhor', 'Markhorun', 'Burgu boynuzlar, kulaklar ve sakal.'),
            ('kakapo', 'Kakapo', 'Kakaponun', 'Yüz diski, kanatlar ve tüyler.'),
            ('kardan-inek', 'Kardan inek', 'Kardan ineğin', 'Boynuzlar, kulaklar ve çan.'),
            ('karli-kameriye', 'Karlı kameriye', 'Kameriyenin', 'Çatı, direkler ve çamlar.'),
            ('kardan-tavus', 'Kardan tavus', 'Kardan tavusun', 'Yelpaze kuyruk, taç tüyleri ve kanatlar.'),
            ('cherimoya', 'Çerimoya', 'Çerimoyanın', 'Pullar, sap ve yapraklar.'),
            ('baobab-meyvesi', 'Baobab meyvesi', 'Baobab meyvelerinin', 'Saplar, meyveler ve yapraklar.'),
            ('kalanso', 'Kalanşo', 'Kalanşonun', 'Yapraklar, saplar ve çiçek kümeleri.'),
            ('muskari', 'Müskari', 'Müskarilerin', 'Yapraklar, saplar ve minik çiçekler.'),
            ('cicekli-geyik', 'Çiçekli geyik', 'Geyiğin', 'Boynuzlar, kulaklar ve çiçekler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('ay-ay', 'Ay-ay', 'ay-ay'), ('saki-maymunu', 'Saki maymunu', 'saki maymunu'),
            ('kalao', 'Kalao', 'kalao'), ('kartopu-yuvarlayan-ayi', 'Kartopu yuvarlayan ayı', 'kartopu yuvarlayan ayı'),
            ('patenci-fil', 'Patenci fil', 'patenci fil'), ('fener-gemisi', 'Fener gemisi', 'fener gemisi'),
            ('kitap-bisikleti', 'Kitap bisikleti', 'kitap bisikleti'), ('yuzu', 'Yuzu', 'yuzu'),
            ('kana-cicegi', 'Kana çiçeği', 'kana çiçeği'),
            ('cay-icen-dinozor', 'Çay içen dinozor', 'çay içen dinozor'),
        ]
    ],
}
