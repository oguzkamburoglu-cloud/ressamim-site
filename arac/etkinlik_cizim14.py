"""Parti 14 (17 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (ari-kovani, istiridye, elma-sekeri, karli-posta-kutusu, tren-istasyonu,
havaalani-otobusu, meyve-kasesi, limonata-standi, cicekli-mum, cicekli-cerceve) x=100’e göre simetrik çizildi.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim13  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import ters
from etkinlik_cizim9 import _d

# ================= Hayvanlar =================

FIL_YAVRUSU = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    cizgi('M150,110 C160,116 164,128 160,138'),  # 1 kuyruk
    r(62,140,20,46,8) + r(88,144,20,42,8) + r(116,144,20,42,8) + r(138,140,20,46,8),  # 2 bacaklar
    e(108,124,50,36),  # 3 gövde
    e(76,82,30,34,-10),  # 4 kulak
    c(58,88,30),  # 5 baş
    p('M36,100 C24,120 26,150 40,160 C46,154 40,140 46,118 Z') + nokta(54,80,4) + cizgi('M60,104 Q66,108 72,104'),  # 6 hortum, göz, ağız
], adimlar=[[3], [5], [4], [6], [2, 1, 0]])

AYI_YAVRUSU = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    e(70,176,18,12) + e(130,176,18,12),  # 1 ayaklar
    e(100,140,46,44),  # 2 gövde
    e(100,148,26,26),  # 3 açık karın
    ayna(e(56,124,12,22,20)),  # 4 kollar
    c(100,76,36),  # 5 baş
    ayna(c(70,46,12) + c(70,46,6)),  # 6 kulaklar
    e(100,90,14,10) + e(100,86,6,4,0,'currentColor') + ayna(nokta(86,70,4)) + cizgi('M94,98 Q100,102 106,98'),  # 7 burun, yüz
    p('M80,130 C76,150 82,168 100,168 C118,168 124,150 120,130 Z') + r(76,124,48,8,3) + cizgi('M86,146 L114,146'),  # 8 bal kavanozu
    p('M120,126 C130,118 140,124 132,132 C128,140 140,146 134,150'),  # 9 akan bal
], adimlar=[[5], [6, 7], [2, 3], [4, 8, 9], [1, 0]])

ARI_KOVANI = C([
    cizgi('M100,4 L100,22') + cizgi('M20,22 L180,22'),  # 0 dal
    e(100,52,34,20),  # 1 kovan üst
    e(100,80,48,22),  # 2 kovan orta
    e(100,110,56,24),  # 3 kovan alt halka
    e(100,140,48,22),  # 4 kovan alt
    c(100,122,10, 'currentColor'),  # 5 giriş
    ayna(g(40,150, e(0,0,10,7) + e(-4,-8,6,8,-30) + e(4,-8,6,8,30) + cizgi('M-3,-6 L-3,6 M3,-6 L3,6'))),  # 6 arılar
], adimlar=[[0], [1, 2], [3, 4], [5], [6]])

ISTIRIDYE = C([
    p('M0,176 C50,170 150,170 200,176 L200,200 L0,200 Z'),  # 0 kum
    p('M30,140 C30,180 170,180 170,140 Z'),  # 1 alt kabuk
    p('M30,140 C20,80 60,40 100,40 C140,40 180,80 170,140 Z'),  # 2 üst kabuk (açık)
    ayna(cizgi('M100,46 L56,136 M100,46 L76,138')) + cizgi('M100,46 L100,138'),  # 3 kabuk çizgileri
    p('M40,146 C70,136 130,136 160,146 C130,160 70,160 40,146 Z'),  # 4 iç
    c(100,148,12),  # 5 inci
    ayna(e(24,186,8,4)),  # 6 çakıllar
], adimlar=[[1], [2], [3], [4, 5], [0, 6]])

ESEK = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    cizgi('M150,112 C162,120 166,136 160,150') + e(160,154,4,6),  # 1 kuyruk
    r(66,136,12,50,4) + r(86,140,12,46,4) + r(124,140,12,46,4) + r(142,136,12,50,4),  # 2 bacaklar
    e(110,120,48,28),  # 3 gövde
    p('M52,40 L46,8 L62,36 Z') + p('M66,40 L70,8 L76,40 Z'),  # 4 uzun kulaklar
    p('M70,110 C60,90 56,70 56,50 C56,36 76,36 78,50 L84,102 Z'),  # 5 boyun
    e(46,70,16,30,20),  # 6 baş
    nokta(50,52,3.5) + e(36,94,4,3,0,'currentColor') + cizgi('M80,48 L96,96'),  # 7 göz, burun, yele
], adimlar=[[3], [5, 6], [4, 7], [2], [1, 0]])

ORDEK_YAVRUSU = C([
    deniz(150, 5),  # 0 su
    e(110,136,46,24),  # 1 gövde
    p('M140,124 L170,110 L160,132 Z'),  # 2 kuyruk
    p('M96,126 C110,116 136,118 142,132 C126,138 108,136 96,126 Z'),  # 3 kanat
    c(70,100,22),  # 4 baş
    p('M50,100 L30,106 L50,112 Z') + nokta(66,94,3.5),  # 5 gaga, göz
    p('M66,78 C64,68 72,66 74,76 C78,66 86,70 80,80 Z'),  # 6 tüy perçemi
], adimlar=[[1], [4], [5, 6], [2, 3], [0]])

KIRPI_AILESI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    p('M30,180 C30,110 120,110 130,180 Z'),  # 1 anne kirpi dikenli sırt
    ''.join(cizgi(f'M{x},{y} l-6,-12') for x, y in [(50,140), (64,128), (80,122), (96,124), (110,134), (60,160), (80,150), (100,152)]),  # 2 dikenler
    p('M130,180 C130,160 150,150 166,166 L176,178 Z') + nokta(152,162,3) + c(178,178,3),  # 3 anne yüz
    p('M140,120 C140,96 180,96 180,120 Z'),  # 4 yavru sırt
    p('M180,120 C182,110 194,112 198,122 Z') + nokta(186,116,2),  # 5 yavru yüz
    ''.join(cizgi(f'M{x},{y} l-4,-8') for x, y in [(150,108), (160,102), (170,104)]),  # 6 yavru dikenleri
    p('M140,120 L180,120 L176,140 L144,140 Z'),  # 7 yavrunun durduğu taş
], adimlar=[[1, 2], [3], [7, 4], [5, 6], [0]])

YAVRU_KEDI = C([
    r(20,150,160,40,6),  # 0 sepet
    cizgi('M20,166 L180,166 M60,150 L60,190 M100,150 L100,190 M140,150 L140,190'),  # 1 sepet örgüsü
    e(100,140,48,22),  # 2 gövde (sepete giriyor)
    p('M60,130 C40,124 30,104 44,96 C46,110 54,118 66,120 Z'),  # 3 kuyruk
    c(100,100,30),  # 4 baş
    ayna(p('M76,82 L72,56 L92,74 Z')),  # 5 kulaklar
    ayna(nokta(88,98,4)) + cokgen([(96,108), (104,108), (100,113)]) + ayna(cizgi('M86,112 L62,108 M86,116 L64,118')),  # 6 yüz, bıyık
    ayna(e(76,140,10,7)),  # 7 patiler
], adimlar=[[0, 1], [2, 3], [4, 5], [6], [7]])

KAPLUMBAGA_YAVRUSU = C([
    p('M0,170 C50,164 150,164 200,170 L200,200 L0,200 Z'),  # 0 kum
    p('M140,4 C150,30 176,40 196,40 L196,4 Z') + cizgi('M150,6 C160,26 176,34 196,34'),  # 1 köşedeki dalga
    e(76,162,10,6,-20) + e(136,162,10,6,20) + e(70,122,12,6,-30) + e(140,122,12,6,30),  # 2 yüzgeçler
    e(104,140,40,28),  # 3 kabuk
    cokgen([(104,124), (118,134), (112,150), (96,150), (90,134)]) + cizgi('M104,124 L104,112 M118,134 L136,130 M112,150 L122,164 M96,150 L86,164 M90,134 L72,130'),  # 4 kabuk deseni
    c(160,118,16),  # 5 baş
    nokta(166,112,3) + cizgi('M164,124 Q170,126 174,122'),  # 6 yüz
    e(40,180,12,5) + e(60,186,6,3),  # 7 yumurta kabukları
], adimlar=[[3], [4], [5, 6], [2], [0, 1, 7]])

AHTAPOT_YAVRUSU = C([
    deniz(184, 5),  # 0 deniz dibi
    ''.join(p(f'M{x},120 C{x + d},150 {x - d},170 {x + d * 1.4},184 C{x - d * 0.4},178 {x + d * 0.4},150 {x + 8},120 Z')
            for x, d in [(66,-10), (82,-6), (98,4), (114,8), (130,12)]),  # 1 kollar
    e(100,90,42,40),  # 2 baş
    ayna(c(84,88,9) + nokta(86,90,4)),  # 3 gözler
    cizgi('M92,106 Q100,112 108,106') + ayna(e(74,102,6,4)),  # 4 ağız, yanaklar
    c(40,40,6) + c(30,60,4) + c(160,30,5),  # 5 kabarcıklar
], adimlar=[[2], [3, 4], [1], [0, 5]])

# ================= Kış =================

KIZAKLI_AYI = C([
    p('M0,90 L80,180 L0,180 Z') + p('M0,180 L200,180 L200,200 L0,200 Z'),  # 0 karlı yamaç ve zemin
    cizgi('M30,150 L130,150 M24,160 C40,170 130,170 140,156'),  # 1 kızak
    p('M46,150 C40,110 100,100 110,150 Z'),  # 2 ayı gövde
    c(84,96,22),  # 3 baş
    ayna(c(64,78,7)) + c(104,78,7),  # 4 kulaklar
    e(84,104,9,6) + nokta(84,100,3) + nokta(76,90,3) + nokta(92,90,3),  # 5 yüz
    p('M62,112 L106,112 L110,122 L58,122 Z') + p('M100,116 L118,140 L110,144 L96,122 Z'),  # 6 atkı
    ''.join(c(x, y, 3) for x, y in [(150,30), (180,60), (130,70), (170,110), (120,40)]),  # 7 kar
], adimlar=[[2, 3], [4, 5], [6], [1], [0, 7]])

KAYAKCI_PENGUEN = C([
    p('M0,140 L200,190 L200,200 L0,200 Z'),  # 0 yamaç
    cizgi('M30,146 L170,182 M40,140 L180,176'),  # 1 kayaklar
    cizgi('M80,90 L60,160 M132,104 L130,176'),  # 2 batonlar
    e(100,120,28,40,-14),  # 3 gövde
    e(104,126,16,28,-14),  # 4 beyaz karın
    c(92,74,20),  # 5 baş
    cokgen([(110,74), (124,78), (110,82)]) + nokta(98,70,3) + r(78,62,30,8,4),  # 6 gaga, göz, gözlük bandı
    p('M76,58 C76,40 108,40 108,58 Z') + c(92,40,5),  # 7 bere
], adimlar=[[3, 4], [5, 6], [7], [1, 2], [0]])

KARDAN_AT = C([
    p('M0,180 C60,172 140,176 200,170 L200,200 L0,200 Z'),  # 0 kar
    ayna(r(60,140,14,40,5)) + r(118,140,14,40,5),  # 1 bacaklar
    e(100,130,52,26),  # 2 kar gövde
    p('M56,120 C48,90 50,70 60,60 L78,66 C72,84 72,100 78,118 Z'),  # 3 boyun
    e(54,58,26,14,-20),  # 4 baş
    nokta(52,52,3.5) + e(32,66,3,2,0,'currentColor') + cizgi('M66,40 L72,30 M74,44 L82,36 M80,52 L90,46'),  # 5 yüz, dal yele
    p('M150,120 C170,120 186,136 184,156 C176,146 164,136 150,132 Z'),  # 6 dal kuyruk
    p('M56,100 L82,96 L84,106 L58,110 Z') + p('M76,102 L82,126 L74,128 L68,106 Z'),  # 7 atkı
], adimlar=[[2], [3, 4], [5, 7], [1, 6], [0]])

KAR_YAGAN_SEHIR = C([
    p('M0,180 L200,180 L200,200 L0,200 Z'),  # 0 karlı yol
    r(10,80,50,100,2) + r(70,50,60,130,2) + r(140,96,50,84,2),  # 1 binalar
    ''.join(r(x, y, 10, 12, 1) for x in (20, 40) for y in (96, 124, 150))
    + ''.join(r(x, y, 12, 14, 1) for x in (80, 104) for y in (64, 92, 120, 148))
    + ''.join(r(x, y, 10, 12, 1) for x in (150, 172) for y in (110, 140)),  # 2 pencereler
    p('M6,82 C20,74 50,74 64,82 Z') + p('M66,52 C90,44 110,44 134,52 Z') + p('M136,98 C150,90 180,90 194,98 Z'),  # 3 çatılardaki kar
    cizgi('M130,180 L130,150') + e(130,146,8,6),  # 4 sokak lambası
    ''.join(c(x, y, 3) for x, y in [(20,20), (50,40), (110,20), (150,40), (180,20), (170,70), (30,60)]),  # 5 kar taneleri
], adimlar=[[1], [2], [3], [4, 0], [5]])

KIS_PIKNIGI = C([
    p('M0,170 C60,162 140,166 200,160 L200,200 L0,200 Z'),  # 0 kar
    p('M30,150 L170,150 L186,176 L14,176 Z'),  # 1 battaniye
    cizgi('M54,150 L44,176 M100,150 L100,176 M146,150 L156,176 M24,162 L176,162'),  # 2 kareli desen
    r(110,118,40,32,3) + cizgi('M110,118 C110,100 150,100 150,118'),  # 3 sepet
    r(54,118,16,30,3) + cizgi('M70,124 C80,124 80,140 70,140'),  # 4 termos fincan
    e(62,110,12,4) + cizgi('M58,104 q4,-6 0,-12 M66,104 q4,-6 0,-12'),  # 5 buhar
    ayna(g(40,60, daire_etrafi(0, 0, 0, 6, lambda a: cizgi('M0,0 L0,-12')))) + g(100,30, daire_etrafi(0, 0, 0, 6, lambda a: cizgi('M0,0 L0,-10'))),  # 6 kar taneleri
], adimlar=[[1, 2], [3], [4, 5], [0], [6]])

BUZDA_BALIKCI_KEDI = C([
    e(100,170,96,20),  # 0 buz
    e(130,170,20,8),  # 1 buz deliği
    cizgi('M76,120 L150,86 L150,166'),  # 2 olta
    e(150,176,8,4) + p('M150,176 L140,186 L162,186 Z'),  # 3 balık (delikte)
    e(64,140,26,30),  # 4 gövde
    c(64,98,20) + p('M50,86 L46,66 L60,80 Z') + p('M78,86 L82,66 L68,80 Z'),  # 5 baş, kulaklar
    p('M44,92 C44,72 84,72 84,92 Z') + c(64,72,5),  # 6 bere
    nokta(58,100,3) + nokta(70,100,3) + cokgen([(62,106), (66,106), (64,109)]) + cizgi('M40,170 C20,170 16,150 30,146'),  # 7 yüz, kuyruk
], adimlar=[[4, 5], [6, 7], [2], [0, 1, 3]])

KAR_GOZLUKLU_BAYKUS = C([
    cizgi('M0,170 L200,166') + p('M0,166 C40,160 80,162 110,166 L110,172 L0,174 Z'),  # 0 karlı dal
    e(100,120,40,48),  # 1 gövde
    e(100,134,24,28),  # 2 karın
    ayna(p('M62,100 C50,120 54,150 66,160 Z')),  # 3 kanatlar
    ayna(p('M70,72 L66,52 L82,68 Z')),  # 4 kulak tüyleri
    r(66,78,68,24,10) + cizgi('M100,82 L100,98'),  # 5 kar gözlüğü
    ayna(c(84,90,8)) + cokgen([(96,108), (104,108), (100,116)]),  # 6 camlar, gaga
    ayna(cizgi('M88,166 l-4,6 M92,166 l0,7 M112,166 l4,6 M108,166 l0,7')),  # 7 pençeler
], adimlar=[[1, 2], [3, 4], [5, 6], [7, 0]])

ELMA_SEKERI = C([
    ayna(c(40,40,4) + c(30,120,3)),  # 0 kar taneleri
    r(96,120,8,70,3),  # 1 çubuk
    c(100,96,44),  # 2 elma
    p('M58,104 C70,128 130,128 142,104 C142,116 128,140 100,140 C72,140 58,116 58,104 Z'),  # 3 şeker kaplaması damlası
    cizgi('M100,52 C100,40 106,34 112,32') + e(120,40,12,6,20),  # 4 sap, yaprak
    ayna(e(78,82,8,12,-20)),  # 5 parıltı
    ayna(cizgi('M86,160 L114,180')) + r(84,150,32,10,4),  # 6 fiyonk
], adimlar=[[2], [3], [4, 5], [1, 6], [0]])

KARTOPU_YAPAN_COCUK = C([
    p('M0,172 C60,164 140,168 200,162 L200,200 L0,200 Z'),  # 0 kar
    c(146,152,26),  # 1 büyük kartopu
    cizgi('M130,140 C140,134 156,134 166,144'),  # 2 kartopu çizgisi
    r(64,150,12,26,3) + r(84,150,12,26,3),  # 3 bacaklar
    p('M56,110 C56,96 104,96 104,110 L106,152 L54,152 Z'),  # 4 mont
    c(80,84,16),  # 5 baş
    p('M64,78 C64,60 96,60 96,78 Z') + c(80,60,5),  # 6 bere
    nokta(74,86,3) + nokta(86,86,3) + cizgi('M74,94 Q80,98 86,94') + cizgi('M104,120 L126,140'),  # 7 yüz, kol
], adimlar=[[4, 5], [6, 7], [3], [1, 2], [0]])

KARLI_POSTA_KUTUSU = C([
    p('M0,180 C60,172 140,172 200,180 L200,200 L0,200 Z'),  # 0 kar
    r(92,110,16,74,2),  # 1 direk
    p('M50,110 L50,70 C50,40 150,40 150,70 L150,110 Z'),  # 2 kutu
    p('M48,66 C50,30 150,30 152,66 C130,56 70,56 48,66 Z'),  # 3 üstündeki kar
    r(80,80,40,10,3),  # 4 mektup yarığı
    cokgen(yildiz(100,100,8,3)),  # 5 yıldız
    ayna(c(30,40,4) + c(20,100,3)) + c(100,20,3),  # 6 kar taneleri
], adimlar=[[2], [3], [4, 5], [1, 0], [6]])

# ================= Taşıtlar =================

SIRK_TRENI = C([
    cizgi('M0,176 L200,176'),  # 0 ray
    r(130,110,60,56,4) + r(150,80,24,30,3) + r(176,92,10,18,2),  # 1 lokomotif
    r(14,110,100,56,4),  # 2 kafes vagon
    cizgi('M30,110 L30,166 M46,110 L46,166 M82,110 L82,166 M98,110 L98,166'),  # 3 parmaklıklar
    c(64,136,14) + c(54,124,5) + c(74,124,5) + nokta(60,136,2) + nokta(68,136,2),  # 4 içindeki aslan yüzü
    c(36,170,9) + c(92,170,9) + c(146,170,9) + c(176,170,9),  # 5 tekerlekler
    p('M10,110 L64,90 L118,110 Z') + cokgen(yildiz(64,100,6,2.5)),  # 6 vagon çatısı, yıldız
    c(182,76,6) + c(190,62,4),  # 7 duman
], adimlar=[[1], [2, 6], [3, 4], [5, 0], [7]])

POSTA_UCAGI = C([
    ayna(e(36,160,22,9)),  # 0 bulutlar
    p('M30,100 C30,86 150,84 170,96 C180,102 180,110 170,114 C150,120 30,120 30,106 Z'),  # 1 gövde
    p('M90,100 L120,60 L132,60 L114,102 Z') + p('M90,112 L120,150 L132,150 L114,110 Z'),  # 2 kanatlar
    p('M34,100 L20,70 L40,72 L52,98 Z'),  # 3 kuyruk
    c(170,104,6) + cizgi('M176,90 L176,118'),  # 4 pervane
    r(60,96,30,16,2) + cizgi('M60,96 L75,106 L90,96'),  # 5 zarf resmi
    ''.join(r(x, y, 12, 9, 1) + cizgi(f'M{x},{y} L{x + 6},{y + 5} L{x + 12},{y}') for x, y in [(10,40), (40,20), (150,30)]),  # 6 uçuşan mektuplar
], adimlar=[[1], [2, 3], [4], [5], [0, 6]])

KANAL_TEKNESI = C([
    deniz(160, 5),  # 0 kanal suyu
    p('M10,140 L190,140 L180,166 L20,166 Z'),  # 1 tekne gövdesi
    r(30,110,130,30,4),  # 2 kabin
    ''.join(c(x, 125, 6) for x in (50, 76, 102, 128)),  # 3 yuvarlak pencereler
    r(160,120,8,20,2) + c(164,114,6),  # 4 dümen
    ''.join(cicek5(x, 106, 0.6) for x in (44, 70, 96, 122, 148)),  # 5 çatıdaki saksı çiçekleri
    r(10,40,30,120,2) + p('M4,42 L46,42 L25,26 Z'),  # 6 kıyıdaki ev
], adimlar=[[1], [2], [3, 4], [5], [0, 6]])

TREN_ISTASYONU = C([
    cizgi('M0,186 L200,186 M0,194 L200,194'),  # 0 ray
    r(20,90,160,86,2),  # 1 bina
    p('M10,92 L100,40 L190,92 Z'),  # 2 çatı
    c(100,70,14) + cizgi('M100,70 L100,62 M100,70 L106,74'),  # 3 saat
    r(86,128,28,48,2),  # 4 kapı
    ayna(r(36,110,30,24,2)),  # 5 pencereler
    ayna(cizgi('M50,176 L50,150 M44,150 L56,150')) + r(80,96,40,12,2),  # 6 banklar, tabela
], adimlar=[[1, 2], [3], [4, 5], [6], [0]])

HAVAALANI_OTOBUSU = C([
    cizgi('M0,186 L200,186'),  # 0 apron
    ayna(r(30,164,26,22,6)),  # 1 tekerlekler
    r(24,60,152,112,12),  # 2 gövde
    r(36,72,128,50,6),  # 3 ön cam
    cizgi('M100,72 L100,122'),  # 4 cam ortası
    ayna(c(46,146,9)) + r(76,140,48,12,3),  # 5 farlar, ızgara
    r(70,46,60,14,4),  # 6 tabela
], adimlar=[[2], [3, 4], [5], [1, 6], [0]])

ITFAIYE_HELIKOPTERI = C([
    ayna(e(30,180,22,8)) + p('M90,196 C96,170 104,170 110,196 Z'),  # 0 aşağıda ateş ve duman
    cizgi('M10,40 L170,40') + r(84,38,12,12,2),  # 1 pervane
    p('M150,84 L196,76 L196,90 L150,98 Z'),  # 2 kuyruk
    p('M40,90 C40,60 150,60 154,90 L154,104 C150,124 40,124 40,104 Z'),  # 3 gövde
    p('M44,90 C44,70 90,70 92,90 Z'),  # 4 cam
    cizgi('M80,118 L80,140 M70,140 L90,140') + p('M70,140 C70,160 90,160 90,140 Z'),  # 5 su kovası
    r(100,92,40,10,3),  # 6 şerit
    ''.join(e(x, y, 2, 4) for x, y in [(76,166), (84,172), (80,180)]),  # 7 su damlaları
], adimlar=[[3], [1, 2], [4, 6], [5, 7], [0]])

ARAZI_MOTOSIKLETI = C([
    cizgi('M0,176 C40,150 80,180 120,160 C150,146 180,160 200,150'),  # 0 tepeli toprak yol
    c(46,150,22) + c(150,140,22) + c(46,150,8) + c(150,140,8),  # 1 çentikli tekerler
    p('M46,150 L80,110 L130,110 L150,140 L120,140 L96,126 L70,150 Z'),  # 2 gövde
    p('M80,110 L74,96 L110,96 L116,110 Z'),  # 3 sele
    cizgi('M130,110 L140,80 L150,76'),  # 4 gidon
    p('M100,96 C96,70 126,64 132,80 L130,96 Z') + c(124,60,12),  # 5 sürücü
    p('M114,56 C114,40 140,40 138,58 Z') + cizgi('M138,58 L146,60'),  # 6 kask
], adimlar=[[1], [2, 3], [4], [5, 6], [0]])

ILACLAMA_UCAGI = C([
    p('M0,170 L200,170 L200,200 L0,200 Z') + cizgi('M0,182 L200,182 M0,192 L200,192'),  # 0 tarla
    p('M40,84 C40,70 150,70 170,82 C176,88 176,96 166,100 C150,104 40,104 40,94 Z'),  # 1 gövde
    r(60,62,90,8,3) + r(60,102,90,8,3) + cizgi('M80,70 L80,102 M130,70 L130,102'),  # 2 çift kanat
    p('M44,84 L28,60 L46,62 L58,82 Z'),  # 3 kuyruk
    c(170,90,5) + cizgi('M176,74 L176,106'),  # 4 pervane
    ''.join(e(x, 130 + (x % 3) * 6, 3, 6) for x in range(66, 150, 12)),  # 5 püskürtülen su
    c(126,76,8),  # 6 pilot başı
], adimlar=[[1], [2, 3], [4, 6], [5], [0]])

TROLEYBUS = C([
    cizgi('M0,20 L200,20 M0,28 L200,28'),  # 0 teller
    cizgi('M120,60 L150,24 M136,60 L166,28'),  # 1 akım kolları
    cizgi('M0,186 L200,186'),  # 2 yol
    r(14,60,176,110,10),  # 3 gövde
    ''.join(r(x, 74, 28, 34, 3) for x in (26, 62, 98, 134)) + r(166,74,18,50,3),  # 4 pencereler
    c(46,172,14) + c(156,172,14),  # 5 tekerler
    r(26,120,30,44,2) + cizgi('M41,120 L41,164'),  # 6 kapı
], adimlar=[[3], [4, 6], [5, 2], [1, 0]])

EKMEK_KAMYONETI = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    c(50,170,16) + c(156,170,16) + c(50,170,6) + c(156,170,6),  # 1 tekerler
    r(14,80,120,90,6),  # 2 kasa
    p('M134,170 L134,100 L170,100 L190,130 L190,170 Z'),  # 3 kabin
    p('M140,106 L166,106 L180,128 L140,128 Z'),  # 4 cam
    p('M40,130 C40,100 110,100 110,130 Z') + cizgi('M60,108 l6,12 M76,104 l6,12 M92,108 l6,12'),  # 5 ekmek resmi
    e(74,58,40,14) + cizgi('M54,52 l4,-6 M74,48 l4,-6 M94,52 l4,-6'),  # 6 çatıdaki dev ekmek
], adimlar=[[2, 3], [4], [1, 0], [5], [6]])

# ================= Meyve ve sebze =================

INCIR_AGACI = C([
    cizgi('M0,192 L200,192'),  # 0 yer
    p('M90,192 L94,110 L106,110 L110,192 Z') + cizgi('M100,130 L70,104 M100,120 L136,96'),  # 1 gövde, dallar
    ''.join(g(x, y, p('M0,10 C-16,-4 -18,-20 -6,-18 C-6,-30 6,-30 6,-18 C18,-20 16,-4 0,10 Z'), 1.3)
            for x, y in [(60,90), (100,60), (140,86), (80,40), (124,36)]),  # 2 incir yaprakları
    ''.join(p(f'M{x},{y} C{x - 10},{y + 4} {x - 8},{y + 18} {x},{y + 18} C{x + 8},{y + 18} {x + 10},{y + 4} {x},{y} Z')
            for x, y in [(70,110), (114,92), (150,108), (94,84)]),  # 3 incirler
], adimlar=[[1], [2], [3], [0]])

NAR_AGACI = C([
    p('M60,160 L140,160 L132,196 L68,196 Z') + r(54,152,92,10,3),  # 0 saksı
    cizgi('M100,152 L100,90 M100,120 L70,96 M100,110 L132,88'),  # 1 dallar
    ''.join(e(x, y, 8, 4, a) for x, y, a in [(64,90,-30), (78,80,30), (124,82,30), (140,90,-30), (96,70,0), (110,64,20)]),  # 2 yapraklar
    ''.join(c(x, y, 14) + cokgen([(x - 5, y - 13), (x, y - 20), (x + 5, y - 13)]) for x, y in [(66,112), (136,106), (100,96)]),  # 3 narlar
    cizgi('M140,30 C150,20 170,20 180,30') + c(36,34,12),  # 4 kuş, güneş
], adimlar=[[0], [1], [2], [3], [4]])

KAVUN_DILIMI = C([
    e(100,178,84,12),  # 0 tabak
    p('M20,150 C40,100 160,100 180,150 C180,160 20,160 20,150 Z'),  # 1 kabuk
    p('M32,150 C50,112 150,112 168,150 Z'),  # 2 iç
    ''.join(e(x, y, 2, 4, a) for x, y, a in [(80,134,-30), (90,130,-15), (100,128,0), (110,130,15), (120,134,30)]),  # 3 çekirdekler
    cizgi('M30,158 l10,-6 M60,160 l10,-6 M100,160 l10,-6 M140,160 l10,-6'),  # 4 kabuk çizgileri
    e(150,90,22,18) + cizgi('M140,80 C150,90 160,90 166,80 M136,94 L164,94'),  # 5 bütün kavun
], adimlar=[[1], [2], [3, 4], [5, 0]])

UZUM_SEPETI = C([
    p('M30,120 L170,120 L156,186 L44,186 Z'),  # 0 sepet
    cizgi('M36,140 L164,140 M40,160 L160,160 M70,120 L72,186 M100,120 L100,186 M130,120 L128,186'),  # 1 örgü
    ''.join(c(x, y, 8) for x, y in [(60,112), (76,112), (68,100), (124,112), (140,112), (132,100), (92,116), (108,116), (100,104)]),  # 2 üzümler
    cizgi('M68,92 L70,80 M132,92 L134,80') + e(84,80,12,6,-20) + e(148,80,12,6,20),  # 3 saplar, yapraklar
    cizgi('M30,120 C30,40 170,40 170,120'),  # 4 tutamak
], adimlar=[[0], [4], [2], [3, 1]])

ERIK_DALI = C([
    cizgi('M10,40 C60,50 120,40 190,60'),  # 0 dal
    ''.join(e(x, y, 14, 6, a) for x, y, a in [(40,56,30), (100,54,-20), (160,70,30)]),  # 1 yapraklar
    cizgi('M64,46 L62,90 M120,46 L124,96 M146,56 L144,104'),  # 2 saplar
    e(62,102,14,16) + e(124,108,14,16) + e(144,116,14,16),  # 3 erikler
    cizgi('M62,90 L62,116 M124,96 L124,122 M144,104 L144,130'),  # 4 erik çizgileri
    e(56,96,3,5,-30) + e(118,102,3,5,-30) + e(138,110,3,5,-30),  # 5 parıltılar
], adimlar=[[0], [1], [2], [3, 4], [5]])

SEBZE_SANDIGI = C([
    r(20,110,160,76,4),  # 0 sandık
    cizgi('M20,136 L180,136 M20,160 L180,160 M40,110 L40,186 M160,110 L160,186'),  # 1 tahtalar
    c(50,100,20) + cizgi('M40,90 C50,82 60,82 66,90'),  # 2 lahana
    p('M80,110 L96,60 L104,60 L104,110 Z') + cizgi('M96,60 L90,44 M100,60 L100,42 M104,60 L110,44'),  # 3 pırasa
    p('M114,110 L120,70 L134,70 L140,110 Z') + cizgi('M120,70 L114,56 M127,70 L127,54 M134,70 L140,56'),  # 4 havuç demeti
    c(160,98,14) + cizgi('M160,84 L164,74'),  # 5 domates
], adimlar=[[0, 1], [2], [3], [4, 5]])

PAZAR_TEZGAHI = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    r(16,120,168,70,4),  # 1 tezgâh
    cizgi('M24,60 L24,120 M176,60 L176,120'),  # 2 direkler
    p('M10,62 L190,62 L190,40 L10,40 Z') + cizgi('M40,40 L34,62 M70,40 L64,62 M100,40 L94,62 M130,40 L124,62 M160,40 L154,62'),  # 3 tente
    ''.join(c(x, 112, 9) for x in (40, 58, 76)) + ''.join(e(x, 112, 10, 7) for x in (108, 128)) + p('M146,120 L176,120 L166,96 L156,96 Z'),  # 4 ürünler
    r(70,140,60,24,3),  # 5 fiyat tabelası
], adimlar=[[1], [2, 3], [4], [5, 0]])

MEYVE_KASESI = C([
    ayna(e(70,188,20,4)),  # 0 masa gölgesi
    p('M30,120 C30,170 170,170 170,120 Z'),  # 1 kase
    r(80,160,40,16,4),  # 2 kase ayağı
    ayna(c(64,110,18)),  # 3 elmalar
    c(100,96,20),  # 4 portakal
    p('M60,96 C80,60 120,60 140,96 C124,76 76,76 60,96 Z'),  # 5 muz
    ayna(cizgi('M64,92 L66,84')) + cizgi('M100,76 L100,68'),  # 6 saplar
    ayna(cizgi('M50,140 L60,150')) + cizgi('M100,140 L100,152'),  # 7 kase deseni
], adimlar=[[1, 2], [5], [3, 4], [6, 7], [0]])

LIMONATA_STANDI = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    r(30,110,140,80,3),  # 1 stand
    ayna(cizgi('M36,50 L36,110')),  # 2 direkler
    p('M26,52 L174,52 L174,30 L26,30 Z') + ayna(cizgi('M56,30 L56,52 M86,30 L86,52')) + cizgi('M100,30 L100,52'),  # 3 tente
    p('M76,80 L124,80 L118,110 L82,110 Z') + cizgi('M80,92 L120,92'),  # 4 sürahi
    ayna(r(44,90,18,20,2)),  # 5 bardaklar
    ayna(c(70,150,14)) + c(100,150,14),  # 6 limon resmi
], adimlar=[[1], [2, 3], [4, 5], [6, 0]])

CILEK_TARLASI = C([
    p('M0,100 L200,100 L200,200 L0,200 Z'),  # 0 toprak
    cizgi('M0,140 L200,140 M0,170 L200,170'),  # 1 sıralar
    ''.join(e(x, y, 12, 6, a) for x in (30, 90, 150) for y, a in [(126,-20), (156,20)]),  # 2 yapraklar
    ''.join(p(f'M{x - 9},{y} C{x - 9},{y - 6} {x + 9},{y - 6} {x + 9},{y} L{x},{y + 14} Z') for x in (50, 110, 170) for y in (130, 160)),  # 3 çilekler
    ''.join(cokgen([(x - 5, y - 4), (x, y - 9), (x + 5, y - 4)]) for x in (50, 110, 170) for y in (130, 160)),  # 4 çilek sapları
    c(170,40,14) + e(50,40,26,10),  # 5 güneş, bulut
], adimlar=[[0, 1], [2], [3, 4], [5]])

# ================= Meslekli dinozorlar =================

HEMSIRE_DINOZOR = C([
    r(6,30,54,70,6) + r(26,46,14,38,1) + r(14,58,38,14,1),  # 0 artı işaretli ilk yardım dolabı
    *_d(30,44,0.7, True, ek_sonra=[p('M112,48 L156,48 L150,32 L118,32 Z') + r(128,36,12,8,1),  # hemşire başlığı
                              r(112,104,40,14,6) + cizgi('M124,104 L124,118 M140,104 L140,118')]),  # 1–8 dinozor, başlık, yara bandı
    r(0,190,200,6,2),  # 9 zemin
])

COBAN_DINOZOR = C([
    cizgi('M0,180 C60,170 140,172 200,180'),  # 0 çayır
    *_d(-6,30,0.72, ek_sonra=[cizgi('M126,130 L126,40 C126,24 146,24 146,40')]),  # 1–7 dinozor, çoban değneği
    ''.join(e(x, 176, 18, 12) + c(x + 18, 170, 7) + cizgi(f'M{x - 8},186 l0,8 M{x + 8},186 l0,8') for x in (134, 176)),  # 8 koyunlar
    e(40,30,22,10) + e(56,24,14,10),  # 9 bulut
])

MIMAR_DINOZOR = C([
    r(120,120,74,66,3) + cizgi('M120,140 L194,140 M120,160 L194,160 M150,120 L150,186 M172,120 L172,186'),  # 0 yarım bina
    *_d(-6,36,0.72, ek_sonra=[r(108,96,50,36,2) + cizgi('M114,124 L130,104 L146,124 Z'),  # plan kâğıdı
                              p('M112,48 C112,34 156,34 156,48 Z') + r(106,46,56,6,2)]),  # 1–8 dinozor, plan, baret
    r(0,190,200,6,2),  # 9 zemin
])

BILGISAYARCI_DINOZOR = C([
    r(110,150,86,8,2) + cizgi('M120,158 L120,196 M186,158 L186,196'),  # 0 masa
    r(130,96,60,44,4) + r(150,140,20,10,1),  # 1 ekran
    cizgi('M140,108 L156,108 M140,118 L176,118 M140,128 L164,128'),  # 2 ekrandaki kod
    *_d(-10,46,0.68),  # 3–8 dinozor
    r(100,142,40,8,2),  # 9 klavye
])

SEKERCI_DINOZOR = C([
    r(110,110,86,80,4) + r(118,118,70,30,3),  # 0 tezgâh, cam dolap
    ''.join(c(x, 133, 7) for x in (130, 150, 170)),  # 1 şekerler
    *_d(-6,40,0.72, ek_sonra=[cizgi('M124,116 L124,80') + c(124,70,12) + cizgi('M116,64 C124,74 132,66 128,76')]),  # 2–8 dinozor, lolipop
    ''.join(e(x, 22, 9, 5) + cokgen([(x - 9, 22), (x - 16, 16), (x - 16, 28)]) + cokgen([(x + 9, 22), (x + 16, 16), (x + 16, 28)]) for x in (40, 100, 160)),  # 9 süs şekerler
])

BEKCI_DINOZOR = C([
    c(170,36,16) + c(178,30,14),  # 0 hilal ay (iki daire)
    r(140,90,54,100,3) + p('M134,92 L167,64 L200,92 Z') + r(156,130,20,60,2),  # 1 kulübe
    *_d(-6,40,0.72, ek_sonra=[r(118,112,16,22,3) + c(126,108,4) + p('M120,134 L132,134 L144,170 L108,170 Z'),  # fener ve ışık
                              p('M112,50 C112,36 156,36 156,50 Z') + r(106,48,56,6,2)]),  # 2–9 dinozor, fener, kasket
    ''.join(cokgen(yildiz(x, y, 5, 2)) for x, y in [(20,20), (60,14), (110,24)]),  # 10 yıldızlar
])

OYUNCAKCI_DINOZOR = C([
    r(126,60,70,130,3) + cizgi('M126,100 L196,100 M126,140 L196,140'),  # 0 raf
    r(136,76,20,24,2) + c(146,70,6) + c(178,88,10) + r(140,116,30,24,2) + cokgen([(176,140), (186,112), (196,140)]),  # 1 raftaki oyuncaklar
    *_d(-8,44,0.7, ek_sonra=[p('M116,120 L140,120 L136,140 L120,140 Z') + c(128,112,8) + c(122,104,3) + c(134,104,3)]),  # 2–8 dinozor, oyuncak ayı
    r(0,190,200,6,2),  # 9 zemin
])

GOZLUKCU_DINOZOR = C([
    r(140,20,56,80,4) + cizgi('M150,40 L186,40 M154,56 L182,56 M158,70 L178,70 M162,82 L174,82'),  # 0 göz tablosu
    *_d(-6,40,0.72, ek_sonra=[c(124,60,9) + c(146,60,9) + cizgi('M133,60 L137,60'),  # dinozorun gözlüğü
                              c(126,118,8) + c(146,118,8) + cizgi('M134,118 L138,118')]),  # 1–8 dinozor, gözlük, eldeki gözlük
    r(0,190,200,6,2),  # 9 zemin
])

ODUNCU_DINOZOR = C([
    r(150,110,14,80,2) + p('M140,120 C130,60 184,40 190,110 Z'),  # 0 ağaç
    ''.join(r(x, 170, 30, 18, 8) + c(x + 4, 179, 6) for x in (0, 34)),  # 1 kütükler
    *_d(10,30,0.7, True, ek_sonra=[cizgi('M120,128 L150,94') + p('M146,90 L160,84 L164,98 L152,102 Z')]),  # 2–8 dinozor, balta
    r(0,190,200,6,2),  # 9 zemin
])

SERAMIKCI_DINOZOR = C([
    r(116,150,70,14,3) + cizgi('M150,164 L150,196'),  # 0 çark masası
    p('M130,150 C122,120 140,110 136,96 L164,96 C160,110 178,120 170,150 Z'),  # 1 çömlek
    *_d(-6,40,0.72),  # 2–7 dinozor
    ''.join(p(f'M{x},40 C{x - 10},40 {x - 10},20 {x - 6},14 L{x + 6},14 C{x + 10},20 {x + 10},40 {x},40 Z') for x in (150, 176)) + r(136,40,56,6,2),  # 8 raf vazoları
])

# ================= Çiçekler =================

LAVANTA_TARLASI = C([
    c(100,58,16) + cizgi('M0,74 L200,74'),  # 0 ufukta batan güneş
    r(150,46,26,28,2) + p('M146,48 L163,34 L180,48 Z'),  # 1 uzaktaki çiftlik evi
    cizgi('M0,200 L96,74 M50,200 L98,74 M100,200 L100,74 M150,200 L102,74 M200,200 L104,74'),  # 2 sıralar ufukta birleşir
    ''.join(p(f'M{x - 14 * k},{y} C{x - 14 * k},{y - 16 * k} {x + 14 * k},{y - 16 * k} {x + 14 * k},{y} Z')
            for x, y, k in [(24,190,1.5), (76,190,1.5), (124,190,1.5), (176,190,1.5), (58,140,1.0), (86,140,1.0), (114,140,1.0), (142,140,1.0)]),  # 3 lavanta öbekleri
    ''.join(e(x + d * k, y - 16 * k, 2.5 * k, 6 * k) for x, y, k in [(24,190,1.5), (76,190,1.5), (124,190,1.5), (176,190,1.5), (58,140,1.0), (86,140,1.0), (114,140,1.0), (142,140,1.0)]
            for d in (-8, 0, 8)),  # 4 çiçek başakları
    cizgi('M30,30 q6,-6 12,0 q6,-6 12,0 M60,20 q4,-4 8,0 q4,-4 8,0'),  # 5 kuşlar
])

NILUFER_GOLU = C([
    e(100,130,96,60),  # 0 göl
    ''.join(p(f'M{x},{y} m-22,0 a22,12 0 1 0 44,0 a22,12 0 1 0 -44,0 Z') for x, y in [(56,110), (140,150), (70,166)]),  # 1 nilüfer yaprakları
    ''.join(cizgi(f'M{x},{y} L{x + 18},{y - 4}') for x, y in [(56,110), (140,150), (70,166)]),  # 2 yaprak yarıkları
    ''.join(daire_etrafi(x, y - 8, 0, 6, lambda a: e(0, -9, 5, 10)) + c(x, y - 8, 4) for x, y in [(56,110), (140,150)]),  # 3 nilüfer çiçekleri
    c(130,100,10) + e(126,94,3,2) + c(122,108,4) + c(138,108,4),  # 4 kurbağa
    cizgi('M4,60 L4,20 M12,64 L14,26 M190,60 L188,22') + e(4,20,3,8) + e(14,26,3,8) + e(188,22,3,8),  # 5 kamışlar
])

CICEKLI_MUM = C([
    e(100,180,70,12),  # 0 tabak
    r(70,80,60,100,4),  # 1 mum
    p('M100,40 C90,56 92,70 100,72 C108,70 110,56 100,40 Z') + cizgi('M100,72 L100,80'),  # 2 alev, fitil
    ayna(cicek5(60,168,0.8)) + cicek5(100,170,0.8),  # 3 dibindeki çiçekler
    ayna(e(50,176,10,4,-20)),  # 4 yapraklar
    ayna(cizgi('M80,100 L80,110')) + cicek5(100,124,0.6),  # 5 mum üstü süs
])

CICEKLI_YASTIK = C([
    p('M20,60 C40,50 160,50 180,60 C190,100 190,140 180,160 C160,170 40,170 20,160 C10,140 10,100 20,60 Z'),  # 0 yastık
    ''.join(cizgi(f'M{x},{y} l-8,-8 M{x},{y} l8,-8') for x, y in [(20,60), (180,60), (20,160), (180,160)]),  # 1 köşe püskülleri
    cicek5(100,110,1.4),  # 2 ortadaki büyük çiçek
    ''.join(cicek5(x, y, 0.6) for x, y in [(50,80), (150,80), (50,140), (150,140)]),  # 3 küçük çiçekler
    ''.join(e(x, y, 8, 4, a) for x, y, a in [(76,124,30), (124,124,-30)]),  # 4 yapraklar
])

CICEKLI_SANDIK = C([
    r(20,90,160,90,6),  # 0 sandık gövdesi
    p('M20,90 C20,50 180,50 180,90 Z'),  # 1 kapak
    r(88,82,24,24,3) + c(100,94,4),  # 2 kilit
    cizgi('M20,90 L180,90 M40,56 L40,180 M160,56 L160,180'),  # 3 demir şeritler
    ''.join(cicek5(x, 140, 0.9) for x in (70, 100, 130)),  # 4 çiçek deseni
    cizgi('M60,154 C80,170 120,170 140,154'),  # 5 sarmaşık
])

CICEKLI_EV = C([
    r(40,90,120,100,2),  # 0 ev
    p('M30,92 L100,36 L170,92 Z'),  # 1 çatı
    r(86,140,28,50,2),  # 2 kapı
    r(52,106,28,24,2) + r(120,106,28,24,2),  # 3 pencereler
    r(48,130,36,10,2) + r(116,130,36,10,2),  # 4 saksılıklar
    ''.join(cicek5(x, 126, 0.5) for x in (56, 66, 76, 124, 134, 144)),  # 5 pencere çiçekleri
    ''.join(cicek5(x, 184, 0.7) for x in (20, 180)) + cizgi('M0,192 L200,192'),  # 6 bahçe çiçekleri
])

CICEKLI_KOPRU = C([
    deniz(170, 4),  # 0 dere
    p('M0,150 C40,90 160,90 200,150 L200,164 C160,110 40,110 0,164 Z'),  # 1 kemer köprü
    cizgi('M10,132 C50,76 150,76 190,132') + ''.join(cizgi(f'M{x},{y} L{x},{y + 18}') for x, y in [(30,108), (60,90), (100,82), (140,90), (170,108)]),  # 2 korkuluk
    ''.join(cicek5(x, y, 0.6) for x, y in [(30,106), (60,88), (100,80), (140,88), (170,106)]),  # 3 korkuluk çiçekleri
    e(40,30,22,10) + c(170,30,12),  # 4 bulut, güneş
])

KELEBEKLI_BAHCE = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    cizgi('M40,190 L40,130 M100,190 L100,110 M160,190 L160,140'),  # 1 saplar
    cicek5(40,124,1.1) + cicek5(100,104,1.2) + cicek5(160,134,1.0),  # 2 çiçekler
    ''.join(g(x, y, e(-8, -5, 8, 6, -20) + e(8, -5, 8, 6, 20) + e(-6, 6, 5, 4) + e(6, 6, 5, 4) + e(0, 0, 2, 8), s)
            for x, y, s in [(60,50,1.5), (140,60,1.2), (110,30,0.9)]),  # 3 kelebekler
    cizgi('M30,80 q10,-10 20,0 q10,10 20,0'),  # 4 uçuş izi
])

CICEKLI_TEKNE = C([
    deniz(160, 5),  # 0 su
    p('M20,130 L180,130 L160,164 L40,164 Z'),  # 1 tekne
    cizgi('M100,130 L100,30'),  # 2 direk
    p('M104,34 L160,120 L104,120 Z'),  # 3 yelken
    ''.join(cicek5(x, 124, 0.7) for x in (36, 56, 76)),  # 4 teknedeki çiçekler
    ''.join(cicek5(x, y, 0.5) for x, y in [(124,80), (136,100)]),  # 5 yelken deseni
])

CICEKLI_CERCEVE = C([
    r(20,20,160,160,8),  # 0 dış çerçeve
    r(50,50,100,100,4),  # 1 iç boşluk
    ''.join(cicek5(x, y, 0.8) for x, y in [(35,35), (165,35), (35,165), (165,165)]),  # 2 köşe çiçekleri
    cicek5(100,35,0.7) + cicek5(100,165,0.7),  # 3 orta çiçekler
    ayna(e(68,35,10,4)) + ayna(e(68,165,10,4)),  # 4 yapraklar
    c(100,100,20) + ayna(c(90,94,3)) + cizgi('M90,108 Q100,116 110,108'),  # 5 içindeki gülen güneş
])

YENI = {
    'fil-yavrusu': FIL_YAVRUSU, 'bal-yiyen-ayi': AYI_YAVRUSU, 'ari-kovani': ARI_KOVANI, 'istiridye': ISTIRIDYE,
    'esek': ESEK, 'ordek-yavrusu': ORDEK_YAVRUSU, 'kirpi-ailesi': KIRPI_AILESI, 'yavru-kedi': YAVRU_KEDI,
    'kaplumbaga-yavrusu': KAPLUMBAGA_YAVRUSU, 'ahtapot-yavrusu': AHTAPOT_YAVRUSU,
    'kizakli-ayi': KIZAKLI_AYI, 'kayakci-penguen': KAYAKCI_PENGUEN, 'kardan-at': KARDAN_AT,
    'kar-yagan-sehir': KAR_YAGAN_SEHIR, 'kis-piknigi': KIS_PIKNIGI, 'buzda-balikci-kedi': BUZDA_BALIKCI_KEDI,
    'kar-gozluklu-baykus': KAR_GOZLUKLU_BAYKUS, 'elma-sekeri': ELMA_SEKERI, 'kartopu-yapan-cocuk': KARTOPU_YAPAN_COCUK,
    'karli-posta-kutusu': KARLI_POSTA_KUTUSU,
    'sirk-treni': SIRK_TRENI, 'posta-ucagi': POSTA_UCAGI, 'kanal-teknesi': KANAL_TEKNESI, 'tren-istasyonu': TREN_ISTASYONU,
    'havaalani-otobusu': HAVAALANI_OTOBUSU, 'itfaiye-helikopteri': ITFAIYE_HELIKOPTERI,
    'arazi-motosikleti': ARAZI_MOTOSIKLETI, 'ilaclama-ucagi': ILACLAMA_UCAGI, 'troleybus': TROLEYBUS,
    'ekmek-kamyoneti': EKMEK_KAMYONETI,
    'incir-agaci': INCIR_AGACI, 'nar-agaci': NAR_AGACI, 'kavun-dilimi': KAVUN_DILIMI, 'uzum-sepeti': UZUM_SEPETI,
    'erik-dali': ERIK_DALI, 'sebze-sandigi': SEBZE_SANDIGI, 'pazar-tezgahi': PAZAR_TEZGAHI, 'meyve-kasesi': MEYVE_KASESI,
    'limonata-standi': LIMONATA_STANDI, 'cilek-tarlasi': CILEK_TARLASI,
    'hemsire-dinozor': HEMSIRE_DINOZOR, 'coban-dinozor': COBAN_DINOZOR, 'mimar-dinozor': MIMAR_DINOZOR,
    'bilgisayarci-dinozor': BILGISAYARCI_DINOZOR, 'sekerci-dinozor': SEKERCI_DINOZOR, 'bekci-dinozor': BEKCI_DINOZOR,
    'oyuncakci-dinozor': OYUNCAKCI_DINOZOR, 'gozlukcu-dinozor': GOZLUKCU_DINOZOR, 'oduncu-dinozor': ODUNCU_DINOZOR,
    'seramikci-dinozor': SERAMIKCI_DINOZOR,
    'lavanta-tarlasi': LAVANTA_TARLASI, 'nilufer-golu': NILUFER_GOLU, 'cicekli-mum': CICEKLI_MUM,
    'cicekli-yastik': CICEKLI_YASTIK, 'cicekli-sandik': CICEKLI_SANDIK, 'cicekli-ev': CICEKLI_EV,
    'cicekli-kopru': CICEKLI_KOPRU, 'kelebekli-bahce': KELEBEKLI_BAHCE, 'cicekli-tekne': CICEKLI_TEKNE,
    'cicekli-cerceve': CICEKLI_CERCEVE,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
