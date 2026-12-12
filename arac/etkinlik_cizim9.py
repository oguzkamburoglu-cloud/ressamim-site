"""Parti 9 (12 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (kizil-panda, orumcek, deniz-kaplumbagasi, yilbasi-susu, kurklu-sapka,
kis-cucesi, dizel-lokomotif, hercai-menekse, sukulent, cicekli-kalp) x=100'e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim8  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import _dino, ters

# ================= Hayvanlar =================

SINEK_KUSU = C([
    cizgi('M178,196 C178,160 172,140 168,124') + p('M168,124 L140,104 C134,96 140,84 148,86 L178,106 Z'),  # 0 çiçek
    p('M70,120 L30,150 L40,160 L80,132 Z'),  # 1 kuyruk
    e(86, 106, 30, 18, -30),  # 2 gövde
    p('M90,94 C80,52 60,32 40,24 C56,50 66,76 78,98 Z') + p('M96,92 C104,52 120,36 136,30 C124,56 112,78 102,98 Z'),  # 3 kanatlar
    c(110, 84, 16),  # 4 baş
    p('M124,80 L150,92 L122,90 Z') + nokta(112, 80, 3.5),  # 5 gaga, göz
], adimlar=[[2], [4], [1], [3], [5], [0]])

KIZIL_PANDA = C([
    ayna(p('M52,64 L40,20 L84,42 Z') + p('M54,54 L48,32 L72,44 Z')),  # 0 kulaklar
    p('M100,40 C150,40 180,70 176,110 C172,150 140,170 100,170 C60,170 28,150 24,110 C20,70 50,40 100,40 Z'),  # 1 baş
    ayna(p('M98,124 C86,146 58,144 44,126 C50,110 72,106 88,110 Z') + e(72, 76, 12, 8)),  # 2 yanaklar, kaşlar
    ayna(nokta(76, 98, 6)),  # 3 gözler
    e(100, 124, 10, 7, 0, 'currentColor') + cizgi('M100,131 L100,140 M88,146 Q100,152 112,146'),  # 4 burun, ağız
])

DENIZ_KAPLUMBAGASI = C([
    ayna(p('M70,84 C40,62 20,62 8,72 C30,86 50,98 72,104 Z') + e(70, 152, 16, 8, 40)),  # 0 yüzgeçler
    e(100, 44, 16, 20),  # 1 baş
    e(100, 110, 46, 54),  # 2 kabuk
    cokgen([(100, 90), (118, 100), (118, 120), (100, 130), (82, 120), (82, 100)])
    + cizgi('M100,90 L100,58 M118,100 L140,88 M118,120 L140,134 M100,130 L100,162 M82,120 L60,134 M82,100 L60,88'),  # 3 desen
    ayna(nokta(92, 38, 3)) + cizgi('M94,52 Q100,56 106,52'),  # 4 yüz
    ayna(c(150, 30, 6) + c(162, 16, 4)),  # 5 kabarcıklar
], adimlar=[[2], [1], [0], [3], [4], [5]])

LEYLEK = C([
    cizgi('M100,144 L100,188 M112,144 L120,166 L104,172 M90,190 L112,190'),  # 0 bacaklar
    p('M60,112 C70,92 120,88 140,102 C150,122 130,148 100,148 C80,148 64,134 60,112 Z'),  # 1 gövde
    p('M66,110 C90,100 120,106 134,116 C120,132 90,134 56,120 Z') + p('M56,120 L30,128 L40,116 L28,108 L62,112 Z'),  # 2 kanat
    p('M126,104 C132,84 128,62 130,42 L144,42 C142,62 146,84 140,106 Z'),  # 3 boyun
    c(138, 38, 13),  # 4 baş
    p('M148,34 L192,46 L148,44 Z') + nokta(140, 34, 3),  # 5 gaga, göz
], adimlar=[[1], [3, 4], [2], [0], [5]])

PORSUK = C([
    r(56, 140, 16, 32, 5) + r(80, 142, 16, 30, 5) + r(130, 142, 16, 30, 5) + r(152, 140, 16, 32, 5),  # 0 bacaklar
    p('M166,112 L194,100 L186,124 Z'),  # 1 kuyruk
    e(112, 124, 62, 30),  # 2 gövde
    e(62, 98, 7, 9) + p('M66,100 C48,96 24,110 10,130 C30,138 52,140 70,134 Z'),  # 3 kulak, baş
    p('M64,104 C48,104 30,116 18,126 L28,130 C40,120 54,112 66,112 Z'),  # 4 şerit
    nokta(46, 120, 3) + nokta(12, 130, 4),  # 5 göz, burun
], adimlar=[[2], [3], [0], [1], [4, 5]])

KARGA = C([
    r(78, 150, 44, 46, 3) + cizgi('M86,160 L86,190 M114,160 L114,190'),  # 0 direk
    p('M62,120 L20,140 L26,152 L68,136 Z'),  # 1 kuyruk
    e(92, 118, 40, 26, -15),  # 2 gövde
    p('M70,110 C90,98 116,106 124,118 C106,130 84,130 62,124 Z'),  # 3 kanat
    c(128, 88, 20),  # 4 baş
    p('M144,82 L178,92 L144,98 Z') + nokta(132, 82, 4),  # 5 gaga, göz
    cizgi('M92,142 L90,152 M106,142 L108,152'),  # 6 ayaklar
], adimlar=[[2], [4], [1, 3], [5], [0, 6]])

CEYLAN = C([
    r(70, 130, 8, 56, 3) + r(84, 132, 8, 54, 3) + r(130, 132, 8, 54, 3) + r(144, 130, 8, 56, 3),  # 0 bacaklar
    p('M156,110 L170,104 L166,122 Z'),  # 1 kuyruk
    e(110, 118, 50, 24),  # 2 gövde
    p('M68,114 L54,72 L72,64 L88,106 Z'),  # 3 boyun
    cizgi('M56,52 C52,32 60,18 70,8 M64,52 C62,34 70,22 82,16') + e(56, 64, 20, 12, -20),  # 4 boynuzlar, baş
    e(72, 52, 9, 4, -40) + nokta(54, 60, 3) + nokta(38, 70, 2),  # 5 kulak, göz, burun
    cizgi('M66,124 C90,134 130,134 156,124'),  # 6 karın çizgisi
], adimlar=[[2], [3, 4], [0], [1, 5], [6]])

KANARYA = C([
    p('M30,62 C30,22 170,22 170,62 Z') + c(100, 18, 6),  # 0 kafes tepesi
    cizgi('M40,62 L40,176 M64,62 L64,176 M136,62 L136,176 M160,62 L160,176'),  # 1 teller
    r(50, 142, 100, 6, 3),  # 2 tünek
    p('M86,132 L70,170 L84,172 L98,136 Z'),  # 3 kuyruk
    e(104, 114, 24, 30, 15),  # 4 gövde
    c(114, 82, 18),  # 5 baş
    cokgen([(130, 78), (144, 84), (130, 90)]) + nokta(118, 78, 3) + p('M90,108 C100,100 114,108 116,126 C104,130 92,124 90,108 Z'),  # 6 gaga, göz, kanat
    r(24, 176, 152, 16, 4),  # 7 taban
])

ORUMCEK = C([
    cizgi('M100,4 L100,64'),  # 0 ağ ipi
    ayna(cizgi('M84,110 C62,88 42,88 30,104 M82,120 C60,114 38,120 26,136 M84,130 C66,138 50,150 44,168 M90,138 C80,154 74,170 72,186')),  # 1 bacaklar
    c(100, 124, 28),  # 2 gövde
    c(100, 80, 18),  # 3 baş
    ayna(c(92, 78, 6) + nokta(92, 79, 3)) + cizgi('M92,90 Q100,96 108,90'),  # 4 yüz
    ayna(c(88, 122, 5)) + c(100, 138, 6),  # 5 desen
], adimlar=[[2], [3], [1], [0], [4], [5]])

AGACKAKAN = C([
    r(126, 4, 46, 192, 6) + cizgi('M138,30 l0,20 M158,84 l0,24 M142,144 l0,20'),  # 0 ağaç
    e(150, 62, 8, 12, 0, 'currentColor'),  # 1 kovuk
    p('M110,140 L120,180 L106,182 L100,144 Z'),  # 2 kuyruk
    e(106, 116, 20, 32, 10),  # 3 gövde
    c(102, 74, 18),  # 4 baş
    p('M90,60 C94,46 110,46 116,58 Z'),  # 5 tepelik
    p('M118,70 L140,74 L118,80 Z') + nokta(106, 70, 3.5),  # 6 gaga, göz
    p('M94,104 C108,100 116,116 114,140 C102,138 94,124 94,104 Z') + nokta(104, 116, 2) + nokta(106, 128, 2),  # 7 kanat
], adimlar=[[3], [4], [2, 5], [6, 7], [0, 1]])

# ================= Kış =================

YILBASI_SUSU = C([
    cizgi('M100,4 L100,30') + cizgi('M94,10 Q100,0 106,10'),  # 0 ip
    r(86, 30, 28, 18, 3),  # 1 kapak
    c(100, 114, 64),  # 2 top
    cizgi('M38,100 Q100,120 162,100 M38,128 Q100,148 162,128'),  # 3 şeritler
    cokgen(yildiz(100, 80, 12, 5)) + ayna(cokgen(yildiz(66, 84, 8, 3.5)) + c(70, 158, 4)) + c(100, 164, 5),  # 4 yıldızlar, noktalar
])

KIS_UYKUSU = C([
    p('M6,196 C6,80 60,30 110,30 C170,30 194,100 194,196 Z'),  # 0 mağara
    p('M30,196 C30,120 70,82 110,82 C150,82 170,140 170,196 Z'),  # 1 mağara ağzı
    e(104, 168, 52, 24),  # 2 gövde
    c(56, 132, 8) + c(82, 130, 8) + c(70, 152, 22),  # 3 kulaklar, baş
    cizgi('M58,150 q5,4 10,0 M74,150 q5,4 10,0') + e(70, 162, 5, 4, 0, 'currentColor'),  # 4 yüz
    cizgi('M110,104 l10,0 l-10,10 l10,0 M130,84 l14,0 l-14,14 l14,0 M154,60 l18,0 l-18,18 l18,0'),  # 5 Z harfleri
])

KIS_SINCABI = C([
    p('M40,196 L52,180 L52,4 L148,4 L148,180 L160,196 Z') + cizgi('M60,30 l0,24 M140,40 l0,30 M64,176 l0,-16 M138,180 l0,-20'),  # 0 ağaç
    e(100, 112, 44, 54),  # 1 kovuk
    p('M120,150 C152,140 152,90 128,70 C140,96 130,120 114,130 Z'),  # 2 kuyruk
    e(96, 132, 22, 26),  # 3 gövde
    ucgen(82, 82, 5, 10) + ucgen(102, 80, 5, 10) + c(92, 98, 18),  # 4 kulaklar, baş
    nokta(86, 96, 3) + nokta(100, 96, 3) + nokta(93, 104, 2),  # 5 yüz
    e(94, 140, 8, 10) + p('M84,134 C86,126 102,126 104,134 Z'),  # 6 palamut
    p('M52,16 C52,4 148,4 148,16 C120,26 80,26 52,16 Z') + e(100, 164, 44, 8),  # 7 kar
], adimlar=[[0, 1], [3], [4], [2], [5, 6], [7]])

KAYAK_TELEFERIGI = C([
    p('M4,196 L60,150 L100,178 L150,128 L196,176 L196,196 Z'),  # 0 dağlar
    cizgi('M4,40 L196,20'),  # 1 halat
    r(94, 24, 12, 10, 2) + cizgi('M100,34 L100,90'),  # 2 askı
    r(54, 90, 92, 8, 3) + r(50, 96, 8, 52, 3) + r(50, 140, 100, 10, 3),  # 3 koltuk
    c(84, 110, 12) + c(120, 110, 12) + p('M72,108 C72,90 96,90 96,108 Z') + p('M108,108 C108,90 132,90 132,108 Z')
    + r(72, 120, 24, 22, 6) + r(108, 120, 24, 22, 6),  # 4 çocuklar
    rr(56, 158, 60, 6, 3, 15) + rr(96, 158, 60, 6, 3, 15),  # 5 kayaklar
])


def _cam(x, y, s):
    return (r(x - 5 * s, y, 10 * s, 14 * s) + cokgen([(x - 36 * s, y), (x + 36 * s, y), (x, y - 40 * s)])
            + cokgen([(x - 28 * s, y - 26 * s), (x + 28 * s, y - 26 * s), (x, y - 62 * s)])
            + cokgen([(x - 20 * s, y - 50 * s), (x + 20 * s, y - 50 * s), (x, y - 82 * s)]))


KARLI_ORMAN = C([
    c(162, 36, 18) + cokgen(yildiz(40, 30, 8, 3)),  # 0 ay, yıldız
    _cam(48, 152, 1) + _cam(162, 160, 0.9) + _cam(106, 172, 1.2),  # 1 çamlar
    p('M4,172 C60,162 140,162 196,172 L196,196 L4,196 Z'),  # 2 kar zemin
    ''.join(c(x, y, 3) for x, y in [(20, 60), (80, 40), (120, 20), (190, 80), (130, 60), (16, 110), (186, 120)]),  # 3 kar taneleri
])

CAY_BARDAGI = C([
    e(100, 172, 72, 14),  # 0 tabak
    p('M70,60 L130,60 C124,90 118,100 120,112 C124,132 130,150 124,166 L76,166 C70,150 76,132 80,112 C82,100 76,90 70,60 Z'),  # 1 bardak
    cizgi('M73,74 L127,74'),  # 2 çay
    rr(112, 40, 6, 80, 3, 18),  # 3 kaşık
    cizgi('M86,50 q-8,-10 0,-20 q8,-10 0,-20 M104,50 q-8,-10 0,-20'),  # 4 buhar
    r(150, 140, 20, 20, 2) + r(162, 122, 20, 20, 2),  # 5 şeker
])

KURKLU_SAPKA = C([
    ayna(p('M40,92 L40,150 C40,162 64,162 64,150 L64,92 Z')),  # 0 kulaklıklar
    p('M44,92 C44,30 156,30 156,92 Z'),  # 1 tepe
    r(36, 80, 128, 30, 14),  # 2 ön kürk
    ayna(cizgi('M52,160 L52,178') + c(52, 184, 5)),  # 3 ipler
    cizgi('M100,46 L100,72 M88,52 L112,66 M88,66 L112,52'),  # 4 kar tanesi
    ayna(cizgi('M50,90 l4,6 M70,88 l4,6 M48,120 l4,6 M50,140 l4,6')) + cizgi('M100,88 l0,8'),  # 5 kürk dokusu
])

KARDAN_PENGUEN = C([
    c(100, 150, 44),  # 0 alt top
    c(100, 82, 32),  # 1 üst top
    ayna(e(56, 128, 10, 26, 30)),  # 2 kanatlar
    p('M100,112 C80,112 70,136 72,160 C76,180 124,180 128,160 C130,136 120,112 100,112 Z'),  # 3 karın
    ayna(nokta(90, 78, 4)) + cokgen([(92, 88), (108, 88), (100, 100)]),  # 4 yüz
    p('M70,64 C70,34 130,34 130,64 Z') + c(100, 34, 8) + r(66, 60, 68, 10, 5),  # 5 bere
    r(4, 186, 192, 10, 4),  # 6 kar
], adimlar=[[0], [1], [2], [3], [4], [5, 6]])

KARDAN_TAVSAN = C([
    e(100, 150, 50, 40),  # 0 gövde
    e(80, 54, 10, 30, -10) + e(118, 54, 10, 30, 10),  # 1 kulaklar
    c(100, 96, 30),  # 2 baş
    nokta(90, 92, 3) + nokta(110, 92, 3) + cokgen([(96, 102), (104, 102), (100, 110)]) + cizgi('M80,104 L66,100 M80,108 L66,112 M120,104 L134,100 M120,108 L134,112'),  # 3 yüz
    cizgi('M54,140 L24,120 M32,126 L26,112 M146,140 L176,120 M168,126 L174,112'),  # 4 dal kollar
    nokta(100, 142, 4) + nokta(100, 162, 4),  # 5 düğmeler
    r(74, 120, 52, 10, 5) + r(110, 126, 10, 24, 3),  # 6 atkı
], adimlar=[[0], [2], [1], [3], [4, 5], [6]])

KIS_CUCESI = C([
    ayna(e(80, 186, 18, 8)),  # 0 botlar
    p('M60,182 C60,130 80,112 100,112 C120,112 140,130 140,182 Z'),  # 1 gövde
    p('M70,110 C70,150 90,170 100,172 C110,170 130,150 130,110 Z'),  # 2 sakal
    c(100, 110, 12),  # 3 burun
    p('M60,104 L100,10 L140,104 Z') + r(56, 98, 88, 12, 6),  # 4 şapka
    ayna(c(64, 152, 10)),  # 5 eldivenler
    c(100, 60, 4) + ayna(c(86, 84, 3)),  # 6 şapka deseni
])

# ================= Taşıtlar =================

ROMORKOR = C([
    deniz(170, 6),  # 0 deniz
    p('M10,130 L190,130 L170,172 L30,172 Z'),  # 1 gövde
    r(60, 90, 70, 40, 4) + c(78, 108, 8) + c(112, 108, 8),  # 2 kabin
    r(140, 62, 20, 68, 3) + r(136, 58, 28, 10, 3),  # 3 baca
    ''.join(c(x, 148, 8) for x in (40, 70, 100, 130, 160)),  # 4 lastikler
    c(150, 44, 9) + c(162, 28, 11) + c(178, 14, 8),  # 5 duman
])

CARKLI_VAPUR = C([
    deniz(174, 6),  # 0 deniz
    c(150, 140, 30) + daire_etrafi(150, 140, 0, 8, lambda a: cizgi('M0,0 L0,-30')),  # 1 çark
    p('M6,140 L194,140 L180,174 L20,174 Z'),  # 2 gövde
    r(26, 100, 100, 40, 4) + ''.join(c(x, 120, 7) for x in (46, 76, 106)),  # 3 kat
    r(52, 50, 14, 50) + r(84, 50, 14, 50) + r(48, 44, 22, 8, 2) + r(80, 44, 22, 8, 2),  # 4 bacalar
    cizgi('M140,140 L140,96') + p('M140,96 L162,102 L140,108 Z'),  # 5 bayrak
])

ATV = C([
    p('M30,140 L66,110 L134,110 L170,140 Z'),  # 0 gövde
    p('M16,142 C16,108 84,108 84,142 Z') + p('M116,142 C116,108 184,108 184,142 Z'),  # 1 çamurluklar
    c(50, 160, 26) + c(150, 160, 26) + c(50, 160, 10) + c(150, 160, 10),  # 2 tekerler
    r(84, 96, 46, 14, 6),  # 3 koltuk
    cizgi('M72,110 L62,78 M50,78 L76,78'),  # 4 gidon
    e(22, 124, 7, 6) + r(136, 98, 46, 8, 2),  # 5 far, raf
])

KLASIK_ARABA = C([
    p('M14,142 L14,118 L60,110 L72,74 L138,74 L150,110 L186,116 L186,142 Z'),  # 0 gövde
    p('M18,150 C18,116 82,116 82,150 Z') + p('M118,150 C118,116 182,116 182,150 Z'),  # 1 çamurluklar
    c(50, 152, 22) + c(150, 152, 22) + c(50, 152, 8) + c(150, 152, 8),  # 2 tekerler
    r(80, 82, 26, 26, 3) + r(112, 82, 26, 26, 3),  # 3 camlar
    e(186, 124, 6, 8) + c(18, 124, 5),  # 4 farlar
    r(76, 142, 48, 6, 3),  # 5 basamak
], adimlar=[[0], [1], [2], [3], [4, 5]])

ITFAIYE_BOTU = C([
    deniz(172, 6),  # 0 deniz
    p('M10,136 L190,136 L172,172 L28,172 Z'),  # 1 gövde
    r(40, 96, 60, 40, 4) + r(52, 106, 16, 14, 2) + r(76, 106, 16, 14, 2),  # 2 kabin
    r(130, 116, 14, 20, 3) + rr(132, 100, 34, 10, 4, -35),  # 3 su topu
    p('M162,92 C152,52 114,24 74,26 C112,36 140,64 150,98 Z'),  # 4 su
    c(118, 152, 9) + c(118, 152, 4),  # 5 can simidi
])

SEPETLI_MOTOR = C([
    e(160, 132, 34, 22),  # 0 sepet
    c(40, 160, 20) + c(118, 160, 20) + c(40, 160, 7) + c(118, 160, 7) + c(172, 164, 14),  # 1 tekerler
    p('M28,142 L58,112 L108,112 L130,142 Z'),  # 2 motor
    r(70, 100, 40, 12, 6),  # 3 koltuk
    cizgi('M60,112 L50,80 M42,80 L62,80') + c(36, 116, 7),  # 4 gidon, far
    cizgi('M136,122 L184,122'),  # 5 sepet kenarı
], adimlar=[[2], [1], [0], [3], [4, 5]])

BEBEK_ARABASI = C([
    cizgi('M60,170 L82,144 M140,170 L118,144'),  # 0 şasi
    c(60, 170, 18) + c(140, 170, 18) + c(60, 170, 6) + c(140, 170, 6),  # 1 tekerler
    p('M40,82 L160,82 C160,130 140,148 100,148 C60,148 40,130 40,82 Z'),  # 2 sepet
    p('M40,82 C40,32 100,24 110,82 Z'),  # 3 tente
    cizgi('M160,92 L186,62 L196,64'),  # 4 tutma kolu
    cizgi('M56,112 Q100,128 144,112') + c(124, 100, 5) + c(140, 100, 5),  # 5 desen
])

DIZEL_LOKOMOTIF = C([
    cizgi('M4,192 L196,192'),  # 0 ray
    r(40, 40, 120, 140, 14),  # 1 gövde
    ayna(r(52, 58, 40, 40, 6)),  # 2 camlar
    ayna(c(64, 132, 10)) + c(100, 120, 8),  # 3 farlar
    cizgi('M40,108 L160,108'),  # 4 şerit
    r(30, 160, 140, 16, 4),  # 5 tampon
    ayna(c(66, 184, 7)),  # 6 tekerler
], adimlar=[[1], [2], [4, 5], [3], [0, 6]])

KATAMARAN = C([
    deniz(172, 6),  # 0 deniz
    p('M10,150 L90,150 L80,168 L20,168 Z') + p('M110,150 L190,150 L180,168 L120,168 Z'),  # 1 tekneler
    r(20, 138, 160, 12, 3),  # 2 güverte
    r(96, 10, 6, 128),  # 3 direk
    p('M92,24 L92,130 L30,130 Z') + p('M106,30 L106,130 L160,130 Z'),  # 4 yelkenler
    p('M102,10 L122,16 L102,22 Z'),  # 5 bayrak
])

GEZI_TRENI = C([
    p('M10,160 L10,112 L40,112 L40,80 L74,80 L74,160 Z') + r(20, 92, 10, 20),  # 0 lokomotif
    r(86, 112, 48, 48, 4) + r(144, 112, 48, 48, 4) + r(82, 96, 56, 10, 4) + r(140, 96, 56, 10, 4)
    + cizgi('M90,106 L90,112 M130,106 L130,112 M148,106 L148,112 M188,106 L188,112'),  # 1 vagonlar
    cizgi('M74,150 L86,150 M134,150 L144,150'),  # 2 bağlantılar
    ''.join(c(x, 168, 11) + c(x, 168, 4) for x in (28, 60, 104, 172)),  # 3 tekerler
    r(46, 88, 22, 20, 3) + c(110, 132, 8) + c(168, 132, 8),  # 4 cam, yolcular
])

# ================= Meyve ve sebze =================

ZEYTIN = C([
    cizgi('M10,172 C60,142 120,102 190,40'),  # 0 dal
    ''.join(g(x, y, e(0, -16, 5, 18), 1, a) for x, y, a in [(40, 154, -60), (70, 136, 40), (100, 116, -50), (130, 94, 50), (160, 70, -40), (184, 46, 30)]),  # 1 yapraklar
    e(64, 162, 12, 16, 20) + e(116, 136, 12, 16, -10) + e(150, 104, 12, 16, 20) + e(88, 150, 11, 15, -20),  # 2 zeytinler
    cizgi('M60,154 q3,-3 6,0 M112,128 q3,-3 6,0 M146,96 q3,-3 6,0'),  # 3 parlama
])

ACI_BIBER = C([
    p('M58,44 C38,84 48,142 112,182 C82,132 76,92 82,46 Z'),  # 0 biber 1
    p('M56,48 C56,32 84,32 84,48 Z') + cizgi('M70,36 C70,22 80,16 90,14'),  # 1 sap 1
    p('M130,56 C116,96 130,144 184,170 C158,124 150,94 154,58 Z'),  # 2 biber 2
    p('M128,60 C128,44 156,44 156,60 Z') + cizgi('M142,48 C142,34 150,28 160,26'),  # 3 sap 2
    cizgi('M66,70 C62,100 70,130 90,156 M138,80 C136,110 146,136 166,156'),  # 4 parlama
])

NANE = C([
    cizgi('M100,196 L100,40'),  # 0 sap
    ''.join(e(100 - 26 * s, y, 24 * s, 12 * s, -25) + e(100 + 26 * s, y, 24 * s, 12 * s, 25) for y, s in [(160, 1.1), (120, 1.0), (84, 0.85), (54, 0.7)]),  # 1 yapraklar
    ''.join(cizgi(f'M100,{y} L{100 - 44 * s},{y - 16 * s} M100,{y} L{100 + 44 * s},{y - 16 * s}') for y, s in [(160, 1.1), (120, 1.0), (84, 0.85), (54, 0.7)]),  # 2 damarlar
    e(100, 32, 8, 14),  # 3 tepe yaprak
])

REZENE = C([
    cizgi('M80,72 C70,44 60,32 48,20 M100,72 L100,10 M120,72 C130,44 140,32 152,20'
          ' M64,44 l-10,-4 M58,34 l8,-8 M100,40 l-10,-6 M100,26 l10,-6 M138,40 l10,-4 M144,32 l-8,-8'),  # 0 tüyler
    p('M82,112 L74,64 L86,62 L96,112 Z') + p('M94,112 L94,60 L106,60 L106,112 Z') + p('M104,112 L114,62 L126,64 L118,112 Z'),  # 1 saplar
    p('M50,150 C50,112 80,98 100,98 C120,98 150,112 150,150 C150,180 120,190 100,190 C80,190 50,180 50,150 Z'),  # 2 soğan
    cizgi('M80,112 C70,140 76,170 86,186 M120,112 C130,140 124,170 114,186'),  # 3 çizgiler
])

PAZI = C([
    p('M92,196 L60,90 L72,86 L100,190 Z') + p('M96,196 L96,70 L108,70 L106,196 Z') + p('M104,192 L134,88 L146,92 L112,196 Z'),  # 0 saplar
    p('M64,92 C20,80 10,30 40,14 C70,10 90,50 72,92 Z') + p('M100,74 C76,50 80,8 104,6 C130,10 128,50 106,74 Z') + p('M138,92 C122,50 150,12 176,22 C196,46 180,86 140,92 Z'),  # 1 yapraklar
    cizgi('M66,88 L44,24 M102,70 L104,12 M142,88 L170,30 M58,66 l-14,-4 M54,48 l-14,-8 M103,44 l-12,-6 M103,30 l12,-6 M152,62 l14,-2 M160,46 l14,-6'),  # 2 damarlar
])

FRENK_UZUMU = C([
    cizgi('M14,30 C80,18 140,22 190,40'),  # 0 dal
    p('M150,34 C166,10 196,18 192,48 C182,72 160,62 150,34 Z') + cizgi('M150,34 L180,40'),  # 1 yaprak
    cizgi('M60,26 C60,60 62,100 70,152 M118,24 C118,60 122,100 134,162'),  # 2 saplar
    ''.join(c(x, y, 11) for x, y in [(52, 60), (70, 76), (54, 96), (72, 114), (58, 134), (76, 154), (110, 62), (130, 80), (114, 102), (132, 122), (118, 142), (136, 164)]),  # 3 taneler
    ''.join(cizgi(f'M{x - 4},{y - 4} q2,-3 5,-2') for x, y in [(52, 60), (54, 96), (58, 134), (130, 80), (132, 122)]),  # 4 parlama
])

MUSMULA = C([
    cizgi('M100,64 L106,36') + e(130, 40, 24, 10, -20),  # 0 sap, yaprak
    c(100, 124, 58),  # 1 meyve
    cokgen(yildiz(100, 78, 22, 10, 5)) + c(100, 78, 9),  # 2 taç
    ''.join(nokta(x, y, 2) for x, y in [(70, 120), (130, 120), (90, 150), (116, 156), (64, 150), (140, 146)]),  # 3 benekler
])

NOHUT = C([
    e(100, 110, 70, 14),  # 0 kase arka
    ''.join(c(x, y, 12) for x, y in [(60, 102), (84, 98), (108, 100), (132, 98), (150, 104), (72, 82), (96, 80), (120, 82), (108, 64)]),  # 1 nohutlar
    p('M30,110 C30,160 60,184 100,184 C140,184 170,160 170,110 C150,124 50,124 30,110 Z'),  # 2 kase ön
    c(182, 180, 10) + c(160, 190, 8),  # 3 tanesi dökülmüş
    ''.join(cizgi(f'M{x},{y - 12} q3,4 0,8') for x, y in [(60, 102), (96, 80), (132, 98), (108, 64), (182, 180)]),  # 4 uçlar
])

KIRAZ_DOMATES = C([
    cizgi('M16,30 C80,42 120,30 184,40'),  # 0 dal
    cizgi('M46,34 L46,74 M82,38 L86,104 M118,34 L114,70 M152,38 L156,110 M66,38 L66,140'),  # 1 saplar
    c(46, 92, 18) + c(86, 122, 18) + c(114, 88, 18) + c(156, 128, 18) + c(66, 158, 18),  # 2 domatesler
    ''.join(cokgen(yildiz(x, y - 16, 10, 4, 5)) for x, y in [(46, 92), (86, 122), (114, 88), (156, 128), (66, 158)]),  # 3 çanaklar
    ''.join(cizgi(f'M{x - 10},{y} q2,-8 8,-10') for x, y in [(46, 92), (86, 122), (114, 88), (156, 128), (66, 158)]),  # 4 parlama
])

LIMONATA = C([
    p('M30,60 L114,60 L126,172 C126,184 18,184 18,172 Z') + cizgi('M118,80 C150,80 150,140 124,142'),  # 0 sürahi
    cizgi('M26,86 L118,86'),  # 1 su seviyesi
    c(56, 128, 16) + cizgi('M56,112 L56,144 M40,128 L72,128 M45,117 L67,139 M45,139 L67,117') + c(92, 110, 12),  # 2 limon dilimleri
    r(138, 110, 46, 72, 6),  # 3 bardak
    rr(156, 66, 6, 64, 3, 15),  # 4 pipet
    c(184, 110, 12) + cizgi('M184,98 L184,122 M172,110 L196,110'),  # 5 dilim
    r(148, 130, 12, 12, 2) + r(164, 146, 12, 12, 2),  # 6 buz
], adimlar=[[0], [1, 2], [3], [4, 5], [6]])

# ================= Dinozorlar =================


def _d(x, y, s=1.0, aynali=False, ek_once=(), ek_sonra=()):
    """Dinozor parçalarını (önce/sonra kendi koordinatında ek parçalarla) yerleştirir."""
    parcalar = [g(x, y, q, s) for q in list(ek_once) + _dino() + list(ek_sonra)]
    return [ters(q) for q in parcalar] if aynali else parcalar


KEMANCI_DINOZOR = C([
    *_d(14, 26, 0.86, True, ek_sonra=[
        rr(152, 58, 34, 6, 2, -30) + e(150, 88, 13, 10, -30) + e(132, 100, 17, 13, -30),  # 6 keman
        cizgi('M112,64 L178,126'),  # 7 yay
    ]),
    r(4, 186, 192, 8, 3),  # 8 sahne
    cizgi('M28,40 l0,-14 l10,4 M28,40 a4,3 0 1 1 -1,0 M50,20 l0,-14 l10,4 M50,20 a4,3 0 1 1 -1,0'),  # 9 notalar
], adimlar=[[3], [4], [0, 1], [2], [5, 6, 7], [8, 9]])

OGRETMEN_DINOZOR = C([
    r(6, 26, 58, 56, 4) + cokgen([(16, 70), (28, 44), (40, 70)]) + c(52, 56, 9) + r(10, 82, 50, 6, 2),  # 0 tahta
    *_d(10, 18, 0.78, True),  # 1–6 dinozor
    cizgi('M96,118 L50,74'),  # 7 çubuk
    r(14, 160, 40, 30, 3) + r(10, 152, 48, 10, 3),  # 8 masa
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [0, 8]])

FIRINCI_DINOZOR = C([
    r(136, 40, 60, 150, 8) + p('M146,100 C146,70 186,70 186,100 Z') + r(146, 100, 40, 40, 2),  # 0 fırın
    *_d(4, 40, 0.78, ek_sonra=[p('M110,44 C104,20 124,10 132,22 C140,8 160,16 156,40 Z') + r(112, 38, 44, 10, 3)]),  # 1–7 dinozor, şapka
    ''.join(e(x, 32, 14, 8) + cizgi(f'M{x - 8},30 l4,-5 M{x},30 l4,-5 M{x + 8},30 l4,-5') for x in (152, 180)),  # 8 ekmekler
], adimlar=[[4], [5, 7], [1, 2], [3], [6], [0, 8]])

BASKETBOLCU_DINOZOR = C([
    r(150, 14, 44, 32, 3) + r(164, 24, 16, 14) + cizgi('M172,46 L172,190'),  # 0 pano, direk
    e(160, 52, 20, 5) + cizgi('M142,52 L148,76 L172,76 L178,52 M154,52 L158,76 M166,52 L162,76'),  # 1 çember, file
    *_d(0, 34, 0.82),  # 2–7 dinozor
    c(118, 32, 14) + cizgi('M104,32 L132,32 M118,18 Q110,32 118,46'),  # 8 top
], adimlar=[[5], [6], [2, 3], [4], [7, 8], [0, 1]])

INSAATCI_DINOZOR = C([
    ''.join(r(6 + 26 * i + (13 if j % 2 else 0), 190 - 16 * (j + 1), 26, 16) for j in range(5) for i in range(2)),  # 0 tuğla duvar
    *_d(20, 34, 0.8, True, ek_sonra=[p('M110,54 C110,30 150,30 152,54 Z') + r(104, 50, 54, 7, 3)]),  # 1–7 dinozor, baret
    r(150, 176, 40, 14, 2) + cizgi('M150,176 L156,170 L196,170 L190,176'),  # 8 tuğla yığını
], adimlar=[[4], [5, 7], [1, 2], [3], [6], [0, 8]])

CICEKCI_DINOZOR = C([
    *_d(-2, 10, 0.86),  # 0–5 dinozor
    p('M140,150 L186,150 L180,192 L146,192 Z') + cizgi('M150,150 L148,110 M164,150 L166,100 M176,150 L182,114'),  # 6 kova, saplar
    cicek5(148, 104, 0.8) + cicek5(166, 94, 0.8) + cicek5(184, 108, 0.7),  # 7 çiçekler
    cizgi('M112,124 L130,104') + cicek5(132, 98, 0.6),  # 8 elindeki çiçek
], adimlar=[[3], [4], [0, 1], [2], [5, 8], [6, 7]])

GOLFCU_DINOZOR = C([
    p('M4,190 C60,180 140,180 196,190 L196,196 L4,196 Z'),  # 0 çim
    *_d(-4, 26, 0.8),  # 1–6 dinozor
    cizgi('M92,128 L120,184') + r(116, 180, 14, 6, 2),  # 7 sopa
    c(140, 182, 5) + e(176, 188, 10, 3) + cizgi('M176,188 L176,120') + p('M176,120 L196,128 L176,136 Z'),  # 8 top, bayrak
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [0, 8]])

PIYANIST_DINOZOR = C([
    r(6, 92, 66, 98, 4) + r(6, 120, 66, 14) + cizgi('M16,120 L16,134 M26,120 L26,134 M36,120 L36,134 M46,120 L46,134 M56,120 L56,134 M66,120 L66,134'),  # 0 piyano
    *_d(2, 30, 0.8, True),  # 1–6 dinozor
    r(110, 170, 60, 10, 3) + cizgi('M116,180 L116,194 M164,180 L164,194'),  # 7 tabure
    cizgi('M30,70 l0,-14 l10,4 M30,70 a4,3 0 1 1 -1,0 M60,50 l0,-14 l10,4 M60,50 a4,3 0 1 1 -1,0'),  # 8 notalar
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [0, 8]])

OKCU_DINOZOR = C([
    cizgi('M150,150 L140,192 M182,150 L192,192') + c(166, 100, 28) + c(166, 100, 18) + c(166, 100, 8),  # 0 hedef
    *_d(-4, 30, 0.78),  # 1–6 dinozor
    cizgi('M98,96 Q122,128 98,160 M98,96 L98,160'),  # 7 yay
    cizgi('M140,100 L166,100 M140,100 l-6,-6 M140,100 l-6,6'),  # 8 ok
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [0, 8]])

ROBOTCU_DINOZOR = C([
    r(24, 112, 40, 52, 4) + r(28, 76, 32, 30, 4) + cizgi('M44,76 L44,64') + c(44, 60, 4)
    + nokta(38, 90, 3) + nokta(50, 90, 3) + r(28, 164, 12, 22, 2) + r(48, 164, 12, 22, 2) + c(44, 136, 8),  # 0 robot
    *_d(0, 34, 0.8, True),  # 1–6 dinozor
    rr(70, 128, 24, 8, 3, 30) + c(96, 150, 6),  # 7 anahtar
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [0]])

# ================= Çiçekler =================

HERCAI_MENEKSE = C([
    cizgi('M100,140 L100,196') + ayna(e(66, 172, 26, 10, -20)),  # 0 sap, yapraklar
    ayna(c(76, 58, 30)),  # 1 üst yapraklar
    ayna(c(56, 102, 28)),  # 2 yan yapraklar
    c(100, 122, 34),  # 3 alt yaprak
    ayna(cizgi('M100,104 L80,84 M100,104 L70,100 M100,104 L84,120')) + c(100, 104, 8),  # 4 yüz deseni
])

ZAKKUM = C([
    cizgi('M100,196 L100,90 M100,140 L60,90 M100,130 L144,84'),  # 0 dallar
    ''.join(g(x, y, e(0, -20, 6, 22), 1, a) for x, y, a in [(100, 170, -40), (100, 170, 40), (80, 114, -60), (122, 108, 60), (100, 120, 0)]),  # 1 yapraklar
    ''.join(cicek5(x, y, 0.9) for x, y in [(50, 70), (74, 80), (60, 50), (100, 64), (124, 52), (150, 66), (138, 86)]),  # 2 çiçekler
])

HIBISKUS = C([
    e(36, 160, 30, 14, -30) + e(168, 168, 28, 12, 30),  # 0 yapraklar
    daire_etrafi(100, 104, 0, 5, lambda a: p('M0,0 C-42,-20 -40,-72 0,-80 C40,-72 42,-20 0,0 Z')),  # 1 taç
    daire_etrafi(100, 104, 0, 5, lambda a: cizgi('M0,0 L0,-44')),  # 2 çizgiler
    cizgi('M100,104 L150,60') + c(150, 60, 6) + c(142, 52, 4) + c(158, 66, 4),  # 3 başçık
])

FRANGIPANI = C([
    e(60, 160, 34, 14, 30) + e(150, 40, 30, 12, -30),  # 0 yapraklar
    daire_etrafi(80, 92, 0, 5, lambda a: e(10, -30, 18, 32, 18)),  # 1 büyük çiçek
    c(80, 92, 10),  # 2 orta
    daire_etrafi(150, 140, 0, 5, lambda a: e(6, -20, 12, 20, 18)) + c(150, 140, 6),  # 3 küçük çiçek
])

DEVEDIKENI = C([
    cizgi('M100,196 L100,104') + ayna(p('M100,170 L70,162 L80,152 L60,142 L76,136 L56,122 L100,150 Z')),  # 0 sap, yapraklar
    e(100, 100, 24, 22),  # 1 baş
    cizgi('M80,92 L118,118 M84,110 L116,86 M92,122 L120,100 M80,104 L104,80'),  # 2 doku
    p('M78,88 L70,40 L84,60 L90,28 L100,56 L110,28 L116,60 L130,40 L122,88 Z'),  # 3 püskül
])

FILIZ = C([
    ''.join(p(f'M{x - 26},140 L{x + 26},140 L{x + 20},190 L{x - 20},190 Z') + r(x - 30, 130, 60, 12, 4) for x in (38, 100, 162)),  # 0 saksılar
    e(38, 126, 7, 5) + cizgi('M100,130 L100,104') + e(90, 100, 10, 5, -20) + e(110, 100, 10, 5, 20),  # 1 tohum, filiz
    cizgi('M162,130 L162,70') + e(150, 104, 12, 6, -20) + e(174, 98, 12, 6, 20) + cicek5(162, 60, 1),  # 2 çiçek
    c(30, 30, 14) + daire_etrafi(30, 30, 0, 8, lambda a: cizgi('M0,-18 L0,-24')),  # 3 güneş
])

SUKULENT = C([
    p('M50,140 L150,140 L136,196 L64,196 Z') + r(44, 130, 112, 14, 4),  # 0 saksı
    ''.join(g(100, 128, p('M0,0 C-16,-20 -12,-52 0,-66 C12,-52 16,-20 0,0 Z'), 1, a) for a in (-80, -50, -20, 20, 50, 80)),  # 1 dış yapraklar
    ''.join(g(100, 128, p('M0,0 C-16,-20 -12,-52 0,-66 C12,-52 16,-20 0,0 Z'), 0.65, a) for a in (-40, 0, 40)),  # 2 iç yapraklar
    c(100, 124, 8),  # 3 orta
])

CICEKLI_KUPA = C([
    e(100, 176, 76, 14),  # 0 tabak
    c(158, 122, 20) + c(158, 122, 10),  # 1 kulp
    p('M40,92 L160,92 C160,142 140,170 100,170 C60,170 40,142 40,92 Z'),  # 2 fincan
    cizgi('M76,92 L70,50 M100,92 L110,36 M124,92 L136,58'),  # 3 saplar
    e(100, 92, 60, 10),  # 4 ağız
    cicek5(68, 48, 0.8) + cicek5(110, 34, 0.8) + cicek5(138, 56, 0.8) + cicek5(80, 132, 0.6) + cicek5(120, 132, 0.6),  # 5 çiçekler
])

_KALP = 'M100,180 C40,140 10,100 20,60 C30,24 80,20 100,56 C120,20 170,24 180,60 C190,100 160,140 100,180 Z'
CICEKLI_KALP = C([
    p(_KALP) + g(40, 44, p(_KALP), 0.6),  # 0 kalp halka
    ayna(''.join(e(x, y, 10, 5, a) for x, y, a in [(28, 80, -60), (40, 120, 40), (66, 152, 30)])),  # 1 yapraklar
    ayna(cicek5(42, 50, 0.7) + cicek5(26, 104, 0.7) + cicek5(58, 140, 0.7)) + cicek5(100, 170, 0.7),  # 2 çiçekler
    ayna(p('M100,56 L80,44 L80,68 Z')) + c(100, 56, 6),  # 3 fiyonk
])

CICEK_SAATI = C([
    cizgi('M100,140 L100,196') + ayna(e(76, 172, 20, 8, -20)),  # 0 sap, yapraklar
    daire_etrafi(100, 82, 0, 12, lambda a: e(0, -50, 12, 18)),  # 1 taç yaprakları
    c(100, 82, 40),  # 2 kadran
    daire_etrafi(100, 82, 0, 12, lambda a: c(0, -32, 2.5)),  # 3 noktalar
    cizgi('M100,82 L100,56 M100,82 L120,82') + c(100, 82, 4),  # 4 kollar
])

YENI = {
    'sinek-kusu': SINEK_KUSU, 'kizil-panda': KIZIL_PANDA, 'deniz-kaplumbagasi': DENIZ_KAPLUMBAGASI,
    'leylek': LEYLEK, 'porsuk': PORSUK, 'karga': KARGA, 'ceylan': CEYLAN, 'kanarya': KANARYA,
    'orumcek': ORUMCEK, 'agackakan': AGACKAKAN,
    'yilbasi-susu': YILBASI_SUSU, 'kis-uykusu': KIS_UYKUSU, 'kis-sincabi': KIS_SINCABI,
    'kayak-teleferigi': KAYAK_TELEFERIGI, 'karli-orman': KARLI_ORMAN, 'cay-bardagi': CAY_BARDAGI,
    'kurklu-sapka': KURKLU_SAPKA, 'kardan-penguen': KARDAN_PENGUEN, 'kardan-tavsan': KARDAN_TAVSAN,
    'kis-cucesi': KIS_CUCESI,
    'romorkor': ROMORKOR, 'carkli-vapur': CARKLI_VAPUR, 'atv': ATV, 'klasik-araba': KLASIK_ARABA,
    'itfaiye-botu': ITFAIYE_BOTU, 'sepetli-motor': SEPETLI_MOTOR, 'bebek-arabasi': BEBEK_ARABASI,
    'dizel-lokomotif': DIZEL_LOKOMOTIF, 'katamaran': KATAMARAN, 'gezi-treni': GEZI_TRENI,
    'zeytin': ZEYTIN, 'aci-biber': ACI_BIBER, 'nane': NANE, 'rezene': REZENE, 'pazi': PAZI,
    'frenk-uzumu': FRENK_UZUMU, 'musmula': MUSMULA, 'nohut': NOHUT, 'kiraz-domates': KIRAZ_DOMATES,
    'limonata': LIMONATA,
    'kemanci-dinozor': KEMANCI_DINOZOR, 'ogretmen-dinozor': OGRETMEN_DINOZOR, 'firinci-dinozor': FIRINCI_DINOZOR,
    'basketbolcu-dinozor': BASKETBOLCU_DINOZOR, 'insaatci-dinozor': INSAATCI_DINOZOR,
    'cicekci-dinozor': CICEKCI_DINOZOR, 'golfcu-dinozor': GOLFCU_DINOZOR, 'piyanist-dinozor': PIYANIST_DINOZOR,
    'okcu-dinozor': OKCU_DINOZOR, 'robotcu-dinozor': ROBOTCU_DINOZOR,
    'hercai-menekse': HERCAI_MENEKSE, 'zakkum': ZAKKUM, 'hibiskus': HIBISKUS, 'frangipani': FRANGIPANI,
    'devedikeni': DEVEDIKENI, 'filiz': FILIZ, 'sukulent': SUKULENT, 'cicekli-kupa': CICEKLI_KUPA,
    'cicekli-kalp': CICEKLI_KALP, 'cicek-saati': CICEK_SAATI,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
