"""Parti 23 (26 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (mavi-ayakli-sumsuk, galago, kardan-kaplan, kardan-papagan, karli-kuyu,
karli-sera, romanesko, mesale-cicegi, lobelya, cicekli-panda) x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import deniz, cicek5, g
from etkinlik_cizim9 import _d
from etkinlik_cizim20 import _kar, _teker, _karli_yer


def _nota(x, y):
    return cizgi(f'M{x},{y} l0,-14 l10,4 M{x},{y} a4,3 0 1 1 -1,0')


# ================= Hayvanlar =================

BINTURONG = C([
    r(0, 150, 200, 12, 5) + cizgi('M150,150 L170,196 M60,162 L40,196'),  # 0 dal
    p('M46,132 C20,136 8,160 22,178 C34,190 54,182 50,166 C48,158 38,158 38,166 C28,160 32,146 50,142 Z'),  # 1 kıvrık kalın kuyruk
    r(64, 132, 14, 28, 6) + r(130, 132, 14, 28, 6),  # 2 bacaklar
    p('M40,130 C40,100 80,92 120,94 C150,96 166,108 164,130 C162,150 44,152 40,130 Z'),  # 3 tüylü gövde
    cizgi('M70,104 l-4,8 M90,100 l-4,8 M110,100 l-4,8 M130,102 l-4,8'),  # 4 tüy çizgileri
    p('M150,74 L146,56 L160,66 Z') + p('M180,74 L186,56 L172,66 Z'),  # 5 püsküllü kulaklar
    e(166, 92, 24, 22),  # 6 baş
    nokta(158, 88, 3) + nokta(174, 88, 3) + e(166, 102, 5, 3) + cizgi('M156,100 l-16,-2 M176,100 l16,-2'),  # 7 yüz
], adimlar=[[6], [5], [7], [3, 4], [2], [1, 0]])

GALAGO = C([
    r(0, 160, 200, 10, 5),  # 0 dal
    r(95, 150, 10, 46, 5),  # 1 aşağı sarkan uzun kuyruk
    ayna(e(80, 156, 10, 6)),  # 2 ayaklar
    e(100, 128, 28, 32),  # 3 gövde
    ayna(c(66, 54, 18) + c(66, 54, 9)),  # 4 kocaman kulaklar
    c(100, 74, 28),  # 5 baş
    ayna(c(88, 72, 10) + nokta(88, 72, 5)) + e(100, 88, 4, 3),  # 6 iri gözler, burun
    ayna(e(78, 128, 6, 14, 20)),  # 7 kollar
])

NUMBAT = C([
    cizgi('M0,184 L200,184') + p('M150,184 C150,164 196,164 196,184 Z'),  # 0 zemin, kütük
    p('M40,140 C20,120 10,96 26,86 C36,96 40,114 52,126 Z'),  # 1 püsküllü kuyruk
    r(60, 150, 12, 32, 5) + r(78, 152, 12, 30, 5) + r(118, 152, 12, 30, 5) + r(136, 150, 12, 32, 5),  # 2 bacaklar
    p('M44,140 C44,116 80,108 120,110 C150,112 160,124 158,142 C156,160 48,162 44,140 Z'),  # 3 gövde
    cizgi('M80,114 l0,16 M96,112 l0,18 M112,112 l0,18 M128,114 l0,16'),  # 4 sırt çizgileri
    p('M150,124 C158,110 172,106 188,118 L196,126 L186,130 C176,136 160,138 150,134 Z'),  # 5 sivri baş
    nokta(168, 120, 3) + cizgi('M160,116 L176,122') + c(158, 112, 5),  # 6 göz çizgisi, kulak
    cizgi('M196,126 l4,4 M196,126 l4,-2'),  # 7 dil
], adimlar=[[3], [5], [6, 7], [2], [4], [1, 0]])

SAIGA = C([
    cizgi('M0,188 L200,188') + cizgi('M20,188 l4,-10 l4,10 M170,188 l4,-10 l4,10'),  # 0 bozkır
    r(70, 136, 8, 50, 3) + r(84, 138, 8, 48, 3) + r(130, 138, 8, 48, 3) + r(144, 136, 8, 50, 3),  # 1 bacaklar
    p('M62,132 C60,108 96,100 130,102 C156,104 166,116 162,134 C158,150 66,152 62,132 Z'),  # 2 gövde
    p('M158,116 C168,114 170,122 166,126 Z'),  # 3 kuyruk
    p('M68,118 C60,104 58,92 62,82 L78,86 C76,96 80,106 86,112 Z'),  # 4 boyun
    p('M46,80 C40,66 54,58 70,62 C80,66 82,78 74,86 C66,92 50,94 46,80 Z'),  # 5 baş
    p('M46,80 C34,82 30,94 40,98 C48,98 50,90 48,84 Z'),  # 6 sarkık burun
    cizgi('M62,62 C60,46 64,34 60,24 M70,64 C72,48 70,36 74,26') + e(78, 66, 4, 8, 40) + nokta(60, 72, 3),  # 7 boynuzlar, kulak, göz
], adimlar=[[5, 6], [7], [4], [2], [1], [3, 0]])

SUMSUK = C([
    r(0, 184, 200, 12, 2),  # 0 kaya
    ayna(p('M70,184 L88,170 L94,184 Z') + p('M62,186 C62,176 90,176 92,186 Z')),  # 1 mavi perdeli ayaklar
    ayna(r(84, 150, 8, 24, 3)),  # 2 bacaklar
    e(100, 120, 34, 40),  # 3 gövde
    ayna(p('M70,100 C54,120 54,150 66,160 C74,140 76,120 76,104 Z')),  # 4 kanatlar
    e(100, 126, 20, 26),  # 5 beyaz göğüs
    c(100, 66, 22),  # 6 baş
    ayna(nokta(92, 62, 3)) + p('M94,72 L100,108 L106,72 Z'),  # 7 gözler, uzun gaga
])

PIKA = C([
    r(0, 176, 200, 20, 4) + p('M10,176 C14,150 50,150 56,176 Z') + p('M140,176 C146,156 186,156 190,176 Z'),  # 0 kayalar
    cizgi('M60,176 l-4,-18 M66,176 l2,-20 M72,176 l6,-16') + e(64, 154, 6, 4) + e(80, 158, 6, 4),  # 1 ot demeti
    e(110, 150, 36, 28),  # 2 tombul gövde
    e(96, 176, 10, 5) + e(126, 176, 10, 5),  # 3 ayaklar
    c(122, 104, 12) + c(150, 108, 12),  # 4 yuvarlak kulaklar
    c(136, 128, 24),  # 5 baş
    nokta(128, 124, 3) + nokta(146, 124, 3) + e(137, 136, 3, 2.5) + cizgi('M124,134 l-14,-2 M150,134 l14,-2'),  # 6 yüz
    cizgi('M90,136 L74,152 M84,128 L70,140'),  # 7 ağzındaki otlar
], adimlar=[[5], [4], [6], [2], [3], [0, 1, 7]])

FOSSA = C([
    cizgi('M0,188 L200,188') + r(0, 60, 200, 10, 5),  # 0 zemin, dal
    p('M40,124 C10,110 6,80 16,70 C24,80 24,100 46,112 Z'),  # 1 upuzun kuyruk
    r(56, 140, 10, 46, 4) + r(72, 142, 10, 44, 4) + r(124, 142, 10, 44, 4) + r(140, 140, 10, 46, 4),  # 2 bacaklar
    p('M44,128 C44,108 80,102 120,104 C150,106 160,116 158,132 C156,150 48,152 44,128 Z'),  # 3 ince uzun gövde
    p('M150,114 C152,96 170,88 186,96 C194,102 194,116 186,120 C176,126 160,126 150,122 Z'),  # 4 baş
    c(164, 90, 7) + c(180, 92, 7),  # 5 yuvarlak kulaklar
    nokta(176, 104, 3) + e(192, 110, 3, 3) + cizgi('M184,116 l14,2 M184,118 l14,6'),  # 6 göz, burun, bıyık
])

TAZMANYA = C([
    cizgi('M0,186 L200,186') + p('M20,186 C26,170 46,170 50,186 Z'),  # 0 zemin, taş
    p('M50,150 C30,150 24,140 30,132 C40,136 46,140 56,140 Z'),  # 1 kalın kuyruk
    r(66, 150, 18, 34, 6) + r(124, 150, 18, 34, 6),  # 2 kısa bacaklar
    p('M50,140 C48,110 80,100 112,102 C140,104 156,118 152,142 C148,164 54,164 50,140 Z'),  # 3 tıknaz gövde
    p('M70,130 C90,140 120,140 140,128'),  # 4 göğüs çizgisi
    c(140, 76, 12) + c(176, 78, 12),  # 5 kulaklar
    e(156, 102, 30, 26),  # 6 iri baş
    nokta(146, 96, 3) + nokta(168, 96, 3) + e(158, 108, 5, 4) + p('M144,116 C150,128 166,128 172,116 Z') + ucgen(150, 118, 2, 4) + ucgen(166, 118, 2, 4),  # 7 yüz, açık ağız
], adimlar=[[6], [5], [7], [3, 4], [2], [1, 0]])

GERENUK = C([
    cizgi('M0,188 L200,188') + r(160, 60, 8, 128, 3) + e(164, 52, 34, 18),  # 0 zemin, akasya
    r(40, 136, 8, 50, 3) + r(52, 138, 8, 48, 3) + r(90, 138, 8, 48, 3) + r(102, 136, 8, 50, 3),  # 1 ince bacaklar
    p('M34,132 C32,112 60,104 90,106 C112,108 120,118 116,134 C112,148 38,150 34,132 Z'),  # 2 gövde
    p('M36,118 C30,116 28,122 32,128 Z'),  # 3 kuyruk
    p('M104,116 C112,96 120,76 130,62 L140,68 C132,84 124,102 118,122 Z'),  # 4 çok uzun boyun
    p('M128,62 C130,50 144,44 152,52 C156,58 152,66 144,66 Z'),  # 5 baş
    e(130, 48, 4, 10, -30) + e(142, 44, 4, 10, 20) + nokta(142, 56, 2.5),  # 6 kulaklar, göz
    e(150, 66, 8, 5) + e(166, 70, 6, 4),  # 7 yediği yapraklar
])

KIZILGERDAN = C([
    r(10, 150, 180, 10, 5) + e(30, 140, 12, 6, -20) + e(170, 142, 12, 6, 20),  # 0 dal, yapraklar
    cizgi('M90,150 l-4,-14 M110,150 l4,-14'),  # 1 bacaklar
    p('M50,110 L22,100 L30,118 Z'),  # 2 kuyruk
    e(100, 110, 50, 34),  # 3 yuvarlak gövde
    e(118, 116, 28, 24),  # 4 kızıl göğüs
    p('M70,100 C80,90 110,92 112,108 C100,118 80,116 70,100 Z'),  # 5 kanat
    c(136, 84, 22),  # 6 baş
    nokta(142, 80, 3.5) + p('M156,84 L170,88 L156,92 Z'),  # 7 göz, gaga
], adimlar=[[3], [6], [7], [4], [5], [2, 1, 0]])

# ================= Kış =================

KARDAN_GERGEDAN = C([
    _karli_yer(186),  # 0 karlı zemin
    c(140, 140, 40),  # 1 alt kartopu (gövde)
    e(78, 128, 34, 28),  # 2 baş kartopu
    p('M48,118 L30,84 L60,110 Z') + p('M66,104 L60,86 L74,100 Z'),  # 3 iki boynuz
    e(92, 100, 5, 10, 20) + nokta(80, 116, 3.5) + nokta(60, 128, 2.5) + nokta(64, 136, 2.5),  # 4 kulak, göz, burun
    p('M96,116 C110,124 120,124 132,118 L130,132 C120,138 108,136 98,130 Z') + r(112, 130, 10, 22, 3),  # 5 atkı
    cizgi('M170,124 L196,104 M178,118 l8,-2 M150,140 L134,170'),  # 6 dal kollar
    nokta(140, 126, 3) + nokta(140, 142, 3) + nokta(140, 158, 3) + _kar((20, 30), (180, 30), (100, 20)),  # 7 düğmeler, kar
])

KARDAN_KOPEKBALIGI = C([
    _karli_yer(186),  # 0 karlı zemin
    e(100, 150, 80, 32),  # 1 alt kartopu (gövde)
    p('M86,120 L104,70 L124,122 Z'),  # 2 sırt yüzgeci
    p('M176,140 L198,110 L190,150 L198,182 Z'),  # 3 kuyruk
    p('M60,170 L40,190 L84,176 Z') + p('M120,174 L136,192 L144,172 Z'),  # 4 yan yüzgeçler
    nokta(46, 138, 4) + p('M28,154 C40,164 60,166 76,160') + ucgen(40, 158, 3, 5) + ucgen(56, 162, 3, 5) + cizgi('M70,132 l0,12 M78,130 l0,14'),  # 5 göz, gülen ağız, solungaç
    p('M30,128 C30,106 70,100 80,118 L80,126 C64,122 44,124 30,128 Z') + c(56, 102, 7),  # 6 bere
    _kar((20, 30), (150, 40), (190, 20), (60, 50)),  # 7 kar taneleri
])

KARDAN_KAPLAN = C([
    _karli_yer(186),  # 0 karlı zemin
    c(100, 146, 40),  # 1 alt kartopu
    ayna(p('M70,50 L66,28 L86,42 Z')),  # 2 kulaklar
    c(100, 74, 32),  # 3 baş
    ayna(cizgi('M70,66 l10,4 M70,76 l10,2 M80,48 l4,8')),  # 4 kaplan çizgileri
    ayna(nokta(88, 70, 3.5)) + e(100, 84, 6, 4) + cizgi('M100,88 Q92,96 86,92 M100,88 Q108,96 114,92'),  # 5 yüz
    ayna(cizgi('M62,140 L32,122 M38,126 l-6,-8')),  # 6 dal kollar
    ayna(cizgi('M70,140 l12,4 M66,160 l14,2')) + nokta(100, 134, 3) + nokta(100, 154, 3),  # 7 gövde çizgileri, düğmeler
])

KARDAN_PAPAGAN = C([
    _karli_yer(186),  # 0 karlı zemin
    p('M88,170 L80,196 L100,186 L120,196 L112,170 Z'),  # 1 uzun kuyruk
    c(100, 140, 36),  # 2 alt kartopu
    ayna(p('M70,120 C50,136 50,164 64,172 C70,154 74,138 76,126 Z')),  # 3 kanatlar
    c(100, 76, 30),  # 4 baş
    ayna(nokta(88, 70, 3.5)) + p('M92,80 C92,96 108,96 108,80 C104,86 96,86 92,80 Z'),  # 5 gözler, kıvrık gaga
    ayna(p('M84,48 C80,36 88,28 94,40 Z')) + p('M96,46 C96,30 104,30 104,46 Z'),  # 6 tepe tüyleri
    p('M74,100 C90,110 110,110 126,100 L124,112 C110,120 90,120 76,112 Z'),  # 7 atkı
])

KIZAKLI_KAPLUMBAGA = C([
    _karli_yer(184) + _kar((20, 30), (170, 26)),  # 0 karlı yamaç
    r(20, 164, 150, 8, 4) + cizgi('M20,168 C6,168 4,150 16,146') + cizgi('M50,164 l0,-10 M140,164 l0,-10'),  # 1 kızak
    r(36, 146, 120, 10, 3),  # 2 kızak oturağı
    e(150, 132, 22, 14) + e(70, 150, 10, 6) + e(126, 150, 10, 6),  # 3 baş, ayaklar
    p('M44,146 C44,100 136,100 136,146 Z'),  # 4 kabuk
    cizgi('M60,146 L72,116 L108,116 L120,146 M72,116 L90,104 L108,116'),  # 5 kabuk desenleri
    nokta(156, 128, 3) + cizgi('M156,138 q6,4 10,0'),  # 6 yüz
    p('M136,122 C146,114 160,114 168,122 L164,130 C156,124 146,124 140,128 Z') + r(140, 126, 8, 18, 3),  # 7 atkı
], adimlar=[[4], [5], [3], [6, 7], [2], [1, 0]])

KAYAKCI_KANGURU = C([
    _karli_yer(186) + _kar((24, 30), (180, 40)),  # 0 karlı yamaç
    rr(10, 168, 160, 6, 3, -8) + rr(26, 178, 160, 6, 3, -8),  # 1 kayaklar
    p('M70,150 C40,156 20,170 6,166 C24,154 40,142 62,138 Z'),  # 2 kalın kuyruk
    p('M84,170 C70,170 66,156 76,150 L110,150 C116,160 110,170 100,172 Z'),  # 3 büyük ayaklar
    e(96, 120, 30, 36),  # 4 gövde
    e(104, 132, 14, 16),  # 5 kese
    e(118, 72, 18, 20) + e(108, 44, 5, 14, -10) + e(124, 44, 5, 14, 10) + nokta(124, 70, 3) + e(134, 80, 4, 3),  # 6 baş, kulaklar, yüz
    cizgi('M120,110 L160,140 M84,110 L50,140') + cizgi('M160,140 L168,176 M50,140 L44,176') + p('M100,96 L134,96 L132,104 L102,104 Z'),  # 7 batonlar, atkı
])

PATENCI_ORDEK = C([
    e(100, 182, 94, 12) + _kar((20, 20), (180, 30)),  # 0 buz pisti
    rr(64, 162, 34, 6, 3, 0) + rr(102, 162, 34, 6, 3, 0) + cizgi('M70,168 l0,6 M130,168 l0,6'),  # 1 patenler
    r(76, 140, 10, 22, 3) + r(112, 140, 10, 22, 3),  # 2 bacaklar
    p('M54,120 C54,90 140,86 148,118 C150,144 60,150 54,120 Z'),  # 3 gövde
    p('M54,112 L30,96 L44,122 Z'),  # 4 kuyruk
    c(132, 70, 22),  # 5 baş
    p('M152,72 L178,76 L152,82 Z') + nokta(136, 66, 3),  # 6 gaga, göz
    p('M114,90 C128,98 140,98 150,90 L150,100 C140,106 126,106 116,100 Z') + r(118, 98, 8, 22, 3) + p('M80,112 C96,100 120,104 124,118 C108,124 90,122 80,112 Z'),  # 7 atkı, kanat
])

KARLI_KARAVAN = C([
    _karli_yer(184) + _kar((20, 24), (180, 20), (100, 14)),  # 0 karlı zemin
    r(20, 80, 150, 88, 18),  # 1 karavan gövdesi
    p('M16,86 C20,62 160,62 174,86 C150,76 40,76 16,86 Z'),  # 2 çatıdaki kar
    r(36, 100, 30, 26, 4) + r(80, 100, 30, 26, 4),  # 3 pencereler
    r(124, 98, 30, 64, 4) + nokta(130, 132, 2.5),  # 4 kapı
    _teker(60, 170, 14),  # 5 tekerlek
    r(170, 150, 24, 6, 2) + c(194, 153, 4),  # 6 çeki demiri
    r(110, 30, 12, 30, 2) + p('M116,30 C110,14 126,10 120,0'),  # 7 baca ve duman
])

KARLI_KUYU = C([
    _karli_yer(186) + _kar((20, 30), (180, 30)),  # 0 karlı zemin
    r(56, 120, 88, 60, 6),  # 1 taş kuyu
    ayna(cizgi('M56,140 L144,140 M56,160 L144,160 M80,120 L80,140 M120,140 L120,160 M80,160 L80,180')),  # 2 taş çizgileri
    ayna(r(58, 50, 8, 74, 2)),  # 3 direkler
    p('M40,56 L100,20 L160,56 Z'),  # 4 çatı
    p('M44,52 C60,40 140,40 156,52 L100,22 Z'),  # 5 çatıdaki kar
    r(66, 76, 68, 8, 3) + cizgi('M100,84 L100,108') + p('M88,108 L112,108 L108,124 L92,124 Z'),  # 6 makara, ip, kova
    ayna(p('M56,122 C70,112 90,116 100,120 C80,124 64,126 56,122 Z')),  # 7 kuyu ağzındaki kar
])

KARLI_SERA = C([
    _karli_yer(186) + _kar((20, 20), (180, 20)),  # 0 karlı zemin
    p('M30,180 L30,100 C30,50 170,50 170,100 L170,180 Z'),  # 1 cam sera
    p('M30,100 C30,50 170,50 170,100 C150,80 50,80 30,100 Z'),  # 2 kar örtüsü
    ayna(cizgi('M66,64 L66,180 M48,120 L66,120')) + cizgi('M100,58 L100,140 M30,120 L170,120'),  # 3 cam çerçeveleri
    r(84, 140, 32, 40, 3),  # 4 kapı
    ayna(r(40, 150, 20, 14, 2) + e(50, 142, 8, 6)),  # 5 saksılar
    ayna(cicek5(50, 132, 0.4)),  # 6 içerideki çiçekler
    ayna(e(80, 96, 10, 6, -20) + e(120, 96, 10, 6, 20)) + c(100, 92, 8),  # 7 içerideki bitkiler
])

# ================= Taşıtlar =================

VIDANJOR = C([
    r(0, 184, 200, 12, 2),  # 0 yol
    e(70, 110, 64, 36),  # 1 silindir tank
    r(4, 140, 170, 22, 4),  # 2 şasi
    r(140, 90, 52, 52, 8) + r(150, 98, 32, 22, 4),  # 3 kabin, cam
    cizgi('M30,90 C20,70 30,60 50,64 M50,64 C70,68 74,80 66,90') + r(10, 104, 10, 14, 2),  # 4 hortum, vana
    _teker(40, 166, 16) + _teker(80, 166, 16) + _teker(160, 166, 16),  # 5 tekerlekler
    c(70, 110, 14) + cizgi('M20,110 L120,110'),  # 6 tank kapağı, çizgi
    r(176, 84, 10, 8, 2) + c(190, 130, 5),  # 7 tepe lambası, far
])

BATAKLIK_TEKNESI = C([
    deniz(160, 5) + cizgi('M10,150 l4,-30 M20,150 l0,-36 M180,150 l-4,-30 M190,150 l0,-34'),  # 0 bataklık, sazlar
    p('M20,140 L180,140 L170,162 L30,162 Z'),  # 1 düz tekne
    r(50, 108, 30, 32, 4) + r(84, 100, 26, 40, 4),  # 2 koltuklar
    r(118, 60, 8, 80, 2),  # 3 direk
    c(150, 90, 40),  # 4 pervane kafesi
    cizgi('M150,60 L150,120 M124,90 L176,90 M130,70 L170,110 M130,110 L170,70') + c(150, 90, 7),  # 5 pervane
    r(16, 132, 20, 8, 2),  # 6 burun
])

PAMUK_MAKINESI = C([
    cizgi('M0,188 L200,188') + ''.join(c(x, 180, 6) for x in (10, 30, 180)) + ''.join(cizgi(f'M{x},188 l0,-6') for x in (10, 30, 180)),  # 0 pamuk tarlası
    r(70, 40, 110, 90, 8),  # 1 büyük sepet
    cizgi('M80,60 L170,60 M80,80 L170,80 M80,100 L170,100'),  # 2 sepet ızgarası
    r(20, 110, 100, 40, 6),  # 3 gövde
    r(110, 110, 60, 50, 6) + r(120, 118, 36, 22, 4),  # 4 kabin
    p('M4,150 L40,130 L40,170 L4,176 Z') + cizgi('M10,154 L36,142 M10,166 L36,156'),  # 5 toplayıcı burun
    _teker(60, 166, 18) + _teker(150, 166, 18),  # 6 tekerlekler
    ''.join(c(x, y, 6) for x, y in ((96, 50), (116, 46), (140, 50), (160, 46), (126, 34))),  # 7 sepetteki pamuklar
])

RAYLI_BISIKLET = C([
    cizgi('M0,184 L200,184 M0,190 L200,190') + ''.join(r(x, 186, 10, 8, 1) for x in (10, 50, 90, 130, 170)),  # 0 ray ve traversler
    r(30, 140, 140, 10, 3),  # 1 platform
    _teker(44, 166, 16) + _teker(156, 166, 16),  # 2 tekerlekler
    cizgi('M60,140 L80,100 L120,100 L140,140 M80,100 L70,80 M120,100 L128,80'),  # 3 kadro
    r(60, 74, 24, 8, 4) + r(118, 74, 24, 8, 4),  # 4 selenler
    c(100, 132, 10) + cizgi('M100,132 l12,8 M100,132 l-12,-8'),  # 5 pedal dişlisi
    cizgi('M80,100 L60,70 M60,70 l-10,0') + cizgi('M70,60 L90,60'),  # 6 gidon
])

JONK = C([
    deniz(160, 6),  # 0 deniz
    p('M10,130 L190,130 L170,166 L30,166 Z') + p('M10,130 L4,110 L40,130 Z') + p('M190,130 L198,106 L160,130 Z'),  # 1 kıvrık gövde
    r(60, 30, 4, 100, 2) + r(120, 20, 4, 110, 2),  # 2 direkler
    p('M64,40 L104,36 L100,120 L64,124 Z'),  # 3 ön yelken
    p('M124,28 L170,24 L166,122 L124,126 Z'),  # 4 arka yelken
    cizgi('M64,60 L102,58 M64,80 L101,78 M64,100 L100,98 M124,50 L169,46 M124,74 L168,70 M124,98 L167,96'),  # 5 yelken çıtaları
    ''.join(c(x, 146, 5) for x in (50, 80, 110, 140)) + cizgi('M20,140 L180,140'),  # 6 lombozlar
])

KAR_KUREME_TRENI = C([
    _karli_yer(186) + cizgi('M0,182 L200,182'),  # 0 karlı ray
    r(80, 80, 110, 80, 6),  # 1 lokomotif gövdesi
    r(130, 50, 50, 34, 4) + r(140, 58, 30, 18, 3),  # 2 kabin
    c(50, 120, 44),  # 3 dönen kar küreği
    cizgi('M50,76 L50,164 M6,120 L94,120 M20,90 L80,150 M20,150 L80,90') + c(50, 120, 10),  # 4 kürek kanatları
    _teker(110, 166, 14) + _teker(160, 166, 14),  # 5 tekerlekler
    p('M60,60 C70,30 100,30 110,10') + _kar((96, 40), (120, 24), (80, 20)),  # 6 fışkıran kar
])

YELKENKANAT = C([
    p('M0,190 C40,170 80,180 120,166 C150,156 180,168 200,160 L200,196 L0,196 Z') + e(40, 40, 22, 8) + e(160, 30, 18, 7),  # 0 tepeler, bulutlar
    p('M20,70 L100,30 L180,70 L100,60 Z'),  # 1 üçgen kanat
    cizgi('M60,50 L100,60 M140,50 L100,60'),  # 2 kanat çıtaları
    cizgi('M100,60 L100,100 M84,100 L116,100 M84,100 L100,60 M116,100 L100,60'),  # 3 kontrol üçgeni
    r(86, 104, 40, 12, 6),  # 4 pilot gövdesi (yatay)
    c(132, 108, 9),  # 5 kask
    cizgi('M90,110 L84,100 M110,110 L116,100'),  # 6 kollar
])

ATLI_TRAMVAY = C([
    cizgi('M0,184 L200,184 M0,190 L200,190'),  # 0 ray
    r(90, 70, 104, 90, 6) + p('M84,70 C100,50 184,50 200,70 Z'),  # 1 vagon, çatı
    r(100, 84, 22, 28, 3) + r(130, 84, 22, 28, 3) + r(160, 84, 22, 28, 3),  # 2 pencereler
    _teker(112, 168, 14) + _teker(172, 168, 14),  # 3 tekerlekler
    r(36, 120, 8, 60, 3) + r(52, 122, 8, 58, 3) + r(70, 122, 8, 58, 3),  # 4 at bacakları
    p('M30,124 C28,104 50,98 70,100 C84,102 88,112 84,126 C80,138 34,140 30,124 Z') + p('M30,110 L20,140 L30,138 Z'),  # 5 at gövdesi, kuyruk
    p('M74,104 C80,86 86,72 96,64 C104,60 112,66 108,74 L96,86 C92,96 88,104 84,110 Z') + nokta(100, 68, 2.5) + p('M80,90 L92,70 L84,92 Z'),  # 6 at başı, yele
    cizgi('M84,116 L96,120 L96,140'),  # 7 koşum
])

HAVA_TAKSISI = C([
    r(0, 184, 200, 12, 2) + p('M40,184 L60,170 L140,170 L160,184 Z'),  # 0 iniş pisti
    cizgi('M70,150 L60,170 M130,150 L140,170') + r(44, 166, 112, 6, 3),  # 1 iniş ayakları
    p('M40,110 C40,80 70,70 110,70 C150,70 170,90 170,116 C170,140 150,152 110,152 L60,152 C46,152 40,136 40,110 Z'),  # 2 yolcu kabini
    p('M120,80 C150,82 162,96 164,112 L120,112 Z') + r(66, 86, 22, 22, 4) + r(92, 86, 22, 22, 4),  # 3 ön cam, pencereler
    cizgi('M60,74 L30,46 M150,74 L176,46'),  # 4 rotor kolları
    e(30, 42, 30, 6) + e(176, 42, 24, 5),  # 5 pervaneler
    c(30, 42, 4) + c(176, 42, 4) + cizgi('M50,130 L140,130'),  # 6 pervane göbekleri, şerit
])

COP_TOPLAMA_TEKNESI = C([
    deniz(156, 6),  # 0 deniz
    p('M30,130 L170,130 L160,160 L40,160 Z'),  # 1 tekne
    r(100, 84, 54, 46, 6) + r(110, 92, 30, 18, 3),  # 2 kaptan köşkü
    p('M30,130 L6,170 L40,160 Z') + cizgi('M10,162 L36,140 M16,170 L40,152'),  # 3 toplayıcı rampa
    r(44, 104, 50, 26, 4),  # 4 çöp kasası
    cizgi('M54,104 l0,26 M66,104 l0,26 M78,104 l0,26'),  # 5 kasa ızgarası
    e(20, 176, 8, 4) + r(60, 172, 10, 6, 2) + c(170, 176, 5),  # 6 sudaki çöpler
    r(124, 66, 6, 18, 2) + p('M130,66 L150,72 L130,78 Z'),  # 7 bayrak
])

# ================= Meyve ve sebze =================

ROMANESKO = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    ayna(p('M60,150 C30,140 20,110 30,90 C46,110 60,130 80,140 Z')),  # 1 dış yapraklar
    p('M50,150 C50,100 150,100 150,150 C130,170 70,170 50,150 Z'),  # 2 baş
    ayna(p('M60,140 L72,110 L84,140 Z') + p('M76,124 L88,96 L100,124 Z')),  # 3 sivri tepecikler
    p('M90,110 L100,72 L110,110 Z'),  # 4 tepe
    ayna(p('M84,150 L92,130 L100,150 Z')),  # 5 alt tepecikler
    ayna(cizgi('M66,132 l6,-8 l6,8 M82,116 l6,-8 l6,8')) + cizgi('M94,98 l6,-8 l6,8'),  # 6 spiral izleri
])

ACUR = C([
    r(0, 184, 200, 12, 2) + cizgi('M20,30 C40,20 60,40 80,24 C100,10 130,30 160,20'),  # 0 masa, sarmaşık
    p('M20,160 C10,120 50,50 120,44 C150,42 160,60 140,80 C100,110 60,160 40,170 C30,174 22,170 20,160 Z'),  # 1 uzun kıvrık acur
    cizgi('M40,150 C60,120 90,80 130,60 M30,140 C50,110 80,76 120,54'),  # 2 boyuna çizgiler
    p('M140,44 C150,30 166,30 170,40 C160,46 150,48 140,50 Z'),  # 3 sap
    p('M120,160 C120,140 180,140 180,160 C180,176 120,176 120,160 Z'),  # 4 kesilmiş dilim
    c(150, 160, 18) + ''.join(nokta(150 + dx, 160 + dy, 2) for dx, dy in ((-6, -4), (6, -4), (0, 8), (-8, 6), (8, 6))),  # 5 dilimin içi
    e(70, 34, 14, 8, -20) + e(110, 24, 12, 7, 20),  # 6 yapraklar
])

MURVER = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M100,10 L100,60 M100,40 L60,70 M100,40 L140,70 M100,60 L80,100 M100,60 L120,100'),  # 1 dallanan saplar
    e(40, 40, 18, 8, -30) + e(160, 40, 18, 8, 30),  # 2 yapraklar
    ''.join(c(60 + dx, 74 + dy, 6) for dx, dy in ((0, 0), (-10, 8), (10, 8), (0, 14), (-14, 18), (14, 18))),  # 3 sol salkım
    ''.join(c(140 + dx, 74 + dy, 6) for dx, dy in ((0, 0), (-10, 8), (10, 8), (0, 14), (-14, 18), (14, 18))),  # 4 sağ salkım
    ''.join(c(100 + dx, 104 + dy, 6) for dx, dy in ((-20, 0), (-8, 0), (4, 0), (16, 0), (-14, 12), (-2, 12), (10, 12), (-8, 24), (4, 24))),  # 5 orta salkım
    p('M60,184 L66,150 L134,150 L140,184 Z') + r(56, 144, 88, 10, 4),  # 6 kâse
    ''.join(c(x, 140, 5) for x in (76, 90, 104, 118)),  # 7 kâsedeki meyveler
])

UVEZ = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M30,20 C80,40 120,30 180,50'),  # 1 dal
    ''.join(e(x, y, 14, 6, a) for x, y, a in ((50, 40, 30), (70, 20, -30), (130, 30, 20), (150, 60, -20))),  # 2 tüylü yapraklar
    cizgi('M100,36 L80,80 M100,36 L100,86 M100,36 L120,80'),  # 3 salkım sapları
    ''.join(c(x, y, 10) for x, y in ((80, 86), (100, 92), (120, 86), (90, 108), (110, 108), (100, 124))),  # 4 meyveler
    ''.join(cizgi(f'M{x - 3},{y - 8} l3,-3 l3,3') for x, y in ((80, 86), (100, 92), (120, 86), (90, 108), (110, 108), (100, 124))),  # 5 meyve uçları
    p('M40,184 C40,160 160,160 160,184 Z') + ''.join(c(x, 166, 8) for x in (70, 100, 130)),  # 6 tabak ve meyveler
])

SAPODILLA = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    e(64, 120, 44, 50),  # 1 bütün meyve
    p('M60,72 C58,62 66,56 70,62 Z') + e(80, 66, 12, 5, 20),  # 2 sap, yaprak
    e(146, 140, 40, 40),  # 3 kesilmiş yarım
    e(146, 140, 30, 30),  # 4 iç
    e(140, 130, 4, 10, 20) + e(154, 132, 4, 10, -20) + e(146, 152, 4, 10),  # 5 tohumlar
    cizgi('M40,90 C30,110 32,140 44,156 M70,80 C80,100 82,130 76,160'),  # 6 kabuk çizgileri
])

GOLEVEZ = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M100,20 C40,30 20,80 60,100 C80,90 96,80 100,60 Z') + p('M100,20 C160,30 180,80 140,100 C120,90 104,80 100,60 Z'),  # 1 kalp biçimli yaprak
    cizgi('M100,24 L100,96 M100,50 L70,70 M100,50 L130,70'),  # 2 yaprak damarları
    cizgi('M100,96 L100,120'),  # 3 sap
    e(100, 148, 34, 30),  # 4 yumru
    cizgi('M70,140 C90,136 110,136 130,140 M72,156 C90,152 110,152 128,156 M80,126 C94,122 106,122 120,126'),  # 5 yumru halkaları
    e(160, 166, 20, 16) + e(160, 166, 12, 9),  # 6 kesilmiş parça
])

MANYOK = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M20,150 C30,120 100,96 170,110 C180,114 180,124 170,128 C110,130 50,160 30,166 C22,168 18,160 20,150 Z'),  # 1 uzun kök
    cizgi('M50,140 L60,152 M90,122 L96,136 M130,114 L134,128'),  # 2 kabuk izleri
    p('M120,150 C120,138 160,134 168,148 C168,166 126,168 120,150 Z'),  # 3 kesilmiş parça
    c(144, 152, 12) + nokta(144, 152, 2),  # 4 beyaz içi
    cizgi('M168,116 L176,70') + ''.join(e(176 + dx, 70 + dy, 12, 4, a) for dx, dy, a in ((-8, -12, -60), (8, -12, -120), (-14, -2, -10), (14, -2, -170))),  # 5 sap ve el biçimli yaprak
])

MAKADAMYA = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M30,184 C30,150 170,150 170,184 Z'),  # 1 kâse
    c(70, 130, 26),  # 2 yeşil kabuklu
    cizgi('M70,104 L70,156'),  # 3 kabuk yarığı
    c(130, 128, 24),  # 4 sert kabuk
    c(130, 128, 16),  # 5 içindeki fındık
    ''.join(c(x, y, 9) for x, y in ((60, 166), (86, 164), (110, 168), (136, 166))),  # 6 kâsedeki fındıklar
    cizgi('M70,104 C70,84 80,74 90,70') + e(100, 64, 14, 6, -10),  # 7 sap, yaprak
])

KAHVE_MEYVESI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M10,60 C60,50 140,70 190,56'),  # 1 dal
    e(40, 40, 22, 10, -20) + e(150, 40, 22, 10, 20) + e(100, 90, 20, 9, 10),  # 2 parlak yapraklar
    ''.join(e(x, y, 8, 10) for x, y in ((70, 70), (84, 74), (120, 70), (134, 72))),  # 3 kırmızı kirazlar
    ''.join(e(x, y, 7, 9) for x, y in ((76, 86), (128, 86))),  # 4 yeşil kirazlar
    p('M50,184 C50,150 150,150 150,184 Z'),  # 5 çuval
    ''.join(e(x, y, 9, 6) + cizgi(f'M{x - 6},{y} L{x + 6},{y}') for x, y in ((80, 164), (100, 160), (120, 164), (90, 176), (112, 176))),  # 6 kahve çekirdekleri
])

BERGAMOT = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    c(70, 120, 42),  # 1 bütün meyve
    ''.join(nokta(70 + dx, 120 + dy, 1.5) for dx, dy in ((-20, -10), (10, -20), (20, 10), (-10, 20), (0, 0), (-24, 14), (24, -6))),  # 2 kabuk gözenekleri
    cizgi('M70,78 L74,62') + e(88, 60, 14, 6, -20),  # 3 sap, yaprak
    c(148, 150, 30),  # 4 kesilmiş yarım
    c(148, 150, 22),  # 5 iç
    ''.join(cizgi(f'M148,150 L{148 + 22 * dx},{150 + 22 * dy}') for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0.7, 0.7), (-0.7, 0.7), (0.7, -0.7), (-0.7, -0.7))),  # 6 dilimler
])

# ================= Dinozorlar =================

GOKKUSAGI_CIZEN_DINOZOR = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    p('M110,120 C110,40 196,40 196,120 L180,120 C180,60 126,60 126,120 Z') + cizgi('M118,120 C118,52 188,52 188,120'),  # 1 duvardaki gökkuşağı
    *_d(-2, 66, 0.69),  # 2–7 dinozor
    rr(104, 96, 8, 30, 3, 30),  # 8 tebeşir
    e(150, 130, 14, 6) + e(170, 134, 12, 5),  # 9 bulutçuklar
])

SU_KAYAKCISI_DINOZOR = C([
    deniz(170, 6),  # 0 deniz
    rr(30, 162, 120, 8, 4, -6),  # 1 su kayağı
    *_d(20, 34, 0.7, True),  # 2–7 dinozor
    cizgi('M64,104 L4,80') + r(58, 98, 12, 6, 3),  # 8 çekme ipi, tutamak
    cizgi('M140,166 c10,-10 20,-10 30,0 M150,176 c8,-8 16,-8 24,0'),  # 9 dalga köpükleri
])

YOYO_OYNAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + e(170, 60, 20, 8),  # 0 zemin, bulut
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    cizgi('M108,150 L150,170'),  # 7 yo-yo ipi
    c(156, 174, 12) + c(156, 174, 4),  # 8 yo-yo
    cizgi('M170,160 l8,-6 M172,176 l10,0 M168,188 l8,4'),  # 9 hareket çizgileri
])

TOPAC_CEVIREN_DINOZOR = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    *_d(60, 54, 0.7, True),  # 1–6 dinozor
    p('M30,150 L70,150 L50,184 Z') + r(46, 136, 8, 14, 2),  # 7 topaç
    cizgi('M24,146 C10,140 8,130 16,124 M76,146 C90,140 92,130 84,124'),  # 8 dönme çizgileri
    cizgi('M54,136 C70,120 80,110 90,108'),  # 9 topaç ipi
])

SEKSEK_OYNAYAN_DINOZOR = C([
    r(0, 186, 200, 10, 2),  # 0 zemin
    r(110, 150, 40, 34, 2) + r(150, 150, 40, 34, 2) + r(130, 116, 40, 34, 2),  # 1 seksek kareleri
    *_d(-2, 46, 0.72),  # 2–7 dinozor
    cizgi('M126,160 l6,10 M168,160 l-4,10 M146,126 l4,10'),  # 8 kare çizgileri
    c(160, 102, 6),  # 9 taş
])

KONTRBASCI_DINOZOR = C([
    r(4, 186, 192, 8, 3),  # 0 sahne
    p('M150,186 C120,186 110,160 126,146 C116,130 124,110 140,108 C156,110 164,130 154,146 C170,160 160,186 150,186 Z'),  # 1 kontrbas gövdesi
    *_d(-2, 50, 0.72),  # 2–7 dinozor
    r(136, 30, 8, 80, 3) + c(140, 26, 6),  # 8 kontrbas sapı
    cizgi('M136,150 L144,150 M132,164 l16,0 M140,40 L140,176'),  # 9 teller
    _nota(40, 30) + _nota(70, 16),  # 10 notalar
])

MARAKASCI_DINOZOR = C([
    cizgi('M0,188 L200,188') + p('M150,188 C150,160 196,160 196,188 Z'),  # 0 zemin, kaktüs saksısı
    r(164, 120, 14, 50, 6) + r(150, 136, 10, 20, 5),  # 1 kaktüs
    *_d(-2, 58, 0.72, True),  # 2–7 dinozor
    e(36, 90, 12, 14) + rr(30, 102, 6, 18, 2, 0) + e(60, 64, 12, 14) + rr(56, 76, 6, 18, 2, 10),  # 8 marakaslar
    cizgi('M18,80 l-8,-4 M20,92 l-10,0 M44,52 l-4,-8 M70,52 l4,-8'),  # 9 ses çizgileri
])

KAHVECI_DINOZOR = C([
    r(0, 150, 200, 46, 4),  # 0 tezgâh
    r(140, 90, 50, 60, 6) + r(150, 100, 30, 16, 3) + c(165, 132, 6),  # 1 kahve makinesi
    *_d(-2, 20, 0.72),  # 2–7 dinozor
    p('M114,118 L130,118 L128,140 L116,140 Z') + cizgi('M130,124 c6,0 6,10 0,10'),  # 8 fincan
    p('M118,112 c-4,-8 4,-10 0,-18 M126,112 c-4,-8 4,-10 0,-18'),  # 9 buhar
])

KUS_EVI_YAPAN_DINOZOR = C([
    cizgi('M0,190 L200,190') + r(160, 20, 12, 170, 4),  # 0 zemin, ağaç gövdesi
    e(166, 20, 34, 18),  # 1 yapraklar
    *_d(-2, 60, 0.72),  # 2–7 dinozor
    r(126, 90, 34, 34, 2) + p('M120,92 L143,70 L166,92 Z') + c(143, 108, 6),  # 8 kuş evi
    rr(104, 116, 6, 30, 2, -40) + r(96, 112, 16, 8, 2),  # 9 çekiç
    e(176, 70, 8, 6) + p('M184,70 l6,2 l-6,2 Z'),  # 10 kuş
])

KELEBEK_IZLEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cicek5(170, 170, 0.6) + cicek5(20, 176, 0.5),  # 0 çayır, çiçekler
    *_d(30, 58, 0.72, True),  # 1–6 dinozor
    r(14, 70, 4, 60, 2),  # 7 büyüteç sapı
    c(16, 60, 14),  # 8 büyüteç
    e(40, 30, 8, 5, 30) + e(48, 36, 8, 5, -30) + cizgi('M44,26 L44,42'),  # 9 kelebek
    e(70, 14, 6, 4, 30) + e(76, 18, 6, 4, -30),  # 10 ikinci kelebek
])

# ================= Çiçekler =================

LOBELYA = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    p('M60,130 L140,130 L130,184 L70,184 Z'),  # 1 saksı
    r(54, 122, 92, 12, 4),  # 2 saksı ağzı
    p('M40,126 C30,90 70,60 100,60 C130,60 170,90 160,126 Z'),  # 3 yaprak kümesi
    ayna(''.join(e(x, y, 7, 5) + e(x + 6, y + 6, 5, 4) for x, y in ((56, 104), (70, 84), (84, 100)))) + e(100, 78, 7, 5) + e(106, 84, 5, 4),  # 4 küçük iki dudaklı çiçekler
    ayna(p('M56,126 C40,140 34,160 40,176') + e(40, 176, 6, 4) + e(46, 150, 6, 4)),  # 5 sarkan dallar
    ayna(nokta(58, 104, 2) + nokta(72, 84, 2) + nokta(86, 100, 2)) + nokta(102, 78, 2),  # 6 çiçek gözleri
])

BANKSIYA = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    cizgi('M100,184 L100,120 M100,150 L60,120 M100,150 L140,120'),  # 1 dallar
    ''.join(p(f'M{x},{y} l20,-6 l-6,4 l8,2 l-8,2 l6,4 Z') for x, y in ((40, 130), (130, 130), (60, 160), (110, 160))),  # 2 tırtıklı yapraklar
    r(78, 30, 44, 92, 22),  # 3 silindir çiçek başağı
    ''.join(cizgi(f'M80,{y} L120,{y}') for y in range(44, 116, 12)),  # 4 halkalar
    ''.join(cizgi(f'M{x},{y} l-6,-4') + cizgi(f'M{x + 40},{y} l6,-4') for x, y in ((80, 50), (80, 74), (80, 98))),  # 5 dışa çıkan iplikler
])

KANGURU_PENCESI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    p('M90,184 C80,150 60,120 50,100 C70,120 84,150 96,184 Z') + p('M110,184 C120,150 140,120 150,100 C130,120 116,150 104,184 Z'),  # 1 kılıç yapraklar
    cizgi('M100,184 L100,60 M100,100 L60,60 M100,90 L140,50'),  # 2 tüylü saplar
    ''.join(p(f'M{x},{y} C{x - 4},{y - 20} {x + 8},{y - 26} {x + 10},{y - 8} L{x + 16},{y - 14} L{x + 12},{y - 2} Z') for x, y in ((56, 60), (96, 56), (136, 50))),  # 3 pençe biçimli çiçekler
    ''.join(p(f'M{x},{y} C{x - 2},{y - 14} {x + 6},{y - 20} {x + 8},{y - 6} Z') for x, y in ((74, 78), (118, 70))),  # 4 tomurcuklar
    ''.join(cizgi(f'M{x + 10},{y - 8} l8,-10 M{x + 10},{y - 8} l10,-4') for x, y in ((56, 60), (96, 56), (136, 50))),  # 5 pençe parmakları
])

KALP_CICEGI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    cizgi('M20,184 C40,120 100,50 180,60'),  # 1 kavisli sap
    ''.join(p(f'M{x},{y} C{x - 18},{y - 18} {x - 4},{y - 30} {x},{y - 18} C{x + 4},{y - 30} {x + 18},{y - 18} {x},{y} Z') for x, y in ((70, 140), (100, 116), (130, 100), (160, 96))),  # 2 kalp çiçekleri
    ''.join(cizgi(f'M{x},{y - 30} L{x},{y - 40}') for x, y in ((70, 150), (100, 126), (130, 110), (160, 106))),  # 3 çiçek sapları
    ''.join(e(x, y + 4, 3, 6) for x, y in ((70, 140), (100, 116), (130, 100), (160, 96))),  # 4 damla uçlar
    p('M30,184 C20,150 40,130 60,150 C70,160 60,180 50,184 Z') + p('M150,184 C150,160 180,150 190,170 C192,178 180,184 170,184 Z'),  # 5 yapraklar
])

HASEKIKUPESI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    cizgi('M100,184 L100,90 M100,120 L60,70 M100,110 L150,60'),  # 1 saplar
    p('M70,184 C60,160 80,150 90,170 Z') + p('M130,184 C140,160 120,150 110,170 Z') + e(80, 150, 14, 8, 30),  # 2 yapraklar
    ''.join(p(f'M{x},{y} L{x - 14},{y + 20} L{x},{y + 14} L{x + 14},{y + 20} Z') for x, y in ((60, 70), (100, 90), (150, 60))),  # 3 yıldız taç yapraklar
    ''.join(p(f'M{x - 6},{y + 14} L{x - 4},{y + 34} L{x + 4},{y + 34} L{x + 6},{y + 14} Z') for x, y in ((60, 70), (100, 90), (150, 60))),  # 4 boru taç
    ''.join(cizgi(f'M{x - 10},{y + 6} C{x - 20},{y - 10} {x - 10},{y - 20} {x - 4},{y - 10} M{x + 10},{y + 6} C{x + 20},{y - 10} {x + 10},{y - 20} {x + 4},{y - 10}') for x, y in ((60, 70), (100, 90), (150, 60))),  # 5 kıvrık mahmuzlar
])

LIMONYUM = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    p('M70,184 L80,140 L120,140 L130,184 Z'),  # 1 vazo
    cizgi('M100,140 L100,70 M100,110 L60,60 M100,100 L140,56 M100,120 L40,90 M100,120 L160,86'),  # 2 dallanan saplar
    ''.join(c(x, y, 9) for x, y in ((100, 60), (90, 70), (110, 70), (60, 52), (52, 62), (140, 48), (148, 58), (40, 84), (160, 80))),  # 3 kâğıt gibi çiçek kümeleri
    ''.join(nokta(x, y, 2) for x, y in ((100, 60), (60, 52), (140, 48), (40, 84), (160, 80))),  # 4 küçük beyaz göbekler
    e(80, 166, 6, 10) + e(120, 166, 6, 10),  # 5 vazo süsü
])

MESALE_CICEGI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    ayna(p('M90,184 C70,150 40,140 26,120 C50,130 76,150 96,184 Z')),  # 1 ince uzun yapraklar
    ayna(cizgi('M70,184 L64,90')) + cizgi('M100,184 L100,70'),  # 2 saplar
    ayna(p('M56,90 C56,60 72,60 72,90 C72,100 56,100 56,90 Z')) + p('M92,70 C92,30 108,30 108,70 C108,82 92,82 92,70 Z'),  # 3 meşale başakları
    ayna(cizgi('M56,80 L72,80 M57,70 L71,70')) + cizgi('M92,60 L108,60 M93,48 L107,48'),  # 4 renk bantları
    ayna(cizgi('M60,98 l-2,6 M68,98 l2,6')) + cizgi('M96,80 l-2,6 M104,80 l2,6'),  # 5 sarkan çiçekçikler
])

FIRCA_CALISI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    cizgi('M100,184 L100,120 M100,140 C80,110 60,90 40,80 M100,130 C120,100 140,80 160,70'),  # 1 dallar
    ''.join(e(x, y, 12, 4, a) for x, y, a in ((80, 150, -20), (124, 146, 20), (70, 120, -40), (134, 112, 40))),  # 2 ince yapraklar
    rr(24, 60, 30, 22, 10, -30) + rr(146, 50, 30, 22, 10, 30),  # 3 fırça çiçekleri
    ''.join(cizgi(f'M{x},{y} l{dx},{dy}') for x, y, dx, dy in ((28, 62, -6, -6), (36, 56, -4, -8), (44, 52, -2, -8), (156, 46, 2, -8), (164, 48, 4, -8), (172, 54, 6, -6))),  # 4 fırça kılları
    r(86, 30, 28, 50, 12),  # 5 tepe fırça çiçeği
    ''.join(cizgi(f'M{x},30 l0,-8') for x in (90, 98, 106, 112)),  # 6 tepe kılları
])

CICEKLI_PANDA = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    ayna(e(76, 176, 16, 10)),  # 1 ayaklar
    e(100, 140, 44, 40),  # 2 gövde
    ayna(e(64, 132, 12, 22, 20)),  # 3 kollar
    ayna(c(70, 46, 14)),  # 4 kulaklar
    c(100, 74, 34),  # 5 baş
    ayna(e(86, 72, 9, 12, 20) + nokta(86, 72, 3)) + e(100, 88, 6, 4),  # 6 göz lekeleri, burun
    ayna(cicek5(74, 44, 0.45)) + cicek5(100, 36, 0.5) + cicek5(100, 140, 0.6),  # 7 çiçek taç, göğüsteki çiçek
])

CICEKLI_DEVE = C([
    cizgi('M0,188 L200,188') + cicek5(20, 176, 0.5) + cicek5(180, 178, 0.45),  # 0 zemin, çiçekler
    r(70, 140, 10, 46, 3) + r(86, 142, 10, 44, 3) + r(130, 142, 10, 44, 3) + r(146, 140, 10, 46, 3),  # 1 bacaklar
    p('M60,140 C56,118 80,110 100,112 C104,90 116,90 120,110 C126,90 140,90 144,112 C162,114 170,126 166,142 C160,156 64,156 60,140 Z'),  # 2 iki hörgüçlü gövde
    p('M64,128 C50,110 40,90 44,70 L60,72 C58,90 66,106 76,118 Z'),  # 3 boyun
    e(40, 62, 18, 12) + e(34, 50, 4, 6),  # 4 baş, kulak
    nokta(36, 60, 2.5) + cizgi('M24,68 q4,3 8,0'),  # 5 yüz
    cicek5(110, 96, 0.4) + cicek5(132, 96, 0.4) + cicek5(48, 46, 0.35),  # 6 hörgüç ve baştaki çiçekler
    p('M90,120 C110,128 140,128 156,120 L154,132 C140,140 110,140 92,132 Z'),  # 7 çiçekli örtü
])


for _ad, _adim in ((JONK, [[1], [2], [3, 4], [5], [6], [0]]),
                   (ATLI_TRAMVAY, [[1], [2, 3], [5], [6], [4, 7], [0]]),
                   (UVEZ, [[1], [3], [4], [5], [2], [6, 0]]),
                   (BANKSIYA, [[3], [4], [5], [1], [2], [0]]),
                   (YOYO_OYNAYAN_DINOZOR, [[4], [5], [6], [3, 1, 2], [7, 8], [0, 9]])):
    _ad['adimlar'] = _adim


YENI = {
    'binturong': BINTURONG, 'galago': GALAGO, 'numbat': NUMBAT, 'saiga': SAIGA,
    'mavi-ayakli-sumsuk': SUMSUK, 'pika': PIKA, 'fossa': FOSSA, 'tazmanya-canavari': TAZMANYA,
    'gerenuk': GERENUK, 'kizilgerdan': KIZILGERDAN,
    'kardan-gergedan': KARDAN_GERGEDAN, 'kardan-kopekbaligi': KARDAN_KOPEKBALIGI, 'kardan-kaplan': KARDAN_KAPLAN,
    'kardan-papagan': KARDAN_PAPAGAN, 'kizakli-kaplumbaga': KIZAKLI_KAPLUMBAGA, 'kayakci-kanguru': KAYAKCI_KANGURU,
    'patenci-ordek': PATENCI_ORDEK, 'karli-karavan': KARLI_KARAVAN, 'karli-kuyu': KARLI_KUYU, 'karli-sera': KARLI_SERA,
    'vidanjor': VIDANJOR, 'bataklik-teknesi': BATAKLIK_TEKNESI, 'pamuk-toplama-makinesi': PAMUK_MAKINESI,
    'rayli-bisiklet': RAYLI_BISIKLET, 'jonk': JONK, 'kar-kureme-treni': KAR_KUREME_TRENI, 'yelkenkanat': YELKENKANAT,
    'atli-tramvay': ATLI_TRAMVAY, 'hava-taksisi': HAVA_TAKSISI, 'cop-toplama-teknesi': COP_TOPLAMA_TEKNESI,
    'romanesko': ROMANESKO, 'acur': ACUR, 'murver': MURVER, 'uvez': UVEZ, 'sapodilla': SAPODILLA,
    'golevez': GOLEVEZ, 'manyok': MANYOK, 'makadamya': MAKADAMYA, 'kahve-meyvesi': KAHVE_MEYVESI, 'bergamot': BERGAMOT,
    'gokkusagi-cizen-dinozor': GOKKUSAGI_CIZEN_DINOZOR, 'su-kayakcisi-dinozor': SU_KAYAKCISI_DINOZOR,
    'yoyo-oynayan-dinozor': YOYO_OYNAYAN_DINOZOR, 'topac-ceviren-dinozor': TOPAC_CEVIREN_DINOZOR,
    'seksek-oynayan-dinozor': SEKSEK_OYNAYAN_DINOZOR, 'kontrbasci-dinozor': KONTRBASCI_DINOZOR,
    'marakasci-dinozor': MARAKASCI_DINOZOR, 'kahveci-dinozor': KAHVECI_DINOZOR,
    'kus-evi-yapan-dinozor': KUS_EVI_YAPAN_DINOZOR, 'kelebek-izleyen-dinozor': KELEBEK_IZLEYEN_DINOZOR,
    'lobelya': LOBELYA, 'banksiya': BANKSIYA, 'kanguru-pencesi': KANGURU_PENCESI, 'kalp-cicegi': KALP_CICEGI,
    'hasekikupesi': HASEKIKUPESI, 'limonyum': LIMONYUM, 'mesale-cicegi': MESALE_CICEGI, 'firca-calisi': FIRCA_CALISI,
    'cicekli-panda': CICEKLI_PANDA, 'cicekli-deve': CICEKLI_DEVE,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
