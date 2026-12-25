"""Tıklama getiren aramalar için genişletme (25 Aralık 2026).

Search Console'da tıklama getiren Ressamım aramaları (ceviz, elma, zürafa, ayva, zeytin, ceylan, dut, çilek,
kertenkele, kanguru, tavşan boyama) için:
  - ceviz: üç yeni biçim (sayılarla boyama, adım adım çizim, labirent) ve iki yeni ceviz çizimi;
  - cevize benzeyen bütün kuruyemişler ve kuru meyveler (yeni boyama sayfaları, adım adım çizim, sayılarla boyama);
  - tıklanan öbür kelimeler için eksik biçimler ve benzer yeni çizimler.
Var olan sayfaların başlığı ve açıklaması değişmez; yalnız yeni sayfalar eklenir.
Öğe biçimi etkinlik.py TURLER ile aynı: (slug, ad, kâğıttaki yönerge, (işlev, argüman), kısa açıklama).
"""
import etkinlik_cizim_kuruyemis  # noqa: F401  (yeni çizimleri CIZIMLER'e ekler)
from etkinlik_cizim import CIZIMLER

TARIH = '2026-12-25'
_EK = {10: 'a', 12: 'ye', 14: 'e', 16: 'ya', 18: 'e', 20: 'ye', 22: 'ye', 24: 'e'}


def _b(slug, ad, yonerge, aciklama, cizim=None):
    return (slug, ad, yonerge, ('boyama', cizim or slug), aciklama)


def _n(slug, ad, n, dis, ic, ac):
    return (slug, ad, f'1’den {n}’{_EK[n]} kadar noktaları birleştir.', ('noktalar_oto', (slug, n, dis, ic)),
            f'{n} nokta: {ac}')


def _s(slug, ad, renkler, ac):
    k = len({x for x in renkler if x})
    return (slug, ad, 'Her sayıyı kendi rengine boya.', ('sayili_oto', (slug, renkler)), f'{k} renk: {ac}')


def _a(slug, ad, ac):
    return (slug, ad, 'Kutuları sırayla izle. Sonra sen çiz.', ('adim_adim', slug),
            f"{min(len(CIZIMLER[slug]['adimlar']), 6)} adımda {ac}.")


def _l(slug, ad, yon, bas, son, s, t, tohum, sev):
    return (slug, ad, yon, ('labirent', (bas, son, s, t, tohum)), f'{sev}: {s}×{t} kare.')


