"""Günlük parti 17 (21 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim18  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-21'
MANDALA_TOHUM = {167: 1167, 168: 1168, 171: 1171, 174: 1174}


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
        _b('vombat', 'Vombat', 'Vombatı boya. Tombul ve sevimli!', 'Kısa bacaklı, tombul bir vombat.'),
        _b('kapibara', 'Kapibara', 'Kapibarayı boya. Başında kuş var!', 'Su kenarında, başında kuş olan bir kapibara.'),
        _b('iguana', 'İguana', 'İguanayı boya. Sırtı dikenli!', 'Dalda duran, sırtı dikenli bir iguana.'),
        _b('orka', 'Orka', 'Orkayı boya. Siyah beyaz!', 'Yüksek sırt yüzgeçli bir orka.'),
        _b('guvercin', 'Güvercin', 'Güvercini boya. Yem topluyor!', 'Kaldırımda yem toplayan bir güvercin.'),
        _b('kobay', 'Kobay', 'Kobayı boya. Tüyleri kabarık!', 'Yem kabının yanında tombul bir kobay.'),
        _b('aksolotl', 'Aksolotl', 'Aksolotlu boya. Gülümsüyor!', 'Tüylü solungaçlı, gülen bir aksolotl.'),
        _b('deniz-papagani', 'Deniz papağanı', 'Deniz papağanını boya. Gagası renkli!', 'Kayada duran, çizgili gagalı bir deniz papağanı.'),
        _b('tarsiyer', 'Tarsiyer', 'Tarsiyeri boya. Gözleri kocaman!', 'Ağaca tutunan, kocaman gözlü bir tarsiyer.'),
        _b('kasuar', 'Kasuar', 'Kasuarı boya. Başında tepelik var!', 'Mavi boyunlu, tepelikli bir kasuar.'),
    ],
    'kis-boyama': [
        _b('kardan-aslan', 'Kardan aslan', 'Kardan aslanı boya. Yelesi kartopu!', 'Yelesi kartoplarından bir kardan aslan.'),
        _b('kayakci-panda', 'Kayakçı panda', 'Pandayı boya. Kayak yapıyor!', 'Bereli, batonlu, kayak yapan bir panda.'),
        _b('kizakli-tilki', 'Kızaklı tilki', 'Tilkiyi boya. Kızakla kayıyor!', 'Atkılı, kızakla tepeden kayan bir tilki.'),
        _b('karli-ciftlik', 'Karlı çiftlik', 'Çiftliği boya. Çatısı karlı!', 'Çitli, çatısı karlı bir çiftlik ambarı.'),
        _b('somine-basinda-kedi', 'Şömine başında kedi', 'Kediyi boya. Ateşin yanında uyuyor!', 'Yanan şöminenin önünde uyuyan bir kedi.'),
        _b('kayakci-fil', 'Kayakçı fil', 'Fili boya. Ponponlu beresi var!', 'Ponponlu bereyle kayak yapan bir fil.'),
        _b('karli-saat-kulesi', 'Karlı saat kulesi', 'Kuleyi boya. Kar yağıyor!', 'Çatısı karlı, saatli bir kule.'),
        _b('kardan-yunus', 'Kardan yunus', 'Kardan yunusu boya. Beresi var!', 'Kardan yapılmış, bereli bir yunus.'),
        _b('karda-geyik', 'Karda geyik', 'Geyiği boya. Boynuzları dallı!', 'Karlı çamların yanında benekli bir geyik.'),
        _b('kizakli-fare', 'Kızaklı fare', 'Fareyi boya. Kızakla kayıyor!', 'Kocaman kulaklı, kızakla kayan bir fare.'),
    ],
    'tasit-boyama': [
        _b('tekne-ev', 'Tekne ev', 'Tekne evi boya. Suyun üstünde!', 'Bacalı, çiçekli bir tekne ev.'),
        _b('akaryakit-tankeri', 'Akaryakıt tankeri', 'Tankeri boya. Tankı kocaman!', 'Uzun tanklı bir akaryakıt kamyonu.'),
        _b('liman', 'Liman', 'Limanı boya. Gemi yanaşıyor!', 'İskelesi, binası ve küçük gemisiyle bir liman.'),
        _b('garaj', 'Garaj', 'Garajı boya. İçinde araba var!', 'Sarmal kapılı, içinde araba olan bir garaj.'),
        _b('demiryolu-gecidi', 'Demiryolu geçidi', 'Geçidi boya. Lambalar yanıyor!', 'Çapraz levhalı, lambalı bir hemzemin geçit.'),
        _b('hangar', 'Hangar', 'Hangarı boya. İçinde uçak var!', 'Kemer çatılı, içinde uçak olan bir hangar.'),
        _b('dag-bisikleti', 'Dağ bisikleti', 'Bisikleti boya. Patikada gidiyor!', 'Dişli tekerlekli bir dağ bisikleti.'),
        _b('ucak-merdiveni', 'Uçak merdiveni', 'Merdiveni boya. Yolcular iniyor!', 'Uçağın kapısına yanaşmış bir merdiven aracı.'),
        _b('gise', 'Gişe', 'Gişeyi boya. Araba bekliyor!', 'Bariyerli bir yol gişesi ve araba.'),
        _b('yuk-vagonu', 'Yük vagonu', 'Vagonu boya. Kapısı sürgülü!', 'Raylarda duran, sürgülü kapılı bir yük vagonu.'),
    ],
    'meyve-sebze-boyama': [
        _b('mango-agaci', 'Mango ağacı', 'Mango ağacını boya. Mangolar sarkıyor!', 'Mangoları sarkan bir ağaç ve kasa.'),
        _b('kivi-dilimleri', 'Kivi dilimleri', 'Kivileri boya. İçi yeşil!', 'Tabakta bir kivi ve dilimleri.'),
        _b('turp-demeti', 'Turp demeti', 'Turpları boya. Yaprakları yeşil!', 'Bağlanmış, yapraklı bir turp demeti.'),
        _b('lahana-tarlasi', 'Lahana tarlası', 'Tarlayı boya. Lahanalar büyüyor!', 'Sıra sıra lahanalar ve bir korkuluk.'),
        _b('sera', 'Sera', 'Serayı boya. İçinde fideler var!', 'Camlı bir sera ve domates fideleri.'),
        _b('meyve-dondurmasi', 'Meyve dondurması', 'Dondurmaları boya. Hepsi meyveli!', 'Çubuklu üç meyveli dondurma.'),
        _b('hindistan-cevizi-agaci', 'Hindistan cevizi ağacı', 'Ağacı boya. Cevizler tepede!', 'Kumsalda bir hindistan cevizi ağacı.'),
        _b('kiraz-kupesi', 'Kiraz küpesi', 'Çocuğu boya. Kulağında kiraz var!', 'Kulaklarına kiraz takmış gülen bir çocuk.'),
        _b('kavun-sepeti', 'Kavun sepeti', 'Sepeti boya. Kavunlar kocaman!', 'İki kavun ve bir dilimle dolu bir sepet.'),
        _b('salyangozlu-marul', 'Salyangozlu marul', 'Marulu boya. Üstünde salyangoz var!', 'Yaprakları üstünde salyangoz olan bir marul.'),
    ],
    'dinozor-boyama': [
        _b('baglamaci-dinozor', 'Bağlamacı dinozor', 'Dinozoru boya. Bağlama çalıyor!', 'Uzun saplı bağlama çalan bir dinozor.'),
        _b('mizikaci-dinozor', 'Mızıkacı dinozor', 'Dinozoru boya. Mızıka çalıyor!', 'Mızıka çalan bir dinozor.'),
        _b('binici-dinozor', 'Binici dinozor', 'Dinozoru boya. Ata biniyor!', 'Eyerli bir ata binen küçük bir dinozor.'),
        _b('limonataci-dinozor', 'Limonatacı dinozor', 'Dinozoru boya. Limonata satıyor!', 'Tenteli tezgâhta limonata satan bir dinozor.'),
        _b('misirci-dinozor', 'Mısırcı dinozor', 'Dinozoru boya. Mısır satıyor!', 'Arabasında haşlanmış mısır satan bir dinozor.'),
        _b('kondoktor-dinozor', 'Kondüktör dinozor', 'Dinozoru boya. Bilet kontrol ediyor!', 'Şapkalı, bilet zımbalı bir kondüktör dinozor.'),
        _b('gazete-dagitan-dinozor', 'Gazete dağıtan dinozor', 'Dinozoru boya. Gazete dağıtıyor!', 'Çantasından gazete fırlatan bir dinozor.'),
        _b('cam-silen-dinozor', 'Cam silen dinozor', 'Dinozoru boya. Camları siliyor!', 'Uzun çekpasla bina camı silen bir dinozor.'),
        _b('tiyatrocu-dinozor', 'Tiyatrocu dinozor', 'Dinozoru boya. Sahnede oynuyor!', 'Perdeli sahnede maskeli bir dinozor.'),
        _b('bisiklet-tamircisi-dinozor', 'Bisiklet tamircisi dinozor', 'Dinozoru boya. Bisiklet tamir ediyor!', 'Anahtarla bisiklet onaran bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('gulhatmi', 'Gülhatmi', 'Gülhatmiyi boya. Sapı upuzun!', 'Çitin yanında uzun saplı bir gülhatmi.'),
        _b('ekinezya', 'Ekinezya', 'Ekinezyaları boya. Ortaları koni gibi!', 'Sarkık yapraklı, koni ortalı iki ekinezya.'),
        _b('horoz-ibigi', 'Horoz ibiği', 'Çiçeği boya. İbik gibi kıvrımlı!', 'Saksıda kıvrımlı bir horoz ibiği çiçeği.'),
        _b('agapantus', 'Agapantus', 'Agapantusu boya. Çiçekleri şemsiye gibi!', 'Şemsiye gibi açan boru çiçekli agapantus.'),
        _b('lantana', 'Lantana', 'Lantanayı boya. Top top çiçekli!', 'Küçük çiçeklerden top kümeli bir lantana.'),
        _b('kokulu-bezelye', 'Kokulu bezelye', 'Çiçekleri boya. Kafese tırmanıyor!', 'Kafese tırmanan kokulu bezelye çiçekleri.'),
        _b('cicekli-kuzu', 'Çiçekli kuzu', 'Kuzuyu boya. Başında çiçek tacı var!', 'Yünlü, çiçek taçlı bir kuzu.'),
        _b('cicekli-cadir', 'Çiçekli çadır', 'Çadırı boya. Üstü çiçekli!', 'Bayraklı, çiçeklerle süslü bir çadır.'),
        _b('cicekli-baykus', 'Çiçekli baykuş', 'Baykuşu boya. Başında çiçekler var!', 'Dalda duran, başı çiçekli bir baykuş.'),
        _b('cicekli-robot', 'Çiçekli robot', 'Robotu boya. Çiçek suluyor!', 'Anteni çiçek olan, elinde çiçek tutan bir robot.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 166) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 169 else 2 if i < 173 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 169 else 1 if i < 173 else 2])
        for i in range(166, 176)
    ],
    'noktalari-birlestir': [
        _n('garaj', 'Garaj', 14, 'e', [1], [0, 2, 3, 4, 5], 'bir garaj.'),
        _n('kardan-yunus', 'Kardan yunus', 14, 'e', [2], [0, 1, 3, 4, 5, 6], 'kardan bir yunus.'),
        _n('hangar', 'Hangar', 16, 'ya', [1], [0, 2, 3, 4, 5, 6], 'bir hangar.'),
        _n('akaryakit-tankeri', 'Akaryakıt tankeri', 16, 'ya', [1], [0, 2, 3, 4, 5, 6, 7], 'bir akaryakıt tankeri.'),
        _n('orka', 'Orka', 18, 'e', [3], [0, 1, 2, 4, 5, 6], 'bir orka.'),
        _n('kavun-sepeti', 'Kavun sepeti', 18, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir kavun sepeti.'),
        _n('tekne-ev', 'Tekne ev', 20, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir tekne ev.'),
        _n('kapibara', 'Kapibara', 20, 'ye', [2], [0, 1, 3, 4, 5, 6], 'bir kapibara.'),
        _n('cicekli-cadir', 'Çiçekli çadır', 22, 'ye', [1], [0, 2, 3, 4, 5], 'çiçekli bir çadır.'),
        _n('salyangozlu-marul', 'Salyangozlu marul', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'salyangozlu bir marul.'),
    ],
    'sayilarla-boyama': [
        _s('garaj', 'Garaj', [None, 2, 1, 9, None, None], 'garaj.'),
        _s('tekne-ev', 'Tekne ev', [3, 7, 2, 1, 9, None, None], 'tekne ev.'),
        _s('hangar', 'Hangar', [None, 4, 9, None, 1, None, None], 'hangar.'),
        _s('akaryakit-tankeri', 'Akaryakıt tankeri', [None, 5, None, 1, 9, None, None, None], 'akaryakıt tankeri.'),
        _s('kardan-yunus', 'Kardan yunus', [None, 3, None, 3, None, 1, None], 'kardan yunus.'),
        _s('liman', 'Liman', [3, 7, None, 1, 2, None, None, None], 'liman.'),
        _s('turp-demeti', 'Turp demeti', [7, None, 4, 8, None, 2], 'turp demeti.'),
        _s('cicekli-robot', 'Çiçekli robot', [None, 9, 3, None, 6, None, None], 'çiçekli robot.'),
        _s('kobay', 'Kobay', [None, 3, None, 5, None, 8, None], 'kobay.'),
        _s('iguana', 'İguana', [None, 4, None, 4, None, 4, None], 'iguana.'),
    ],
    'labirent': [
        _l('kapibara-portakala', 'Kapibara portakala', 'Kapibarayı portakala götür.', 'kapibara', 'portakal', 7, 8, 191, 'Kolay'),
        _l('vombat-havuca', 'Vombat havuca', 'Vombatı havuca götür.', 'vombat', 'havuc', 7, 8, 192, 'Kolay'),
        _l('guvercin-kus-yemligine', 'Güvercin kuş yemliğine', 'Güvercini kuş yemliğine götür.', 'guvercin', 'kus-yemligi', 9, 10, 193, 'Kolay'),
        _l('kizakli-fare-karli-eve', 'Kızaklı fare eve', 'Kızaklı fareyi karlı eve götür.', 'kizakli-fare', 'karli-ev', 9, 10, 194, 'Orta'),
        _l('kayakci-panda-kayak-evine', 'Kayakçı panda kayak evine', 'Kayakçı pandayı kayak evine götür.', 'kayakci-panda', 'kayak-evi', 11, 12, 195, 'Orta'),
        _l('kardan-yunus-buzdagina', 'Kardan yunus buzdağına', 'Kardan yunusu buzdağına götür.', 'kardan-yunus', 'buzdagi', 11, 12, 196, 'Orta'),
        _l('tekne-ev-limana', 'Tekne ev limana', 'Tekne evi limana götür.', 'tekne-ev', 'liman', 13, 14, 197, 'Zor'),
        _l('akaryakit-tankeri-benzin-istasyonuna', 'Tanker benzin istasyonuna', 'Akaryakıt tankerini benzin istasyonuna götür.', 'akaryakit-tankeri', 'benzin-istasyonu', 14, 15, 198, 'Zor'),
        _l('misirci-dinozor-misir-tarlasina', 'Mısırcı dinozor tarlaya', 'Mısırcı dinozoru mısır tarlasına götür.', 'misirci-dinozor', 'misir-tarlasi', 16, 17, 199, 'En zor'),
        _l('gazete-dagitan-dinozor-posta-kutusuna', 'Gazeteci dinozor posta kutusuna', 'Gazete dağıtan dinozoru posta kutusuna götür.', 'gazete-dagitan-dinozor', 'cicekli-posta-kutusu', 18, 19, 200, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('garaj', 'Garaj', 'Garajın', 'Çatı, kapı ve pencere.'),
            ('hangar', 'Hangar', 'Hangarın', 'Kemer, kapı ve uçak.'),
            ('karli-saat-kulesi', 'Karlı saat kulesi', 'Kulenin', 'Çatı, saat ve pencereler.'),
            ('karli-ciftlik', 'Karlı çiftlik', 'Çiftliğin', 'Ambar, çatı ve çitler.'),
            ('sera', 'Sera', 'Seranın', 'Cam çerçeve, saksılar ve kapı.'),
            ('kavun-sepeti', 'Kavun sepeti', 'Sepetin', 'Sepet, sap ve kavunlar.'),
            ('agapantus', 'Agapantus', 'Çiçeğin', 'Sap, yapraklar ve çiçekler.'),
            ('cicekli-cadir', 'Çiçekli çadır', 'Çadırın', 'Çadır, kapı ve çiçekler.'),
            ('yuk-vagonu', 'Yük vagonu', 'Vagonun', 'Gövde, kapı ve tekerlekler.'),
            ('demiryolu-gecidi', 'Demiryolu geçidi', 'Geçidin', 'Levha, direkler ve lambalar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('vombat', 'Vombat', 'vombat'), ('orka', 'Orka', 'orka'), ('tarsiyer', 'Tarsiyer', 'tarsiyer'),
            ('kardan-aslan', 'Kardan aslan', 'kardan aslan'), ('karda-geyik', 'Karda geyik', 'karda geyik'),
            ('tekne-ev', 'Tekne ev', 'tekne ev'), ('dag-bisikleti', 'Dağ bisikleti', 'dağ bisikleti'),
            ('kiraz-kupesi', 'Kiraz küpesi', 'kiraz küpesi'), ('cicekli-baykus', 'Çiçekli baykuş', 'çiçekli baykuş'),
            ('lantana', 'Lantana', 'lantana'),
        ]
    ],
}
