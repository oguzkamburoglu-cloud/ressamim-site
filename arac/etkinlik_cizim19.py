"""Parti 19 (22 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (itfaiye-istasyonu, asansor, karli-otobus-duragi, meyveli-tart, kuru-meyve-kasesi,
aloe, edelvays, tohum-paketi, sebze-pizzasi, biber-saksisi) x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim18  # noqa: F401
from etkinlik_cizim4 import deniz, cicek5
from etkinlik_cizim9 import _d


def _kar(*xy):
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


def _zemin(y=190):
    return r(0, y, 200, 6, 2)


def _karli_yer(y=184):
    return p(f'M0,{y} C40,{y - 8} 80,{y + 4} 120,{y - 4} C150,{y - 10} 180,{y} 200,{y - 4} L200,196 L0,196 Z')


# ================= Hayvanlar =================

BELUGA = C([
    deniz(176, 5),  # 0 su ve dalgalar
    p('M150,112 L186,92 L180,118 L190,142 Z'),  # 1 kuyruk
    p('M20,112 C20,70 60,58 92,66 C130,74 160,96 158,116 C156,140 120,150 80,148 C40,146 20,136 20,112 Z'),  # 2 bembeyaz gövde
    p('M30,92 C28,70 46,60 64,64 C70,76 62,88 46,94 Z'),  # 3 yuvarlak alın kavunu
    p('M84,140 L76,168 L100,146 Z'),  # 4 yan yüzgeç
    nokta(56,96,3.5) + cizgi('M24,116 Q40,126 58,118'),  # 5 göz, gülen ağız
    c(110,44,5) + c(122,30,4) + c(116,16,3),  # 6 kabarcıklar
], adimlar=[[2], [3], [1], [4], [5], [6, 0]])

GNU = C([
    cizgi('M0,188 L200,188') + cizgi('M150,188 l6,-12 l6,12 M168,188 l4,-8 l4,8'),  # 0 savan, otlar
    r(60,132,10,54,3) + r(78,136,10,50,3) + r(126,136,10,50,3) + r(144,132,10,54,3),  # 1 ince bacaklar
    cizgi('M160,110 C176,116 180,136 174,150') + e(174,154,4,8),  # 2 kuyruk
    p('M52,128 C48,96 74,84 110,88 C140,90 164,100 162,124 C160,142 64,146 52,128 Z'),  # 3 gövde
    p('M60,98 L52,70 L70,96 Z') + cizgi('M60,80 l-8,4 M62,88 l-8,4'),  # 4 yele
    p('M24,100 C20,78 34,62 52,66 C60,80 58,104 44,118 C34,118 26,112 24,100 Z'),  # 5 uzun baş
    cizgi('M40,66 C28,54 20,58 22,44 M52,68 C62,56 72,58 70,44'),  # 6 kıvrık boynuzlar
    nokta(42,82,3) + e(30,110,6,4) + cizgi('M28,118 C32,130 40,130 44,120'),  # 7 göz, burun, sakal
], adimlar=[[5], [6], [7], [3], [4, 1], [2, 0]])

DENIZ_INEGI = C([
    deniz(24, 5),  # 0 su yüzü
    cizgi('M0,190 L200,190') + cizgi('M30,190 C26,170 36,160 30,140 M170,190 C174,172 164,162 170,146'),  # 1 dip, deniz otları
    p('M150,120 C170,104 196,110 196,124 C196,140 170,144 150,128 Z'),  # 2 kaşık gibi kuyruk
    e(100,120,62,34),  # 3 tombul gövde
    p('M70,140 C62,156 70,166 82,160 C84,150 82,144 78,138 Z'),  # 4 yüzgeç
    e(44,110,24,22),  # 5 baş
    e(30,118,14,10) + nokta(26,116,2) + nokta(34,116,2) + nokta(48,100,3),  # 6 burun, bıyık noktaları, göz
    c(78,64,4) + c(66,50,3),  # 7 kabarcıklar
], adimlar=[[3], [5], [6], [2], [4], [0, 1, 7]])

AKBABA = C([
    cizgi('M0,176 L200,176') + cizgi('M120,176 C140,150 150,120 172,104 M150,140 L180,132'),  # 0 kuru dal
    r(94,150,6,24) + r(108,150,6,24),  # 1 ayaklar
    p('M70,120 C60,90 90,72 120,80 C150,90 160,130 140,154 C120,166 84,160 70,120 Z'),  # 2 gövde
    p('M120,94 C150,96 170,126 160,160 C140,150 126,124 120,94 Z') + cizgi('M130,110 l20,10 M134,124 l18,10'),  # 3 kanat
    p('M70,96 C70,84 100,80 108,90 C100,100 80,104 70,96 Z'),  # 4 tüylü yaka
    p('M74,92 C80,74 76,58 66,50 L58,56 C66,64 70,76 64,94 Z'),  # 5 çıplak boyun
    c(64,42,14),  # 6 baş
    p('M52,40 C40,42 38,52 44,56 L54,48 Z') + nokta(66,38,3),  # 7 kıvrık gaga, göz
], adimlar=[[6], [7], [5], [4], [2, 3], [1, 0]])

ALBATROS = C([
    deniz(170, 6),  # 0 deniz
    p('M100,96 C70,80 30,74 4,82 C30,90 60,100 92,108 Z'),  # 1 sol uzun kanat
    p('M110,96 C140,78 176,70 198,76 C176,86 140,100 116,110 Z'),  # 2 sağ uzun kanat
    e(104,104,30,14),  # 3 gövde
    p('M128,100 L146,94 L140,108 Z'),  # 4 kuyruk
    c(76,98,12),  # 5 baş
    p('M66,98 L44,102 L66,104 Z') + nokta(74,94,2.6),  # 6 uzun gaga, göz
    c(40,40,12) + cizgi('M40,20 l0,-6 M58,28 l5,-4 M22,28 l-5,-4'),  # 7 güneş
], adimlar=[[3], [5, 6], [1], [2], [4], [0, 7]])

OKLU_KIRPI = C([
    cizgi('M0,186 L200,186'),  # 0 orman zemini
    ''.join(cizgi(f'M{100 + 50 * dx},{130 + 40 * dy} l{34 * dx},{30 * dy}') for dx, dy in
            [(-1,-1),(-0.5,-1.2),(0,-1.3),(0.5,-1.2),(1,-1),(1.2,-0.4),(-1.2,-0.4)]),  # 1 uzun oklar
    p('M40,150 C40,100 160,90 168,150 C170,170 50,178 40,150 Z'),  # 2 gövde
    ''.join(cizgi(f'M{x},{y} l{dx},-14') for x, y, dx in [(70,118,-4),(90,108,0),(110,106,2),(130,110,6),(150,122,8)]),  # 3 kısa dikenler
    r(70,164,12,22,4) + r(128,164,12,22,4),  # 4 bacaklar
    e(46,150,22,18),  # 5 yüz
    nokta(40,144,3) + e(26,154,6,5) + cizgi('M32,162 Q38,166 44,162'),  # 6 göz, burun, ağız
], adimlar=[[2], [5], [6], [3], [1], [4, 0]])

UCAN_SINCAP = C([
    cizgi('M20,0 C26,60 18,140 28,200') + cizgi('M180,0 C176,70 186,140 178,200'),  # 0 iki ağaç
    p('M40,110 C70,88 130,88 160,110 C140,126 60,126 40,110 Z'),  # 1 açık zar (pelerin)
    e(100,106,30,20),  # 2 gövde
    p('M126,112 C160,118 170,140 160,156 C150,140 140,128 124,122 Z'),  # 3 yassı kuyruk
    c(100,78,18),  # 4 baş
    e(88,62,5,8) + e(112,62,5,8),  # 5 kulaklar
    c(92,78,6) + c(108,78,6) + nokta(92,78,3) + nokta(108,78,3) + nokta(100,88,2.5),  # 6 kocaman gözler, burun
    c(46,110,5) + c(154,110,5),  # 7 patiler
], adimlar=[[4], [5, 6], [2], [1], [7], [3, 0]])

CEKIC_BALIGI = C([
    cizgi('M0,190 L200,190') + cizgi('M150,190 C146,170 156,160 150,140'),  # 0 deniz dibi, yosun
    p('M150,100 L190,76 L182,104 L194,130 Z'),  # 1 kuyruk
    p('M90,72 L104,44 L114,76 Z'),  # 2 sırt yüzgeci
    p('M40,100 C70,80 130,80 156,104 C130,124 70,124 40,100 Z'),  # 3 gövde
    p('M20,80 L52,92 L52,108 L20,120 C14,116 14,84 20,80 Z'),  # 4 çekiç baş
    nokta(18,86,2.6) + nokta(18,114,2.6),  # 5 uçlardaki gözler
    p('M90,112 L84,136 L104,116 Z'),  # 6 yan yüzgeç
    c(70,40,5) + c(58,26,4),  # 7 kabarcıklar
], adimlar=[[3], [4], [5], [2, 6], [1], [0, 7]])

IBIBIK = C([
    cizgi('M0,176 L200,176'),  # 0 çimen
    r(92,150,4,24) + r(104,150,4,24),  # 1 ayaklar
    p('M140,120 L184,132 L176,144 L134,132 Z') + cizgi('M150,128 l4,8 M164,132 l4,8'),  # 2 çizgili kuyruk
    e(104,128,38,26),  # 3 gövde
    p('M96,124 C116,112 140,116 146,132 C126,140 106,138 96,124 Z') + cizgi('M110,124 l4,10 M122,124 l4,10 M134,126 l4,10'),  # 4 çizgili kanat
    c(66,98,18),  # 5 baş
    ''.join(p(f'M{x},{y} L{x + dx},{y - 30} L{x + dx + 8},{y - 26} Z') for x, y, dx in [(52,88,-12),(60,84,-4),(68,82,4),(76,84,12)]),  # 6 tarak tepelik
    p('M50,102 C36,106 24,112 14,120 C28,112 40,110 52,108 Z') + nokta(62,96,3),  # 7 ince uzun gaga, göz
], adimlar=[[5], [6], [7], [3], [4, 2], [1, 0]])

SINSILA = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    p('M144,150 C170,140 186,118 180,96 C190,110 190,140 168,160 Z'),  # 1 kabarık kuyruk
    e(104,146,46,38),  # 2 yumuşak gövde
    e(64,62,16,26,-20) + e(116,60,16,26,20),  # 3 kocaman yuvarlak kulaklar
    e(90,100,36,30),  # 4 baş
    nokta(76,96,4) + nokta(104,96,4) + e(90,110,5,3) + cizgi('M90,113 l0,4 M84,118 Q90,122 96,118'),  # 5 yüz
    cizgi('M80,112 l-24,-4 M80,116 l-24,4 M100,112 l24,-4 M100,116 l24,4'),  # 6 bıyıklar
    e(74,180,10,6) + e(124,180,10,6),  # 7 patiler
], adimlar=[[4], [3], [5, 6], [2], [1], [7, 0]])

# ================= Kış =================

KARDAN_TILKI = C([
    _karli_yer(),  # 0 karlı zemin
    p('M140,150 C170,150 190,124 180,96 C176,120 160,132 140,134 Z'),  # 1 kartopu kuyruk
    c(100,148,38),  # 2 kar gövde
    p('M72,72 L70,40 L90,62 Z') + p('M128,72 L130,40 L110,62 Z'),  # 3 sivri kulaklar
    c(100,90,30),  # 4 kar baş
    p('M86,96 C92,110 108,110 114,96 L100,118 Z') + nokta(100,118,4),  # 5 sivri burun
    nokta(88,86,3) + nokta(112,86,3),  # 6 gözler
    r(72,118,56,10,4) + r(110,118,10,26,3),  # 7 atkı
], adimlar=[[2], [4], [3], [5, 6], [7], [1, 0]])

KARDAN_KOALA = C([
    _karli_yer(),  # 0 karlı zemin
    c(100,150,38),  # 1 kar gövde
    c(64,74,18) + c(136,74,18),  # 2 kocaman tüylü kulaklar
    c(100,96,32),  # 3 kar baş
    e(100,102,10,13) + nokta(86,88,3) + nokta(114,88,3),  # 4 iri burun, gözler
    cizgi('M92,120 Q100,126 108,120'),  # 5 gülümseme
    cizgi('M68,150 l-30,-24 M132,150 l30,-24') + ''.join(cizgi(f'M{x},{y} l-4,-8 M{x},{y} l6,-4') for x, y in [(38,126),(162,126)]),  # 6 dal kollar
    c(100,142,4) + c(100,160,4),  # 7 kömür düğmeler
], adimlar=[[1], [3], [2], [4, 5], [6], [7, 0]])

KAYAKCI_KEDI = C([
    p('M0,150 L200,196 L0,196 Z'),  # 0 karlı yamaç
    cizgi('M20,150 L170,190') + cizgi('M30,140 L180,182'),  # 1 kayaklar
    cizgi('M60,120 L46,170 M130,130 L150,178'),  # 2 batonlar
    e(100,128,30,22,15),  # 3 gövde
    r(74,140,12,22,4) + r(110,148,12,22,4),  # 4 bacaklar
    c(84,94,20) + p('M68,82 L66,62 L80,76 Z') + p('M100,82 L104,62 L88,76 Z'),  # 5 baş, kulaklar
    r(64,74,40,8,3) + c(84,66,6),  # 6 bere, ponpon
    nokta(78,94,2.6) + nokta(92,94,2.6) + cizgi('M84,100 l0,4 M70,102 l-12,-2 M98,102 l12,-2'),  # 7 yüz, bıyık
    cizgi('M128,128 C150,120 156,100 146,90'),  # 8 kuyruk
], adimlar=[[5], [6], [7], [3, 8], [4, 2], [1, 0]])

KIZAKLI_SINCAP = C([
    _karli_yer(),  # 0 karlı yokuş
    r(40,150,120,16,6) + cizgi('M40,172 L160,172 C172,172 176,164 170,156') + cizgi('M60,166 l0,6 M140,166 l0,6'),  # 1 kızak
    p('M120,130 C160,120 170,80 150,60 C176,70 186,120 150,146 Z'),  # 2 kabarık kuyruk
    e(96,128,26,24),  # 3 gövde
    c(86,90,20),  # 4 baş
    e(74,70,5,9) + e(98,70,5,9),  # 5 kulaklar
    nokta(80,88,3) + nokta(94,88,3) + nokta(86,98,2.5),  # 6 yüz
    r(64,104,44,8,4) + p('M100,108 L120,96 L118,110 Z'),  # 7 uçuşan atkı
    e(60,150,8,6) + c(60,150,3),  # 8 ceviz yükü
], adimlar=[[4], [5, 6], [3], [2], [7], [1, 8, 0]])

KARLI_OTOBUS_DURAGI = C([
    _karli_yer(),  # 0 karlı kaldırım
    r(30,70,6,110) + r(164,70,6,110),  # 1 direkler
    p('M20,70 C60,52 140,52 180,70 L180,80 L20,80 Z'),  # 2 karlı çatı
    r(44,90,112,60,3),  # 3 arka cam
    r(50,150,100,10,3) + r(60,160,6,20) + r(134,160,6,20),  # 4 bank
    ayna(c(70,110,8) + cizgi('M70,118 L70,140')),  # 5 camdaki kar taneleri
    ayna(_kar((40,30), (80,20))),  # 6 yağan kar
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

KARLI_TRAMVAY = C([
    r(0,180,200,6) + cizgi('M0,192 L200,192'),  # 0 raylar
    cizgi('M0,14 L200,14') + cizgi('M100,14 L100,40'),  # 1 tel ve pantograf
    r(20,40,160,120,10),  # 2 gövde
    p('M18,42 C50,26 150,26 182,42 L182,50 L18,50 Z'),  # 3 karlı çatı
    ''.join(r(x, 60, 30, 34, 3) for x in (30, 68, 106, 144)),  # 4 pencereler
    r(76,106,48,54,3) + cizgi('M100,106 L100,160'),  # 5 kapı
    _teker(50,168,12) + _teker(150,168,12),  # 6 tekerlekler
    _kar((20,4), (60,24), (150,4), (190,26)),  # 7 kar
], adimlar=[[2], [3], [4], [5], [6, 0], [1, 7]])

KAR_TANESI_YAKALAYAN_COCUK = C([
    _karli_yer(),  # 0 kar
    r(78,150,14,34,4) + r(108,150,14,34,4) + e(84,186,12,5) + e(116,186,12,5),  # 1 bacaklar, botlar
    p('M64,150 C64,110 136,110 136,150 Z'),  # 2 mont
    cizgi('M70,120 L44,84 M130,120 L156,84') + c(44,80,7) + c(156,80,7),  # 3 havaya kalkmış eldivenli eller
    c(100,90,24),  # 4 baş
    p('M76,82 C76,56 124,56 124,82 Z') + c(100,56,6),  # 5 bere, ponpon
    nokta(92,92,3) + nokta(108,92,3) + p('M94,102 Q100,110 106,102 Z'),  # 6 yüz, açık ağız
    _kar((100,20), (60,40), (150,36), (30,110), (170,120)),  # 7 kar taneleri
], adimlar=[[4], [5], [6], [2, 3], [1], [7, 0]])

KUTUP_AYISI_YAVRUSU = C([
    p('M0,170 L60,150 L140,156 L200,148 L200,196 L0,196 Z'),  # 0 buz kütlesi
    e(74,170,14,10) + e(130,170,14,10),  # 1 patiler
    e(104,142,48,34),  # 2 tombul gövde
    c(70,72,10) + c(130,72,10),  # 3 yuvarlak kulaklar
    c(100,96,32),  # 4 baş
    e(100,110,14,10) + nokta(100,106,4) + cizgi('M100,110 l0,6 M92,118 Q100,122 108,118'),  # 5 ağız bölgesi
    nokta(86,92,3) + nokta(114,92,3),  # 6 gözler
    _kar((30,40), (170,30)),  # 7 kar
], adimlar=[[4], [3], [5, 6], [2], [1], [0, 7]])

KARLI_AGAC_EVI = C([
    _karli_yer(),  # 0 karlı zemin
    r(88,100,24,90,2) + cizgi('M100,100 L60,80 M112,110 L150,84'),  # 1 ağaç gövdesi ve dallar
    r(50,70,100,50,2),  # 2 kulübe
    p('M40,72 L100,30 L160,72 C140,64 60,64 40,72 Z'),  # 3 karlı çatı
    r(64,84,22,22,2) + cizgi('M75,84 L75,106 M64,95 L86,95') + r(116,84,20,36,2),  # 4 pencere, kapı
    cizgi('M140,120 L140,184 M156,120 L156,184') + ''.join(cizgi(f'M140,{y} L156,{y}') for y in range(130, 184, 12)),  # 5 ip merdiven
    cizgi('M100,30 L100,10') + c(100,8,3),  # 6 anten
    _kar((20,30), (180,30), (30,110)),  # 7 kar
], adimlar=[[1], [2], [3], [4], [5], [6, 7, 0]])

KAR_BOTLU_ORDEK = C([
    _karli_yer(),  # 0 kar
    r(84,150,30,30,6) + r(118,150,30,30,6) + r(82,176,34,8,3) + r(116,176,34,8,3),  # 1 kar botları
    p('M150,110 L180,96 L172,120 Z'),  # 2 kuyruk
    e(112,124,44,30),  # 3 gövde
    p('M100,120 C120,106 146,112 152,128 C132,136 110,134 100,120 Z'),  # 4 kanat
    c(70,82,22),  # 5 baş
    p('M50,86 L28,92 L50,96 Z') + nokta(68,78,3),  # 6 gaga, göz
    r(52,100,40,8,4) + r(80,104,10,20,3),  # 7 atkı
], adimlar=[[5], [6], [3], [4, 2], [7], [1, 0]])

# ================= Taşıtlar =================

TEK_TEKERLEKLI_BISIKLET = C([
    _zemin(),  # 0 zemin
    _teker(100,156,30) + ''.join(cizgi(f'M100,156 l{dx},{dy}') for dx, dy in [(30,0),(-30,0),(0,30),(0,-30)]),  # 1 tek teker
    cizgi('M100,156 L100,70'),  # 2 gövde borusu
    e(100,66,22,6),  # 3 sele
    r(116,150,14,6,2) + r(70,158,14,6,2) + cizgi('M100,156 L123,153 M100,156 L77,161'),  # 4 pedallar
    cizgi('M40,40 C60,30 70,50 90,40 M110,40 C130,30 140,50 160,40'),  # 5 sirk süsü
], adimlar=[[1], [2], [3], [4], [0, 5]])

BETON_POMPASI = C([
    _zemin(),  # 0 yol
    r(20,120,150,40,4),  # 1 şasi
    r(130,90,50,50,4) + r(140,98,30,18,2),  # 2 kabin, cam
    cizgi('M60,120 L40,60 L120,30 L170,50') + cizgi('M66,120 L46,62 M124,34 L174,54'),  # 3 katlanır bom
    r(170,50,6,60,2) + e(173,116,8,4),  # 4 sarkan hortum
    r(30,100,40,20,3),  # 5 pompa
    _teker(46,170,14) + _teker(90,170,14) + _teker(150,170,14),  # 6 tekerlekler
    cizgi('M10,120 L0,170 M170,120 L196,170'),  # 7 destek ayakları
], adimlar=[[1], [2], [6], [5], [3, 4], [7, 0]])

SU_TAKSISI = C([
    deniz(160, 6),  # 0 su
    p('M20,130 L180,130 L164,166 L36,166 Z'),  # 1 tekne gövdesi
    r(56,90,80,40,6),  # 2 kabin
    ''.join(r(x, 98, 16, 16, 3) for x in (64, 88, 112)),  # 3 yuvarlak pencereler
    r(70,72,52,16,4) + cizgi('M80,80 L112,80'),  # 4 taksi levhası
    c(160,118,10) + c(160,118,5),  # 5 can simidi
    cizgi('M0,182 C30,176 60,186 90,180'),  # 6 iz dalgası
], adimlar=[[1], [2], [3], [4], [5], [0, 6]])

YURUYEN_MERDIVEN = C([
    r(0,186,60,8) + r(140,40,60,8),  # 0 alt ve üst kat
    p('M40,186 L60,186 L160,48 L140,48 Z'),  # 1 merdiven gövdesi
    ''.join(cizgi(f'M{x},{y} l14,0 l0,-14') for x, y in [(56,176),(70,158),(84,140),(98,122),(112,104),(126,86),(140,68)]),  # 2 basamaklar
    cizgi('M30,150 L134,14') + cizgi('M70,186 L170,46'),  # 3 tırabzan
    r(10,150,10,36,2) + r(180,10,10,30,2),  # 4 alt ve üst lambalar
    p('M150,130 L170,130 L170,150 L150,150 Z') + cizgi('M156,140 l8,0 M160,136 l0,8'),  # 5 ok levhası
], adimlar=[[0], [1], [2], [3], [4, 5]])

ASANSOR = C([
    r(0,186,200,8),  # 0 zemin
    r(40,20,120,166,3),  # 1 duvar paneli
    r(56,50,88,136,2),  # 2 kapı çerçevesi
    r(60,54,40,132) + r(100,54,40,132),  # 3 iki kapı kanadı
    r(80,24,40,18,4) + c(90,33,4) + c(110,33,4),  # 4 kat göstergesi
    r(152,100,14,30,4) + c(159,108,4) + c(159,122,4),  # 5 düğmeler
    r(34,100,14,30,4) + c(41,108,4) + c(41,122,4),  # 6 öbür yandaki düğmeler
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

ITFAIYE_ISTASYONU = C([
    r(0,186,200,8),  # 0 zemin
    r(20,60,160,126,2),  # 1 bina
    p('M14,62 L100,20 L186,62 Z'),  # 2 çatı
    c(100,46,10) + cizgi('M100,40 L100,46 L106,46'),  # 3 saat
    r(36,100,56,86,3) + r(108,100,56,86,3),  # 4 iki büyük kapı
    ''.join(cizgi(f'M36,{y} L92,{y} M108,{y} L164,{y}') for y in (122, 144, 166)),  # 5 kapı çizgileri
    r(36,72,20,18,2) + r(144,72,20,18,2) + r(90,76,20,14,2),  # 6 pencereler, levha
], adimlar=[[1], [2], [4], [5], [6, 3], [0]])

BUZ_YELKENLISI = C([
    r(0,176,200,20) + cizgi('M20,186 l30,0 M120,190 l40,0'),  # 0 buzlu göl
    cizgi('M30,168 L180,168') + cizgi('M60,168 L40,178 M150,168 L170,178') + cizgi('M30,178 L60,178 M160,178 L190,178'),  # 1 kızak gövdesi, paten bıçakları
    r(80,150,50,16,6),  # 2 oturak
    cizgi('M104,150 L104,20'),  # 3 direk
    p('M108,24 L170,140 L108,140 Z'),  # 4 büyük yelken
    p('M100,40 L56,140 L100,140 Z'),  # 5 ön yelken
    p('M104,20 L120,14 L104,8 Z'),  # 6 bayrak
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

YOL_CIZGI_ARACI = C([
    r(0,176,200,20) + ''.join(r(x, 184, 24, 4) for x in (4, 44)),  # 0 yol ve yeni çizgiler
    r(70,110,110,50,4),  # 1 gövde
    r(140,80,40,40,4) + r(148,88,24,18,2),  # 2 kabin
    r(80,92,40,18,4) + cizgi('M100,92 L100,80') + e(100,78,10,4),  # 3 boya tankı
    cizgi('M76,150 L56,170') + r(46,168,20,8,2),  # 4 boya püskürtücü
    _teker(96,168,12) + _teker(160,168,12),  # 5 tekerlekler
    r(150,70,20,8,3),  # 6 tepe lambası
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

BISIKLET_PARKI = C([
    r(0,182,200,10),  # 0 kaldırım
    ''.join(cizgi(f'M{x},182 L{x},140 C{x},126 {x + 20},126 {x + 20},140 L{x + 20},182') for x in (20, 80, 140)),  # 1 park demirleri
    _teker(40,160,20) + _teker(86,160,20),  # 2 ilk bisikletin tekerleri
    cizgi('M40,160 L58,126 L86,160 M58,126 L72,126 L86,160 M54,118 L64,118 M72,126 L76,114 L84,114'),  # 3 kadro, sele, gidon
    _teker(120,160,20) + _teker(166,160,20),  # 4 ikinci bisikletin tekerleri
    cizgi('M120,160 L138,126 L166,160 M138,126 L152,126 L166,160 M134,118 L144,118 M152,126 L156,114 L164,114'),  # 5 ikinci kadro
    r(70,104,20,14,3) + cizgi('M70,104 l4,-6 l12,0 l4,6'),  # 6 sepet
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

KANOLU_ARABA = C([
    _zemin(),  # 0 yol
    p('M20,150 L20,124 C20,114 40,110 56,110 L70,86 L140,86 L160,110 C176,110 184,120 184,134 L184,150 Z'),  # 1 araba gövdesi
    r(76,92,28,18,2) + r(110,92,26,18,2),  # 2 camlar
    cizgi('M60,86 L60,78 M150,86 L150,78') + r(50,74,110,4,2),  # 3 tavan bagajı
    p('M30,64 C60,58 150,58 182,64 C150,74 60,74 30,64 Z') + cizgi('M60,64 L150,64'),  # 4 kano
    _teker(54,154,16) + _teker(150,154,16),  # 5 tekerlekler
    r(176,124,10,8,3) + r(16,124,8,8,3),  # 6 farlar
], adimlar=[[1], [2], [5], [3], [4], [6, 0]])

# ================= Meyve ve sebze =================

DURIAN = C([
    cizgi('M0,184 L200,184'),  # 0 masa
    e(100,120,60,56),  # 1 iri meyve
    ''.join(ucgen(100 + 50 * dx, 120 + 46 * dy, 6, 12) for dx, dy in
            [(-0.8,-0.6),(-0.3,-0.9),(0.3,-0.9),(0.8,-0.6),(-1,0),(1,0),(-0.8,0.6),(0.8,0.6),(0,0),(-0.4,0.3),(0.4,0.3),(0,-0.45)]),  # 2 dikenler
    r(96,56,8,16,3),  # 3 sap
    p('M140,184 C140,150 190,150 190,184 Z') + e(165,166,12,9),  # 4 açılmış dilim, içi
], adimlar=[[1], [3], [2], [4, 0]])

MANGOSTAN = C([
    cizgi('M10,184 L190,184'),  # 0 tabak
    c(70,124,40),  # 1 bütün mangostan
    ''.join(e(70 + 14 * dx, 86 + 4 * abs(dx), 8, 5, 30 * dx) for dx in (-1.5, -0.5, 0.5, 1.5)),  # 2 yaprak taç
    c(146,146,30),  # 3 yarım kabuk
    ''.join(e(146 + 12 * dx, 146 + 12 * dy, 9, 9) for dx, dy in [(-0.7,-0.5),(0.7,-0.5),(-0.7,0.6),(0.7,0.6),(0,0)]),  # 4 beyaz dilimler
    r(66,74,8,10,2),  # 5 sap
], adimlar=[[1], [5, 2], [3], [4], [0]])

SEBZE_PIZZASI = C([
    c(100,104,86),  # 0 tahta
    c(100,104,74),  # 1 hamur
    c(100,104,64),  # 2 sos
    cizgi('M100,40 L100,168 M36,104 L164,104 M55,59 L145,149 M145,59 L55,149'),  # 3 dilim çizgileri
    ayna(c(76,74,9) + c(62,122,9) + c(84,146,9)),  # 4 domates dilimleri
    ayna(p('M70,94 l6,-8 l6,8 Z') + p('M86,128 l6,-8 l6,8 Z')),  # 5 biber parçaları
    ayna(c(90,82,4) + c(72,104,4) + c(90,124,4)),  # 6 zeytinler
], adimlar=[[0], [1], [2], [3], [4], [5, 6]])

MEYVELI_TART = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    p('M24,120 L40,170 L160,170 L176,120 Z') + ''.join(cizgi(f'M{x},124 L{x + (x - 100) * 0.1},168') for x in (40, 60, 80, 100, 120, 140, 160)),  # 1 tırtıklı tart kabı
    e(100,120,78,22),  # 2 krema
    ayna(c(56,116,10) + c(80,108,10) + c(70,126,8)),  # 3 çilekler
    c(100,112,12) + c(100,112,6),  # 4 ortadaki kivi
    ayna(c(90,128,5) + c(128 - 28,100,5)),  # 5 yaban mersinleri
    ayna(e(36,116,8,4,-20)),  # 6 nane yaprakları
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

PATLICAN_TARLASI = C([
    cizgi('M0,186 L200,186') + cizgi('M0,170 C40,164 160,164 200,170'),  # 0 toprak sıraları
    cizgi('M40,186 L40,100 M100,186 L100,90 M160,186 L160,100'),  # 1 saplar
    ''.join(e(x + dx, y, 18, 10, 30 if dx > 0 else -30) for x, y in [(40,120),(100,110),(160,120)] for dx in (-14, 14)),  # 2 yapraklar
    ''.join(p(f'M{x},{y} C{x - 18},{y + 10} {x - 16},{y + 50} {x},{y + 50} C{x + 16},{y + 50} {x + 18},{y + 10} {x},{y} Z') for x, y in [(40,130),(100,122),(160,130)]),  # 3 patlıcanlar
    ''.join(p(f'M{x - 10},{y + 4} L{x},{y - 6} L{x + 10},{y + 4} Z') for x, y in [(40,130),(100,122),(160,130)]),  # 4 çanaklar
    c(170,30,14) + cizgi('M170,8 l0,-6 M188,16 l5,-4 M152,16 l-5,-4'),  # 5 güneş
], adimlar=[[1], [2], [3], [4], [0, 5]])

KURU_MEYVE_KASESI = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    p('M30,110 C30,170 170,170 170,110 Z') + r(80,166,40,10,3),  # 1 kase
    ayna(e(56,106,12,8) + e(86,98,12,8)),  # 2 kayısı kuruları
    ayna(c(72,88,7) + c(96,82,6)),  # 3 üzüm ve dut kuruları
    e(100,92,10,6) + cizgi('M92,92 l16,0'),  # 4 ortadaki incir
    ayna(e(44,140,6,3,-20) + e(70,146,6,3,20)),  # 5 kase deseni
], adimlar=[[1], [2], [3], [4], [5, 0]])

BIBER_SAKSISI = C([
    cizgi('M0,186 L200,186'),  # 0 raf
    p('M64,140 L136,140 L126,186 L74,186 Z') + r(58,132,84,12,3),  # 1 saksı
    cizgi('M100,132 L100,60') + ayna(cizgi('M100,110 L70,90 M100,84 L74,64')),  # 2 saplar
    ayna(e(64,86,14,7,-30) + e(70,58,12,6,-20)),  # 3 yapraklar
    ayna(p('M70,92 C62,100 62,124 70,130 C78,124 78,100 70,92 Z') + p('M80,66 C74,74 74,92 80,96 C86,92 86,74 80,66 Z')),  # 4 sarkan biberler
    p('M100,60 C94,46 106,46 100,60 Z') + c(100,44,6),  # 5 tepe çiçeği
], adimlar=[[1], [2], [3], [4], [5, 0]])

SEBZE_CANTASI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M40,100 L160,100 L150,186 L50,186 Z') + cizgi('M70,100 C70,60 130,60 130,100'),  # 1 file çanta, sap
    ''.join(cizgi(f'M{x},100 L{x + 6},186') for x in range(60, 150, 18)) + cizgi('M46,130 L154,130 M48,160 L152,160'),  # 2 file desen
    p('M60,100 C50,60 70,30 80,20 C84,50 80,80 70,100 Z') + p('M76,24 l-6,-12 M80,22 l4,-12'),  # 3 pırasa
    c(110,90,16) + cizgi('M110,74 l0,-8'),  # 4 domates
    p('M136,98 L144,40 L152,98 Z') + p('M144,40 l-8,-12 M144,40 l8,-12'),  # 5 havuç
], adimlar=[[1], [2], [3], [4], [5, 0]])

KARPUZ_KAYIGI = C([
    deniz(168, 6),  # 0 su
    p('M20,120 C40,170 160,170 180,120 Z'),  # 1 yarım karpuz kayık
    p('M30,122 C48,156 152,156 170,122 Z'),  # 2 kırmızı içi
    ''.join(e(x, 136, 3, 5) for x in (60, 80, 100, 120, 140)),  # 3 çekirdekler
    cizgi('M100,120 L100,30'),  # 4 direk
    p('M104,34 L160,100 L104,100 Z'),  # 5 kavun dilimi yelken
    p('M100,30 L116,24 L100,18 Z'),  # 6 bayrak
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

AVOKADO_IKIZLERI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M56,40 C30,40 20,110 26,150 C32,184 84,184 90,150 C96,110 84,40 56,40 Z'),  # 1 sol yarım
    c(58,136,20),  # 2 sol çekirdek
    p('M144,40 C118,40 108,110 114,150 C120,184 172,184 178,150 C184,110 172,40 144,40 Z'),  # 3 sağ yarım
    e(146,136,20,20),  # 4 sağ boşluk
    nokta(50,92,3) + nokta(66,92,3) + cizgi('M50,104 Q58,110 66,104'),  # 5 sol yüz
    nokta(138,92,3) + nokta(154,92,3) + cizgi('M138,104 Q146,110 154,104'),  # 6 sağ yüz
    cizgi('M90,130 C100,124 104,124 114,130'),  # 7 el ele
], adimlar=[[1], [2], [3], [4], [5, 6], [7, 0]])

# ================= Dinozor meslekleri =================

KURYE_DINOZOR = C([
    _zemin(),  # 0 kaldırım
    r(150,110,46,80,2) + r(162,124,20,30,2) + c(176,142,2),  # 1 ev kapısı
    *_d(-6,70,0.66),  # 2–7 dinozor
    r(80,120,46,36,3) + cizgi('M80,132 L126,132 M103,120 L103,156'),  # 8 koli
    p('M70,94 C70,82 100,80 102,92 Z') + r(66,92,40,5,2),  # 9 kep
])

ORGUCU_DINOZOR = C([
    _zemin(),  # 0 zemin
    r(130,130,60,10,4) + r(136,140,8,50,2) + r(176,140,8,50,2),  # 1 tabure
    *_d(-6,70,0.66),  # 2–7 dinozor
    cizgi('M70,140 L110,104 M84,144 L120,112'),  # 8 şişler
    p('M86,130 C86,150 120,154 126,136 L110,118 Z') + cizgi('M94,136 l20,4 M96,144 l20,2'),  # 9 örülen atkı
    c(160,118,12) + cizgi('M150,112 C156,120 166,114 170,122') + cizgi('M126,136 C140,150 150,130 160,130'),  # 10 yumak, ip
])

PAMUK_SEKERCI_DINOZOR = C([
    _zemin(),  # 0 zemin
    r(120,110,70,60,3) + _teker(136,176,10) + _teker(176,176,10) + p('M114,80 L196,80 L190,100 L120,100 Z'),  # 1 tezgâh arabası, tente
    *_d(-6,70,0.66),  # 2–7 dinozor
    c(146,118,10) + c(174,118,10) + cizgi('M146,128 L146,140 M174,128 L174,140'),  # 8 tezgâhtaki pamuk şekerler
    c(112,84,16) + c(102,76,8) + c(122,74,8) + cizgi('M110,100 L96,132'),  # 9 elindeki pamuk şeker
])

FENER_BEKCISI_DINOZOR = C([
    deniz(184, 4),  # 0 deniz
    p('M140,184 L150,60 L180,60 L190,184 Z') + cizgi('M144,140 L186,140 M146,100 L184,100'),  # 1 deniz feneri kulesi
    r(142,40,46,20,3) + p('M140,40 L165,20 L190,40 Z'),  # 2 fener odası, çatı
    *_d(-8,70,0.66),  # 3–8 dinozor
    r(76,116,18,24,4) + cizgi('M80,116 C80,104 90,104 90,116') + c(85,128,4),  # 9 elindeki el feneri
    cizgi('M188,48 L200,40 M188,52 L200,56'),  # 10 ışık
])

TUBACI_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(-10,70,0.66),  # 1–6 dinozor
    p('M84,150 C70,150 70,120 90,116 L100,60 C110,48 136,46 140,56 C130,62 116,62 110,66 L104,120 C120,124 118,150 100,150 Z'),  # 7 tuba
    c(124,56,14),  # 8 geniş ağız
    cizgi('M150,40 l0,-14 l10,4 M150,40 a4,3 0 1 1 -1,0 M176,60 l0,-14 l10,4 M176,60 a4,3 0 1 1 -1,0'),  # 9 notalar
])

CIM_BICEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + ''.join(cizgi(f'M{x},188 l3,-10 l3,10') for x in range(120, 200, 12)),  # 0 uzun ve biçilmiş çimen
    *_d(-6,66,0.66),  # 1–6 dinozor
    cizgi('M92,120 L130,160'),  # 7 sap
    r(120,156,54,22,4) + _teker(130,182,6) + _teker(166,182,6),  # 8 çim biçme makinesi
    c(30,30,12) + cizgi('M30,10 l0,-6 M46,20 l5,-4'),  # 9 güneş
])

YAPRAK_TOPLAYAN_DINOZOR = C([
    _zemin(),  # 0 zemin
    cizgi('M180,190 L180,60') + c(176,50,28),  # 1 ağaç
    *_d(-6,70,0.66),  # 2–7 dinozor
    cizgi('M90,120 L136,182') + ''.join(cizgi(f'M{x},184 l8,-8') for x in (124, 130, 136, 142)),  # 8 tırmık
    ''.join(e(x, y, 7, 4, a) for x, y, a in [(150,184,20),(162,180,-30),(144,176,40),(110,40,10),(130,60,-30)]),  # 9 yapraklar
])

KABIN_GOREVLISI_DINOZOR = C([
    r(0,180,200,10),  # 0 koridor
    r(130,60,70,120,4) + ''.join(r(140, y, 50, 14, 3) for y in (80, 110, 140)),  # 1 koltuk sırası
    *_d(-8,62,0.66),  # 2–7 dinozor
    p('M72,94 C72,82 100,82 100,94 Z') + r(68,92,36,5,2),  # 8 şapka
    r(90,120,40,8,2) + r(96,102,10,18,2) + r(112,106,10,14,2),  # 9 bardaklı tepsi
])

KUS_GOZLEMCISI_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 çayır
    cizgi('M170,188 L170,90 M170,120 L196,104') + c(170,80,24),  # 1 ağaç
    *_d(-6,70,0.66),  # 2–7 dinozor
    r(70,82,14,20,4) + r(88,82,14,20,4) + cizgi('M84,90 L88,90'),  # 8 dürbün
    p('M150,60 L160,50 L170,60 L162,58 Z') + p('M120,30 C126,24 134,24 140,30 C134,28 126,28 120,30 Z'),  # 9 kuşlar
])

HOKEYCI_DINOZOR = C([
    r(0,180,200,16) + cizgi('M140,180 L140,196'),  # 0 buz pisti
    r(160,120,36,60,2) + ''.join(cizgi(f'M{x},120 L{x},180') for x in (168, 178, 188)) + cizgi('M160,140 L196,140 M160,160 L196,160'),  # 1 kale ağı
    *_d(-10,64,0.66),  # 2–7 dinozor
    cizgi('M82,120 L110,172 L136,172'),  # 8 hokey sopası
    e(146,176,8,3),  # 9 disk
])

# ================= Çiçekler =================

EDELVAYS = C([
    p('M0,196 L0,170 L40,150 L80,166 L120,148 L160,166 L200,150 L200,196 Z'),  # 0 kayalık
    cizgi('M100,170 L100,96') + ayna(cizgi('M100,150 L76,130')),  # 1 sap, dallar
    ayna(e(78,136,10,4,-30)),  # 2 tüylü yapraklar
    ''.join(e(100 + 30 * dx, 80 + 30 * dy, 16, 8, a) for dx, dy, a in [(0,-1,90),(0.87,-0.5,30),(0.87,0.5,-30),(0,1,90),(-0.87,0.5,30),(-0.87,-0.5,-30)]),  # 3 yıldız biçimli taç yapraklar
    c(100,80,14) + ayna(c(94,74,3) + c(94,86,3)) + c(100,80,3),  # 4 ortadaki küçük çiçekler
], adimlar=[[3], [4], [1], [2], [0]])

HUSNUYUSUF = C([
    cizgi('M0,188 L200,188'),  # 0 toprak
    cizgi('M60,188 L60,90 M100,188 L100,70 M140,188 L140,96'),  # 1 saplar
    ''.join(e(x + dx, 160, 14, 4, 20 if dx > 0 else -20) for x in (60, 100, 140) for dx in (-12, 12)),  # 2 dar yapraklar
    ''.join(c(cx + 14 * dx, cy + 14 * dy, 9) for cx, cy in [(60,90),(100,70),(140,96)]
            for dx, dy in [(0,0),(1,0),(-1,0),(0.5,-0.9),(-0.5,-0.9),(0.5,0.9),(-0.5,0.9)]),  # 3 küme çiçekler
    ''.join(nokta(cx, cy, 3) for cx, cy in [(60,90),(100,70),(140,96)]),  # 4 göbekler
], adimlar=[[1], [2], [3], [4], [0]])

DEVE_TABANI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M64,150 L136,150 L128,188 L72,188 Z') + r(58,142,84,12,3),  # 1 saksı
    cizgi('M100,142 L60,70 M100,142 L140,60 M100,142 L100,40'),  # 2 saplar
    p('M60,70 C20,60 18,110 50,118 C70,112 74,84 60,70 Z') + cizgi('M60,74 L44,110'),  # 3 sol yaprak
    p('M140,60 C180,50 186,104 152,112 C132,106 126,76 140,60 Z') + cizgi('M140,64 L156,106'),  # 4 sağ yaprak
    p('M100,40 C70,30 66,80 100,86 C134,80 130,30 100,40 Z') + cizgi('M100,42 L100,84'),  # 5 üst yaprak
    e(40,92,6,3,30) + e(56,100,5,3) + e(160,84,6,3,-30) + e(84,60,5,3) + e(118,64,5,3),  # 6 yapraktaki delikler
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

ALOE = C([
    cizgi('M0,188 L200,188'),  # 0 raf
    p('M60,140 L140,140 L132,188 L68,188 Z') + r(54,132,92,12,3),  # 1 saksı
    p('M96,132 L100,30 L104,132 Z'),  # 2 orta yaprak
    ayna(p('M92,132 C70,100 60,70 56,50 C72,72 90,100 98,132 Z')),  # 3 yan yapraklar
    ayna(p('M88,134 C60,120 40,100 30,84 C50,96 70,112 92,130 Z')),  # 4 dış yapraklar
    ayna(cizgi('M62,58 l-4,2 M70,76 l-4,2 M42,92 l-2,4')),  # 5 diken kenarlar
], adimlar=[[1], [2], [3], [4], [5, 0]])

BONSAI = C([
    cizgi('M0,184 L200,184'),  # 0 masa
    r(40,156,120,24,4) + r(50,180,10,6) + r(140,180,10,6),  # 1 sığ saksı
    p('M96,156 C90,130 110,120 100,100 C94,90 110,84 120,76 L126,82 C116,90 106,96 112,108 C120,124 104,134 108,156 Z'),  # 2 kıvrık gövde
    c(66,84,26) + c(104,60,28) + c(146,78,24),  # 3 yaprak bulutları
    cizgi('M108,104 L74,90 M118,80 L140,80'),  # 4 dallar
    c(150,166,5) + c(60,168,4),  # 5 çakıl taşları
], adimlar=[[1], [2], [4], [3], [5, 0]])

SINEKKAPAN = C([
    cizgi('M0,188 L200,188'),  # 0 toprak
    p('M70,150 L130,150 L122,188 L78,188 Z') + r(64,142,72,12,3),  # 1 saksı
    cizgi('M100,142 L60,90 M100,142 L140,84 M100,142 L100,70'),  # 2 saplar
    ''.join(p(f'M{x - 20},{y} C{x - 20},{y - 24} {x + 20},{y - 24} {x + 20},{y} Z') + p(f'M{x - 20},{y} C{x - 20},{y + 20} {x + 20},{y + 20} {x + 20},{y} Z') for x, y in [(60,86),(140,80),(100,64)]),  # 3 ağız gibi kapanlar
    ''.join(cizgi(f'M{x - 18},{y} ' + ' '.join(f'l3,-6 l3,6' for _ in range(6))) for x, y in [(60,86),(140,80),(100,64)]),  # 4 kirpik dişler
    e(160,40,6,3) + c(152,38,3) + cizgi('M160,36 l4,-6 M164,38 l6,-4'),  # 5 sinek
], adimlar=[[1], [2], [3], [4], [5, 0]])

CICEKLI_KEDI = C([
    cizgi('M0,188 L200,188') + cicek5(20,176,0.45) + cicek5(180,176,0.45),  # 0 çimen, çiçekler
    p('M140,160 C170,160 186,130 172,110 C176,134 160,146 140,146 Z'),  # 1 kuyruk
    e(104,150,40,32),  # 2 gövde
    p('M70,86 L66,56 L88,74 Z') + p('M130,86 L134,56 L112,74 Z'),  # 3 kulaklar
    c(100,96,30),  # 4 baş
    nokta(88,94,3) + nokta(112,94,3) + p('M96,104 L104,104 L100,108 Z') + cizgi('M100,108 l0,4 M84,106 l-18,-2 M116,106 l18,-2'),  # 5 yüz
    cicek5(84,66,0.45) + cicek5(100,62,0.5) + cicek5(116,66,0.45),  # 6 çiçek tacı
    e(84,180,10,6) + e(122,180,10,6),  # 7 patiler
], adimlar=[[4], [3], [5], [2], [1, 7], [6, 0]])

TOHUM_PAKETI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    r(50,30,100,140,4),  # 1 paket
    r(50,30,100,14,2) + cizgi('M50,44 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l6,-6 l6,6 l2,-2'),  # 2 tırtıklı ağız
    r(64,60,72,70,6),  # 3 resim çerçevesi
    cicek5(100,92,1.1),  # 4 paketteki çiçek
    ayna(e(76,150,6,4) + e(90,158,6,4)) + e(100,150,6,4),  # 5 tohumlar
], adimlar=[[1], [2], [3], [4], [5, 0]])

CICEKLI_KURBAGA = C([
    deniz(176, 4),  # 0 gölet
    e(100,166,70,14),  # 1 nilüfer yaprağı
    e(100,136,42,30),  # 2 gövde
    c(76,96,16) + c(124,96,16) + nokta(76,96,6) + nokta(124,96,6),  # 3 çıkık gözler
    p('M70,126 C80,142 120,142 130,126'),  # 4 kocaman gülümseme
    e(70,164,14,6) + e(130,164,14,6),  # 5 arka ayaklar
    cicek5(100,82,0.55) + cicek5(150,150,0.6),  # 6 başında ve yaprakta çiçek
], adimlar=[[2], [3], [4], [5], [1], [6, 0]])

DIKEY_BAHCE = C([
    r(0,188,200,6),  # 0 zemin
    r(30,10,140,178,3),  # 1 duvar panosu
    ''.join(r(44, y, 112, 30, 6) for y in (24, 78, 132)),  # 2 cepler
    ''.join(cicek5(x, 26, 0.5) for x in (64, 100, 136)),  # 3 üst sıradaki çiçekler
    ''.join(e(x, 80, 10, 6, 20) + e(x + 12, 76, 10, 6, -20) for x in (56, 96, 136)),  # 4 orta sıradaki yapraklar
    ''.join(c(x, 132, 9) + cizgi(f'M{x},123 l0,-6') for x in (64, 100, 136)),  # 5 alt sıradaki çilekler
    cizgi('M172,40 C184,60 190,90 180,110') + e(180,112,6,4),  # 6 sulama hortumu
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])


YENI = {
    'beluga': BELUGA, 'gnu': GNU, 'deniz-inegi': DENIZ_INEGI, 'akbaba': AKBABA, 'albatros': ALBATROS,
    'oklu-kirpi': OKLU_KIRPI, 'ucan-sincap': UCAN_SINCAP, 'cekic-baligi': CEKIC_BALIGI, 'ibibik': IBIBIK,
    'sinsila': SINSILA,
    'kardan-tilki': KARDAN_TILKI, 'kardan-koala': KARDAN_KOALA, 'kayakci-kedi': KAYAKCI_KEDI,
    'kizakli-sincap': KIZAKLI_SINCAP, 'karli-otobus-duragi': KARLI_OTOBUS_DURAGI, 'karli-tramvay': KARLI_TRAMVAY,
    'kar-tanesi-yakalayan-cocuk': KAR_TANESI_YAKALAYAN_COCUK, 'kutup-ayisi-yavrusu': KUTUP_AYISI_YAVRUSU,
    'karli-agac-evi': KARLI_AGAC_EVI, 'kar-botlu-ordek': KAR_BOTLU_ORDEK,
    'tek-tekerlekli-bisiklet': TEK_TEKERLEKLI_BISIKLET, 'beton-pompasi': BETON_POMPASI, 'su-taksisi': SU_TAKSISI,
    'yuruyen-merdiven': YURUYEN_MERDIVEN, 'asansor': ASANSOR, 'itfaiye-istasyonu': ITFAIYE_ISTASYONU,
    'buz-yelkenlisi': BUZ_YELKENLISI, 'yol-cizgi-araci': YOL_CIZGI_ARACI, 'bisiklet-parki': BISIKLET_PARKI,
    'kanolu-araba': KANOLU_ARABA,
    'durian': DURIAN, 'mangostan': MANGOSTAN, 'sebze-pizzasi': SEBZE_PIZZASI, 'meyveli-tart': MEYVELI_TART,
    'patlican-tarlasi': PATLICAN_TARLASI, 'kuru-meyve-kasesi': KURU_MEYVE_KASESI, 'biber-saksisi': BIBER_SAKSISI,
    'sebze-cantasi': SEBZE_CANTASI, 'karpuz-kayigi': KARPUZ_KAYIGI, 'avokado-ikizleri': AVOKADO_IKIZLERI,
    'kurye-dinozor': KURYE_DINOZOR, 'orgucu-dinozor': ORGUCU_DINOZOR, 'pamuk-sekerci-dinozor': PAMUK_SEKERCI_DINOZOR,
    'fener-bekcisi-dinozor': FENER_BEKCISI_DINOZOR, 'tubaci-dinozor': TUBACI_DINOZOR,
    'cim-bicen-dinozor': CIM_BICEN_DINOZOR, 'yaprak-toplayan-dinozor': YAPRAK_TOPLAYAN_DINOZOR,
    'kabin-gorevlisi-dinozor': KABIN_GOREVLISI_DINOZOR, 'kus-gozlemcisi-dinozor': KUS_GOZLEMCISI_DINOZOR,
    'hokeyci-dinozor': HOKEYCI_DINOZOR,
    'edelvays': EDELVAYS, 'husnuyusuf': HUSNUYUSUF, 'deve-tabani': DEVE_TABANI, 'aloe': ALOE, 'bonsai': BONSAI,
    'sinekkapan': SINEKKAPAN, 'cicekli-kedi': CICEKLI_KEDI, 'tohum-paketi': TOHUM_PAKETI,
    'cicekli-kurbaga': CICEKLI_KURBAGA, 'dikey-bahce': DIKEY_BAHCE,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
