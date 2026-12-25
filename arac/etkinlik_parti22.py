"""Günlük parti 22 (25 Aralık 2026): her türe 10 yeni etkinlik.

Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim22  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-25'
MANDALA_TOHUM = {206: 2206, 212: 2212}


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
        _b('serval', 'Serval', 'Servalı boya. Kulakları kocaman!', 'Uzun bacaklı, kocaman kulaklı bir serval.'),
        _b('mara', 'Mara', 'Marayı boya. Bacakları uzun!', 'Tavşan kulaklı, uzun bacaklı bir Patagonya marası.'),
        _b('dag-sicani', 'Dağ sıçanı', 'Dağ sıçanını boya. Yuvasının önünde!', 'Yuvasının önünde duran tombul bir dağ sıçanı.'),
        _b('impala', 'İmpala', 'İmpalayı boya. Boynuzları kıvrık!', 'Lir biçimli boynuzları olan zarif bir impala.'),
        _b('quokka', 'Kuokka', 'Kuokkayı boya. Gülümsüyor!', 'Ayakta duran, gülümseyen tombul bir kuokka.'),
        _b('nandu', 'Nandu', 'Nanduyu boya. Bacakları güçlü!', 'Uzun boyunlu, tüylü gövdeli bir nandu kuşu.'),
        _b('karabatak', 'Karabatak', 'Karabatağı boya. Kanatlarını kurutuyor!', 'Kayada kanatlarını açıp kurutan bir karabatak.'),
        _b('deniz-ejderi', 'Deniz ejderi', 'Deniz ejderini boya. Yaprak gibi süslü!', 'Yaprak gibi uzantıları olan, yosunlar arasında bir deniz ejderi.'),
        _b('oselo', 'Oselo', 'Oseloyu boya. Benekleri halka halka!', 'Halka benekli, uzun kuyruklu bir oselo.'),
        _b('kinkaju', 'Kinkaju', 'Kinkajuyu boya. Kuyruğu dala dolanmış!', 'Kuyruğunu dala dolamış, iri gözlü bir kinkaju.'),
    ],
    'kis-boyama': [
        _b('kardan-zebra', 'Kardan zebra', 'Kardan zebrayı boya. Çizgileri var!', 'Yeleli, çizgili, dal kollu bir kardan zebra.'),
        _b('kardan-tukan', 'Kardan tukan', 'Kardan tukanı boya. Gagası kocaman!', 'Bereli, kocaman gagalı bir kardan tukan.'),
        _b('kardan-kunduz', 'Kardan kunduz', 'Kardan kunduzu boya. Kuyruğu yassı!', 'Dişleri görünen, yassı kuyruklu bir kardan kunduz.'),
        _b('kizakli-kirpi', 'Kızaklı kirpi', 'Kirpiyi boya. Kızakla kayıyor!', 'Dikenli sırtıyla kızakta kayan bir kirpi.'),
        _b('kayakci-zurafa', 'Kayakçı zürafa', 'Zürafayı boya. Kayak yapıyor!', 'Atkılı, batonlarıyla kayak yapan bir zürafa.'),
        _b('patenci-fok', 'Patenci fok', 'Foku boya. Buzda kayıyor!', 'Atkılı, buz pateni yapan bir fok.'),
        _b('karli-ruzgar-turbini', 'Karlı rüzgâr türbini', 'Türbini boya. Kar yağıyor!', 'Karlı tepede dönen bir rüzgâr türbini.'),
        _b('karli-atlikarinca', 'Karlı atlıkarınca', 'Atlıkarıncayı boya. Çatısı karlı!', 'Çatısı karlı, atlı bir atlıkarınca.'),
        _b('kardan-deve', 'Kardan deve', 'Kardan deveyi boya. İki hörgüçlü!', 'İki hörgüçlü, bereli bir kardan deve.'),
        _b('kar-kureyen-ayi', 'Kar küreyen ayı', 'Ayıyı boya. Karı küreliyor!', 'Atkılı, kürekle kar temizleyen bir ayı.'),
    ],
    'tasit-boyama': [
        _b('cift-katli-tren', 'Çift katlı tren', 'Treni boya. İki katlı!', 'İki sıra pencereli, çift katlı bir yolcu treni.'),
        _b('vinc-gemisi', 'Vinç gemisi', 'Gemiyi boya. Vinci konteyner taşıyor!', 'Güvertesindeki vinçle konteyner kaldıran bir gemi.'),
        _b('tekne-tasiyan-kamyon', 'Tekne taşıyan kamyon', 'Kamyonu boya. Arkasında tekne var!', 'Römorkunda kamaralı bir tekne taşıyan kamyon.'),
        _b('misir-arabasi', 'Mısır arabası', 'Arabayı boya. Mısırlar sıcacık!', 'Şemsiyeli, camlı vitrininde haşlanmış mısırlar olan bir seyyar araba.'),
        _b('elektrikli-otobus', 'Elektrikli otobüs', 'Otobüsü boya. Bataryası üstte!', 'Tavanında bataryası olan, şimşek işaretli bir otobüs.'),
        _b('tarim-dronu', 'Tarım dronu', 'Dronu boya. Tarlayı suluyor!', 'Dört pervaneli, tarlaya su püskürten bir dron.'),
        _b('nostaljik-tren', 'Nostaljik tren', 'Treni boya. Bacası tütüyor!', 'Bacasından duman çıkan, eski usul bir gezi treni.'),
        _b('denge-bisikleti', 'Denge bisikleti', 'Bisikleti boya. Pedalı yok!', 'Küçük çocukların ayaklarıyla ittiği pedalsız bir bisiklet.'),
        _b('tomruk-kamyonu', 'Tomruk kamyonu', 'Kamyonu boya. Kütükler dizili!', 'Kasasında halka halka kütükler taşıyan bir kamyon.'),
        _b('esya-asansoru', 'Eşya asansörü', 'Asansörü boya. Koliler pencereye çıkıyor!', 'Taşınırken eşyaları pencereye çıkaran asansörlü araç.'),
    ],
    'meyve-sebze-boyama': [
        _b('feijoa', 'Feijoa', 'Feijoayı boya. İçi krem rengi!', 'Bütün ve kesilmiş yarısıyla yeşil bir feijoa.'),
        _b('hunnap', 'Hünnap', 'Hünnapları boya. Dalda sallanıyor!', 'Dalda sallanan hünnaplar ve bir kase.'),
        _b('yildiz-anason', 'Yıldız anason', 'Yıldızı boya. Kollarında tohum var!', 'Kollarında parlak tohumlar olan bir yıldız anason.'),
        _b('kudret-nari', 'Kudret narı', 'Kudret narını boya. Pütür pütür!', 'Sarmaşığından sarkan pütürlü kudret narları.'),
        _b('borulce', 'Börülce', 'Börülceleri boya. Kabukları upuzun!', 'Taneleri görünen uzun börülce kabukları.'),
        _b('yaban-turpu', 'Yaban turpu', 'Yaban turpunu boya. Kökü uzun!', 'Yapraklı uzun kökü, rendesi ve tabağıyla yaban turpu.'),
        _b('edamame', 'Edamame', 'Edamameleri boya. Tanesi üç!', 'Üç taneli edamame kabukları ve bir kase.'),
        _b('mor-havuc', 'Mor havuç', 'Mor havucu boya. İçi halkalı!', 'Uzun bir mor havuç ve kesilmiş halkalı dilimi.'),
        _b('kirmizi-lahana', 'Kırmızı lahana', 'Lahanayı boya. İçi kıvrım kıvrım!', 'Ortadan kesilmiş, içi kıvrımlı bir kırmızı lahana.'),
        _b('demirhindi', 'Demirhindi', 'Demirhindiyi boya. Kabuğu boğum boğum!', 'Boğumlu kabuğu ve açılmış tohumlarıyla demirhindi.'),
    ],
    'dinozor-boyama': [
        _b('curlingci-dinozor', 'Curlingci dinozor', 'Dinozoru boya. Taşı kaydırıyor!', 'Buzda curling taşını süpürgeyle yönlendiren bir dinozor.'),
        _b('kartopu-oynayan-dinozor', 'Kartopu oynayan dinozor', 'Dinozoru boya. Kartopu atıyor!', 'Karda kartopu atıp oynayan bir dinozor.'),
        _b('tirmanma-duvarinda-dinozor', 'Tırmanma duvarında dinozor', 'Dinozoru boya. Duvara tırmanıyor!', 'Kasklı, renkli tutamaklı tırmanma duvarına çıkan bir dinozor.'),
        _b('tefci-dinozor', 'Tefçi dinozor', 'Dinozoru boya. Tef çalıyor!', 'Notalar arasında tef çalan bir dinozor.'),
        _b('salincakta-dinozor', 'Salıncakta dinozor', 'Dinozoru boya. Salıncakta sallanıyor!', 'Parkta salıncakta sallanan bir dinozor.'),
        _b('kaydiraktan-kayan-dinozor', 'Kaydıraktan kayan dinozor', 'Dinozoru boya. Kaydıraktan kayıyor!', 'Merdivenli kaydıraktan kayan bir dinozor.'),
        _b('tahterevalli-dinozor', 'Tahterevallide dinozor', 'Dinozoru boya. Arkadaşıyla oynuyor!', 'Tahterevallide arkadaşıyla oynayan bir dinozor.'),
        _b('atlikarincada-dinozor', 'Atlıkarıncada dinozor', 'Dinozoru boya. Atlıkarıncaya binmiş!', 'Atlıkarıncada ata binmiş bir dinozor.'),
        _b('hamakta-dinozor', 'Hamakta dinozor', 'Dinozoru boya. Hamakta uyuyor!', 'İki ağaç arasındaki hamakta uyuyan bir dinozor.'),
        _b('fidan-diken-dinozor', 'Fidan diken dinozor', 'Dinozoru boya. Fidan dikiyor!', 'Küreğiyle toprağa fidan diken bir dinozor.'),
    ],
    'cicek-boyama': [
        _b('kaplan-cicegi', 'Kaplan çiçeği', 'Çiçeği boya. Ortası benekli!', 'Üç büyük taç yapraklı, ortası benekli bir kaplan çiçeği.'),
        _b('civanpercemi', 'Civanperçemi', 'Çiçekleri boya. Küme küme!', 'Düz tepeli küçük çiçek kümeleri olan civanperçemi.'),
        _b('liatris', 'Liatris', 'Çiçekleri boya. Başak gibi dik!', 'Başak gibi dik duran mor liatris çiçekleri.'),
        _b('yabani-havuc-cicegi', 'Yabani havuç çiçeği', 'Çiçeği boya. Şemsiye gibi!', 'Şemsiye gibi açılmış ince saplı bir yabani havuç çiçeği.'),
        _b('rudbekya', 'Rudbekya', 'Rudbekyaları boya. Göbekleri koyu!', 'Koyu göbekli, sarı yapraklı iki rudbekya.'),
        _b('melek-borusu', 'Melek borusu', 'Çiçekleri boya. Boru gibi açmış!', 'Boru biçimli iri çiçekleri olan bir melek borusu.'),
        _b('cicekli-balina', 'Çiçekli balina', 'Balinayı boya. Fıskiyesinde çiçek var!', 'Su fıskiyesinden çiçekler çıkan bir balina.'),
        _b('hasir-saksi', 'Hasır saksı', 'Saksıyı boya. Çiçekleri rengârenk!', 'Örgülü hasır bir saksıda açmış çiçekler.'),
        _b('cicekli-lama', 'Çiçekli lama', 'Lamayı boya. Çiçek taçlı!', 'Başında çiçek tacı, sırtında çiçekler olan bir lama.'),
        _b('cicekli-ordek', 'Çiçekli ördek', 'Ördeği boya. Nilüferlerin arasında!', 'Başında çiçek olan, nilüferler arasında yüzen bir ördek.'),
    ],
    'mandala-boyama': [
        (f'mandala-{i}', f'Mandala {i}', ['Her halkaya bir renk seç.', 'Aynı şekilleri aynı renge boya.',
                                          'Ortadan başla, dışa doğru boya.'][(i - 206) % 3],
         ('mandala', (MANDALA_TOHUM.get(i, i), 1 if i < 209 else 2 if i < 213 else 3)),
         ['Kolay: büyük ve az parça.', 'Orta: halkalar ve tekrar eden şekiller.', 'Zor: çok ayrıntılı desen.'][
             0 if i < 209 else 1 if i < 213 else 2])
        for i in range(206, 216)
    ],
    'noktalari-birlestir': [
        _n('feijoa', 'Feijoa', 12, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir feijoa.'),
        _n('kirmizi-lahana', 'Kırmızı lahana', 12, 'ye', [1], [0, 2, 3, 4, 5], 'bir kırmızı lahana.'),
        _n('demirhindi', 'Demirhindi', 14, 'e', [1], [0, 2, 3, 4, 5, 6], 'bir demirhindi.'),
        _n('yaban-turpu', 'Yaban turpu', 14, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir yaban turpu.'),
        _n('patenci-fok', 'Patenci fok', 16, 'ya', [1], [0, 2, 3, 4, 5, 6, 7], 'patenci bir fok.'),
        _n('oselo', 'Oselo', 16, 'ya', [3], [0, 1, 2, 4, 5, 6], 'bir oselo.'),
        _n('mara', 'Mara', 18, 'e', [2], [0, 1, 3, 4, 5, 6], 'bir mara.'),
        _n('impala', 'İmpala', 18, 'e', [2], [0, 1, 3, 4, 5, 6, 7], 'bir impala.'),
        _n('kinkaju', 'Kinkaju', 20, 'ye', [2], [0, 1, 3, 4, 5, 6, 7], 'bir kinkaju.'),
        _n('dag-sicani', 'Dağ sıçanı', 22, 'ye', [1], [0, 2, 3, 4, 5, 6], 'bir dağ sıçanı.'),
    ],
    'sayilarla-boyama': [
        _s('cift-katli-tren', 'Çift katlı tren', [None, 1, 2, None, None, None, None, None], 'çift katlı tren.'),
        _s('tekne-tasiyan-kamyon', 'Tekne taşıyan kamyon', [None, 4, None, 1, None, None, None, None], 'tekne taşıyan kamyon.'),
        _s('elektrikli-otobus', 'Elektrikli otobüs', [None, 1, None, 2, None, None, None, None], 'elektrikli otobüs.'),
        _s('esya-asansoru', 'Eşya asansörü', [None, 5, 2, None, None, None, None, None], 'eşya asansörü.'),
        _s('nostaljik-tren', 'Nostaljik tren', [None, 1, 4, None, None, None, None, None], 'nostaljik tren.'),
        _s('vinc-gemisi', 'Vinç gemisi', [5, 1, 3, None, None, None, None, None], 'vinç gemisi.'),
        _s('cicekli-balina', 'Çiçekli balina', [5, 1, None, None, None, None, None, None], 'çiçekli balina.'),
        _s('misir-arabasi', 'Mısır arabası', [None, None, 2, None, None, 1, None, None], 'mısır arabası.'),
        _s('kardan-deve', 'Kardan deve', [None, 6, 2, None, None, None, None, None], 'kardan deve.'),
        _s('cicekli-lama', 'Çiçekli lama', [None, None, 7, 7, None, None, None, None], 'çiçekli lama.'),
    ],
    'labirent': [
        _l('serval-fareye', 'Serval fareye', 'Servalı fareye götür.', 'serval', 'fare', 7, 8, 231, 'Kolay'),
        _l('mara-havuca', 'Mara havuca', 'Marayı havuca götür.', 'mara', 'havuc', 7, 8, 232, 'Kolay'),
        _l('kinkaju-muza', 'Kinkaju muza', 'Kinkajuyu muza götür.', 'kinkaju', 'muz', 9, 10, 233, 'Kolay'),
        _l('kardan-kunduz-kis-kulubesine', 'Kardan kunduz kulübeye', 'Kardan kunduzu kış kulübesine götür.', 'kardan-kunduz', 'kis-kulubesi', 9, 10, 234, 'Orta'),
        _l('kayakci-zurafa-kayak-evine', 'Kayakçı zürafa kayak evine', 'Kayakçı zürafayı kayak evine götür.', 'kayakci-zurafa', 'kayak-evi', 11, 12, 235, 'Orta'),
        _l('patenci-fok-baliga', 'Patenci fok balığa', 'Patenci foku balığa götür.', 'patenci-fok', 'balik', 11, 12, 236, 'Orta'),
        _l('misir-arabasi-misira', 'Mısır arabası mısıra', 'Mısır arabasını mısıra götür.', 'misir-arabasi', 'misir', 13, 14, 237, 'Zor'),
        _l('nostaljik-tren-tren-istasyonuna', 'Nostaljik tren istasyona', 'Nostaljik treni tren istasyonuna götür.', 'nostaljik-tren', 'tren-istasyonu', 14, 15, 238, 'Zor'),
        _l('yagmurda-ziplayan-dinozor-sulama-kabina', 'Zıplayan dinozor sulama kabına', 'Yağmurda zıplayan dinozoru sulama kabına götür.', 'yagmurda-ziplayan-dinozor', 'sulama-kabi', 16, 17, 239, 'En zor'),
        _l('fidan-diken-dinozor-havuca', 'Fidan diken dinozor havuca', 'Fidan diken dinozoru havuca götür.', 'fidan-diken-dinozor', 'havuc', 18, 19, 240, 'En zor'),
    ],
    'simetri-tamamlama': [
        (s, ad, f'{ek} öbür yarısını çiz.', ('simetri', s), ac) for s, ad, ek, ac in [
            ('quokka', 'Kuokka', 'Kuokkanın', 'Kulaklar, kollar ve ayaklar.'),
            ('kardan-tukan', 'Kardan tukan', 'Kardan tukanın', 'Gaga, kanatlar ve atkı.'),
            ('karli-atlikarinca', 'Karlı atlıkarınca', 'Atlıkarıncanın', 'Çatı, direkler ve atlar.'),
            ('karli-ruzgar-turbini', 'Karlı rüzgâr türbini', 'Türbinin', 'Kanatlar, kule ve kar.'),
            ('tarim-dronu', 'Tarım dronu', 'Dronun', 'Pervaneler, kollar ve püskürtücü.'),
            ('yildiz-anason', 'Yıldız anason', 'Yıldız anasonun', 'Kollar, tohumlar ve orta.'),
            ('kirmizi-lahana', 'Kırmızı lahana', 'Lahananın', 'Yapraklar, katmanlar ve damarlar.'),
            ('kaplan-cicegi', 'Kaplan çiçeği', 'Çiçeğin', 'Taç yaprakları, sap ve yapraklar.'),
            ('yabani-havuc-cicegi', 'Yabani havuç çiçeği', 'Çiçeğin', 'Şemsiye sapları, çiçekler ve yapraklar.'),
            ('hasir-saksi', 'Hasır saksı', 'Saksının', 'Örgü, çiçekler ve yapraklar.'),
        ]
    ],
    'adim-adim-cizim': [
        (s, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', s), f"{len(CIZIMLER[s]['adimlar'])} adımda {ac}.")
        for s, ad, ac in [
            ('serval', 'Serval', 'serval'), ('nandu', 'Nandu', 'nandu'),
            ('deniz-ejderi', 'Deniz ejderi', 'deniz ejderi'), ('kayakci-zurafa', 'Kayakçı zürafa', 'kayakçı zürafa'),
            ('kardan-tukan', 'Kardan tukan', 'kardan tukan'), ('tomruk-kamyonu', 'Tomruk kamyonu', 'tomruk kamyonu'),
            ('edamame', 'Edamame', 'edamame'), ('rudbekya', 'Rudbekya', 'rudbekya'),
            ('misir-arabasi', 'Mısır arabası', 'mısır arabası'),
            ('tefci-dinozor', 'Tefçi dinozor', 'tefçi dinozor'),
        ]
    ],
}
