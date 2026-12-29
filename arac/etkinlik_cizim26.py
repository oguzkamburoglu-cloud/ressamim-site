"""Parti 26 (29 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (geyik-bocegi, kardan-koyun, kardan-ugur-bocegi, kardan-kelebek,
karli-balkon, noni, aki-meyvesi, ates-topu-zambagi, olmez-cicek, cicekli-koala) x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import deniz, cicek5, g
from etkinlik_cizim9 import _d
from etkinlik_cizim5 import ters
from etkinlik_cizim20 import _kar, _teker, _karli_yer


def _dal(y=150, x0=0, x1=200, k=10):
    return r(x0, y, x1 - x0, k, k / 2)


def _yer():
    """x=100’e göre simetrik karlı/çimenli zemin."""
    return p('M0,186 C60,176 140,176 200,186 L200,196 L0,196 Z')


def _yol(y=186):
    return r(0, y, 200, 6, 2)


def _bulut(cx, cy, R, n=10):
    """Kenarı fırfırlı (yün/kar gibi) kapalı şekil; tepeden başlar, n çiftse x’e göre simetrik."""
    pts = [(cx + R * math.sin(2 * math.pi * i / n), cy - R * math.cos(2 * math.pi * i / n)) for i in range(n)]
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(n):
        x2, y2 = pts[(i + 1) % n]
        d += f' A{R * 0.36:.1f},{R * 0.36:.1f} 0 0,1 {x2:.1f},{y2:.1f}'
    return p(d + ' Z')


def _cicek(x, y, s=1.0, n=5, ry=11):
    return g(x, y, ''.join(f'<g transform="rotate({i * 360 / n:.0f})">{e(0, -ry, ry * 0.55, ry)}</g>' for i in range(n)) + c(0, 0, 4), s)


# ================= Hayvanlar =================

GEYIK_BOCEGI = C([
    _yer() + ayna(e(40, 184, 22, 6, -10)),  # 0 zemin, yapraklar
    ayna(cizgi('M76,112 l-26,-10 l-8,-12 M72,134 l-30,6 l-8,12 M78,156 l-22,16 l-2,12')),  # 1 bacaklar
    e(100, 138, 32, 44),  # 2 kanat kabuğu
    cizgi('M100,96 L100,182') + ayna(cizgi('M86,120 q-4,16 0,32')),  # 3 kabuk çizgileri
    e(100, 90, 24, 14),  # 4 göğüs
    e(100, 72, 15, 10),  # 5 baş
    ayna(p('M92,66 C80,52 72,36 78,14 C84,24 88,30 94,32 C90,40 92,52 99,62 Z') + cizgi('M80,42 l-9,-3 M84,54 l-8,0')),  # 6 geyik boynuzu gibi çeneler
    ayna(nokta(91, 72, 2.5)) + ayna(cizgi('M88,78 l-12,4 l-4,-4')),  # 7 gözler, antenler
])

NAUTILUS = C([
    p('M0,180 C50,172 150,188 200,176 L200,196 L0,196 Z') + ayna(cizgi('M20,180 l4,-8 l4,8')),  # 0 kumlu dip
    cizgi('M62,104 C40,104 26,112 16,124 M62,110 C44,116 34,128 30,142 M64,116 C52,126 48,140 50,154 M60,98 C42,92 28,94 18,100'),  # 1 dokunaçlar
    c(112, 100, 54),  # 2 kabuk
    cizgi('M116,100 C116,88 132,86 136,98 C142,114 124,126 110,120 C90,112 90,82 110,72 C134,60 160,78 160,102'),  # 3 kabuk sarmalı
    cizgi('M132,52 q-6,14 4,22 M154,70 q-12,8 -4,22 M164,104 q-14,2 -12,18 M150,140 q-10,-6 -20,4'),  # 4 kabuk çizgileri
    p('M60,92 C56,76 76,72 82,84 L84,122 C72,126 62,114 60,92 Z'),  # 5 başlık
    c(70, 96, 5) + nokta(70, 96, 2.5),  # 6 göz
    c(40, 44, 6) + c(30, 66, 4) + c(52, 22, 5),  # 7 kabarcıklar
])

KAKIM = C([
    cizgi('M0,184 L200,184') + cizgi('M20,184 l4,-10 l4,10 M176,184 l4,-8 l4,8'),  # 0 çimen
    p('M44,130 C28,132 16,124 10,110 C22,114 32,120 46,122 Z') + p('M10,110 C4,98 12,92 20,102 C16,104 14,108 14,112 Z'),  # 1 siyah uçlu kuyruk
    r(60, 150, 10, 32, 4) + r(76, 152, 10, 30, 4) + r(128, 150, 10, 32, 4) + r(144, 150, 10, 32, 4),  # 2 bacaklar
    p('M44,128 C50,110 140,104 160,120 C170,134 162,160 140,160 L64,162 C48,160 40,144 44,128 Z'),  # 3 uzun gövde
    c(166, 84, 7) + c(180, 82, 6),  # 4 kulaklar
    p('M150,118 C150,98 166,84 182,88 C194,92 196,102 190,110 C182,118 168,126 156,130 Z'),  # 5 baş
    nokta(178, 98, 3) + nokta(194, 104, 2.5) + cizgi('M186,108 l8,2'),  # 6 göz, burun
    cizgi('M64,152 C90,158 120,156 146,150'),  # 7 açık renk karın çizgisi
], adimlar=[[5], [4], [3], [2], [1], [6, 7], [0]])

SANSAR = C([
    _dal(150) + e(20, 140, 14, 7, -20) + e(186, 146, 14, 7, 20),  # 0 dal, yapraklar
    p('M52,140 C30,150 16,174 24,190 C34,182 46,168 66,150 Z'),  # 1 gür kuyruk
    r(70, 140, 10, 16, 4) + r(118, 140, 10, 16, 4),  # 2 dala basan bacaklar
    e(96, 128, 42, 20),  # 3 gövde
    c(142, 90, 7) + c(160, 92, 7),  # 4 kulaklar
    p('M132,112 C130,94 160,88 172,102 L186,110 C182,118 160,126 140,126 Z'),  # 5 baş
    p('M134,120 C142,134 160,130 166,118 Z'),  # 6 açık renk gerdan
    nokta(152, 104, 3) + nokta(186, 110, 3),  # 7 göz, burun
], adimlar=[[3], [5], [4], [1], [2], [6, 7], [0]])

BASTANKARA = C([
    cizgi('M0,160 C60,150 140,156 200,148') + e(30, 150, 12, 6, -20) + e(176, 144, 12, 6, 20),  # 0 dal
    p('M60,138 L28,166 L40,172 L72,148 Z'),  # 1 kuyruk
    cizgi('M96,150 l-2,10 M108,150 l2,10'),  # 2 ayaklar
    e(100, 124, 38, 28, -10),  # 3 gövde
    p('M72,118 C90,102 118,108 124,128 C104,132 86,132 72,118 Z') + cizgi('M84,118 l20,4'),  # 4 kanat
    c(136, 92, 20),  # 5 baş
    e(140, 98, 9, 7),  # 6 beyaz yanak
    p('M126,112 C122,130 116,146 104,152 L110,154 C124,144 132,126 134,112 Z') + nokta(134, 88, 3) + p('M154,90 L164,94 L154,98 Z'),  # 7 göğüs şeridi, göz, gaga
], adimlar=[[5], [3], [4], [1], [6, 7], [2], [0]])

CULLUK = C([
    cizgi('M0,182 L200,182') + e(30, 182, 14, 5, -10) + e(170, 182, 14, 5, 10) + e(90, 184, 10, 4),  # 0 orman tabanı, yapraklar
    cizgi('M92,152 l-4,28 M108,152 l4,28'),  # 1 bacaklar
    p('M54,124 L30,136 L52,142 Z'),  # 2 kuyruk
    e(94, 128, 44, 30),  # 3 gövde
    p('M60,118 C80,100 112,104 124,124 C104,136 74,136 60,118 Z') + cizgi('M74,116 l8,6 M88,112 l8,8 M102,112 l8,8'),  # 4 desenli kanat
    c(140, 98, 20),  # 5 baş
    p('M156,102 L196,114 L156,108 Z'),  # 6 upuzun gaga
    nokta(140, 94, 3) + cizgi('M128,82 q8,-4 16,0 M126,88 q4,-2 8,0'),  # 7 göz, baş çizgileri
])

KASIKCI_KUSU = C([
    deniz(178),  # 0 su
    cizgi('M96,140 L92,180 M108,140 L112,180'),  # 1 uzun bacaklar
    p('M62,112 L40,122 L62,128 Z'),  # 2 kuyruk
    e(100, 118, 40, 24),  # 3 gövde
    p('M126,110 C140,96 142,72 134,58 L146,52 C156,72 154,100 136,122 Z'),  # 4 boyun
    c(142, 50, 12),  # 5 baş
    p('M150,48 L178,62 C192,64 196,76 186,80 C178,82 172,74 174,68 L148,56 Z'),  # 6 kaşık gibi gaga
    nokta(144, 46, 2.5) + cizgi('M132,44 l-10,-6 M132,48 l-12,0') + cizgi('M74,112 l20,6 M80,120 l16,4'),  # 7 göz, tepe tüyü, kanat
])

MUREN = C([
    p('M0,40 C30,30 60,60 64,100 C66,140 40,170 0,180 Z') + e(40, 110, 16, 26),  # 0 kaya ve kovuk
    cizgi('M176,196 C170,170 186,150 176,130 M190,196 C186,176 196,160 190,146 M150,196 C146,180 156,170 150,156'),  # 1 deniz otları
    p('M40,122 C60,118 80,108 100,94 C112,86 120,78 124,68 L150,72 C148,96 132,110 112,124 C92,138 70,146 46,146 Z'),  # 2 uzun gövde
    cizgi('M56,124 C78,114 98,102 116,86'),  # 3 sırt yüzgeci
    p('M120,60 C130,40 170,38 180,54 C186,64 180,80 166,82 L124,80 Z'),  # 4 baş
    cizgi('M152,70 L182,64'),  # 5 ağız
    c(148, 54, 6) + nokta(148, 54, 3),  # 6 göz
    c(80, 130, 3) + c(100, 116, 3) + c(122, 102, 3) + c(138, 66, 3) + c(60, 136, 3),  # 7 benekler
])

TESTERE_BALIGI = C([
    p('M0,178 C60,170 140,184 200,174 L200,196 L0,196 Z') + c(40, 186, 4) + c(160, 186, 4),  # 0 kumlu dip
    p('M30,104 L6,78 L14,104 L6,130 Z'),  # 1 kuyruk
    p('M90,112 L70,142 L104,120 Z') + p('M122,112 L112,138 L136,118 Z') + p('M86,92 L100,64 L114,92 Z'),  # 2 yüzgeçler
    p('M28,104 C60,86 120,84 150,96 L150,114 C120,126 60,124 28,104 Z'),  # 3 gövde
    r(148, 100, 48, 8, 3),  # 4 testere burun
    ''.join(cizgi(f'M{x},100 l2,-6 l2,6 M{x},108 l2,6 l2,-6') for x in range(154, 194, 8)),  # 5 dişler
    nokta(138, 98, 3) + cizgi('M124,96 q-4,8 0,16 M118,96 q-4,8 0,16'),  # 6 göz, solungaçlar
], adimlar=[[3], [1], [2], [4], [5], [6], [0]])

DODO = C([
    cizgi('M0,184 L200,184') + cizgi('M20,184 l4,-10 l4,10 M170,184 l4,-8 l4,8'),  # 0 zemin
    r(84, 152, 8, 28, 3) + r(106, 152, 8, 28, 3) + cizgi('M80,182 l16,0 M102,182 l16,0'),  # 1 bacaklar
    cizgi('M58,116 C44,104 50,92 60,98 M56,124 C40,118 40,104 50,106'),  # 2 kıvrık kuyruk tüyleri
    e(100, 130, 44, 36),  # 3 tombul gövde
    p('M84,120 C96,110 116,114 118,130 C104,136 92,134 84,120 Z'),  # 4 küçük kanat
    c(130, 76, 20),  # 5 baş
    p('M144,68 C170,64 188,80 180,96 C176,90 166,88 150,90 Z'),  # 6 iri kanca gaga
    nokta(130, 72, 3) + cizgi('M114,96 C122,102 134,102 140,96'),  # 7 göz, boyun halkası
], adimlar=[[3], [5], [6], [4], [1], [2, 7], [0]])

# ================= Kış =================

KARDAN_KUGU = C([
    _karli_yer(186),  # 0 karlı yer
    e(96, 150, 56, 32),  # 1 kar gövde
    p('M58,142 C68,118 108,120 128,142 C108,152 78,154 58,142 Z'),  # 2 kar kanat
    p('M128,142 C150,122 140,92 130,78 C124,66 132,48 146,50 L150,62 C140,62 138,72 144,82 C156,102 162,126 146,148 Z'),  # 3 kıvrık boyun
    c(146, 52, 12),  # 4 baş
    p('M156,50 L178,56 L156,60 Z'),  # 5 havuç gaga
    r(132, 74, 22, 8, 3) + cizgi('M140,82 l-4,14 M146,82 l2,14'),  # 6 atkı
    nokta(148, 48, 2.5) + _kar((30, 40), (70, 24), (180, 110)),  # 7 göz, kar taneleri
], adimlar=[[1], [3], [4], [2], [5, 6], [7], [0]])

KARDAN_KOYUN = C([
    _yer(),  # 0 karlı yer
    ayna(r(72, 168, 14, 16, 4)),  # 1 bacaklar
    _bulut(100, 136, 46, 12),  # 2 kar yünü gövde
    ayna(e(70, 72, 13, 6, 20)),  # 3 kulaklar
    c(100, 76, 24),  # 4 baş
    _bulut(100, 54, 13, 8),  # 5 tepe yünü
    ayna(nokta(91, 76, 3)) + e(100, 88, 5, 4),  # 6 kömür gözler, burun
    r(78, 98, 44, 10, 4) + ayna(cizgi('M86,108 l0,12')),  # 7 atkı
])

KARDAN_UGUR_BOCEGI = C([
    _yer(),  # 0 karlı yer
    ayna(cizgi('M60,118 l-16,-6 M56,138 l-18,2 M62,158 l-16,10')),  # 1 bacaklar
    e(100, 132, 46, 42),  # 2 kar kabuk
    cizgi('M100,92 L100,174'),  # 3 kabuk çizgisi
    ayna(c(78, 114, 9) + c(80, 150, 8) + c(66, 132, 6)),  # 4 kömür benekler
    e(100, 84, 24, 16),  # 5 baş
    ayna(cizgi('M92,72 C86,58 80,52 72,50') + c(70, 50, 4)),  # 6 antenler
    ayna(nokta(92, 84, 3)) + p('M86,72 C86,62 114,62 114,72 Z'),  # 7 gözler, bere
])

KIZAKLI_LAMA = C([
    _karli_yer(188),  # 0 karlı yer
    r(30, 158, 130, 10, 4) + cizgi('M24,180 L160,180 C172,180 176,170 170,164 M50,168 L50,180 M140,168 L140,180'),  # 1 kızak
    e(88, 140, 42, 20) + p('M46,132 C36,124 38,116 46,118 Z'),  # 2 oturan gövde, kuyruk
    p('M112,134 L112,76 C112,66 132,66 132,76 L132,132 Z'),  # 3 uzun boyun
    ucgen(116, 54, 4, 12) + ucgen(130, 54, 4, 12),  # 4 kulaklar
    e(126, 68, 16, 12),  # 5 baş
    r(110, 102, 24, 8, 3) + cizgi('M114,110 l-4,12') + nokta(128, 64, 2.5) + cizgi('M136,74 q4,2 6,0'),  # 6 atkı, göz, ağız
    cizgi('M160,166 C176,150 186,140 190,124'),  # 7 ip
])

PATENCI_TILKI = C([
    e(100, 186, 96, 9),  # 0 buz
    p('M68,134 C38,124 18,142 22,162 C36,158 52,150 70,144 Z') + cizgi('M22,162 C26,152 32,150 38,154'),  # 1 gür kuyruk
    r(80, 148, 10, 26, 4) + r(104, 148, 10, 26, 4) + r(74, 174, 24, 4, 2) + r(98, 174, 24, 4, 2),  # 2 bacaklar, patenler
    e(96, 128, 28, 26),  # 3 gövde
    rr(116, 108, 32, 8, 4, -20) + rr(44, 108, 32, 8, 4, 20),  # 4 açık kollar
    ucgen(84, 60, 8, 16) + ucgen(112, 60, 8, 16),  # 5 kulaklar
    p('M78,84 C78,64 118,64 118,84 C118,98 108,106 98,112 C88,106 78,98 78,84 Z'),  # 6 baş
    nokta(90, 84, 3) + nokta(106, 84, 3) + nokta(98, 104, 3) + r(82, 106, 32, 8, 3),  # 7 yüz, atkı
])

KARLI_BALKON = C([
    r(20, 20, 160, 176),  # 0 duvar
    r(64, 48, 72, 90, 4) + cizgi('M100,48 L100,138 M64,92 L136,92'),  # 1 balkon kapısı
    r(36, 138, 128, 10, 2),  # 2 balkon tabanı
    r(40, 148, 120, 36, 2) + ayna(cizgi('M56,148 L56,184 M72,148 L72,184 M88,148 L88,184')),  # 3 korkuluk
    ayna(p('M36,140 C50,130 70,132 100,132 L100,140 Z')),  # 4 korkuluktaki kar
    ayna(r(42, 118, 20, 20, 3) + e(52, 116, 12, 5)),  # 5 karlı saksılar
    ayna(p('M60,48 C66,38 84,38 100,42 L100,48 Z')),  # 6 kapı üstündeki kar
    ayna(_kar((10, 40), (40, 10))),  # 7 kar taneleri
])

KAYAKCI_KOALA = C([
    p('M0,160 L200,120 L200,196 L0,196 Z'),  # 0 karlı yamaç
    rr(40, 150, 116, 6, 3, -11),  # 1 kayaklar
    e(96, 118, 24, 28, -10),  # 2 gövde
    cizgi('M64,100 L48,158 M132,94 L128,138'),  # 3 batonlar
    e(70, 104, 7, 16, 30) + e(126, 100, 7, 16, -30),  # 4 kollar
    c(70, 52, 16) + c(122, 48, 16),  # 5 kulaklar
    c(96, 64, 28),  # 6 baş
    e(96, 72, 8, 10) + nokta(84, 58, 3) + nokta(108, 58, 3) + p('M74,44 C74,26 118,26 118,44 Z') + c(96, 24, 6),  # 7 burun, gözler, bere
], adimlar=[[6], [5], [7], [2], [4], [3, 1], [0]])

KAR_KUREYEN_TAVSAN = C([
    _karli_yer(186) + p('M140,186 C150,150 190,150 200,170 L200,186 Z'),  # 0 karlı yer, kar yığını
    e(80, 42, 8, 24, -10) + e(100, 40, 8, 24, 10),  # 1 kulaklar
    r(76, 160, 12, 24, 5) + r(98, 160, 12, 24, 5),  # 2 bacaklar
    e(92, 138, 26, 30),  # 3 gövde
    c(90, 84, 22),  # 4 baş
    cizgi('M110,120 L150,160') + p('M144,152 L170,164 L160,182 L136,170 Z'),  # 5 kürek
    e(112, 126, 6, 14, -40),  # 6 kol
    nokta(82, 82, 3) + nokta(98, 82, 3) + e(90, 92, 3, 2) + r(72, 102, 36, 8, 3),  # 7 yüz, atkı
])

KARDAN_KARTAL = C([
    _karli_yer(186),  # 0 karlı yer
    p('M64,124 C34,104 12,84 6,62 C30,72 52,76 72,94 Z') + p('M136,124 C166,104 188,84 194,62 C170,72 148,76 128,94 Z'),  # 1 açık kar kanatlar
    c(100, 142, 40),  # 2 kar gövde
    c(100, 82, 24),  # 3 kar baş
    p('M100,86 L124,90 C126,98 118,100 112,94 L100,94 Z'),  # 4 kıvrık havuç gaga
    nokta(92, 76, 3) + nokta(108, 76, 3) + cizgi('M86,70 l10,2 M114,70 l-10,2'),  # 5 gözler, kaşlar
    r(80, 102, 40, 10, 4) + cizgi('M112,112 l4,14'),  # 6 atkı
    c(100, 132, 4) + c(100, 150, 4) + p('M86,64 L114,64 L112,48 L88,48 Z') + r(80, 62, 40, 5, 2),  # 7 düğmeler, şapka
])

KARDAN_KELEBEK = C([
    _yer(),  # 0 karlı yer
    ayna(p('M98,122 C70,132 50,160 64,174 C80,184 96,162 98,132 Z')),  # 1 alt kanatlar
    ayna(p('M98,112 C70,72 30,62 26,92 C24,120 60,128 98,122 Z')),  # 2 üst kanatlar
    ayna(c(56, 94, 10) + c(72, 156, 7)),  # 3 kanat benekleri
    e(100, 130, 8, 36),  # 4 kar gövde
    c(100, 86, 14),  # 5 kar baş
    ayna(cizgi('M96,74 C90,60 84,54 78,52') + c(76, 52, 3)),  # 6 antenler
    ayna(nokta(95, 84, 2.5)) + r(88, 98, 24, 6, 3),  # 7 gözler, atkı
])

# ================= Taşıtlar =================


def _kabin(x=130, y=110, w=56, h=52):
    return p(f'M{x},{y} L{x + w * 0.64},{y} L{x + w},{y + h * 0.58} L{x + w},{y + h} L{x},{y + h} Z')


def _cam(x=138, y=118):
    return p(f'M{x},{y} L{x + 24},{y} L{x + 38},{y + 22} L{x},{y + 22} Z')


CICEK_KAMYONETI = C([
    _yol(),  # 0 yol
    r(18, 98, 112, 64, 6),  # 1 kasa
    _kabin(),  # 2 kabin
    _cam(),  # 3 cam
    _teker(54, 164, 16) + _teker(156, 164, 16),  # 4 tekerlekler
    r(28, 82, 22, 16, 2) + r(62, 82, 22, 16, 2) + r(96, 82, 22, 16, 2),  # 5 kovalar
    _cicek(39, 64, 0.6) + _cicek(73, 60, 0.6) + _cicek(107, 64, 0.6),  # 6 çiçekler
    _cicek(74, 130, 0.95) + r(180, 146, 6, 8, 2),  # 7 kasadaki çiçek resmi, far
])

SINEMA_KAMYONETI = C([
    _yol(),  # 0 yol
    r(18, 18, 120, 62, 4) + cizgi('M40,80 L40,100 M116,80 L116,100'),  # 1 açık hava perdesi
    r(20, 100, 112, 62, 6),  # 2 kasa
    _kabin(132, 112, 54, 50),  # 3 kabin
    _cam(140, 120),  # 4 cam
    _teker(54, 164, 16) + _teker(158, 164, 16),  # 5 tekerlekler
    c(52, 130, 14) + c(96, 130, 14) + c(52, 130, 4) + c(96, 130, 4) + cizgi('M52,144 L96,144'),  # 6 film makaraları
    cokgen(yildiz(78, 50, 18, 8)),  # 7 perdedeki yıldız
])

DALGIC_TEKNESI = C([
    deniz(160),  # 0 deniz
    p('M14,130 L186,130 L170,166 L30,166 Z'),  # 1 gövde
    r(56, 96, 70, 34, 4),  # 2 kamara
    cizgi('M150,130 L150,56') + r(150, 56, 32, 22) + cizgi('M150,78 L182,56'),  # 3 dalgıç bayrağı
    cizgi('M20,130 L20,178 M30,130 L30,178 M20,142 l10,0 M20,154 l10,0 M20,166 l10,0'),  # 4 merdiven
    r(134, 106, 8, 24, 4) + r(166, 106, 8, 24, 4),  # 5 hava tüpleri
    c(60, 182, 4) + c(70, 174, 3) + c(82, 186, 3),  # 6 kabarcıklar
    c(91, 113, 11) + c(91, 113, 5),  # 7 can simidi
])

EKIM_MAKINESI = C([
    r(0, 180, 200, 16) + cizgi('M0,188 L200,188'),  # 0 tarla
    r(10, 132, 70, 28, 4) + p('M16,132 L24,108 L66,108 L74,132 Z') + cizgi('M20,160 l0,14 M36,160 l0,14 M52,160 l0,14 M68,160 l0,14'),  # 1 ekim makinesi
    cizgi('M80,150 L100,150'),  # 2 bağlantı
    p('M100,120 L160,120 L176,142 L176,160 L100,160 Z'),  # 3 traktör gövdesi
    r(104, 72, 46, 48, 4) + r(110, 78, 34, 26, 3),  # 4 kabin
    _teker(124, 160, 22),  # 5 büyük arka teker
    _teker(166, 168, 12),  # 6 ön teker
    r(160, 98, 6, 22, 2) + c(30, 178, 2) + c(46, 178, 2) + c(62, 178, 2),  # 7 egzoz, tohumlar
])

MUZ_BOTU = C([
    deniz(160),  # 0 deniz
    p('M20,118 C40,150 140,156 180,118 C176,140 150,162 100,162 C50,162 22,144 20,118 Z'),  # 1 muz bot
    r(176, 106, 10, 14, 3),  # 2 muz sapı
    cizgi('M60,142 q6,-10 12,0 M100,148 q6,-10 12,0 M140,142 q6,-10 12,0'),  # 3 tutamaklar
    cizgi('M186,112 L200,96'),  # 4 çekme ipi
    r(58, 118, 16, 20, 5) + r(98, 124, 16, 20, 5) + r(138, 118, 16, 20, 5) + c(66, 108, 9) + c(106, 114, 9) + c(146, 108, 9),  # 5 can yelekli çocuklar
], adimlar=[[1], [2], [3], [5], [4], [0]])

PAZAR_ARABASI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(112, 22, 32, 8, 4) + cizgi('M120,30 L112,120 M136,30 L128,120'),  # 1 tutma kolu
    p('M60,62 L132,62 L126,170 L66,170 Z'),  # 2 çanta
    cizgi('M63,96 L130,96 M64,130 L128,130 M84,62 L86,170 M108,62 L106,170'),  # 3 kareli desen
    cizgi('M66,170 L60,178 M126,170 L132,178'),  # 4 ayaklar
    _teker(72, 178, 10) + _teker(122, 178, 10),  # 5 tekerlekler
    p('M70,62 L78,26 L86,62 Z') + c(100, 54, 10) + e(118, 46, 6, 18, 15),  # 6 havuç, domates, pırasa
    r(56, 92, 6, 40, 3),  # 7 kayış
])

KORSAN_GEMISI = C([
    deniz(160),  # 0 deniz
    p('M20,120 L150,120 L150,100 L184,100 L180,120 L160,166 L40,166 Z'),  # 1 gövde
    c(60, 140, 6) + c(90, 140, 6) + c(120, 140, 6),  # 2 lombozlar
    r(96, 6, 6, 114),  # 3 direk
    p('M56,36 L96,40 L96,100 L50,104 C60,80 60,60 56,36 Z') + p('M102,46 L146,52 C142,72 142,88 148,104 L102,100 Z'),  # 4 yelkenler
    p('M102,8 L132,14 L102,22 Z'),  # 5 bayrak
    r(88, 28, 22, 10, 2),  # 6 gözcü sepeti
    cizgi('M30,124 L30,150 M22,142 Q30,156 38,142 M24,128 L36,128'),  # 7 çapa
], adimlar=[[1], [3], [4], [6], [5], [2, 7], [0]])

SAMAN_ARABASI = C([
    cizgi('M0,176 L200,176'),  # 0 zemin
    r(18, 118, 144, 20, 3),  # 1 araba tabanı
    p('M22,118 C22,68 60,48 90,50 C130,52 158,80 158,118 Z'),  # 2 saman yığını
    cizgi('M40,104 l14,-6 M70,80 l16,-4 M110,74 l14,6 M120,100 l16,4 M60,110 l14,-2 M90,96 l12,2'),  # 3 saman çöpleri
    _teker(50, 150, 22) + _teker(130, 150, 22),  # 4 tekerlekler
    cizgi('M162,130 L196,140'),  # 5 çeki kolu
    cizgi('M122,38 L104,82 M116,36 l12,4 M116,36 l-2,-10 M122,38 l2,-10 M128,40 l6,-8'),  # 6 yaba
    r(170, 150, 26, 26, 4) + cizgi('M170,163 L196,163'),  # 7 saman balyası
])

ISKELE = C([
    deniz(150),  # 0 deniz
    r(0, 118, 140, 12, 2),  # 1 iskele tahtası
    r(14, 130, 10, 62, 2) + r(60, 130, 10, 62, 2) + r(106, 130, 10, 62, 2),  # 2 kazıklar
    cizgi('M24,118 l0,12 M44,118 l0,12 M64,118 l0,12 M84,118 l0,12 M104,118 l0,12 M124,118 l0,12'),  # 3 tahta çizgileri
    r(122, 50, 6, 68) + p('M114,50 L136,50 L132,34 L118,34 Z'),  # 4 fener direği
    p('M140,150 L196,150 L186,170 L150,170 Z'),  # 5 bağlı kayık
    cizgi('M126,124 C134,138 140,146 150,150'),  # 6 halat
    cizgi('M30,40 q8,-8 16,0 q8,-8 16,0') + r(86, 106, 10, 12, 3),  # 7 martı, baba
])

SARJ_ISTASYONU = C([
    _yol(),  # 0 yol
    r(20, 60, 50, 126, 8),  # 1 şarj direği
    r(30, 74, 30, 22, 3),  # 2 ekran
    p('M48,104 L38,124 L46,124 L40,142 L56,118 L48,118 L54,104 Z'),  # 3 şimşek işareti
    cizgi('M70,140 C100,160 108,124 128,132'),  # 4 şarj kablosu
    p('M90,152 C90,132 110,118 140,118 C164,118 180,132 194,152 L194,174 L90,174 Z'),  # 5 elektrikli araba
    p('M106,142 C110,128 124,124 138,124 L138,142 Z') + p('M144,124 C156,124 168,130 176,142 L144,142 Z'),  # 6 camlar
    _teker(112, 176, 12) + _teker(170, 176, 12),  # 7 tekerlekler
])

# ================= Meyve ve sebzeler =================

NONI = C([
    ayna(e(56, 182, 30, 8)),  # 0 tabak
    ayna(p('M98,58 C70,40 40,46 30,64 C56,72 80,70 98,62 Z') + cizgi('M96,60 L44,62')),  # 1 yapraklar
    r(96, 40, 8, 22, 3),  # 2 sap
    e(100, 120, 40, 56),  # 3 noni
    ayna(c(84, 96, 5) + c(78, 120, 5) + c(84, 144, 5) + c(90, 166, 4)) + c(100, 86, 5) + c(100, 110, 5) + c(100, 134, 5) + c(100, 158, 5),  # 4 gözenekler
])

AKI = C([
    ayna(p('M96,182 C70,190 40,186 30,172 C56,166 80,170 96,178 Z')) + r(97, 18, 6, 36, 2),  # 0 yapraklar, sap
    ayna(p('M98,58 C60,58 34,100 48,140 C58,162 86,168 98,152 Z')),  # 1 yan dilimler
    p('M100,54 C80,70 78,130 100,162 C122,130 120,70 100,54 Z'),  # 2 orta dilim
    ayna(e(72, 112, 14, 18)) + e(100, 112, 10, 16),  # 3 krem renkli tohum kabukları
    ayna(nokta(72, 102, 7)) + nokta(100, 100, 6),  # 4 siyah çekirdekler
])

PITANGA = C([
    cizgi('M20,40 C70,30 120,40 180,30') + e(40, 34, 16, 6, -10) + e(160, 30, 16, 6, 10),  # 0 dal, yapraklar
    e(62, 128, 32, 24),  # 1 büyük pitanga
    e(134, 136, 32, 26),  # 2 ikinci pitanga
    e(98, 90, 26, 20),  # 3 üstteki pitanga
    cizgi('M44,122 q18,16 36,0 M46,136 q16,10 32,0 M116,130 q18,16 36,0 M118,144 q16,10 32,0 M82,86 q16,12 32,0'),  # 4 dilim çizgileri
    cizgi('M58,104 l4,6 l4,-6 M130,110 l4,6 l4,-6 M94,70 l4,6 l4,-6 M98,70 L100,40'),  # 5 çanak yaprakları, sap
])

ARONYA = C([
    cizgi('M100,20 L100,70 M100,40 C80,50 70,60 66,80 M100,40 C120,50 130,60 134,80'),  # 0 dal
    e(46, 52, 26, 12, -30) + e(154, 52, 26, 12, 30) + cizgi('M26,62 L66,42 M174,62 L134,42'),  # 1 yapraklar
    ''.join(c(x, y, 13) for x, y in ((66, 96), (92, 90), (118, 92), (140, 100), (54, 122), (80, 120), (106, 118), (132, 124), (70, 146), (96, 144), (122, 148), (96, 170))),  # 2 kara yemişler
    ''.join(cizgi(f'M{x - 3},{y - 3} l6,6 M{x + 3},{y - 3} l-6,6') for x, y in ((66, 96), (92, 90), (118, 92), (140, 100), (54, 122), (80, 120), (106, 118), (132, 124), (70, 146), (96, 144), (122, 148), (96, 170))),  # 3 yemiş tepecikleri
])

GOJI = C([
    p('M110,150 L190,150 C186,176 160,188 150,188 C140,188 114,176 110,150 Z') + e(150, 150, 40, 6),  # 0 kâse
    cizgi('M10,30 C50,50 70,80 80,140'),  # 1 dal
    e(30, 50, 12, 5, 30) + e(56, 62, 12, 5, -30) + e(64, 96, 12, 5, 40) + e(84, 110, 12, 5, -40),  # 2 ince yapraklar
    e(44, 74, 6, 11, -10) + e(70, 82, 6, 11, 10) + e(58, 120, 6, 11, -20) + e(88, 132, 6, 11, 10),  # 3 dalda goji
    e(130, 144, 6, 10, 70) + e(146, 140, 6, 10, 80) + e(162, 144, 6, 10, 100) + e(176, 146, 6, 10, 110) + e(150, 132, 6, 10, 90),  # 4 kâsedeki goji
])

GUL_ELMASI = C([
    e(100, 176, 82, 12),  # 0 tabak
    p('M40,100 C40,70 90,70 90,100 L96,160 C80,170 50,170 34,160 Z'),  # 1 çan biçimli gül elması
    p('M110,96 C110,66 160,66 160,96 L168,160 C152,170 122,170 104,160 Z'),  # 2 ikinci gül elması
    cizgi('M36,160 q10,-8 20,0 q10,-8 20,0 q10,-8 20,0 M106,160 q10,-8 20,0 q10,-8 20,0 q10,-8 20,0'),  # 3 fırfırlı uçlar
    r(63, 60, 4, 14) + r(133, 56, 4, 14) + e(150, 52, 16, 7, -20),  # 4 saplar, yaprak
])

KUZUKULAGI = C([
    cizgi('M100,190 L80,104 M100,190 L100,92 M100,190 L120,104 M100,190 L56,124 M100,190 L144,124'),  # 0 saplar
    p('M80,104 C60,80 66,40 80,20 C94,40 100,80 80,104 Z') + p('M100,92 C84,66 88,30 100,10 C112,30 116,66 100,92 Z') + p('M120,104 C106,80 106,40 120,20 C134,40 140,80 120,104 Z'),  # 1 ok biçimli yapraklar
    p('M56,124 C34,110 30,76 40,56 C56,74 64,104 56,124 Z') + p('M144,124 C166,110 170,76 160,56 C144,74 136,104 144,124 Z'),  # 2 yan yapraklar
    cizgi('M80,100 L80,30 M100,88 L100,20 M120,100 L120,30 M54,118 L42,66 M146,118 L158,66'),  # 3 damarlar
    r(88, 158, 24, 8, 3) + cizgi('M88,162 C74,150 74,176 88,166 M112,162 C126,150 126,176 112,166'),  # 4 fiyonk
])

PIRINC_BASAGI = C([
    cizgi('M0,184 q12,-6 25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0'),  # 0 çeltik suyu
    cizgi('M50,184 C50,120 60,70 90,40 M70,184 C74,130 90,90 120,70 M36,184 C30,140 24,100 14,80'),  # 1 saplar
    p('M48,180 C40,150 30,130 20,120 C34,128 46,140 54,170 Z') + p('M66,180 C76,150 90,130 104,124 C90,136 80,150 72,180 Z'),  # 2 yapraklar
    ''.join(e(x, y, 4, 7, a) for x, y, a in ((94, 44, 30), (100, 54, 40), (104, 66, 40), (106, 78, 30), (124, 74, 40), (128, 86, 30), (130, 98, 20), (14, 84, -20), (12, 96, -10))),  # 3 pirinç taneleri
    p('M120,150 L196,150 C192,176 168,188 158,188 C148,188 124,176 120,150 Z') + p('M120,150 C124,136 140,140 146,134 C154,130 168,140 176,134 C184,132 194,142 196,150 Z'),  # 4 pirinç kâsesi
])

BUGDAY_BASAGI = C([
    cizgi('M70,190 L70,70 M100,190 L100,50 M130,190 L130,70'),  # 0 saplar
    p('M70,150 C54,140 44,120 42,104 C56,116 64,130 70,140 Z') + p('M130,140 C146,130 156,110 158,94 C144,106 136,120 130,130 Z'),  # 1 yapraklar
    ''.join(e(x - 6, y, 5, 8, -25) + e(x + 6, y, 5, 8, 25) for x, y0 in ((70, 30), (100, 10), (130, 30)) for y in (y0 + 14, y0 + 28, y0 + 42)),  # 2 başak taneleri
    cizgi('M64,44 l-10,-20 M76,44 l10,-20 M94,24 l-10,-20 M106,24 l10,-20 M124,44 l-10,-20 M136,44 l10,-20'),  # 3 kılçıklar
    e(160, 172, 34, 16) + cizgi('M144,164 l8,14 M158,162 l8,14 M172,164 l8,14'),  # 4 somun ekmek
])

VANILYA = C([
    cizgi('M10,20 C60,40 80,90 70,190') + e(40, 40, 20, 9, 30) + e(82, 100, 20, 9, -60),  # 0 sarmaşık, kalın yapraklar
    e(98, 150, 4, 30, 10) + e(112, 146, 4, 30, -5) + e(126, 150, 4, 30, -15),  # 1 vanilya çubukları
    ''.join(f'<g transform="translate(140 64) rotate({a})">{e(0, -22, 7, 20)}</g>' for a in (0, 72, 144, 216, 288)),  # 2 taç yapraklar
    p('M140,60 C128,62 128,78 140,80 C152,78 152,62 140,60 Z'),  # 3 boru gibi dudak
    r(150, 160, 40, 8, 3) + e(150, 176, 6, 18, 80) + e(170, 178, 6, 18, 80),  # 4 bağlanmış kuru çubuklar
])

# ================= Dinozorlar =================

BULASIK_YIKAYAN_DINOZOR = C([
    r(110, 128, 88, 60, 3) + cizgi('M0,188 L200,188') + cizgi('M154,128 L154,188'),  # 0 tezgâh
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M118,128 L150,128 L146,140 L122,140 Z') + cizgi('M140,128 L140,104 L128,104 L128,110'),  # 7 lavabo, musluk
    e(170, 122, 20, 5) + e(170, 114, 20, 5) + e(170, 106, 20, 5),  # 8 tabak yığını
    c(116, 116, 5) + c(126, 108, 4) + c(110, 102, 3) + c(136, 118, 4),  # 9 köpükler
])

AGAC_SUSLEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(152, 150, 14, 38),  # 0 zemin, gövde
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M160,36 L198,150 L120,150 Z'),  # 7 çam ağacı
    c(152, 90, 5) + c(172, 110, 5) + c(140, 126, 5) + c(182, 136, 5) + c(160, 136, 5),  # 8 süsler
    cokgen(yildiz(160, 32, 11, 5)) + cizgi('M136,110 C150,120 172,116 184,104'),  # 9 yıldız, sim
    c(112, 140, 6) + cizgi('M112,134 l0,-6'),  # 10 elindeki süs
])

ELMA_TOPLAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(160, 90, 14, 98),  # 0 zemin, ağaç gövdesi
    c(166, 64, 34),  # 1 ağaç tacı
    *_d(-2, 56, 0.73),  # 2–7 dinozor
    c(150, 54, 6) + c(176, 48, 6) + c(186, 76, 6) + c(156, 82, 6),  # 8 elmalar
    p('M112,160 L150,160 L146,186 L116,186 Z') + cizgi('M112,160 C114,146 148,146 150,160') + c(124, 156, 6) + c(138, 156, 6),  # 9 elma sepeti
    c(114, 132, 6),  # 10 elindeki elma
])

UTU_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M130,140 L176,188 M176,140 L130,188'),  # 0 zemin, ütü masası ayakları
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M110,134 L190,134 C198,134 198,142 190,142 L110,142 Z'),  # 7 ütü masası
    p('M140,134 L150,118 L176,118 L186,134 Z') + cizgi('M156,118 L158,128 M170,118 L168,128'),  # 8 tişört
    p('M114,130 C114,118 128,114 140,120 L140,130 Z') + cizgi('M120,118 C120,110 132,110 134,118'),  # 9 ütü
    cizgi('M122,110 C118,104 126,100 122,94 M132,110 C128,104 136,100 132,94'),  # 10 buhar
])

SU_BIRIKINTISINDE_ZIPLAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + e(86, 186, 72, 8),  # 0 zemin, su birikintisi
    *_d(14, 30, 0.7),  # 1–6 havada dinozor
    cizgi('M20,176 l-8,-12 M30,172 l-4,-14 M146,176 l8,-12 M136,172 l4,-14'),  # 7 sıçrayan su
    p('M140,30 C140,16 160,12 168,22 C176,14 192,20 190,32 C198,36 194,48 184,46 L146,46 C136,46 134,34 140,30 Z'),  # 8 bulut
    cizgi('M150,56 l-3,8 M166,58 l-3,8 M182,54 l-3,8 M174,72 l-3,8 M158,74 l-3,8'),  # 9 yağmur damlaları
])

AYAKKABI_BAGLAYAN_DINOZOR = C([ters(q) for q in [
    cizgi('M0,188 L200,188') + r(130, 150, 60, 38, 3) + cizgi('M130,160 L190,160'),  # 0 zemin, ayakkabı kutusu
    *_d(-2, 56, 0.73, ek_sonra=[r(58, 166, 32, 16, 7) + r(94, 166, 32, 16, 7) + cizgi('M64,170 l12,0 M64,176 l12,0 M100,170 l12,0 M100,176 l12,0')]),  # 1–7 dinozor, spor ayakkabılar
    cizgi('M74,184 C70,192 82,194 84,186 M90,184 C96,192 108,188 100,182'),  # 8 bağcık
    e(160, 140, 22, 9) + cizgi('M146,138 l8,-4 M158,136 l8,-4'),  # 9 kutudaki ayakkabı
]])

TELEFONLA_KONUSAN_DINOZOR = C([
    r(116, 140, 80, 8, 2) + r(124, 148, 6, 40) + r(182, 148, 6, 40) + cizgi('M0,188 L200,188'),  # 0 sehpa
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M140,140 L144,116 L184,116 L188,140 Z') + c(164, 128, 8),  # 7 telefon
    p('M100,86 C96,96 100,112 108,118 L116,112 C108,104 106,96 110,90 Z'),  # 8 ahize
    cizgi('M114,116 C130,136 140,120 150,118'),  # 9 kıvrık kablo
    cizgi('M124,82 q6,-6 0,-12 M132,86 q10,-10 0,-20'),  # 10 ses dalgaları
], adimlar=[[4], [5], [6, 3], [1, 2], [7, 8, 9], [10, 0]])

CORBA_ICEN_DINOZOR = C([
    r(110, 140, 86, 8, 2) + r(118, 148, 6, 40) + r(182, 148, 6, 40) + cizgi('M0,188 L200,188'),  # 0 masa
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M130,122 L190,122 C188,136 176,140 160,140 C144,140 132,136 130,122 Z') + e(160, 122, 30, 5),  # 7 çorba kâsesi
    cizgi('M110,128 L136,112') + e(140, 110, 7, 4, -30),  # 8 kaşık
    cizgi('M150,112 C146,104 154,100 150,92 M164,112 C160,104 168,100 164,92 M178,112 C174,104 182,100 178,92'),  # 9 buhar
])

SAC_TARAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(150, 40, 40, 100, 18) + r(166, 140, 8, 48) + r(150, 184, 40, 6, 2),  # 0 zemin, ayna
    *_d(-2, 56, 0.73, ek_sonra=[c(118, 50, 8) + c(130, 44, 8) + c(142, 46, 8) + c(110, 60, 7)]),  # 1–7 dinozor, kıvırcık perçem
    r(104, 78, 8, 26, 2) + cizgi('M104,82 l-8,0 M104,88 l-8,0 M104,94 l-8,0 M104,100 l-8,0'),  # 8 tarak
    c(170, 70, 7) + c(178, 64, 6) + cizgi('M160,90 q10,10 20,0'),  # 9 aynadaki yansıma
])

SOFRA_KURAN_DINOZOR = C([
    r(104, 140, 92, 8, 2) + r(112, 148, 6, 40) + r(182, 148, 6, 40) + cizgi('M0,188 L200,188'),  # 0 masa
    p('M104,140 L196,140 L190,156 L110,156 Z'),  # 1 masa örtüsü
    *_d(6, 76, 0.62),  # 2–7 dinozor
    e(132, 136, 14, 4) + e(172, 136, 14, 4),  # 8 tabaklar
    r(148, 120, 10, 16, 2) + p('M150,120 C146,108 160,108 156,120 Z') + _cicek(153, 104, 0.4),  # 9 vazo, çiçek
    e(110, 136, 12, 4) + cizgi('M110,132 l0,-10'),  # 10 elindeki tabak, çatal
    cizgi('M152,0 L152,40') + p('M134,58 C134,40 170,40 170,58 Z') + c(152, 62, 4),  # 11 sarkan lamba
])

# ================= Çiçekler =================

SUMBULTEBER = C([
    p('M70,160 L130,160 L122,194 L78,194 Z') + r(64, 152, 72, 10, 3),  # 0 saksı
    cizgi('M100,152 L100,40'),  # 1 uzun sap
    p('M98,152 C84,124 70,108 56,100 C70,120 82,136 94,154 Z') + p('M102,152 C116,124 130,108 144,100 C130,120 118,136 106,154 Z'),  # 2 ince yapraklar
    ''.join(g(100 + dx, y, e(0, -8, 5, 9) + c(0, -16, 5), 1, a) for dx, y, a in ((-8, 124, -40), (8, 116, 40), (-8, 100, -40), (8, 92, 40), (-6, 76, -30), (6, 68, 30))),  # 3 boru çiçekler
    e(100, 40, 5, 10) + e(94, 52, 4, 8, -20) + e(106, 52, 4, 8, 20),  # 4 tomurcuklar
], adimlar=[[1], [3], [4], [2], [0]])

AKSAM_SEFASI = C([
    p('M50,160 L150,160 L140,194 L60,194 Z') + r(44, 152, 112, 10, 3),  # 0 saksı
    e(70, 128, 22, 14, -20) + e(130, 128, 22, 14, 20) + e(100, 114, 26, 16) + e(60, 100, 18, 11, -30) + e(140, 100, 18, 11, 30),  # 1 çalı yaprakları
    ''.join(g(x, y, p('M0,0 L-4,-18 C-14,-22 -14,-34 0,-34 C14,-34 14,-22 4,-18 Z'), 1, a) for x, y, a in ((60, 90, -20), (96, 92, 0), (136, 90, 20), (78, 74, -10), (118, 74, 10))),  # 2 borazan çiçekler
    ''.join(g(x, y, e(0, -28, 7, 3), 1, a) for x, y, a in ((60, 90, -20), (96, 92, 0), (136, 90, 20), (78, 74, -10), (118, 74, 10))),  # 3 çiçek ağızları
    c(168, 32, 14) + c(30, 30, 3) + c(46, 18, 2),  # 4 dolunay, yıldızlar
])

ATES_TOPU_ZAMBAGI = C([
    p('M60,160 L140,160 L132,194 L68,194 Z') + r(54, 152, 92, 10, 3),  # 0 saksı
    ayna(p('M98,152 C80,130 56,124 40,130 C54,144 76,150 98,156 Z') + cizgi('M96,152 L48,132')),  # 1 geniş yapraklar
    r(96, 96, 8, 56, 3),  # 2 kalın sap
    c(100, 68, 46),  # 3 top biçimli çiçek
    ''.join(cizgi(f'M100,68 L{100 + 40 * math.cos(math.radians(a)):.1f},{68 + 40 * math.sin(math.radians(a)):.1f}') for a in range(0, 360, 20)),  # 4 ince çiçek sapçıkları
    ''.join(c(100 + 40 * math.cos(math.radians(a)), 68 + 40 * math.sin(math.radians(a)), 3.5) for a in range(0, 360, 20)),  # 5 başçıklar
    c(100, 68, 9),  # 6 göbek
])

CEZAYIR_MENEKSESI = C([
    p('M40,158 L160,158 L150,194 L50,194 Z') + r(34, 150, 132, 10, 3),  # 0 saksı
    e(52, 136, 22, 10, -20) + e(148, 136, 22, 10, 20) + e(84, 126, 20, 10, -40) + e(118, 126, 20, 10, 40),  # 1 parlak yapraklar
    ''.join(g(x, y, ''.join(f'<g transform="rotate({i * 72})">{p("M0,0 C-8,-6 -6,-20 4,-22 C10,-14 8,-6 0,0 Z")}</g>' for i in range(5)), 1) for x, y in ((60, 96), (100, 78), (140, 96), (100, 120))),  # 2 fırıldak çiçekler
    ''.join(c(x, y, 4) for x, y in ((60, 96), (100, 78), (140, 96), (100, 120))),  # 3 çiçek göbekleri
    cizgi('M60,150 L60,112 M100,150 L100,136 M140,150 L140,112'),  # 4 saplar
])

OLMEZ_CICEK = C([
    p('M40,150 L160,150 L148,194 L52,194 Z') + r(34, 142, 132, 10, 3),  # 0 saksı
    ayna(e(54, 128, 20, 8, -20) + e(76, 112, 18, 7, -40)) + cizgi('M100,142 L100,96') + ayna(cizgi('M96,142 L60,92')),  # 1 dar yapraklar, saplar
    ayna(_bulut(58, 86, 18, 12)),  # 2 yan çiçekler
    _bulut(100, 74, 22, 12),  # 3 orta çiçek
    ayna(c(58, 86, 8)) + c(100, 74, 9),  # 4 çiçek göbekleri
])

SU_SUMBULU = C([
    deniz(150),  # 0 su
    e(60, 150, 24, 14) + e(140, 150, 24, 14) + e(100, 156, 26, 14),  # 1 şişkin yaprak sapları
    p('M60,140 C40,110 50,80 70,74 C76,100 70,120 64,140 Z') + p('M140,140 C160,110 150,80 130,74 C124,100 130,120 136,140 Z'),  # 2 parlak yapraklar
    cizgi('M100,146 L100,60'),  # 3 çiçek sapı
    ''.join(_cicek(100 + dx, y, 0.55, 6, 11) for dx, y in ((-14, 104), (14, 98), (-12, 76), (12, 70), (0, 50))),  # 4 eflatun çiçekler
    cizgi('M60,180 l0,14 M80,182 l0,14 M120,182 l0,14 M140,180 l0,14'),  # 5 kökler
])

KETEN_CICEGI = C([
    cizgi('M0,188 L200,188'),  # 0 tarla
    cizgi('M40,188 C40,150 34,110 30,80 M80,188 C80,140 86,100 90,60 M120,188 C120,150 116,110 112,90 M160,188 C160,140 166,100 170,70'),  # 1 ince saplar
    ''.join(e(x, y, 3, 8, a) for x, y, a in ((36, 140, 20), (84, 120, -20), (118, 140, 20), (164, 120, -20), (36, 110, -20), (88, 90, 20), (166, 96, 20))),  # 2 ince yapraklar
    _cicek(30, 74, 0.9) + _cicek(90, 54, 0.9) + _cicek(112, 84, 0.9) + _cicek(170, 64, 0.9),  # 3 mavi çiçekler
    c(60, 100, 6) + c(140, 110, 6) + cizgi('M60,106 L62,140 M140,116 L142,150'),  # 4 tohum kapsülleri
])

CICEKLI_KUGU = C([
    deniz(158),  # 0 göl
    p('M30,150 C30,120 70,110 110,124 L150,140 C140,170 50,176 30,150 Z'),  # 1 gövde
    p('M60,132 C70,112 104,116 120,134 C100,142 78,144 60,132 Z'),  # 2 kanat
    p('M134,140 C156,118 150,84 136,72 C128,64 134,46 150,48 L154,60 C144,60 142,70 148,80 C164,100 168,126 148,148 Z'),  # 3 kıvrık boyun
    c(150, 52, 12),  # 4 baş
    p('M160,50 L180,58 L160,60 Z') + nokta(152, 48, 2.5),  # 5 gaga, göz
    _cicek(140, 38, 0.4) + _cicek(152, 34, 0.4) + _cicek(164, 40, 0.4),  # 6 çiçek tacı
    _cicek(30, 120, 0.6) + _cicek(184, 120, 0.6) + e(44, 156, 14, 5),  # 7 sudaki çiçekler
])

CICEKLI_KOALA = C([
    _yer(),  # 0 çimen
    ayna(e(76, 168, 16, 12)),  # 1 ayaklar
    e(100, 140, 40, 40),  # 2 gövde
    ayna(c(58, 64, 22) + c(58, 64, 11)),  # 3 kulaklar
    c(100, 82, 38),  # 4 baş
    e(100, 92, 11, 14) + ayna(nokta(84, 76, 4)),  # 5 burun, gözler
    ayna(_cicek(74, 42, 0.5) + _cicek(88, 36, 0.5)) + _cicek(100, 34, 0.5),  # 6 çiçek tacı
    ayna(e(70, 130, 10, 18, 30)) + _cicek(100, 140, 0.8),  # 7 kollar, elindeki çiçek
])

CICEKLI_KARAVAN = C([
    _yol(),  # 0 yol
    p('M20,70 C20,56 30,50 44,50 L160,50 C176,50 186,60 186,76 L186,166 L20,166 Z'),  # 1 karavan
    r(40, 76, 50, 34, 4) + r(116, 76, 50, 34, 4) + cizgi('M65,76 L65,110 M141,76 L141,110'),  # 2 pencereler
    r(36, 110, 58, 14, 2) + r(112, 110, 58, 14, 2),  # 3 çiçek kutuları
    _cicek(48, 106, 0.45) + _cicek(64, 104, 0.45) + _cicek(80, 106, 0.45) + _cicek(124, 106, 0.45) + _cicek(140, 104, 0.45) + _cicek(156, 106, 0.45),  # 4 pencere çiçekleri
    r(96, 120, 18, 46, 3),  # 5 kapı
    _teker(54, 168, 16) + _teker(150, 168, 16),  # 6 tekerlekler
    _cicek(30, 144, 0.6) + _cicek(176, 144, 0.6) + cizgi('M186,150 L198,150'),  # 7 yan çiçekler, çeki demiri
])


YENI = {
    'geyik-bocegi': GEYIK_BOCEGI, 'nautilus': NAUTILUS, 'kakim': KAKIM, 'sansar': SANSAR, 'bastankara': BASTANKARA,
    'culluk': CULLUK, 'kasikci-kusu': KASIKCI_KUSU, 'muren': MUREN, 'testere-baligi': TESTERE_BALIGI, 'dodo': DODO,
    'kardan-kugu': KARDAN_KUGU, 'kardan-koyun': KARDAN_KOYUN, 'kardan-ugur-bocegi': KARDAN_UGUR_BOCEGI,
    'kizakli-lama': KIZAKLI_LAMA, 'patenci-tilki': PATENCI_TILKI, 'karli-balkon': KARLI_BALKON,
    'kayakci-koala': KAYAKCI_KOALA, 'kar-kureyen-tavsan': KAR_KUREYEN_TAVSAN, 'kardan-kartal': KARDAN_KARTAL,
    'kardan-kelebek': KARDAN_KELEBEK,
    'cicek-kamyoneti': CICEK_KAMYONETI, 'sinema-kamyoneti': SINEMA_KAMYONETI, 'dalgic-teknesi': DALGIC_TEKNESI,
    'ekim-makinesi': EKIM_MAKINESI, 'muz-botu': MUZ_BOTU, 'pazar-arabasi': PAZAR_ARABASI,
    'korsan-gemisi': KORSAN_GEMISI, 'saman-arabasi': SAMAN_ARABASI, 'iskele': ISKELE, 'sarj-istasyonu': SARJ_ISTASYONU,
    'noni': NONI, 'aki-meyvesi': AKI, 'pitanga': PITANGA, 'aronya': ARONYA, 'goji': GOJI, 'gul-elmasi': GUL_ELMASI,
    'kuzukulagi': KUZUKULAGI, 'pirinc-basagi': PIRINC_BASAGI, 'bugday-basagi': BUGDAY_BASAGI, 'vanilya': VANILYA,
    'bulasik-yikayan-dinozor': BULASIK_YIKAYAN_DINOZOR, 'agac-susleyen-dinozor': AGAC_SUSLEYEN_DINOZOR,
    'elma-toplayan-dinozor': ELMA_TOPLAYAN_DINOZOR, 'utu-yapan-dinozor': UTU_YAPAN_DINOZOR,
    'su-birikintisinde-ziplayan-dinozor': SU_BIRIKINTISINDE_ZIPLAYAN_DINOZOR,
    'ayakkabi-baglayan-dinozor': AYAKKABI_BAGLAYAN_DINOZOR, 'telefonla-konusan-dinozor': TELEFONLA_KONUSAN_DINOZOR,
    'corba-icen-dinozor': CORBA_ICEN_DINOZOR, 'sac-tarayan-dinozor': SAC_TARAYAN_DINOZOR,
    'sofra-kuran-dinozor': SOFRA_KURAN_DINOZOR,
    'sumbulteber': SUMBULTEBER, 'aksam-sefasi': AKSAM_SEFASI, 'ates-topu-zambagi': ATES_TOPU_ZAMBAGI,
    'cezayir-menekse': CEZAYIR_MENEKSESI, 'olmez-cicek': OLMEZ_CICEK, 'su-sumbulu': SU_SUMBULU,
    'keten-cicegi': KETEN_CICEGI, 'cicekli-kugu': CICEKLI_KUGU, 'cicekli-koala': CICEKLI_KOALA,
    'cicekli-karavan': CICEKLI_KARAVAN,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
