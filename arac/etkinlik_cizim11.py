"""Parti 11 (14 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (mirket, kardan-robot, buz-sarayi, uzay-kapsulu, parasut, feslegen,
domates-fidesi, cicekli-balkon, cicek-kolye, peygamber-cicegi) x=100'e göre simetrik çizildi.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim10  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import ters
from etkinlik_cizim9 import _d

# ================= Hayvanlar =================

ORNITORENK = C([
    deniz(176, 5),  # 0 su
    p('M150,120 C176,116 196,126 194,140 C180,146 162,142 148,136 Z'),  # 1 kuyruk
    p('M70,140 L58,160 L78,158 Z') + p('M130,142 L126,164 L144,158 Z'),  # 2 ayaklar
    e(104,124,52,26),  # 3 gövde
    c(56,112,20),  # 4 baş
    p('M42,104 C24,98 6,104 4,114 C6,124 24,126 42,120 Z') + cizgi('M10,114 L36,113'),  # 5 gaga
    nokta(58,104,3.5),  # 6 göz
], adimlar=[[3], [4], [5], [1], [2, 6], [0]])

ALPAKA = C([
    r(64,140,14,46,5) + r(84,142,14,44,5) + r(118,142,14,44,5) + r(138,140,14,46,5),  # 0 bacaklar
    p('M60,120 C54,96 80,92 100,96 C124,90 152,96 156,120 C160,146 140,152 108,150 C76,152 56,146 60,120 Z'),  # 1 kabarık gövde
    p('M60,124 C50,104 48,80 52,60 L80,60 C80,80 80,100 84,120 Z'),  # 2 boyun
    c(66,48,22),  # 3 baş (yünlü)
    e(52,24,5,11,-15) + e(80,24,5,11,15),  # 4 kulaklar
    e(64,58,12,9) + nokta(58,46,3.5) + nokta(74,46,3.5) + cizgi('M60,60 Q64,64 68,60'),  # 5 yüz
    cizgi('M56,32 q4,-6 8,0 q4,-6 8,0'),  # 6 perçem
], adimlar=[[3], [4, 5, 6], [2], [1], [0]])

HINDI = C([
    ''.join(g(104,112, e(0,-56,13,30), 1, a) for a in range(-80, 81, 20)),  # 0 kuyruk tüyleri
    ''.join(g(104,112, e(0,-40,9,18), 1, a) for a in range(-70, 71, 20)),  # 1 iç tüyler
    e(104,126,34,38),  # 2 gövde
    cizgi('M92,162 L88,186 M80,186 L96,186 M116,162 L120,186 M112,186 L128,186'),  # 3 ayaklar
    c(104,80,18),  # 4 baş
    cokgen([(100,88), (110,88), (105,98)]) + p('M110,92 C116,98 116,110 108,112 C104,106 106,98 108,94 Z')
    + nokta(98,76,3) + nokta(112,76,3),  # 5 gaga, sarkık, gözler
], adimlar=[[2], [4], [5], [0], [1], [3]])

KIRLANGIC = C([
    cizgi('M4,176 L196,176 M40,176 L40,196 M160,176 L160,196'),  # 0 tel
    p('M64,120 L14,150 L26,126 L4,128 Z'),  # 1 çatallı kuyruk
    p('M100,104 C120,70 160,52 196,54 C164,74 140,96 116,120 Z'),  # 2 kanat
    e(96,124,40,20,-15),  # 3 gövde
    p('M84,134 C100,140 124,136 134,124 C120,130 100,132 84,128 Z'),  # 4 karın
    c(132,104,16),  # 5 baş
    cokgen([(146,100), (160,104), (146,108)]) + nokta(136,100,3.5),  # 6 gaga, göz
], adimlar=[[3], [5], [6], [2], [1], [4, 0]])

OKAPI = C([
    r(58,128,14,52,4) + r(80,130,14,50,4) + r(126,130,14,50,4) + r(146,128,14,52,4),  # 0 bacaklar
    cizgi('M58,146 h14 M58,156 h14 M58,166 h14 M80,148 h14 M80,158 h14 M80,168 h14'
          ' M126,148 h14 M126,158 h14 M126,168 h14 M146,146 h14 M146,156 h14 M146,166 h14'),  # 1 çizgiler
    e(110,108,58,30),  # 2 gövde
    p('M60,104 C50,84 50,60 56,40 L78,44 C76,66 78,86 86,100 Z'),  # 3 boyun
    p('M54,40 C50,24 76,18 84,30 L84,54 C70,58 54,52 54,40 Z'),  # 4 baş
    e(48,26,5,12,-30) + e(84,20,5,12,25),  # 5 kulaklar
    nokta(70,34,3.5) + e(80,50,6,5),  # 6 göz, burun
], adimlar=[[2], [3], [4], [5, 6], [0], [1]])

DENIZ_ASLANI = C([
    deniz(180, 5),  # 0 su
    r(40,150,120,30,10),  # 1 kaya
    p('M70,150 C40,150 20,140 24,128 C40,132 54,136 74,136 Z'),  # 2 arka yüzgeç
    p('M74,150 C60,110 70,70 100,56 C120,60 130,90 124,150 Z'),  # 3 gövde
    p('M104,120 C120,128 136,140 140,150 L112,150 Z'),  # 4 ön yüzgeç
    c(104,52,20),  # 5 baş
    e(118,58,12,9) + nokta(100,44,3.5) + nokta(126,54,3) + cizgi('M120,62 L140,60 M120,66 L140,68'),  # 6 burun, göz, bıyık
    c(116,18,10),  # 7 top
], adimlar=[[3], [5], [6], [4, 2], [7], [1, 0]])

KIRKAYAK = C([
    ''.join(cizgi(f'M{x},{y + 8} L{x - 6},{y + 22} M{x},{y - 8} L{x - 6},{y - 22}')
            for x, y in [(40,140), (64,128), (88,120), (112,116), (136,116)]),  # 0 bacaklar
    c(40,140,14) + c(64,128,14) + c(88,120,14) + c(112,116,14) + c(136,116,14),  # 1 halkalar
    c(160,108,18),  # 2 baş
    nokta(154,104,3.5) + nokta(168,104,3.5) + cizgi('M154,116 Q160,120 166,116')
    + cizgi('M152,92 C148,76 140,70 132,68 M168,92 C172,76 180,70 188,68'),  # 3 yüz, antenler
    cizgi('M4,166 C60,156 140,170 196,160'),  # 4 yer
], adimlar=[[2], [3], [1], [0], [4]])

CITA = C([
    p('M150,120 C180,124 194,150 186,176 C182,166 176,150 156,138 Z'),  # 0 kuyruk
    r(56,132,12,50,4) + r(76,134,12,48,4) + r(126,134,12,48,4) + r(144,132,12,50,4),  # 1 bacaklar
    e(104,116,56,24),  # 2 gövde
    e(48,98,24,20),  # 3 baş
    c(30,80,5) + c(66,80,5),  # 4 kulaklar
    nokta(40,92,3.5) + nokta(56,92,3.5) + e(48,104,5,3.5,0,'currentColor')
    + cizgi('M40,95 C34,104 34,110 38,116 M56,95 C62,104 62,110 58,116 M44,110 Q48,114 52,110'),  # 5 yüz, gözyaşı çizgisi
    ''.join(c(x, y, 3) for x, y in [(80,106), (96,100), (112,108), (128,100), (140,114), (90,122), (120,124), (70,118)]),  # 6 benekler
], adimlar=[[3], [4, 5], [2], [1], [0], [6]])

SEMENDER = C([
    cizgi('M4,170 C60,160 140,176 196,166'),  # 0 yer
    p('M60,126 C30,130 12,150 6,170 C24,150 44,142 62,140 Z'),  # 1 kuyruk
    e(58,148,10,6,30) + e(132,148,10,6,-30) + e(70,108,10,6,-30) + e(124,108,10,6,30),  # 2 ayaklar
    e(96,126,40,16,-5),  # 3 gövde
    e(148,118,22,16),  # 4 baş
    ''.join(c(x, y, 4) for x, y in [(80,122), (98,120), (116,124), (66,130)]),  # 5 benekler
    nokta(154,110,3.5) + cizgi('M156,126 Q164,128 168,122'),  # 6 göz, ağız
], adimlar=[[3], [4], [6], [2], [1], [5, 0]])

MIRKET = C([
    p('M60,190 C60,170 140,170 140,190 Z'),  # 0 tümsek
    ayna(e(84,180,10,8)),  # 1 ayaklar
    p('M70,176 C60,130 70,90 100,84 C130,90 140,130 130,176 Z'),  # 2 gövde
    e(100,140,16,30),  # 3 karın
    ayna(p('M80,112 C70,120 72,130 86,128 Z')),  # 4 kollar
    ayna(c(78,54,7)),  # 5 kulaklar
    e(100,60,22,26),  # 6 baş
    ayna(e(90,56,7,9) + nokta(90,57,3.5)) + p('M96,74 L104,74 L100,80 Z', 'currentColor'),  # 7 göz halkaları, burun
], adimlar=[[6], [5, 7], [2], [3, 4], [1], [0]])

# ================= Kış =================

KARDAN_ROBOT = C([
    ayna(cizgi('M66,120 L30,96 L24,84 M30,96 L18,98')),  # 0 dal kollar
    r(56,124,88,66,10),  # 1 gövde (kar)
    r(62,62,76,62,8),  # 2 baş (kar)
    ayna(r(74,40,8,22,2) + c(78,36,6)),  # 3 antenler
    ayna(r(74,80,18,14,3)) + r(84,104,32,8,2),  # 4 gözler, ağız
    ayna(c(84,144,7) + c(84,168,7)) + r(92,140,16,40,3),  # 5 düğmeler, panel
], adimlar=[[1], [2], [4], [3], [5], [0]])

KIZAKTA_COCUK = C([
    p('M0,150 L200,96 L200,200 L0,200 Z'),  # 0 yamaç
    p('M40,150 L150,120 C164,116 170,128 158,134 L48,164 Z') + cizgi('M40,150 C30,146 26,156 34,160'),  # 1 kızak
    p('M70,134 C70,110 110,100 118,126 Z'),  # 2 mont
    r(110,122,40,12,6),  # 3 bacaklar
    c(90,96,16),  # 4 baş
    p('M74,92 C74,72 106,72 106,92 Z') + c(90,72,6),  # 5 bere
    nokta(86,98,2.6) + nokta(96,98,2.6) + cizgi('M86,106 Q91,110 96,106') + p('M76,112 L40,104 L44,116 Z'),  # 6 yüz, atkı
], adimlar=[[1], [4, 5], [2], [3, 6], [0]])

def _bx(t):
    return 8 * (1 - t) ** 3 + 180 * (1 - t) ** 2 * t + 420 * (1 - t) * t * t + 192 * t ** 3


def _by(t):
    return 120 * (1 - t) ** 3 + 198 * (1 - t) ** 2 * t + 198 * (1 - t) * t * t + 120 * t ** 3


KARLI_KOPRU = C([
    p('M0,160 C40,150 160,150 200,160 L200,200 L0,200 Z'),  # 0 buzlu dere
    p('M10,130 C60,80 140,80 190,130 L190,146 C140,100 60,100 10,146 Z'),  # 1 kemer
    p('M8,128 C60,76 140,76 192,128 L192,120 C140,66 60,66 8,120 Z'),  # 2 kar örtüsü
    cizgi('M8,104 C60,50 140,50 192,104') + ''.join(cizgi(f'M{_bx(t):.1f},{_by(t):.1f} L{_bx(t):.1f},{_by(t) - 16:.1f}')
                                                    for t in (0.12, 0.26, 0.4, 0.5, 0.6, 0.74, 0.88)),  # 3 korkuluk
    e(40,178,14,5) + e(150,182,18,5),  # 4 buz parçaları
    ''.join(c(x, y, 3) for x, y in [(30,30), (70,20), (110,40), (150,16), (180,44), (54,56), (140,60)]),  # 5 kar
], adimlar=[[1], [2], [3], [0, 4], [5]])

KARDAN_TIRTIL = C([
    cizgi('M4,176 C60,170 140,180 196,172'),  # 0 kar
    c(40,150,22) + c(76,140,24) + c(112,132,26),  # 1 kar topları
    c(152,110,30),  # 2 baş
    cizgi('M140,82 C136,64 128,58 120,56 M164,82 C168,64 176,58 184,56') + c(120,56,5) + c(184,56,5),  # 3 antenler
    nokta(142,106,4) + nokta(162,106,4) + cokgen([(150,114), (154,114), (170,120)]) + cizgi('M140,124 Q152,132 164,124'),  # 4 yüz
    p('M126,132 C140,140 166,140 178,132 L180,142 C164,150 140,150 124,142 Z') + p('M166,142 L172,166 L182,162 L176,140 Z'),  # 5 atkı
], adimlar=[[2], [4], [3], [1], [5], [0]])

YILBASI_TRENI = C([
    cizgi('M4,184 L196,184') + ''.join(cizgi(f'M{x},184 l-6,10') for x in range(14, 200, 20)),  # 0 ray
    r(12,120,60,46,4) + r(78,128,46,38,4),  # 1 vagonlar
    r(20,96,24,24,2) + r(46,104,20,16,2) + r(86,104,30,24,2) + cizgi('M32,96 v24 M20,108 h24 M101,104 v24 M86,116 h30'),  # 2 hediyeler
    r(130,96,52,70,6) + r(160,70,22,30,3),  # 3 lokomotif
    p('M128,96 L188,96 L188,90 L128,90 Z') + r(136,60,12,30,3) + c(142,46,8) + c(150,34,6),  # 4 çatı, baca, duman
    c(30,174,10) + c(56,174,10) + c(92,174,10) + c(112,174,10) + c(146,172,12) + c(172,172,12),  # 5 tekerler
    r(160,110,16,16,3) + cokgen(yildiz(144,124,8,3.5)),  # 6 pencere, yıldız
], adimlar=[[3], [4], [1], [5], [2, 6], [0]])

KARTOPU_SAVASI = C([
    p('M0,170 C50,160 150,160 200,170 L200,200 L0,200 Z'),  # 0 kar
    p('M8,170 C8,140 44,136 56,150 L60,170 Z') + p('M140,170 C144,148 180,140 192,170 Z'),  # 1 siperler
    p('M30,150 C30,120 70,116 72,150 Z') + p('M128,150 C130,118 170,120 170,150 Z'),  # 2 montlar
    c(50,106,16) + c(150,106,16),  # 3 başlar
    p('M34,102 C34,82 66,82 66,102 Z') + p('M134,102 C134,82 166,82 166,102 Z'),  # 4 bereler
    nokta(44,108,2.5) + nokta(56,108,2.5) + nokta(144,108,2.5) + nokta(156,108,2.5)
    + cizgi('M44,116 Q50,120 56,116 M144,116 Q150,120 156,116') + rr(64,118,26,8,4,-40) + rr(110,118,26,8,4,40),  # 5 yüzler, kollar
    c(100,70,9) + cizgi('M88,76 l-6,3 M88,66 l-6,-3'),  # 6 kartopu
], adimlar=[[3, 4], [5], [2], [6], [1], [0]])

KARDAN_KOPEK = C([
    p('M0,176 C60,170 140,170 200,176 L200,200 L0,200 Z'),  # 0 kar
    c(150,150,8),  # 1 kuyruk
    e(104,148,44,32),  # 2 gövde
    e(76,174,14,8) + e(120,176,14,8),  # 3 patiler
    e(64,84,14,26,20) + e(128,84,14,26,-20),  # 4 kulaklar
    c(96,96,32),  # 5 baş
    e(96,110,14,10) + nokta(96,104,5) + nokta(84,90,3.5) + nokta(108,90,3.5) + cizgi('M90,116 Q96,120 102,116'),  # 6 yüz
    p('M70,124 C84,132 108,132 122,124 L124,134 C108,142 84,142 68,134 Z') + p('M110,134 L114,156 L124,152 L120,132 Z'),  # 7 atkı
], adimlar=[[5], [4, 6], [2], [7], [3, 1], [0]])

BUZ_SARAYI = C([
    p('M0,184 L200,184 L200,200 L0,200 Z'),  # 0 zemin
    ayna(r(14,90,30,94,2) + cokgen([(10,90), (29,54), (48,90)])),  # 1 yan kuleler
    r(44,110,112,74,2),  # 2 duvar
    r(70,70,60,40,2) + cokgen([(64,70), (100,22), (136,70)]),  # 3 orta kule
    cokgen(yildiz(100,14,8,3.5)),  # 4 yıldız
    p('M84,184 L84,150 C84,130 116,130 116,150 L116,184 Z'),  # 5 kapı
    ayna(p('M22,120 L36,120 L36,108 C36,100 22,100 22,108 Z') + p('M56,140 L72,140 L72,126 C72,118 56,118 56,126 Z'))
    + c(100,90,9),  # 6 pencereler
    ''.join(cizgi(f'M{x},110 l0,10') for x in [52,64,76,124,136,148]),  # 7 sarkıtlar
], adimlar=[[2], [1], [3], [5, 6], [4, 7], [0]])

KARDAN_FIL = C([
    p('M0,180 C60,172 140,172 200,180 L200,200 L0,200 Z'),  # 0 kar
    r(60,150,22,30,8) + r(118,150,22,30,8),  # 1 bacaklar
    e(100,136,52,34),  # 2 gövde
    e(48,88,24,30) + e(152,88,24,30),  # 3 kulaklar
    c(100,86,34),  # 4 baş
    p('M90,106 C88,130 94,150 110,156 C116,154 116,148 110,146 C102,142 104,126 108,108 Z'),  # 5 hortum
    nokta(86,80,4) + nokta(114,80,4) + p('M74,58 C74,36 126,36 126,58 Z') + c(100,34,7),  # 6 gözler, bere
], adimlar=[[4], [3], [5, 6], [2], [1], [0]])

KAR_SEMSIYESI = C([
    p('M0,180 C60,172 140,172 200,180 L200,200 L0,200 Z'),  # 0 kar
    p('M20,90 C30,40 170,40 180,90 C160,80 140,80 120,90 C110,80 90,80 80,90 C60,80 40,80 20,90 Z'),  # 1 şemsiye
    cizgi('M100,44 L100,36 M80,90 L100,46 L120,90') + p('M98,90 L98,150 C98,160 84,160 84,150 L90,150 C90,154 92,154 92,150 L92,90 Z'),  # 2 sap
    p('M72,180 C70,150 80,130 100,128 C120,130 130,150 128,180 Z'),  # 3 mont
    c(100,110,18),  # 4 baş
    nokta(94,110,2.6) + nokta(106,110,2.6) + cizgi('M94,118 Q100,122 106,118'),  # 5 yüz
    ''.join(c(x, y, 3.5) for x, y in [(20,20), (50,14), (150,16), (184,26), (30,120), (170,120), (16,150), (186,150)]),  # 6 kar
], adimlar=[[1], [2], [4, 5], [3], [6, 0]])

# ================= Taşıtlar =================

PARASUT = C([
    p('M0,186 C60,178 140,178 200,186 L200,200 L0,200 Z'),  # 0 çimen
    p('M20,70 C20,20 180,20 180,70 C160,62 140,62 120,70 C110,62 90,62 80,70 C60,62 40,62 20,70 Z'),  # 1 kubbe
    cizgi('M60,34 C60,50 66,62 80,70 M140,34 C140,50 134,62 120,70 M100,24 L100,66'),  # 2 dilimler
    cizgi('M20,70 L88,130 M80,70 L94,128 M120,70 L106,128 M180,70 L112,130'),  # 3 ipler
    r(86,126,28,30,8),  # 4 gövde
    c(100,116,12),  # 5 kask/baş
    ayna(r(88,154,8,20,3)) + nokta(96,116,2.4) + nokta(104,116,2.4),  # 6 bacaklar, gözler
], adimlar=[[1], [2], [3], [5, 4], [6], [0]])

YELKEN_SORFU = C([
    deniz(160, 7),  # 0 deniz
    p('M20,156 C60,146 150,146 184,152 C170,162 60,166 20,156 Z'),  # 1 sörf tahtası
    cizgi('M96,150 L96,20'),  # 2 direk
    p('M98,22 C150,40 170,100 150,140 L98,140 Z'),  # 3 yelken
    p('M98,60 C130,64 150,80 158,100 L98,100 Z'),  # 4 yelken şeridi
    cizgi('M98,120 L70,112') + c(66,96,10) + p('M58,150 L62,108 L76,108 L80,150 Z'),  # 5 sörfçü
], adimlar=[[1], [2], [3], [4], [5], [0]])

KURTARMA_BOTU = C([
    deniz(150, 6),  # 0 deniz
    p('M14,116 L186,116 L170,150 L30,150 Z'),  # 1 gövde
    r(58,84,84,32,6),  # 2 kabin
    r(68,92,18,14,3) + r(92,92,18,14,3) + r(116,92,18,14,3),  # 3 camlar
    c(44,134,10) + c(44,134,5) + c(156,134,10) + c(156,134,5),  # 4 can simitleri
    r(94,62,12,22,2) + e(100,58,12,5),  # 5 ışık
    cizgi('M20,124 L180,124'),  # 6 şerit
], adimlar=[[1], [2], [3], [6, 4], [5], [0]])

UZAY_KAPSULU = C([
    ''.join(c(x, y, 2) for x, y in [(20,20), (40,60), (170,30), (180,80), (24,120), (176,150), (50,180), (150,186)]),  # 0 yıldızlar
    p('M80,150 L120,150 L112,176 L88,176 Z'),  # 1 alev ağzı
    p('M100,20 C116,20 150,110 150,150 L50,150 C50,110 84,20 100,20 Z'),  # 2 kapsül
    c(100,84,16) + c(100,84,10),  # 3 pencere
    r(70,124,60,10,3),  # 4 şerit
    ayna(p('M52,130 L30,158 L50,150 Z')),  # 5 iticiler
    p('M90,176 C92,190 108,190 110,176 Z'),  # 6 alev
], adimlar=[[2], [3], [4], [5], [1, 6], [0]])

UCAN_ARABA = C([
    ''.join(e(x, y, 22, 9) for x, y in [(30,170), (170,176), (100,186)]),  # 0 bulutlar
    p('M20,110 C20,96 40,90 60,90 L76,64 C80,58 124,58 130,64 L150,90 C170,90 184,98 184,114 L184,124 L20,124 Z'),  # 1 gövde
    p('M82,68 L124,68 L140,90 L70,90 Z') + cizgi('M104,68 L104,90'),  # 2 camlar
    e(52,134,22,8) + e(152,134,22,8),  # 3 uçan tekerler
    p('M10,100 L24,92 L24,112 L10,118 Z') + p('M194,100 L180,92 L180,112 L194,118 Z'),  # 4 kanatçıklar
    c(176,106,5) + r(30,104,14,6,3),  # 5 farlar
    cizgi('M40,146 l-6,10 M60,146 l0,12 M144,146 l0,12 M164,146 l6,10'),  # 6 itiş
], adimlar=[[1], [2], [3], [4, 5], [6, 0]])

KUM_ARABASI = C([
    p('M0,170 C50,150 90,176 140,160 C170,150 190,158 200,164 L200,200 L0,200 Z'),  # 0 kum tepesi
    c(44,150,22) + c(156,150,22),  # 1 tekerler
    c(44,150,9) + c(156,150,9),  # 2 jantlar
    p('M24,140 L60,118 L140,118 L178,136 L178,146 L24,148 Z'),  # 3 gövde
    cizgi('M60,118 L76,80 L128,80 L140,118 M76,80 L70,118') + c(104,104,12),  # 4 kafes, sürücü başı
    p('M92,100 C92,86 116,86 116,100 Z'),  # 5 kask
], adimlar=[[3], [1], [2], [4], [5], [0]])

YEMEK_KAMYONU = C([
    cizgi('M4,186 L196,186'),  # 0 yol
    r(14,70,130,96,8) + p('M144,100 L180,100 L194,126 L194,166 L144,166 Z'),  # 1 gövde, kabin
    r(26,86,90,40,4) + cizgi('M26,104 L116,104'),  # 2 servis penceresi
    p('M20,76 L122,76 L132,64 L10,64 Z') + cizgi('M30,76 l-4,12 M50,76 l-4,12 M70,76 l-4,12 M90,76 l-4,12 M110,76 l-4,12'),  # 3 tente
    p('M150,108 L176,108 L186,126 L150,126 Z'),  # 4 kabin camı
    c(44,168,16) + c(156,168,16) + c(44,168,6) + c(156,168,6),  # 5 tekerler
    e(70,40,30,14) + c(58,40,5) + c(72,36,5) + c(84,42,5),  # 6 tabela (pizza/yemek)
    cizgi('M70,54 L70,64'),  # 7 tabela çubuğu
], adimlar=[[1], [5], [2], [3, 4], [6, 7], [0]])

BAGAJ_ARABASI = C([
    cizgi('M4,184 L196,184'),  # 0 zemin
    r(20,120,60,40,6) + p('M40,120 L48,86 L76,86 L80,120 Z'),  # 1 çekici
    r(96,130,94,30,3),  # 2 römork
    r(100,96,30,34,4) + r(134,106,26,24,4) + r(162,90,24,40,4),  # 3 valizler
    cizgi('M108,96 C108,86 122,86 122,96 M142,106 C142,98 152,98 152,106 M168,90 C168,80 180,80 180,90'),  # 4 tutacaklar
    c(36,164,12) + c(68,164,12) + c(112,166,10) + c(174,166,10),  # 5 tekerler
    cizgi('M80,146 L96,146') + c(60,110,8),  # 6 bağlantı, sürücü
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

OYUNCAK_TREN = C([
    r(0,176,200,10,2),  # 0 halı
    r(10,118,52,40,4) + r(70,118,52,40,4),  # 1 vagonlar
    c(22,110,10) + r(80,98,16,20,2) + r(98,106,16,12,2),  # 2 yükler (top, küpler)
    r(130,96,58,62,6),  # 3 lokomotif
    r(126,86,66,10,3) + r(140,62,14,24,3),  # 4 çatı, baca
    r(160,106,20,18,3),  # 5 pencere
    c(24,164,10) + c(50,164,10) + c(84,164,10) + c(110,164,10) + c(144,164,10) + c(176,164,10),  # 6 tekerler
    cizgi('M62,140 L70,140 M122,140 L130,140') + cizgi('M147,56 C150,40 166,40 162,24') + c(166,20,6),  # 7 bağlar, duman
], adimlar=[[3], [4, 5], [1], [6], [2, 7], [0]])

TEKERLEKLI_PATEN = C([
    cizgi('M4,186 L196,186'),  # 0 zemin
    p('M50,40 L110,40 L114,120 C140,124 170,130 176,148 L176,158 L46,158 L46,120 Z'),  # 1 bot
    r(40,30,76,16,6),  # 2 üst bant
    cizgi('M80,60 L104,66 M80,76 L104,82 M80,92 L106,98 M80,108 L108,114'),  # 3 bağcıklar
    r(42,158,136,8,3),  # 4 taban
    c(60,174,12) + c(94,174,12) + c(128,174,12) + c(162,174,12),  # 5 tekerler
    cokgen(yildiz(70,128,10,4)),  # 6 yıldız
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

# ================= Meyve ve sebze =================

SEKER_KAMISI = C([
    cizgi('M4,188 L196,188'),  # 0 toprak
    r(46,30,16,158,6) + r(92,50,16,138,6) + r(138,20,16,168,6),  # 1 kamışlar
    cizgi('M46,70 h16 M46,110 h16 M46,150 h16 M92,90 h16 M92,130 h16 M92,170 h16 M138,60 h16 M138,100 h16 M138,140 h16'),  # 2 boğumlar
    p('M54,30 C30,10 14,14 4,20 C24,22 40,30 52,40 Z') + p('M54,30 C70,6 86,4 96,8 C80,16 68,26 58,40 Z'),  # 3 yapraklar 1
    p('M100,50 C82,30 70,32 62,36 C78,40 90,48 98,58 Z') + p('M146,20 C170,0 186,4 196,10 C178,14 162,22 150,32 Z')
    + p('M146,20 C130,4 120,6 112,10 C126,14 136,22 142,32 Z'),  # 4 yapraklar 2
], adimlar=[[1], [2], [3], [4], [0]])

MEYVE_SISI = C([
    cizgi('M20,176 L184,24'),  # 0 şiş
    rr(28,140,30,30,6,-42),  # 1 kavun küpü
    e(70,124,14,18,-42) + cizgi('M70,108 L74,98'),  # 2 çilek
    c(100,98,14),  # 3 üzüm/portakal
    rr(116,62,28,22,4,-42),  # 4 ananas
    c(152,48,10) + c(162,36,8),  # 5 yaban mersini
    ''.join(nokta(x, y, 1.6) for x, y in [(66,120), (74,124), (70,132)]) + cizgi('M92,98 L108,98 M100,90 L100,106'),  # 6 desenler
], adimlar=[[0], [1], [2], [3], [4], [5, 6]])

FESLEGEN = C([
    p('M60,140 L140,140 L132,192 L68,192 Z') + r(54,130,92,14,4),  # 0 saksı
    cizgi('M100,130 L100,40'),  # 1 sap
    ayna(p('M98,120 C70,128 50,110 54,96 C70,96 90,104 98,116 Z')),  # 2 alt yapraklar
    ayna(p('M98,90 C76,94 62,80 64,68 C78,68 92,76 98,86 Z')),  # 3 orta yapraklar
    ayna(p('M98,62 C84,62 76,52 78,44 C88,44 96,50 98,58 Z')) + e(100,36,7,10),  # 4 üst yapraklar
    ayna(cizgi('M96,112 C80,110 68,104 60,98 M96,84 C82,82 74,78 68,72')),  # 5 damarlar
], adimlar=[[0], [1], [2], [3], [4], [5]])

BIBERIYE = C([
    p('M50,150 L150,150 L140,192 L60,192 Z'),  # 0 saksı
    cizgi('M100,150 L100,20 M100,150 C80,110 66,70 60,34 M100,150 C120,110 134,70 140,34'),  # 1 dallar
    ''.join(e(100 + dx, y, 3, 9, a) for y in range(30, 140, 14) for dx, a in [(-6, -30), (6, 30)]),  # 2 orta iğneler
    ''.join(e(60 + (y - 34) * 0.25 + dx, y, 3, 8, a) for y in range(40, 120, 14) for dx, a in [(-6, -30), (6, 30)]),  # 3 sol
    ''.join(e(140 - (y - 34) * 0.25 + dx, y, 3, 8, a) for y in range(40, 120, 14) for dx, a in [(-6, -30), (6, 30)]),  # 4 sağ
], adimlar=[[0], [1], [2], [3], [4]])

RAMBUTAN = C([
    daire_etrafi(70,120,0,16, lambda a: cizgi('M0,-38 C4,-46 -2,-52 4,-56')),  # 0 tüyler 1
    c(70,120,38),  # 1 meyve
    daire_etrafi(150,130,0,12, lambda a: cizgi('M0,-28 C3,-34 -2,-38 3,-42')),  # 2 tüyler 2
    c(150,130,28),  # 3 açık meyve kabuğu
    e(150,130,18,20),  # 4 beyaz iç
    e(150,130,6,8),  # 5 çekirdek
    p('M70,82 C60,60 74,40 96,36 C90,54 84,68 76,84 Z'),  # 6 yaprak
], adimlar=[[1], [0], [3], [2], [4, 5], [6]])

SEBZE_BAHCESI = C([
    r(4,150,192,46,6),  # 0 toprak
    cizgi('M4,166 L196,166 M4,182 L196,182'),  # 1 sıralar
    ''.join(p(f'M{x},150 C{x - 10},128 {x - 6},116 {x},110 C{x + 6},116 {x + 10},128 {x},150 Z') for x in [20, 44]),  # 2 havuç yaprakları
    c(78,136,14) + c(106,136,14) + cizgi('M70,132 Q78,126 86,132 M98,132 Q106,126 114,132'),  # 3 lahanalar
    r(150,40,6,110,2) + r(118,62,70,8,3),  # 4 korkuluk direği
    p('M134,60 L172,60 L166,112 L140,112 Z') + c(153,34,12) + p('M137,26 L169,26 L161,8 L145,8 Z') + r(132,24,42,5,2),  # 5 gömlek, baş, şapka
    nokta(149,34,2) + nokta(157,34,2) + cizgi('M148,40 Q153,44 158,40') + c(30,30,12)
    + daire_etrafi(30,30,0,8, lambda a: cizgi('M0,-16 L0,-22')),  # 6 yüz, güneş
], adimlar=[[0, 1], [2], [3], [4], [5], [6]])

DOMATES_FIDESI = C([
    p('M54,150 L146,150 L136,192 L64,192 Z') + r(48,140,104,14,4),  # 0 saksı
    cizgi('M100,140 L100,30'),  # 1 sap
    ayna(cizgi('M100,110 C80,100 70,86 64,70 M100,70 C84,64 76,54 72,40')),  # 2 dallar
    ayna(p('M64,70 C50,64 44,52 50,44 C60,48 66,58 66,68 Z') + p('M72,40 C62,32 60,22 66,16 C74,20 76,30 74,40 Z')),  # 3 yapraklar
    ayna(c(76,100,11) + c(84,122,10)) + c(100,52,10),  # 4 domatesler
    ayna(cizgi('M72,90 l4,-4 l4,4 M80,113 l4,-4 l4,4')) + cizgi('M96,42 l4,-4 l4,4'),  # 5 sapçıklar
], adimlar=[[0], [1], [2], [3], [4], [5]])

ADACAYI = C([
    r(52,160,96,32,6),  # 0 kase
    cizgi('M100,160 L100,60 M100,140 L66,100 M100,130 L134,90'),  # 1 saplar
    e(100,48,14,26) + e(60,90,12,24,-40) + e(140,80,12,24,40),  # 2 tepe yapraklar
    e(80,128,12,22,-60) + e(122,118,12,22,60),  # 3 yan yapraklar
    cizgi('M100,30 L100,66 M60,72 L64,104 M140,62 L136,94'),  # 4 damarlar
    ''.join(c(x, y, 4) for x, y in [(70,176), (90,170), (110,176), (130,170)]),  # 5 kase deseni
], adimlar=[[0], [1], [2], [3], [4], [5]])

MEYVE_SANDIGI = C([
    r(20,100,160,90,4),  # 0 sandık
    cizgi('M20,130 L180,130 M20,160 L180,160 M60,100 L60,190 M140,100 L140,190'),  # 1 tahtalar
    c(48,92,18) + c(84,86,18) + c(120,90,18) + c(156,88,18),  # 2 meyveler
    p('M48,74 C50,66 56,62 62,62 C58,70 54,74 48,76 Z') + cizgi('M84,68 L86,60') + e(120,72,6,4) + cizgi('M156,70 L154,62'),  # 3 saplar
    ''.join(nokta(x, y, 1.6) for x, y in [(80,82), (88,90), (84,94)]),  # 4 çilek noktaları
], adimlar=[[0], [1], [2], [3], [4]])

KABAK_CICEGI = C([
    cizgi('M4,186 L196,186'),  # 0 toprak
    p('M30,60 C10,40 30,10 60,24 C80,4 110,20 100,46 C120,50 120,80 96,84 C80,100 40,90 30,60 Z')
    + cizgi('M96,84 L62,52 M62,52 L44,36 M62,52 L76,24 M62,52 L40,66 M80,68 L104,56'),  # 1 büyük yaprak
    rr(40,120,120,34,17,-8),  # 2 kabak
    cizgi('M60,130 C80,126 110,124 140,118'),  # 3 kabak çizgisi
    p('M150,120 C160,110 170,96 174,80 L186,84 C182,100 172,116 158,128 Z'),  # 4 çiçek sapı
    p('M176,82 C160,60 164,30 180,20 C196,30 200,60 186,84 Z') + cizgi('M180,28 L180,76 M172,40 L176,72 M188,40 L184,72'),  # 5 sarı çiçek
    cizgi('M100,84 L100,118'),  # 6 yaprak sapı
], adimlar=[[2], [3], [4], [5], [1, 6], [0]])

# ================= Dinozorlar =================
# _d(x, y, ölçek, aynalı, ek_once, ek_sonra): dinozor parçaları sırası kuyruk, sırt, bacak, gövde, baş, yüz+kol.

HEYKELTIRAS_DINOZOR = C([
    r(146,150,44,40,2) + r(140,144,56,8,2),  # 0 kaide
    p('M150,144 C140,110 150,80 168,70 C186,80 196,110 186,144 Z') + c(168,56,14),  # 1 taş heykel
    *_d(-8,30,0.78, ek_sonra=[rr(118,112,30,6,2,-30) + r(140,94,10,14,2)]),  # 2–8 dinozor, keski + çekiç
    cizgi('M0,190 L200,190'),  # 9 zemin
])

MAKINIST_DINOZOR = C([
    r(0,60,150,120,6),  # 0 kabin
    r(10,70,130,70,4),  # 1 pencere boşluğu
    *_d(4,10,0.7, ek_sonra=[p('M110,52 C112,34 148,34 152,52 Z') + r(106,50,50,6,3)]),  # 2–8 dinozor, kasket
    r(0,140,150,40,4) + c(30,186,14) + c(110,186,14),  # 9 kabin alt, tekerler
    r(150,90,50,90,4) + r(160,60,16,30,3) + c(168,46,9),  # 10 kazan, baca, duman
])

SUPURGECI_DINOZOR = C([
    *_d(20,30,0.8,True, ek_sonra=[cizgi('M120,120 L150,182') + p('M136,180 L168,172 L176,194 L140,198 Z')]),  # 0–6 dinozor, süpürge
    ''.join(e(x, y, 7, 4, a) for x, y, a in [(20,186,20), (40,190,-30), (60,184,40)]),  # 7 yapraklar
    cizgi('M0,196 L200,196'),  # 8 zemin
])

HOKKABAZ_DINOZOR = C([
    *_d(4,46,0.72, ek_sonra=[cokgen([(118,50), (136,10), (154,50)]) + c(136,10,5)]),  # 0–6 dinozor, külah şapka
    c(40,40,10) + c(80,20,10) + c(176,40,10),  # 7 toplar
    cizgi('M56,40 C60,26 66,22 70,22 M92,22 C120,8 150,14 166,32'),  # 8 atış izleri
    r(0,186,200,10,3),  # 9 sahne
])

TAMIRCI_DINOZOR = C([
    p('M104,130 C104,110 122,100 150,100 L168,82 L192,82 L192,150 L104,150 Z') + c(124,156,15) + c(174,156,15),  # 0 araba
    *_d(-2,38,0.7, ek_sonra=[rr(118,114,34,8,3,-30) + c(148,100,7)]),  # 1–7 dinozor, anahtar
    r(4,180,40,14,3) + cizgi('M10,180 l0,-6 M38,180 l0,-6'),  # 8 alet kutusu
])

ARICI_DINOZOR = C([
    r(150,120,44,60,4) + cizgi('M150,140 L194,140 M150,160 L194,160') + p('M146,120 L198,120 L190,108 L154,108 Z'),  # 0 kovan
    *_d(-6,32,0.78, ek_sonra=[p('M110,52 C110,28 160,26 162,52 Z') + r(104,50,62,6,3) + cizgi('M112,56 L112,84 M156,56 L156,84'),
                               r(118,112,20,24,3) + cizgi('M128,112 C130,104 136,102 140,104')]),  # 1–8 dinozor, şapka, bal kavanozu
    ''.join(g(x, y, e(0,0,6,4) + e(-3,-5,4,3) + e(3,-5,4,3)) for x, y in [(160,80), (176,96), (40,40)]),  # 9 arılar
])

YAZAR_DINOZOR = C([
    r(80,126,116,10,3) + r(88,136,8,54) + r(180,136,8,54),  # 0 masa
    *_d(30,16,0.74,True),  # 1–6 dinozor
    r(110,110,40,16,2) + cizgi('M116,116 h28 M116,121 h20'),  # 7 defter
    rr(98,92,4,30,1,-30) + r(156,104,16,22,3) + cizgi('M160,104 L158,92 M166,104 L170,94'),  # 8 kalem, kalemlik
])

BOYACI_DINOZOR = C([
    r(120,10,76,180,2),  # 0 duvar
    p('M120,10 L196,10 L196,110 C180,104 150,118 120,110 Z'),  # 1 boyalı kısım
    *_d(-10,30,0.78, ek_sonra=[cizgi('M126,124 L146,100') + rr(138,82,28,14,4,0) + p('M110,52 L150,44 L156,56 L112,62 Z')]),  # 2–8 dinozor, rulo, kâğıt şapka
    r(16,166,30,26,3) + e(31,166,15,4),  # 9 boya kovası
])

JIMNASTIKCI_DINOZOR = C([
    r(6,176,188,10,4),  # 0 minder
    *_d(40,-8,0.72, ek_once=[cizgi('M50,180 C60,150 80,130 96,128')]),  # 1–7 iz, dinozor
    cizgi('M10,60 C40,20 60,100 90,50 C110,20 130,90 160,40'),  # 8 kurdele
    r(8,58,4,40,2),  # 9 çubuk
])

PIZZACI_DINOZOR = C([
    r(110,90,86,100,8) + p('M120,170 C120,130 186,130 186,170 Z'),  # 0 fırın
    e(153,150,22,8),  # 1 ateş ağzı çizgisi
    *_d(-6,30,0.78, ek_sonra=[p('M112,48 C100,40 104,24 118,26 C122,12 146,12 148,26 C162,24 166,40 154,48 Z'),
                               cizgi('M122,126 L180,112') + e(178,112,18,6)]),  # 2–9 dinozor, aşçı şapkası, pizza küreği
    c(172,110,3) + c(182,114,3),  # 10 pizza malzemesi
])

# ================= Çiçekler =================

UNUTMABENI = C([
    cizgi('M100,196 L100,120 M100,160 C80,140 60,130 44,126 M100,150 C120,130 140,120 156,116'),  # 0 saplar
    e(70,170,22,8,-30) + e(132,172,22,8,30),  # 1 yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: c(0, -9, 7)) + c(0, 0, 4), s_) for x, y, s_ in
            [(100,100,1.3), (44,110,1.0), (156,100,1.0), (72,70,0.9), (130,64,0.9)]),  # 2 çiçekler
    ''.join(c(x, y, 5) for x, y in [(100,40), (86,52), (116,48)]),  # 3 tomurcuklar
], adimlar=[[0], [1], [2], [3]])

PEYGAMBER_CICEGI = C([
    cizgi('M100,196 L100,110'),  # 0 sap
    ayna(p('M98,170 C80,160 64,140 56,120 C70,130 86,146 98,156 Z')),  # 1 ince yapraklar
    e(100,108,14,12),  # 2 çanak
    daire_etrafi(100,80,0,10, lambda a: p('M-6,-8 L-10,-34 L-4,-30 L0,-40 L4,-30 L10,-34 L6,-8 Z')),  # 3 dişli taç yapraklar
    c(100,80,12),  # 4 orta
    ''.join(nokta(100 + 6 * math.cos(math.radians(k * 72)), 80 + 6 * math.sin(math.radians(k * 72)), 1.8) for k in range(5)),  # 5 başçıklar
], adimlar=[[0], [1], [2], [3], [4, 5]])

IHLAMUR_CICEGI = C([
    cizgi('M10,30 C60,40 120,40 190,20'),  # 0 dal
    p('M60,38 C30,50 20,90 40,120 C60,110 80,80 60,38 Z') + p('M140,34 C170,50 180,90 160,120 C140,110 120,80 140,34 Z'),  # 1 kalp yapraklar
    p('M100,38 C110,70 112,100 104,130 C96,100 94,70 100,38 Z'),  # 2 kanatçık (bract)
    cizgi('M100,60 L100,140 M100,140 L84,160 M100,140 L116,160 M100,140 L100,166'),  # 3 sapçıklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: e(0, -6, 4, 6)) + c(0, 0, 3)) for x, y in [(84,168), (116,168), (100,176)]),  # 4 çiçekler
], adimlar=[[0], [1], [2], [3], [4]])

KINA_CICEGI = C([
    p('M50,150 L150,150 L140,194 L60,194 Z') + r(44,140,112,14,4),  # 0 saksı
    e(60,128,22,12,-20) + e(140,128,22,12,20) + e(100,124,24,12),  # 1 yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: e(0, -11, 7, 10)) + c(0, 0, 4), s_) for x, y, s_ in
            [(56,92,1.0), (100,66,1.1), (144,92,1.0)]),  # 2 çiçekler
], adimlar=[[0], [1], [2]])

PORTAKAL_CICEGI = C([
    cizgi('M0,150 C60,130 120,120 200,90'),  # 0 dal
    e(40,126,24,10,-20) + e(150,86,24,10,-30) + e(100,140,22,9,20),  # 1 yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: e(0, -16, 6, 14)) + c(0, 0, 5)
              + daire_etrafi(0, 0, 0, 8, lambda a: cizgi('M0,-5 L0,-12')), s_) for x, y, s_ in
            [(70,80,1.1), (124,60,1.0), (170,48,0.8)]),  # 2 beyaz çiçekler
    c(30,160,16) + cizgi('M30,144 L32,136'),  # 3 portakal
], adimlar=[[0], [1], [2], [3]])

YUKSUK_OTU = C([
    cizgi('M100,196 L100,20'),  # 0 sap
    e(70,176,30,10,-20) + e(130,176,30,10,20),  # 1 yapraklar
    ''.join(cizgi(f'M100,{30 + k * 26} L{100 + (14 if k % 2 else -14)},{36 + k * 26}')
            + g(100 + (18 if k % 2 else -18), 36 + k * 26, p('M0,0 C-8,4 -13,13 -14,22 L14,22 C13,13 8,4 0,0 Z')
                + ''.join(nokta(dx, 15, 1.5) for dx in (-5, 0, 5)), 1, 25 if k % 2 else -25) for k in range(5)),  # 2 çan çiçekler
    c(100,18,5),  # 3 tomurcuk
], adimlar=[[0], [1], [2], [3]])

CICEKLI_BALKON = C([
    r(10,10,180,120,4),  # 0 duvar
    p('M60,120 L60,60 C60,30 140,30 140,60 L140,120 Z') + cizgi('M100,30 L100,120'),  # 1 kapı
    r(20,120,160,8,3),  # 2 balkon zemini
    ayna(r(24,128,4,50) + r(42,128,4,50) + r(60,128,4,50) + r(78,128,4,50)) + r(96,128,8,50) + r(16,176,168,8,3),  # 3 korkuluk
    r(30,100,48,20,3) + r(122,100,48,20,3),  # 4 saksılar
    ayna(''.join(cicek5(x, 92, 0.8) for x in (36, 54, 72))) + ayna(p('M40,128 C40,150 30,160 30,176 M70,128 C70,150 80,160 80,170')),  # 5 çiçekler, sarkanlar
], adimlar=[[0], [1], [2], [3], [4], [5]])

CICEKLI_CANTA = C([
    p('M70,70 C70,30 130,30 130,70 L118,70 C118,44 82,44 82,70 Z'),  # 0 sap
    p('M30,70 L170,70 L160,180 L40,180 Z'),  # 1 çanta
    r(30,70,140,20,3),  # 2 kapak bandı
    cicek5(70,130,1.6) + cicek5(126,118,1.2) + cicek5(118,156,0.9),  # 3 çiçekler
    e(96,150,10,5,-30) + e(142,140,10,5,30),  # 4 yapraklar
], adimlar=[[1], [0], [2], [3], [4]])

CICEK_KOLYE = C([
    ''.join(g(100 + 66 * math.sin(math.radians(a)), 92 + 70 * math.cos(math.radians(a)),
              daire_etrafi(0, 0, 0, 5, lambda b: e(0, -9, 7, 10)) + c(0, 0, 4), 0.95)
            for a in range(0, 360, 30)),  # 0 çiçek halkası
    ayna(e(80,178,10,5,-20)) + c(100,174,8),  # 1 yapraklar, ön çiçek
], adimlar=[[0], [1]])

CICEKLI_TREN = C([
    cizgi('M4,184 L196,184'),  # 0 ray
    r(10,120,56,46,4) + r(74,120,56,46,4),  # 1 vagonlar (saksı vagon)
    ''.join(cicek5(x, 104, 0.9) for x in (20, 38, 56)) + ''.join(cicek5(x, 100, 1.0) for x in (86, 104, 122)),  # 2 çiçekler
    r(138,96,52,70,6) + r(146,70,16,26,3),  # 3 lokomotif
    r(160,108,22,20,3) + c(154,60,6) + c(162,46,5) + c(150,34,4),  # 4 pencere, duman
    c(24,172,10) + c(52,172,10) + c(88,172,10) + c(116,172,10) + c(152,170,12) + c(178,170,12),  # 5 tekerler
], adimlar=[[3], [4], [1], [5], [2], [0]])

YENI = {
    'ornitorenk': ORNITORENK, 'alpaka': ALPAKA, 'hindi': HINDI, 'kirlangic': KIRLANGIC, 'okapi': OKAPI,
    'deniz-aslani': DENIZ_ASLANI, 'kirkayak': KIRKAYAK, 'cita': CITA, 'semender': SEMENDER, 'mirket': MIRKET,
    'kardan-robot': KARDAN_ROBOT, 'kizakta-cocuk': KIZAKTA_COCUK, 'karli-kopru': KARLI_KOPRU,
    'kardan-tirtil': KARDAN_TIRTIL, 'yilbasi-treni': YILBASI_TRENI, 'kartopu-savasi': KARTOPU_SAVASI,
    'kardan-kopek': KARDAN_KOPEK, 'buz-sarayi': BUZ_SARAYI, 'kardan-fil': KARDAN_FIL, 'kar-semsiyesi': KAR_SEMSIYESI,
    'parasut': PARASUT, 'yelken-sorfu': YELKEN_SORFU, 'kurtarma-botu': KURTARMA_BOTU, 'uzay-kapsulu': UZAY_KAPSULU,
    'ucan-araba': UCAN_ARABA, 'kum-arabasi': KUM_ARABASI, 'yemek-kamyonu': YEMEK_KAMYONU,
    'bagaj-arabasi': BAGAJ_ARABASI, 'oyuncak-tren': OYUNCAK_TREN, 'tekerlekli-paten': TEKERLEKLI_PATEN,
    'seker-kamisi': SEKER_KAMISI, 'meyve-sisi': MEYVE_SISI, 'feslegen': FESLEGEN, 'biberiye': BIBERIYE,
    'rambutan': RAMBUTAN, 'sebze-bahcesi': SEBZE_BAHCESI, 'domates-fidesi': DOMATES_FIDESI, 'adacayi': ADACAYI,
    'meyve-sandigi': MEYVE_SANDIGI, 'kabak-cicegi': KABAK_CICEGI,
    'heykeltiras-dinozor': HEYKELTIRAS_DINOZOR, 'makinist-dinozor': MAKINIST_DINOZOR,
    'supurgeci-dinozor': SUPURGECI_DINOZOR, 'hokkabaz-dinozor': HOKKABAZ_DINOZOR, 'tamirci-dinozor': TAMIRCI_DINOZOR,
    'arici-dinozor': ARICI_DINOZOR, 'yazar-dinozor': YAZAR_DINOZOR, 'boyaci-dinozor': BOYACI_DINOZOR,
    'jimnastikci-dinozor': JIMNASTIKCI_DINOZOR, 'pizzaci-dinozor': PIZZACI_DINOZOR,
    'unutmabeni': UNUTMABENI, 'peygamber-cicegi': PEYGAMBER_CICEGI, 'ihlamur-cicegi': IHLAMUR_CICEGI,
    'kina-cicegi': KINA_CICEGI, 'portakal-cicegi': PORTAKAL_CICEGI, 'yuksuk-otu': YUKSUK_OTU,
    'cicekli-balkon': CICEKLI_BALKON, 'cicekli-canta': CICEKLI_CANTA, 'cicek-kolye': CICEK_KOLYE,
    'cicekli-tren': CICEKLI_TREN,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
