"""Parti 13 (16 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (manda, civciv, yilbasi-feneri, kayak-evi, polis-helikopteri, karpuz-dilimi,
yilbasi-pazari, kiraz-dali, cicekli-elbise, cicekli-mektup) x=100’e göre simetrik çizildi.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim12  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import ters
from etkinlik_cizim9 import _d

# ================= Hayvanlar =================

KOKARCA = C([
    p('M120,130 C150,120 160,80 150,50 C140,24 110,20 100,40 C120,40 134,60 126,90 C120,110 110,120 100,124 Z'),  # 0 kabarık kuyruk
    cizgi('M112,34 C130,40 140,70 130,100'),  # 1 kuyruk şeridi
    r(54,150,12,30,4) + r(74,152,12,28,4) + r(104,150,12,30,4) + r(122,148,12,32,4),  # 2 bacaklar
    e(90,140,50,26),  # 3 gövde
    p('M50,130 C70,118 110,118 130,128 L130,136 C110,128 70,128 50,138 Z'),  # 4 sırt şeridi
    c(46,124,22) + c(34,104,7) + c(56,102,7),  # 5 baş, kulaklar
    nokta(40,120,3.5) + nokta(54,120,3.5) + e(46,134,4,3,0,'currentColor') + cizgi('M46,104 L46,116'),  # 6 yüz, alın çizgisi
], adimlar=[[3], [5], [0, 1], [2], [4, 6]])

MANDA = C([
    ayna(r(64,150,18,36,5)),  # 0 bacaklar
    p('M44,150 C38,110 60,84 100,82 C140,84 162,110 156,150 Z'),  # 1 gövde
    ayna(p('M70,64 C40,64 22,52 18,36 C34,44 50,48 74,52 Z')),  # 2 geniş boynuzlar
    ayna(e(60,74,12,7,-20)),  # 3 kulaklar
    p('M70,60 C70,40 130,40 130,60 L124,112 C120,124 80,124 76,112 Z'),  # 4 baş
    e(100,108,22,14),  # 5 burun
    ayna(nokta(86,76,4)) + ayna(e(92,108,3,4,0,'currentColor')),  # 6 göz, burun delikleri
], adimlar=[[4], [2, 3], [5, 6], [1], [0]])

KUMRU = C([
    cizgi('M0,160 L200,150'),  # 0 dal
    p('M140,110 L190,96 L186,112 L150,124 Z'),  # 1 kuyruk
    e(110,120,46,28,-8),  # 2 gövde
    p('M96,110 C110,100 140,104 150,118 C130,124 110,122 96,110 Z'),  # 3 kanat
    c(64,92,18),  # 4 baş
    cokgen([(46,92), (36,96), (46,100)]) + nokta(60,88,3.5) + cizgi('M62,104 C70,108 78,108 82,104'),  # 5 gaga, göz, boyun halkası
    cizgi('M100,146 L98,156 M116,146 L118,154'),  # 6 ayaklar
], adimlar=[[2], [4, 5], [3], [1], [6, 0]])

SAKSAGAN = C([
    cizgi('M10,176 C60,168 140,172 190,166'),  # 0 yer
    p('M130,112 L194,150 L186,160 L122,126 Z'),  # 1 uzun kuyruk
    e(98,112,40,26,10),  # 2 gövde
    p('M84,108 C100,96 124,100 136,116 C118,122 98,120 84,108 Z'),  # 3 beyaz kanat
    c(60,82,17),  # 4 baş
    cokgen([(44,80), (30,84), (44,88)]) + nokta(56,78,3.5),  # 5 gaga, göz
    cizgi('M92,136 L88,170 M108,136 L110,170'),  # 6 ayaklar
], adimlar=[[2], [4, 5], [3], [1], [6, 0]])

KILIC_BALIGI = C([
    deniz(184, 5),  # 0 deniz dibi dalgası
    p('M150,100 L190,64 L180,100 L190,136 Z'),  # 1 kuyruk
    p('M40,100 C60,78 130,74 156,100 C130,126 60,122 40,100 Z'),  # 2 gövde
    cizgi('M40,100 L2,96') + cizgi('M40,98 L4,94'),  # 3 kılıç burun
    p('M96,82 L110,48 L124,84 Z') + p('M100,116 C104,130 116,134 120,118 Z'),  # 4 yüzgeçler
    nokta(58,96,4) + cizgi('M70,88 C74,96 74,104 70,112'),  # 5 göz, solungaç
    c(170,40,5) + c(160,26,4),  # 6 kabarcıklar
], adimlar=[[2], [3], [1, 4], [5], [0, 6]])

YAK = C([
    cizgi('M0,184 C60,178 140,180 200,176'),  # 0 yer
    p('M150,110 C168,120 170,150 162,160 C156,146 152,130 148,120 Z'),  # 1 kuyruk
    r(56,148,14,36,4) + r(78,150,14,34,4) + r(116,150,14,34,4) + r(136,148,14,36,4),  # 2 bacaklar
    p('M40,120 C40,80 150,80 156,120 L156,140 C150,158 140,150 130,160 C120,150 110,162 100,152 C90,162 80,150 70,160 C60,150 48,158 40,140 Z'),  # 3 tüylü gövde
    p('M30,96 C18,80 22,62 34,60 C30,74 36,84 44,90 Z') + p('M70,94 C82,80 78,62 66,60 C70,74 64,84 56,90 Z'),  # 4 boynuzlar
    p('M30,90 C30,72 70,72 70,90 L64,124 C60,134 40,134 36,124 Z'),  # 5 baş
    nokta(42,98,3.5) + nokta(58,98,3.5) + e(50,122,8,5),  # 6 yüz
], adimlar=[[3], [5], [4, 6], [2], [1, 0]])

CIVCIV = C([
    ayna(cizgi('M60,186 C70,180 80,186 90,180')) + cizgi('M100,186 L100,186'),  # 0 çimen
    ayna(cizgi('M86,160 L82,178 M76,178 L88,178')),  # 1 ayaklar
    e(100,128,48,40),  # 2 gövde
    ayna(p('M56,122 C40,116 36,134 50,142 Z')),  # 3 kanatçıklar
    c(100,78,30),  # 4 baş
    ayna(nokta(88,72,4)) + cokgen([(92,84), (108,84), (100,96)]),  # 5 gözler, gaga
    p('M92,50 C90,36 98,36 100,48 C102,34 112,38 108,52 Z'),  # 6 tüy perçemi
], adimlar=[[2], [4], [5, 6], [3], [1, 0]])

KUZU = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    r(64,148,12,38,4) + r(84,150,12,36,4) + r(118,150,12,36,4) + r(136,148,12,38,4),  # 1 bacaklar
    ''.join(c(x, y, 16) for x, y in [(70,120), (90,108), (112,108), (134,118), (140,138), (118,148), (90,150), (66,140)]),  # 2 kıvırcık yün
    e(104,130,38,22),  # 3 gövde ortası
    e(48,106,18,22,-10) + e(34,94,10,5,-30) + e(62,90,10,5,30),  # 4 baş, kulaklar
    nokta(42,104,3) + nokta(54,104,3) + cizgi('M44,118 Q48,122 52,118'),  # 5 yüz
    c(48,82,7) + c(58,84,6),  # 6 tepe yünü
], adimlar=[[3], [2], [4, 6], [5], [1, 0]])

KANGAL_KOPEGI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    p('M150,104 C176,96 184,70 172,56 C168,72 160,84 146,92 Z'),  # 1 kıvrık kuyruk
    r(64,140,14,46,5) + r(86,144,14,42,5) + r(124,144,14,42,5) + r(144,140,14,46,5),  # 2 bacaklar
    p('M56,100 C70,84 140,84 156,100 L156,144 C120,152 90,152 56,144 Z'),  # 3 gövde
    p('M28,76 C28,48 80,48 80,76 L76,104 C70,114 38,114 32,104 Z'),  # 4 baş
    p('M30,84 C22,90 20,108 28,116 C34,108 36,96 38,86 Z') + p('M78,84 C86,90 88,108 80,116 C74,108 72,96 70,86 Z'),  # 5 sarkık kulaklar
    p('M40,90 C40,82 68,82 68,90 L64,108 C60,116 48,116 44,108 Z'),  # 6 koyu maske
    nokta(46,80,3.5) + nokta(62,80,3.5) + e(54,104,5,4,0,'currentColor'),  # 7 göz, burun
], adimlar=[[3], [4, 5], [6, 7], [2], [1, 0]])

CAKAL = C([
    cizgi('M0,184 C60,180 140,182 200,178'),  # 0 yer
    p('M150,110 C176,116 190,136 196,156 C178,150 160,134 148,122 Z'),  # 1 kabarık kuyruk
    r(66,140,10,44,4) + r(84,142,10,42,4) + r(124,142,10,42,4) + r(140,140,10,44,4),  # 2 ince bacaklar
    e(104,124,50,24),  # 3 gövde
    p('M40,92 L30,56 L54,78 Z') + p('M68,84 L72,50 L84,76 Z'),  # 4 sivri kulaklar
    p('M34,90 C40,70 84,72 86,96 C80,108 64,110 50,112 L18,112 C16,104 26,98 34,90 Z'),  # 5 baş, burun
    nokta(52,92,3.5) + nokta(18,110,4) + cizgi('M28,116 Q40,120 52,116'),  # 6 göz, burun, ağız
], adimlar=[[3], [5], [4, 6], [2], [1, 0]])

# ================= Kış =================

KIZAKLI_KOPEK = C([
    p('M0,170 C60,160 140,164 200,156 L200,200 L0,200 Z'),  # 0 kar
    cizgi('M120,150 L174,152') + r(118,120,60,30,4) + cizgi('M110,160 C140,166 170,166 186,156'),  # 1 kızak
    p('M128,120 C128,100 168,100 168,120 Z') + c(148,96,9),  # 2 kızaktaki çocuk
    cizgi('M120,134 L84,128'),  # 3 ip
    r(36,124,10,30,3) + r(52,126,10,28,3) + r(70,124,10,30,3),  # 4 bacaklar
    e(60,120,30,16),  # 5 gövde
    c(30,102,13) + p('M24,92 L22,78 L32,90 Z') + p('M36,90 L40,78 L42,94 Z') + nokta(26,100,3) + nokta(18,106,3),  # 6 baş
    cizgi('M88,118 C96,110 98,100 94,94'),  # 7 kuyruk
], adimlar=[[5, 6], [4, 7], [1], [2, 3], [0]])

YILBASI_PAZARI = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    r(30,90,140,100,3),  # 1 kulübe
    p('M20,92 L100,40 L180,92 Z'),  # 2 çatı
    r(40,130,120,14,2) + r(46,144,8,46) + r(146,144,8,46),  # 3 tezgâh
    ''.join(c(x, 122, 8) for x in (56, 76, 96, 116, 136)),  # 4 tezgâhtaki süsler
    cizgi('M30,100 C60,112 80,112 100,100 C120,112 140,112 170,100'),  # 5 ışık zinciri
    ''.join(c(x, y, 3) for x, y in [(44,104), (64,110), (84,108), (116,108), (136,110), (156,104)]),  # 6 ampuller
    cokgen(yildiz(100,66,10,4)),  # 7 yıldız
], adimlar=[[1, 2], [3], [4], [5, 6], [7, 0]])

KARLI_TREN = C([
    p('M0,164 C50,154 150,158 200,150 L200,200 L0,200 Z'),  # 0 karlı zemin
    cizgi('M0,176 L200,168'),  # 1 ray
    r(110,104,70,52,4) + r(130,74,26,30,3) + r(160,82,12,22,2),  # 2 lokomotif, kabin, baca
    r(30,114,70,42,4),  # 3 vagon
    c(46,162,10) + c(82,162,10) + c(126,160,10) + c(162,160,10),  # 4 tekerlekler
    p('M108,104 C120,94 180,94 182,104 Z') + p('M28,114 C40,104 92,104 102,114 Z'),  # 5 çatılardaki kar
    r(42,124,18,14,2) + r(70,124,18,14,2) + r(136,82,14,14,2),  # 6 pencereler
    c(166,64,8) + c(178,50,6) + c(186,38,4),  # 7 duman
], adimlar=[[2], [3], [4, 1], [5, 6], [7, 0]])

KARDAN_DINOZOR = C([
    p('M0,180 C60,170 140,174 200,168 L200,200 L0,200 Z'),  # 0 kar
    p('M130,150 C160,150 186,146 196,130 C180,154 150,166 120,166 Z'),  # 1 kuyruk
    c(100,144,34),  # 2 alt kar topu
    ''.join(ucgen(x, 112, 7, 12) for x in (78, 96, 114)),  # 3 sırt dikenleri
    g(14,12, e(70,90,24,20)),  # 4 kar topu baş
    g(14,12, nokta(62,84,3.5) + nokta(76,84,3.5) + cizgi('M56,98 Q66,104 76,98')),  # 5 kömür yüz
    g(14,10, p('M74,108 L92,110 L94,120 L74,118 Z') + p('M90,112 L102,132 L94,134 L84,118 Z')),  # 6 atkı
    cizgi('M128,130 L154,112 M150,114 l8,-6 M150,114 l6,6'),  # 7 dal kol
], adimlar=[[2], [4], [1, 3], [5, 6], [7, 0]])

KAYAK_EVI = C([
    p('M0,170 C60,160 140,160 200,170 L200,200 L0,200 Z'),  # 0 kar
    ayna(p('M0,90 L40,60 L80,100 Z')),  # 1 arkadaki dağlar
    r(46,110,108,70,2),  # 2 ev
    p('M30,112 L100,56 L170,112 Z'),  # 3 çatı
    p('M36,110 C60,100 140,100 164,110 L100,62 Z'),  # 4 çatıdaki kar
    r(86,140,28,40,2) + ayna(r(56,126,20,20,2)),  # 5 kapı, pencereler
    ayna(cizgi('M50,120 L50,176 M150,120 L150,176')) + ayna(cizgi('M70,186 L84,150 M74,186 L88,150')),  # 6 kütük çizgileri, kayaklar
], adimlar=[[2, 3], [4], [5], [6], [0, 1]])

KAR_KUREYEN_COCUK = C([
    p('M0,170 C60,162 140,166 200,160 L200,200 L0,200 Z'),  # 0 kar
    p('M120,160 C130,140 160,138 176,160 Z'),  # 1 kar yığını
    r(70,148,12,26,3) + r(90,148,12,26,3),  # 2 bacaklar
    p('M62,104 C62,90 110,90 110,104 L112,150 L60,150 Z'),  # 3 mont
    c(86,78,16),  # 4 baş
    p('M70,72 C70,54 102,54 102,72 Z') + c(86,54,5),  # 5 bere
    cizgi('M110,112 L148,150') + p('M140,148 L162,150 L156,166 L136,160 Z'),  # 6 kürek
    nokta(80,80,3) + nokta(92,80,3) + cizgi('M80,88 Q86,92 92,88'),  # 7 yüz
], adimlar=[[3, 4], [5, 7], [2], [6], [0, 1]])

YILBASI_FENERI = C([
    ayna(cizgi('M40,186 L60,170 M50,186 L64,172')) + cizgi('M30,186 L170,186'),  # 0 çam dalları, masa
    r(64,170,72,14,3),  # 1 taban
    r(70,74,60,96,4),  # 2 fener gövdesi
    r(80,86,40,72,2),  # 3 cam
    p('M60,74 L100,40 L140,74 Z'),  # 4 tepe
    c(100,30,10) + c(100,30,4),  # 5 askı halkası
    r(92,120,16,30,3) + e(100,112,5,9),  # 6 mum ve alev
    ayna(cokgen(yildiz(38,90,10,4))) + ayna(c(30,130,4)),  # 7 yıldızlar
], adimlar=[[2], [4, 5], [3], [6], [1, 0, 7]])

KARDAN_KAPLUMBAGA = C([
    p('M0,180 C60,172 140,176 200,170 L200,200 L0,200 Z'),  # 0 kar
    e(66,160,12,10) + e(130,162,12,10),  # 1 ayaklar
    p('M50,160 C50,104 150,104 150,160 Z'),  # 2 kar kabuğu
    cizgi('M70,150 L80,124 L100,116 L120,124 L130,150 M80,124 L90,150 M120,124 L110,150'),  # 3 kabuk deseni
    c(164,140,20),  # 4 kar topu baş
    nokta(170,134,3.5) + cizgi('M160,148 Q168,152 176,146'),  # 5 yüz
    p('M146,120 C150,104 176,104 180,120 Z') + c(164,102,5),  # 6 bere
], adimlar=[[2], [3], [4, 5], [6, 1], [0]])

KARLI_KOY = C([
    p('M0,150 C60,140 140,146 200,138 L200,200 L0,200 Z'),  # 0 karlı tepe
    r(20,110,50,44,2) + p('M14,112 L45,84 L76,112 Z'),  # 1 sol ev
    r(124,100,56,50,2) + p('M118,102 L152,70 L186,102 Z'),  # 2 sağ ev
    r(80,96,30,60,2) + p('M76,98 L95,58 L114,98 Z') + cizgi('M95,58 L95,40 M89,46 L101,46'),  # 3 kule
    r(36,124,14,14,1) + r(140,116,14,14,1) + r(160,116,14,14,1) + r(88,130,14,26,2),  # 4 pencere, kapı
    p('M14,112 C30,104 60,104 76,112 L45,88 Z') + p('M118,102 C140,94 166,94 186,102 L152,74 Z'),  # 5 çatılardaki kar
    ''.join(c(x, y, 3) for x, y in [(20,30), (60,20), (110,24), (150,36), (186,20), (40,60), (176,60)]),  # 6 kar taneleri
], adimlar=[[0], [1, 2], [3], [4, 5], [6]])

KIS_PERISI = C([
    ''.join(c(x, y, 3) for x, y in [(20,40), (40,160), (170,30), (184,140), (30,100)]),  # 0 kar taneleri
    ayna(p('M96,96 C60,60 30,70 34,100 C38,122 70,120 96,110 Z')),  # 1 kanatlar
    p('M80,110 L120,110 L136,170 L64,170 Z'),  # 2 etek
    p('M86,94 L114,94 L118,112 L82,112 Z'),  # 3 üst
    c(100,74,16),  # 4 baş
    cokgen([(86,60), (90,48), (96,58), (100,44), (104,58), (110,48), (114,60)]),  # 5 taç
    nokta(94,74,3) + nokta(106,74,3) + cizgi('M95,82 Q100,86 105,82') + cizgi('M120,104 L150,80') + cokgen(yildiz(154,76,8,3)),  # 6 yüz, asa
    ayna(cizgi('M86,170 L84,186 M114,170 L116,186')),  # 7 bacaklar
], adimlar=[[2, 3], [4, 5], [1], [6], [7, 0]])

# ================= Taşıtlar =================

POLIS_HELIKOPTERI = C([
    ayna(e(40,40,16,8)),  # 0 bulutlar
    cizgi('M20,60 L180,60') + r(94,58,12,14,2),  # 1 pervane
    ayna(cizgi('M70,160 L60,176 M130,160 L140,176')) + cizgi('M44,176 L156,176'),  # 2 kızaklar
    p('M50,110 C50,80 150,80 150,110 L150,140 C150,160 50,160 50,140 Z'),  # 3 gövde
    p('M62,110 C62,92 138,92 138,110 Z'),  # 4 ön cam
    r(60,124,80,14,3),  # 5 şerit
    ayna(c(80,132,3)) + r(92,72,16,8,3),  # 6 şerit yıldızları, tepe lambası
], adimlar=[[3], [1], [4, 5], [2], [6, 0]])

TAHTA_ARABA = C([
    cizgi('M0,180 C60,172 140,168 200,160'),  # 0 yokuş
    c(50,166,16) + c(150,158,16),  # 1 tekerler
    p('M28,150 L172,140 L176,124 L30,132 Z'),  # 2 tahta gövde
    cizgi('M60,138 L60,148 M100,136 L100,146 M140,132 L140,142'),  # 3 tahta çizgileri
    p('M80,130 C80,104 116,104 116,128 Z') + c(98,96,13),  # 4 sürücü çocuk
    p('M86,92 C86,78 112,78 112,92 Z') + r(84,90,30,5,2),  # 5 kask
    cizgi('M112,118 L150,112') + e(154,112,6,8),  # 6 kol, direksiyon
], adimlar=[[2], [1], [4, 5], [6], [3, 0]])

BUZ_PISTI_ARACI = C([
    e(100,178,96,12),  # 0 buz pisti
    c(56,164,14) + c(146,164,14),  # 1 tekerler
    r(30,110,150,52,6),  # 2 gövde
    r(110,70,50,42,4),  # 3 kabin
    r(118,78,34,24,2),  # 4 cam
    p('M30,140 L12,150 L12,166 L40,162 Z'),  # 5 arka kazıyıcı
    cizgi('M40,124 L100,124 M40,136 L100,136') + c(70,130,6),  # 6 yan yazı çizgileri
], adimlar=[[2], [3, 4], [1], [5], [6, 0]])

ASFALT_MAKINESI = C([
    p('M0,170 L200,170 L200,200 L0,200 Z'),  # 0 yol
    r(14,140,60,30,15),  # 1 ön silindir
    r(60,96,110,50,5),  # 2 gövde
    r(110,52,40,44,3) + r(116,60,28,20,2),  # 3 kabin, cam
    c(150,158,14),  # 4 arka teker
    cizgi('M90,96 L90,70 M84,70 L96,70') + c(90,62,6),  # 5 uyarı lambası
    cizgi('M70,120 L100,120 M70,130 L100,130'),  # 6 ızgara
], adimlar=[[2], [3], [1, 4], [5], [6, 0]])

CEKCEK = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    c(80,170,14) + c(150,170,14),  # 1 tekerler
    r(60,130,110,32,4),  # 2 kasa
    c(84,116,14) + c(110,112,16) + c(140,118,12),  # 3 içindeki toplar ve oyuncaklar
    cizgi('M60,146 L20,120') + e(16,118,8,5),  # 4 kol
    cizgi('M70,140 L70,156 M100,140 L100,156 M130,140 L130,156 M160,140 L160,156'),  # 5 tahta çizgileri
], adimlar=[[2], [1], [4], [3], [5, 0]])

DONDURMA_BISIKLETI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    c(40,166,18) + c(160,166,18),  # 1 tekerler
    r(20,100,80,56,4),  # 2 dondurma kasası
    p('M14,100 C30,70 90,70 106,100 Z'),  # 3 şemsiye
    cizgi('M100,140 L130,140 L160,166 M130,140 L120,110 L136,104'),  # 4 kadro, gidon
    e(124,108,10,5),  # 5 sele
    p('M50,122 L60,146 L70,122 Z') + c(60,116,8),  # 6 kasadaki dondurma resmi
], adimlar=[[2], [3], [1, 4], [5], [6, 0]])

ITFAIYE_MOTORU = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    c(44,164,20) + c(156,164,20) + c(44,164,8) + c(156,164,8),  # 1 tekerler
    p('M40,140 C60,110 130,110 160,140 Z'),  # 2 gövde
    r(56,118,60,22,4),  # 3 su tankı
    cizgi('M150,128 L162,96 M154,96 L172,96'),  # 4 gidon
    r(70,96,30,18,3) + c(85,88,7),  # 5 sirenler
    c(64,129,6) + cizgi('M110,129 L150,129'),  # 6 hortum makarası
], adimlar=[[2], [1], [3, 4], [5], [6, 0]])

LUNAPARK_TRENI = C([
    cizgi('M0,172 C50,172 56,70 100,70 C144,70 150,172 200,172'),  # 0 ray
    cizgi('M30,160 L30,196 M60,110 L60,196 M100,70 L100,196 M140,110 L140,196 M170,160 L170,196 M60,140 L140,140'),  # 1 direkler
    r(102,42,40,24,5) + c(114,68,5) + c(132,68,5),  # 2 ön vagon
    r(58,42,40,24,5) + c(70,68,5) + c(88,68,5),  # 3 arka vagon
    c(78,34,8) + c(122,34,8),  # 4 yolcu başları
    cizgi('M72,28 l-8,-14 M84,28 l6,-14 M116,28 l-6,-14 M128,28 l8,-14'),  # 5 havaya kalkan kollar
], adimlar=[[0], [1], [2, 3], [4], [5]])

MADEN_ARABASI = C([
    cizgi('M0,176 L200,176 M0,186 L200,186') + ''.join(cizgi(f'M{x},172 L{x},190') for x in range(10, 200, 30)),  # 0 ray, traversler
    c(66,166,12) + c(134,166,12),  # 1 tekerler
    p('M40,110 L160,110 L148,160 L52,160 Z'),  # 2 vagon
    ''.join(c(x, y, 9) for x, y in [(66,104), (88,98), (110,100), (132,104), (98,88)]),  # 3 taşlar
    cokgen([(112,90), (120,76), (128,90), (120,100)]),  # 4 parlak taş
    cizgi('M60,130 L140,130'),  # 5 kasa çizgisi
    p('M150,60 L170,40 L174,44 L156,64 Z') + cizgi('M156,64 L140,90'),  # 6 kazma
], adimlar=[[2], [1], [3, 4], [5], [6, 0]])

MERDIVEN_ARACI = C([
    cizgi('M0,186 L200,186'),  # 0 apron
    c(40,170,14) + c(140,170,14),  # 1 tekerler
    r(14,134,150,30,5),  # 2 şasi
    r(20,96,40,40,4) + r(26,102,28,20,2),  # 3 kabin, cam
    p('M70,134 L170,40 L186,40 L186,52 L90,134 Z'),  # 4 merdiven
    cizgi('M100,124 L110,124 M120,106 L130,106 M140,88 L150,88 M160,70 L170,70') + cizgi('M80,120 L176,30'),  # 5 basamaklar, korkuluk
    p('M190,10 L190,60 L200,60 L200,10 Z'),  # 6 uçak kapısı ucu
], adimlar=[[2, 3], [1], [4], [5], [6, 0]])

# ================= Meyve ve sebze =================

MUZ_SALKIMI = C([
    cizgi('M100,10 L100,40'),  # 0 sap
    c(100,44,7),  # 1 sap ucu
    ''.join(p(f'M100,48 C{100 + dx},70 {100 + dx * 1.4},120 {100 + dx * 1.2},160 C{100 + dx * 0.9},150 {100 + dx * 0.5},110 100,60 Z')
            for dx in (-60, -30, 30, 60)),  # 2 yan muzlar
    p('M100,48 C110,90 110,140 104,176 C96,150 92,100 100,48 Z'),  # 3 orta muz
    cizgi('M70,110 C72,120 74,128 74,136 M130,110 C128,120 126,128 126,136'),  # 4 muz çizgileri
], adimlar=[[0, 1], [3], [2], [4]])

KARPUZ_DILIMI = C([
    e(100,180,80,8),  # 0 tabak
    p('M20,90 L180,90 C180,150 140,176 100,176 C60,176 20,150 20,90 Z'),  # 1 kabuk
    p('M30,90 L170,90 C170,140 136,166 100,166 C64,166 30,140 30,90 Z'),  # 2 açık şerit
    p('M38,90 L162,90 C162,132 132,156 100,156 C68,156 38,132 38,90 Z'),  # 3 kırmızı iç
    ''.join(e(x, y, 3, 5, 0, 'currentColor') for x, y in [(70,106), (100,112), (130,106), (86,130), (114,130), (100,146)]),  # 4 çekirdekler
], adimlar=[[1], [2], [3], [4, 0]])

ELMA_SEPETI = C([
    p('M30,120 L170,120 L156,186 L44,186 Z'),  # 0 sepet
    ayna(c(64,104,20)) + c(100,96,22),  # 1 elmalar
    ayna(cizgi('M64,84 L66,74')) + cizgi('M100,74 L102,64') + e(112,66,10,5,-20),  # 2 saplar, yaprak
    cizgi('M30,120 C30,40 170,40 170,120'),  # 3 sap (tutamak)
    ayna(cizgi('M50,140 L150,140 M54,160 L146,160')) + ayna(cizgi('M70,120 L72,186 M100,120 L100,186')),  # 4 örgü
], adimlar=[[0], [3], [1], [2], [4]])

ARMUT_AGACI = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    p('M90,190 L94,120 L106,120 L110,190 Z') + cizgi('M100,140 L70,120 M100,130 L130,110'),  # 1 gövde, dallar
    p('M40,110 C20,60 60,20 100,26 C150,20 186,70 160,112 C140,136 60,136 40,110 Z'),  # 2 taç
    ''.join(p(f'M{x},{y - 10} C{x + 6},{y - 10} {x + 4},{y - 2} {x + 9},{y + 6} C{x + 8},{y + 14} {x - 8},{y + 14} {x - 9},{y + 6} C{x - 4},{y - 2} {x - 6},{y - 10} {x},{y - 10} Z')
            for x, y in [(70,70), (100,56), (130,72), (84,100), (120,100)]),  # 3 armutlar
    p('M150,190 L150,170 C150,160 170,160 170,170 L170,190 Z'),  # 4 sepet
], adimlar=[[1], [2], [3], [4, 0]])

PORTAKAL_AGACI = C([
    p('M60,160 L140,160 L132,196 L68,196 Z') + r(54,152,92,10,3),  # 0 saksı
    p('M96,152 L98,100 L102,100 L104,152 Z'),  # 1 gövde
    c(100,70,52),  # 2 yuvarlak taç
    ''.join(c(x, y, 9) for x, y in [(76,56), (112,46), (128,82), (88,90), (100,66)]),  # 3 portakallar
    ''.join(e(x, y, 7, 4, a) for x, y, a in [(60,80,-30), (140,60,30), (96,30,0)]),  # 4 yapraklar
], adimlar=[[0], [1], [2], [3], [4]])

KIRAZ_DALI = C([
    cizgi('M10,30 C60,40 140,40 190,30'),  # 0 dal
    ayna(e(44,44,14,6,20)) + e(100,46,14,6,0),  # 1 yapraklar
    ayna(cizgi('M70,40 L60,110 M70,40 L84,116')) + cizgi('M100,40 L100,140'),  # 2 saplar
    ayna(c(60,120,13) + c(84,126,13)) + c(100,150,14),  # 3 kirazlar
    ayna(e(56,114,3,5,-30)) + e(96,144,3,5,-30),  # 4 parıltılar
], adimlar=[[0], [1], [2], [3], [4]])

HAVUC_TARLASI = C([
    p('M0,110 L200,110 L200,200 L0,200 Z'),  # 0 toprak
    cizgi('M0,150 L200,150 M0,180 L200,180'),  # 1 sıralar
    ''.join(p(f'M{x - 10},{y} L{x + 10},{y} L{x},{y + 30} Z') for x, y in [(40,120), (100,124), (160,120)]),  # 2 havuç uçları
    ''.join(p(f'M{x},{y} C{x - 20},{y - 30} {x - 10},{y - 50} {x},{y - 40} C{x + 10},{y - 50} {x + 20},{y - 30} {x},{y} Z')
            for x, y in [(40,120), (100,124), (160,120), (70,112), (130,112)]),  # 3 yapraklar
    cizgi('M36,130 l6,0 M96,136 l6,0 M156,130 l6,0'),  # 4 havuç çizgileri
    c(30,40,14) + e(150,40,24,10),  # 5 güneş, bulut
], adimlar=[[0, 1], [2], [3], [4], [5]])

BIBER_DIZISI = C([
    cizgi('M100,4 L100,190'),  # 0 ip
    c(100,10,6),  # 1 askı
    ''.join(p(f'M100,{y} C{100 + s * 40},{y + 6} {100 + s * 50},{y + 24} {100 + s * 56},{y + 36} C{100 + s * 36},{y + 32} {100 + s * 16},{y + 20} 100,{y + 12} Z')
            for y, s in [(24,1), (40,-1), (60,1), (78,-1), (98,1), (116,-1), (136,1), (154,-1)]),  # 2 biberler
    ''.join(e(100, y + 6, 5, 4) for y in (24, 60, 98, 136)),  # 3 sap düğümleri
], adimlar=[[0, 1], [2], [3]])

KABAK_ARABASI = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    c(50,166,18) + c(150,166,18) + c(50,166,6) + c(150,166,6),  # 1 tekerler
    p('M30,130 C20,60 180,60 170,130 C160,160 40,160 30,130 Z'),  # 2 kabak gövde
    cizgi('M70,70 C60,100 60,130 70,152 M130,70 C140,100 140,130 130,152 M100,62 L100,156'),  # 3 kabak dilimleri
    r(84,96,32,36,14),  # 4 kapı penceresi
    cizgi('M100,62 C100,48 110,40 120,38') + e(126,44,12,6,20),  # 5 sap, yaprak
], adimlar=[[2], [3], [1], [4], [5, 0]])

TROPIK_MEYVELER = C([
    e(100,180,90,12),  # 0 tabak
    p('M120,170 C100,130 110,80 140,70 C170,80 180,130 160,170 Z') + cizgi('M130,90 L150,110 M126,110 L156,140 M150,90 L130,110 M154,110 L124,140'),  # 1 ananas
    p('M140,72 L128,40 L142,56 L146,30 L152,56 L166,40 L156,72 Z'),  # 2 ananas yaprakları
    e(70,150,40,22,-10),  # 3 mango
    c(40,166,16) + c(40,166,10),  # 4 kivi dilimi
    ''.join(nokta(40 + 6 * math.cos(math.radians(a)), 166 + 6 * math.sin(math.radians(a)), 1.5) for a in range(0, 360, 45)),  # 5 kivi çekirdekleri
], adimlar=[[0], [1, 2], [3], [4, 5]])

# ================= Dinozorlar =================

PALYACO_DINOZOR = C([
    ''.join(c(x, y, 10) + cizgi(f'M{x},{y + 10} L{x + 4},{y + 40}') for x, y in [(20,30), (40,16), (60,34)]),  # 0 balonlar
    *_d(14,36,0.76, ek_sonra=[cokgen([(118,48), (136,12), (150,46)]) + c(136,10,5),
                              c(158,64,7), p('M86,112 C96,104 112,104 120,112 L104,124 Z')]),  # 1–9 dinozor, külah, kırmızı burun, papyon
    r(0,190,200,6,2),  # 10 zemin
])

DIS_HEKIMI_DINOZOR = C([
    p('M150,40 C150,20 190,20 190,40 C190,70 180,90 174,90 L170,70 L166,90 C160,90 150,70 150,40 Z'),  # 0 kocaman diş
    *_d(-4,40,0.74, ek_sonra=[r(118,40,30,8,3) + c(133,36,6), rr(118,110,40,8,3,-30) + c(158,96,5)]),  # 1–8 dinozor, alın aynası, diş fırçası
    r(0,190,200,6,2),  # 9 zemin
])

OTOBUS_SOFORU_DINOZOR = C([
    r(8,60,186,110,10),  # 0 otobüs gövdesi
    r(20,72,60,50,4) + r(150,72,34,40,4),  # 1 camlar
    c(50,172,16) + c(160,172,16),  # 2 tekerler
    *_d(70,40,0.62, ek_sonra=[p('M112,52 C112,36 156,36 156,52 Z') + r(108,50,52,6,2)]),  # 3–9 dinozor, kasket
    c(110,130,14) + c(110,130,4),  # 10 direksiyon
])

KASIYER_DINOZOR = C([
    r(100,120,96,70,4),  # 0 tezgâh
    r(120,84,56,36,3) + r(128,90,40,14,2) + cizgi('M130,112 l8,0 M146,112 l8,0 M162,112 l6,0'),  # 1 yazar kasa
    *_d(-6,36,0.72, ek_sonra=[r(110,104,26,20,3)]),  # 2–8 dinozor, kutu
    r(0,190,200,6,2),  # 9 zemin
    p('M118,150 L170,150 L166,176 L122,176 Z') + cizgi('M118,150 C120,140 130,136 140,140'),  # 10 alışveriş sepeti
])

BALON_SATICI_DINOZOR = C([
    ''.join(cizgi(f'M150,150 L{x},{y + 18}') for x, y in [(130,30), (160,20), (186,40), (140,64), (176,72)]),  # 0 ipler
    ''.join(e(x, y, 12, 16) for x, y in [(130,30), (160,20), (186,40), (140,64), (176,72)]),  # 1 balonlar
    *_d(-6,40,0.74),  # 2–7 dinozor
    r(0,190,200,6,2),  # 8 zemin
])

KOPEK_GEZDIREN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 yol
    *_d(30,30,0.72, True),  # 1–6 dinozor
    cizgi('M90,120 C70,130 60,140 50,150'),  # 7 tasma ipi
    e(36,160,22,12) + c(18,146,10) + r(20,168,6,18,2) + r(48,168,6,18,2) + cizgi('M58,156 L68,146'),  # 8 köpek
    nokta(14,144,2.5) + p('M12,138 L8,128 L18,136 Z'),  # 9 köpek yüzü, kulak
])

KAYIKCI_DINOZOR = C([
    deniz(160, 6),  # 0 deniz
    *_d(10,10,0.7),  # 1–6 dinozor
    p('M10,150 L190,150 C180,176 30,176 10,150 Z'),  # 7 kayık
    cizgi('M140,110 L196,176') + e(194,176,6,12,-40),  # 8 kürek
])

DANS_EDEN_DINOZOR = C([
    r(0,186,200,10,2),  # 0 pist
    ''.join(cizgi(f'M{x},186 L{x},196') for x in range(20, 200, 30)),  # 1 pist çizgileri
    *_d(24,24,0.8, True, ek_sonra=[p('M60,112 C70,100 110,100 130,112 L130,130 C110,140 70,140 60,130 Z')]),  # 2–8 dinozor, etek
    c(30,30,14) + cizgi('M30,16 L30,8 M16,30 L8,30 M44,30 L52,30') + c(30,30,5),  # 9 disko topu
    cizgi('M150,30 l0,-14 l10,4 M150,30 a4,3 0 1 1 -1,0 M176,50 l0,-14 l10,4 M176,50 a4,3 0 1 1 -1,0'),  # 10 notalar
])

ECZACI_DINOZOR = C([
    r(110,20,86,170,4) + cizgi('M110,70 L196,70 M110,120 L196,120'),  # 0 raf
    ''.join(r(x, y, 14, 22, 3) for x, y in [(118,46), (140,46), (166,46), (124,96), (150,96), (172,96)]),  # 1 şişeler
    *_d(-4,40,0.72, ek_sonra=[r(118,108,30,20,3) + cizgi('M133,112 L133,124 M127,118 L139,118')]),  # 2–8 dinozor, ilaç kutusu
    r(0,190,110,6,2),  # 9 zemin
])

GERI_DONUSUMCU_DINOZOR = C([
    r(140,110,50,80,4) + p('M136,104 L194,104 L190,112 L140,112 Z'),  # 0 geri dönüşüm kutusu
    cizgi('M156,140 L166,124 L176,140 Z M160,160 L172,160'),  # 1 üçgen ok işareti
    *_d(-4,36,0.76, ek_sonra=[p('M112,108 L132,108 L136,132 L108,132 Z') + c(122,100,6)]),  # 2–8 dinozor, şişe
    r(0,190,200,6,2),  # 9 zemin
])

# ================= Çiçekler =================

INCI_CICEGI = C([
    cizgi('M4,192 L196,192'),  # 0 toprak
    p('M60,192 C30,140 40,80 70,40 C76,100 80,150 80,192 Z') + p('M140,192 C170,140 160,80 130,50 C124,110 120,150 120,192 Z'),  # 1 büyük yapraklar
    cizgi('M100,192 C100,140 110,80 140,40'),  # 2 eğik sap
    ''.join(cizgi(f'M{x},{y} l0,8') + p(f'M{x - 9},{y + 20} C{x - 9},{y + 4} {x + 9},{y + 4} {x + 9},{y + 20} L{x + 5},{y + 16} L{x},{y + 20} L{x - 5},{y + 16} Z')
            for x, y in [(104,120), (110,96), (120,74), (132,56)]),  # 3 çan çiçekler
], adimlar=[[0], [1], [2], [3]])

AKASMA = C([
    p('M40,190 L160,190 L150,160 L50,160 Z') + cizgi('M60,160 L60,20 M100,160 L100,20 M140,160 L140,20 M60,60 L140,60 M60,110 L140,110'),  # 0 kafes
    cizgi('M80,160 C60,130 120,110 90,80 C70,60 120,40 110,20'),  # 1 sarılan sap
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 6, lambda a: p('M0,0 L-8,-20 L0,-26 L8,-20 Z')) + c(0, 0, 5), s)
            for x, y, s in [(80,130,1.0), (114,96,1.1), (78,62,0.9), (124,34,0.9)]),  # 2 altı yapraklı çiçekler
    ''.join(e(x, y, 8, 4, a) for x, y, a in [(94,150,-30), (104,112,30), (96,74,-30), (100,44,30)]),  # 3 yapraklar
], adimlar=[[0], [1], [3], [2]])

FUNDA = C([
    ayna(p('M30,192 C30,160 60,150 70,170 C80,150 100,150 100,170 L100,192 Z')),  # 0 çalı tabanı
    ayna(cizgi('M50,180 L40,90 M76,176 L74,60')) + cizgi('M100,176 L100,40'),  # 1 dallar
    ''.join(c(x + (5 if k % 2 else -5), y + k * 10, 4.5) for x, y in [(40,90), (74,60), (100,40), (126,60), (160,90)] for k in range(8)),  # 2 minik çiçek tomurcukları
], adimlar=[[0], [1], [2]])

AYCICEGI_TARLASI = C([
    p('M0,150 C60,140 140,144 200,136 L200,200 L0,200 Z'),  # 0 tarla
    cizgi('M0,170 L200,160 M0,188 L200,178'),  # 1 sıralar
    cizgi('M40,150 L40,80 M100,146 L100,60 M160,140 L160,84'),  # 2 saplar
    ''.join(e(x, y, 12, 6, a) for x, y, a in [(30,120,30), (110,110,-30), (150,120,30), (88,100,30)]),  # 3 yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 14, lambda a: e(0, -20, 5, 9)), s) for x, y, s in [(40,64,0.9), (100,42,1.0), (160,68,0.9)]),  # 4 taç yapraklar
    ''.join(c(x, y, 12 * s) for x, y, s in [(40,64,0.9), (100,42,1.0), (160,68,0.9)]),  # 5 göbekler
    c(186,20,8),  # 6 güneş
], adimlar=[[0, 1], [2, 3], [4], [5], [6]])

GELINCIK_TARLASI = C([
    p('M0,140 C60,130 140,136 200,128 L200,200 L0,200 Z'),  # 0 çayır
    ''.join(cizgi(f'M{x},{y + 50} C{x - 4},{y + 30} {x + 4},{y + 20} {x},{y}') for x, y in [(30,100), (70,80), (110,96), (150,76), (180,104)]),  # 1 saplar
    ''.join(p(f'M{x},{y} C{x - 24},{y - 4} {x - 20},{y - 30} {x},{y - 22} C{x + 20},{y - 30} {x + 24},{y - 4} {x},{y} Z')
            for x, y in [(30,100), (70,80), (110,96), (150,76), (180,104)]),  # 2 gelincikler
    ''.join(c(x, y - 12, 4, 'currentColor') for x, y in [(30,100), (70,80), (110,96), (150,76), (180,104)]),  # 3 siyah göbekler
    cizgi('M10,190 l-4,-14 M50,194 l4,-14 M130,192 l-4,-14 M176,194 l4,-14'),  # 4 otlar
    e(50,30,26,10) + e(150,24,22,9),  # 5 bulutlar
], adimlar=[[0], [1], [2], [3, 4], [5]])

CICEKLI_ARABA = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    c(50,166,18) + c(150,166,18) + c(50,166,7) + c(150,166,7),  # 1 tekerler
    p('M14,160 L14,126 C30,120 40,100 60,96 L140,96 C160,100 170,120 186,126 L186,160 Z'),  # 2 gövde
    r(62,104,34,22,3) + r(104,104,34,22,3),  # 3 camlar
    cicek5(60,142,1.2) + cicek5(100,140,1.0) + cicek5(140,142,1.2),  # 4 çiçek desenleri
    cicek5(80,80,0.9) + cicek5(120,80,0.9) + r(66,88,68,8,3),  # 5 tavandaki çiçekler
], adimlar=[[2], [1], [3], [4], [5, 0]])

CICEKLI_AYAKKABI = C([
    cizgi('M0,184 L200,184'),  # 0 yer
    p('M20,170 L20,120 C40,110 70,110 90,130 L160,140 C186,146 190,170 180,176 L24,176 Z'),  # 1 ayakkabı
    r(16,170,170,10,4),  # 2 taban
    cizgi('M50,120 L74,140 M60,116 L84,136') + p('M70,112 C60,100 80,96 80,110 C90,98 100,108 84,116 Z'),  # 3 bağcık, fiyonk
    cicek5(120,154,1.0) + cicek5(150,158,0.8) + cicek5(46,148,0.8),  # 4 çiçekler
], adimlar=[[1], [2], [3], [4, 0]])

CICEKLI_MEKTUP = C([
    r(20,60,160,110,3),  # 0 zarf
    cizgi('M20,60 L100,120 L180,60 M20,170 L80,110 M180,170 L120,110'),  # 1 zarf çizgileri
    c(100,120,14),  # 2 kalp mühür
    cicek5(40,50,1.4) + cicek5(160,48,1.4) + cicek5(100,40,1.1),  # 3 üstteki çiçekler
    cizgi('M40,64 C50,80 60,90 70,92 M160,62 C150,80 140,90 130,92'),  # 4 saplar
    p('M100,126 C92,118 92,110 100,114 C108,110 108,118 100,126 Z'),  # 5 kalp
], adimlar=[[0], [1], [2, 5], [3, 4]])

CICEKLI_ELBISE = C([
    cizgi('M100,10 L100,30') + cizgi('M70,30 L130,30'),  # 0 askı
    ayna(p('M76,30 L70,50 L88,56 Z')),  # 1 kollar
    p('M78,36 L122,36 L118,90 L82,90 Z'),  # 2 üst
    p('M82,90 L118,90 L160,186 L40,186 Z'),  # 3 etek
    r(80,86,40,10,4),  # 4 kemer
    ayna(cicek5(70,150,1.0) + cicek5(84,120,0.8)) + cicek5(100,160,1.0),  # 5 etek çiçekleri
    cicek5(100,60,0.9),  # 6 göğüs çiçeği
], adimlar=[[0, 2], [1], [3], [4], [5, 6]])

CICEKLI_FENER = C([
    cizgi('M100,4 L100,24'),  # 0 askı ipi
    r(80,24,40,10,3) + r(80,176,40,10,3),  # 1 kapaklar
    p('M80,34 C40,60 40,150 80,176 L120,176 C160,150 160,60 120,34 Z'),  # 2 kâğıt fener
    cizgi('M100,34 L100,176 M70,40 C56,80 56,130 70,170 M130,40 C144,80 144,130 130,170'),  # 3 dilimler
    cicek5(80,96,1.0) + cicek5(120,120,1.0) + cicek5(96,146,0.8),  # 4 çiçekler
    cizgi('M100,186 L100,196 M92,196 L108,196'),  # 5 püskül
], adimlar=[[2], [1, 0], [3], [4, 5]])

YENI = {
    'kokarca': KOKARCA, 'manda': MANDA, 'kumru': KUMRU, 'saksagan': SAKSAGAN, 'kilic-baligi': KILIC_BALIGI,
    'yak': YAK, 'civciv': CIVCIV, 'kuzu': KUZU, 'kangal-kopegi': KANGAL_KOPEGI, 'cakal': CAKAL,
    'kizakli-kopek': KIZAKLI_KOPEK, 'yilbasi-pazari': YILBASI_PAZARI, 'karli-tren': KARLI_TREN,
    'kardan-dinozor': KARDAN_DINOZOR, 'kayak-evi': KAYAK_EVI, 'kar-kureyen-cocuk': KAR_KUREYEN_COCUK,
    'yilbasi-feneri': YILBASI_FENERI, 'kardan-kaplumbaga': KARDAN_KAPLUMBAGA, 'karli-koy': KARLI_KOY,
    'kis-perisi': KIS_PERISI,
    'polis-helikopteri': POLIS_HELIKOPTERI, 'tahta-araba': TAHTA_ARABA, 'buz-pisti-araci': BUZ_PISTI_ARACI,
    'asfalt-makinesi': ASFALT_MAKINESI, 'cekcek': CEKCEK, 'dondurma-bisikleti': DONDURMA_BISIKLETI,
    'itfaiye-motoru': ITFAIYE_MOTORU, 'lunapark-treni': LUNAPARK_TRENI, 'maden-arabasi': MADEN_ARABASI, 'merdiven-araci': MERDIVEN_ARACI,
    'muz-salkimi': MUZ_SALKIMI,
    'karpuz-dilimi': KARPUZ_DILIMI, 'elma-sepeti': ELMA_SEPETI, 'armut-agaci': ARMUT_AGACI,
    'portakal-agaci': PORTAKAL_AGACI, 'kiraz-dali': KIRAZ_DALI, 'havuc-tarlasi': HAVUC_TARLASI,
    'biber-dizisi': BIBER_DIZISI, 'kabak-arabasi': KABAK_ARABASI, 'tropik-meyveler': TROPIK_MEYVELER,
    'palyaco-dinozor': PALYACO_DINOZOR, 'dis-hekimi-dinozor': DIS_HEKIMI_DINOZOR,
    'otobus-soforu-dinozor': OTOBUS_SOFORU_DINOZOR, 'kasiyer-dinozor': KASIYER_DINOZOR,
    'balon-satici-dinozor': BALON_SATICI_DINOZOR, 'kopek-gezdiren-dinozor': KOPEK_GEZDIREN_DINOZOR,
    'kayikci-dinozor': KAYIKCI_DINOZOR, 'dans-eden-dinozor': DANS_EDEN_DINOZOR, 'eczaci-dinozor': ECZACI_DINOZOR,
    'geri-donusumcu-dinozor': GERI_DONUSUMCU_DINOZOR,
    'inci-cicegi': INCI_CICEGI, 'akasma': AKASMA, 'funda': FUNDA, 'aycicegi-tarlasi': AYCICEGI_TARLASI,
    'gelincik-tarlasi': GELINCIK_TARLASI, 'cicekli-araba': CICEKLI_ARABA, 'cicekli-ayakkabi': CICEKLI_AYAKKABI,
    'cicekli-mektup': CICEKLI_MEKTUP, 'cicekli-elbise': CICEKLI_ELBISE, 'cicekli-fener': CICEKLI_FENER,
}
assert len(YENI) == 60, len(YENI)
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
