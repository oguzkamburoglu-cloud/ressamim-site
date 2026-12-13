"""Parti 10 (13 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (murekkep-baligi, kar-melegi, zencefilli-ev, yilbasi-celengi, kardan-baykus,
uzay-istasyonu, drone, meyve-agaci, cicekli-kus-evi, gul-goncasi) x=100'e göre simetrik çizildi.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr
import etkinlik_cizim9  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import _dino, ters

# ================= Hayvanlar =================

MUREKKEP_BALIGI = C([
    ayna(p('M78,36 L48,64 L74,76 Z')),  # 0 yüzgeçler
    ayna(p('M90,130 C84,160 74,176 62,192 C74,188 88,170 96,134 Z') + p('M80,126 C64,150 46,162 30,178 C48,176 68,162 88,132 Z'))
    + p('M96,132 L96,192 L104,192 L104,132 Z'),  # 1 kollar
    p('M100,10 C130,40 136,90 128,134 L72,134 C64,90 70,40 100,10 Z'),  # 2 gövde
    ayna(c(86,112,9) + nokta(86,113,4)),  # 3 gözler
    ayna(c(88,66,5)) + cizgi('M90,124 Q100,130 110,124'),  # 4 benekler, ağız
])

SU_SAMURU = C([
    p('M72,170 C42,182 20,178 8,166 C30,160 50,156 72,154 Z'),  # 0 kuyruk
    e(82,186,12,7) + e(118,186,12,7),  # 1 ayaklar
    e(100,140,36,46),  # 2 gövde
    c(74,48,8) + c(126,48,8),  # 3 kulaklar
    c(100,70,30),  # 4 baş
    e(100,84,15,10) + e(100,78,6,4,0,'currentColor') + nokta(88,64,4) + nokta(112,64,4)
    + cizgi('M86,86 L66,82 M86,90 L66,94 M114,86 L134,82 M114,90 L134,94'),  # 5 yüz
    e(80,124,8,16,30) + e(120,124,8,16,-30) + p('M88,128 C88,114 112,114 112,128 Z') + cizgi('M96,118 L94,128 M104,118 L106,128'),  # 6 kollar, kabuk
], adimlar=[[4], [3, 5], [2], [6], [0, 1]])

SERCE = C([
    cizgi('M10,166 C70,154 130,160 190,150'),  # 0 dal
    p('M62,122 L22,138 L28,150 L68,134 Z'),  # 1 kuyruk
    e(96,120,40,28,-10),  # 2 gövde
    p('M66,114 C86,98 116,102 128,116 C110,132 86,134 62,126 Z') + cizgi('M80,118 L104,120 M76,124 L100,126'),  # 3 kanat
    c(130,86,22),  # 4 baş
    cokgen([(150,82), (166,88), (150,94)]) + nokta(134,82,4) + p('M112,74 C120,62 140,62 150,72 C140,76 124,78 112,74 Z'),  # 5 gaga, göz, takke
    cizgi('M90,146 L88,160 M104,146 L106,158'),  # 6 ayaklar
], adimlar=[[2], [4], [1], [3], [5], [0, 6]])

MARTI = C([
    deniz(172),  # 0 deniz
    p('M64,104 L40,94 L44,118 Z'),  # 1 kuyruk
    p('M90,98 C70,62 40,52 10,58 C40,72 60,92 80,110 Z') + p('M112,98 C130,58 160,46 190,50 C164,68 140,90 124,110 Z'),  # 2 kanatlar
    e(100,110,40,16),  # 3 gövde
    c(140,98,14),  # 4 baş
    p('M152,98 L178,102 L152,106 Z') + nokta(144,94,3),  # 5 gaga, göz
], adimlar=[[3], [4], [2], [1], [5], [0]])

YABAN_DOMUZU = C([
    r(54,136,14,40,4) + r(76,138,14,38,4) + r(126,138,14,38,4) + r(148,136,14,40,4),  # 0 bacaklar
    cizgi('M168,112 q14,-4 12,8 q-2,8 8,8'),  # 1 kuyruk
    e(108,116,62,36),  # 2 gövde
    p('M70,86 C90,70 130,72 152,86 L142,92 C120,84 96,84 76,94 Z'),  # 3 yele
    p('M72,92 C52,96 28,110 18,130 C24,144 44,146 64,140 C80,134 86,110 72,92 Z'),  # 4 baş
    cokgen([(62,96), (68,74), (82,98)]),  # 5 kulak
    e(20,132,7,9) + nokta(48,112,4) + p('M34,140 C30,130 34,122 40,120 C38,128 38,134 42,140 Z'),  # 6 burun, göz, diş
])

TAPIR = C([
    r(56,136,16,40,5) + r(80,138,16,38,5) + r(126,138,16,38,5) + r(150,136,16,40,5),  # 0 bacaklar
    e(110,112,64,40),  # 1 gövde
    p('M96,76 C120,72 146,80 160,96 C150,122 120,128 96,122 C90,106 90,90 96,76 Z'),  # 2 sırt deseni
    e(66,80,8,12,-20),  # 3 kulak
    e(52,104,28,22),  # 4 baş
    p('M28,98 C14,102 8,116 12,128 C20,126 22,118 30,114 Z'),  # 5 hortum
    nokta(46,98,4),  # 6 göz
], adimlar=[[1], [4], [5], [3, 6], [0], [2]])

JAPON_BALIGI = C([
    p('M40,40 C10,80 14,160 60,186 L140,186 C186,160 190,80 160,40 Z') + e(100,40,60,8),  # 0 kavanoz
    cizgi('M28,64 Q64,56 100,64 T172,64'),  # 1 su
    p('M126,114 C150,90 166,98 160,116 C166,134 150,142 126,120 Z'),  # 2 kuyruk
    e(100,116,30,20),  # 3 gövde
    p('M94,97 C100,84 112,86 114,99 Z') + p('M94,132 L86,148 L106,136 Z'),  # 4 yüzgeçler
    nokta(84,110,4) + cizgi('M72,120 q4,3 8,0'),  # 5 göz, ağız
    c(62,90,5) + c(54,76,4) + e(70,176,14,6) + e(130,178,16,6) + cizgi('M152,178 C142,160 158,150 148,132'),  # 6 kabarcık, taş, yosun
], adimlar=[[3], [2], [4], [5], [0], [1, 6]])

ATES_BOCEGI = C([
    daire_etrafi(64,142,0,8, lambda a: cizgi('M0,-30 L0,-42')),  # 0 ışıltı
    e(64,142,26,22),  # 1 ışıklı kuyruk
    e(104,84,22,40,-40) + e(124,100,22,40,-70),  # 2 kanatlar
    e(96,120,34,20,-35),  # 3 gövde
    c(132,84,16),  # 4 baş
    nokta(138,80,3.5) + cizgi('M138,70 C140,50 150,42 160,38 M128,70 C124,50 130,38 138,30') + c(160,38,3) + c(138,30,3)
    + cizgi('M90,134 L84,152 M104,130 L102,150'),  # 5 göz, antenler, bacaklar
    cokgen(yildiz(172,164,8,3.5)) + cokgen(yildiz(24,40,7,3)) + cokgen(yildiz(176,30,6,2.6)),  # 6 yıldızlar
])

KARIDES = C([
    cizgi('M82,130 l-6,20 M98,134 l-4,20 M114,134 l0,20 M130,130 l4,20'),  # 0 bacaklar
    p('M56,146 L24,126 L34,150 L18,170 L50,160 Z'),  # 1 kuyruk
    p('M54,152 C40,110 60,70 110,64 C150,62 172,90 166,112 C150,104 130,104 120,110 C100,98 80,112 78,142 Z'),  # 2 gövde
    cizgi('M72,124 L90,132 M76,104 L96,116 M90,84 L106,102 M112,72 L118,98 M134,70 L130,98'),  # 3 halkalar
    nokta(150,88,4),  # 4 göz
    cizgi('M164,96 C180,80 190,60 186,30 M160,90 C170,70 172,46 160,24'),  # 5 antenler
])

KARINCAYIYEN = C([
    r(70,130,14,46,4) + r(92,132,14,44,4) + r(130,132,14,44,4) + r(150,130,14,46,4),  # 0 bacaklar
    p('M160,100 C190,80 200,120 186,152 C176,140 168,124 156,116 Z'),  # 1 kuyruk
    e(116,112,50,30),  # 2 gövde
    p('M74,98 C60,98 40,110 10,126 L12,134 C40,128 60,124 78,124 Z'),  # 3 baş, burun
    e(72,94,6,8) + nokta(58,108,3),  # 4 kulak, göz
    p('M76,102 C96,100 118,112 128,130 L118,134 C108,118 92,110 74,112 Z'),  # 5 şerit
])

# ================= Kış =================

KAR_MELEGI = C([
    ayna(p('M100,62 C60,30 20,50 14,92 C30,102 70,98 100,102 Z') + p('M100,140 C80,150 60,180 50,196 L100,196 Z')),  # 0 kar izi
    ayna(rr(42,80,52,14,7,-20)),  # 1 kollar
    ayna(r(76,158,16,30,6)),  # 2 bacaklar
    p('M76,90 C76,80 124,80 124,90 L130,162 L70,162 Z'),  # 3 mont
    c(100,62,20),  # 4 baş
    p('M80,56 C80,30 120,30 120,56 Z') + c(100,32,7),  # 5 bere
    ayna(nokta(92,64,3)) + cizgi('M92,72 Q100,78 108,72'),  # 6 yüz
])

YILBASI_CORABI = C([
    p('M112,30 L112,12 C112,2 132,2 132,12 L126,12 C126,8 118,8 118,12 L118,30 Z'),  # 0 baston şeker
    cizgi('M66,30 C60,14 80,10 80,26'),  # 1 askı
    p('M60,40 L124,40 L124,120 C124,140 140,150 160,150 C186,152 186,190 156,190 L100,190 C70,190 60,170 60,140 Z'),  # 2 çorap
    r(50,26,84,28,10),  # 3 kürk
    p('M142,150 C188,148 190,190 150,190 Z'),  # 4 burun
    cokgen(yildiz(92,82,14,6)) + c(84,120,6) + c(104,140,6) + c(80,160,6),  # 5 desen
])

ZENCEFILLI_EV = C([
    r(40,96,120,94,4),  # 0 duvar
    p('M26,104 L100,30 L174,104 Z'),  # 1 çatı
    ayna(c(56,86,6) + c(78,64,6)) + c(100,44,7),  # 2 çatı şekerleri
    p('M84,190 L84,150 C84,134 116,134 116,150 L116,190 Z'),  # 3 kapı
    ayna(c(64,126,13) + cizgi('M51,126 L77,126 M64,113 L64,139')),  # 4 pencereler
    ayna(c(70,168,5) + c(54,176,5) + c(52,104,4) + c(70,104,4)),  # 5 şeker süsler
])

YILBASI_CELENGI = C([
    c(100,104,72),  # 0 halka
    daire_etrafi(100,104,0,12, lambda a: e(0,-54,11,19)),  # 1 yapraklar
    c(100,104,34),  # 2 iç
    ayna(p('M100,152 L70,136 L72,168 Z') + p('M100,156 L84,196 L96,190 Z')) + c(100,154,8),  # 3 kurdele
    ayna(c(62,76,5) + c(72,68,5) + c(48,118,5) + c(56,128,5)) + c(100,38,6),  # 4 meyveler
])

KAR_LEOPARI = C([
    p('M8,196 C20,160 60,150 100,156 C150,150 186,166 196,196 Z'),  # 0 kaya
    p('M150,138 C190,140 196,100 176,80 C172,92 180,112 168,124 C160,130 150,128 140,128 Z'),  # 1 kuyruk
    e(108,134,50,22),  # 2 gövde
    r(56,138,14,24,6) + r(74,140,14,22,6),  # 3 ön bacaklar
    c(44,82,7) + c(76,80,7),  # 4 kulaklar
    c(60,104,26),  # 5 baş
    nokta(52,100,3.5) + nokta(68,100,3.5) + e(60,112,5,3.5,0,'currentColor') + cizgi('M60,116 Q54,122 50,118 M60,116 Q66,122 70,118'),  # 6 yüz
    ''.join(c(x, y, 5) for x, y in [(96,124), (118,130), (140,126), (108,144), (130,146), (162,112), (178,96)]),  # 7 benekler
])

KARDAN_AYI = C([
    e(100,186,80,12),  # 0 kar zemin
    c(100,140,46),  # 1 gövde
    ayna(c(70,48,12)),  # 2 kulaklar
    c(100,76,34),  # 3 baş
    e(100,90,14,10) + e(100,84,6,4,0,'currentColor') + cizgi('M100,88 L100,96'),  # 4 burun
    ayna(nokta(88,70,4.5)),  # 5 gözler
    p('M70,104 Q100,116 130,104 L132,114 Q100,128 68,114 Z') + p('M114,112 L124,142 L110,142 L106,116 Z'),  # 6 atkı
    c(100,148,4) + c(100,164,4),  # 7 düğmeler
], adimlar=[[0, 1], [3], [2], [4, 5], [6], [7]])

KAR_KAYKAYI = C([
    p('M0,196 L0,150 L200,96 L200,196 Z'),  # 0 yamaç
    rr(40,122,110,12,6,-15),  # 1 kar kaykayı
    rr(70,90,14,40,6,-10) + rr(104,84,14,40,6,10),  # 2 bacaklar
    p('M76,96 C70,70 80,52 100,50 C118,50 128,70 120,94 Z'),  # 3 mont
    rr(40,58,44,12,6,-20) + rr(116,50,44,12,6,20),  # 4 kollar
    c(102,34,18) + p('M84,30 C84,12 120,12 120,30 Z'),  # 5 baş, bere
    r(92,30,22,8,4) + c(28,152,4) + c(18,140,3) + c(36,138,3),  # 6 gözlük, kar
])

YILBASI_YILDIZI = C([
    p('M40,196 L100,110 L160,196 Z'),  # 0 ağaç tepesi
    c(80,172,6) + c(120,162,6) + cizgi('M60,182 Q100,162 140,178'),  # 1 süsler
    daire_etrafi(100,70,0,8, lambda a: cizgi('M0,-50 L0,-62')),  # 2 parıltı
    cokgen(yildiz(100,70,44,18)),  # 3 yıldız
    nokta(90,66,3.5) + nokta(110,66,3.5) + cizgi('M92,78 Q100,84 108,78'),  # 4 yüz
])


def _diken():
    pts = []
    for i in range(25):
        a = math.radians(180 + i * 180 / 24)
        R = 76 if i % 2 == 0 else 62
        pts.append((112 + R * math.cos(a), 168 + R * 0.8 * math.sin(a)))
    return pts


UYUYAN_KIRPI = C([
    e(40,184,32,12,-10) + e(162,186,32,12,10) + e(100,190,44,9),  # 0 yapraklar
    cokgen(_diken()),  # 1 dikenler
    p('M30,168 C30,140 50,128 70,130 C86,132 92,150 86,168 Z'),  # 2 yüz
    nokta(28,160,4) + cizgi('M54,148 q5,4 10,0 M44,162 q6,4 12,0'),  # 3 burun, kapalı göz, ağız
    cizgi('M140,40 l14,0 l-14,14 l14,0 M162,18 l10,0 l-10,10 l10,0'),  # 4 zzz
])

KARDAN_BAYKUS = C([
    e(100,190,74,8),  # 0 kar zemin
    ayna(cokgen([(62,62), (56,30), (86,52)])),  # 1 kulak tüyleri
    e(100,130,52,62),  # 2 gövde
    ayna(p('M52,118 C38,140 42,170 60,186 C62,160 62,140 58,118 Z')),  # 3 kanatlar
    ayna(c(80,96,16) + nokta(80,96,5)),  # 4 gözler
    cokgen([(92,110), (108,110), (100,124)]),  # 5 gaga
    ''.join(cizgi(f'M{x - 8},{y} q8,8 16,0') for x, y in [(84,148), (116,148), (100,162), (84,176), (116,176)]),  # 6 tüyler
])

# ================= Taşıtlar =================

LIMUZIN = C([
    p('M8,148 L8,118 C8,110 14,106 24,106 L48,104 L60,84 L150,84 L164,104 L186,108 C194,110 196,118 196,128 L196,148 Z'),  # 0 gövde
    p('M66,90 L58,104 L94,104 L94,90 Z') + r(100,90,22,14) + r(128,90,20,14),  # 1 camlar
    cizgi('M96,108 L96,144 M124,108 L124,144 M150,108 L150,144'),  # 2 kapılar
    c(44,148,16) + c(44,148,6) + c(160,148,16) + c(160,148,6),  # 3 tekerlekler
    e(190,120,4,6) + r(4,124,8,8,2) + cizgi('M100,122 l10,0 M128,122 l10,0'),  # 4 far, kollar
], adimlar=[[0], [1], [3], [2, 4]])

UZAY_ISTASYONU = C([
    ayna(r(6,70,56,60,3) + cizgi('M6,90 L62,90 M6,110 L62,110 M24,70 L24,130 M44,70 L44,130')),  # 0 güneş panelleri
    r(62,96,76,8),  # 1 kollar
    r(76,70,48,60,10),  # 2 modül
    c(100,88,8) + c(100,112,8),  # 3 pencereler
    cizgi('M100,70 L100,40') + c(100,36,5) + r(88,130,24,24,4),  # 4 anten, alt modül
    ayna(cokgen(yildiz(30,30,8,3.5)) + cokgen(yildiz(30,170,6,2.6))),  # 5 yıldızlar
])

YUK_TRENI = C([
    cizgi('M0,176 L200,176') + ''.join(cizgi(f'M{x},176 l0,8') for x in range(10, 200, 20)),  # 0 ray
    c(26,106,8) + c(40,102,9) + c(54,106,8) + r(78,90,32,22) + cizgi('M78,90 L110,112 M110,90 L78,112'),  # 1 yük
    r(10,110,52,50,3) + r(68,110,52,50,3),  # 2 vagonlar
    r(132,72,12,26) + r(126,96,68,64,4) + r(152,62,42,40,3),  # 3 lokomotif
    r(160,70,26,20,2),  # 4 cam
    ''.join(c(x, 164, 11) for x in [24, 48, 82, 106, 144, 178]) + cizgi('M62,140 L68,140 M120,140 L126,140'),  # 5 tekerlekler
])

CIFT_KANATLI_UCAK = C([
    r(40,110,110,12,6),  # 0 alt kanat
    p('M20,96 C20,82 40,78 60,80 L150,86 C170,88 178,96 176,104 L60,112 C40,112 20,110 20,96 Z'),  # 1 gövde
    cizgi('M62,72 L62,112 M126,72 L126,112'),  # 2 dikmeler
    r(40,60,110,12,6),  # 3 üst kanat
    p('M26,96 L8,64 L30,70 L42,90 Z'),  # 4 kuyruk
    e(182,96,4,22) + c(180,96,5),  # 5 pervane
    cizgi('M80,112 L74,132 M110,112 L116,132') + c(72,138,8) + c(118,138,8),  # 6 tekerlekler
], adimlar=[[1], [0, 3], [2], [4], [5], [6]])

KARTING = C([
    c(46,148,22) + c(46,148,8),  # 0 arka teker
    p('M14,150 L24,128 L110,122 L160,128 L190,150 Z'),  # 1 gövde
    c(158,156,18) + c(158,156,6),  # 2 ön teker
    r(78,96,30,30,8) + c(92,78,20),  # 3 sürücü, kask
    p('M96,72 L116,74 L114,88 L98,86 Z'),  # 4 vizör
    cizgi('M108,110 L126,100') + c(60,136,10),  # 5 direksiyon, numara yeri
], adimlar=[[1], [0, 2], [3], [4, 5]])

AMBULANS_HELIKOPTERI = C([
    r(30,24,140,8,4) + r(96,30,8,18),  # 0 pervane
    p('M130,86 L186,76 L186,92 L130,104 Z') + e(188,76,4,14),  # 1 kuyruk
    p('M30,100 C30,60 70,46 110,48 C140,50 150,70 150,96 C150,120 130,128 100,128 L50,128 C36,128 30,116 30,100 Z'),  # 2 gövde
    p('M36,96 C38,70 60,58 80,58 L80,96 Z'),  # 3 cam
    p('M108,74 L120,74 L120,86 L132,86 L132,98 L120,98 L120,110 L108,110 L108,98 L96,98 L96,86 L108,86 Z'),  # 4 artı
    cizgi('M60,128 L56,146 M120,128 L124,146 M30,146 L150,146'),  # 5 kızaklar
])

KITAP_OTOBUSU = C([
    r(76,32,48,22,4),  # 0 tabela
    p('M84,38 L100,42 L116,38 L116,50 L100,54 L84,50 Z') + cizgi('M100,42 L100,54'),  # 1 kitap işareti
    r(14,58,176,96,14),  # 2 gövde
    r(26,70,28,30,3) + r(26,106,28,46,2),  # 3 cam, kapı
    r(62,70,116,46,3) + ''.join(r(x, 78, 9, 32, 1) for x in range(68, 172, 13)),  # 4 kitap rafı
    c(50,156,16) + c(50,156,6) + c(150,156,16) + c(150,156,6),  # 5 tekerlekler
])

FERIBOT = C([
    r(140,40,16,22,2) + c(150,30,6) + c(162,18,8),  # 0 baca, duman
    r(70,60,60,24,4) + r(40,84,120,36,4),  # 1 üst katlar
    p('M10,120 L190,120 L176,166 L24,166 Z'),  # 2 gövde
    ''.join(c(x, 102, 6) for x in (56, 80, 104, 128, 150)) + ''.join(r(x, 66, 12, 12) for x in (78, 94, 110)),  # 3 pencereler
    p('M30,144 L34,134 L56,134 L62,144 Z') + p('M76,144 L80,134 L102,134 L108,144 Z') + p('M122,144 L126,134 L148,134 L154,144 Z')
    + r(24,126,152,4),  # 4 arabalar
    deniz(156),  # 5 deniz
])

DRONE = C([
    ayna(cokgen([(96,94), (40,62), (36,70), (92,102)]) + cokgen([(96,106), (40,138), (36,130), (92,98)])),  # 0 kollar
    ayna(c(38,66,8) + c(38,134,8)),  # 1 motorlar
    ayna(e(38,56,30,5) + e(38,124,30,5)),  # 2 pervaneler
    r(76,80,48,40,12),  # 3 gövde
    r(94,120,12,6) + c(100,134,10) + nokta(100,134,4),  # 4 kamera
    c(100,92,4),  # 5 ışık
])

PEDALLI_ARABA = C([
    r(92,84,26,24,8),  # 0 çocuk gövde
    c(104,66,18),  # 1 çocuk baş
    nokta(110,62,3) + cizgi('M104,74 Q110,78 116,74') + p('M86,60 C88,44 120,44 122,58 Z'),  # 2 yüz, kask
    p('M20,150 C20,130 30,124 50,122 L80,122 L90,104 L120,104 L130,122 L170,122 C184,122 190,134 190,150 Z'),  # 3 araba
    c(52,158,18) + c(52,158,6) + c(152,158,18) + c(152,158,6),  # 4 tekerlekler
    cizgi('M124,98 L138,106') + c(184,136,5),  # 5 direksiyon, far
])

# ================= Meyve ve sebze =================

_YAPRAK = ('M0,0 C-20,-14 -16,-34 -4,-32 C-20,-46 -14,-66 0,-64 C-12,-80 0,-100 4,-114 '
           'C12,-100 22,-80 8,-64 C22,-66 26,-46 10,-32 C22,-32 22,-12 4,0 Z')

ROKA = C([
    cizgi('M100,196 L100,130 M100,196 L70,116 M100,196 L132,114'),  # 0 saplar
    g(70,118,p(_YAPRAK),0.9,-28) + g(132,116,p(_YAPRAK),0.9,28),  # 1 yan yapraklar
    g(100,132,p(_YAPRAK),1.05),  # 2 orta yaprak
    r(88,168,24,8,3),  # 3 bağ
])

DEREOTU = C([
    cizgi('M96,190 C94,140 80,100 60,60 M100,190 L100,50 M104,190 C108,140 124,100 146,64'),  # 0 saplar
    daire_etrafi(60,60,0,9, lambda a: cizgi('M0,-6 L0,-28')) + daire_etrafi(100,50,0,9, lambda a: cizgi('M0,-6 L0,-30'))
    + daire_etrafi(146,64,0,9, lambda a: cizgi('M0,-6 L0,-26')),  # 1 tüyler
    daire_etrafi(78,104,0,7, lambda a: cizgi('M0,-4 L0,-18')) + daire_etrafi(122,104,0,7, lambda a: cizgi('M0,-4 L0,-18')),  # 2 alt tüyler
    r(84,150,32,14,4),  # 3 bağ
])

BAKLA = C([
    cizgi('M186,70 C192,62 196,54 194,44'),  # 0 sap
    p('M14,120 C30,70 120,50 186,70 C176,100 120,140 40,144 C24,144 14,136 14,120 Z'),  # 1 kabuk
    p('M28,118 C44,84 120,72 172,78 C160,100 116,128 44,132 C34,132 28,126 28,118 Z'),  # 2 iç
    ''.join(e(x, y, 14, 10, a) for x, y, a in [(52,114,-20), (84,104,-15), (116,94,-15), (148,86,-10)]),  # 3 taneler
    e(60,178,16,11,10) + e(100,180,16,11) + cizgi('M52,172 q8,4 16,0 M92,176 q8,4 16,0'),  # 4 dökülen taneler
])

SALGAM = C([
    e(74,42,15,32,-28) + e(126,42,15,32,28) + e(100,34,15,34) + cizgi('M88,70 L62,16 M112,70 L138,16 M100,70 L100,2'),  # 0 yapraklar
    p('M100,70 C150,70 170,110 160,140 C150,170 120,180 100,196 C80,180 50,170 40,140 C30,110 50,70 100,70 Z'),  # 1 kök
    p('M44,120 C40,96 60,72 100,72 C140,72 160,96 156,120 C130,110 70,110 44,120 Z'),  # 2 üst bant
    cizgi('M52,140 q4,8 12,14 M148,140 q-4,8 -12,14 M100,188 L100,198'),  # 3 çizgiler
])

YER_ELMASI = C([
    cizgi('M140,120 L140,52') + e(122,86,16,7,-30) + e(158,96,16,7,30),  # 0 sap, yapraklar
    daire_etrafi(140,40,0,10, lambda a: e(0,-18,6,12)) + c(140,40,9),  # 1 çiçek
    p('M20,150 C20,120 60,110 80,126 C96,116 120,130 112,152 C120,170 90,186 70,176 C50,190 20,180 20,150 Z'),  # 2 yumru
    p('M110,172 C110,152 140,142 160,152 C186,152 190,178 172,188 C150,196 120,194 110,172 Z'),  # 3 ikinci yumru
    cizgi('M40,146 q4,-4 8,0 M70,140 q4,-4 8,0 M90,160 q4,-4 8,0 M136,168 q4,-4 8,0 M160,178 q4,-4 8,0'),  # 4 gözler
])

PORTAKAL_SUYU = C([
    p('M60,50 L140,50 L130,186 L70,186 Z'),  # 0 bardak
    p('M63,80 L137,80 L130,186 L70,186 Z'),  # 1 meyve suyu
    r(80,96,16,16,3) + r(102,112,16,16,3),  # 2 buz
    rr(112,10,8,80,4,15),  # 3 pipet
    c(140,52,20) + c(140,52,14) + cizgi('M140,38 L140,66 M126,52 L154,52 M130,42 L150,62 M130,62 L150,42'),  # 4 dilim
    c(34,166,22) + e(40,140,9,4,-20) + cizgi('M34,144 L34,150'),  # 5 portakal
])

MEYVE_AGACI = C([
    p('M88,196 L92,130 L80,110 L92,112 L100,124 L108,112 L120,110 L108,130 L112,196 Z'),  # 0 gövde
    p('M100,8 C130,8 146,26 146,40 C176,44 186,76 170,96 C178,120 156,140 130,134 C120,146 80,146 70,134 '
      'C44,140 22,120 30,96 C14,76 24,44 54,40 C54,26 70,8 100,8 Z'),  # 1 taç
    ayna(c(64,70,9) + c(80,112,9) + c(54,104,9) + c(82,40,9)) + c(100,80,9),  # 2 elmalar
    ayna(cizgi('M64,61 l2,-5 M80,103 l2,-5 M54,95 l2,-5 M82,31 l2,-5')) + cizgi('M100,71 L100,66'),  # 3 saplar
    cizgi('M40,196 L160,196') + ayna(c(68,188,7)),  # 4 çimen, düşen elmalar
])

KUSBURNU = C([
    cizgi('M10,170 L190,50'),  # 0 dal
    cizgi('M36,153 l-4,-8 M90,117 l-2,-9 M130,90 l4,-8 M176,59 l6,-6'),  # 1 dikenler
    e(78,112,16,7,-60) + e(124,82,16,7,-60) + e(168,52,14,6,-60),  # 2 yapraklar
    cizgi('M60,137 L60,152 M110,103 L110,118 M150,77 L150,92'),  # 3 saplar
    e(60,166,12,16) + e(110,132,12,16) + e(150,106,12,16),  # 4 meyveler
    cokgen(yildiz(60,184,7,3)) + cokgen(yildiz(110,150,7,3)) + cokgen(yildiz(150,124,7,3)),  # 5 çanaklar
])

_KAJU = p('M-14,-6 C-14,-20 10,-22 14,-8 C18,4 10,14 0,12 C-6,10 -4,0 -10,2 C-14,4 -14,0 -14,-6 Z')
KAJU = C([
    e(100,104,76,14),  # 0 kase arka
    ''.join(g(x, y, _KAJU, 1.3, a) for x, y, a in [(56,98,10), (82,92,-20), (110,96,30), (138,94,-10), (70,78,40), (100,74,0), (128,78,-30)]),  # 1 kajular
    p('M24,104 C24,160 60,186 100,186 C140,186 176,160 176,104 C150,120 50,120 24,104 Z'),  # 2 kase ön
    g(176,184,_KAJU,1.1,20) + g(150,194,_KAJU,0.9,-30),  # 3 dökülenler
])

TERE = C([
    cizgi(''.join(f'M{x},98 L{x + d},{y} ' for x, d, y in [(64,-6,52), (76,-2,40), (88,0,30), (100,0,24), (112,2,32), (124,4,42), (136,8,54)])),  # 0 saplar
    ''.join(e(x + d, y, 7, 4, a) for x, d, y, a in [(64,-6,52,-30), (76,-2,40,-20), (88,0,30,-10), (100,0,24,0), (112,2,32,10), (124,4,42,20), (136,8,54,30)]),  # 1 yapraklar
    p('M50,100 L60,92 L70,100 L80,92 L90,100 L100,92 L110,100 L120,92 L130,100 L140,92 L150,100 C150,150 130,176 100,176 '
      'C70,176 50,150 50,100 Z'),  # 2 yumurta kabuğu
    nokta(84,130,4) + nokta(116,130,4) + cizgi('M88,146 Q100,156 112,146'),  # 3 yüz
    p('M70,170 L130,170 L120,186 L132,196 L68,196 L80,186 Z'),  # 4 yumurtalık
])

# ================= Dinozorlar =================


def _d(x, y, s=1.0, aynali=False, ek_once=(), ek_sonra=()):
    """Dinozor parçalarını (önce/sonra kendi koordinatında ek parçalarla) yerleştirir."""
    parcalar = [g(x, y, q, s) for q in list(ek_once) + _dino() + list(ek_sonra)]
    return [ters(q) for q in parcalar] if aynali else parcalar


_SAPKA = p('M116,46 C118,22 152,20 156,44 Z') + e(136,46,30,6)

BERBER_DINOZOR = C([
    r(160,30,22,124,10) + cizgi('M160,50 L182,34 M160,74 L182,58 M160,98 L182,82 M160,122 L182,106 M160,146 L182,130')
    + c(171,26,10) + r(154,152,34,10,3),  # 0 berber direği
    *_d(0,26,0.82, ek_sonra=[cizgi('M128,120 L150,104 M128,128 L152,138') + c(124,118,5) + c(124,130,5)]),  # 1–7 dinozor, makas
    cizgi('M20,186 L190,186') + cizgi('M40,182 q4,-6 8,0 M60,184 q4,-6 8,0'),  # 8 zemin, saç
])

VETERINER_DINOZOR = C([
    r(6,174,88,8,3) + cizgi('M16,182 L16,196 M84,182 L84,196'),  # 0 masa
    g(6,92,''.join(CIZIMLER['kedi']['parcalar']),0.42),  # 1 kedi
    *_d(0,22,0.82,True, ek_sonra=[cizgi('M108,98 C98,122 110,142 124,138') + c(124,140,5)]),  # 2–8 dinozor, steteskop
])

KUTUPHANECI_DINOZOR = C([
    r(128,20,68,166,4) + cizgi('M128,72 L196,72 M128,124 L196,124')
    + ''.join(r(x, y, 9, 40, 1) for y in (30, 82, 134) for x in (134, 146, 158, 170, 182)),  # 0 kitaplık
    *_d(-6,34,0.8, ek_sonra=[rr(120,104,26,34,3,-20) + cizgi('M130,104 L124,136'), c(138,58,8,'none') + nokta(138,58,3.5)]),  # 1–8 dinozor, kitap, gözlük
])

TERZI_DINOZOR = C([
    cizgi('M40,150 L40,186 M24,190 L56,190') + r(34,40,12,14) + c(40,34,7),  # 0 manken ayağı
    p('M20,60 C20,44 60,44 60,60 L64,110 C66,130 54,150 40,150 C26,150 14,130 16,110 Z') + cizgi('M18,96 Q40,104 62,96'),  # 1 manken
    c(56,64,6) + cizgi('M56,58 l0,-8 M60,60 l5,-6'),  # 2 iğnelik
    *_d(4,24,0.8,True, ek_sonra=[cizgi('M126,122 C110,150 96,140 86,160') + r(84,158,10,8,2)]),  # 3–9 dinozor, mezura
])

VOLEYBOLCU_DINOZOR = C([
    r(172,66,6,124) + r(120,70,52,36) + cizgi('M120,82 L172,82 M120,94 L172,94 M133,70 L133,106 M146,70 L146,106 M159,70 L159,106'),  # 0 file
    *_d(-4,30,0.78),  # 1–6 dinozor
    c(118,24,14) + cizgi('M104,24 Q118,14 132,24 M118,10 Q108,24 118,38'),  # 7 top
    cizgi('M0,184 L200,184'),  # 8 kum
])

YOGACI_DINOZOR = C([
    r(40,180,156,8,4),  # 0 mat
    p('M12,190 L40,190 L44,160 L8,160 Z') + e(18,140,8,18,-20) + e(34,136,8,18,20) + e(26,128,7,18),  # 1 saksı
    c(30,30,12) + daire_etrafi(30,30,0,8, lambda a: cizgi('M0,-16 L0,-24')),  # 2 güneş
    *_d(10,22,0.8,True, ek_sonra=[r(114,48,44,6,3)]),  # 3–9 dinozor, saç bandı
])

KASIF_DINOZOR = C([
    p('M138,196 L168,140 L196,180 L196,196 Z'),  # 0 dağ
    *_d(6,26,0.8, ek_sonra=[_SAPKA, c(118,108,6) + c(130,108,6) + cizgi('M110,96 L118,102 M138,90 L130,102'),
                             rr(122,112,30,22,2,-10) + cizgi('M126,120 l6,4 l6,-4 l6,4')]),  # 1–9 dinozor, şapka, dürbün, harita
])

SATRANC_DINOZOR = C([
    r(10,120,90,10,3) + r(20,130,8,56) + r(82,130,8,56),  # 0 masa
    ''.join(c(x, 98, 6) + p(f'M{x - 7},120 L{x + 7},120 L{x + 4},104 L{x - 4},104 Z') for x in (30, 48)),  # 1 piyonlar
    r(60,94,16,26) + cokgen([(60,94), (60,86), (64,86), (64,90), (70,90), (70,86), (76,86), (76,94)]),  # 2 kale
    p('M80,120 L92,120 L89,90 L83,90 Z') + c(86,84,6) + cizgi('M86,70 L86,78 M82,74 L90,74'),  # 3 şah
    *_d(0,30,0.78,True, ek_sonra=[c(130,116,5) + p('M125,130 L135,130 L133,120 L127,120 Z')]),  # 4–10 dinozor, piyon
])

ARKEOLOG_DINOZOR = C([
    p('M0,196 L0,170 C60,160 140,166 200,160 L200,196 Z'),  # 0 toprak
    *_d(-4,30,0.78, ek_sonra=[_SAPKA, rr(124,104,6,26,2,30) + r(130,124,10,6,2)]),  # 1–8 dinozor, şapka, fırça
    g(150,182,r(-20,-4,40,8) + c(-20,-5,5) + c(-20,5,5) + c(20,-5,5) + c(20,5,5)) + g(176,174,r(-10,-3,20,6) + c(-10,-4,4) + c(-10,4,4) + c(10,-4,4) + c(10,4,4),1,40),  # 9 kemikler
])

DONDURMACI_DINOZOR = C([
    p('M114,72 C122,34 190,34 198,72 Z') + cizgi('M156,72 L156,110'),  # 0 şemsiye
    r(122,110,74,56,4) + c(140,172,12) + c(180,172,12),  # 1 araba
    ''.join(cokgen([(x - 7, 110), (x + 7, 110), (x, 126)]) + c(x, 104, 8) for x in (136, 160, 182)),  # 2 külahlar
    cizgi('M130,132 l56,0') + c(146,148,6) + c(170,148,6),  # 3 araba süsü
    *_d(-8,28,0.78, ek_sonra=[cokgen([(124,118), (136,118), (130,142)]) + c(130,112,8)]),  # 4–10 dinozor, külah
])

# ================= Çiçekler =================

FULYA = C([
    p('M90,196 C80,140 70,100 60,70 C78,100 92,140 98,196 Z') + p('M106,196 C118,140 132,110 146,84 C132,120 116,150 112,196 Z'),  # 0 yapraklar
    cizgi('M100,196 L100,60 M100,84 L80,62 M100,84 L122,58'),  # 1 saplar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 6, lambda a: e(0, -11, 7, 10))) for x, y in [(78,56), (124,52), (100,34)]),  # 2 çiçekler
    c(78,56,7) + c(124,52,7) + c(100,34,7),  # 3 göbekler
], adimlar=[[1], [0], [2], [3]])

SEBBOY = C([
    e(80,152,22,7,-30) + e(120,152,22,7,30) + e(84,122,18,6,-30) + e(116,122,18,6,30),  # 0 yapraklar
    cizgi('M100,196 L100,40'),  # 1 sap
    ''.join(daire_etrafi(x, y, 0, 4, lambda a: c(0, -8, 7)) + c(x, y, 3) for x, y in [(100,34), (82,56), (118,58), (84,86), (116,90)]),  # 2 çiçekler
])

NAR_CICEGI = C([
    cizgi('M10,180 C60,170 120,150 190,160') + e(40,168,18,6,-10) + e(162,148,18,6,10),  # 0 dal, yapraklar
    p('M70,92 C50,62 60,30 80,40 C84,20 100,16 104,34 C116,14 140,26 130,46 C150,50 150,82 130,92 Z'),  # 1 taç yapraklar
    p('M90,156 C84,130 80,110 76,96 L124,96 C120,110 116,130 110,156 Z'),  # 2 çanak
    cokgen([(76,96), (70,80), (88,96)]) + cokgen([(94,96), (100,78), (106,96)]) + cokgen([(112,96), (130,80), (124,96)]),  # 3 çanak dişleri
    e(150,136,10,12) + cokgen([(142,128), (150,114), (158,128)]),  # 4 tomurcuk
])

PAMUK = C([
    cizgi('M100,196 L100,120 M100,150 L60,112 M100,140 L144,102'),  # 0 dal
    ''.join(cokgen(yildiz(x, y + 12, 26, 10, 5)) for x, y in [(100,90), (56,82), (146,72)]),  # 1 kapsüller
    ''.join(c(x + dx, y + dy, 12) for x, y in [(100,90), (56,82), (146,72)] for dx, dy in [(-10,-6), (10,-6), (0,8), (-12,8), (12,8)]),  # 2 pamuk
])

GUL_GONCASI = C([
    cizgi('M100,196 L100,110') + ayna(e(74,150,22,9,-25) + cizgi('M56,156 L92,146')),  # 0 sap, yapraklar
    ayna(cokgen([(100,176), (92,172), (100,166)])),  # 1 dikenler
    p('M100,30 C130,50 136,92 116,110 C108,116 92,116 84,110 C64,92 70,50 100,30 Z'),  # 2 gonca
    ayna(cizgi('M84,48 C96,64 100,84 96,104')),  # 3 taç çizgileri
    ayna(p('M100,116 C86,116 70,108 66,92 C80,100 90,100 100,102 Z')),  # 4 çanak
])

CENNET_KUSU_CICEGI = C([
    cizgi('M110,196 C110,160 104,130 96,112'),  # 0 sap
    p('M120,196 C150,150 180,120 190,96 C160,110 140,150 126,196 Z'),  # 1 yaprak
    ''.join(cokgen([(70,106), (x, y), (86,104)]) for x, y in [(48,40), (70,28), (92,36)]),  # 2 turuncu taçlar
    cokgen([(78,106), (112,70), (90,110)]),  # 3 mavi dil
    p('M98,112 C70,100 40,100 14,112 C40,120 80,122 100,120 Z'),  # 4 kılıf
])

ERGUVAN = C([
    p('M92,196 L96,130 L70,92 L78,88 L100,118 L118,82 L126,86 L106,132 L110,196 Z'),  # 0 gövde
    ''.join(c(100 + dx, 70 + dy, 7) for dy in range(-42, 50, 14) for dx in range(-84, 90, 14)
            if (dx / 82) ** 2 + (dy / 50) ** 2 <= 1),  # 1 çiçek kümeleri
    cizgi('M20,196 L180,196'),  # 2 zemin
])

CICEKLI_KUS_EVI = C([
    r(94,130,12,66),  # 0 direk
    r(54,60,92,74,4),  # 1 ev
    p('M40,66 L100,20 L160,66 Z'),  # 2 çatı
    c(100,94,14) + r(84,116,32,6,3),  # 3 delik, tünek
    ayna(cicek5(60,136,0.8) + cicek5(78,148,0.7) + e(66,154,12,4)),  # 4 çiçekler
    ayna(cicek5(70,52,0.5)),  # 5 çatı çiçekleri
])

CICEKLI_KOVA = C([
    cizgi('M50,120 C50,86 150,86 150,120'),  # 0 sap kulp
    cizgi('M100,120 L80,60 M100,120 L100,40 M100,120 L124,58 M100,120 L60,90 M100,120 L144,92'),  # 1 saplar
    cicek5(80,58,1.1) + cicek5(100,38,1.2) + cicek5(124,56,1.1) + cicek5(58,88,1.0) + cicek5(146,90,1.0),  # 2 çiçekler
    e(72,110,14,6,-30) + e(128,110,14,6,30),  # 3 yapraklar
    p('M50,120 L150,120 L138,190 L62,190 Z'),  # 4 kova
    p('M53,138 L147,138 L145,152 L55,152 Z'),  # 5 bant
])

_KALP_Y = p('M0,10 C-14,0 -14,-12 -6,-12 C-2,-12 0,-8 0,-6 C0,-8 2,-12 6,-12 C14,-12 14,0 0,10 Z')
SARMASIK_CICEGI = C([
    r(30,10,8,186,3),  # 0 çubuk
    cizgi('M34,196 C60,170 10,150 34,130 C60,110 10,90 34,70 C60,50 20,30 34,14')
    + cizgi('M38,64 Q66,56 90,58 M44,112 Q90,100 132,108 M38,152 L80,150 M40,182 Q90,184 144,170'),  # 1 sarmaşık, saplar
    ''.join(g(x, y, _KALP_Y, 1.5, a) for x, y, a in [(60,160,-30), (14,138,20), (58,100,-20), (16,70,30)]),  # 2 yapraklar
    ''.join(g(x, y, c(0, 0, 20) + c(0, 0, 6) + cizgi('M0,-20 L0,-6 M0,6 L0,20 M-20,0 L-6,0 M6,0 L20,0'))
            for x, y in [(110,58), (152,108), (100,150), (164,170)]),  # 3 çiçekler
])

YENI = {
    'murekkep-baligi': MUREKKEP_BALIGI, 'su-samuru': SU_SAMURU, 'serce': SERCE, 'marti': MARTI,
    'yaban-domuzu': YABAN_DOMUZU, 'tapir': TAPIR, 'japon-baligi': JAPON_BALIGI, 'ates-bocegi': ATES_BOCEGI,
    'karides': KARIDES, 'karincayiyen': KARINCAYIYEN,
    'kar-melegi': KAR_MELEGI, 'yilbasi-corabi': YILBASI_CORABI, 'zencefilli-ev': ZENCEFILLI_EV,
    'yilbasi-celengi': YILBASI_CELENGI, 'kar-leopari': KAR_LEOPARI, 'kardan-ayi': KARDAN_AYI,
    'kar-kaykayi': KAR_KAYKAYI, 'yilbasi-yildizi': YILBASI_YILDIZI, 'uyuyan-kirpi': UYUYAN_KIRPI,
    'kardan-baykus': KARDAN_BAYKUS,
    'limuzin': LIMUZIN, 'uzay-istasyonu': UZAY_ISTASYONU, 'yuk-treni': YUK_TRENI,
    'cift-kanatli-ucak': CIFT_KANATLI_UCAK, 'karting': KARTING, 'ambulans-helikopteri': AMBULANS_HELIKOPTERI,
    'kitap-otobusu': KITAP_OTOBUSU, 'feribot': FERIBOT, 'drone': DRONE, 'pedalli-araba': PEDALLI_ARABA,
    'roka': ROKA, 'dereotu': DEREOTU, 'bakla': BAKLA, 'salgam': SALGAM, 'yer-elmasi': YER_ELMASI,
    'portakal-suyu': PORTAKAL_SUYU, 'meyve-agaci': MEYVE_AGACI, 'kusburnu': KUSBURNU, 'kaju': KAJU, 'tere': TERE,
    'berber-dinozor': BERBER_DINOZOR, 'veteriner-dinozor': VETERINER_DINOZOR,
    'kutuphaneci-dinozor': KUTUPHANECI_DINOZOR, 'terzi-dinozor': TERZI_DINOZOR,
    'voleybolcu-dinozor': VOLEYBOLCU_DINOZOR, 'yogaci-dinozor': YOGACI_DINOZOR, 'kasif-dinozor': KASIF_DINOZOR,
    'satranc-dinozor': SATRANC_DINOZOR, 'arkeolog-dinozor': ARKEOLOG_DINOZOR, 'dondurmaci-dinozor': DONDURMACI_DINOZOR,
    'fulya': FULYA, 'sebboy': SEBBOY, 'nar-cicegi': NAR_CICEGI, 'pamuk': PAMUK, 'gul-goncasi': GUL_GONCASI,
    'cennet-kusu-cicegi': CENNET_KUSU_CICEGI, 'erguvan': ERGUVAN, 'cicekli-kus-evi': CICEKLI_KUS_EVI,
    'cicekli-kova': CICEKLI_KOVA, 'sarmasik-cicegi': SARMASIK_CICEGI,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
