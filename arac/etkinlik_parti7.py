"""Günlük parti 6 (10 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim7  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)

TARIH = '2026-12-10'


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
        _b('geyik', 'Geyik', 'Geyiği boya. Boynuzları dallı!', 'Önden bakan, dallı boynuzlu bir geyik.'),
        _b('kurt', 'Kurt', 'Kurdu boya. Kulakları sivri!', 'Sivri kulaklı, tüylü bir kurt.'),
        _b('tembel-hayvan', 'Tembel hayvan', 'Tembel hayvanı boya. Dala asılmış!', 'Dala asılmış, gülümseyen bir tembel hayvan.'),
        _b('pelikan', 'Pelikan', 'Pelikanı boya. Gagası kocaman!', 'Gagası keseli bir pelikan.'),
        _b('tukan', 'Tukan', 'Tukanı boya. Gagası renkli olsun!', 'Dalda duran, iri gagalı bir tukan.'),
        _b('muhabbet-kusu', 'Muhabbet kuşu', 'Muhabbet kuşunu boya.', 'Tünekte duran bir muhabbet kuşu.'),
        _b('kertenkele', 'Kertenkele', 'Kertenkeleyi boya. Kuyruğu uzun!', 'Yukarıdan bakılan, benekli bir kertenkele.'),
        _b('istakoz', 'Istakoz', 'Istakozu boya. Kıskaçları büyük!', 'İri kıskaçlı bir ıstakoz.'),
        _b('tirtil', 'Tırtıl', 'Tırtılı boya. Halkalarını say!', 'Gülen, halka halka bir tırtıl.'),
        _b('kugu', 'Kuğu', 'Kuğuyu boya. Suda yüzüyor!', 'Suda yüzen, uzun boyunlu bir kuğu.'),
    ],
    'kis-boyama': [
        _b('penguen-paten', 'Paten yapan penguen', 'Pengueni boya. Paten yapıyor!', 'Atkılı, patenli bir penguen.'),
        _b('kar-tavsani', 'Kar tavşanı', 'Tavşanı boya. Karda oturuyor!', 'Karda oturan, uzun kulaklı bir tavşan.'),
        _b('odun-yigini', 'Odun yığını', 'Odunları boya. Ateş de var!', 'Üst üste kütükler ve bir alev.'),
        _b('kayak-gozlugu', 'Kayak gözlüğü', 'Kayak gözlüğünü boya.', 'Kayışlı bir kayak gözlüğü.'),
        _b('termometre', 'Termometre', 'Termometreyi boya. Hava soğuk!', 'Kar taneleriyle bir termometre.'),
        _b('husky', 'Husky köpeği', 'Köpeği boya. Kuyruğu kıvrık!', 'Tasmalı, kıvrık kuyruklu bir husky.'),
        _b('kardan-kedi', 'Kardan kedi', 'Kardan kediyi boya.', 'Kardan yapılmış, düğmeli bir kedi.'),
        _b('karli-sokak-lambasi', 'Karlı sokak lambası', 'Lambayı boya. Kar yağıyor!', 'Karda duran, tabelalı bir sokak lambası.'),
        _b('karli-araba', 'Karlı araba', 'Arabayı boya. Üstü karlı!', 'Tavanında kar olan bir araba.'),
        _b('buz-hokeyi', 'Buz hokeyi', 'Sopaları ve pakı boya.', 'İki hokey sopası ve bir pak.'),
    ],
    'tasit-boyama': [
        _b('okul-otobusu', 'Okul otobüsü', 'Okul otobüsünü boya.', 'Önden bakan bir okul otobüsü.'),
        _b('damperli-kamyon', 'Damperli kamyon', 'Kamyonu boya. Taş taşıyor!', 'Taş dolu damperli bir kamyon.'),
        _b('gondol', 'Gondol', 'Gondolu boya. Kürekle gidiyor!', 'Kürekçisiyle bir gondol.'),
        _b('sal', 'Sal', 'Salı boya. Yelkeni var!', 'Kütüklerden yapılmış, yelkenli bir sal.'),
        _b('golf-arabasi', 'Golf arabası', 'Golf arabasını boya.', 'Tavanlı, çantalı bir golf arabası.'),
        _b('bicerdover', 'Biçerdöver', 'Biçerdöveri boya. Ekin biçiyor!', 'Tarlada ekin biçen bir biçerdöver.'),
        _b('surat-teknesi', 'Sürat teknesi', 'Tekneyi boya. Çok hızlı!', 'Köpük saçan bir sürat teknesi.'),
        _b('tandem-bisiklet', 'İki kişilik bisiklet', 'Bisikleti boya. İki selesi var!', 'İki kişilik, sepetli bir bisiklet.'),
        _b('su-tankeri', 'Su tankeri', 'Su tankerini boya.', 'Damla resimli bir su tankeri.'),
        _b('minibus', 'Minibüs', 'Minibüsü boya. Bagajı üstte!', 'Üstünde bagajı olan bir minibüs.'),
    ],
    'meyve-sebze-boyama': [
        _b('mandalina', 'Mandalina', 'Mandalinayı boya. Dilimlerini say!', 'Ortadan kesilmiş bir mandalina.'),
        _b('bogurtlen', 'Böğürtlen', 'Böğürtleni boya. Taneleri çok!', 'Yapraklı bir böğürtlen.'),
        _b('marul', 'Marul', 'Marulu boya. Yaprakları kıvrık!', 'Kıvrık yapraklı bir marul.'),
        _b('zencefil', 'Zencefil', 'Zencefili boya.', 'Filizli bir zencefil kökü ve dilimi.'),
        _b('lici', 'Liçi', 'Liçileri boya. Kabuğu pütürlü!', 'Dalda liçiler, biri açılmış.'),
        _b('badem', 'Badem', 'Bademleri boya.', 'İki badem ve bir yaprak.'),
        _b('antep-fistigi', 'Antep fıstığı', 'Fıstıkları boya. İçi yeşil!', 'Kabuğu açık iki Antep fıstığı.'),
        _b('tatli-patates', 'Tatlı patates', 'Tatlı patatesi boya.', 'Bir tatlı patates ve dilimi.'),
        _b('meyve-salatasi', 'Meyve salatası', 'Meyve salatasını boya. Afiyet olsun!', 'Kâsede elma, kiraz ve portakal.'),
        _b('sebze-sepeti', 'Sebze sepeti', 'Sepeti boya. Sebzeler dolu!', 'Domates, pırasa ve havuçlu bir sepet.'),
    ],
    'dinozor-boyama': [
        _b('dalgic-dinozor', 'Dalgıç dinozor', 'Dinozoru boya. Suyun altında!', 'Maskeli, şnorkelli bir dinozor.'),
        _b('futbolcu-dinozor', 'Gol atan dinozor', 'Dinozoru boya. Gol atacak!', 'Topu kaleye süren bir dinozor.'),
        _b('kampci-dinozor', 'Kampçı dinozor', 'Dinozoru boya. Çadırı var!', 'Çadırın yanında, ateş başında bir dinozor.'),
        _b('balerin-dinozor', 'Balerin dinozor', 'Dinozoru boya. Dans ediyor!', 'Tütülü, kurdeleli bir dinozor.'),
        _b('sihirbaz-dinozor', 'Sihirbaz dinozor', 'Dinozoru boya. Sihirli değneği var!', 'Sivri şapkalı, değnekli bir dinozor.'),
        _b('korsan-dinozor', 'Korsan dinozor', 'Dinozoru boya. Hazine sandığı var!', 'Göz bantlı, sandıklı bir korsan dinozor.'),
        _b('kovboy-dinozor', 'Kovboy dinozor', 'Dinozoru boya. Şapkası geniş!', 'Kovboy şapkalı, mendilli bir dinozor.'),
        _b('dedektif-dinozor', 'Dedektif dinozor', 'Dinozoru boya. İz sürüyor!', 'Büyüteçli, şapkalı bir dinozor.'),
        _b('bilim-insani-dinozor', 'Bilim insanı dinozor', 'Dinozoru boya. Deney yapıyor!', 'Gözlüklü, deney tüplü bir dinozor.'),
        _b('patenci-dinozor', 'Patenci dinozor', 'Dinozoru boya. Buzda kayıyor!', 'Bereli, patenli bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('begonvil', 'Begonvil', 'Begonvili boya. Çiçekleri çok!', 'Dallarında küçük çiçekler olan bir begonvil.'),
        _b('aslanagzi', 'Aslanağzı', 'Aslanağzını boya.', 'Saplarında sıra sıra çiçekler.'),
        _b('kozmos', 'Kozmos', 'Kozmosu boya. Yaprakları dişli!', 'Sekiz yapraklı bir kozmos.'),
        _b('hanimeli', 'Hanımeli', 'Hanımeliyi boya.', 'Dalda ince uzun hanımeli çiçekleri.'),
        _b('cicekli-kaktus', 'Çiçekli kaktüs', 'Kaktüsü boya. Çiçek açmış!', 'Saksıda çiçek açmış bir kaktüs.'),
        _b('kupe-cicegi', 'Küpe çiçeği', 'Küpe çiçeklerini boya. Sallanıyorlar!', 'Daldan sarkan küpe çiçekleri.'),
        _b('cicekli-kemer', 'Çiçekli kemer', 'Kemeri boya. Çiçeklerle dolu!', 'Çiçeklerle sarılı bir kemer.'),
        _b('cicekli-el-arabasi', 'Çiçekli el arabası', 'El arabasını boya.', 'Çiçek dolu bir el arabası.'),
        _b('kelebekli-cicek', 'Kelebekli çiçek', 'Çiçeği ve kelebeği boya.', 'Bir çiçek ve yanında kelebek.'),
        _b('cicekli-cizme', 'Çiçekli çizme', 'Çizmeyi boya. İçinde çiçek var!', 'Saksı olmuş, benekli bir çizme.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 56) % 3],
         ('mandala', ({64: 1064}.get(i, i), 1 if i < 59 else 2 if i < 63 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 59 else 1 if i < 63 else 2])
        for i in range(56, 66)
    ],
    'noktalari-birlestir': [
        _n('badem', 'Badem', 12, 'ye', [0], [1, 2, 3, 4], 'iki badem.'),
        _n('mandalina', 'Mandalina', 14, 'e', [0], [1, 2, 3], 'kesilmiş bir mandalina.'),
        _n('kayak-gozlugu', 'Kayak gözlüğü', 14, 'e', [1], [0, 2, 3], 'bir kayak gözlüğü.'),
        _n('kugu', 'Kuğu', 16, 'ya', [1], [0, 2, 3, 4, 5], 'yüzen bir kuğu.'),
        _n('golf-arabasi', 'Golf arabası', 18, 'e', [2], [0, 1, 3, 4, 5], 'bir golf arabası.'),
        _n('istakoz', 'Istakoz', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir ıstakoz.'),
        _n('okul-otobusu', 'Okul otobüsü', 20, 'ye', [0], [1, 2, 3, 4, 5, 6], 'bir okul otobüsü.'),
        _n('pelikan', 'Pelikan', 20, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir pelikan.'),
        _n('geyik', 'Geyik', 22, 'ye', [3], [0, 1, 2, 4, 5], 'boynuzlu bir geyik.'),
        _n('tukan', 'Tukan', 24, 'e', [1], [0, 2, 3, 4, 5, 6], 'dalda bir tukan.'),
    ],
    'sayilarla-boyama': [
        _s('geyik', 'Geyik', [None, 7, 4, 7, None, None], 'boynuzlu geyik.'),
        _s('okul-otobusu', 'Okul otobüsü', [3, 6, None, None, 9, None, None], 'sarı okul otobüsü.'),
        _s('kozmos', 'Kozmos', [None, 1, 3, None], 'pembe kozmos.'),
        _s('mandalina', 'Mandalina', [4, None, 3, None], 'turuncu mandalina.'),
        _s('tukan', 'Tukan', [None, 9, 9, 4, None, 3, None], 'renkli gagalı tukan.'),
        _s('gondol', 'Gondol', [6, 1, None, None, None, None], 'suda gondol.'),
        _s('husky', 'Husky köpeği', [None, None, 7, 7, 7, 9, None], 'husky köpeği.'),
        _s('kugu', 'Kuğu', [6, 9, 9, None, 9, None], 'suda kuğu.'),
        _s('surat-teknesi', 'Sürat teknesi', [6, 1, 9, 3, None, None], 'hızlı tekne.'),
        _s('damperli-kamyon', 'Damperli kamyon', [4, 1, 3, 9, None, None], 'taş taşıyan kamyon.'),
    ],
    'labirent': [
        _l('geyik-agaca', 'Geyik ağaca', 'Geyiği ağaca götür.', 'geyik', 'kis-agaci', 7, 8, 81, 'Kolay'),
        _l('tukan-muza', 'Tukan muza', 'Tukanı muza götür.', 'tukan', 'muz', 7, 8, 82, 'Kolay'),
        _l('pelikan-baliga', 'Pelikan balığa', 'Pelikanı balığa götür.', 'pelikan', 'balik', 9, 10, 83, 'Kolay'),
        _l('tirtil-elmaya', 'Tırtıl elmaya', 'Tırtılı elmaya götür.', 'tirtil', 'elma', 9, 10, 84, 'Orta'),
        _l('kertenkele-kaktusa', 'Kertenkele kaktüse', 'Kertenkeleyi kaktüse götür.', 'kertenkele', 'kaktus', 11, 12, 85, 'Orta'),
        _l('husky-kizaga', 'Husky kızağa', 'Köpeği kızağa götür.', 'husky', 'kizak', 11, 12, 86, 'Orta'),
        _l('okul-otobusu-eve', 'Okul otobüsü eve', 'Okul otobüsünü eve götür.', 'okul-otobusu', 'ev', 13, 14, 87, 'Zor'),
        _l('sal-hindistan-cevizine', 'Sal hindistan cevizine', 'Salı hindistan cevizine götür.', 'sal', 'hindistan-cevizi', 14, 15, 88, 'Zor'),
        _l('dalgic-dinozor-denizaltiya', 'Dalgıç dinozor denizaltıya', 'Dinozoru denizaltıya götür.', 'dalgic-dinozor', 'denizalti', 16, 17, 89, 'En zor'),
        _l('korsan-dinozor-hediyeye', 'Korsan dinozor hediyeye', 'Korsan dinozoru hediyeye götür.', 'korsan-dinozor', 'hediye', 18, 19, 90, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('istakoz', 'Istakoz', 'Istakozun', 'Kıskaçlar, bacaklar ve kuyruk.'),
            ('kayak-gozlugu', 'Kayak gözlüğü', 'Gözlüğün', 'Cam, kayış ve parıltı.'),
            ('okul-otobusu', 'Okul otobüsü', 'Otobüsün', 'Cam, farlar ve tekerler.'),
            ('meyve-salatasi', 'Meyve salatası', 'Kâsenin', 'Kâse, kirazlar ve dilimler.'),
            ('kozmos', 'Kozmos', 'Çiçeğin', 'Yapraklar, göbek ve sap.'),
            ('mandalina', 'Mandalina', 'Mandalinanın', 'Kabuk ve dilimler.'),
            ('kurt', 'Kurt', 'Kurdun', 'Kulaklar, gözler ve tüyler.'),
            ('geyik', 'Geyik', 'Geyiğin', 'Boynuzlar, kulaklar ve benekler.'),
            ('cicekli-kemer', 'Çiçekli kemer', 'Kemerin', 'Kemer, çiçekler ve yapraklar.'),
            ('kardan-kedi', 'Kardan kedi', 'Kedinin', 'Kulaklar, bıyıklar ve patiler.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), ac) for s, ad, ac in [
            ('istakoz', 'Istakoz', '5 adımda ıstakoz.'), ('kurt', 'Kurt', '5 adımda kurt.'),
            ('tembel-hayvan', 'Tembel hayvan', '5 adımda tembel hayvan.'), ('pelikan', 'Pelikan', '6 adımda pelikan.'),
            ('tukan', 'Tukan', '6 adımda tukan.'), ('muhabbet-kusu', 'Muhabbet kuşu', '6 adımda muhabbet kuşu.'),
            ('kertenkele', 'Kertenkele', '5 adımda kertenkele.'), ('tirtil', 'Tırtıl', '6 adımda tırtıl.'),
            ('kugu', 'Kuğu', '5 adımda kuğu.'), ('golf-arabasi', 'Golf arabası', '5 adımda golf arabası.'),
        ]
    ],
}
