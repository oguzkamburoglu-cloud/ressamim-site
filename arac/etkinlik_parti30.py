"""Günlük parti 30 (2 Ocak 2027): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim30  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2027-01-02'
MANDALA_TOHUM = {288: 1288}


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, ek, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{ek} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)), f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


def _tum(s, haric):
    return [i for i in range(len(CIZIMLER[s]['parcalar'])) if i not in haric]


PARTI = {
    'hayvan-boyama': [
        _b('atmaca', 'Atmaca', 'Atmacayı boya. Göğsü çizgili!', 'Dalda duran, kıvrık gagalı, göğsü çizgili ve uzun kuyruklu bir atmaca.'),
        _b('guve', 'Güve', 'Güveyi boya. Antenleri tüylü!', 'Kanatları benekli, antenleri tüy gibi olan, çiçeklerin arasında uçan bir güve.'),
        _b('florya', 'Florya', 'Floryayı boya. Kanadında sarı şerit var!', 'Dalda tohum yiyen, kalın gagalı ve kanadında sarı şerit olan bir florya.'),
        _b('gerbil', 'Gerbil', 'Gerbili boya. Kuyruğu püsküllü!', 'Tohumların yanında oturan, ön patileriyle bir tohum tutan, uzun püsküllü kuyruklu bir gerbil.'),
        _b('marmoset', 'Marmoset', 'Marmoseti boya. Kulaklarında beyaz püskül var!', 'Dalda oturan, kulaklarında kabarık beyaz püsküller ve çizgili uzun kuyruğu olan küçük bir marmoset.'),
        _b('zipzip-baligi', 'Zıpzıp balığı', 'Zıpzıp balığını boya. Çamurda yürüyor!', 'Çamurun üstünde yüzgeçleriyle yürüyen, gözleri başının tepesinde bir zıpzıp balığı.'),
        _b('uskumru', 'Uskumru', 'Uskumruyu boya. Sırtı dalgalı çizgili!', 'Sırtında dalga gibi çizgiler olan, çatal kuyruklu, hızlı yüzen bir uskumru.'),
        _b('findik-faresi', 'Fındık faresi', 'Fındık faresini boya. Fındık tutuyor!', 'İri gözlü, yuvarlak kulaklı, patileriyle bir fındık tutan tombul bir fındık faresi.'),
        _b('sariasma', 'Sarıasma', 'Sarıasmayı boya. Kanatları siyah!', 'Dalda duran, sarı gövdeli, siyah kanatlı ve siyah kuyruklu bir sarıasma.'),
        _b('alakarga', 'Alakarga', 'Alakargayı boya. Kanadı çizgili!', 'Ağacın yanında duran, tepeliği ve çizgili kanadı olan, meşe palamudu seven bir alakarga.'),
    ],
    'kis-boyama': [
        _b('karli-sinema', 'Karlı sinema', 'Sinemayı boya. Tabelası ışıl ışıl!', 'Işıklı tabelası, iki afiş panosu ve çift kapısı olan, çatısı karlı bir sinema.'),
        _b('karli-otel', 'Karlı otel', 'Oteli boya. Pencereleri çok!', 'Sıra sıra pencereleri, saçaklı girişi ve döner kapısı olan karlı bir otel.'),
        _b('karli-oyuncakci', 'Karlı oyuncakçı', 'Oyuncakçıyı boya. Vitrinde ayıcık var!', 'Vitrininde oyuncak ayı ve oyuncak tren duran, tabelası balonlu, çatısı karlı bir oyuncakçı.'),
        _b('karli-berber', 'Karlı berber', 'Berberi boya. Direği çizgili!', 'Vitrininde koltuk ve ayna olan, kapısının yanında çizgili direği bulunan karlı bir berber.'),
        _b('karli-cicekci', 'Karlı çiçekçi', 'Çiçekçiyi boya. Vitrin çiçek dolu!', 'Vitrininde çiçekler, kapısının önünde saksı olan, çatısı karlı bir çiçekçi.'),
        _b('kayakci-aslan', 'Kayakçı aslan', 'Aslanı boya. Yamaçtan kayıyor!', 'Beresini takmış, yelesi kabarık, batonlarıyla yamaçtan kayan bir aslan.'),
        _b('kizakli-fil', 'Kızaklı fil', 'Fili boya. Kızağa binmiş!', 'Atkısını takmış, kocaman kulaklı, kızakta oturan bir fil.'),
        _b('patenci-panda', 'Patenci panda', 'Pandayı boya. Buzda kayıyor!', 'Kollarını açmış, donmuş gölde paten kayan tombul bir panda.'),
        _b('kardan-yilan', 'Kardan yılan', 'Kardan yılanı boya. Şapka takmış!', 'Kar toplarından yapılmış, şapkalı, havuç dilli uzun bir kardan yılan.'),
        _b('kizakli-kunduz', 'Kızaklı kunduz', 'Kunduzu boya. Kızakla kayıyor!', 'Atkılı, yassı kuyruklu, iri dişli, kızakta oturan bir kunduz.'),
    ],
    'tasit-boyama': [
        _b('transpalet', 'Transpalet', 'Transpaleti boya. Koli taşıyor!', 'Çatallarıyla kolili bir paleti kaldıran, uzun saplı bir el transpaleti.'),
        _b('teleskopik-yukleyici', 'Teleskopik yükleyici', 'Yükleyiciyi boya. Kolu uzuyor!', 'Uzayan koluyla yükseğe palet kaldıran, iri tekerlekli bir teleskopik yükleyici.'),
        _b('tuz-serpme-araci', 'Tuz serpme aracı', 'Aracı boya. Yola tuz serpiyor!', 'Haznesindeki tuzu arkadaki döner diskle karlı yola serpen, tepe lambalı bir kamyon.'),
        _b('yuk-helikopteri', 'Yük helikopteri', 'Helikopteri boya. Kasa taşıyor!', 'Halatlarla büyük bir yük kasasını taşıyan, uzun pervaneli bir helikopter.'),
        _b('sepetli-bisiklet', 'Sepetli bisiklet', 'Bisikleti boya. Sepette çiçekler var!', 'Önündeki örgü sepette çiçekler taşıyan bir bisiklet.'),
        _b('uzaktan-kumandali-araba', 'Uzaktan kumandalı araba', 'Arabayı boya. Kumandayla gidiyor!', 'Antenli kumandayla sürülen, iri tekerlekli oyuncak bir araba.'),
        _b('mars-helikopteri', 'Mars helikopteri', 'Helikopteri boya. Mars’ta uçuyor!', 'Kızıl toprağın üstünde, iki pervanesi ve dört ince bacağı olan küçük bir Mars helikopteri.'),
        _b('mini-yukleyici', 'Mini yükleyici', 'Yükleyiciyi boya. Kovası toprak taşıyor!', 'Kafesli kabinli, önünde kovası olan, dört tekerlekli küçük bir yükleyici.'),
        _b('yol-freze-makinesi', 'Yol freze makinesi', 'Makineyi boya. Eski asfaltı kazıyor!', 'Paletleriyle ilerleyip eski asfaltı kazıyan, bantla kamyona aktaran bir yol freze makinesi.'),
        _b('karpuz-kamyonu', 'Karpuz kamyonu', 'Kamyonu boya. Kasası karpuz dolu!', 'Kasasında üst üste çizgili karpuzlar taşıyan bir kamyon.'),
    ],
    'meyve-sebze-boyama': [
        _b('tarhun', 'Tarhun', 'Tarhunu boya. Yaprakları ince uzun!', 'Saksıda büyüyen, ince uzun yapraklı, güzel kokulu bir tarhun.'),
        _b('sarimsak-orgusu', 'Sarımsak örgüsü', 'Sarımsakları boya. Örülüp asılmış!', 'Saplarından örülüp rafa asılmış altı baş sarımsak.'),
        _b('meyveli-smoothie', 'Meyveli smoothie', 'Smoothieyi boya. İki pipeti var!', 'Kenarında portakal dilimleri, üstünde kiraz ve iki pipet olan bir bardak meyveli smoothie.'),
        _b('kuru-domates-dizisi', 'Kuru domates dizisi', 'Domatesleri boya. İpe dizilmiş!', 'Güneşte kurusun diye üç ipe dizilip asılmış domatesler.'),
        _b('fasulye-filizi', 'Fasulye filizi', 'Fasulye filizlerini boya. Kavanozda büyüyor!', 'Kavanozun dibindeki fasulyelerden uzayan dört filiz ve yanında bir kâse su.'),
        _b('turunc', 'Turunç', 'Turuncu boya. Yaprakları ve çiçekleri var!', 'Saplı, iki yapraklı kocaman bir turunç ve yanında turunç çiçekleri.'),
        _b('seftali-agaci', 'Şeftali ağacı', 'Şeftali ağacını boya. Meyveleri olgun!', 'Dallarında olgun şeftaliler olan, dibine bir şeftali düşmüş bir ağaç.'),
        _b('visne-agaci', 'Vişne ağacı', 'Vişne ağacını boya. Vişneler çift çift!', 'Dallarında çift çift vişneler olan bir ağaç ve dibinde vişne sepeti.'),
        _b('pirinc-tarlasi', 'Pirinç tarlası', 'Pirinç tarlasını boya. Basamak basamak!', 'Güneşin altında, basamak basamak teraslarda sıra sıra pirinç fideleri.'),
        _b('meyve-piramidi', 'Meyve piramidi', 'Meyveleri boya. Piramit gibi dizilmiş!', 'Pazar tezgâhında piramit gibi üst üste dizilmiş yuvarlak meyveler ve fiyat kartları.'),
    ],
    'dinozor-boyama': [
        _b('kitap-rafi-duzenleyen-dinozor', 'Kitap rafı düzenleyen dinozor', 'Dinozoru boya. Kitapları rafa diziyor!', 'Elindeki kitabı rafa yerleştiren, kitapları düzenleyen bir dinozor.'),
        _b('kaplumbaga-besleyen-dinozor', 'Kaplumbağa besleyen dinozor', 'Dinozoru boya. Kaplumbağaya marul veriyor!', 'Çimende kaplumbağaya marul yaprağı veren bir dinozor.'),
        _b('bilye-oynayan-dinozor', 'Bilye oynayan dinozor', 'Dinozoru boya. Bilyeleri fırlatıyor!', 'Yerdeki çemberin içindeki bilyelere bilye fırlatan bir dinozor.'),
        _b('saat-kuran-dinozor', 'Saat kuran dinozor', 'Dinozoru boya. Çalar saati kuruyor!', 'Komodinin üstündeki zilli çalar saati kuran bir dinozor.'),
        _b('patates-soyan-dinozor', 'Patates soyan dinozor', 'Dinozoru boya. Patates soyuyor!', 'Masadaki kâsenin yanında patates soyan bir dinozor.'),
        _b('kalem-acan-dinozor', 'Kalem açan dinozor', 'Dinozoru boya. Kalemini açıyor!', 'Kalemtıraşla kalemini açan, masasında kalem kutusu olan bir dinozor.'),
        _b('hamur-acan-dinozor', 'Hamur açan dinozor', 'Dinozoru boya. Oklavayla hamur açıyor!', 'Tezgâhta oklavayla hamur açan, yanında un kabı olan bir dinozor.'),
        _b('fener-tutan-dinozor', 'Fener tutan dinozor', 'Dinozoru boya. Fenerle yolu aydınlatıyor!', 'Gece tepede elindeki fenerle yolu aydınlatan bir dinozor.'),
        _b('meyve-yikayan-dinozor', 'Meyve yıkayan dinozor', 'Dinozoru boya. Meyveleri yıkıyor!', 'Lavabonun başında musluğun altında meyve yıkayan bir dinozor.'),
        _b('kapi-zili-calan-dinozor', 'Kapı zili çalan dinozor', 'Dinozoru boya. Kapı zilini çalıyor!', 'Çelenkli kapının önünde, paspasın yanında zili çalan bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('yaban-sumbulu', 'Yaban sümbülü', 'Yaban sümbülünü boya. Çiçekleri yıldız gibi!', 'Uzun sapında yıldız gibi küçük çiçekler açmış, iki yanında kelebekler olan bir yaban sümbülü.'),
        _b('ipek-cicegi', 'İpek çiçeği', 'İpek çiçeklerini boya. Yaprakları etli!', 'Saksıda büyüyen, etli küçük yaprakları ve açık renkli çiçekleri olan bir ipek çiçeği.'),
        _b('mavi-yasemin', 'Mavi yasemin', 'Mavi yasemini boya. Çalı çiçek dolu!', 'Kümeler hâlinde açmış çiçekleriyle kocaman bir mavi yasemin çalısı ve bir kelebek.'),
        _b('allamanda', 'Allamanda', 'Allamandayı boya. Çiçekleri boru gibi!', 'Dallarında boru biçiminde üç büyük çiçek ve tomurcuklar olan bir allamanda.'),
        _b('waratah', 'Waratah', 'Waratahı boya. Çiçeği koni gibi!', 'Koni biçimli, küçük çiçekçiklerle dolu büyük bir waratah çiçeği ve yaprakları.'),
        _b('cicekli-kopek', 'Çiçekli köpek', 'Köpeği boya. Tasması çiçekli!', 'Çimende duran, sarkık kulaklı, çiçekli tasması ve başında çiçek olan bir köpek.'),
        _b('cicekli-maymun', 'Çiçekli maymun', 'Maymunu boya. Başında çiçek tacı var!', 'Başında çiçek tacı olan, gülümseyen bir maymun.'),
        _b('cicekli-kaplan', 'Çiçekli kaplan', 'Kaplanı boya. Kulaklarında çiçek var!', 'Kulaklarına çiçek takmış, çizgili yüzlü bir kaplan.'),
        _b('cicekli-denizalti', 'Çiçekli denizaltı', 'Denizaltıyı boya. Lombozları çiçekli!', 'Deniz dibinde yüzen, lombozlarında ve gövdesinde çiçekler olan bir denizaltı.'),
        _b('cicekli-fok', 'Çiçekli fok', 'Foku boya. Başında çiçek tacı var!', 'Kayada yatan, başında çiçek tacı olan ve topla oynayan bir fok.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 286) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 289 else 2 if i < 293 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 289 else 1 if i < 293 else 2])
        for i in range(286, 296)
    ],
    'noktalari-birlestir': [
        _n('uskumru', 'Uskumru', 12, 'ye', [1], _tum('uskumru', [1]), 'bir uskumru.'),
        _n('marmoset', 'Marmoset', 12, 'ye', [2], _tum('marmoset', [2]), 'bir marmoset.'),
        _n('alakarga', 'Alakarga', 14, 'e', [2], _tum('alakarga', [2]), 'bir alakarga.'),
        _n('zipzip-baligi', 'Zıpzıp balığı', 14, 'e', [2], _tum('zipzip-baligi', [2]), 'bir zıpzıp balığı.'),
        _n('kardan-yilan', 'Kardan yılan', 16, 'ya', [2], _tum('kardan-yilan', [2]), 'bir kardan yılan.'),
        _n('turunc', 'Turunç', 16, 'ya', [1], _tum('turunc', [1]), 'bir turunç.'),
        _n('yuk-helikopteri', 'Yük helikopteri', 18, 'e', [2], _tum('yuk-helikopteri', [2]), 'bir yük helikopteri.'),
        _n('cicekli-denizalti', 'Çiçekli denizaltı', 18, 'e', [1], _tum('cicekli-denizalti', [1]), 'bir çiçekli denizaltı.'),
        _n('karpuz-kamyonu', 'Karpuz kamyonu', 20, 'ye', [2], _tum('karpuz-kamyonu', [2]), 'bir karpuz kamyonu.'),
        _n('cicekli-fok', 'Çiçekli fok', 20, 'ye', [2], _tum('cicekli-fok', [2]), 'bir çiçekli fok.'),
    ],
    'sayilarla-boyama': [
        _s('karli-oyuncakci', 'Karlı oyuncakçı', [None, 5, 2, None, 3, 6, 1, 8, 4, None], 'karlı oyuncakçı.'),
        _s('kayakci-aslan', 'Kayakçı aslan', [None, None, 7, 6, 6, None, None, None, 1, None], 'kayakçı aslan.'),
        _s('tuz-serpme-araci', 'Tuz serpme aracı', [None, None, 6, None, None, 1, 3, None, None], 'tuz serpme aracı.'),
        _s('uzaktan-kumandali-araba', 'Uzaktan kumandalı araba', [None, 1, 3, None, None, 5, None, None], 'uzaktan kumandalı araba.'),
        _s('teleskopik-yukleyici', 'Teleskopik yükleyici', [None, 6, 3, 7, 7, 8, None], 'teleskopik yükleyici.'),
        _s('mini-yukleyici', 'Mini yükleyici', [None, 6, 8, None, 6, 8, None, None], 'mini yükleyici.'),
        _s('karpuz-kamyonu', 'Karpuz kamyonu', [None, None, 5, 2, None, 1, 3, None], 'karpuz kamyonu.'),
        _s('visne-agaci', 'Vişne ağacı', [None, 8, 2, None, None, 4], 'vişne ağacı.'),
        _s('karli-berber', 'Karlı berber', [None, 5, 2, 1, 3, None, 8, None, None, None], 'karlı berber.'),
        _s('kizakli-kunduz', 'Kızaklı kunduz', [None, 1, None, 8, 8, None, None, None, None], 'kızaklı kunduz.'),
    ],
    'labirent': [
        _l('findik-faresi-findiga', 'Fındık faresi fındığa', 'Fındık faresini fındığa götür.', 'findik-faresi', 'findik', 7, 8, 311, 'Kolay'),
        _l('alakarga-kus-yuvasina', 'Alakarga kuş yuvasına', 'Alakargayı kuş yuvasına götür.', 'alakarga', 'kus-yuvasi', 7, 8, 312, 'Kolay'),
        _l('uskumru-deniz-yildizina', 'Uskumru deniz yıldızına', 'Uskumruyu deniz yıldızına götür.', 'uskumru', 'deniz-yildizi', 9, 10, 313, 'Kolay'),
        _l('kayakci-aslan-kayak-evine', 'Kayakçı aslan kayak evine', 'Kayakçı aslanı kayak evine götür.', 'kayakci-aslan', 'kayak-evi', 9, 10, 314, 'Orta'),
        _l('kizakli-fil-igloya', 'Kızaklı fil igloya', 'Kızaklı fili igloya götür.', 'kizakli-fil', 'iglo', 11, 12, 315, 'Orta'),
        _l('karpuz-kamyonu-pazar-tezgahina', 'Karpuz kamyonu pazar tezgâhına', 'Karpuz kamyonunu pazar tezgâhına götür.', 'karpuz-kamyonu', 'pazar-tezgahi', 11, 12, 316, 'Orta'),
        _l('mars-helikopteri-rokete', 'Mars helikopteri rokete', 'Mars helikopterini rokete götür.', 'mars-helikopteri', 'roket', 13, 14, 317, 'Zor'),
        _l('hamur-acan-dinozor-pastaya', 'Hamur açan dinozor pastaya', 'Hamur açan dinozoru dinozor pastasına götür.', 'hamur-acan-dinozor', 'dinozor-pastasi', 14, 15, 318, 'Zor'),
        _l('sepetli-bisiklet-cicek-bahcesine', 'Sepetli bisiklet çiçek bahçesine', 'Sepetli bisikleti çiçek bahçesine götür.', 'sepetli-bisiklet', 'cicek-bahcesi', 16, 17, 319, 'En zor'),
        _l('cicekli-kopek-kulubesine', 'Çiçekli köpek kulübesine', 'Çiçekli köpeği köpek kulübesine götür.', 'cicekli-kopek', 'kopek-kulubesi', 18, 19, 320, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('guve', 'Güve', 'Güvenin', 'Kanatlar, benekler ve antenler.'),
            ('findik-faresi', 'Fındık faresi', 'Fındık faresinin', 'Kulaklar, gözler ve fındık.'),
            ('karli-otel', 'Karlı otel', 'Otelin', 'Pencereler, saçak ve kapı.'),
            ('karli-sinema', 'Karlı sinema', 'Sinemanın', 'Tabela, afişler ve kapı.'),
            ('meyveli-smoothie', 'Meyveli smoothie', 'Smoothienin', 'Bardak, pipetler ve portakal dilimleri.'),
            ('meyve-piramidi', 'Meyve piramidi', 'Meyve piramidinin', 'Meyveler ve fiyat kartları.'),
            ('waratah', 'Waratah', 'Waratahın', 'Koni çiçek, taç yaprakları ve yapraklar.'),
            ('yaban-sumbulu', 'Yaban sümbülü', 'Yaban sümbülünün', 'Yıldız çiçekler, yapraklar ve kelebekler.'),
            ('cicekli-maymun', 'Çiçekli maymun', 'Maymunun', 'Kulaklar, gözler ve çiçek tacı.'),
            ('cicekli-kaplan', 'Çiçekli kaplan', 'Kaplanın', 'Kulaklar, çizgiler ve bıyıklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('atmaca', 'Atmaca', 'atmaca'), ('gerbil', 'Gerbil', 'gerbil'),
            ('sariasma', 'Sarıasma', 'sarıasma'), ('kizakli-fil', 'Kızaklı fil', 'kızaklı fil'),
            ('patenci-panda', 'Patenci panda', 'patenci panda'), ('sepetli-bisiklet', 'Sepetli bisiklet', 'sepetli bisiklet'),
            ('mini-yukleyici', 'Mini yükleyici', 'mini yükleyici'), ('seftali-agaci', 'Şeftali ağacı', 'şeftali ağacı'),
            ('allamanda', 'Allamanda', 'allamanda'), ('cicekli-kopek', 'Çiçekli köpek', 'çiçekli köpek'),
        ]
    ],
}