PARTI = {
    'meyve-sebze-boyama': [
        _b('kirik-ceviz', 'Kırık ceviz', 'Cevizi boya. İçi göründü!', 'İki yarısı açılmış, içi görünen bir ceviz ve bütün bir ceviz.'),
        _b('ceviz-sepeti', 'Ceviz sepeti', 'Sepetteki cevizleri boya.', 'Örgü sepette tepeleme cevizler.'),
        _b('pekan-cevizi', 'Pekan cevizi', 'Pekan cevizlerini boya. Uzun ve çizgili!', 'İki uzun pekan cevizi ve kıvrımlı içi.'),
        _b('makadamya', 'Makadamya', 'Makadamyaları boya. Yuvarlacık!', 'Yeşil kabuğunda ve kırık kabuğunda yuvarlak makadamyalar.'),
        _b('brezilya-cevizi', 'Brezilya cevizi', 'Brezilya cevizlerini boya. Üçgen gibi!', 'Sırtlı Brezilya cevizleri ve içi bölmeli kozası.'),
        _b('cam-fistigi', 'Çam fıstığı', 'Kozalağı ve fıstıkları boya.', 'Pullu bir çam kozalağı ve dökülen çam fıstıkları.'),
        _b('mese-palamudu', 'Meşe palamudu', 'Palamutları boya. Şapkaları var!', 'Meşe yaprağı, dalda ve yerde şapkalı palamutlar.'),
        _b('ay-cekirdegi', 'Ay çekirdeği', 'Çekirdekleri boya. Çizgili!', 'Kasede ve masada çizgili ay çekirdekleri.'),
        _b('kabak-cekirdegi', 'Kabak çekirdeği', 'Kabağı ve çekirdekleri boya.', 'Bal kabağı dilimi ve dökülen kabak çekirdekleri.'),
        _b('leblebi', 'Leblebi', 'Leblebileri boya. Tane tane!', 'Bir kase leblebi ve küçük bir çanak.'),
        _b('kuru-kayisi', 'Kuru kayısı', 'Kuru kayısıları boya.', 'Tabakta ve ipe dizili kuru kayısılar.'),
        _b('kuru-incir', 'Kuru incir', 'Kuru incirleri boya. İpe dizilmiş!', 'İpe dizili kuru incirler ve bir tabak incir.'),
        _b('kuru-uzum', 'Kuru üzüm', 'Kutuyu ve kuru üzümleri boya.', 'Etiketli bir kutu ve dökülen kuru üzümler.'),
        _b('kuruyemis-tabagi', 'Kuruyemiş tabağı', 'Her bölmeyi başka renge boya.', 'Ceviz, leblebi, ay çekirdeği, kayısı ve bademli bölmeli tabak.'),
        _b('elma-dilimleri', 'Elma dilimleri', 'Elmayı ve dilimleri boya.', 'Ortadan kesilmiş, çekirdekleri görünen bir elma ve dilimleri.'),
        _b('ayva-dali', 'Ayva dalı', 'Ayvaları boya. Tüylü ve sarı!', 'Yapraklı bir daldan sarkan iki iri ayva.'),
        _b('zeytin-kasesi', 'Zeytin kasesi', 'Zeytinleri boya. Yeşil mi siyah mı?', 'Bir kase zeytin ve yapraklı bir zeytin dalı.'),
        _b('dut-kasesi', 'Dut kasesi', 'Dutları boya. Tane tane!', 'Bir kase dut, bir dut yaprağı ve masada dutlar.'),
        _b('yaban-cilegi', 'Yaban çileği', 'Yaban çileklerini boya. Minicik!', 'Üçlü yaprakları, çiçeği ve küçük meyveleriyle yaban çileği.'),
    ],
    'hayvan-boyama': [
        _b('zurafa-yavrusu', 'Zürafa yavrusu', 'Zürafa yavrusunu boya. Benekleri var!', 'Kocaman gözlü, benekli bir zürafa yavrusu.'),
        _b('ceylan-yavrusu', 'Ceylan yavrusu', 'Ceylan yavrusunu boya. Çimende dinleniyor!', 'Çimende yatan, benekli bir ceylan yavrusu.'),
        _b('kanguru-yavrusu', 'Kanguru yavrusu', 'Kanguruları boya. Yavru kesede!', 'Annesinin kesesinden başını çıkaran bir kanguru yavrusu.'),
    ],
    'noktalari-birlestir': [
        _n('elma', 'Elma', 14, [0], [1, 2, 3], 'kırmızı bir elma.'),
        _n('dut', 'Dut', 12, [1], [0, 2], 'iri bir dut.'),
        _n('cilek', 'Çilek', 14, [0], [1, 2], 'tatlı bir çilek.'),
        _n('tavsan', 'Tavşan', 18, [0, 2, 3], [1, 4, 5], 'uzun kulaklı bir tavşan.'),
        _n('kertenkele', 'Kertenkele', 18, [0, 1, 2, 3, 4], [5], 'güneşlenen bir kertenkele.'),
    ],
    'sayilarla-boyama': [
        _s('ceviz', 'Ceviz', [7, None, 5, None], 'bir ceviz.'),
        _s('elma', 'Elma', [1, None, 4, None], 'bir elma.'),
        _s('ayva', 'Ayva', [2, 4, None, None], 'bir ayva.'),
        _s('dut', 'Dut', [4, 6, None], 'bir dut.'),
        _s('cilek', 'Çilek', [1, 4, None], 'bir çilek.'),
        _s('kanguru', 'Kanguru', [7, 7, 5, None, 8, 5, None], 'bir kanguru.'),
        _s('tavsan', 'Tavşan', [8, None, 3, 3, None, 2], 'bir tavşan.'),
        _s('ceylan', 'Ceylan', [None, None, 5, 5, 7, None, None], 'bir ceylan.'),
        _s('kertenkele', 'Kertenkele', [4, None, None, 2, 4, None], 'bir kertenkele.'),
        _s('findik', 'Fındık', [4, 7, None, 7], 'fındıklar.'),
        _s('kestane', 'Kestane', [4, 2, 7, 7, 7], 'kestaneler.'),
        _s('kuruyemis-tabagi', 'Kuruyemiş tabağı', [None, 3, None, 7, 2, None, 5, 7], 'bir kuruyemiş tabağı.'),
        _s('ceviz-sepeti', 'Ceviz sepeti', [None, None, 7, 2, None, 7], 'bir ceviz sepeti.'),
        _s('zeytin-kasesi', 'Zeytin kasesi', [None, 3, 4, None, None, 4], 'bir zeytin kasesi.'),
    ],
    'adim-adim-cizim': [
        _a('ceviz', 'Ceviz', 'ceviz'),
        _a('kirik-ceviz', 'Kırık ceviz', 'kırık ceviz'),
        _a('elma', 'Elma', 'elma'),
        _a('zurafa', 'Zürafa', 'zürafa'),
        _a('ayva', 'Ayva', 'ayva'),
        _a('zeytin', 'Zeytin', 'zeytin dalı'),
        _a('dut-kasesi', 'Dut kasesi', 'dut kasesi'),
        _a('cilek', 'Çilek', 'çilek'),
        _a('kanguru', 'Kanguru', 'kanguru'),
        _a('tavsan', 'Tavşan', 'tavşan'),
        _a('findik', 'Fındık', 'fındık'),
        _a('badem', 'Badem', 'badem'),
        _a('antep-fistigi', 'Antep fıstığı', 'Antep fıstığı'),
        _a('kestane', 'Kestane', 'kestane'),
        _a('yer-fistigi', 'Yer fıstığı', 'yer fıstığı'),
        _a('hindistan-cevizi', 'Hindistan cevizi', 'Hindistan cevizi'),
        _a('mese-palamudu', 'Meşe palamudu', 'meşe palamudu'),
        _a('makadamya', 'Makadamya', 'makadamya'),
        _a('cam-fistigi', 'Çam fıstığı', 'çam fıstığı'),
        _a('zurafa-yavrusu', 'Zürafa yavrusu', 'zürafa yavrusu'),
        _a('kanguru-yavrusu', 'Kanguru yavrusu', 'kanguru yavrusu'),
    ],
    'labirent': [
        _l('sincap-cevize', 'Sincap cevize', 'Sincabı cevize götür.', 'sincap', 'ceviz', 8, 9, 301, 'Kolay'),
        _l('sincap-ceviz-agacina', 'Sincap ceviz ağacına', 'Sincabı ceviz ağacına götür.', 'sincap', 'ceviz-agaci', 12, 13, 302, 'Orta'),
        _l('zurafa-yavrusu-zurafaya', 'Zürafa yavrusu annesine', 'Zürafa yavrusunu annesine götür.', 'zurafa-yavrusu', 'zurafa', 10, 11, 303, 'Kolay'),
        _l('kanguru-yavrusu-kanguruya', 'Kanguru yavrusu annesine', 'Kanguru yavrusunu annesine götür.', 'kanguru-yavrusu', 'kanguru', 12, 13, 304, 'Orta'),
        _l('ceylan-yavrusu-ceylana', 'Ceylan yavrusu annesine', 'Ceylan yavrusunu annesine götür.', 'ceylan-yavrusu', 'ceylan', 14, 15, 305, 'Zor'),
        _l('kirpi-ayvaya', 'Kirpi ayvaya', 'Kirpiyi ayvaya götür.', 'kirpi', 'ayva', 9, 10, 306, 'Kolay'),
        _l('tavsan-cilege', 'Tavşan çileğe', 'Tavşanı çileğe götür.', 'tavsan', 'cilek', 10, 11, 307, 'Kolay'),
        _l('kus-zeytin-agacina', 'Kuş zeytin ağacına', 'Kuşu zeytin ağacına götür.', 'kus', 'zeytin-agaci', 13, 14, 308, 'Zor'),
    ],
    'simetri-tamamlama': [
        ('tavsan', 'Tavşan', 'Tavşanın öbür yarısını çiz.', ('simetri', 'tavsan'), 'Kulaklar, yüz ve patiler.'),
    ],
}
