"""Parti 29 (1 Ocak 2027): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim4 import g
from etkinlik_cizim9 import _d
from etkinlik_cizim20 import _kar, _teker, _karli_yer
from etkinlik_cizim27 import _yer, _yol, _bulut, _cicek, _kabin, _cam, _dalgali, _gunes
from etkinlik_cizim28 import _cim, _yaprak


def _balik(x, y, s=1.0, a=0):
    return g(x, y, p('M-30,0 C-14,-12 14,-12 30,0 C14,12 -14,12 -30,0 Z') + p('M-30,0 L-44,-10 L-42,10 Z')
             + nokta(20, -2, 2) + cizgi('M12,-6 C16,0 16,4 12,6 M-12,-3 L6,-3'), s, a)


def _can(x, y):
    return cizgi(f'M{x},{y} l0,6') + p(f'M{x - 6},{y + 16} C{x - 6},{y + 6} {x + 6},{y + 6} {x + 6},{y + 16} L{x + 8},{y + 18} L{x - 8},{y + 18} Z')


def _kosmos(x, y, s=1.0):
    yap = ''.join(f'<g transform="rotate({i * 45})">' + p('M0,0 L-6,-20 L-3,-24 L0,-21 L3,-24 L6,-20 Z') + '</g>' for i in range(8))
    return g(x, y, yap + c(0, 0, 6), s)


def _kume(x, y, s=0.32):
    return ''.join(_cicek(x + dx, y + dy, s) for dx, dy in [(0, -8), (-8, 2), (8, 2), (0, 8)])


def _kalp(x, y, s=1.0, a=0):
    return g(x, y, p('M0,8 C-14,-10 -30,6 0,28 C30,6 14,-10 0,8 Z'), s, a)


def _dalya(x, y, s=1.0):
    dis = ''.join(f'<g transform="rotate({i * 30})">' + p('M-5,-8 L0,-24 L5,-8 Z') + '</g>' for i in range(12))
    ic = ''.join(f'<g transform="rotate({i * 30 + 15})">' + p('M-4,-5 L0,-15 L4,-5 Z') + '</g>' for i in range(12))
    return g(x, y, dis + ic + c(0, 0, 5), s)


def _fusya(x, y, s=1.0):
    return g(x, y, p('M0,0 L-14,-6 L-4,6 Z') + p('M0,0 L14,-6 L4,6 Z') + p('M-7,4 C-9,14 -7,22 0,24 C7,22 9,14 7,4 Z')
             + cizgi('M-2,24 l-3,10 M2,24 l3,10 M0,24 l0,12'), s)


def _krokus(x, y, s=1.0):
    return g(x, y, p('M0,40 C-16,26 -20,0 -10,-14 C-4,0 0,12 0,40 Z') + p('M0,40 C16,26 20,0 10,-14 C4,0 0,12 0,40 Z')
             + p('M0,40 C-6,16 -6,-4 0,-18 C6,-4 6,16 0,40 Z') + cizgi('M0,10 l-7,-18 M0,10 l0,-20 M0,10 l7,-18'), s)


def _yildiz(x, y, R):
    return cokgen(yildiz(x, y, R, R * 0.45))


# ================= Hayvanlar =================

SAZ_KEDISI = C([
    cizgi('M0,186 L200,186 M150,186 C150,150 154,120 150,80 M170,186 C172,150 168,120 174,90 M186,186 C186,160 190,130 186,110')
    + e(150, 74, 4, 12) + e(174, 84, 4, 12) + e(186, 104, 3, 10),  # 0 yer, sazlar
    p('M56,150 C34,150 20,136 22,116 C28,130 40,140 58,142 Z') + cizgi('M26,128 l6,-4 M34,138 l6,-4'),  # 1 kuyruk
    r(66, 150, 12, 36, 5) + r(108, 150, 12, 36, 5),  # 2 bacaklar
    e(92, 140, 40, 22),  # 3 gövde
    c(128, 104, 20),  # 4 baş
    p('M114,92 L112,66 L126,86 Z') + p('M134,86 L146,64 L146,92 Z') + cizgi('M112,66 l-2,-6 M146,64 l2,-6'),  # 5 püsküllü kulaklar
    nokta(121, 102, 2.5) + nokta(136, 102, 2.5) + p('M125,110 l3,4 l3,-4 Z')
    + cizgi('M128,114 l0,4 M118,112 l-14,-2 M118,116 l-14,2 M138,112 l14,-2 M138,116 l14,2'),  # 6 yüz, bıyıklar
], adimlar=[[3], [4], [5], [2], [1], [6], [0]])

BAL_PORSUGU = C([
    cizgi('M0,186 L200,186') + p('M4,186 C4,154 44,154 44,186 Z') + cizgi('M170,186 C166,170 172,160 180,152 M186,186 C186,172 192,164 198,160'),  # 0 yer, yuva, otlar
    r(58, 160, 16, 24, 6) + r(104, 160, 16, 24, 6),  # 1 bacaklar
    e(90, 142, 50, 32),  # 2 tıknaz gövde
    c(136, 124, 22),  # 3 baş
    c(124, 102, 7) + c(148, 104, 7),  # 4 kulaklar
    e(154, 130, 9, 7),  # 5 geniş burun
    nokta(138, 118, 2.5) + nokta(150, 120, 2) + cizgi('M144,142 q6,4 12,0'),  # 6 gözler, ağız
    p('M50,124 C70,104 120,100 150,112 L148,120 C120,110 76,114 52,132 Z'),  # 7 sırtındaki açık şerit
])

KIZIL_IBIS = C([
    _dalgali(170),  # 0 su
    cizgi('M96,128 L94,172 M108,128 L114,172'),  # 1 bacaklar
    e(100, 116, 34, 18, -10),  # 2 gövde
    p('M78,112 C92,98 118,100 126,114 C106,124 88,122 78,112 Z'),  # 3 kanat
    p('M124,108 C136,96 136,80 130,70 L140,66 C148,80 146,100 132,114 Z'),  # 4 boyun
    c(136, 62, 10),  # 5 baş
    p('M144,58 C162,62 174,78 174,98 L170,98 C168,82 158,70 144,66 Z') + nokta(136, 60, 2),  # 6 kıvrık gaga, göz
    p('M68,114 L52,106 L54,124 Z'),  # 7 kuyruk
    cizgi('M20,176 q6,-6 12,0 M150,180 q6,-6 12,0'),  # 8 dalgacıklar
])

DEV_KALAMAR = C([
    cizgi('M0,190 C60,184 140,184 200,190') + ayna(c(30, 40, 5) + c(40, 62, 3) + c(24, 80, 4)),  # 0 dip, kabarcıklar
    ayna(p('M100,20 L66,52 L100,58 Z')),  # 1 yüzgeçler
    ayna(p('M84,120 C70,150 50,160 40,186 L46,188 C56,166 76,152 90,124 Z')),  # 2 uzun kollar
    ayna(cizgi('M92,124 C88,150 80,160 84,180 M86,122 C76,140 66,150 62,168')) + cizgi('M100,126 C100,150 98,166 100,184'),  # 3 kısa kollar
    p('M100,14 C120,40 124,80 118,120 L82,120 C76,80 80,40 100,14 Z'),  # 4 gövde
    e(100, 124, 20, 10),  # 5 baş
    ayna(c(88, 112, 6) + nokta(88, 112, 2.5)),  # 6 gözler
    ayna(c(92, 60, 3) + c(94, 86, 3)) + c(100, 40, 3),  # 7 benekler
])

KERKENEZ = C([
    cizgi('M0,188 L200,188') + r(90, 140, 20, 48, 2) + cizgi('M150,188 C150,170 160,160 170,150'),  # 0 yer, direk
    p('M92,120 L80,168 L104,168 L104,120 Z') + cizgi('M84,160 l18,0'),  # 1 kuyruk
    e(100, 100, 22, 32),  # 2 gövde
    p('M82,78 C66,100 72,130 92,140 C92,120 90,96 82,78 Z'),  # 3 kanat
    c(104, 64, 16),  # 4 baş
    p('M116,62 L128,68 L116,72 Z') + nokta(108, 60, 2.5) + cizgi('M104,70 l-2,10'),  # 5 gaga, göz, bıyık çizgisi
    cizgi('M96,130 l-4,10 M106,130 l4,10'),  # 6 pençeler
    c(96, 96, 2) + c(104, 106, 2) + c(98, 116, 2) + c(110, 92, 2) + c(108, 118, 2),  # 7 benekler
], adimlar=[[2], [4], [5], [3], [1], [6], [7], [0]])

GUGUK_KUSU = C([
    cizgi('M10,150 C80,140 140,156 196,146') + _yaprak(30, 150, 18, -30) + _yaprak(176, 146, 18, 20),  # 0 dal, yapraklar
    p('M60,120 L16,150 L24,160 L66,132 Z'),  # 1 uzun kuyruk
    e(96, 118, 40, 20, -14),  # 2 gövde
    p('M70,116 C82,98 110,98 122,110 C104,122 84,124 70,116 Z'),  # 3 kanat
    cizgi('M86,130 l8,-2 M98,132 l8,-2 M110,128 l8,-2'),  # 4 karın çizgileri
    c(134, 92, 15),  # 5 baş
    p('M148,90 L162,94 L148,96 Z') + nokta(138, 88, 2.5),  # 6 gaga, göz
    cizgi('M92,136 l-2,12 M104,136 l0,12'),  # 7 ayaklar
], adimlar=[[2], [5], [6], [1], [3], [4], [7], [0]])

TOY_KUSU = C([
    _cim(186),  # 0 çayır
    cizgi('M92,150 L88,184 M112,150 L116,184'),  # 1 bacaklar
    e(100, 130, 48, 26),  # 2 gövde
    p('M56,124 C70,104 120,102 140,118 C110,128 80,132 56,124 Z') + cizgi('M74,118 l8,4 M90,112 l8,6 M106,112 l8,6'),  # 3 sırt tüyleri
    p('M54,126 L32,114 L34,138 Z'),  # 4 kuyruk
    p('M130,118 C134,96 138,80 140,66 L152,66 C150,84 148,104 146,122 Z'),  # 5 boyun
    c(146, 60, 12),  # 6 baş
    p('M156,58 L168,62 L156,64 Z') + nokta(148, 56, 2) + cizgi('M150,68 l8,10 M146,68 l2,12'),  # 7 gaga, göz, bıyıklar
], adimlar=[[2], [5], [6], [7], [4], [3], [1], [0]])

SARDALYA = C([
    cizgi('M0,188 C60,182 140,190 200,184 M20,188 C16,170 24,160 18,146 M180,186 C186,170 178,160 184,148'),  # 0 dip, yosunlar
    _balik(100, 104, 1.6),  # 1 büyük sardalya
    _balik(64, 48, 1.0),  # 2 üstteki sardalya
    _balik(150, 156, 1.0),  # 3 alttaki sardalya
    _balik(46, 152, 0.8),  # 4 küçük sardalya
    c(160, 60, 4) + c(168, 44, 3) + c(176, 30, 2),  # 5 kabarcıklar
])

SEKER_PLANORU = C([
    r(0, 172, 200, 10, 4),  # 0 dal
    ayna(e(70, 58, 14, 16, -20)),  # 1 kulaklar
    ayna(e(71, 59, 7, 9, -20)),  # 2 kulak içleri
    e(100, 140, 34, 32) + ayna(cizgi('M70,128 C60,144 62,160 72,168')),  # 3 gövde, uçma zarı
    c(100, 84, 30),  # 4 baş
    ayna(c(86, 80, 10) + nokta(86, 80, 4)),  # 5 iri gözler
    c(100, 98, 4) + cizgi('M92,106 q8,6 16,0 M100,54 L100,70'),  # 6 burun, ağız, baş çizgisi
    ayna(c(82, 166, 6)),  # 7 patiler
])

MERSIN_BALIGI = C([
    p('M0,180 C60,172 140,176 200,182 L200,196 L0,196 Z') + c(40, 182, 6) + c(170, 184, 5),  # 0 dip, taşlar
    p('M34,110 L6,86 L14,110 L10,128 Z'),  # 1 kuyruk
    p('M30,110 C60,90 120,84 160,96 C178,102 192,110 198,116 C186,124 176,132 160,132 C120,136 60,130 30,110 Z'),  # 2 uzun gövde, sivri burun
    ''.join(p(f'M{x},{y} l5,-8 l5,8 Z') for x, y in [(54, 100), (74, 94), (94, 91), (114, 90), (134, 92)]),  # 3 sırt pulları
    p('M110,130 L100,146 L124,132 Z') + p('M60,124 L54,140 L74,128 Z'),  # 4 yüzgeçler
    nokta(170, 110, 2.5) + cizgi('M174,126 l-2,10 M182,124 l0,10 M188,120 l2,8'),  # 5 göz, bıyıklar
    ''.join(c(x, 114, 2) for x in (60, 80, 100, 120, 140)),  # 6 yan benekler
    c(120, 50, 5) + c(130, 34, 4) + c(138, 20, 3),  # 7 kabarcıklar
])

# ================= Kış =================

KARLI_KAFE = C([
    _karli_yer(186),  # 0 karlı yer
    r(30, 90, 140, 96, 2),  # 1 bina
    p('M22,92 L100,50 L178,92 Z'),  # 2 çatı
    p('M40,82 L100,50 L160,82 C140,78 124,86 100,78 C76,86 60,78 40,82 Z'),  # 3 çatıdaki kar
    r(140, 44, 14, 30) + cizgi('M147,40 C140,30 154,24 146,14'),  # 4 baca, duman
    r(44, 126, 60, 40, 3) + r(52, 146, 14, 14, 3) + r(80, 146, 14, 14, 3) + cizgi('M59,142 C55,136 63,134 59,128 M87,142 C83,136 91,134 87,128'),  # 5 vitrin, dumanı tüten fincanlar
    r(120, 122, 32, 64, 3) + c(146, 156, 2),  # 6 kapı
    p('M40,114 L108,114 L104,124 L44,124 Z') + cizgi('M56,114 l-2,10 M72,114 l0,10 M88,114 l2,10'),  # 7 tente
    e(100, 100, 22, 8) + r(93, 96, 12, 9, 2) + cizgi('M105,98 C110,98 110,103 105,103'),  # 8 fincanlı tabela
    _kar((14, 40), (186, 50), (60, 30)),  # 9 kar taneleri
])

KARLI_HASTANE = C([
    _yer(),  # 0 karlı zemin
    r(40, 70, 120, 116, 2),  # 1 ana bina
    ayna(r(10, 110, 32, 76, 2)),  # 2 yan binalar
    ayna(p('M8,110 C20,102 34,102 44,110 Z')) + p('M36,72 C70,60 130,60 164,72 L164,76 L36,76 Z'),  # 3 çatılardaki kar
    r(80, 38, 40, 30, 4) + p('M96,44 L104,44 L104,49 L110,49 L110,57 L104,57 L104,62 L96,62 L96,57 L90,57 L90,49 L96,49 Z'),  # 4 artı işaretli tabela
    ayna(r(52, 84, 16, 14, 2) + r(52, 110, 16, 14, 2) + r(18, 124, 14, 12, 2)) + r(92, 84, 16, 14, 2),  # 5 pencereler
    r(84, 144, 32, 42, 2) + cizgi('M100,144 L100,186'),  # 6 kapı
    p('M76,140 L124,140 L120,132 L80,132 Z'),  # 7 sundurma
    ayna(_kar((20, 40), (56, 20))),  # 8 kar taneleri
])

KARLI_MUZE = C([
    _yer(),  # 0 karlı zemin
    r(30, 100, 140, 86),  # 1 bina
    p('M60,100 C60,50 140,50 140,100 Z'),  # 2 kubbe
    p('M72,70 C88,54 112,54 128,70 C112,64 88,64 72,70 Z') + p('M26,100 C60,94 140,94 174,100 L174,106 L26,106 Z'),  # 3 kubbe ve damdaki kar
    r(96, 38, 8, 14) + c(100, 36, 4),  # 4 tepe
    ayna(p('M42,170 L42,130 C42,118 62,118 62,130 L62,170 Z')),  # 5 kemerli pencereler
    ayna(r(72, 128, 8, 58)),  # 6 sütunlar
    p('M86,186 L86,140 C86,124 114,124 114,140 L114,186 Z'),  # 7 kapı
    ayna(_kar((14, 40), (30, 70))),  # 8 kar taneleri
])

KARLI_ECZANE = C([
    _yer(),  # 0 karlı zemin
    r(36, 80, 128, 106, 2),  # 1 bina
    p('M30,80 C60,68 140,68 170,80 L170,86 L30,86 Z'),  # 2 damdaki kar
    r(60, 92, 80, 22, 4) + g(100, 103, r(-18, -6, 36, 12, 6) + cizgi('M0,-6 L0,6')),  # 3 ilaç kapsülü tabelası
    ayna(r(46, 126, 38, 36, 3) + cizgi('M46,144 L84,144')),  # 4 raflı vitrinler
    r(88, 124, 24, 62, 2) + c(106, 156, 2),  # 5 kapı
    ayna(r(52, 130, 8, 12, 2) + r(66, 128, 8, 14, 2) + c(56, 154, 4) + c(74, 154, 4)),  # 6 şişeler, kavanozlar
    ayna(_kar((16, 30), (40, 56))),  # 7 kar taneleri
])

KARLI_MARKET = C([
    _karli_yer(186),  # 0 karlı yer
    r(20, 90, 160, 96, 2),  # 1 bina
    p('M14,90 C50,78 150,78 186,90 L186,96 L14,96 Z'),  # 2 damdaki kar
    r(40, 56, 120, 28, 4) + cizgi('M84,62 L90,62 L96,76 L114,76 L118,66 L92,66') + c(98, 79, 2) + c(112, 79, 2),  # 3 sepet işaretli tabela
    p('M24,104 L176,104 L170,118 L30,118 Z') + cizgi('M50,104 l-2,14 M76,104 l0,14 M102,104 l0,14 M128,104 l0,14 M154,104 l2,14'),  # 4 çizgili tente
    r(30, 124, 90, 50, 3) + cizgi('M30,142 L120,142 M30,158 L120,158') + c(44, 136, 4) + c(60, 136, 4) + r(80, 130, 8, 12) + c(100, 152, 4) + r(50, 146, 10, 12),  # 5 raflı vitrin
    r(130, 124, 40, 62, 2) + cizgi('M150,124 L150,186'),  # 6 otomatik kapı
    _kar((20, 40), (184, 40), (110, 30)),  # 7 kar taneleri
])

KARLI_SU_DEGIRMENI = C([
    _karli_yer(186),  # 0 karlı yer
    p('M0,170 C30,164 60,176 100,170 L100,186 L0,186 Z'),  # 1 dere
    r(90, 90, 96, 96, 2),  # 2 taş bina
    p('M82,92 L138,52 L194,92 Z'),  # 3 çatı
    p('M96,82 L138,52 L180,82 C164,78 150,86 138,78 C124,86 110,78 96,82 Z'),  # 4 çatıdaki kar
    c(60, 130, 40),  # 5 su çarkı
    c(60, 130, 28) + c(60, 130, 8) + cizgi('M60,102 L60,158 M32,130 L88,130 M40,110 L80,150 M80,110 L40,150'),  # 6 çark kolları
    r(120, 130, 30, 56, 3) + r(160, 110, 18, 18, 2),  # 7 kapı, pencere
    _kar((20, 40), (110, 30), (190, 120)),  # 8 kar taneleri
])

KAYAKCI_SINCAP = C([
    p('M0,150 L200,196 L0,196 Z'),  # 0 karlı yamaç
    g(100, 174, r(-56, -3, 112, 6, 3), 1, 13),  # 1 kayaklar
    p('M76,130 C40,124 30,84 48,60 C62,80 58,102 80,118 Z'),  # 2 kabarık kuyruk
    e(94, 136, 22, 26, 10),  # 3 gövde
    cizgi('M88,158 L84,168 M104,158 L108,176'),  # 4 bacaklar
    c(110, 100, 18),  # 5 baş
    p('M100,86 L98,70 L110,82 Z') + p('M116,84 L122,68 L126,86 Z'),  # 6 kulaklar
    nokta(114, 98, 2.5) + nokta(122, 100, 2.5) + c(127, 106, 3) + cizgi('M116,110 q5,4 10,0'),  # 7 yüz
    r(94, 114, 30, 8, 3) + p('M98,118 L88,134 L96,136 L104,120 Z'),  # 8 atkı
    cizgi('M76,140 L60,178 M122,134 L140,174') + c(62, 174, 3) + c(138, 170, 3),  # 9 batonlar
    _kar((160, 40), (40, 30), (180, 90)),  # 10 kar taneleri
], adimlar=[[3], [5], [6], [2], [7], [8], [4, 1], [9], [0, 10]])

KIZAKLI_ZURAFA = C([
    _karli_yer(186),  # 0 karlı yer
    r(40, 154, 110, 12, 3) + cizgi('M30,176 L160,176 C176,176 180,166 176,160 M50,166 L50,176 M136,166 L136,176'),  # 1 kızak
    e(90, 140, 40, 18),  # 2 gövde
    p('M110,136 L120,60 L136,62 L126,136 Z'),  # 3 boyun
    e(134, 50, 18, 11, -10),  # 4 baş
    cizgi('M128,40 l-2,-12 M138,38 l2,-12') + c(126, 27, 3) + c(140, 25, 3),  # 5 boynuzcuklar
    p('M120,44 L106,40 L116,50 Z') + nokta(138, 46, 2.5) + nokta(148, 54, 1.5),  # 6 kulak, göz, burun
    c(80, 136, 5) + c(98, 144, 5) + c(120, 100, 4) + c(122, 120, 4) + c(66, 146, 4),  # 7 benekler
    r(108, 118, 28, 8, 3) + p('M110,122 L94,112 L92,122 Z'),  # 8 atkı
    cizgi('M176,160 C184,150 190,146 196,144') + _kar((30, 40), (70, 60), (180, 100)),  # 9 ip, kar taneleri
])

PATENCI_KIRPI = C([
    e(100, 180, 96, 14) + cizgi('M30,182 l20,-2 M140,184 l20,-2'),  # 0 buz
    p('M60,130 L54,112 L66,114 L64,96 L76,102 L80,84 L90,94 L98,80 L104,92 L114,84 L116,98 L128,94 L124,108 L134,110 L126,124 Z'),  # 1 dikenler
    e(96, 124, 36, 28),  # 2 gövde
    p('M118,108 C134,110 146,118 150,128 C140,136 126,138 116,134 Z'),  # 3 yüz
    c(150, 128, 3) + nokta(132, 118, 2.5),  # 4 burun, göz
    cizgi('M86,150 L84,164 M106,150 L110,162'),  # 5 bacaklar
    r(72, 164, 24, 6, 3) + cizgi('M72,172 L98,172') + r(98, 162, 24, 6, 3) + cizgi('M98,170 L124,170'),  # 6 patenler
    cizgi('M80,124 L56,110 M120,136 L146,148'),  # 7 açık kollar
    p('M84,96 C86,78 110,76 116,92 Z') + c(100, 76, 5),  # 8 bere
    _kar((30, 40), (170, 40), (40, 90)),  # 9 kar taneleri
])

KARDAN_TIMSAH = C([
    _karli_yer(186),  # 0 karlı yer
    p('M20,170 C10,160 14,150 30,154 L50,160 Z'),  # 1 kuyruk
    e(80, 162, 44, 20),  # 2 gövde
    p('M116,150 L186,150 C194,150 194,170 186,170 L116,172 Z'),  # 3 uzun ağız
    c(130, 144, 8) + c(146, 144, 8) + nokta(130, 144, 3) + nokta(146, 144, 3),  # 4 gözler
    cizgi('M130,160 l4,4 l4,-4 l4,4 l4,-4 l4,4 l4,-4 l4,4 l4,-4 l4,4 l4,-4'),  # 5 dişler
    e(60, 180, 8, 6) + e(100, 180, 8, 6),  # 6 ayaklar
    r(124, 128, 30, 6, 2) + r(130, 106, 18, 24, 2),  # 7 şapka
    r(106, 146, 12, 28, 3),  # 8 atkı
    c(70, 156, 3) + c(86, 158, 3) + _kar((40, 60), (100, 40), (170, 70)),  # 9 düğmeler, kar taneleri
], adimlar=[[2], [3], [4], [5], [1], [6], [7], [8], [0, 9]])

# ================= Taşıtlar =================

AGAC_KESME_MAKINESI = C([
    cizgi('M0,186 L200,186') + c(14, 178, 8) + c(30, 178, 8) + c(22, 166, 8),  # 0 yer, kütükler
    r(60, 120, 100, 40, 4),  # 1 gövde
    _kabin(110, 74, 48, 46),  # 2 kabin
    _cam(116, 82),  # 3 cam
    ''.join(_teker(x, 168, 16) for x in (76, 112, 146)),  # 4 tekerler
    p('M70,120 L40,70 L48,66 L78,116 Z') + p('M40,70 L24,100 L32,104 L48,74 Z'),  # 5 vinç kolu
    r(14, 100, 24, 18, 3),  # 6 kesme başlığı
    r(4, 116, 52, 12, 6) + c(8, 122, 5),  # 7 tutulan kütük
    p('M176,120 L186,80 L196,120 Z') + cizgi('M186,120 L186,130'),  # 8 ağaç
])

PULLUKLU_TRAKTOR = C([
    cizgi('M0,186 L200,186 M0,178 C20,174 40,182 60,178 C80,174 100,182 120,178'),  # 0 sürülmüş tarla
    r(70, 120, 80, 30, 4),  # 1 gövde
    r(110, 76, 40, 44, 3) + r(104, 70, 52, 8, 3),  # 2 kabin, tavan
    r(116, 82, 28, 24, 2),  # 3 cam
    _teker(120, 160, 26),  # 4 büyük teker
    _teker(172, 170, 16),  # 5 ön teker
    r(150, 120, 30, 28, 3) + r(164, 98, 6, 22),  # 6 motor kaputu, egzoz
    cizgi('M70,140 L34,152') + p('M10,176 C18,160 30,150 38,150 L42,160 C30,164 22,172 20,180 Z'),  # 7 pulluk
    cizgi('M30,40 q6,-6 12,0 q6,-6 12,0 M70,30 q5,-5 10,0 q5,-5 10,0'),  # 8 kuşlar
])

HAYVAN_TASIYICI = C([
    _yol(186),  # 0 yol
    r(10, 162, 184, 8, 2),  # 1 şasi
    r(14, 80, 120, 82, 4),  # 2 römork
    r(24, 92, 30, 20, 3) + r(64, 92, 30, 20, 3) + r(104, 92, 22, 20, 3),  # 3 pencereler
    c(39, 104, 8) + e(30, 98, 4, 3) + e(48, 98, 4, 3) + _bulut(79, 102, 8, 8) + c(115, 104, 7) + e(115, 107, 4, 3),  # 4 inek, koyun, domuz
    cizgi('M14,124 L134,124 M14,140 L134,140 M14,152 L134,152'),  # 5 çıtalar
    _kabin(134, 100, 56, 62),  # 6 kabin
    _cam(142, 108),  # 7 cam
    _teker(40, 172, 14) + _teker(100, 172, 14) + _teker(166, 172, 14),  # 8 tekerler
])

CAM_TASIYICI = C([
    _yol(186),  # 0 yol
    r(10, 150, 170, 12, 2),  # 1 şasi
    p('M34,150 L74,64 L86,64 L126,150 L114,150 L80,78 L46,150 Z'),  # 2 A sehpası
    p('M20,146 L62,62 L70,66 L30,148 Z') + cizgi('M34,130 L52,94'),  # 3 sol cam levha
    p('M140,146 L98,62 L90,66 L130,148 Z') + cizgi('M126,130 L108,94'),  # 4 sağ cam levha
    _kabin(134, 86, 56, 64),  # 5 kabin
    _cam(142, 94),  # 6 cam
    _teker(40, 170, 14) + _teker(100, 170, 14) + _teker(164, 170, 14),  # 7 tekerler
])

KABLO_MAKARASI_KAMYONU = C([
    _yol(186),  # 0 yol
    r(10, 152, 184, 8, 2),  # 1 şasi
    r(10, 140, 124, 12, 2),  # 2 kasa
    p('M40,140 L62,104 L68,108 L50,140 Z') + p('M100,140 L78,104 L72,108 L90,140 Z'),  # 3 makara ayakları
    c(70, 100, 36),  # 4 makara
    c(70, 100, 26) + c(70, 100, 10),  # 5 sarılı kablo
    cizgi('M104,110 C120,116 128,130 122,150'),  # 6 sarkan kablo ucu
    _kabin(136, 94, 56, 58),  # 7 kabin
    _cam(144, 102),  # 8 cam
    _teker(36, 166, 14) + _teker(96, 166, 14) + _teker(166, 166, 14),  # 9 tekerler
])

MINI_EKSKAVATOR = C([
    cizgi('M0,186 L200,186') + p('M128,186 C138,160 170,156 192,186 Z'),  # 0 yer, toprak yığını
    r(20, 160, 90, 22, 11) + c(34, 171, 6) + c(96, 171, 6) + c(56, 171, 4) + c(76, 171, 4),  # 1 paletler
    r(30, 128, 70, 32, 6),  # 2 gövde
    p('M44,128 L44,78 L86,78 L92,128 Z'),  # 3 kabin
    p('M52,86 L80,86 L84,118 L52,118 Z'),  # 4 cam
    p('M92,126 L130,70 L140,76 L100,134 Z'),  # 5 bom
    p('M130,70 L158,120 L150,124 L124,78 Z'),  # 6 kol
    p('M150,118 L170,124 L164,146 L146,140 Z') + cizgi('M150,142 l-2,6 M158,144 l-2,6'),  # 7 kova
    p('M4,150 L18,150 L18,182 L4,182 Z'),  # 8 ön bıçak
], adimlar=[[1], [2], [3], [4], [5], [6], [7], [0, 8]])

SONDAJ_KAMYONU = C([
    cizgi('M0,186 L200,186') + e(40, 186, 14, 4) + c(170, 182, 4) + c(184, 184, 3),  # 0 yer, delik, taşlar
    r(30, 150, 150, 10, 2),  # 1 şasi
    r(32, 30, 18, 120, 2) + cizgi('M32,40 L50,56 L32,72 L50,88 L32,104 L50,120 L32,136'),  # 2 sondaj kulesi
    p('M36,150 L46,150 L44,178 L41,186 L38,178 Z'),  # 3 matkap
    r(56, 110, 70, 40, 3) + cizgi('M66,120 l0,20 M76,120 l0,20 M86,120 l0,20'),  # 4 motor
    r(60, 98, 60, 6, 3) + r(64, 92, 52, 6, 3),  # 5 borular
    _kabin(130, 100, 56, 50),  # 6 kabin
    _cam(138, 108),  # 7 cam
    _teker(70, 166, 14) + _teker(110, 166, 14) + _teker(166, 166, 14),  # 8 tekerler
])

BOB_KIZAGI = C([
    p('M0,164 C60,154 140,174 200,154 L200,196 L0,196 Z') + cizgi('M0,176 C60,166 140,186 200,166'),  # 0 buz pisti
    cizgi('M30,158 L180,158 C188,158 192,154 192,150 M50,152 L50,158 M160,152 L160,158'),  # 1 kızak ayakları
    p('M24,150 C20,130 40,116 70,116 L160,116 C180,116 190,126 190,140 C190,148 184,152 176,152 L30,152 Z'),  # 2 kızak gövdesi
    c(76, 108, 12) + c(106, 106, 12) + c(136, 106, 12),  # 3 kasklar
    ''.join(p(f'M{x},102 L{x + 12},102 L{x + 12},110 L{x},110 Z') for x in (76, 106, 136)),  # 4 vizörler
    c(60, 134, 10) + cizgi('M90,130 L170,130 M90,140 L170,140'),  # 5 yuvarlak amblem, şeritler
    cizgi('M0,110 L14,110 M0,124 L10,124 M4,96 L18,96'),  # 6 hız çizgileri
    _kar((60, 40), (150, 40), (110, 60)),  # 7 kar taneleri
])

PANKARTLI_UCAK = C([
    _bulut(170, 170, 16) + _bulut(120, 184, 10),  # 0 bulutlar
    p('M94,98 L74,132 L106,132 L124,98 Z'),  # 1 kanat
    p('M40,90 C40,80 60,76 90,76 L150,80 C170,82 178,88 178,94 C178,100 170,104 150,104 L60,104 C48,104 40,98 40,90 Z'),  # 2 gövde
    c(150, 90, 4) + c(164, 90, 4),  # 3 pencereler
    p('M40,92 L20,64 L34,64 L54,86 Z') + p('M36,96 L12,100 L36,104 Z'),  # 4 kuyruk
    c(180, 92, 6) + cizgi('M184,72 L184,112'),  # 5 pervane
    p('M104,76 C108,64 124,64 128,76 Z'),  # 6 kokpit
    cizgi('M120,104 L116,120 M140,104 L144,120') + _teker(116, 122, 6) + _teker(144, 122, 6),  # 7 tekerler
    cizgi('M36,102 L20,146') + p('M14,146 L110,146 C106,156 114,164 110,174 L14,174 C18,164 10,156 14,146 Z'),  # 8 pankart
], adimlar=[[2], [1], [4], [5], [6], [3], [7], [0, 8]])

HENDEK_KAZICI = C([
    cizgi('M0,186 L200,186') + e(150, 180, 20, 8) + e(186, 182, 14, 6),  # 0 yer, toprak
    r(20, 156, 90, 26, 12) + c(34, 169, 6) + c(96, 169, 6),  # 1 paletler
    r(24, 116, 80, 40, 4),  # 2 gövde
    r(30, 74, 40, 42, 3),  # 3 kabin
    r(36, 80, 28, 24, 2),  # 4 cam
    p('M104,130 L170,178 L160,188 L96,142 Z') + cizgi('M110,140 l-4,6 M124,150 l-4,6 M138,160 l-4,6 M152,170 l-4,6'),  # 5 zincirli kazıcı kol
    r(84, 96, 6, 20) + _bulut(88, 84, 6, 8),  # 6 egzoz, duman
    c(176, 160, 3) + c(184, 150, 3) + c(168, 152, 2),  # 7 sıçrayan toprak
])

# ================= Baharat ve tahıllar =================

KIMYON = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    cizgi('M150,176 L150,80 M150,110 L128,86 M150,110 L172,82 M150,80 L150,60'),  # 1 saplar
    ''.join(c(x, y, 3) for x, y in [(150, 56), (144, 60), (156, 60), (126, 82), (120, 86), (132, 86), (174, 78), (168, 82), (180, 82)]),  # 2 şemsiye çiçekler
    cizgi('M150,150 l-14,-10 M150,150 l14,-12 M150,130 l-10,-8 M150,130 l10,-8'),  # 3 ince yapraklar
    p('M20,130 L100,130 C100,160 80,176 60,176 C40,176 20,160 20,130 Z'),  # 4 kâse
    p('M24,130 C40,112 80,112 96,130 Z') + ''.join(e(x, y, 4, 1.6, 30) for x, y in [(44, 122), (60, 118), (76, 124), (54, 126)]),  # 5 kimyon yığını
    e(110, 170, 5, 2, 30) + e(124, 168, 5, 2, -20) + e(116, 160, 5, 2, 70),  # 6 dökülen taneler
])

SAFRAN = C([
    cizgi('M0,180 L200,180'),  # 0 toprak
    cizgi('M40,180 C40,140 36,120 30,100 M60,180 C62,150 70,130 76,110 M92,180 C92,150 96,130 100,110'),  # 1 ince yapraklar
    _krokus(50, 86, 0.9),  # 2 büyük çiğdem
    _krokus(94, 100, 0.7),  # 3 küçük çiğdem
    cizgi('M50,122 L50,180 M94,126 L94,180'),  # 4 saplar
    r(140, 130, 40, 46, 6) + r(144, 120, 32, 12, 3),  # 5 kavanoz
    cizgi('M150,150 l6,-8 M160,156 l4,-10 M166,146 l6,-6'),  # 6 kavanozdaki safran telleri
])

CAVDAR = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    r(104, 176, 92, 10, 3),  # 1 tahta
    cizgi('M40,186 C44,140 46,100 50,40 M74,186 C76,140 80,110 86,50'),  # 2 saplar
    e(50, 48, 5, 22) + e(86, 58, 5, 22, 15) + cizgi('M46,30 l-6,-14 M54,30 l6,-14 M44,44 l-8,-10 M56,44 l8,-10 M82,40 l-4,-14 M92,42 l8,-12'),  # 3 kılçıklı başaklar
    p('M46,140 C30,130 24,116 26,104 C36,114 42,124 48,132 Z') + p('M76,150 C90,140 98,126 96,114 C86,124 80,134 76,142 Z'),  # 4 yapraklar
    p('M108,176 C108,136 192,136 192,176 Z') + cizgi('M124,156 l14,-10 M146,152 l14,-10 M168,156 l14,-10'),  # 5 çavdar ekmeği
])

KISNIS = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    p('M42,176 L52,130 L112,130 L122,176 Z') + r(46, 122, 72, 12, 3),  # 1 saksı
    cizgi('M82,122 L60,70 M82,122 L82,60 M82,122 L106,74 M82,122 L40,96 M82,122 L124,100'),  # 2 saplar
    ''.join(_bulut(x, y, 8, 6) for x, y in [(60, 66), (82, 56), (106, 70), (38, 92), (124, 96)]),  # 3 yuvarlak yapraklar
    e(160, 168, 30, 8),  # 4 tabak
    ''.join(c(x, y, 3) for x, y in [(148, 162), (156, 160), (164, 162), (172, 160), (152, 156), (168, 156), (160, 154)]),  # 5 kişniş tohumları
])

SUMAK = C([
    cizgi('M0,180 L200,180'),  # 0 masa
    cizgi('M20,120 C60,100 100,80 150,40'),  # 1 dal
    _yaprak(50, 106, 20, -60) + _yaprak(50, 106, 20, 60) + _yaprak(90, 86, 20, -70) + _yaprak(90, 86, 20, 40) + _yaprak(120, 64, 18, -80),  # 2 yapraklar
    p('M150,40 C138,60 140,90 154,110 C168,90 170,60 150,40 Z'),  # 3 sumak salkımı
    ''.join(c(x, y, 2.5) for x, y in [(150, 56), (146, 68), (156, 70), (150, 82), (158, 88), (146, 90), (152, 100)]),  # 4 taneler
    p('M60,150 L160,150 C160,170 140,180 110,180 C80,180 60,170 60,150 Z'),  # 5 kâse
    p('M66,150 C80,134 140,134 154,150 Z'),  # 6 toz sumak
    cizgi('M160,146 L186,122') + e(190, 118, 6, 4, -40),  # 7 kaşık
])

KAPARI = C([
    cizgi('M0,180 L200,180'),  # 0 masa
    ayna(cizgi('M30,180 C30,150 26,120 20,100') + _yaprak(28, 140, 14, 200) + _cicek(20, 94, 0.5, 4)),  # 1 kapari dalları
    r(60, 80, 80, 100, 12),  # 2 kavanoz
    r(56, 60, 88, 22, 4) + cizgi('M60,68 L140,68 M60,74 L140,74'),  # 3 kapak
    e(100, 140, 30, 20),  # 4 etiket
    ayna(c(74, 100, 6) + c(80, 164, 6) + c(72, 122, 5)) + c(100, 106, 6) + c(100, 166, 5),  # 5 kaparilar
    ayna(c(44, 172, 5) + c(54, 174, 4)),  # 6 dökülen kaparilar
])

KURU_DUT = C([
    cizgi('M0,40 C60,50 120,30 200,50'),  # 0 dal
    _yaprak(30, 44, 22, 100) + _yaprak(90, 42, 22, 80) + _yaprak(170, 46, 22, 110),  # 1 yapraklar
    e(60, 64, 6, 10) + e(120, 58, 6, 10) + e(146, 62, 6, 10) + cizgi('M60,46 L60,54 M120,40 L120,48 M146,46 L146,52'),  # 2 daldaki dutlar
    cizgi('M0,184 L200,184'),  # 3 masa
    p('M30,150 L170,150 C170,170 150,184 100,184 C50,184 30,170 30,150 Z'),  # 4 kâse
    ''.join(e(x, y, 9, 6, a) for x, y, a in [(56, 142, 10), (80, 138, -10), (104, 140, 20), (128, 140, -20), (148, 142, 10), (70, 126, 30), (96, 124, -20), (122, 126, 10)]),  # 5 kuru dutlar
    p('M150,176 L186,150 L190,154 L156,180 Z') + e(188, 146, 8, 5, -36),  # 6 tahta kaşık
])

MUSKAT = C([
    cizgi('M0,180 L200,180'),  # 0 masa
    e(70, 120, 40, 44),  # 1 ikiye bölünmüş meyve
    e(70, 122, 26, 30),  # 2 meyve içi
    c(70, 124, 18),  # 3 muskat tohumu
    cizgi('M56,110 C62,120 60,130 56,140 M70,104 C74,114 66,130 72,144 M84,110 C80,124 86,132 84,142'),  # 4 kırmızı ağ (muskat çiçeği)
    p('M140,70 L170,70 L180,176 L130,176 Z') + r(148, 50, 14, 22, 6),  # 5 rende
    ''.join(c(x, y, 2) for x, y in [(148, 90), (160, 90), (146, 110), (158, 110), (170, 110), (144, 130), (156, 130), (168, 130), (142, 150), (154, 150), (166, 150)]),  # 6 rende delikleri
    e(110, 172, 10, 8) + e(122, 174, 7, 5),  # 7 muskat parçaları
])

YENIBAHAR = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    cizgi('M0,40 C40,50 60,60 80,90'),  # 1 dal
    _yaprak(20, 44, 24, 80) + _yaprak(50, 54, 24, -30) + _yaprak(70, 72, 20, 40),  # 2 yapraklar
    ''.join(c(x, y, 5) for x, y in [(80, 96), (90, 100), (76, 106), (86, 110), (96, 110)]),  # 3 tane salkımı
    p('M100,130 L180,130 C180,160 160,176 140,176 C120,176 100,160 100,130 Z') + r(96, 124, 88, 10, 4),  # 4 havan
    p('M150,128 L176,70 L186,74 L160,130 Z') + c(181, 70, 7),  # 5 havan eli
    ''.join(c(x, y, 5) for x, y in [(30, 168), (44, 170), (56, 166), (38, 158)]),  # 6 dökülen taneler
])

KARABIBER = C([
    cizgi('M0,176 L200,176'),  # 0 masa
    cizgi('M0,30 C40,20 80,40 120,24'),  # 1 sarmaşık
    _kalp(30, 24, 0.8, 180) + _kalp(80, 32, 0.8, 170),  # 2 kalp yapraklar
    cizgi('M50,28 C48,50 50,70 48,90 M100,30 C102,50 98,70 100,86')
    + ''.join(c(x, y, 4) for x, y in [(48, 50), (50, 60), (48, 70), (50, 80), (48, 90), (100, 48), (98, 58), (100, 68), (98, 78), (100, 88)]),  # 3 sarkan tane salkımları
    p('M130,176 L136,90 C136,80 164,80 164,90 L170,176 Z'),  # 4 değirmen
    c(150, 76, 8) + r(140, 64, 20, 8, 3),  # 5 değirmen başı
    ''.join(c(x, y, 3) for x, y in [(60, 170), (72, 172), (84, 168), (96, 172)]),  # 6 dökülen taneler
])

# ================= Dinozorlar =================

ESNEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(140, 20, 52, 52, 3) + cizgi('M166,20 L166,72 M140,46 L192,46'),  # 0 zemin, pencere
    c(178, 33, 8),  # 1 dolunay
    *_d(-2, 62, 0.7),  # 2–7 dinozor
    e(106, 106, 6, 5) + cizgi('M112,92 l4,-4 M106,90 l0,-6'),  # 8 esneyen ağız
    c(160, 164, 16) + c(160, 136, 11) + c(151, 127, 4) + c(169, 127, 4) + nokta(156, 134, 1.5) + nokta(164, 134, 1.5),  # 9 oyuncak ayı
])

KIZAK_CEKEN_DINOZOR = C([
    _karli_yer(188),  # 0 karlı yer
    r(6, 160, 50, 10, 3) + cizgi('M6,178 L56,178 C62,178 64,172 60,168 M14,170 L14,178 M46,170 L46,178'),  # 1 kızak
    c(18, 152, 6) + c(30, 152, 6) + c(42, 152, 6) + c(24, 142, 6) + c(36, 142, 6),  # 2 kızaktaki odunlar
    *_d(60, 84, 0.58),  # 3–8 dinozor
    cizgi('M56,164 C80,170 100,150 126,140'),  # 9 ip
    _kar((20, 40), (60, 20), (180, 30)),  # 10 kar taneleri
])

BULMACA_COZEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(100, 138, 100, 8, 2) + cizgi('M108,146 L108,188 M192,146 L192,188'),  # 0 zemin, masa
    *_d(4, 82, 0.59),  # 1–6 dinozor
    r(124, 96, 50, 40, 2) + cizgi('M134,96 L134,136 M144,96 L144,136 M154,96 L154,136 M164,96 L164,136 M124,106 L174,106 M124,116 L174,116 M124,126 L174,126'),  # 7 bulmaca
    cizgi('M127,99 l4,4 M131,99 l-4,4 M147,109 l4,4 M151,109 l-4,4 M157,119 l4,4 M161,119 l-4,4'),  # 8 doldurulan kareler
    p('M112,130 L134,108 L138,112 L116,134 Z') + p('M112,130 L110,136 L116,134 Z'),  # 9 kalem
])

KAHVALTI_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(100, 138, 100, 8, 2) + cizgi('M108,146 L108,188 M192,146 L192,188'),  # 0 zemin, masa
    *_d(4, 82, 0.59),  # 1–6 dinozor
    e(146, 134, 20, 5) + e(146, 128, 9, 6) + c(146, 128, 3),  # 7 tabak, sahanda yumurta
    p('M172,138 L172,118 C172,110 192,110 192,118 L192,138 Z'),  # 8 kızarmış ekmek
    r(112, 118, 16, 20, 3) + cizgi('M128,124 C134,124 134,132 128,132'),  # 9 fincan
    _gunes(170, 40, 12),  # 10 güneş
])

SAKSI_DEGISTIREN_DINOZOR = C([
    _cim(188),  # 0 bahçe
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    p('M130,188 L124,150 L184,150 L178,188 Z') + r(120, 142, 68, 10, 3),  # 7 büyük saksı
    cizgi('M154,142 L154,96') + _yaprak(154, 116, 22, -40) + _yaprak(154, 108, 22, 220) + _yaprak(154, 98, 18, -100),  # 8 bitki
    c(140, 146, 2) + c(162, 144, 2) + c(172, 146, 2) + r(184, 176, 14, 12, 2),  # 9 toprak, küçük eski saksı
])

BEBEK_ARABASI_ITEN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 yol
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    p('M120,124 C120,96 150,92 164,110 L164,124 Z'),  # 7 araba tentesi
    p('M116,124 L190,124 C190,148 170,158 150,158 C130,158 116,148 116,124 Z'),  # 8 araba sepeti
    cizgi('M130,158 L130,168 M176,158 L176,168') + _teker(130, 176, 10) + _teker(176, 176, 10),  # 9 tekerler
    cizgi('M116,128 L102,112') + c(176, 116, 8) + nokta(179, 114, 1.5),  # 10 tutamak, bebek dinozor
])

AYNAYA_BAKAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    e(166, 110, 26, 44),  # 7 ayna çerçevesi
    e(166, 110, 20, 38),  # 8 ayna camı
    cizgi('M166,154 L166,186 M150,186 L182,186'),  # 9 ayak
    cizgi('M156,86 l10,-10 M160,98 l12,-12 M176,126 l4,-4'),  # 10 parıltılar
])

TAVSAN_BESLEYEN_DINOZOR = C([
    _cim(188),  # 0 çimen
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    r(150, 110, 46, 40, 2) + p('M144,112 L173,92 L200,112 Z') + cizgi('M160,120 L160,150 M186,120 L186,150'),  # 7 tavşan kulübesi
    e(160, 174, 16, 12) + c(176, 160, 9) + e(172, 144, 3, 10, -10) + e(182, 144, 3, 10, 10) + nokta(179, 158, 1.5),  # 8 tavşan
    p('M120,128 L146,136 L124,140 Z') + cizgi('M120,128 l-6,-6 M120,130 l-8,0'),  # 9 havuç
])

YILDIZ_SAYAN_DINOZOR = C([
    p('M0,170 C60,160 140,160 200,172 L200,196 L0,196 Z'),  # 0 tepe
    *_d(-2, 52, 0.66),  # 1–6 dinozor
    _yildiz(150, 30, 10) + _yildiz(180, 70, 7) + _yildiz(124, 14, 6) + _yildiz(40, 26, 7) + _yildiz(190, 18, 5),  # 7 yıldızlar
    r(156, 146, 20, 22, 3) + p('M154,146 L178,146 L166,134 Z') + c(166, 158, 4),  # 8 fener
    _yildiz(80, 18, 6) + cizgi('M72,24 L52,40'),  # 9 kayan yıldız
])

KAGIT_UCAK_ATAN_DINOZOR = C([
    _cim(188),  # 0 çimen
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    p('M140,60 L190,40 L160,76 Z') + p('M160,76 L162,60 L190,40 Z'),  # 7 kâğıt uçak
    cizgi('M112,100 C124,90 130,80 138,66'),  # 8 uçuş izi
    r(150, 150, 40, 8, 2) + cizgi('M156,158 L156,188 M184,158 L184,188') + r(154, 142, 32, 8, 1),  # 9 tabure, kâğıtlar
    _bulut(40, 28, 12),  # 10 bulut
])

# ================= Çiçekler =================

PENTAS = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M66,186 L58,140 L142,140 L134,186 Z') + r(54, 132, 92, 12, 3),  # 1 saksı
    ayna(cizgi('M92,132 C86,100 70,80 60,60 M96,132 C94,110 90,90 84,72')) + cizgi('M100,132 L100,50'),  # 2 saplar
    ayna(_yaprak(92, 112, 20, 200) + _yaprak(86, 94, 16, 220)),  # 3 yapraklar
    ayna(_kume(60, 56) + _kume(84, 66)) + _kume(100, 44),  # 4 çiçek kümeleri
])

CILEK_CICEGI = C([
    _yer(),  # 0 bahçe
    ayna(cizgi('M70,186 C70,150 60,110 50,84')) + cizgi('M100,186 L100,56'),  # 1 saplar
    ayna(cizgi('M66,150 l-12,-8 M66,150 l-10,4 M60,120 l-10,-10')) + cizgi('M100,140 l-12,-10 M100,140 l12,-10 M100,110 l-10,-8 M100,110 l10,-8'),  # 2 ince yapraklar
    ayna(_cicek(50, 78, 1.0)),  # 3 yan çiçekler
    _cicek(100, 48, 1.2),  # 4 ortadaki çiçek
    ayna(cizgi('M66,160 L40,166') + p('M40,160 C30,160 26,170 34,180 C38,184 42,184 46,180 C54,170 50,160 40,160 Z') + c(38, 168, 1) + c(44, 172, 1)),  # 5 çilekler
    ayna(e(18, 30, 8, 6, -30) + e(30, 30, 8, 6, 30) + cizgi('M24,24 L24,38')),  # 6 kelebekler
])

ASILI_SAKSI = C([
    cizgi('M100,0 L100,20 M100,20 L60,60 M100,20 L140,60'),  # 0 askı
    p('M56,60 L144,60 C144,90 124,100 100,100 C76,100 56,90 56,60 Z'),  # 1 saksı
    cizgi('M64,88 C50,110 40,130 36,150 M84,98 C80,120 74,140 70,160 M116,98 C120,120 126,140 130,156 M136,88 C150,110 160,130 164,150'),  # 2 sarkan dallar
    _yaprak(52, 110, 14, 120) + _yaprak(78, 122, 14, 60) + _yaprak(122, 120, 14, 120) + _yaprak(150, 112, 14, 60),  # 3 yapraklar
    _fusya(36, 150) + _fusya(70, 160) + _fusya(130, 156) + _fusya(164, 150),  # 4 küpe çiçekleri
    _fusya(100, 110, 0.8),  # 5 ortadaki çiçek
])

TERS_LALE = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    p('M90,186 C70,160 64,130 72,110 C84,130 92,160 96,186 Z') + p('M110,186 C130,160 136,130 128,110 C116,130 108,160 104,186 Z'),  # 1 alt yapraklar
    cizgi('M100,186 L100,60'),  # 2 uzun sap
    ''.join(g(100 + dx, 70, p('M-7,0 C-9,14 -6,26 0,28 C6,26 9,14 7,0 Z'), 1, a) for dx, a in [(-24, 20), (-12, 8), (0, 0), (12, -8), (24, -20)]),  # 3 sarkan çanlar
    ''.join(_yaprak(100, 60, 20, a) for a in (-60, -90, -120)),  # 4 tepedeki yaprak demeti
    _cicek(40, 170, 0.5) + _cicek(164, 172, 0.45),  # 5 yerdeki küçük çiçekler
], adimlar=[[2], [3], [4], [1], [5], [0]])

AGERAT = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    r(70, 140, 60, 46, 4) + r(64, 132, 72, 12, 3),  # 1 saksı
    ayna(cizgi('M96,132 C90,110 70,90 56,74')) + cizgi('M100,132 L100,44'),  # 2 saplar
    ayna(g(50, 110, p('M0,0 C-20,-20 -30,10 0,30 C30,10 20,-20 0,0 Z'), 1, -30)),  # 3 yapraklar
    ayna(_bulut(56, 66, 14, 9)) + _bulut(100, 36, 16, 10),  # 4 ponpon çiçekler
    ayna(_bulut(74, 96, 8, 7)),  # 5 küçük ponponlar
])

ELMA_CICEGI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    cizgi('M90,130 L70,80 M100,130 L120,70 M106,130 L100,100'),  # 1 saplar
    p('M80,186 C64,170 64,140 84,126 L116,126 C136,140 136,170 120,186 Z'),  # 2 vazo
    _yaprak(80, 110, 18, 200) + _yaprak(114, 104, 18, -20),  # 3 yapraklar
    _cicek(70, 76, 0.8) + _cicek(58, 92, 0.6) + _cicek(122, 68, 0.8) + _cicek(134, 84, 0.6),  # 4 çiçek salkımları
    _cicek(100, 100, 0.7) + e(90, 88, 3, 5) + e(112, 92, 3, 5),  # 5 ortadaki çiçek, tomurcuklar
    _cicek(36, 172, 0.5),  # 6 masaya düşen çiçek
])

CICEKLI_YUNUS = C([
    _dalgali(160),  # 0 deniz
    p('M40,120 L14,110 L22,128 L10,142 L42,132 Z'),  # 1 kuyruk
    p('M40,126 C60,80 130,60 170,80 C176,84 184,88 190,92 L172,98 C150,110 100,130 44,134 Z'),  # 2 gövde
    p('M100,78 L112,52 L124,76 Z') + p('M120,104 L110,126 L132,110 Z'),  # 3 yüzgeçler
    nokta(164, 84, 2.5) + cizgi('M172,96 q-6,4 -12,2'),  # 4 göz, gülümseme
    _cicek(140, 70, 0.38) + _cicek(154, 72, 0.38) + _cicek(166, 76, 0.34),  # 5 çiçek tacı
    c(40, 160, 4) + c(30, 150, 3) + _cicek(150, 176, 0.45),  # 6 damlalar, yüzen çiçek
])

CICEKLI_ASLAN = C([
    c(100, 100, 64),  # 0 yele
    ''.join(_cicek(100 + 70 * math.cos(math.radians(-90 + i * 36)), 100 + 70 * math.sin(math.radians(-90 + i * 36)), 0.7) for i in range(10)),  # 1 çiçek yele
    ayna(c(64, 58, 12)),  # 2 kulaklar
    c(100, 104, 44),  # 3 yüz
    ayna(c(84, 94, 5) + nokta(84, 94, 2.5)),  # 4 gözler
    ayna(e(92, 120, 10, 8)) + p('M92,108 L108,108 L100,116 Z'),  # 5 ağız bölgesi, burun
    ayna(cizgi('M100,116 C96,126 90,128 86,126 M80,118 l-16,-2 M80,124 l-16,2')),  # 6 ağız, bıyıklar
])

CICEKLI_TAVUK = C([
    _cim(186),  # 0 çimen
    p('M60,110 C40,90 44,70 58,64 C60,80 70,96 76,110 Z'),  # 1 kuyruk
    cizgi('M94,160 L92,184 M110,160 L112,184'),  # 2 bacaklar
    p('M60,120 C60,90 100,80 130,96 C150,110 146,150 110,162 C80,166 60,150 60,120 Z'),  # 3 gövde
    p('M76,124 C86,108 112,110 120,126 C104,138 84,136 76,124 Z'),  # 4 kanat
    c(136, 82, 16),  # 5 baş
    p('M126,68 C126,56 134,56 136,64 C138,54 146,56 146,66 Z') + e(146, 98, 4, 6),  # 6 ibik, gerdan
    p('M150,80 L162,84 L150,88 Z') + nokta(140, 78, 2.5),  # 7 gaga, göz
    _cicek(124, 64, 0.4) + _cicek(36, 170, 0.5) + _cicek(170, 172, 0.45),  # 8 çiçekler
    c(160, 184, 1.5) + c(168, 182, 1.5) + c(176, 184, 1.5),  # 9 yemler
], adimlar=[[3], [5], [6], [7], [4], [1], [2], [0, 8, 9]])

CICEKLI_HELIKOPTER = C([
    _bulut(40, 160, 18) + _bulut(170, 160, 16),  # 0 bulutlar
    p('M30,96 L110,92 L110,106 L30,102 Z') + c(28, 99, 4) + cizgi('M28,84 L28,114'),  # 1 kuyruk, kuyruk pervanesi
    p('M100,80 C100,70 120,64 150,64 C176,64 190,84 190,100 C190,116 176,124 150,124 L110,124 C100,124 96,116 96,104 Z'),  # 2 gövde
    p('M150,70 C170,70 182,84 184,98 L150,98 Z'),  # 3 cam
    r(138, 50, 8, 14, 2) + r(60, 44, 140, 6, 3),  # 4 pervane
    cizgi('M110,124 L106,140 M170,124 L174,140 M96,140 L186,140 C190,140 192,136 192,134'),  # 5 kızaklar
    _cicek(122, 104, 0.5) + _cicek(70, 99, 0.35) + _cicek(136, 84, 0.35),  # 6 çiçekler
])


YENI = {
    'saz-kedisi': SAZ_KEDISI, 'bal-porsugu': BAL_PORSUGU, 'kizil-ibis': KIZIL_IBIS, 'dev-kalamar': DEV_KALAMAR, 'kerkenez': KERKENEZ,
    'guguk-kusu': GUGUK_KUSU, 'toy-kusu': TOY_KUSU, 'sardalya': SARDALYA, 'seker-planoru': SEKER_PLANORU, 'mersin-baligi': MERSIN_BALIGI,
    'karli-kafe': KARLI_KAFE, 'karli-hastane': KARLI_HASTANE, 'karli-muze': KARLI_MUZE, 'karli-eczane': KARLI_ECZANE,
    'karli-market': KARLI_MARKET, 'karli-su-degirmeni': KARLI_SU_DEGIRMENI, 'kayakci-sincap': KAYAKCI_SINCAP,
    'kizakli-zurafa': KIZAKLI_ZURAFA, 'patenci-kirpi': PATENCI_KIRPI, 'kardan-timsah': KARDAN_TIMSAH,
    'agac-kesme-makinesi': AGAC_KESME_MAKINESI, 'pulluklu-traktor': PULLUKLU_TRAKTOR, 'hayvan-tasiyici': HAYVAN_TASIYICI,
    'cam-tasiyici': CAM_TASIYICI, 'kablo-makarasi-kamyonu': KABLO_MAKARASI_KAMYONU, 'mini-ekskavator': MINI_EKSKAVATOR,
    'sondaj-kamyonu': SONDAJ_KAMYONU, 'bob-kizagi': BOB_KIZAGI, 'pankartli-ucak': PANKARTLI_UCAK, 'hendek-kazici': HENDEK_KAZICI,
    'kimyon': KIMYON, 'safran': SAFRAN, 'cavdar': CAVDAR, 'kisnis': KISNIS, 'sumak': SUMAK, 'kapari': KAPARI,
    'kuru-dut': KURU_DUT, 'muskat': MUSKAT, 'yenibahar': YENIBAHAR, 'karabiber': KARABIBER,
    'esneyen-dinozor': ESNEYEN_DINOZOR, 'kizak-ceken-dinozor': KIZAK_CEKEN_DINOZOR,
    'bulmaca-cozen-dinozor': BULMACA_COZEN_DINOZOR, 'kahvalti-yapan-dinozor': KAHVALTI_YAPAN_DINOZOR,
    'saksi-degistiren-dinozor': SAKSI_DEGISTIREN_DINOZOR, 'bebek-arabasi-iten-dinozor': BEBEK_ARABASI_ITEN_DINOZOR,
    'aynaya-bakan-dinozor': AYNAYA_BAKAN_DINOZOR, 'tavsan-besleyen-dinozor': TAVSAN_BESLEYEN_DINOZOR,
    'yildiz-sayan-dinozor': YILDIZ_SAYAN_DINOZOR, 'kagit-ucak-atan-dinozor': KAGIT_UCAK_ATAN_DINOZOR,
    'pentas': PENTAS, 'cilek-cicegi': CILEK_CICEGI, 'asili-saksi': ASILI_SAKSI, 'ters-lale': TERS_LALE, 'agerat': AGERAT,
    'elma-cicegi': ELMA_CICEGI, 'cicekli-yunus': CICEKLI_YUNUS, 'cicekli-aslan': CICEKLI_ASLAN,
    'cicekli-tavuk': CICEKLI_TAVUK, 'cicekli-helikopter': CICEKLI_HELIKOPTER,
}
assert len(YENI) == 60, len(YENI)
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
