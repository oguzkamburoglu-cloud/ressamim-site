"""Parti 30 (2 Ocak 2027): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim4 import g
from etkinlik_cizim9 import _d
from etkinlik_cizim5 import ters
from etkinlik_cizim20 import _kar, _teker, _karli_yer
from etkinlik_cizim27 import _yer, _yol, _bulut, _cicek, _kabin, _cam, _dalgali, _gunes
from etkinlik_cizim28 import _cim, _yaprak


def _yildiz(x, y, R):
    return cokgen(yildiz(x, y, R, R * 0.45))


def _kus_govde(cx, cy, rx=36, ry=20, a=-10):
    return e(cx, cy, rx, ry, a)


def _dukkan(govde_y=92):
    """Simetrik olmayan küçük karlı dükkân: 0 yer, 1 bina, 2 çatı, 3 çatıdaki kar."""
    return [
        _karli_yer(186),
        r(30, govde_y, 140, 186 - govde_y, 2),
        p(f'M22,{govde_y + 2} L100,{govde_y - 42} L178,{govde_y + 2} Z'),
        p(f'M40,{govde_y - 8} L100,{govde_y - 42} L160,{govde_y - 8} C140,{govde_y - 12} 124,{govde_y - 4} 100,{govde_y - 12} C76,{govde_y - 4} 60,{govde_y - 12} 40,{govde_y - 8} Z'),
    ]


def _meyve_agaci(meyve):
    return [
        _cim(186),  # 0 çimen
        p('M92,186 L94,120 L86,100 L96,104 L100,90 L104,104 L114,100 L106,120 L108,186 Z'),  # 1 gövde
        _bulut(100, 70, 56, 12),  # 2 taç
        _bulut(70, 80, 20, 8) + _bulut(132, 64, 18, 8),  # 3 iç yaprak kümeleri
        meyve,  # 4 meyveler
    ]


# ================= Hayvanlar =================

ATMACA = C([
    r(10, 150, 180, 10, 4) + cizgi('M150,160 l10,14 M40,160 l-6,12'),  # 0 dal
    p('M74,118 L40,150 L56,152 L84,128 Z'),  # 1 kuyruk
    e(100, 108, 30, 22, -20),  # 2 gövde
    cizgi('M86,112 l8,-2 M90,122 l8,-2 M100,104 l8,-2 M102,116 l8,-2'),  # 3 göğüs çizgileri
    p('M84,96 C70,80 66,110 74,126 C90,120 96,110 84,96 Z'),  # 4 kanat
    c(124, 80, 15),  # 5 baş
    p('M136,78 L146,82 L140,88 Z') + c(128, 76, 4) + nokta(128, 76, 2),  # 6 kıvrık gaga, göz
    cizgi('M96,128 l-4,20 M108,126 l0,22') + cizgi('M88,148 l4,0 M104,148 l6,0'),  # 7 pençeler
], adimlar=[[2], [5], [6], [4], [1], [3], [7], [0]])

GUVE = C([
    cizgi('M0,186 L200,186') + ayna(_cicek(30, 170, 0.5)),  # 0 yer, çiçekler
    ayna(p('M98,80 C70,40 20,40 24,80 C28,104 60,106 96,96 Z')),  # 1 üst kanatlar
    ayna(p('M96,104 C70,110 40,130 52,152 C66,166 90,140 98,112 Z')),  # 2 alt kanatlar
    ayna(c(56, 74, 10) + c(64, 134, 7)),  # 3 kanat benekleri
    e(100, 104, 8, 36),  # 4 gövde
    c(100, 66, 9),  # 5 baş
    ayna(cizgi('M96,58 C90,40 80,32 70,30') + cizgi('M86,38 l-4,-4 M80,34 l-2,-6')),  # 6 tüylü antenler
    ayna(cizgi('M100,96 l-8,0 M100,110 l-8,0 M100,124 l-8,0')),  # 7 gövde çizgileri
])

FLORYA = C([
    cizgi('M10,146 C70,138 130,152 196,140') + _yaprak(170, 142, 18, 30) + _yaprak(30, 146, 16, -30),  # 0 dal
    p('M62,120 L30,140 L38,148 L70,130 Z'),  # 1 kuyruk
    e(96, 114, 36, 22, -14),  # 2 gövde
    p('M72,110 C86,92 116,96 124,112 C104,124 84,124 72,110 Z') + cizgi('M84,112 l22,0 M90,118 l20,0'),  # 3 kanat, sarı şeritler
    c(130, 88, 16),  # 4 baş
    p('M144,86 L158,90 L144,96 Z') + nokta(134, 84, 2.5),  # 5 kalın gaga, göz
    cizgi('M90,134 l-2,12 M104,134 l2,12'),  # 6 ayaklar
    c(174, 110, 5) + c(182, 118, 5) + cizgi('M172,140 L174,115 M182,140 L182,123'),  # 7 tohumlar
])

GERBIL = C([
    cizgi('M0,186 L200,186') + e(160, 182, 30, 6) + c(150, 176, 3) + c(162, 174, 3) + c(172, 176, 3),  # 0 yer, tohumlar
    cizgi('M56,160 C30,160 14,150 12,132') + p('M12,132 C8,124 14,118 18,124 C22,128 18,134 12,132 Z'),  # 1 püsküllü uzun kuyruk
    e(86, 150, 34, 26),  # 2 gövde
    e(80, 168, 14, 8) + e(108, 170, 10, 6),  # 3 arka ayak, ön pati
    c(120, 116, 20),  # 4 baş
    e(108, 92, 8, 12, -20) + e(110, 92, 4, 7, -20),  # 5 kulak
    nokta(128, 112, 3) + c(139, 120, 3) + cizgi('M136,124 l14,-2 M136,126 l14,4'),  # 6 göz, burun, bıyık
    e(134, 140, 6, 9, -20),  # 7 tutulan tohum
], adimlar=[[2], [4], [5], [6], [3], [1], [7], [0]])

MARMOSET = C([
    r(0, 146, 200, 10, 4) + _yaprak(170, 150, 18, 30) + _yaprak(30, 150, 16, -40),  # 0 dal
    p('M80,146 C60,170 70,196 96,194 C80,186 76,170 88,150 Z'),  # 1 çizgili kuyruk
    e(100, 120, 24, 30),  # 2 gövde
    c(100, 74, 20),  # 3 baş
    ayna(p('M82,68 C60,56 52,76 60,86 C70,82 78,78 82,68 Z')),  # 4 beyaz kulak püskülleri
    ayna(c(92, 72, 5) + nokta(92, 72, 2.5)) + e(100, 84, 7, 5),  # 5 gözler, ağız
    cizgi('M92,146 l-4,10 M108,146 l4,10 M80,110 C70,130 74,140 80,146 M120,110 C130,130 126,140 120,146'),  # 6 kollar, ayaklar
    cizgi('M82,162 q4,-4 8,0 M78,176 q4,-4 8,0'),  # 7 kuyruk halkaları
])

ZIPZIP_BALIGI = C([
    p('M0,166 C60,160 140,166 200,160 L200,196 L0,196 Z') + cizgi('M20,178 q6,-4 12,0 M140,184 q6,-4 12,0'),  # 0 çamur
    p('M40,150 L10,134 L16,156 L8,170 Z'),  # 1 kuyruk
    p('M36,150 C50,124 120,118 160,132 C176,140 176,156 160,160 L40,160 Z'),  # 2 gövde
    p('M70,134 L74,112 L84,114 L88,132 Z') + p('M96,130 L102,110 L114,114 L112,130 Z'),  # 3 sırt yüzgeçleri
    c(146, 122, 8) + c(162, 124, 8) + nokta(146, 122, 3) + nokta(162, 124, 3),  # 4 patlak gözler
    p('M110,158 L104,176 L124,172 Z') + p('M130,158 L128,178 L146,170 Z'),  # 5 yürüyen yüzgeçler
    c(70, 146, 3) + c(90, 144, 3) + c(110, 144, 3) + cizgi('M164,150 q6,2 10,-2'),  # 6 benekler, ağız
    c(180, 100, 4) + c(188, 86, 3),  # 7 kabarcıklar
])

USKUMRU = C([
    cizgi('M0,190 C60,184 140,190 200,186') + cizgi('M180,188 C176,170 184,160 178,146 M20,188 C24,174 16,164 22,152'),  # 0 dip, yosunlar
    p('M24,100 C50,70 140,66 184,96 C190,100 190,104 184,108 C140,136 50,132 24,104 Z'),  # 1 gövde
    p('M28,102 L4,80 L10,102 L4,124 Z'),  # 2 çatal kuyruk
    cizgi('M50,88 q10,-8 20,0 q10,-8 20,0 q10,-8 20,0 q10,-8 20,0'),  # 3 sırt dalga çizgileri
    p('M90,78 L100,60 L110,76 Z') + p('M120,120 L128,136 L136,118 Z'),  # 4 yüzgeçler
    c(164, 96, 6) + nokta(164, 96, 3) + cizgi('M150,88 C146,98 146,108 150,116'),  # 5 göz, solungaç
    cizgi('M40,104 L150,104'),  # 6 yan çizgi
    c(50, 40, 5) + c(64, 28, 4) + c(74, 16, 3),  # 7 kabarcıklar
])

FINDIK_FARESI = C([
    _yer(),  # 0 yer
    ayna(cizgi('M60,150 C30,150 24,120 40,110')),  # 1 kollar
    e(100, 140, 40, 34),  # 2 tombul gövde
    c(100, 96, 30),  # 3 baş
    ayna(c(72, 72, 14) + c(72, 72, 7)),  # 4 kulaklar
    ayna(c(88, 92, 7) + nokta(88, 92, 3.5)),  # 5 iri gözler
    c(100, 106, 4) + ayna(cizgi('M94,110 l-18,-2 M94,114 l-18,4')),  # 6 burun, bıyıklar
    e(100, 146, 16, 12) + ayna(e(84, 150, 6, 8)),  # 7 tutulan fındık, patiler
])

SARIASMA = C([
    cizgi('M10,120 C60,110 130,126 196,112') + _yaprak(44, 116, 18, -20) + _yaprak(170, 116, 18, 30),  # 0 dal
    p('M60,108 L26,122 L32,134 L66,120 Z'),  # 1 siyah kuyruk
    e(96, 96, 36, 22, -10),  # 2 sarı gövde
    p('M70,94 C84,76 110,80 118,94 C100,106 84,106 70,94 Z'),  # 3 siyah kanat
    cizgi('M82,94 l20,-4'),  # 4 kanat çizgisi
    c(130, 76, 15),  # 5 baş
    p('M144,74 L160,78 L144,82 Z') + nokta(132, 72, 2.5) + cizgi('M128,72 l14,-2'),  # 6 gaga, göz, göz çizgisi
    cizgi('M92,116 l-2,6 M104,116 l2,6') + _cicek(168, 160, 0.6) + cizgi('M168,168 L168,196'),  # 7 ayaklar, çiçek
], adimlar=[[2], [5], [6], [3], [4], [1], [7], [0]])

ALAKARGA = C([
    r(150, 20, 18, 176, 4) + cizgi('M150,60 C130,56 120,60 110,54'),  # 0 ağaç gövdesi
    p('M60,128 L20,150 L30,160 L66,138 Z') + cizgi('M34,148 l8,6 M44,142 l8,6'),  # 1 çizgili kuyruk
    e(96, 118, 38, 22, -12),  # 2 gövde
    p('M70,116 C82,98 112,98 122,112 C104,126 82,126 70,116 Z') + cizgi('M80,110 l4,8 M90,106 l4,8 M100,104 l4,8'),  # 3 çizgili kanat
    c(132, 92, 16),  # 4 baş
    p('M122,78 C126,68 136,68 140,78 Z'),  # 5 tepelik
    p('M146,92 L160,96 L146,100 Z') + nokta(136, 88, 2.5) + cizgi('M140,102 l6,6'),  # 6 gaga, göz, bıyık
    cizgi('M92,138 l-4,12 M106,138 l2,12') + e(170, 60, 7, 9),  # 7 ayaklar, meşe palamudu
])

# ================= Kış =================

KARLI_SINEMA = C([
    _yer(),  # 0 karlı zemin
    r(30, 70, 140, 116, 2),  # 1 bina
    p('M26,72 L174,72 L174,64 C140,56 60,56 26,64 Z'),  # 2 çatıdaki kar
    r(46, 84, 108, 28, 4) + ayna(c(58, 98, 4) + c(72, 98, 4)) + c(100, 98, 6),  # 3 ışıklı tabela
    ayna(r(42, 124, 30, 40, 2)),  # 4 afiş panoları
    ayna(p('M48,140 L66,130 L66,150 Z')),  # 5 afişlerdeki film şeridi
    r(82, 128, 36, 58, 2) + cizgi('M100,128 L100,186'),  # 6 çift kapı
    ayna(p('M30,70 L20,60 L40,60 Z')) + _yildiz(100, 46, 10),  # 7 çatı köşeleri, yıldız
    ayna(_kar((16, 30), (40, 20))),  # 8 kar taneleri
])

KARLI_OTEL = C([
    _yer(),  # 0 karlı zemin
    r(40, 40, 120, 146, 2),  # 1 bina
    p('M36,42 C70,30 130,30 164,42 L164,48 L36,48 Z'),  # 2 çatıdaki kar
    ayna(r(52, 58, 18, 18, 2) + r(52, 90, 18, 18, 2) + r(52, 122, 18, 18, 2)) + r(91, 58, 18, 18, 2) + r(91, 90, 18, 18, 2),  # 3 pencereler
    ayna(p('M50,76 L72,76 L70,80 L52,80 Z') + p('M50,108 L72,108 L70,112 L52,112 Z')),  # 4 pencere kar birikintisi
    r(80, 148, 40, 38, 3) + cizgi('M100,148 L100,186'),  # 5 döner kapı
    p('M70,146 L130,146 L124,136 L76,136 Z'),  # 6 giriş saçağı
    r(84, 120, 32, 12, 3),  # 7 tabela
    ayna(_kar((18, 60), (14, 120))),  # 8 kar taneleri
])

_oy = _dukkan()
KARLI_OYUNCAKCI = C([
    *_oy,  # 0–3 yer, bina, çatı, kar
    r(44, 124, 66, 42, 3),  # 4 vitrin
    c(60, 152, 9) + c(60, 138, 7) + c(54, 132, 3) + c(66, 132, 3),  # 5 vitrindeki oyuncak ayı
    r(80, 150, 22, 14, 2) + _teker(84, 166, 3) + _teker(98, 166, 3) + r(84, 144, 10, 6, 1),  # 6 oyuncak tren
    r(124, 122, 32, 64, 3) + c(150, 156, 2),  # 7 kapı
    e(100, 100, 22, 9) + c(92, 100, 4) + c(106, 100, 4),  # 8 balonlu tabela
    _kar((14, 40), (186, 50), (60, 30)),  # 9 kar taneleri
])

_br = _dukkan()
KARLI_BERBER = C([
    *_br,  # 0–3 yer, bina, çatı, kar
    r(44, 122, 62, 44, 3),  # 4 vitrin
    c(64, 140, 8) + r(56, 148, 16, 14, 3) + cizgi('M80,134 l16,0 l0,24'),  # 5 koltuk ve ayna
    r(116, 122, 32, 64, 3) + c(142, 156, 2),  # 6 kapı
    r(156, 110, 10, 44, 5) + cizgi('M156,118 L166,128 M156,130 L166,140 M156,142 L166,152') + c(161, 106, 5),  # 7 çizgili direk
    e(100, 100, 22, 8) + cizgi('M90,100 C94,92 100,108 110,100'),  # 8 bıyık tabelası
    _kar((14, 40), (186, 50), (60, 30)),  # 9 kar taneleri
])

_cc = _dukkan()
KARLI_CICEKCI = C([
    *_cc,  # 0–3 yer, bina, çatı, kar
    r(44, 124, 62, 42, 3),  # 4 vitrin
    _cicek(60, 140, 0.5) + _cicek(76, 136, 0.5) + _cicek(92, 142, 0.5) + r(54, 150, 44, 12, 2),  # 5 vitrindeki çiçekler
    r(120, 122, 32, 64, 3) + c(146, 156, 2),  # 6 kapı
    r(156, 164, 20, 22, 2) + _cicek(166, 156, 0.5),  # 7 kapı önündeki saksı
    e(100, 100, 22, 8) + _cicek(100, 100, 0.35),  # 8 çiçek tabelası
    _kar((14, 40), (186, 50), (60, 30)),  # 9 kar taneleri
])

KAYAKCI_ASLAN = C([
    p('M0,150 L200,196 L0,196 Z'),  # 0 karlı yamaç
    g(100, 174, r(-58, -3, 116, 6, 3), 1, 13),  # 1 kayaklar
    c(104, 96, 30),  # 2 yele
    e(96, 136, 22, 26, 10),  # 3 gövde
    c(106, 98, 18),  # 4 yüz
    nokta(100, 94, 2.5) + nokta(114, 94, 2.5) + p('M104,102 L112,102 L108,108 Z') + cizgi('M108,108 q-4,6 -8,2 M108,108 q4,6 8,2'),  # 5 yüz çizgileri
    cizgi('M90,158 L86,168 M104,158 L108,176'),  # 6 bacaklar
    cizgi('M78,140 L60,178 M118,132 L140,174') + c(62, 174, 3) + c(138, 170, 3),  # 7 batonlar
    p('M84,70 C90,52 122,52 128,70 Z') + c(106, 52, 6),  # 8 bere
    _kar((160, 40), (40, 30), (180, 90)),  # 9 kar taneleri
])

KIZAKLI_FIL = C([
    _karli_yer(186),  # 0 karlı yer
    r(30, 160, 130, 10, 3) + cizgi('M20,178 L160,178 C176,178 180,168 176,162 M44,170 L44,178 M146,170 L146,178'),  # 1 kızak
    e(90, 136, 48, 28),  # 2 gövde
    c(138, 104, 24),  # 3 baş
    e(120, 104, 16, 22),  # 4 büyük kulak
    p('M156,110 C170,122 172,140 160,150 L154,144 C162,136 160,124 148,116 Z'),  # 5 hortum
    nokta(146, 98, 2.5) + cizgi('M152,116 l6,4'),  # 6 göz, fildişi
    r(66, 150, 16, 12, 4) + r(100, 150, 16, 12, 4),  # 7 ayaklar
    r(128, 118, 24, 8, 3) + p('M130,122 L116,136 L124,138 Z'),  # 8 atkı
    _kar((30, 40), (70, 60), (180, 40)),  # 9 kar taneleri
], adimlar=[[2], [3], [4], [5], [6], [7], [8], [1], [0, 9]])

PATENCI_PANDA = C([
    e(100, 180, 96, 14) + cizgi('M30,182 l20,-2 M140,184 l20,-2'),  # 0 buz
    e(100, 122, 30, 34),  # 1 gövde
    c(100, 74, 24),  # 2 baş
    c(80, 54, 9) + c(120, 54, 9),  # 3 kulaklar
    e(90, 74, 7, 9, 20) + e(110, 74, 7, 9, -20) + nokta(90, 74, 2.5) + nokta(110, 74, 2.5),  # 4 göz lekeleri
    e(100, 86, 5, 3) + cizgi('M100,89 l0,4 q-4,3 -6,0 M100,93 q4,3 6,0'),  # 5 burun, ağız
    p('M72,110 C56,100 44,104 40,112 C52,118 62,122 74,124 Z') + p('M128,110 C144,100 156,104 160,112 C148,118 138,122 126,124 Z'),  # 6 açık kollar
    r(76, 150, 16, 18, 6) + r(108, 150, 16, 18, 6),  # 7 bacaklar
    r(70, 166, 26, 6, 3) + cizgi('M70,174 L98,174') + r(104, 166, 26, 6, 3) + cizgi('M104,174 L132,174'),  # 8 patenler
    _kar((30, 40), (170, 40), (40, 90)),  # 9 kar taneleri
], adimlar=[[1], [2], [3], [4], [5], [6], [7], [8], [0, 9]])

KARDAN_YILAN = C([
    _karli_yer(186),  # 0 karlı yer
    c(40, 166, 16) + c(72, 160, 18) + c(106, 156, 20),  # 1 kar topu gövde
    c(142, 140, 22),  # 2 baş topu
    nokta(136, 134, 3) + nokta(152, 134, 3),  # 3 kömür gözler
    p('M160,146 L176,150 L162,152 Z'),  # 4 havuç dili
    r(124, 112, 36, 6, 2) + r(130, 92, 24, 22, 2),  # 5 şapka
    c(72, 150, 3) + c(106, 146, 3),  # 6 düğmeler
    r(16, 160, 14, 10, 3),  # 7 kuyruk ucu
    _kar((40, 60), (100, 40), (180, 70)),  # 8 kar taneleri
])

KIZAKLI_KUNDUZ = C([
    _karli_yer(186),  # 0 karlı yer
    r(30, 154, 110, 12, 3) + cizgi('M20,174 L140,174 C156,174 160,164 156,158 M44,166 L44,174 M126,166 L126,174'),  # 1 kızak
    p('M40,152 C20,160 10,150 14,136 C26,132 38,138 44,146 Z') + cizgi('M20,142 l8,6 M26,136 l6,10'),  # 2 yassı kuyruk
    e(86, 132, 38, 26),  # 3 gövde
    c(124, 104, 20),  # 4 baş
    c(114, 86, 5) + c(134, 86, 5),  # 5 kulaklar
    nokta(120, 100, 2.5) + nokta(132, 100, 2.5) + e(138, 110, 5, 4) + r(130, 116, 8, 6, 1),  # 6 göz, burun, dişler
    r(108, 122, 28, 8, 3),  # 7 atkı
    cizgi('M156,158 C170,150 182,146 196,144') + _kar((30, 40), (70, 60), (180, 100)),  # 8 ip, kar taneleri
])

# ================= Taşıtlar =================

TRANSPALET = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    r(70, 150, 110, 10, 2),  # 1 çatallar
    r(80, 104, 90, 46, 2) + cizgi('M80,127 L170,127 M110,104 L110,150 M140,104 L140,150'),  # 2 kolili palet
    r(76, 160, 100, 6, 2),  # 3 palet tahtası
    r(44, 140, 30, 30, 4),  # 4 hidrolik gövde
    cizgi('M58,140 L30,70') + r(14, 62, 32, 10, 5),  # 5 sap ve tutamak
    _teker(56, 176, 8) + _teker(170, 176, 6) + _teker(100, 176, 6),  # 6 tekerler
], adimlar=[[4], [1], [5], [6], [2], [3], [0]])

TELESKOPIK_YUKLEYICI = C([
    _yol(186),  # 0 yol
    r(20, 130, 150, 30, 6),  # 1 gövde
    r(40, 88, 40, 42, 3) + r(46, 94, 28, 24, 2),  # 2 kabin, cam
    p('M90,128 L170,48 L182,58 L102,138 Z'),  # 3 teleskop bom
    p('M140,78 L170,48 L182,58 L152,88 Z'),  # 4 uzayan iç bom
    r(170, 40, 24, 8, 2) + cizgi('M170,48 L170,60 M194,48 L194,60') + r(166, 20, 30, 20, 2),  # 5 çatallar, palet
    _teker(50, 164, 18) + _teker(140, 164, 18),  # 6 tekerler
])

TUZ_SERPME_ARACI = C([
    _karli_yer(186),  # 0 karlı yol
    r(10, 146, 176, 10, 2),  # 1 şasi
    p('M14,146 L30,96 L110,96 L126,146 Z'),  # 2 tuz haznesi
    p('M34,100 C50,88 90,88 106,100 Z'),  # 3 haznedeki tuz
    r(0, 150, 14, 12, 2) + c(6, 170, 6),  # 4 serpme diski
    _kabin(130, 92, 56, 54),  # 5 kabin
    _cam(138, 100),  # 6 cam
    _teker(40, 162, 14) + _teker(96, 162, 14) + _teker(166, 162, 14),  # 7 tekerler
    c(2, 184, 1.5) + c(10, 182, 1.5) + c(18, 184, 1.5) + c(8, 190, 1.5) + r(150, 80, 20, 8, 3),  # 8 saçılan tuz, tepe lambası
])

YUK_HELIKOPTERI = C([
    _bulut(34, 140, 14) + _bulut(186, 124, 10),  # 0 bulutlar
    p('M24,70 L100,66 L100,80 L24,76 Z') + c(22, 73, 4) + cizgi('M22,60 L22,86'),  # 1 kuyruk
    p('M90,56 C90,46 110,40 140,40 C166,40 180,58 180,74 C180,90 166,98 140,98 L100,98 C90,98 86,90 86,78 Z'),  # 2 gövde
    p('M140,46 C160,46 172,58 174,72 L140,72 Z'),  # 3 cam
    r(128, 26, 8, 14, 2) + r(50, 20, 150, 6, 3),  # 4 pervane
    cizgi('M120,98 L106,128 M150,98 L164,128'),  # 5 halatlar
    r(96, 128, 80, 46, 3) + cizgi('M96,151 L176,151 M136,128 L136,174'),  # 6 yük kasası
    cizgi('M0,190 L200,190'),  # 7 yer
])

SEPETLI_BISIKLET = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    _teker(50, 150, 34),  # 1 arka teker
    _teker(150, 150, 34),  # 2 ön teker
    cizgi('M50,150 L90,150 L130,100 L70,100 Z M90,150 L66,96'),  # 3 kadro
    cizgi('M130,100 L150,150 M126,86 L140,82') + r(54, 88, 24, 8, 4),  # 4 gidon, sele
    p('M134,96 L182,96 L176,126 L140,126 Z') + cizgi('M140,106 L178,106 M146,96 L148,126 M160,96 L160,126 M172,96 L170,126'),  # 5 örgü sepet
    _cicek(148, 88, 0.45) + _cicek(166, 86, 0.45),  # 6 sepetteki çiçekler
    c(90, 150, 6) + cizgi('M90,150 L98,164'),  # 7 pedal
], adimlar=[[1], [2], [3], [4], [7], [5], [6], [0]])

UZAKTAN_KUMANDALI_ARABA = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    p('M90,150 C90,136 104,128 124,128 L160,128 C176,128 190,140 190,156 L190,164 L90,164 Z'),  # 1 araba gövdesi
    p('M112,128 L122,112 L158,112 L166,128 Z'),  # 2 kabin
    _teker(112, 168, 14) + _teker(170, 168, 14),  # 3 iri tekerler
    cizgi('M184,128 L190,86') + c(190, 84, 3),  # 4 araba anteni
    r(10, 110, 54, 36, 8),  # 5 kumanda
    c(26, 128, 7) + c(48, 128, 7) + cizgi('M50,110 L56,70') + c(56, 68, 3),  # 6 kumanda çubukları, anten
    cizgi('M70,80 q6,6 0,12 M78,74 q10,12 0,24'),  # 7 sinyal dalgaları
])

MARS_HELIKOPTERI = C([
    p('M0,170 C40,160 80,176 120,166 C150,160 180,170 200,164 L200,196 L0,196 Z') + c(160, 180, 6) + c(40, 184, 4),  # 0 kızıl toprak, taşlar
    cizgi('M80,150 L64,172 M120,150 L136,172 M92,150 L86,172 M108,150 L114,172'),  # 1 dört bacak
    r(80, 124, 40, 26, 4),  # 2 gövde kutusu
    r(96, 80, 8, 44, 2),  # 3 direk
    r(20, 78, 160, 6, 3),  # 4 alt pervane
    r(30, 62, 140, 6, 3),  # 5 üst pervane
    r(86, 46, 28, 14, 3),  # 6 güneş paneli
    c(150, 24, 10) + c(40, 30, 4) + c(180, 60, 3),  # 7 gökyüzünde gezegen, yıldızlar
])

MINI_YUKLEYICI = C([
    cizgi('M0,186 L200,186') + p('M140,186 C146,170 170,168 184,186 Z'),  # 0 yer, toprak
    r(30, 112, 90, 50, 6),  # 1 gövde
    p('M50,112 L54,62 L100,62 L104,112 Z'),  # 2 kafes kabin
    cizgi('M62,70 L62,108 M78,70 L78,108 M92,70 L92,108'),  # 3 kabin kafesi
    p('M104,80 L150,120 L142,128 L100,94 Z'),  # 4 kol
    p('M140,118 L178,118 L186,150 L144,150 Z'),  # 5 kova
    _teker(50, 168, 16) + _teker(104, 168, 16),  # 6 tekerler
    c(30, 100, 4) + r(34, 100, 4, 12),  # 7 egzoz
], adimlar=[[1], [2], [3], [4], [5], [6], [7], [0]])

YOL_FREZE_MAKINESI = C([
    _yol(186) + p('M140,180 L200,180 L200,186 L140,186 Z'),  # 0 yol, kazınmış şerit
    r(14, 150, 150, 26, 12) + c(30, 163, 7) + c(148, 163, 7),  # 1 paletler
    r(20, 110, 140, 40, 4),  # 2 gövde
    r(50, 70, 50, 40, 3) + r(56, 76, 38, 22, 2),  # 3 kabin
    p('M160,120 L196,60 L200,70 L168,130 Z'),  # 4 konveyör bant
    cizgi('M170,114 l6,-10 M178,100 l6,-10 M186,86 l6,-10'),  # 5 bant çizgileri
    c(194, 50, 3) + c(186, 42, 3) + c(198, 36, 2) + r(120, 96, 8, 14),  # 6 dökülen asfalt, egzoz
    r(60, 176, 60, 6, 2),  # 7 freze tamburu
])

KARPUZ_KAMYONU = C([
    _yol(186),  # 0 yol
    r(10, 150, 180, 10, 2),  # 1 şasi
    r(10, 110, 120, 40, 2),  # 2 kasa
    e(34, 104, 18, 14) + e(70, 100, 20, 16) + e(108, 104, 18, 14) + e(52, 86, 16, 12) + e(90, 84, 16, 12),  # 3 karpuzlar
    cizgi('M24,96 C30,104 30,110 26,116 M60,92 C66,100 66,108 62,114 M98,96 C104,104 104,110 100,116 M46,78 C50,84 50,90 48,96 M84,76 C88,82 88,88 86,94'),  # 4 karpuz çizgileri
    _kabin(132, 96, 56, 54),  # 5 kabin
    _cam(140, 104),  # 6 cam
    _teker(40, 166, 14) + _teker(100, 166, 14) + _teker(164, 166, 14),  # 7 tekerler
])

# ================= Meyve ve sebze =================

TARHUN = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    r(60, 146, 80, 40, 4) + r(54, 138, 92, 12, 3),  # 1 saksı
    cizgi('M100,138 L100,40 M90,138 C80,100 66,80 52,62 M110,138 C120,100 136,80 150,60'),  # 2 saplar
    ''.join(e(x, y, 3, 14, a) for x, y, a in [(92, 60, -20), (108, 58, 20), (90, 90, -25), (110, 92, 25), (70, 90, -40), (60, 74, -40), (132, 92, 40), (142, 76, 40), (100, 30, 0)]),  # 3 ince uzun yapraklar
    ''.join(e(x, y, 3, 12, a) for x, y, a in [(84, 120, -30), (116, 118, 30), (76, 106, -40), (124, 104, 40)]),  # 4 alt yapraklar
    r(150, 160, 40, 8, 2) + e(170, 154, 10, 6),  # 5 makas altlığı, bağ
])

SARIMSAK_ORGUSU = C([
    r(0, 10, 200, 8, 3) + r(94, 18, 12, 14, 2),  # 0 raf ve çivi
    cizgi('M100,32 C90,60 110,80 100,110 C90,140 110,160 100,180'),  # 1 örgü sapı
    ''.join(p(f'M{x},{y} C{x - 16},{y} {x - 18},{y + 22} {x},{y + 26} C{x + 18},{y + 22} {x + 16},{y} {x},{y} Z') for x, y in [(80, 44), (120, 50)]),  # 2 üst sarımsaklar
    ''.join(p(f'M{x},{y} C{x - 16},{y} {x - 18},{y + 22} {x},{y + 26} C{x + 18},{y + 22} {x + 16},{y} {x},{y} Z') for x, y in [(78, 90), (122, 96)]),  # 3 orta sarımsaklar
    ''.join(p(f'M{x},{y} C{x - 16},{y} {x - 18},{y + 22} {x},{y + 26} C{x + 18},{y + 22} {x + 16},{y} {x},{y} Z') for x, y in [(80, 136), (120, 140)]),  # 4 alt sarımsaklar
    cizgi(''.join(f'M{x - 5},{y + 6} q-3,8 0,16 M{x + 5},{y + 6} q3,8 0,16 ' for x, y in [(80, 44), (120, 50), (78, 90), (122, 96), (80, 136), (120, 140)])),  # 5 diş çizgileri
    cizgi('M96,180 l-6,12 M100,180 l0,14 M104,180 l6,12'),  # 6 püskül
])

MEYVELI_SMOOTHIE = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M66,70 L134,70 L124,180 L76,180 Z'),  # 1 bardak
    p('M70,100 L130,100 L124,180 L76,180 Z'),  # 2 smoothie
    cizgi('M72,124 C90,118 110,130 128,124'),  # 3 katman çizgisi
    ayna(c(74, 70, 12) + c(74, 70, 5)),  # 4 portakal dilimleri
    ayna(cizgi('M112,70 L124,26')) + r(118, 20, 12, 8, 2) + ayna(r(118, 20, 12, 8, 2)),  # 5 pipetler
    c(100, 66, 10) + cizgi('M100,56 l0,-8'),  # 6 kiraz
    ayna(_cicek(30, 170, 0.5)),  # 7 masadaki çiçekler
])

KURU_DOMATES_DIZISI = C([
    r(0, 14, 200, 8, 3),  # 0 sopa
    cizgi('M40,22 L40,186 M100,22 L100,186 M160,22 L160,186'),  # 1 ipler
    ''.join(e(40, y, 14, 10) for y in (50, 90, 130, 170)),  # 2 sol dizi domatesler
    ''.join(e(100, y, 14, 10) for y in (40, 80, 120, 160)),  # 3 orta dizi domatesler
    ''.join(e(160, y, 14, 10) for y in (50, 90, 130, 170)),  # 4 sağ dizi domatesler
    cizgi(''.join(f'M{x - 6},{y - 2} q6,4 12,0 ' for x in (40, 160) for y in (50, 90, 130, 170)) + ''.join(f'M94,{y - 2} q6,4 12,0 ' for y in (40, 80, 120, 160))),  # 5 buruşuk çizgiler
])

FASULYE_FILIZI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M50,70 L150,70 L146,180 C146,184 142,186 138,186 L62,186 C58,186 54,184 54,180 Z'),  # 1 kavanoz
    r(46,60, 108, 12, 4),  # 2 kavanoz ağzı
    cizgi('M64,176 C70,140 66,120 74,96 M84,178 C86,150 80,130 90,100 M104,178 C110,150 104,130 112,104 M126,176 C128,150 122,124 130,98'),  # 3 filiz sapları
    e(74, 90, 6, 4, -30) + e(90, 94, 6, 4, 20) + e(112, 98, 6, 4, -20) + e(130, 92, 6, 4, 30),  # 4 filiz başları
    ''.join(e(x, 180, 7, 4) for x in (70, 90, 110, 130)),  # 5 dipteki fasulyeler
    r(160, 160, 30, 26, 4) + e(175, 158, 15, 4),  # 6 su kâsesi
])

TURUNC = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    c(100, 110, 60),  # 1 turunç
    c(100, 110, 48),  # 2 kabuk çizgisi
    ''.join(c(100 + 30 * math.cos(math.radians(a)), 110 + 30 * math.sin(math.radians(a)), 2) for a in range(0, 360, 45)),  # 3 kabuk gözenekleri
    r(96, 40, 8, 14, 2),  # 4 sap
    _yaprak(108, 44, 30, -30) + _yaprak(92, 44, 26, 210),  # 5 yapraklar
    _cicek(40, 170, 0.6) + _cicek(164, 172, 0.55),  # 6 turunç çiçekleri
])

SEFTALI_AGACI = C(_meyve_agaci(''.join(c(x, y, 8) + cizgi(f'M{x},{y - 6} q-2,6 0,12') for x, y in [(70, 60), (100, 40), (130, 60), (86, 90), (120, 90), (56, 88), (146, 84)]))
                  + [e(150, 180, 12, 8) + cizgi('M150,172 q-2,6 0,14')],  # 5 yere düşen şeftali
                  adimlar=[[1], [2], [3], [4], [5], [0]])

VISNE_AGACI = C([
    _cim(186),  # 0 çimen
    p('M62,186 L64,124 L52,104 L64,108 L70,94 L76,108 L88,102 L78,124 L80,186 Z'),  # 1 gövde
    _bulut(70, 72, 48, 11),  # 2 taç
    cizgi('M138,186 L158,60 M178,186 L192,70 ' + ''.join(f'M{138 + k * 3.6:.1f},{186 - k * 22} L{178 + k * 2.6:.1f},{186 - k * 20}' for k in range(1, 6))),  # 3 merdiven
    ''.join(c(x, y, 5) + c(x + 8, y + 2, 5) + cizgi(f'M{x},{y - 5} L{x + 4},{y - 14} L{x + 8},{y - 3}') for x, y in [(40, 66), (66, 46), (92, 62), (50, 94), (84, 94), (30, 90)]),  # 4 vişneler
    r(96, 160, 40, 26, 3) + c(106, 158, 4) + c(118, 156, 4) + c(128, 158, 4),  # 5 vişne sepeti
])

PIRINC_TARLASI = C([
    _gunes(170, 30, 12),  # 0 güneş
    p('M0,70 C60,60 140,64 200,70 L200,100 L0,100 Z'),  # 1 üst teras
    p('M0,100 C60,92 140,96 200,102 L200,136 L0,136 Z'),  # 2 orta teras
    p('M0,136 C60,128 140,132 200,138 L200,196 L0,196 Z'),  # 3 alt teras (su)
    cizgi(''.join(f'M{x},96 l-4,-10 M{x},96 l0,-12 M{x},96 l4,-10 ' for x in range(16, 200, 24))),  # 4 üst teras fideleri
    cizgi(''.join(f'M{x},130 l-4,-12 M{x},130 l0,-14 M{x},130 l4,-12 ' for x in range(8, 200, 24))),  # 5 orta teras fideleri
    cizgi(''.join(f'M{x},176 l-4,-16 M{x},176 l4,-16 M{x},176 l0,-18 ' for x in range(20, 200, 30))) + cizgi('M20,188 q6,-4 12,0 M100,190 q6,-4 12,0'),  # 6 alt fideler, dalgacıklar
])

MEYVE_PIRAMIDI = C([
    r(10, 172, 180, 14, 3) + cizgi('M20,186 L20,196 M180,186 L180,196'),  # 0 tezgâh
    ayna(c(30, 156, 16) + c(64, 156, 16)) + c(100, 156, 16),  # 1 alt sıra portakallar
    ayna(c(48, 126, 16) + c(82, 126, 16)),  # 2 ikinci sıra elmalar
    ayna(c(66, 96, 16)) + c(100, 96, 16),  # 3 üçüncü sıra
    ayna(c(84, 66, 16)),  # 4 dördüncü sıra
    c(100, 38, 16) + cizgi('M100,22 L100,14') + ayna(_yaprak(100, 16, 12, -30)),  # 5 tepedeki meyve
    ayna(r(14, 14, 44, 22, 3)),  # 6 fiyat kartları
])

# ================= Dinozorlar =================

KITAP_RAFI_DUZENLEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    r(140, 40, 56, 148, 3) + cizgi('M140,88 L196,88 M140,136 L196,136'),  # 7 raf
    r(146, 56, 8, 32, 1) + r(156, 60, 8, 28, 1) + r(166, 52, 10, 36, 1) + r(150, 104, 10, 32, 1) + r(162, 108, 8, 28, 1),  # 8 kitaplar
    g(124, 124, r(-6, -14, 12, 28, 2), 1, 20),  # 9 tuttuğu kitap
])

KAPLUMBAGA_BESLEYEN_DINOZOR = C([
    _cim(188) + _gunes(30, 30, 14) + _bulut(160, 40, 22, 9) + _bulut(120, 30, 14, 8),  # 0 çimen, güneş, bulutlar
    *_d(-4, 74, 0.64),  # 1–6 dinozor
    p('M140,176 C140,150 188,150 188,176 Z') + cizgi('M150,176 L156,156 M164,176 L164,152 M178,176 L172,156'),  # 7 kaplumbağa kabuğu
    c(192, 170, 7) + nokta(194, 168, 1.5) + e(146, 180, 6, 4) + e(182, 180, 6, 4),  # 8 baş, ayaklar
    _yaprak(122, 134, 20, 10) + _yaprak(130, 170, 16, -20),  # 9 marul yaprakları
])

BILYE_OYNAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    e(160, 178, 34, 8),  # 7 tebeşir çember
    c(150, 176, 5) + c(164, 178, 5) + c(172, 174, 5) + c(156, 182, 4),  # 8 bilyeler
    c(120, 160, 5) + cizgi('M126,158 l12,8'),  # 9 fırlatılan bilye
])

SAAT_KURAN_DINOZOR = C([ters(q) for q in [
    cizgi('M0,188 L200,188') + r(120, 150, 76, 8, 2) + cizgi('M128,158 L128,188 M188,158 L188,188'),  # 0 zemin, komodin
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    c(160, 122, 24) + c(160, 122, 20),  # 7 çalar saat
    c(146, 98, 7) + c(174, 98, 7) + cizgi('M150,144 l-4,6 M170,144 l4,6'),  # 8 ziller, ayaklar
    cizgi('M160,122 L160,108 M160,122 L170,128') + nokta(160, 122, 2) + cizgi('M184,122 l8,0 M188,116 l4,-4'),  # 9 akrep yelkovan, kurma kolu
]])

PATATES_SOYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(118, 18, 74, 64, 4) + cizgi('M155,18 L155,82 M118,50 L192,50') + p('M112,14 L130,14 C122,40 126,70 112,90 Z') + p('M198,14 L180,14 C188,40 184,70 198,90 Z') + r(120, 150, 76, 8, 2) + cizgi('M128,158 L128,188 M188,158 L188,188'),  # 0 zemin, masa
    *_d(-8, 78, 0.62),  # 1–6 dinozor
    p('M140,150 L190,150 L184,130 L146,130 Z'),  # 7 kâse
    e(156, 126, 10, 7) + e(174, 126, 10, 7),  # 8 kâsedeki patatesler
    e(124, 122, 9, 7) + cizgi('M130,130 C140,140 136,146 146,150 M114,118 l-6,-4'),  # 9 soyulan patates, kabuk, soyacak
])

KALEM_ACAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(112, 40, 84, 6, 2) + r(118, 14, 10, 26, 2) + r(130, 18, 10, 22, 2) + r(142, 12, 12, 28, 2) + g(162, 40, r(0, -26, 10, 26, 2), 1, 14) + r(120, 150, 76, 8, 2) + cizgi('M128,158 L128,188 M188,158 L188,188'),  # 0 zemin, masa
    *_d(6, 84, 0.56),  # 1–6 dinozor
    r(110, 120, 18, 16, 3) + c(119, 128, 3),  # 7 kalemtıraş
    g(140, 120, r(0, -4, 40, 8, 1) + p('M40,-4 L50,0 L40,4 Z'), 1, -10),  # 8 kalem
    cizgi('M150,148 q4,-6 8,0 q4,-6 8,0') + r(164, 136, 24, 14, 2) + cizgi('M170,136 l0,14 M176,136 l0,14 M182,136 l0,14'),  # 9 talaş, kalem kutusu
])

HAMUR_ACAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(8, 14, 184, 40, 3) + cizgi('M54,14 L54,54 M100,14 L100,54 M146,14 L146,54') + c(48, 40, 2) + c(60, 40, 2) + c(140, 40, 2) + c(152, 40, 2) + r(110, 150, 86, 8, 2) + cizgi('M118,158 L118,188 M188,158 L188,188'),  # 0 zemin, tezgâh
    *_d(14, 96, 0.52),  # 1–6 dinozor
    e(156, 146, 34, 6),  # 7 açılan hamur
    r(118, 126, 60, 10, 5) + r(108, 128, 10, 6, 3) + r(178, 128, 10, 6, 3),  # 8 oklava
    c(176, 90, 2) + c(184, 100, 2) + c(168, 104, 2) + p('M170,70 C170,60 190,60 190,70 L190,80 L170,80 Z'),  # 9 un tozu, un kabı
])

FENER_TUTAN_DINOZOR = C([
    p('M0,170 C60,160 140,164 200,172 L200,196 L0,196 Z'),  # 0 tepe
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    cizgi('M122,128 L130,104'),  # 7 fener sapı
    r(122, 104, 24, 30, 4) + p('M120,104 L148,104 L134,92 Z') + c(134, 88, 3),  # 8 fener
    e(134, 120, 5, 8) + cizgi('M112,112 l-6,-6 M156,112 l6,-6 M134,144 l0,8'),  # 9 alev, ışık
    c(170, 30, 12) + _yildiz(40, 24, 6) + _yildiz(120, 20, 5),  # 10 ay, yıldızlar
])

MEYVE_YIKAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(110, 146, 86, 42, 3),  # 0 zemin, tezgâh dolabı
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    p('M130,146 L190,146 L184,130 L136,130 Z'),  # 7 lavabo
    r(176, 100, 6, 30, 2) + cizgi('M176,104 L160,104 L160,112'),  # 8 musluk
    cizgi('M160,116 l0,8 M156,118 l-2,6 M164,118 l2,6') + c(124, 124, 8) + cizgi('M124,116 l2,-6'),  # 9 su damlaları, elma
    c(150, 126, 6) + c(164, 128, 6),  # 10 lavabodaki meyveler
])

KAPI_ZILI_CALAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(150, 40, 50, 148, 2),  # 0 zemin, duvar
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    r(160, 70, 34, 118, 3) + c(186, 130, 3),  # 7 kapı
    r(138, 104, 10, 14, 2) + c(143, 111, 2.5),  # 8 zil
    cizgi('M128,100 q-4,-6 0,-12 M134,96 q-4,-6 0,-12') + _cicek(176, 56, 0.5),  # 9 çın çın çizgileri, kapı çelengi
    r(110, 172, 30, 16, 3),  # 10 paspas
])

# ================= Çiçekler =================

YABAN_SUMBULU = C([
    _yer(),  # 0 bahçe
    ayna(p('M92,186 C74,160 66,130 70,100 C80,130 90,160 96,186 Z')),  # 1 yapraklar
    cizgi('M100,186 L100,50') + ayna(cizgi('M74,186 C74,160 70,140 64,120')),  # 2 saplar
    ''.join(_cicek(100 + dx, y, 0.42, 6) for dx, y in [(-10, 60), (10, 60), (-10, 82), (10, 82), (-10, 104), (10, 104), (0, 46)]),  # 3 yıldız çiçekler
    ayna(_cicek(64, 114, 0.4, 6) + _cicek(58, 128, 0.36, 6)),  # 4 yan sap çiçekleri
    ayna(e(40, 40, 8, 6, -30) + e(52, 40, 8, 6, 30) + cizgi('M46,34 L46,48')),  # 5 kelebekler
])

IPEK_CICEGI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    r(40, 140, 120, 46, 4) + r(34, 132, 132, 12, 3),  # 1 saksı
    cizgi('M50,132 C60,110 80,110 90,100 M150,132 C140,110 120,112 110,100 M100,132 L100,90'),  # 2 saplar
    ''.join(e(x, y, 3, 8, a) for x, y, a in [(60, 120, -40), (72, 112, -60), (140, 120, 40), (128, 112, 60), (96, 108, -20), (104, 104, 20)]),  # 3 etli yapraklar
    _cicek(86, 94, 0.9, 5, 10) + _cicek(114, 92, 0.9, 5, 10),  # 4 büyük çiçekler
    _cicek(58, 116, 0.6, 5, 10) + _cicek(142, 116, 0.6, 5, 10) + _cicek(100, 74, 0.7, 5, 10),  # 5 küçük çiçekler
])

MAVI_YASEMIN = C([
    _cim(186),  # 0 çimen
    _bulut(100, 110, 70, 12),  # 1 çalı
    ''.join(_cicek(x, y, 0.55) for x, y in [(60, 80), (76, 66), (52, 96)]),  # 2 sol çiçek kümesi
    ''.join(_cicek(x, y, 0.55) for x, y in [(120, 60), (136, 74), (112, 78)]),  # 3 üst çiçek kümesi
    ''.join(_cicek(x, y, 0.55) for x, y in [(140, 120), (156, 108), (130, 136)]),  # 4 sağ çiçek kümesi
    ''.join(_cicek(x, y, 0.55) for x, y in [(70, 140), (86, 126), (94, 148)]),  # 5 alt çiçek kümesi
    _yaprak(100, 100, 16, 30) + _yaprak(110, 110, 16, 200) + e(170, 40, 8, 6, -30) + e(182, 40, 8, 6, 30) + cizgi('M176,34 L176,48'),  # 6 yapraklar, kelebek
])

ALLAMANDA = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    cizgi('M100,186 C96,140 110,100 100,60 M100,140 C80,120 60,110 44,96 M104,110 C130,100 146,84 160,70'),  # 1 dallar
    _yaprak(70, 118, 22, 200) + _yaprak(128, 100, 22, -20) + _yaprak(100, 150, 20, 160),  # 2 yapraklar
    g(100, 50, ''.join(f'<g transform="rotate({i * 72})">' + e(0, -14, 10, 14) + '</g>' for i in range(5)) + c(0, 0, 6), 1.1),  # 3 büyük boru çiçek
    g(40, 88, ''.join(f'<g transform="rotate({i * 72})">' + e(0, -12, 8, 12) + '</g>' for i in range(5)) + c(0, 0, 5), 0.9),  # 4 sol çiçek
    g(164, 62, ''.join(f'<g transform="rotate({i * 72})">' + e(0, -12, 8, 12) + '</g>' for i in range(5)) + c(0, 0, 5), 0.9),  # 5 sağ çiçek
    e(120, 136, 5, 10, 30) + e(80, 150, 5, 10, -30),  # 6 tomurcuklar
], adimlar=[[1], [3], [4], [5], [2], [6], [0]])

WARATAH = C([
    _yer(),  # 0 bahçe
    cizgi('M100,186 L100,110'),  # 1 sap
    ayna(p('M98,150 C80,146 60,150 48,162 C66,166 84,162 98,156 Z') + p('M98,130 C84,124 70,128 60,136 C74,140 86,138 98,136 Z')),  # 2 yapraklar
    ayna(p('M100,110 C80,104 56,110 44,124 C60,126 80,122 98,116 Z')),  # 3 kırmızı taç yaprakları
    e(100, 76, 30, 40),  # 4 koni çiçek
    ''.join(c(100 + dx, y, 3) for y, dxs in [(48, (-10, 0, 10)), (62, (-20, -10, 0, 10, 20)), (78, (-24, -12, 0, 12, 24)), (94, (-20, -10, 0, 10, 20)), (106, (-10, 0, 10))] for dx in dxs),  # 5 küçük çiçekçikler
])

CICEKLI_KOPEK = C([
    _cim(186),  # 0 çimen
    p('M50,130 C30,118 30,100 40,94 C44,106 50,116 58,122 Z'),  # 1 kuyruk
    e(94, 140, 44, 24),  # 2 gövde
    r(60, 150, 14, 34, 6) + r(114, 150, 14, 34, 6),  # 3 bacaklar
    c(140, 100, 24),  # 4 baş
    e(124, 100, 9, 20, 20),  # 5 sarkık kulak
    nokta(144, 94, 3) + e(162, 108, 7, 5) + cizgi('M150,118 q6,6 12,0'),  # 6 göz, burun, ağız
    r(116, 120, 34, 8, 3) + _cicek(130, 124, 0.35) + _cicek(144, 124, 0.35),  # 7 çiçekli tasma
    _cicek(138, 74, 0.5) + _cicek(30, 170, 0.5) + _cicek(176, 172, 0.45),  # 8 başındaki ve çimendeki çiçekler
], adimlar=[[2], [4], [5], [6], [3], [1], [7], [0, 8]])

CICEKLI_MAYMUN = C([
    _yer() + p('M50,186 C50,150 70,134 100,134 C130,134 150,150 150,186 Z'),  # 0 yer, omuzlar
    ayna(c(56, 92, 16) + c(56, 92, 8)),  # 1 kulaklar
    c(100, 96, 42),  # 2 baş
    p('M100,132 C76,132 66,118 70,104 C76,88 90,92 100,98 C110,92 124,88 130,104 C134,118 124,132 100,132 Z'),  # 3 yüz
    ayna(c(86, 92, 5) + nokta(86, 92, 2.5)),  # 4 gözler
    ayna(c(96, 110, 2)) + cizgi('M88,120 q12,8 24,0'),  # 5 burun delikleri, gülümseme
    ''.join(_cicek(100 + dx, 56 + abs(dx) * 0.2, 0.42) for dx in (-30, -15, 0, 15, 30)),  # 6 çiçek tacı
    ayna(_cicek(30, 170, 0.5)),  # 7 çiçekler
])

CICEKLI_KAPLAN = C([
    _yer(),  # 0 yer
    ayna(p('M60,74 L54,44 L82,58 Z')),  # 1 kulaklar
    p('M100,40 C140,40 160,70 156,110 C152,146 126,160 100,160 C74,160 48,146 44,110 C40,70 60,40 100,40 Z'),  # 2 baş
    ayna(p('M52,96 L70,100 L54,106 Z') + p('M50,120 L68,120 L52,128 Z')) + p('M94,44 L100,62 L106,44 Z'),  # 3 çizgiler
    ayna(e(80, 96, 8, 6) + nokta(80, 96, 3)),  # 4 gözler
    p('M92,116 L108,116 L100,126 Z') + cizgi('M100,126 L100,134 M100,134 q-10,6 -16,0 M100,134 q10,6 16,0'),  # 5 burun, ağız
    ayna(cizgi('M84,126 l-26,-4 M84,132 l-24,4')),  # 6 bıyıklar
    ayna(_cicek(64, 50, 0.5) + _cicek(30, 170, 0.5)),  # 7 kulak ve yerdeki çiçekler
])

CICEKLI_DENIZALTI = C([
    _dalgali(170),  # 0 deniz dibi
    p('M40,110 C40,90 60,80 100,80 L150,80 C176,80 190,96 190,110 C190,124 176,138 150,138 L70,138 C50,138 40,128 40,110 Z'),  # 1 gövde
    r(104, 56, 30, 26, 4) + cizgi('M120,56 L120,40 L132,40'),  # 2 kule, periskop
    c(76, 108, 9) + c(106, 108, 9) + c(136, 108, 9),  # 3 lombozlar
    p('M40,110 L20,94 L20,126 Z') + c(14, 110, 6),  # 4 kuyruk, pervane
    _cicek(76, 108, 0.35) + _cicek(106, 108, 0.35) + _cicek(136, 108, 0.35),  # 5 lombozlardaki çiçekler
    _cicek(112, 48, 0.45) + _cicek(160, 96, 0.4) + _cicek(70, 90, 0.4),  # 6 gövdedeki çiçekler
    c(180, 60, 5) + c(188, 44, 4) + c(194, 30, 3),  # 7 kabarcıklar
])

CICEKLI_FOK = C([
    p('M0,160 C40,150 100,150 130,160 L130,196 L0,196 Z') + _dalgali(176),  # 0 kaya, deniz
    p('M30,150 C10,150 6,136 14,130 C20,140 30,144 40,144 Z'),  # 1 arka yüzgeç
    p('M30,150 C30,110 80,90 120,90 C140,90 150,110 140,130 C128,150 80,156 30,150 Z'),  # 2 gövde
    c(130, 76, 22),  # 3 baş
    nokta(126, 70, 3) + nokta(142, 70, 3) + e(146, 82, 5, 4) + cizgi('M140,88 l18,-2 M140,92 l18,4'),  # 4 gözler, burun, bıyık
    p('M98,132 L82,156 L110,146 Z'),  # 5 ön yüzgeç
    _cicek(120, 54, 0.45) + _cicek(134, 52, 0.45) + _cicek(148, 56, 0.4),  # 6 çiçek tacı
    c(174, 40, 10) + c(174, 40, 4),  # 7 top
])


YENI = {
    'atmaca': ATMACA, 'guve': GUVE, 'florya': FLORYA, 'gerbil': GERBIL, 'marmoset': MARMOSET,
    'zipzip-baligi': ZIPZIP_BALIGI, 'uskumru': USKUMRU, 'findik-faresi': FINDIK_FARESI, 'sariasma': SARIASMA, 'alakarga': ALAKARGA,
    'karli-sinema': KARLI_SINEMA, 'karli-otel': KARLI_OTEL, 'karli-oyuncakci': KARLI_OYUNCAKCI, 'karli-berber': KARLI_BERBER,
    'karli-cicekci': KARLI_CICEKCI, 'kayakci-aslan': KAYAKCI_ASLAN, 'kizakli-fil': KIZAKLI_FIL, 'patenci-panda': PATENCI_PANDA,
    'kardan-yilan': KARDAN_YILAN, 'kizakli-kunduz': KIZAKLI_KUNDUZ,
    'transpalet': TRANSPALET, 'teleskopik-yukleyici': TELESKOPIK_YUKLEYICI, 'tuz-serpme-araci': TUZ_SERPME_ARACI,
    'yuk-helikopteri': YUK_HELIKOPTERI, 'sepetli-bisiklet': SEPETLI_BISIKLET, 'uzaktan-kumandali-araba': UZAKTAN_KUMANDALI_ARABA,
    'mars-helikopteri': MARS_HELIKOPTERI, 'mini-yukleyici': MINI_YUKLEYICI, 'yol-freze-makinesi': YOL_FREZE_MAKINESI,
    'karpuz-kamyonu': KARPUZ_KAMYONU,
    'tarhun': TARHUN, 'sarimsak-orgusu': SARIMSAK_ORGUSU, 'meyveli-smoothie': MEYVELI_SMOOTHIE,
    'kuru-domates-dizisi': KURU_DOMATES_DIZISI, 'fasulye-filizi': FASULYE_FILIZI, 'turunc': TURUNC,
    'seftali-agaci': SEFTALI_AGACI, 'visne-agaci': VISNE_AGACI, 'pirinc-tarlasi': PIRINC_TARLASI, 'meyve-piramidi': MEYVE_PIRAMIDI,
    'kitap-rafi-duzenleyen-dinozor': KITAP_RAFI_DUZENLEYEN_DINOZOR, 'kaplumbaga-besleyen-dinozor': KAPLUMBAGA_BESLEYEN_DINOZOR,
    'bilye-oynayan-dinozor': BILYE_OYNAYAN_DINOZOR, 'saat-kuran-dinozor': SAAT_KURAN_DINOZOR,
    'patates-soyan-dinozor': PATATES_SOYAN_DINOZOR, 'kalem-acan-dinozor': KALEM_ACAN_DINOZOR,
    'hamur-acan-dinozor': HAMUR_ACAN_DINOZOR, 'fener-tutan-dinozor': FENER_TUTAN_DINOZOR,
    'meyve-yikayan-dinozor': MEYVE_YIKAYAN_DINOZOR, 'kapi-zili-calan-dinozor': KAPI_ZILI_CALAN_DINOZOR,
    'yaban-sumbulu': YABAN_SUMBULU, 'ipek-cicegi': IPEK_CICEGI, 'mavi-yasemin': MAVI_YASEMIN, 'allamanda': ALLAMANDA,
    'waratah': WARATAH, 'cicekli-kopek': CICEKLI_KOPEK, 'cicekli-maymun': CICEKLI_MAYMUN, 'cicekli-kaplan': CICEKLI_KAPLAN,
    'cicekli-denizalti': CICEKLI_DENIZALTI, 'cicekli-fok': CICEKLI_FOK,
}
assert len(YENI) == 60, len(YENI)
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
