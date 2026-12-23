"""Günlük parti 20 (23 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim20  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-23'
MANDALA_TOHUM = {188: 2188, 195: 1195}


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
        _b('emu', 'Emu', 'Emuyu boya. Boynu upuzun!', 'Uzun boyunlu, tüylü bir emu.'),
        _b('antilop', 'Antilop', 'Antilobu boya. Boynuzları dimdik!', 'Uzun düz boynuzlu, ince bacaklı bir antilop.'),
        _b('balina-kopekbaligi', 'Balina köpekbalığı', 'Balığı boya. Benekleri var!', 'Benekli, kocaman ağızlı bir balina köpekbalığı.'),
        _b('sempanze', 'Şempanze', 'Şempanzeyi boya. Gülümsüyor!', 'Kocaman kulaklı, gülümseyen bir şempanze.'),
        _b('kanada-geyigi', 'Kanada geyiği', 'Geyiği boya. Boynuzları kürek gibi!', 'Kürek boynuzlu, iri bir Kanada geyiği.'),
        _b('gekko', 'Gekko', 'Gekkoyu boya. Duvara tırmanıyor!', 'Taş duvarda duran, iri gözlü bir gekko.'),
        _b('gergedan-bocegi', 'Gergedan böceği', 'Böceği boya. Boynuzu kocaman!', 'Parlak kabuklu, boynuzlu bir gergedan böceği.'),
        _b('ara-papagani', 'Ara papağanı', 'Papağanı boya. Kuyruğu upuzun!', 'Dalda tünemiş, uzun kuyruklu bir ara papağanı.'),
        _b('dingo', 'Dingo', 'Dingoyu boya. Kulakları dik!', 'Dik kulaklı, kabarık kuyruklu bir dingo.'),
        _b('fok-yavrusu', 'Fok yavrusu', 'Yavruyu boya. Buzda dinleniyor!', 'Buzun üstünde yatan, iri gözlü bir fok yavrusu.'),
    ],
    'kis-boyama': [
        _b('kardan-panda', 'Kardan panda', 'Kardan pandayı boya. Atkısı var!', 'Dal kollu, atkılı bir kardan panda.'),
        _b('kardan-flamingo', 'Kardan flamingo', 'Kardan flamingoyu boya. Tek ayak üstünde!', 'Bereli, tek ayak üstünde duran bir kardan flamingo.'),
        _b('patenci-kedi', 'Patenci kedi', 'Kediyi boya. Buzda kayıyor!', 'Kazaklı, buz pateni yapan bir kedi.'),
        _b('karda-kamp-atesi', 'Karda kamp ateşi', 'Ateşi boya. Karda ısıtıyor!', 'Karlı yerde odunlarla yanan bir kamp ateşi.'),
        _b('karli-telefon-kulubesi', 'Karlı telefon kulübesi', 'Kulübeyi boya. Çatısı karlı!', 'Kubbe çatılı, karlı bir telefon kulübesi.'),
        _b('kayakci-tavsan', 'Kayakçı tavşan', 'Tavşanı boya. Yokuştan kayıyor!', 'Gözlüklü, batonlu, kayak yapan bir tavşan.'),
        _b('karli-kus-evi', 'Karlı kuş evi', 'Kuş evini boya. Serçeler gelmiş!', 'Çatısı karlı bir kuş evi ve iki serçe.'),
        _b('kizakli-panda', 'Kızaklı panda', 'Pandayı boya. Kızakla kayıyor!', 'Atkılı, kızakla kayan bir panda.'),
        _b('karli-bisiklet', 'Karlı bisiklet', 'Bisikleti boya. Sepeti karlı!', 'Sepetinde ve çamurluklarında kar olan bir bisiklet.'),
        _b('kardan-lama', 'Kardan lama', 'Kardan lamayı boya. Boynu upuzun!', 'Uzun boyunlu, atkılı bir kardan lama.'),
    ],
    'tasit-boyama': [
        _b('mopet', 'Mopet', 'Mopedi boya. Sepeti var!', 'Arka sepetli, küçük bir mopet.'),
        _b('dolmus', 'Dolmuş', 'Dolmuşu boya. Yolcu bekliyor!', 'Tavanında tabelası olan bir dolmuş minibüsü.'),
        _b('tur-otobusu', 'Tur otobüsü', 'Otobüsü boya. Üstü açık!', 'Üst katı açık, yolcularıyla bir tur otobüsü.'),
        _b('yuk-mavnasi', 'Yük mavnası', 'Mavnayı boya. Yük taşıyor!', 'Nehirde yük kasaları taşıyan uzun bir mavna.'),
        _b('tekerlekli-sandalye', 'Tekerlekli sandalye', 'Sandalyeyi boya. Tekerleri kocaman!', 'Büyük tekerlekli, yastıklı bir tekerlekli sandalye.'),
        _b('kamp-romorku', 'Kamp römorku', 'Römorku boya. Damla gibi!', 'Pencereli, kapılı, damla biçimli bir kamp römorku.'),
        _b('kahve-kamyoneti', 'Kahve kamyoneti', 'Kamyoneti boya. Satış penceresi açık!', 'Tenteli satış penceresi olan bir kahve kamyoneti.'),
        _b('bisiklet-romorku', 'Bisiklet römorku', 'Römorku boya. İçinde çocuk var!', 'Bisiklete bağlı, bayraklı bir çocuk römorku.'),
        _b('elektrikli-kaykay', 'Elektrikli kaykay', 'Kaykayı boya. Kumandası var!', 'Pilli, kumandalı bir elektrikli kaykay.'),
        _b('kum-yelkenlisi', 'Kum yelkenlisi', 'Yelkenliyi boya. Kumda gidiyor!', 'Üç tekerlekli, yelkenli bir kum aracı.'),
    ],
    'meyve-sebze-boyama': [
        _b('jaka-meyvesi', 'Jaka meyvesi', 'Meyveyi boya. Kabuğu dikenli!', 'İri, dikenli kabuklu bir jaka meyvesi ve dilimi.'),
        _b('longan', 'Longan', 'Longanları boya. Salkım salkım!', 'Dalda salkım hâlinde longanlar ve soyulmuş biri.'),
        _b('nektarin', 'Nektarin', 'Nektarini boya. Kabuğu pürüzsüz!', 'Yapraklı bir nektarin ve çekirdekli yarısı.'),
        _b('kakao-meyvesi', 'Kakao meyvesi', 'Kakao meyvesini boya. Oluk oluk!', 'Dalda oluklu bir kakao meyvesi ve çekirdekleri.'),
        _b('cin-lahanasi', 'Çin lahanası', 'Lahanayı boya. Sapları bembeyaz!', 'Beyaz saplı, geniş yapraklı bir Çin lahanası.'),
        _b('semizotu', 'Semizotu', 'Semizotunu boya. Yaprakları etli!', 'Saksıda etli yapraklı bir semizotu.'),
        _b('kekik', 'Kekik', 'Kekiği boya. Çiçekleri mor!', 'Saksıda minik yapraklı, mor çiçekli bir kekik.'),
        _b('mercimek', 'Mercimek', 'Mercimekleri boya. Kase dolu!', 'Bir kase ve bir kavanoz mercimek.'),
        _b('meyveli-yogurt', 'Meyveli yoğurt', 'Bardağı boya. Kat kat meyve!', 'Kat kat meyveli, tepesi kirazlı bir yoğurt.'),
        _b('karalahana', 'Karalahana', 'Karalahanayı boya. Yaprakları kıvırcık!', 'Kıvırcık yapraklı bir karalahana.'),
    ],
    'dinozor-boyama': [
        _b('mucit-dinozor', 'Mucit dinozor', 'Dinozoru boya. Robot icat etmiş!', 'Tezgâhında küçük bir robot yapan dinozor.'),
        _b('yelkenci-dinozor', 'Yelkenci dinozor', 'Dinozoru boya. Yelkenliyle gidiyor!', 'Şapkalı, yelkenli teknesiyle denize açılan bir dinozor.'),
        _b('judocu-dinozor', 'Judocu dinozor', 'Dinozoru boya. Kuşağını bağlamış!', 'Judo giysili, kuşaklı bir dinozor.'),
        _b('frizbici-dinozor', 'Frizbici dinozor', 'Dinozoru boya. Frizbi fırlatıyor!', 'Çimende frizbi fırlatan bir dinozor.'),
        _b('ip-atlayan-dinozor', 'İp atlayan dinozor', 'Dinozoru boya. İp atlıyor!', 'Dönen ipin içinde zıplayan bir dinozor.'),
        _b('kum-kalesi-yapan-dinozor', 'Kum kalesi yapan dinozor', 'Dinozoru boya. Kale yapıyor!', 'Kovası ve küreğiyle kum kalesi yapan bir dinozor.'),
        _b('baloncuk-yapan-dinozor', 'Baloncuk yapan dinozor', 'Dinozoru boya. Baloncuklar uçuyor!', 'Çubukla sabun baloncukları yapan bir dinozor.'),
        _b('cemberci-dinozor', 'Çemberci dinozor', 'Dinozoru boya. Çember çeviriyor!', 'Belinde çember çeviren bir dinozor.'),
        _b('yapboz-yapan-dinozor', 'Yapboz yapan dinozor', 'Dinozoru boya. Son parçayı takıyor!', 'Masada yapboz tamamlayan bir dinozor.'),
        _b('hediye-paketleyen-dinozor', 'Hediye paketleyen dinozor', 'Dinozoru boya. Hediye hazırlıyor!', 'Kurdeleli büyük bir paket hazırlayan dinozor.'),
    ],
    'cicek-boyama': [
        _b('kartopu-cicegi', 'Kartopu çiçeği', 'Çalıyı boya. Top top çiçekli!', 'Top biçiminde beyaz çiçekleri olan bir çalı.'),
        _b('gelin-taci', 'Gelin tacı', 'Gelin tacını boya. Dalları çiçekli!', 'Eğik dalları minik beyaz çiçeklerle dolu bir çalı.'),
        _b('cicekli-kaykay', 'Çiçekli kaykay', 'Kaykayı boya. Çiçek açmış!', 'Üstü çiçek desenli, çiçek açan bir kaykay.'),
        _b('cicekli-cay-fincani', 'Çiçekli çay fincanı', 'Fincanı boya. Çiçek desenli!', 'Tabağıyla çiçek desenli, dumanı tüten bir fincan.'),
        _b('cicekli-bulut', 'Çiçekli bulut', 'Bulutu boya. Çiçek yağdırıyor!', 'Gülen, yağmur yerine çiçek yağdıran bir bulut.'),
        _b('cicekli-kirpi', 'Çiçekli kirpi', 'Kirpiyi boya. Dikenlerinde çiçek var!', 'Dikenlerine çiçek takılmış bir kirpi.'),
        _b('cicekli-gozluk', 'Çiçekli gözlük', 'Gözlüğü boya. Çerçevesi çiçekli!', 'Çerçevesinde çiçekler olan yuvarlak bir gözlük.'),
        _b('cicekli-balon', 'Çiçekli balon', 'Balonu boya. Çiçek desenli!', 'Çiçek desenli, ipli bir balon.'),
        _b('cicekli-otobus', 'Çiçekli otobüs', 'Otobüsü boya. Çiçeklerle süslü!', 'Yanları ve tavanı çiçekli bir otobüs.'),
        _b('cicekli-dondurma', 'Çiçekli dondurma', 'Dondurmayı boya. Tepesinde çiçek var!', 'Üç toplu, tepesi çiçekli bir külah dondurma.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 186) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 189 else 2 if i < 193 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 189 else 1 if i < 193 else 2])
        for i in range(186, 196)
    ],
    'noktalari-birlestir': [
        _n('kum-yelkenlisi', 'Kum yelkenlisi', 14, 'e', [4], [0, 1, 2, 3, 5, 6], 'bir kum yelkenlisi.'),
        _n('kamp-romorku', 'Kamp römorku', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir kamp römorku.'),
        _n('emu', 'Emu', 16, 'ya', [2], [0, 1, 3, 4, 5, 6], 'bir emu.'),
        _n('dingo', 'Dingo', 16, 'ya', [3], [0, 1, 2, 4, 5, 6], 'bir dingo.'),
        _n('mopet', 'Mopet', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir mopet.'),
        _n('jaka-meyvesi', 'Jaka meyvesi', 18, 'e', [1], [0, 2, 3, 4, 5], 'bir jaka meyvesi.'),
        _n('kardan-panda', 'Kardan panda', 20, 'ye', [1], [0, 2, 3, 4, 5, 6, 7, 8, 9], 'kardan bir panda.'),
        _n('kanada-geyigi', 'Kanada geyiği', 20, 'ye', [2], [0, 1, 3, 4, 5, 6], 'bir Kanada geyiği.'),
        _n('ara-papagani', 'Ara papağanı', 22, 'ye', [2], [0, 1, 3, 4, 5, 6, 7, 8], 'bir ara papağanı.'),
        _n('cicekli-balon', 'Çiçekli balon', 22, 'ye', [1], [0, 2, 3, 4, 5], 'çiçekli bir balon.'),
    ],
    'sayilarla-boyama': [
        _s('dolmus', 'Dolmuş', [None, 3, 6, 2, None, None, None], 'dolmuş.'),
        _s('tur-otobusu', 'Tur otobüsü', [None, 3, 2, None, 6, None, None, None], 'tur otobüsü.'),
        _s('kahve-kamyoneti', 'Kahve kamyoneti', [None, 2, 4, 6, 5, None, None, None], 'kahve kamyoneti.'),
        _s('kamp-romorku', 'Kamp römorku', [None, 1, 6, 3, None, None, None], 'kamp römorku.'),
        _s('yuk-mavnasi', 'Yük mavnası', [None, 8, 2, 4, 6, None, None], 'yük mavnası.'),
        _s('meyveli-yogurt', 'Meyveli yoğurt', [None, 6, None, None, 9, None, None], 'meyveli yoğurt.'),
        _s('karli-telefon-kulubesi', 'Karlı telefon kulübesi', [None, 1, None, None, None, 6, None, None], 'karlı telefon kulübesi.'),
        _s('fok-yavrusu', 'Fok yavrusu', [5, None, 9, 9, None, None, None], 'fok yavrusu.'),
        _s('mopet', 'Mopet', [None, None, None, 2, None, None, 4], 'mopet.'),
        _s('cicekli-kirpi', 'Çiçekli kirpi', [None, 3, None, 8, None, None], 'çiçekli kirpi.'),
    ],
    'labirent': [
        _l('emu-uzume', 'Emu üzüme', 'Emuyu üzüme götür.', 'emu', 'uzum', 7, 8, 211, 'Kolay'),
        _l('dingo-kemige', 'Dingo kemiğe', 'Dingoyu kemiğe götür.', 'dingo', 'kemik', 7, 8, 212, 'Kolay'),
        _l('sempanze-muza', 'Şempanze muza', 'Şempanzeyi muza götür.', 'sempanze', 'muz', 9, 10, 213, 'Kolay'),
        _l('kizakli-panda-kis-kulubesine', 'Kızaklı panda kulübeye', 'Kızaklı pandayı kış kulübesine götür.', 'kizakli-panda', 'kis-kulubesi', 9, 10, 214, 'Orta'),
        _l('patenci-kedi-donmus-gole', 'Patenci kedi göle', 'Patenci kediyi donmuş göle götür.', 'patenci-kedi', 'donmus-gol', 11, 12, 215, 'Orta'),
        _l('kayakci-tavsan-havuca', 'Kayakçı tavşan havuca', 'Kayakçı tavşanı havuca götür.', 'kayakci-tavsan', 'havuc', 11, 12, 216, 'Orta'),
        _l('fok-yavrusu-baliga', 'Fok yavrusu balığa', 'Fok yavrusunu balığa götür.', 'fok-yavrusu', 'balik', 13, 14, 217, 'Zor'),
        _l('mopet-pizzaya', 'Mopet pizzaya', 'Mopedi pizzaya götür.', 'mopet', 'pizza', 14, 15, 218, 'Zor'),
        _l('mucit-dinozor-robota', 'Mucit dinozor robota', 'Mucit dinozoru robota götür.', 'mucit-dinozor', 'robot', 16, 17, 219, 'En zor'),
        _l('yelkenci-dinozor-yelkenliye', 'Yelkenci dinozor yelkenliye', 'Yelkenci dinozoru yelkenliye götür.', 'yelkenci-dinozor', 'yelkenli', 18, 19, 220, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('karli-telefon-kulubesi', 'Karlı telefon kulübesi', 'Kulübenin', 'Kubbe, camlar ve telefon.'),
            ('karli-kus-evi', 'Karlı kuş evi', 'Kuş evinin', 'Çatı, delik ve serçeler.'),
            ('kakao-meyvesi', 'Kakao meyvesi', 'Meyvenin', 'Kabuk, yapraklar ve çekirdekler.'),
            ('meyveli-yogurt', 'Meyveli yoğurt', 'Bardağın', 'Bardak, katlar ve kiraz.'),
            ('cicekli-gozluk', 'Çiçekli gözlük', 'Gözlüğün', 'Camlar, saplar ve çiçekler.'),
            ('cicekli-balon', 'Çiçekli balon', 'Balonun', 'Balon, desenler ve ip.'),
            ('cicekli-dondurma', 'Çiçekli dondurma', 'Dondurmanın', 'Külah, toplar ve çiçek.'),
            ('karda-kamp-atesi', 'Karda kamp ateşi', 'Ateşin', 'Alevler, odunlar ve taşlar.'),
            ('gergedan-bocegi', 'Gergedan böceği', 'Böceğin', 'Kabuk, boynuz ve bacaklar.'),
            ('kartopu-cicegi', 'Kartopu çiçeği', 'Çalının', 'Top çalı, gövde ve yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('emu', 'Emu', 'emu'), ('sempanze', 'Şempanze', 'şempanze'), ('gekko', 'Gekko', 'gekko'),
            ('gergedan-bocegi', 'Gergedan böceği', 'gergedan böceği'), ('dingo', 'Dingo', 'dingo'),
            ('kardan-panda', 'Kardan panda', 'kardan panda'), ('mopet', 'Mopet', 'mopet'),
            ('kakao-meyvesi', 'Kakao meyvesi', 'kakao meyvesi'), ('cicekli-kirpi', 'Çiçekli kirpi', 'çiçekli kirpi'),
            ('kum-kalesi-yapan-dinozor', 'Kum kalesi yapan dinozor', 'kum kalesi yapan dinozor'),
        ]
    ],
}
