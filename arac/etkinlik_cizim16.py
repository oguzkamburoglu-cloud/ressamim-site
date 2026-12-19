"""Parti 16 (19 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (kopek-kulubesi, akvaryum, buz-cicekleri, kagit-gemi, oto-yikama, ananas-evi,
ceviz-agaci, bromelya, cicekli-teraryum, cicekli-hediye-kutusu) x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna, dalgali
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim15  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim9 import _d
from etkinlik_cizim5 import _dino


def _kar(*xy):
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


def _zemin(y=190):
    return r(0, y, 200, 6, 2)


# ================= Hayvanlar =================

DALMACYALI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    cizgi('M154,104 C170,92 178,80 176,68'),  # 1 kuyruk
    r(66,126,13,60,5) + r(86,130,13,56,5) + r(130,130,13,56,5) + r(150,126,13,60,5),  # 2 bacaklar
    e(110,112,50,26),  # 3 gövde
    e(48,62,10,22,20),  # 4 kulak
    e(56,70,22,24),  # 5 baş
    p('M38,74 C24,76 22,90 34,92 L46,88 Z') + e(26,82,4,3,0,'currentColor') + nokta(58,64,3.5) + r(56,90,30,8,3),  # 6 burun, göz, tasma
    ''.join(c(x, y, 4, 'currentColor') for x, y in [(92,104),(110,118),(130,102),(146,116),(80,122),(122,128),(72,148),(140,156),(64,64)]),  # 7 benekler
], adimlar=[[3], [5, 4], [6], [2], [1, 0], [7]])

ANKARA_KEDISI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M120,176 C160,180 186,150 178,110 C176,96 166,92 162,104 C170,134 156,160 120,160 Z') + cizgi('M166,120 l8,-2 M170,136 l8,0 M164,150 l8,4'),  # 1 kabarık kuyruk
    e(92,148,40,40),  # 2 gövde
    e(76,184,12,6) + e(108,184,12,6),  # 3 ön patiler
    cokgen([(64,74),(60,38),(86,58)]) + cokgen([(122,74),(126,38),(100,58)]),  # 4 kulaklar
    dalgali(93,86,32,14,3),  # 5 tüylü baş
    c(80,84,6) + c(106,84,6) + nokta(80,84,3) + nokta(106,84,3) + p('M89,96 L97,96 L93,101 Z','currentColor') + cizgi('M93,101 Q88,106 84,103 M93,101 Q98,106 102,103 M70,98 L48,96 M116,98 L138,96'),  # 6 iki renkli gözler, yüz
    dalgali(92,126,22,10,3),  # 7 kabarık göğüs
], adimlar=[[5], [4], [6], [2, 7], [3, 1, 0]])

MANDRIL = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    p('M150,150 C176,140 186,120 180,104'),  # 1 kuyruk
    e(118,150,40,32) + r(88,160,16,30,6) + r(138,160,16,30,6),  # 2 gövde, bacaklar
    e(82,170,10,20),  # 3 ön kol
    dalgali(70,84,46,16,4),  # 4 yele
    e(70,90,26,34),  # 5 yüz
    p('M62,76 L62,116 C62,128 78,128 78,116 L78,76 Z') + e(52,100,7,14) + e(88,100,7,14),  # 6 burun ve yanak çizgileri
    nokta(60,70,3.5) + nokta(80,70,3.5) + cizgi('M60,62 L80,62') + e(70,122,6,3,0,'currentColor'),  # 7 gözler, kaş, burun ucu
], adimlar=[[4], [5], [6, 7], [2], [3, 1, 0]])

SAHIN = C([
    p('M30,170 C40,150 90,150 110,160 L110,196 L30,196 Z') + r(60,156,140,12,6),  # 0 kütük, dal
    p('M110,158 L120,182 L104,182 Z') + p('M126,158 L138,182 L120,182 Z'),  # 1 kuyruk tüyleri
    e(112,116,30,44,-10),  # 2 gövde
    p('M120,84 C150,96 156,140 132,170 C130,140 124,116 114,100 Z'),  # 3 kanat
    cizgi('M104,156 L100,168 M114,158 L114,168'),  # 4 pençeler
    c(98,66,22),  # 5 baş
    p('M78,62 C66,62 66,76 74,80 L80,72 Z') + nokta(92,60,3.5) + cizgi('M96,74 C104,84 104,92 98,98'),  # 6 kanca gaga, göz, bıyık çizgisi
    cizgi('M100,124 l-6,6 M112,128 l-6,6 M104,140 l-6,6 M116,142 l-6,6'),  # 7 göğüs benekleri
])

KARACA = C([
    p('M0,186 C60,176 140,176 200,186 L200,196 L0,196 Z'),  # 0 çimen
    e(110,158,52,22),  # 1 yatan gövde
    p('M70,158 C60,170 70,180 90,180 L96,172 Z') + p('M150,166 C164,170 176,170 182,178 L150,180 Z'),  # 2 bacaklar
    e(162,146,6,8,30),  # 3 kuyruk
    p('M74,150 L62,106 L84,100 L96,144 Z'),  # 4 boyun
    e(48,84,10,20,-50) + e(84,76,10,20,50),  # 5 kulaklar
    e(64,98,18,22),  # 6 baş
    e(64,116,8,6,0,'currentColor') + nokta(58,94,3) + nokta(72,94,3) + ''.join(c(x, y, 4) for x, y in [(96,150),(116,144),(136,150),(108,164),(128,166)]),  # 7 yüz, benekler
], adimlar=[[1], [4, 6], [5, 7], [2, 3], [0]])

ISPINOZ = C([
    cizgi('M10,150 C60,140 140,146 190,136') + cizgi('M100,140 C110,120 124,110 140,108'),  # 0 dallar
    ''.join(e(x, y, 10, 5, a) for x, y, a in [(150,104,-20),(130,112,30),(40,140,10)]),  # 1 yapraklar
    p('M118,120 L160,136 L150,144 L112,132 Z'),  # 2 kuyruk
    e(96,112,30,22,10),  # 3 gövde
    p('M90,104 C104,96 124,104 126,120 C112,120 98,116 90,104 Z') + cizgi('M100,110 L116,114 M104,116 L118,118'),  # 4 kanat
    c(70,92,18),  # 5 baş
    p('M54,90 L42,96 L54,100 Z') + nokta(66,88,3),  # 6 gaga, göz
    cizgi('M90,132 L88,144 M102,134 L102,146') + e(64,104,8,6),  # 7 ayaklar, gerdan
])

PANGOLIN = C([
    cizgi('M0,184 L200,184'),  # 0 yer
    p('M150,120 C186,126 196,160 180,178 C176,160 166,146 146,144 Z'),  # 1 kuyruk
    e(104,136,56,40),  # 2 gövde
    ''.join(p(f'M{x - 12},{y} Q{x},{y - 16} {x + 12},{y}') for x, y in [(70,118),(94,108),(118,108),(142,118),(80,140),(104,132),(128,132),(150,142),(92,160),(116,156)]),  # 3 pullar
    e(80,178,12,6) + e(130,178,12,6),  # 4 ayaklar
    p('M52,128 C30,130 14,140 10,148 C24,152 40,150 56,146 Z'),  # 5 uzun burun
    nokta(44,136,3) + e(56,128,5,4),  # 6 göz, kulak
])

COL_TILKISI = C([
    p('M0,180 C40,170 80,176 120,170 C150,166 180,174 200,170 L200,196 L0,196 Z'),  # 0 kum
    p('M134,160 C170,164 188,140 176,118 C172,112 164,116 166,124 C172,140 160,150 134,148 Z'),  # 1 kuyruk
    e(100,150,36,32),  # 2 gövde
    e(84,178,10,6) + e(116,178,10,6),  # 3 patiler
    p('M74,92 L52,24 L96,76 Z') + p('M126,92 L148,24 L104,76 Z'),  # 4 kocaman kulaklar
    p('M70,86 C70,66 130,66 130,86 C130,104 112,120 100,124 C88,120 70,104 70,86 Z'),  # 5 baş
    nokta(88,88,4) + nokta(112,88,4) + e(100,116,5,4,0,'currentColor') + cizgi('M100,120 L100,124'),  # 6 yüz
    c(164,40,14) + p('M20,176 L20,130 C20,120 32,120 32,130 L32,176 Z') + p('M20,150 L10,150 L10,136 L16,136 L16,144 L20,144 Z'),  # 7 güneş, kaktüs
], adimlar=[[5], [4], [6], [2], [1, 3], [0, 7]])

KOPEK_KULUBESI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    r(46,90,108,98,2),  # 1 kulübe
    p('M34,96 L100,40 L166,96 Z'),  # 2 çatı
    p('M74,188 L74,140 C74,116 126,116 126,140 L126,188 Z'),  # 3 kapı
    ayna(e(88,150,6,14)) + e(100,150,16,14),  # 4 kulaklar, köpek başı
    ayna(nokta(94,146,2.5)) + e(100,156,5,3,0,'currentColor') + ayna(e(86,182,8,5)),  # 5 yüz, patiler
    r(80,62,40,14,3),  # 6 isim tabelası
    ayna(e(22,184,14,8) + cizgi('M12,182 L32,186')),  # 7 kemik ve mama kabı
])

AKVARYUM = C([
    r(20,176,160,16,3),  # 0 dolap
    r(24,40,152,136,6),  # 1 cam
    cizgi('M24,58 C50,52 74,64 100,58 C126,52 150,64 176,58'),  # 2 su yüzeyi
    p('M24,176 C40,160 70,166 100,160 C130,166 160,160 176,176 Z'),  # 3 kum
    ayna(p('M40,170 C36,140 48,120 44,100 C54,120 52,140 52,170 Z')),  # 4 yosunlar
    g(70,100, e(0,0,16,10) + p('M16,0 L28,-9 L28,9 Z') + nokta(-7,-2,2)) + g(130,100, e(0,0,16,10) + p('M-16,0 L-28,-9 L-28,9 Z') + nokta(7,-2,2)),  # 5 balıklar
    c(100,130,8) + c(100,112,5) + c(100,98,3),  # 6 kabarcıklar
    ayna(c(80,162,8)),  # 7 taşlar
], adimlar=[[1, 0], [2], [3], [4, 7], [5], [6]])

# ================= Kış =================

DONMUS_GOL = C([
    p('M0,120 C40,110 160,110 200,120 L200,196 L0,196 Z'),  # 0 karlı kıyı
    e(100,156,86,30),  # 1 donmuş göl
    cizgi('M40,150 C70,140 90,164 120,150 M110,170 C130,162 150,170 160,160'),  # 2 paten izleri
    g(80,136, e(0,0,14,9) + c(-12,-8,7) + p('M-19,-8 L-26,-6 L-19,-4 Z') + nokta(-13,-9,1.5)) + g(130,140, e(0,0,14,9) + c(12,-8,7) + p('M19,-8 L26,-6 L19,-4 Z') + nokta(13,-9,1.5)),  # 3 buzda ördekler
    ayna(p('M20,110 L32,70 L44,110 Z') + p('M24,84 L32,56 L40,84 Z') + r(30,110,4,8)),  # 4 çam ağaçları
    _kar((70,40), (130,30), (100,70), (170,60)),  # 5 kar taneleri
])

KARDAN_BALINA = C([
    p('M0,170 C60,160 140,160 200,170 L200,196 L0,196 Z'),  # 0 kar
    p('M20,150 C20,100 70,80 120,86 C160,90 176,120 172,150 Z'),  # 1 kardan balina gövdesi
    p('M172,140 C186,120 196,110 196,96 C186,102 180,96 176,86 C172,100 168,118 166,140 Z'),  # 2 kuyruk
    nokta(54,118,4) + cizgi('M30,136 Q50,146 70,138'),  # 3 göz, ağız
    cizgi('M96,86 C92,70 82,60 74,58 M100,86 C104,70 114,62 122,60'),  # 4 su fıskiyesi
    ''.join(c(x, y, 4) for x, y in [(74,58),(122,60),(86,46),(110,46),(98,40)]),  # 5 kar topçukları
    r(40,140,110,10,5),  # 6 atkı
])

ORGU_OREN_NINE = C([
    r(120,40,72,150,4) + p('M130,190 L130,120 C130,96 182,96 182,120 L182,190 Z') + p('M146,186 C140,170 150,160 156,150 C162,162 172,170 166,186 Z'),  # 0 şömine
    r(14,110,90,70,14) + r(20,180,10,12) + r(88,180,10,12),  # 1 koltuk
    r(36,92,46,60,14),  # 2 gövde
    c(59,70,18) + c(59,48,9),  # 3 baş, topuz
    c(53,70,6) + c(65,70,6) + nokta(53,70,2.5) + nokta(65,70,2.5) + cizgi('M53,80 Q59,84 65,80'),  # 4 gözlük, yüz
    r(40,130,60,16,4) + cizgi('M52,112 L84,140 M90,112 L64,140'),  # 5 örgü ve şişler
    c(104,174,12) + cizgi('M96,170 C110,164 112,180 100,180') + cizgi('M100,146 C110,156 106,166 104,162'),  # 6 yün yumağı
])

PATENCI_TAVSAN = C([
    e(100,180,90,12),  # 0 buz pisti
    rr(64,164,32,6,2,0) + rr(104,164,32,6,2,0),  # 1 paten bıçakları
    r(70,146,22,18,4) + r(108,146,22,18,4),  # 2 patenler
    e(100,118,28,32),  # 3 gövde
    ayna(e(66,110,8,20,40)),  # 4 açık kollar
    e(86,40,8,24,-10) + e(114,40,8,24,10),  # 5 uzun kulaklar
    c(100,74,22),  # 6 baş
    ayna(nokta(92,70,3)) + e(100,80,3,2,0,'currentColor') + cizgi('M96,86 Q100,90 104,86') + r(78,90,44,8,4),  # 7 yüz, atkı
], adimlar=[[3], [6, 5], [7], [4], [2, 1, 0]])

KARDAN_AHTAPOT = C([
    p('M0,174 C60,166 140,166 200,174 L200,196 L0,196 Z'),  # 0 kar
    ''.join(p(f'M{x - 6},130 C{x + d},166 {x + d * 2},176 {x + d * 3},184 C{x + d * 2},188 {x + d},180 {x + 6},132 Z') for x, d in [(56,-16),(78,-8),(100,0),(122,8),(144,16)]),  # 1 kar kolları
    c(100,104,46),  # 2 kar baş
    ayna(nokta(84,98,4)) + p('M94,116 L106,116 L100,124 Z'),  # 3 gözler, havuç burun
    cizgi('M84,130 Q100,140 116,130'),  # 4 gülüş
    p('M60,72 C60,40 140,40 140,72 Z') + r(52,70,96,8,3),  # 5 şapka
    _kar((20,40), (180,30), (24,120)),  # 6 kar taneleri
])

KARDA_KOPEK = C([
    p('M0,160 C60,150 140,150 200,160 L200,196 L0,196 Z'),  # 0 kar
    p('M146,130 C160,110 172,108 174,118 C170,126 160,132 148,140 Z'),  # 1 kuyruk
    e(110,148,44,22),  # 2 gövde (karda)
    p('M66,154 L60,182 L72,182 L78,156 Z') + p('M140,158 L146,182 L158,182 L150,154 Z'),  # 3 bacaklar
    c(62,108,26),  # 4 baş
    e(40,106,8,18,20) + e(84,106,8,18,-20) + nokta(54,104,3) + nokta(70,104,3) + e(62,118,6,4,0,'currentColor'),  # 5 kulaklar, yüz
    p('M52,124 C48,136 56,142 62,136 C68,142 76,136 72,124 Z'),  # 6 dil (kar yakalıyor)
    _kar((40,40), (100,30), (160,50), (120,80)),  # 7 kar taneleri
])

KIZAK_YARISI = C([
    p('M0,90 L200,170 L200,196 L0,196 Z'),  # 0 yokuş
    rr(20,98,70,8,4,22) + rr(100,130,70,8,4,22),  # 1 kızaklar
    c(50,82,10) + r(40,92,22,18,6),  # 2 birinci çocuk
    c(130,114,10) + r(120,124,22,18,6),  # 3 ikinci çocuk
    p('M40,78 C40,64 60,64 60,78 Z') + c(50,62,4) + p('M120,110 C120,96 140,96 140,110 Z') + c(130,94,4),  # 4 bereler
    p('M60,96 L30,90 L32,98 L60,102 Z') + p('M140,128 L110,122 L112,130 L140,134 Z'),  # 5 uçuşan atkılar
    p('M170,40 L170,10 L190,18 L170,26'),  # 6 bitiş bayrağı
])

BUZ_CICEKLERI = C([
    r(20,20,160,170,6),  # 0 pencere çerçevesi
    r(34,34,132,142,3),  # 1 cam
    cizgi('M100,34 L100,176 M34,104 L166,104'),  # 2 kayıtlar
    ayna(cizgi('M40,60 C54,52 60,40 56,36 M40,60 C50,64 62,62 66,56 M48,56 l6,-8 M54,60 l6,-2')),  # 3 üst buz desenleri
    ayna(cizgi('M40,150 C56,140 66,130 70,116 M54,140 l-8,-6 M62,130 l-8,-8 M40,150 C52,154 66,152 76,146')),  # 4 alt buz desenleri
    ayna(''.join(cizgi(f'M{x - 4},{y} l8,0 M{x},{y - 4} l0,8 M{x - 3},{y - 3} l6,6 M{x + 3},{y - 3} l-6,6') for x, y in [(72,80),(80,128)])),  # 5 kar kristalleri
    r(10,186,180,8,3),  # 6 pencere önü
])

KARDAN_ADAM_YAPAN_AYI = C([
    p('M0,174 C60,166 140,166 200,174 L200,196 L0,196 Z'),  # 0 kar
    c(150,150,26) + c(150,106,20),  # 1 kardan adam
    nokta(144,102,2.5) + nokta(156,102,2.5) + p('M150,108 L164,112 L150,114 Z') + nokta(150,140,2) + nokta(150,152,2),  # 2 kardan adam yüzü
    e(70,146,30,32),  # 3 ayı gövdesi
    c(48,94,8) + c(84,94,8),  # 4 kulaklar
    c(66,108,22),  # 5 baş
    nokta(58,104,3) + nokta(74,104,3) + e(66,116,6,4,0,'currentColor'),  # 6 yüz
    e(104,128,14,8,-20) + c(118,120,8),  # 7 uzanan kol, kartopu
])

KAYAKCI_KURBAGA = C([
    p('M0,100 L200,170 L200,196 L0,196 Z'),  # 0 yokuş
    rr(30,134,140,7,3,19),  # 1 kayaklar
    e(100,112,30,26),  # 2 gövde
    ayna(c(84,74,12)),  # 3 göz tümsekleri
    e(100,90,30,18),  # 4 baş
    ayna(c(84,74,6) + nokta(84,74,3)) + cizgi('M86,98 Q100,106 114,98'),  # 5 gözler, gülüş
    cizgi('M74,110 L56,150 M126,110 L146,166'),  # 6 kayak sopaları
    r(72,100,56,8,4) + p('M120,104 L146,96 L144,104 Z'),  # 7 atkı
])

# ================= Taşıtlar =================

AMFIBI_ARAC = C([
    p('M0,160 L90,160 C110,160 120,170 140,170 L200,170 L200,196 L0,196 Z') + cizgi('M120,170 C140,166 160,174 200,166'),  # 0 kara ve su
    p('M20,120 L176,120 L186,146 L10,146 Z'),  # 1 tekne gövde
    r(40,86,90,34,6) + r(52,94,28,18,3) + r(90,94,28,18,3),  # 2 kabin, camlar
    _teker(50,150,14) + _teker(120,150,14),  # 3 tekerler
    p('M186,140 L196,132 L196,148 Z'),  # 4 pervane
    c(20,40,12),  # 5 güneş
    cizgi('M140,86 L140,60') + p('M140,60 L160,66 L140,72 Z'),  # 6 anten bayrak
])

SEPETLI_VINC = C([
    cizgi('M0,184 L200,184'),  # 0 yol
    r(10,136,150,24,4) + r(120,110,40,30,4) + r(128,116,24,14,2),  # 1 kamyon, kabin
    _teker(40,166,14) + _teker(130,166,14),  # 2 tekerler
    rr(40,96,90,10,4,-40) + c(60,130,8),  # 3 kollar
    r(96,40,44,28,3) + cizgi('M96,52 L140,52'),  # 4 sepet
    c(118,30,9) + p('M108,28 C108,16 128,16 128,28 Z'),  # 5 baretli işçi
    r(150,20,10,164,2) + cizgi('M150,40 L120,46'),  # 6 elektrik direği
])

YARDIMCI_TEKERLEKLI_BISIKLET = C([
    cizgi('M0,182 L200,182'),  # 0 yol
    _teker(50,150,30) + _teker(150,150,30),  # 1 tekerler
    _teker(18,172,10) + cizgi('M18,172 L40,150'),  # 2 yardımcı teker
    cizgi('M50,150 L90,110 L130,110 L150,150 M90,110 L100,150 L130,110 M130,110 L126,90 M116,90 L140,90 M90,110 L86,96'),  # 3 kadro, gidon
    e(84,94,14,5),  # 4 sele
    p('M124,86 L150,72 L148,80 Z') + p('M124,86 L150,96 L148,88 Z'),  # 5 püsküller
    r(134,92,20,18,3),  # 6 sepet
])

KAGIT_UCAK = C([
    cizgi('M10,170 C40,150 60,170 90,150'),  # 0 uçuş izi
    p('M30,140 L190,40 L100,120 Z'),  # 1 sol kanat
    p('M100,120 L190,40 L120,150 Z'),  # 2 sağ kanat
    p('M100,120 L190,40 L106,132 Z'),  # 3 orta kat
    e(40,40,24,10) + e(150,170,20,8),  # 4 bulutlar
    nokta(60,70,2) + nokta(170,120,2),  # 5 noktalar
], adimlar=[[1], [2], [3], [0], [4, 5]])

KAGIT_GEMI = C([
    deniz(160,5),  # 0 su
    p('M30,120 L170,120 L140,160 L60,160 Z'),  # 1 tekne
    p('M60,120 L100,50 L140,120 Z'),  # 2 üçgen yelken
    cizgi('M100,50 L100,120'),  # 3 kat izi
    ayna(cizgi('M60,120 L40,104')),  # 4 kenar katları
    ayna(e(30,40,18,8)),  # 5 bulutlar
])

BENZIN_ISTASYONU = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    r(10,40,180,16,3) + r(20,56,8,130) + r(172,56,8,130),  # 1 çatı, direkler
    r(40,100,30,86,4) + r(46,108,18,16,2),  # 2 pompa
    cizgi('M70,120 C86,120 86,150 96,150') + r(94,146,10,8,2),  # 3 hortum
    r(100,130,70,30,8) + r(116,112,36,22,6),  # 4 araba
    _teker(116,164,10) + _teker(154,164,10),  # 5 tekerler
    r(70,16,60,24,4),  # 6 tabela
])

OTO_YIKAMA = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    r(16,40,168,146,4),  # 1 yıkama binası
    r(36,70,128,116,2),  # 2 kapı açıklığı
    ayna(r(40,74,16,90,6) + cizgi('M44,80 l8,0 M44,92 l8,0 M44,104 l8,0 M44,116 l8,0 M44,128 l8,0 M44,140 l8,0')),  # 3 fırçalar
    r(66,140,68,30,8) + r(80,120,40,24,6),  # 4 araba
    ayna(_teker(80,172,9)),  # 5 tekerler
    ''.join(c(x, y, r_) for x, y, r_ in [(100,96,8),(86,104,5),(114,104,5),(100,82,4)]) + r(70,20,60,20,4),  # 6 köpükler, tabela
])

SIMIT_ARABASI = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    r(30,100,130,54,4),  # 1 camlı kasa
    p('M24,100 L166,100 L156,70 L34,70 Z'),  # 2 çatı
    ''.join(c(x, y, 14) + c(x, y, 6) for x, y in [(60,126),(96,126),(132,126)]),  # 3 simitler
    _teker(56,166,16) + _teker(134,166,16),  # 4 tekerler
    cizgi('M160,130 L190,110'),  # 5 kol
    r(64,48,62,22,4),  # 6 tabela
])

TUNELE_GIREN_TREN = C([
    p('M100,196 L100,80 C100,20 200,20 200,80 L200,196 Z'),  # 0 dağ
    p('M120,196 L120,130 C120,104 180,104 180,130 L180,196 Z'),  # 1 tünel ağzı
    cizgi('M0,186 L180,186 M0,192 L180,192'),  # 2 raylar
    r(20,120,70,50,6) + r(30,130,22,18,3),  # 3 vagon
    r(90,110,40,60,6) + r(98,118,24,20,3) + r(106,96,10,14,2),  # 4 lokomotif
    _teker(36,176,8) + _teker(74,176,8) + _teker(108,176,8),  # 5 tekerler
    c(40,60,10) + c(60,44,8) + c(30,30,6),  # 6 duman / bulut
])

POLIS_BOTU = C([
    deniz(156,5),  # 0 deniz
    p('M10,120 L190,120 L170,158 L30,158 Z'),  # 1 tekne
    r(60,80,80,40,6) + r(72,88,22,18,3) + r(106,88,22,18,3),  # 2 kabin
    r(84,64,32,16,4) + c(100,58,6),  # 3 siren ışığı
    cizgi('M30,140 L170,140'),  # 4 şerit
    p('M150,120 L170,108 L170,120 Z') + c(40,136,8) + c(40,136,4),  # 5 can simidi
    cizgi('M10,170 C30,164 40,176 60,170'),  # 6 köpük
])

# ================= Meyve ve sebze =================

KABAK_TARLASI = C([
    cizgi('M0,110 C60,104 140,108 200,100'),  # 0 ufuk
    cizgi('M0,150 C40,130 70,170 100,146 C130,124 160,160 200,140'),  # 1 asma
    ''.join(e(x, y, 30, 22) + cizgi(f'M{x},{y - 22} C{x - 10},{y - 8} {x - 10},{y + 8} {x},{y + 22} M{x},{y - 22} C{x + 10},{y - 8} {x + 10},{y + 8} {x},{y + 22}') for x, y in [(46,160),(140,150)]),  # 2 kabaklar
    e(96,178,22,14) + cizgi('M96,164 L96,192'),  # 3 küçük kabak
    cizgi('M46,138 l4,-10 M140,128 l4,-10'),  # 4 saplar
    ''.join(e(x, y, 12, 6, a) for x, y, a in [(80,136,20),(176,132,-20),(14,140,-30)]),  # 5 yapraklar
    c(160,50,20) + e(50,40,24,10),  # 6 güneş, bulut
])

MISIR_TARLASI = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    ''.join(cizgi(f'M{x},190 L{x},60') for x in (40,100,160)),  # 1 saplar
    ''.join(p(f'M{x},{y} C{x + 30 * s},{y - 10} {x + 40 * s},{y + 6} {x + 44 * s},{y + 20} C{x + 30 * s},{y + 6} {x + 16 * s},{y + 6} {x},{y + 8} Z') for x in (40,100,160) for y, s in [(150,1),(120,-1),(90,1)]),  # 2 yapraklar
    ''.join(e(x + 8, 114, 8, 22, 15) + cizgi(f'M{x + 4},100 l8,0 M{x + 4},110 l8,0 M{x + 4},120 l8,0') for x in (40,100,160)),  # 3 koçanlar
    ''.join(cizgi(f'M{x},60 l-8,-16 M{x},60 l0,-18 M{x},60 l8,-16') for x in (40,100,160)),  # 4 püsküller
    c(170,24,14),  # 5 güneş
])

SEBZE_TRENI = C([
    cizgi('M0,184 L200,184 M0,190 L200,190'),  # 0 ray
    p('M120,120 C140,96 186,100 190,130 C192,156 160,166 140,166 L120,166 Z') + r(160,82,12,30,3),  # 1 patlıcan lokomotif
    e(78,144,30,22),  # 2 domates vagon
    p('M10,166 L10,130 C10,118 40,118 44,130 L44,166 Z'),  # 3 biber vagon
    _teker(150,172,10) + _teker(78,172,10) + _teker(26,172,10),  # 4 tekerler (havuç dilimleri)
    p('M70,122 L78,112 L86,122 Z') + cizgi('M26,120 L28,110'),  # 5 saplar
    c(166,66,8) + c(176,50,6) + c(170,36,4),  # 6 duman
])

ANANAS_EVI = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    e(100,130,60,62),  # 1 ananas ev
    cizgi('M48,104 L152,160 M48,156 L152,100 M60,84 L148,132 M60,176 L148,128 M52,128 L148,180 M52,132 L148,80'),  # 2 ananas kabuğu deseni
    p('M100,70 L76,20 L94,50 L100,10 L106,50 L124,20 Z') + ayna(p('M88,72 L56,44 L84,60 Z')),  # 3 yapraklar (çatı)
    p('M84,190 L84,160 C84,148 116,148 116,160 L116,190 Z'),  # 4 kapı
    ayna(c(70,124,10)),  # 5 yuvarlak pencereler
    ayna(cicek5(30,182,0.6)),  # 6 çiçekler
])

CEVIZ_AGACI = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    r(88,120,24,70,4) + ayna(cizgi('M100,130 L72,104')),  # 1 gövde, dallar
    p('M100,20 C40,20 10,60 24,100 C30,128 70,134 100,128 C130,134 170,128 176,100 C190,60 160,20 100,20 Z'),  # 2 taç
    ayna(''.join(e(x, y, 10, 6, a) for x, y, a in [(50,60,-30),(70,40,10),(46,96,20),(80,90,0)])),  # 3 yapraklar
    ayna(''.join(c(x, y, 7) + cizgi(f'M{x},{y - 7} L{x},{y + 7}') for x, y in [(64,74),(84,110),(40,80)])) + c(100,56,7),  # 4 cevizler
    ayna(c(60,184,6) + c(74,186,5)),  # 5 yere düşen cevizler
])

HURMA_AGACI = C([
    p('M0,190 C60,180 140,180 200,190 L200,196 L0,196 Z'),  # 0 kum
    p('M92,190 C96,140 94,100 100,60 L110,60 C106,100 110,140 112,190 Z') + cizgi('M96,170 L110,172 M96,150 L110,148 M98,128 L108,130 M100,106 L108,104 M102,84 L108,86'),  # 1 gövde
    ''.join(p(f'M105,60 C{105 + dx * 0.5},{60 + dy * 0.2 - 30} {105 + dx},{60 + dy} {105 + dx},{60 + dy} C{105 + dx * 0.6},{60 + dy * 0.6} {105 + dx * 0.3},{70} 105,64 Z') for dx, dy in [(-90,20),(-60,50),(90,20),(60,50),(-40,-40),(40,-40)]),  # 2 palmiye yaprakları
    ''.join(e(x, y, 4, 6) for x, y in [(96,72),(102,76),(108,74),(114,72),(99,82),(110,82)]),  # 3 hurma salkımı
    c(170,30,12),  # 4 güneş
])

SEBZE_KAMYONU = C([
    cizgi('M0,184 L200,184'),  # 0 yol
    r(10,110,120,50,3),  # 1 kasa
    r(130,104,60,56,8) + r(140,112,36,22,3),  # 2 kabin
    e(40,100,20,16) + e(80,98,22,18) + c(116,100,14),  # 3 lahana, kabak, domates
    p('M30,88 L36,62 L42,88 Z') + cizgi('M40,90 L50,70 M80,80 L82,72'),  # 4 havuç ve saplar
    _teker(40,166,16) + _teker(160,166,16),  # 5 tekerler
    cizgi('M14,130 L126,130'),  # 6 kasa çizgisi
])

SEBZE_ADAM = C([
    cizgi('M0,192 L200,192'),  # 0 yer
    e(100,130,40,46),  # 1 patates gövde
    ayna(p('M62,116 L30,90 L36,84 L66,108 Z')),  # 2 havuç kollar
    ayna(r(78,172,12,20,4)),  # 3 fasulye bacaklar
    c(100,62,30),  # 4 domates baş
    p('M90,34 L100,22 L110,34 L120,30 L104,40 L96,40 L80,30 Z'),  # 5 sap şapka
    ayna(nokta(90,58,3.5)) + e(100,70,6,8) + cizgi('M88,80 Q100,88 112,80'),  # 6 yüz, mantar burun
    ayna(c(86,130,4)),  # 7 bezelye düğmeler
], adimlar=[[1], [4, 5], [6], [2, 3], [7, 0]])

DOMATES_SEPETI = C([
    cizgi('M10,188 L190,188'),  # 0 masa
    cizgi('M40,104 C40,30 160,30 160,104'),  # 1 kulp
    ''.join(c(x, y, 20) for x, y in [(66,96),(100,88),(134,96),(84,74),(118,74)]),  # 2 domatesler
    ''.join(p(f'M{x - 8},{y - 18} L{x},{y - 22} L{x + 8},{y - 18} L{x},{y - 14} Z') for x, y in [(66,96),(100,88),(134,96),(84,74),(118,74)]),  # 3 saplar
    p('M28,104 L172,104 L156,184 L44,184 Z'),  # 4 sepet
    cizgi('M34,128 L166,128 M38,152 L162,152') + ''.join(cizgi(f'M{x},104 L{x + (100 - x) * 0.1},184') for x in (60,80,100,120,140)),  # 5 örgü
])

ELMA_TOPLAMA = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    r(130,110,20,80,3),  # 1 ağaç gövdesi
    c(140,70,58),  # 2 taç
    ''.join(c(x, y, 7) + cizgi(f'M{x},{y - 7} l1,-4') for x, y in [(110,50),(150,40),(170,80),(120,90),(156,100)]),  # 3 elmalar
    cizgi('M50,190 L90,60 M74,190 L110,66') + ''.join(cizgi(f'M{50 + 40 * t / 130},{190 - t} l{24 - 4 * t / 130},{6 * t / 130}') for t in (20,50,80,110)),  # 4 merdiven
    c(70,96,11) + r(62,106,18,26,5) + cizgi('M80,112 L104,96 M66,132 L62,150 M76,132 L80,150'),  # 5 çocuk
    p('M20,170 L50,170 L46,190 L24,190 Z') + c(30,164,6) + c(42,164,6),  # 6 elma kovası
])

# ================= Dinozorlar =================

SAKSAFONCU_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(0,40,0.72, ek_sonra=[p('M118,74 L130,80 L132,140 C132,160 158,162 160,142 L158,128 L150,130 L150,140 C150,150 140,150 140,140 L140,82 Z') + ''.join(c(136, y, 2) for y in (96,108,120))]),  # 1–7 dinozor, saksafon
    cizgi('M168,40 l0,-16 l12,4 M168,40 a5,4 0 1 1 -1,0 M186,70 l0,-16 l10,4 M186,70 a5,4 0 1 1 -1,0'),  # 8 notalar
])

ARPCI_DINOZOR = C([
    _zemin(),  # 0 sahne
    p('M150,190 L150,40 C170,40 186,60 180,100 C176,130 166,160 150,190 Z') + ''.join(cizgi(f'M{x},{60 + (x - 150) * 0.4} L{x},{190 - (x - 150) * 1.2}') for x in (156,162,168,174)),  # 1 arp
    *_d(0,40,0.72),  # 2–7 dinozor
    cizgi('M30,30 l0,-16 l12,4 M30,30 a5,4 0 1 1 -1,0'),  # 8 nota
])

BADMINTONCU_DINOZOR = C([
    cizgi('M140,190 L140,90 M196,190 L196,90') + r(140,90,56,30,1) + cizgi('M140,100 L196,100 M140,110 L196,110 M154,90 L154,120 M168,90 L168,120 M182,90 L182,120'),  # 0 file
    *_d(-2,40,0.7, ek_sonra=[e(146,96,12,16,-30) + cizgi('M134,108 L124,130')]),  # 1–7 dinozor, raket
    p('M120,30 L130,40 L124,44 Z') + c(118,28,4),  # 8 tüylü top
    _zemin(),  # 9 zemin
])

HALTERCI_DINOZOR = C([
    _zemin(),  # 0 zemin
    *_d(20,40,0.7),  # 1–6 dinozor
    r(20,88,180,6,3) + r(18,64,14,54,4) + r(34,72,10,38,3) + r(168,64,14,54,4) + r(156,72,10,38,3),  # 7 halter
    cizgi('M110,96 L104,120 M124,96 L126,120'),  # 8 tutan kollar
])

BEYZBOLCU_DINOZOR = C([
    _zemin(),  # 0 zemin
    *_d(0,40,0.72, ek_sonra=[rr(118,60,70,10,5,-60) + p('M112,46 C112,30 156,30 156,46 Z') + r(150,44,18,6,2)]),  # 1–7 dinozor, sopa, şapka
    c(176,120,9) + cizgi('M171,114 Q176,120 171,126 M181,114 Q176,120 181,126'),  # 8 top
    p('M160,190 L180,178 L196,190 Z'),  # 9 kale yastığı
])

PARASUTCU_DINOZOR = C([
    p('M30,60 C30,0 170,0 170,60 C150,50 130,50 100,60 C70,50 50,50 30,60 Z') + cizgi('M65,52 C70,30 80,10 100,6 M135,52 C130,30 120,10 100,6'),  # 0 paraşüt
    cizgi('M30,60 L70,112 M100,60 L100,110 M170,60 L130,112'),  # 1 ipler
    *[g(38,68, q, 0.62) for q in _dino()],  # 2–7 dinozor
    cizgi('M0,190 C60,180 140,180 200,190') + e(170,170,20,8),  # 8 tarla, çalı
])

TAKSICI_DINOZOR = C([
    r(100,120,96,48,8) + r(116,96,62,30,6) + r(136,84,22,12,2),  # 0 taksi, tabela
    _teker(120,170,12) + _teker(176,170,12),  # 1 tekerler
    *_d(-2,40,0.68, ek_sonra=[p('M112,48 C112,34 156,34 156,48 Z') + r(108,46,30,6,2)]),  # 2–8 dinozor, şoför şapkası
    _zemin(),  # 9 yol
])

DOKUMACI_DINOZOR = C([
    r(120,60,74,128,3) + r(130,70,54,90,1),  # 0 dokuma tezgâhı
    ''.join(cizgi(f'M{x},70 L{x},160') for x in range(138, 184, 8)) + cizgi('M130,100 L184,100 M130,116 L184,116 M130,132 L184,132'),  # 1 halı deseni
    *_d(-2,40,0.7),  # 2–7 dinozor
    c(40,178,10) + c(62,180,8),  # 8 yün yumakları
    _zemin(),  # 9 zemin
])

ORMANCI_DINOZOR = C([
    p('M150,190 L150,150 L130,150 L160,100 L144,100 L170,60 L196,100 L180,100 L196,150 L176,150 L176,190 Z'),  # 0 çam
    *_d(-2,40,0.72, ek_sonra=[p('M104,48 L164,48 L156,40 L148,26 L120,26 L112,40 Z'), r(116,104,22,14,3) + c(122,111,4) + c(134,111,4)]),  # 1–8 dinozor, şapka, dürbün
    e(40,30,22,10),  # 9 bulut
    _zemin(),  # 10 zemin
])

PASTACI_DINOZOR = C([
    r(120,130,76,8,2) + cizgi('M130,138 L130,190 M186,138 L186,190'),  # 0 tezgâh
    r(130,98,56,32,4) + r(140,74,36,24,4) + cizgi('M130,110 C140,118 150,104 160,112 C170,120 176,106 186,112') + c(158,66,6),  # 1 katlı pasta
    *_d(-2,40,0.68, ek_sonra=[p('M112,48 C104,24 124,14 132,26 C140,12 160,20 156,44 Z') + r(112,42,44,8,3)]),  # 2–8 dinozor, aşçı şapkası
    _zemin(),  # 9 zemin
])

# ================= Çiçekler =================

ATES_CICEGI = C([
    p('M60,150 L140,150 L130,192 L70,192 Z') + r(54,140,92,12,3),  # 0 saksı
    ''.join(e(x, y, 14, 8, a) for x, y, a in [(76,132,-20),(124,132,20),(88,120,-40),(112,120,40)]),  # 1 yapraklar
    cizgi('M80,140 L80,50 M100,140 L100,34 M120,140 L120,50'),  # 2 saplar
    ''.join(''.join(p(f'M{x},{y} C{x - 12},{y - 2} {x - 14},{y + 8} {x - 4},{y + 8} Z') + p(f'M{x},{y} C{x + 12},{y - 2} {x + 14},{y + 8} {x + 4},{y + 8} Z') for y in range(y0, 132, 16)) for x, y0 in [(80,58),(100,42),(120,58)]),  # 3 kırmızı çiçek başakları
    ayna(cizgi('M70,170 L130,170')),  # 4 saksı çizgisi
])

BROMELYA = C([
    p('M66,160 L134,160 L126,194 L74,194 Z') + r(60,150,80,12,3),  # 0 saksı
    ayna(p('M98,150 C70,130 40,120 20,124 C40,132 66,140 92,154 Z')),  # 1 alt yapraklar
    ayna(p('M98,150 C80,110 60,90 46,84 C60,100 76,124 90,152 Z')),  # 2 orta yapraklar
    ayna(p('M100,150 C92,120 84,100 80,80 C92,96 98,120 104,150 Z')),  # 3 iç yapraklar
    p('M100,96 L88,64 L100,40 L112,64 Z'),  # 4 renkli çiçek başı
    cizgi('M92,64 L108,64 M95,54 L105,54 M90,76 L110,76'),  # 5 başak çizgileri
])

FLAMINGO_CICEGI = C([
    p('M60,150 L140,150 L130,192 L70,192 Z') + r(54,140,92,12,3),  # 0 saksı
    cizgi('M100,140 C96,110 70,90 60,70 M100,140 C104,110 130,96 140,80 M100,140 L100,60'),  # 1 saplar
    p('M60,70 C30,50 30,90 60,96 C80,100 86,74 60,70 Z') + p('M140,80 C170,60 172,104 142,106 C120,108 116,82 140,80 Z'),  # 2 kalp biçimli çiçekler
    p('M58,72 L70,50 L64,74 Z') + p('M138,82 L150,60 L144,84 Z'),  # 3 çiçek püskülleri
    p('M100,60 C70,40 70,20 100,24 C130,20 130,40 100,60 Z'),  # 4 tepe yaprağı
    ayna(e(78,130,16,8,-30)),  # 5 alt yapraklar
], adimlar=[[0], [1], [2], [3], [4, 5]])

CICEKLI_MERDIVEN = C([
    cizgi('M0,192 L200,192'),  # 0 yer
    p('M20,192 L20,160 L60,160 L60,128 L100,128 L100,96 L140,96 L140,64 L180,64 L180,192 Z'),  # 1 merdiven
    ''.join(p(f'M{x - 12},{y} L{x + 12},{y} L{x + 9},{y - 18} L{x - 9},{y - 18} Z') for x, y in [(40,160),(80,128),(120,96),(160,64)]),  # 2 saksılar
    ''.join(cicek5(x, y - 30, 0.7) for x, y in [(40,160),(80,128),(120,96),(160,64)]),  # 3 çiçekler
    ''.join(cizgi(f'M{x},{y - 18} L{x},{y - 24}') for x, y in [(40,160),(80,128),(120,96),(160,64)]),  # 4 saplar
    g(40,60, e(-8,-5,8,6,-20) + e(8,-5,8,6,20) + e(0,0,2,7)),  # 5 kelebek
])

CICEKLI_TERARYUM = C([
    cizgi('M20,190 L180,190'),  # 0 masa
    p('M30,188 C10,140 30,80 70,60 L70,40 L130,40 L130,60 C170,80 190,140 170,188 Z'),  # 1 cam fanus
    r(66,30,68,12,4),  # 2 ağız
    p('M38,188 C60,170 140,170 162,188 Z'),  # 3 toprak
    ayna(p('M70,176 C66,150 76,140 80,130 C86,146 84,160 82,176 Z')),  # 4 sukulentler
    cizgi('M100,176 L100,110') + cicek5(100,104,0.9),  # 5 ortadaki çiçek
    ayna(cicek5(60,160,0.5)),  # 6 küçük çiçekler
])

CICEKLI_HEDIYE_KUTUSU = C([
    cizgi('M10,190 L190,190'),  # 0 masa
    r(36,100,128,90,4),  # 1 kutu
    r(28,84,144,20,4),  # 2 kapak
    r(92,84,16,106,1),  # 3 kurdele
    ayna(p('M100,84 C80,60 60,64 66,76 C70,86 86,86 100,84 Z')),  # 4 fiyonk
    ayna(cicek5(60,140,0.9)) + cicek5(100,150,0.6),  # 5 çiçek deseni
    ayna(cicek5(40,40,0.6)) + cicek5(100,40,0.8),  # 6 uçuşan çiçekler
])

CICEKLI_POSTA_KUTUSU = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    r(94,110,12,80,2),  # 1 direk
    p('M50,110 L50,70 C50,46 130,46 130,70 L130,110 Z') + cizgi('M62,110 L62,74'),  # 2 posta kutusu
    r(130,60,6,30,1) + p('M136,60 L156,66 L136,74 Z'),  # 3 bayrak
    r(60,76,26,18,2) + cizgi('M60,76 L73,86 L86,76'),  # 4 mektup
    ''.join(cicek5(x, y, s) for x, y, s in [(40,170,0.8),(70,176,0.7),(130,174,0.8),(160,168,0.9),(186,178,0.6)]),  # 5 dipteki çiçekler
    cizgi('M100,150 C80,140 76,120 84,112 M100,140 C120,130 124,118 118,112') + cicek5(84,108,0.5) + cicek5(118,108,0.5),  # 6 sarmaşık
])

CICEKLI_AYI = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    e(100,146,40,40),  # 1 gövde
    ayna(e(76,184,14,8)),  # 2 ayaklar
    c(76,58,12) + c(124,58,12),  # 3 kulaklar
    c(100,82,32),  # 4 baş
    e(100,94,12,9) + e(100,90,5,3.5,0,'currentColor') + nokta(88,78,3.5) + nokta(112,78,3.5),  # 5 yüz
    cizgi('M100,150 L90,110 M100,150 L100,104 M100,150 L112,110') + cicek5(90,104,0.6) + cicek5(102,96,0.6) + cicek5(114,104,0.6) + ayna(e(84,140,10,16,30)),  # 6 buket, kollar
], adimlar=[[1], [4, 3], [5], [6], [2, 0]])

CICEKLI_FIL = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    cizgi('M156,112 C166,120 166,136 160,146'),  # 1 kuyruk
    r(80,140,20,48,8) + r(104,144,20,44,8) + r(130,144,20,44,8) + r(150,140,16,48,8),  # 2 bacaklar
    e(124,124,44,34),  # 3 gövde
    e(92,90,26,30,-10),  # 4 kulak
    c(70,96,28),  # 5 baş
    p('M50,108 C36,124 34,150 46,160 C40,140 46,128 60,118 Z') + nokta(64,88,3.5),  # 6 hortum, göz
    cicek5(44,164,0.8) + cicek5(80,64,0.6) + cicek5(96,62,0.6) + cicek5(112,66,0.6),  # 7 hortumdaki çiçek, çiçek taç
])

CICEKLI_SALYANGOZ = C([
    cizgi('M0,182 L200,182'),  # 0 yer
    p('M20,182 C20,166 60,160 120,162 C150,164 160,150 166,130 C172,116 186,118 186,132 C186,160 170,182 140,182 Z'),  # 1 gövde
    cizgi('M170,122 L164,100 M180,122 L188,100') + nokta(164,98,3) + nokta(188,98,3),  # 2 boynuzlar
    c(92,120,46),  # 3 kabuk
    cizgi('M92,120 m-30,0 a30,30 0 1 1 30,30 a18,18 0 1 1 -18,-18 a8,8 0 1 1 8,8'),  # 4 kabuk sarmalı
    cicek5(92,72,1.0) + cicek5(70,80,0.7) + cicek5(114,80,0.7),  # 5 kabuk üstünde çiçekler
    cizgi('M178,140 Q182,146 186,140'),  # 6 gülüş
])

YENI = {
    'dalmacyali': DALMACYALI, 'ankara-kedisi': ANKARA_KEDISI, 'mandril': MANDRIL, 'sahin': SAHIN, 'karaca': KARACA,
    'ispinoz': ISPINOZ, 'pangolin': PANGOLIN, 'col-tilkisi': COL_TILKISI, 'kopek-kulubesi': KOPEK_KULUBESI,
    'akvaryum': AKVARYUM,
    'donmus-gol': DONMUS_GOL, 'kardan-balina': KARDAN_BALINA, 'orgu-oren-nine': ORGU_OREN_NINE,
    'patenci-tavsan': PATENCI_TAVSAN, 'kardan-ahtapot': KARDAN_AHTAPOT, 'karda-kopek': KARDA_KOPEK,
    'kizak-yarisi': KIZAK_YARISI, 'buz-cicekleri': BUZ_CICEKLERI, 'kardan-adam-yapan-ayi': KARDAN_ADAM_YAPAN_AYI,
    'kayakci-kurbaga': KAYAKCI_KURBAGA,
    'amfibi-arac': AMFIBI_ARAC, 'sepetli-vinc': SEPETLI_VINC, 'yardimci-tekerlekli-bisiklet': YARDIMCI_TEKERLEKLI_BISIKLET,
    'kagit-ucak': KAGIT_UCAK, 'kagit-gemi': KAGIT_GEMI, 'benzin-istasyonu': BENZIN_ISTASYONU, 'oto-yikama': OTO_YIKAMA,
    'simit-arabasi': SIMIT_ARABASI, 'tunele-giren-tren': TUNELE_GIREN_TREN, 'polis-botu': POLIS_BOTU,
    'kabak-tarlasi': KABAK_TARLASI, 'misir-tarlasi': MISIR_TARLASI, 'sebze-treni': SEBZE_TRENI, 'ananas-evi': ANANAS_EVI,
    'ceviz-agaci': CEVIZ_AGACI, 'hurma-agaci': HURMA_AGACI, 'sebze-kamyonu': SEBZE_KAMYONU, 'sebze-adam': SEBZE_ADAM,
    'domates-sepeti': DOMATES_SEPETI, 'elma-toplama': ELMA_TOPLAMA,
    'saksafoncu-dinozor': SAKSAFONCU_DINOZOR, 'arpci-dinozor': ARPCI_DINOZOR, 'badmintoncu-dinozor': BADMINTONCU_DINOZOR,
    'halterci-dinozor': HALTERCI_DINOZOR, 'beyzbolcu-dinozor': BEYZBOLCU_DINOZOR, 'parasutcu-dinozor': PARASUTCU_DINOZOR,
    'taksici-dinozor': TAKSICI_DINOZOR, 'dokumaci-dinozor': DOKUMACI_DINOZOR, 'ormanci-dinozor': ORMANCI_DINOZOR,
    'pastaci-dinozor': PASTACI_DINOZOR,
    'ates-cicegi': ATES_CICEGI, 'bromelya': BROMELYA, 'flamingo-cicegi': FLAMINGO_CICEGI, 'cicekli-merdiven': CICEKLI_MERDIVEN,
    'cicekli-teraryum': CICEKLI_TERARYUM, 'cicekli-hediye-kutusu': CICEKLI_HEDIYE_KUTUSU,
    'cicekli-posta-kutusu': CICEKLI_POSTA_KUTUSU, 'cicekli-ayi': CICEKLI_AYI, 'cicekli-fil': CICEKLI_FIL,
    'cicekli-salyangoz': CICEKLI_SALYANGOZ,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
