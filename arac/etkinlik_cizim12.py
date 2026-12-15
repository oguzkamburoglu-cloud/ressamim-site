"""Parti 12 (15 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (bizon, lemur, sut-ve-kurabiye, yilbasi-cicegi, roket-rampasi, recel-kavanozu,
salata-kasesi, papatya-zinciri, cicekli-pasta, dugun-cicegi) x=100'e göre simetrik çizildi.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim11  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import ters
from etkinlik_cizim9 import _d

# ================= Hayvanlar =================

NARVAL = C([
    cizgi('M0,40 Q25,32 50,40 T100,40 T150,40 T200,40'),  # 0 su yüzü
    p('M40,120 L10,100 L18,124 L8,146 Z'),  # 1 kuyruk
    e(96,124,60,30,-5),  # 2 gövde
    cizgi('M150,112 L198,84') + cizgi('M160,108 l6,4 M170,102 l6,4 M180,96 l6,4 M190,90 l5,4'),  # 3 boynuz
    p('M100,146 C110,160 124,162 132,150 Z') + nokta(136,118,4) + cizgi('M140,132 Q146,134 150,130'),  # 4 yüzgeç, göz, ağız
    ''.join(c(x, y, 4) for x, y in [(70,112), (88,104), (106,110), (80,130), (60,126)]),  # 5 benekler
    c(60,70,5) + c(52,56,4) + c(64,46,3),  # 6 kabarcıklar
], adimlar=[[2], [3], [1, 4], [5], [0, 6]])

BIZON = C([
    ayna(r(66,150,18,38,5)),  # 0 bacaklar
    p('M40,150 C30,110 50,70 100,66 C150,70 170,110 160,150 Z'),  # 1 gövde
    ayna(p('M62,82 C40,72 32,54 40,40 C46,56 58,62 72,66 Z')),  # 2 boynuzlar
    p('M64,70 C60,40 140,40 136,70 C140,96 124,118 100,120 C76,118 60,96 64,70 Z'),  # 3 kabarık baş
    e(100,100,22,16),  # 4 burun
    ayna(nokta(84,82,4)) + ayna(e(92,102,3,4,0,'currentColor')) + p('M86,120 C90,136 110,136 114,120 Z'),  # 5 göz, burun delikleri, sakal
], adimlar=[[3], [2], [4, 5], [1], [0]])

SIRTLAN = C([
    p('M150,96 C170,90 184,100 186,116 C176,112 164,108 150,108 Z'),  # 0 kuyruk
    r(58,130,12,52,4) + r(78,134,12,48,4) + r(124,128,12,54,4) + r(142,124,12,58,4),  # 1 bacaklar
    p('M50,104 C60,84 120,80 156,96 L156,134 C120,140 70,140 54,134 Z'),  # 2 eğik gövde
    p('M60,90 C76,76 110,76 140,86 L136,92 C110,84 80,84 64,96 Z'),  # 3 yele
    e(40,104,24,18,-10),  # 4 baş
    c(30,84,7) + c(50,82,7),  # 5 kulaklar
    ''.join(c(x, y, 3.5) for x, y in [(84,104), (100,112), (118,104), (132,116), (90,124)]) + nokta(38,100,3.5)
    + e(20,110,5,4,0,'currentColor') + cizgi('M22,118 Q30,124 38,118'),  # 6 benekler, yüz
], adimlar=[[2], [4, 5], [3], [1], [0, 6]])

KIVI_KUSU = C([
    cizgi('M4,184 C60,178 140,182 196,178'),  # 0 yer
    cizgi('M90,160 L86,182 M78,182 L94,182 M116,160 L118,182 M110,182 L126,182'),  # 1 ayaklar
    e(104,124,52,40),  # 2 gövde
    cizgi('M70,110 q6,6 12,0 M90,100 q6,6 12,0 M110,104 q6,6 12,0 M80,132 q6,6 12,0 M104,134 q6,6 12,0 M130,120 q6,6 12,0'),  # 3 tüyler
    c(60,96,18),  # 4 baş
    p('M46,100 C30,120 14,140 6,160 L12,162 C22,142 36,124 52,106 Z') + nokta(58,90,3.5),  # 5 uzun gaga, göz
], adimlar=[[2], [4], [5], [1], [3, 0]])

KEKLIK = C([
    cizgi('M4,180 C60,172 140,176 196,170') + ''.join(cizgi(f'M{x},176 l-4,-12 M{x},176 l4,-12') for x in (20, 170)),  # 0 çimen
    p('M140,120 C160,110 176,116 182,130 C168,132 154,132 140,130 Z'),  # 1 kuyruk
    e(100,128,48,34),  # 2 gövde
    cizgi('M70,120 q8,8 16,0 M92,116 q8,8 16,0 M114,120 q8,8 16,0 M80,140 q8,8 16,0 M104,140 q8,8 16,0'),  # 3 desen
    c(64,92,18),  # 4 baş
    cokgen([(48,90), (38,94), (48,98)]) + nokta(60,86,3.5) + e(70,96,6,4),  # 5 gaga, göz, yanak
    cizgi('M90,160 L88,176 M110,160 L112,176'),  # 6 ayaklar
], adimlar=[[2], [4, 5], [1], [3], [6, 0]])

DENIZ_KESTANESI = C([
    p('M0,176 C50,170 150,170 200,176 L200,200 L0,200 Z'),  # 0 kum
    daire_etrafi(100,130,0,18, lambda a: p('M-3,-30 L0,-60 L3,-30 Z')),  # 1 dikenler
    p('M56,150 C56,104 144,104 144,150 Z'),  # 2 kabuk
    ''.join(c(x, y, 3) for x, y in [(80,130), (100,124), (120,130), (90,142), (110,142)]),  # 3 desen
    e(40,184,10,5) + e(160,186,12,5) + cizgi('M170,170 C164,150 176,140 170,120'),  # 4 çakıl, yosun
], adimlar=[[2], [1], [3], [0, 4]])

PALYACO_BALIGI = C([
    p('M0,170 C30,150 40,190 70,176 L70,200 L0,200 Z') + cizgi('M20,176 C10,150 30,130 20,110 M40,180 C34,160 50,150 44,130'),  # 0 deniz şakayığı
    p('M150,100 L186,76 L180,104 L188,130 Z'),  # 1 kuyruk
    e(100,104,56,32),  # 2 gövde
    p('M70,76 C76,92 76,116 70,134 L84,134 C90,116 90,92 84,74 Z') + p('M118,74 C124,92 124,116 118,134 L132,132 C136,114 136,94 132,78 Z'),  # 3 beyaz şeritler
    p('M100,74 C110,56 130,58 136,76 Z') + p('M96,134 L90,150 L110,138 Z'),  # 4 yüzgeçler
    nokta(58,96,4) + cizgi('M46,110 Q52,114 58,110'),  # 5 göz, ağız
    c(36,60,5) + c(26,44,4),  # 6 kabarcıklar
], adimlar=[[2], [1, 4], [3], [5], [0, 6]])

VASAK = C([
    r(60,140,14,44,4) + r(84,142,14,42,4) + r(124,142,14,42,4) + r(144,140,14,44,4),  # 0 bacaklar
    e(156,124,10,8),  # 1 kısa kuyruk
    e(108,128,52,26),  # 2 gövde
    p('M34,60 L40,30 L46,52 Z') + p('M70,52 L78,28 L82,56 Z'),  # 3 püsküllü kulaklar
    c(58,80,26),  # 4 baş
    p('M34,90 L24,104 L40,100 Z') + p('M82,90 L94,104 L78,100 Z'),  # 5 favoriler
    nokta(48,76,3.5) + nokta(68,76,3.5) + p('M54,88 L62,88 L58,93 Z', 'currentColor') + cizgi('M58,93 Q52,99 48,96 M58,93 Q64,99 68,96')
    + ''.join(c(x, y, 3) for x, y in [(90,124), (110,118), (128,126), (100,138)]),  # 6 yüz, benekler
], adimlar=[[4], [3, 5], [6], [2], [0, 1]])

LEMUR = C([
    p('M120,110 C170,100 190,60 170,20 C164,40 160,60 150,72 C144,84 132,92 118,96 Z'),  # 0 halkalı kuyruk
    cizgi('M150,74 L168,84 M160,56 L180,62 M166,38 L184,38 M136,92 L150,104'),  # 1 halkalar
    cizgi('M4,180 L196,180') + r(30,150,140,30,6),  # 2 dal
    p('M70,154 C60,120 70,90 100,86 C130,90 140,120 130,154 Z'),  # 3 gövde
    ayna(e(70,150,10,8)),  # 4 ayaklar
    c(100,60,26),  # 5 baş
    ayna(e(88,58,9,11) + nokta(88,58,4)) + p('M94,74 L106,74 L100,82 Z', 'currentColor') + ayna(c(78,36,7)),  # 6 göz halkaları, burun, kulaklar
], adimlar=[[5], [6], [3], [4], [0, 1], [2]])

YABAN_KECISI = C([
    p('M0,196 L0,168 L60,150 L120,166 L200,150 L200,196 Z'),  # 0 kaya
    r(70,124,10,36,3) + r(86,126,10,34,3) + r(124,126,10,34,3) + r(140,124,10,36,3),  # 1 bacaklar
    e(110,110,48,24),  # 2 gövde
    p('M60,60 C50,30 70,10 96,14 C80,20 70,36 76,58 Z'),  # 3 kıvrık boynuz
    cizgi('M64,40 l10,2 M66,30 l10,0 M74,22 l8,-4'),  # 4 boynuz halkaları
    e(66,82,18,24,-15),  # 5 baş
    nokta(62,72,3.5) + p('M58,102 L64,122 L70,102 Z') + e(80,62,9,5,-30),  # 6 göz, sakal, kulak
], adimlar=[[2], [5], [3, 4], [6], [1], [0]])

# ================= Kış =================

PATENCI_COCUK = C([
    e(100,186,94,10),  # 0 buz
    cizgi('M30,186 C60,176 90,180 120,184 M140,180 C160,176 176,180 186,184'),  # 1 iz
    p('M80,124 L74,170 L90,170 L96,130 Z') + p('M112,124 L132,160 L146,154 L124,122 Z'),  # 2 bacaklar
    p('M64,176 L96,176 L96,168 L70,168 Z') + p('M134,166 L158,152 L154,146 L132,158 Z') + cizgi('M62,182 L100,182 M136,172 L164,156'),  # 3 patenler
    p('M76,128 C70,96 80,76 100,74 C120,76 130,96 124,128 Z'),  # 4 mont
    rr(36,86,46,12,6,-20) + rr(118,86,46,12,6,20),  # 5 kollar
    c(100,54,18) + p('M82,50 C82,28 118,28 118,50 Z') + c(100,28,6),  # 6 baş, bere
    nokta(94,56,2.5) + nokta(106,56,2.5) + cizgi('M94,64 Q100,68 106,64'),  # 7 yüz
], adimlar=[[6, 7], [4], [5], [2], [3], [0, 1]])

GEYIKLI_KIZAK = C([
    p('M0,170 C60,160 140,160 200,170 L200,200 L0,200 Z'),  # 0 kar
    p('M110,150 L186,150 L190,120 L176,118 L170,134 L116,134 Z') + cizgi('M104,160 L196,160 C200,160 200,152 194,150'),  # 1 kızak
    r(140,100,26,24,3) + cizgi('M153,100 v24 M140,112 h26'),  # 2 hediye
    r(20,130,10,32,3) + r(36,132,10,30,3) + r(66,132,10,30,3) + r(80,130,10,32,3),  # 3 bacaklar
    e(54,120,40,20),  # 4 gövde
    cizgi('M92,118 L116,140'),  # 5 koşum
    e(20,92,14,12),  # 6 baş
    cizgi('M18,80 L12,60 L4,54 M12,60 L20,52 M26,80 L32,60 L26,52 M32,60 L40,54') + c(8,96,4) + nokta(20,88,2.5),  # 7 boynuzlar, burun, göz
], adimlar=[[4], [6, 7], [3], [1], [2, 5], [0]])

KAYAK_ATLAMA = C([
    p('M0,120 L120,190 L0,190 Z'),  # 0 rampa
    p('M120,190 C150,170 180,170 200,180 L200,200 L120,200 Z'),  # 1 iniş
    cizgi('M100,90 L180,56') + cizgi('M96,100 L176,66'),  # 2 kayaklar
    p('M130,72 C126,60 140,48 154,52 C164,56 164,70 152,74 Z'),  # 3 gövde (uçan)
    c(160,40,10) + p('M150,36 C150,24 170,24 170,36 Z'),  # 4 baş, kask
    rr(118,56,22,7,3,30) + rr(158,58,22,7,3,-30),  # 5 kollar
    ''.join(c(x, y, 3) for x, y in [(20,30), (60,20), (90,40), (40,70), (190,110)]),  # 6 kar
], adimlar=[[3], [4], [5], [2], [0, 1], [6]])

HEDIYE_ACAN_COCUK = C([
    r(4,170,192,10,3),  # 0 halı
    r(110,120,60,50,4) + p('M104,120 L176,120 L176,108 L104,108 Z'),  # 1 açık kutu
    cizgi('M140,108 L140,170') + rr(112,66,56,14,3,-20),  # 2 kurdele, kapak
    p('M20,170 C20,130 40,110 64,110 C88,110 100,130 100,170 Z'),  # 3 gövde
    c(60,80,22),  # 4 baş
    p('M38,74 C38,50 82,50 82,74 C74,64 46,64 38,74 Z'),  # 5 saç
    nokta(52,82,3) + nokta(68,82,3) + e(60,94,6,4),  # 6 yüz (şaşkın)
    rr(86,124,30,10,5,-20) + cokgen(yildiz(140,96,10,4)),  # 7 kol, parıltı
], adimlar=[[4, 5], [6], [3], [1, 2], [7], [0]])

SUT_VE_KURABIYE = C([
    e(100,170,90,14),  # 0 tabak/masa
    ayna(c(46,156,20)),  # 1 kurabiyeler
    ayna(''.join(nokta(x, y, 2.6) for x, y in [(40,150), (52,158), (44,164)])),  # 2 çikolata parçaları
    p('M76,70 L124,70 L120,164 L80,164 Z'),  # 3 bardak
    p('M78,96 L122,96 L120,164 L80,164 Z'),  # 4 süt
    ayna(cokgen(yildiz(36,50,9,4))),  # 5 yıldızlar
], adimlar=[[0], [3], [4], [1], [2, 5]])

YILBASI_MEKTUBU = C([
    r(20,60,160,110,4),  # 0 zarf
    cizgi('M20,60 L100,120 L180,60 M20,170 L80,116 M180,170 L120,116'),  # 1 zarf çizgileri
    r(40,20,100,80,3),  # 2 kâğıt
    cizgi('M52,36 h60 M52,50 h76 M52,64 h70'),  # 3 satırlar
    r(150,72,22,26,2) + cokgen(yildiz(161,85,7,3)),  # 4 pul
    c(100,128,12) + cokgen([(100,120), (104,128), (100,136), (96,128)]),  # 5 mühür
], adimlar=[[0], [1], [2], [3], [4, 5]])

KARDAN_ZURAFA = C([
    p('M0,184 C60,176 140,176 200,184 L200,200 L0,200 Z'),  # 0 kar
    c(110,158,28) + c(70,160,22),  # 1 kar topları (gövde)
    p('M120,140 C124,100 130,70 140,50 L154,54 C146,76 140,104 138,140 Z'),  # 2 uzun boyun
    e(150,40,20,14),  # 3 baş
    cizgi('M144,28 L142,14 M156,28 L158,14') + c(142,12,4) + c(158,12,4),  # 4 boynuzcuklar
    nokta(156,36,3) + c(168,44,4) + ''.join(c(x, y, 4) for x, y in [(100,150), (120,166), (68,156), (130,96), (140,70)]),  # 5 yüz, benekler
    p('M118,120 C126,128 140,128 148,120 L146,130 C138,136 128,136 120,130 Z'),  # 6 atkı
], adimlar=[[1], [2], [3, 4], [5], [6, 0]])

KARDA_YURUYUS = C([
    p('M0,170 C60,162 140,162 200,170 L200,200 L0,200 Z'),  # 0 kar
    ''.join(e(x, y, 6, 3) for x, y in [(20,184), (44,178), (66,186)]),  # 1 ayak izleri
    p('M110,166 L106,140 L124,140 L128,166 Z') + p('M84,166 L80,140 L98,140 L100,166 Z'),  # 2 botlar
    p('M80,144 C74,110 84,86 104,84 C124,86 132,110 126,144 Z'),  # 3 mont
    c(104,64,18) + p('M86,60 C86,38 122,38 122,60 Z') + c(104,38,6),  # 4 baş, bere
    nokta(98,66,2.6) + nokta(110,66,2.6) + cizgi('M98,74 Q104,78 110,74') + rr(70,100,30,10,5,30),  # 5 yüz, kol
    ''.join(c(x, y, 3) for x, y in [(30,30), (60,50), (150,30), (180,60), (170,110), (30,100)]),  # 6 kar taneleri
], adimlar=[[4, 5], [3], [2], [0, 1], [6]])

YILBASI_CICEGI = C([
    p('M54,150 L146,150 L136,194 L64,194 Z') + r(48,140,104,14,4),  # 0 saksı
    daire_etrafi(100,90,0,6, lambda a: e(0,-46,14,26)),  # 1 yeşil yapraklar
    daire_etrafi(100,90,0,6, lambda a: p('M0,0 C-14,-14 -12,-32 0,-40 C12,-32 14,-14 0,0 Z')) ,  # 2 kırmızı yapraklar
    c(100,90,9),  # 3 orta
    ''.join(c(100 + 5 * math.cos(math.radians(k * 120 + 90)), 90 + 5 * math.sin(math.radians(k * 120 + 90)), 2.5) for k in range(3)),  # 4 tomurcuklar
], adimlar=[[0], [1], [2], [3, 4]])

KARLI_DENIZ_FENERI = C([
    deniz(176, 5),  # 0 deniz
    p('M40,176 C50,150 150,150 160,176 Z'),  # 1 karlı kaya
    p('M76,160 L84,60 L116,60 L124,160 Z'),  # 2 kule
    p('M80,120 L120,120 L118,100 L82,100 Z'),  # 3 şerit
    r(78,40,44,20,3) + p('M72,40 L128,40 L100,18 Z'),  # 4 lamba odası, çatı
    p('M70,40 C80,30 120,30 130,40 L128,46 L72,46 Z'),  # 5 kar örtüsü
    cizgi('M78,50 L30,36 M78,52 L30,66 M122,50 L170,36 M122,52 L170,66'),  # 6 ışık
    r(92,136,16,24,6),  # 7 kapı
], adimlar=[[2], [3], [4], [5, 6], [7, 1], [0]])

# ================= Taşıtlar =================

POLIS_MOTORU = C([
    cizgi('M4,184 L196,184'),  # 0 yol
    c(46,156,26) + c(154,156,26),  # 1 tekerler
    c(46,156,10) + c(154,156,10),  # 2 jantlar
    p('M40,150 L80,112 L130,112 L160,150 L130,150 L118,130 L90,130 L70,150 Z'),  # 3 gövde
    p('M128,112 L146,82 L156,86 L142,116 Z') + r(140,76,22,8,3),  # 4 ön çatal, gidon
    p('M84,112 L84,92 L122,92 L126,112 Z') + p('M146,66 L162,62 L164,76 L150,78 Z'),  # 5 depo, ön cam
    r(58,96,24,16,3) + c(70,88,6),  # 6 sinyal kutusu, tepe lambası
    r(92,96,24,10,2),  # 7 yazı şeridi
], adimlar=[[3], [1, 2], [4], [5], [6, 7], [0]])

UCURTMA_SORFU = C([
    deniz(164, 7),  # 0 deniz
    p('M40,40 C80,10 150,14 180,50 C160,46 140,48 120,56 C100,48 70,46 40,40 Z'),  # 1 uçurtma kanadı
    cizgi('M60,44 L104,140 M164,50 L108,140'),  # 2 ipler
    r(96,136,24,6,3),  # 3 tutacak
    p('M98,142 L94,110 L116,110 L118,142 Z') + c(106,98,10),  # 4 sörfçü
    p('M70,160 C90,152 140,150 160,156 C150,164 90,168 70,160 Z'),  # 5 tahta
    p('M100,142 L92,158 L100,158 Z') + p('M114,142 L120,156 L128,156 Z'),  # 6 bacaklar
], adimlar=[[1], [2], [4], [5, 6], [3], [0]])

YAMAC_PARASUTU = C([
    p('M0,200 L0,160 L60,120 L110,150 L160,110 L200,140 L200,200 Z'),  # 0 dağlar
    p('M10,60 C40,20 160,20 190,60 L180,66 C150,40 50,40 20,66 Z'),  # 1 kanat
    cizgi('M50,40 L46,62 M80,32 L78,56 M120,32 L122,56 M150,40 L154,62'),  # 2 hücre çizgileri
    cizgi('M20,66 L94,120 M60,52 L96,118 M140,52 L104,118 M180,66 L106,120'),  # 3 ipler
    r(88,118,24,20,6) + c(100,108,9),  # 4 pilot
    p('M90,140 L80,150 M110,140 L120,150'),  # 5 bacaklar
], adimlar=[[1], [2], [3], [4, 5], [0]])

KAR_PALETLISI = C([
    p('M0,170 C60,160 140,160 200,170 L200,200 L0,200 Z'),  # 0 kar
    rr(20,146,160,36,18,0),  # 1 palet
    c(40,164,12) + c(70,164,12) + c(100,164,12) + c(130,164,12) + c(160,164,12),  # 2 makaralar
    r(40,104,120,42,6),  # 3 gövde
    p('M70,104 L80,70 L144,70 L150,104 Z'),  # 4 kabin
    p('M86,98 L92,78 L112,78 L112,98 Z') + p('M120,98 L120,78 L138,78 L142,98 Z'),  # 5 camlar
    p('M160,110 L190,100 L196,140 L176,146 L160,140 Z'),  # 6 kar bıçağı
], adimlar=[[3], [4], [5], [1], [2, 6], [0]])

CANAVAR_KAMYON = C([
    cizgi('M4,192 L196,192'),  # 0 zemin
    c(48,160,32) + c(152,160,32),  # 1 dev tekerler
    c(48,160,12) + c(152,160,12),  # 2 jantlar
    cizgi('M48,128 L48,110 M152,128 L152,110 M70,120 L130,120'),  # 3 süspansiyon
    p('M20,110 L20,84 C20,76 30,72 44,72 L70,72 L84,46 L140,46 L156,72 L180,72 L180,110 Z'),  # 4 gövde
    p('M90,52 L134,52 L146,72 L86,72 Z'),  # 5 cam
    cokgen(yildiz(50,90,10,4)) + cokgen(yildiz(150,90,10,4)),  # 6 yıldızlar
], adimlar=[[4], [5], [1], [2, 3], [6], [0]])

FUNIKULER = C([
    p('M0,200 L0,160 L200,40 L200,200 Z'),  # 0 dağ
    cizgi('M0,150 L200,30 M0,158 L200,38'),  # 1 ray
    p('M60,96 L140,48 L150,64 L150,96 C150,104 144,108 136,108 L74,108 C66,108 60,104 60,96 Z'),  # 2 vagon
    r(78,82,16,14,2) + r(104,72,16,14,2) + r(128,62,14,14,2),  # 3 pencereler
    c(76,114,8) + c(136,90,8),  # 4 tekerler
    ''.join(c(x, y, 4) for x, y in [(20,30), (50,20), (40,60)]),  # 5 kuşlar/bulut noktaları
], adimlar=[[2], [3], [4], [1], [0, 5]])

KARGO_UCAGI = C([
    ''.join(e(x, y, 24, 10) for x, y in [(30,170), (160,180)]),  # 0 bulutlar
    p('M90,96 L40,40 L60,36 L120,90 Z') + p('M90,110 L50,170 L70,172 L120,112 Z'),  # 1 kanatlar
    p('M10,100 C10,86 30,80 60,80 L170,80 C190,80 196,92 196,100 C196,110 186,118 170,118 L40,118 C24,118 10,112 10,100 Z'),  # 2 geniş gövde
    p('M20,82 L4,52 L22,52 L44,82 Z'),  # 3 kuyruk
    p('M172,84 C182,84 190,90 190,98 L170,98 Z'),  # 4 kokpit
    r(60,92,40,20,3) + cizgi('M80,92 v20'),  # 5 kargo kapısı
    r(110,90,10,8,2) + r(126,90,10,8,2) + r(142,90,10,8,2),  # 6 pencereler
], adimlar=[[2], [3], [1], [4, 5], [6, 0]])

ROKET_RAMPASI = C([
    r(10,180,180,14,3),  # 0 zemin
    ayna(r(40,60,10,120,2) + cizgi('M40,80 L50,100 M40,100 L50,120 M40,120 L50,140 M40,140 L50,160 M50,80 L40,100 M50,100 L40,120 M50,120 L40,140 M50,140 L40,160')),  # 1 kuleler
    ayna(r(50,90,22,6,2)),  # 2 kollar
    p('M100,20 C118,30 126,80 126,150 L74,150 C74,80 82,30 100,20 Z'),  # 3 roket
    c(100,74,10) + r(80,110,40,8,2),  # 4 pencere, şerit
    ayna(p('M74,130 L58,170 L76,160 Z')),  # 5 kanatçıklar
    p('M84,150 L116,150 L110,170 L90,170 Z'),  # 6 motor
], adimlar=[[3], [4], [5, 6], [1, 2], [0]])

YOLCU_GEMISI = C([
    deniz(160, 6),  # 0 deniz
    p('M6,120 L194,120 L176,160 L24,160 Z'),  # 1 gövde
    r(30,96,140,24,3),  # 2 1. kat
    r(46,74,108,22,3),  # 3 2. kat
    r(120,44,18,30,3) + r(144,50,14,24,3),  # 4 bacalar
    ''.join(c(x, 108, 5) for x in range(42, 170, 18)) + ''.join(r(x, 80, 10, 10, 2) for x in range(56, 150, 18)),  # 5 lomboz, pencereler
    cizgi('M24,140 L176,140'),  # 6 şerit
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

YUK_BISIKLETI = C([
    cizgi('M4,184 L196,184'),  # 0 yol
    c(40,160,22) + c(160,160,22),  # 1 tekerler
    c(40,160,4) + c(160,160,4),  # 2 göbekler
    r(14,104,62,40,4),  # 3 ön kasa
    cizgi('M40,160 L62,140 L120,140 L160,160 M120,140 L110,104 M100,104 L120,104 M62,140 L70,104 M66,104 L76,96') + c(110,148,7),  # 4 çerçeve, pedal
    c(20,96,10) + c(40,92,10) + r(54,86,16,18,3),  # 5 kasadaki yükler
    p('M100,104 L124,104 L120,96 L104,96 Z'),  # 6 sele
], adimlar=[[1, 2], [4], [3], [6], [5], [0]])

# ================= Meyve ve sebze =================

FRENK_INCIRI = C([
    p('M60,190 L140,190 L132,170 L68,170 Z'),  # 0 saksı
    e(100,140,30,36),  # 1 alt yaprak
    e(66,84,22,30,-30) + e(134,80,22,30,30),  # 2 yan yapraklar
    ''.join(nokta(x, y, 1.6) for x, y in [(90,130), (110,140), (96,156), (60,80), (72,92), (128,76), (140,90)]),  # 3 dikencikler
    e(54,46,10,14,-20) + e(84,44,10,14) + e(146,40,10,14,20),  # 4 meyveler
    ''.join(nokta(x, y, 1.5) for x, y in [(54,44), (84,42), (146,38)]),  # 5 meyve noktaları
], adimlar=[[0], [1], [2], [4], [3, 5]])

UZUM_ASMASI = C([
    r(10,30,180,8,3) + r(20,38,8,152,2) + r(172,38,8,152,2),  # 0 çardak
    cizgi('M24,60 C60,40 100,60 140,40 C160,30 170,40 176,46'),  # 1 asma dalı
    p('M60,48 C40,40 34,60 46,70 C40,80 56,86 62,76 C72,84 80,70 70,62 C76,52 68,44 60,48 Z')
    + p('M140,40 C120,32 114,52 126,62 C120,72 136,78 142,68 C152,76 160,62 150,54 C156,44 148,36 140,40 Z'),  # 2 yapraklar
    ''.join(c(70 + dx, 80 + dy, 7) for dx, dy in [(0,0), (12,0), (24,0), (6,12), (18,12), (12,24)]),  # 3 salkım 1
    ''.join(c(110 + dx, 70 + dy, 7) for dx, dy in [(0,0), (12,0), (24,0), (6,12), (18,12), (12,24), (12,36)]),  # 4 salkım 2
    cizgi('M10,190 L190,190'),  # 5 zemin
], adimlar=[[0], [1], [2], [3], [4], [5]])

RECEL_KAVANOZU = C([
    p('M56,70 L144,70 L150,90 L150,180 C150,188 144,192 136,192 L64,192 C56,192 50,188 50,180 L50,90 Z'),  # 0 kavanoz
    p('M52,110 L148,110 L148,170 L52,170 Z'),  # 1 etiket
    r(50,44,100,26,6),  # 2 kapak
    p('M44,50 C70,30 130,30 156,50 L150,58 C130,44 70,44 50,58 Z'),  # 3 kumaş örtü
    ayna(c(80,140,10)) + c(100,126,6) + ayna(e(76,126,5,3,-30)),  # 4 çilek resmi
    cizgi('M66,38 L134,38'),  # 5 ip
], adimlar=[[0], [2], [3, 5], [1], [4]])

SALATA_KASESI = C([
    p('M20,100 C20,160 60,184 100,184 C140,184 180,160 180,100 Z'),  # 0 kase
    ayna(e(48,92,22,14,-20) + e(70,80,20,14,-10)),  # 1 marul yaprakları
    c(100,84,14) + ayna(c(56,104,9)),  # 2 domatesler
    ayna(e(80,98,10,6) + e(80,98,5,2)),  # 3 salatalık dilimleri
    ayna(cizgi('M60,70 C56,52 60,40 70,32')) + cizgi('M100,64 L100,40'),  # 4 maydanoz sapları
    ayna(e(70,30,6,4)) + e(100,36,6,4),  # 5 yaprakçıklar
    ayna(cizgi('M40,130 Q60,140 80,130')) + cizgi('M90,150 Q100,156 110,150'),  # 6 kase deseni
], adimlar=[[0], [1], [2], [3], [4, 5], [6]])

TURSU_KAVANOZU = C([
    p('M50,60 L150,60 L150,184 C150,190 144,194 136,194 L64,194 C56,194 50,190 50,184 Z'),  # 0 kavanoz
    r(56,40,88,20,5),  # 1 kapak
    rr(64,80,22,60,11,-10) + rr(110,90,22,60,11,10),  # 2 salatalıklar
    c(96,160,10) + c(126,170,8),  # 3 biber/havuç dilimleri
    cizgi('M74,96 l6,4 M72,112 l6,4 M118,106 l6,4 M120,122 l6,4'),  # 4 kabarcıklar
    cizgi('M56,70 L144,70'),  # 5 su çizgisi
], adimlar=[[0], [1], [2], [3], [4, 5]])

PATLAMIS_MISIR = C([
    ''.join(c(x, y, 14) for x, y in [(60,56), (84,44), (110,40), (136,50), (150,70), (50,76), (100,62), (124,66), (76,70)]),  # 0 mısırlar
    p('M44,80 L156,80 L140,192 L60,192 Z'),  # 1 kutu
    p('M72,80 L82,192 L94,192 L90,80 Z') + p('M110,80 L106,192 L118,192 L128,80 Z'),  # 2 şeritler
    c(170,150,10) + c(30,170,8),  # 3 düşen mısırlar
], adimlar=[[1], [2], [0], [3]])

LIMON_AGACI = C([
    p('M66,160 L134,160 L126,194 L74,194 Z') + r(60,152,80,10,3),  # 0 saksı
    r(94,96,12,58,3),  # 1 gövde
    c(100,72,48),  # 2 yuvarlak taç
    ''.join(e(x, y, 10, 7, a) for x, y, a in [(76,60,-20), (110,48,10), (124,82,-10), (86,92,20), (100,70,0)]),  # 3 limonlar
    ''.join(e(x, y, 7, 3, a) for x, y, a in [(64,40,30), (140,60,-30), (60,96,-20), (130,104,20)]),  # 4 yapraklar
], adimlar=[[0], [1], [2], [3], [4]])

CILEK_SEPETI = C([
    p('M30,100 C30,40 170,40 170,100 L156,100 C156,56 44,56 44,100 Z'),  # 0 sap
    ''.join(p(f'M{x},96 C{x - 14},96 {x - 16},120 {x},132 C{x + 16},120 {x + 14},96 {x},96 Z') for x in (54, 80, 106, 132, 154)),  # 1 çilekler
    ''.join(cokgen([(x - 8, 96), (x, 88), (x + 8, 96)]) for x in (54, 80, 106, 132, 154)),  # 2 yapraklar
    p('M24,110 L176,110 L160,190 L40,190 Z'),  # 3 sepet
    cizgi('M30,130 L170,130 M34,150 L166,150 M38,170 L162,170 M70,110 L74,190 M100,110 L100,190 M130,110 L126,190'),  # 4 örgü
], adimlar=[[3], [4], [0], [1], [2]])

SEBZE_CORBASI = C([
    cizgi('M80,40 C70,24 90,16 80,0 M100,44 C90,28 110,20 100,4 M120,40 C110,24 130,16 120,0'),  # 0 buhar
    p('M20,90 C20,150 60,176 100,176 C140,176 180,150 180,90 Z'),  # 1 kase
    e(100,90,80,14),  # 2 çorba yüzeyi
    ''.join(c(x, y, 5) for x, y in [(60,88), (90,94), (130,88), (110,84), (150,92)]) + r(70,82,10,8,2) + r(140,80,10,8,2),  # 3 sebzeler
    p('M150,60 L190,20 L196,26 L160,70 Z') + e(144,74,14,8,-40),  # 4 kaşık
    e(100,186,80,8),  # 5 tabak
], adimlar=[[1], [2], [3], [4], [0, 5]])

FASULYE_SIRIGI = C([
    cizgi('M4,190 L196,190'),  # 0 toprak
    cizgi('M60,190 L100,20 L140,190'),  # 1 sırıklar
    cizgi('M70,190 C50,150 90,140 76,110 C64,80 100,70 92,40 M130,190 C150,150 110,140 124,110 C136,80 104,70 110,40'),  # 2 sarmaşık
    ''.join(p(f'M{x},{y} C{x - 16},{y - 6} {x - 16},{y + 10} {x},{y + 10} C{x + 6},{y + 4} {x + 6},{y - 2} {x},{y} Z')
            for x, y in [(60,150), (90,124), (66,90), (140,150), (112,124), (130,90), (100,60)]),  # 3 yapraklar
    ''.join(rr(x, y, 6, 30, 3, a) for x, y, a in [(76,130,10), (120,130,-10), (84,80,5)]),  # 4 fasulye kabukları
], adimlar=[[1], [2], [3], [4], [0]])

# ================= Dinozorlar =================

CANKURTARAN_DINOZOR = C([
    deniz(176, 6),  # 0 deniz
    r(150,40,8,140,2) + r(130,30,50,26,4) + r(126,56,58,8,2),  # 1 gözcü kulesi
    *_d(-10,28,0.76, ek_sonra=[c(118,128,12) + c(118,128,6), cizgi('M134,70 L146,80') + c(148,82,4)]),  # 2–9 dinozor, can simidi, düdük
    p('M150,20 L180,26 L150,32 Z') + cizgi('M150,20 L150,30'),  # 10 bayrak
])

AKORDEONCU_DINOZOR = C([
    *_d(10,30,0.78,True, ek_sonra=[r(104,104,14,40,3) + r(140,104,14,40,3)
                                   + p('M118,108 L140,108 L140,140 L118,140 Z') + cizgi('M124,108 L124,140 M130,108 L130,140 M135,108 L135,140')]),  # 0–6 dinozor, akordeon
    cizgi('M30,40 l0,-14 l10,4 M30,40 a4,3 0 1 1 -1,0 M54,24 l0,-14 l10,4 M54,24 a4,3 0 1 1 -1,0'),  # 7 notalar
    r(0,186,200,10,3),  # 8 sahne
])

MANAV_DINOZOR = C([
    r(110,110,86,50,4) + r(118,160,8,30) + r(180,160,8,30),  # 0 tezgâh
    p('M104,110 L196,110 L196,96 L104,96 Z') + cizgi('M120,96 l-4,14 M140,96 l-4,14 M160,96 l-4,14 M180,96 l-4,14'),  # 1 tente kenarı
    c(126,100,10) + c(146,100,10) + c(166,100,10) + c(186,100,8),  # 2 meyveler
    *_d(-6,32,0.76),  # 3–8 dinozor
    r(0,190,200,6,2),  # 9 zemin
])

SAATCI_DINOZOR = C([
    c(160,60,34) + c(160,60,28) + cizgi('M160,60 L160,40 M160,60 L174,68'),  # 0 duvar saati
    ''.join(nokta(160 + 24 * math.cos(math.radians(a)), 60 + 24 * math.sin(math.radians(a)), 2) for a in range(0, 360, 30)),  # 1 saat noktaları
    r(100,150,96,10,3) + r(110,160,8,30) + r(178,160,8,30),  # 2 masa
    *_d(-8,34,0.74, ek_sonra=[c(140,58,9,'none') + nokta(140,58,3), c(130,124,10) + cizgi('M130,124 L130,118 M130,124 L136,126')]),  # 3–10 dinozor, büyüteç, cep saati
])

ELEKTRIKCI_DINOZOR = C([
    cizgi('M150,190 L170,40 M190,190 L200,60 M154,160 L194,160 M158,130 L196,130 M162,100 L198,100 M166,70 L200,70'),  # 0 merdiven
    cizgi('M100,0 L100,20') + p('M86,20 L114,20 L120,40 L80,40 Z'),  # 1 lamba başlığı
    p('M88,40 C76,52 80,72 92,78 L108,78 C120,72 124,52 112,40 Z') + r(92,78,16,8,2),  # 2 ampul
    daire_etrafi(100,58,0,8, lambda a: cizgi('M0,-30 L0,-38')),  # 3 ışık
    *_d(-6,46,0.72, ek_sonra=[p('M110,56 C112,36 150,34 154,56 Z') + r(106,54,52,6,3), rr(120,112,24,8,3,-30)]),  # 4–11 dinozor, kask, tornavida
])

TESISATCI_DINOZOR = C([
    r(130,120,64,10,3) + r(140,130,8,60) + r(176,130,8,60),  # 0 lavabo dolabı
    p('M134,120 C134,100 190,100 190,120 Z'),  # 1 lavabo
    cizgi('M162,100 L162,84 L176,84 L176,92'),  # 2 musluk
    e(176,104,3,5,0,'currentColor') + e(180,118,3,5,0,'currentColor'),  # 3 damlalar
    *_d(-8,34,0.76, ek_sonra=[p('M112,48 C114,30 150,30 152,48 Z') + r(108,46,48,6,3), rr(118,116,32,8,3,-40) + c(146,96,7)]),  # 4–11 dinozor, şapka, İngiliz anahtarı
    r(0,190,200,6,2),  # 12 zemin
])

HAKEM_DINOZOR = C([
    cizgi('M0,186 L200,186') + cizgi('M100,186 L100,150'),  # 0 saha
    *_d(10,30,0.78,True, ek_sonra=[cizgi('M140,74 L118,82') + c(116,84,5),
                                   cizgi('M110,120 L96,96') + r(84,78,14,18,2)]),  # 1–8 dinozor, düdük, sarı kart
    c(30,160,16) + cizgi('M14,160 Q30,150 46,160 M30,144 Q22,160 30,176'),  # 9 top
])

HAVA_DURUMU_DINOZOR = C([
    r(80,20,116,100,6),  # 0 hava haritası
    c(110,52,12) + daire_etrafi(110,52,0,8, lambda a: cizgi('M0,-16 L0,-22')),  # 1 güneş
    e(160,50,22,12) + e(146,44,12,10) + cizgi('M150,66 l-4,10 M160,66 l-4,10 M170,66 l-4,10'),  # 2 bulut, yağmur
    cokgen(yildiz(130,98,10,4)) + cizgi('M150,96 h30 M150,104 h24'),  # 3 kar tanesi, yazı
    *_d(-4,40,0.72, ek_sonra=[cizgi('M126,122 L150,96')]),  # 4–10 dinozor, çubuk
    r(0,188,200,8,2),  # 11 zemin
])

NAKLIYECI_DINOZOR = C([
    r(120,130,70,56,3) + cizgi('M120,150 L190,150 M155,130 L155,186'),  # 0 koliler (alt)
    r(132,90,46,40,3) + cizgi('M140,96 L170,96'),  # 1 üst koli
    *_d(10,30,0.76,True, ek_sonra=[r(92,96,40,32,3) + cizgi('M112,96 L112,128 M92,108 L132,108')]),  # 2–8 dinozor, taşınan koli
    r(0,188,200,8,2),  # 9 zemin
])

KALECI_DINOZOR = C([
    r(4,40,8,150,2) + r(188,40,8,150,2) + r(4,36,192,8,2),  # 0 kale direkleri
    cizgi('M12,60 L188,60 M12,90 L188,90 M12,120 L188,120 M12,150 L188,150 M50,44 L50,190 M90,44 L90,190 M130,44 L130,190 M170,44 L170,190'),  # 1 file
    *_d(16,40,0.74, ek_sonra=[e(126,124,12,10) + e(126,124,6,5)]),  # 2–8 dinozor, eldiven
    c(170,96,14) + cizgi('M156,96 Q170,86 184,96 M170,82 Q162,96 170,110'),  # 9 top
])

# ================= Çiçekler =================

LALE_TARLASI = C([
    p('M0,200 L0,150 C60,140 140,140 200,150 L200,200 Z'),  # 0 toprak
    cizgi('M0,170 L200,166 M0,186 L200,182'),  # 1 sıralar
    ''.join(cizgi(f'M{x},{y} L{x},{y - 40}') for x, y in [(20,150), (50,148), (80,146), (110,146), (140,148), (170,150)]),  # 2 saplar
    ''.join(e(x - 6, y - 20, 5, 12, -20) for x, y in [(20,150), (80,146), (140,148)])
    + ''.join(e(x + 6, y - 20, 5, 12, 20) for x, y in [(50,148), (110,146), (170,150)]),  # 3 yapraklar
    ''.join(p(f'M{x - 10},{y - 40} L{x - 12},{y - 62} L{x - 4},{y - 54} L{x},{y - 64} L{x + 4},{y - 54} L{x + 12},{y - 62} L{x + 10},{y - 40} C{x + 8},{y - 34} {x - 8},{y - 34} {x - 10},{y - 40} Z')
            for x, y in [(20,150), (50,148), (80,146), (110,146), (140,148), (170,150)]),  # 4 laleler
    e(140,40,24,11) + e(126,34,12,10) + c(40,40,14) + daire_etrafi(40,40,0,8, lambda a: cizgi('M0,-18 L0,-24')),  # 5 bulut, güneş
], adimlar=[[0, 1], [2], [3], [4], [5]])

PAPATYA_ZINCIRI = C([
    ''.join(g(100 + 72 * math.cos(math.radians(a)), 96 + 50 * math.sin(math.radians(a)),
              daire_etrafi(0, 0, 0, 10, lambda b: e(0, -11, 4, 8)) + c(0, 0, 5), 0.95)
            for a in range(0, 360, 40)),  # 0 papatya halkası
    ayna(cizgi('M60,150 C70,170 80,176 100,180')),  # 1 sarkan zincir
    g(100,180, daire_etrafi(0, 0, 0, 10, lambda b: e(0, -11, 4, 8)) + c(0, 0, 5), 1.1),  # 2 alt papatya
], adimlar=[[0], [1], [2]])

EBEGUMECI = C([
    cizgi('M100,196 L100,40 M100,150 L60,120 M100,110 L140,80'),  # 0 saplar
    ''.join(p(f'M{x},{y} C{x - 18},{y - 4} {x - 18},{y + 18} {x},{y + 16} C{x + 18},{y + 18} {x + 18},{y - 4} {x},{y} Z')
            for x, y in [(70,160), (130,130), (84,90)]),  # 1 yuvarlak yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: p('M0,0 C-10,-6 -12,-20 -4,-22 L0,-18 L4,-22 C12,-20 10,-6 0,0 Z')) + c(0, 0, 4), s_)
            for x, y, s_ in [(100,40,1.3), (60,120,1.0), (140,80,1.0)]),  # 2 çiçekler
    ''.join(cizgi(f'M{x},{y} l0,-10') for x, y in [(100,40), (60,120), (140,80)]),  # 3 damarlar
], adimlar=[[0], [1], [2], [3]])

LUPIN = C([
    cizgi('M4,192 L196,192'),  # 0 toprak
    cizgi('M60,192 L60,60 M100,192 L100,30 M140,192 L140,70'),  # 1 saplar
    ''.join(g(x, 180, daire_etrafi(0, 0, 0, 7, lambda a: e(0, -14, 3, 12)), 1) for x in (60, 100, 140)),  # 2 parmak yapraklar
    ''.join(e(x + (6 if k % 2 else -6), y + k * 12, 7, 5) for x, y in [(60,60), (100,30), (140,70)] for k in range(8)),  # 3 çiçek başakları
], adimlar=[[1], [2], [3], [0]])

DUGUN_CICEGI = C([
    cizgi('M4,192 L196,192'),  # 0 çimen çizgisi
    cizgi('M100,192 L100,80') + ayna(cizgi('M100,150 C80,140 64,120 56,104')),  # 1 saplar
    ayna(e(74,176,22,8,-20)),  # 2 yapraklar
    daire_etrafi(100,58,0,10, lambda a: e(0,-26,8,11)),  # 3 büyük çiçeğin taç yaprakları
    c(100,58,20) + c(100,58,12) + c(100,58,5),  # 4 iç halkalar
    ayna(g(56,96, daire_etrafi(0,0,0,8, lambda a: e(0,-14,5,7)) + c(0,0,8) + c(0,0,4), 1)),  # 5 yan çiçekler
    ayna(cizgi('M20,192 l-4,-12 M28,192 l2,-14 M36,192 l-2,-10')),  # 6 otlar
], adimlar=[[0, 1], [2], [3], [4], [5, 6]])

AYNISEFA = C([
    p('M54,150 L146,150 L136,194 L64,194 Z') + r(48,140,104,14,4),  # 0 saksı
    e(68,128,22,9,-20) + e(132,128,22,9,20),  # 1 yapraklar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 14, lambda a: e(0, -14, 3, 9)) + c(0, 0, 7), s_)
            for x, y, s_ in [(60,90,1.0), (100,64,1.2), (140,92,1.0)]),  # 2 çiçekler
], adimlar=[[0], [1], [2]])

CICEKLI_CAYDANLIK = C([
    p('M150,100 C176,92 190,110 186,130 L176,128 C178,114 168,106 150,112 Z'),  # 0 kulp
    p('M50,120 C30,110 14,90 8,70 L18,68 C26,86 40,100 56,106 Z'),  # 1 ağız (emzik)
    p('M50,100 C50,70 150,70 150,100 L156,170 C156,184 44,184 44,170 Z'),  # 2 gövde
    e(100,74,30,8) + c(100,62,8),  # 3 kapak, topuz
    cicek5(80,130,1.4) + cicek5(124,120,1.0) + cicek5(110,156,0.8),  # 4 çiçek deseni
    ''.join(c(x, y, 2) for x, y in [(70,150), (140,150), (96,104)]),  # 5 noktalar
], adimlar=[[2], [3], [0, 1], [4], [5]])

CICEKLI_UCURTMA = C([
    cizgi('M100,140 C80,160 120,170 100,196'),  # 0 kuyruk ipi
    ''.join(rr(x, y, 14, 8, 3, a) for x, y, a in [(86,150,-20), (100,168,20), (88,186,-20)]),  # 1 fiyonklar
    cokgen([(100,10), (160,70), (100,140), (40,70)]),  # 2 uçurtma
    cizgi('M100,10 L100,140 M40,70 L160,70'),  # 3 çıtalar
    cicek5(100,70,1.4) + cicek5(72,56,0.8) + cicek5(128,90,0.8),  # 4 çiçekler
    cizgi('M160,70 C176,100 180,140 196,180'),  # 5 uçurtma ipi
], adimlar=[[2], [3], [4], [0, 1], [5]])

CICEKLI_KITAP = C([
    p('M10,80 C50,70 90,74 100,86 L100,186 C90,174 50,170 10,180 Z') + p('M190,80 C150,70 110,74 100,86 L100,186 C110,174 150,170 190,180 Z'),  # 0 açık kitap
    cizgi('M24,100 C50,94 76,96 90,104 M24,120 C50,114 76,116 90,124'),  # 1 satırlar
    cicek5(150,124,1.6) + cicek5(124,150,1.0) + cicek5(174,152,0.9) + cizgi('M150,138 L150,170'),  # 2 sayfada çiçekler
    cicek5(60,40,1.4) + cicek5(100,24,1.1) + cicek5(140,40,1.4),  # 3 kitaptan çıkan çiçekler
    cizgi('M60,54 C64,70 70,76 76,84 M100,38 L100,80 M140,54 C136,70 130,76 124,84'),  # 4 saplar
], adimlar=[[0], [1], [2], [4], [3]])

CICEKLI_PASTA = C([
    e(100,180,90,10),  # 0 tabak
    p('M30,130 L170,130 L170,176 L30,176 Z'),  # 1 alt kat
    p('M50,90 L150,90 L150,130 L50,130 Z'),  # 2 üst kat
    ayna(cizgi('M30,140 Q40,150 50,140 Q60,150 70,140 Q80,150 90,140 Q100,150 100,140')),  # 3 krema
    ayna(cicek5(64,110,0.8)) + cicek5(100,110,0.9) + ayna(cicek5(46,158,0.8) + cicek5(80,158,0.8)),  # 4 çiçekler
    r(96,56,8,34,2) + e(100,48,5,8),  # 5 mum
], adimlar=[[1], [2], [3], [4], [5, 0]])

YENI = {
    'narval': NARVAL, 'bizon': BIZON, 'sirtlan': SIRTLAN, 'kivi-kusu': KIVI_KUSU, 'keklik': KEKLIK,
    'deniz-kestanesi': DENIZ_KESTANESI, 'palyaco-baligi': PALYACO_BALIGI, 'vasak': VASAK, 'lemur': LEMUR,
    'yaban-kecisi': YABAN_KECISI,
    'patenci-cocuk': PATENCI_COCUK, 'geyikli-kizak': GEYIKLI_KIZAK, 'kayak-atlama': KAYAK_ATLAMA,
    'hediye-acan-cocuk': HEDIYE_ACAN_COCUK, 'sut-ve-kurabiye': SUT_VE_KURABIYE, 'yilbasi-mektubu': YILBASI_MEKTUBU,
    'kardan-zurafa': KARDAN_ZURAFA, 'karda-yuruyus': KARDA_YURUYUS, 'yilbasi-cicegi': YILBASI_CICEGI,
    'karli-deniz-feneri': KARLI_DENIZ_FENERI,
    'polis-motoru': POLIS_MOTORU, 'ucurtma-sorfu': UCURTMA_SORFU, 'yamac-parasutu': YAMAC_PARASUTU,
    'kar-paletlisi': KAR_PALETLISI, 'canavar-kamyon': CANAVAR_KAMYON, 'funikuler': FUNIKULER,
    'kargo-ucagi': KARGO_UCAGI, 'roket-rampasi': ROKET_RAMPASI, 'yolcu-gemisi': YOLCU_GEMISI,
    'yuk-bisikleti': YUK_BISIKLETI,
    'frenk-inciri': FRENK_INCIRI, 'uzum-asmasi': UZUM_ASMASI, 'recel-kavanozu': RECEL_KAVANOZU,
    'salata-kasesi': SALATA_KASESI, 'tursu-kavanozu': TURSU_KAVANOZU, 'patlamis-misir': PATLAMIS_MISIR,
    'limon-agaci': LIMON_AGACI, 'cilek-sepeti': CILEK_SEPETI, 'sebze-corbasi': SEBZE_CORBASI,
    'fasulye-sirigi': FASULYE_SIRIGI,
    'cankurtaran-dinozor': CANKURTARAN_DINOZOR, 'akordeoncu-dinozor': AKORDEONCU_DINOZOR,
    'manav-dinozor': MANAV_DINOZOR, 'saatci-dinozor': SAATCI_DINOZOR, 'elektrikci-dinozor': ELEKTRIKCI_DINOZOR,
    'tesisatci-dinozor': TESISATCI_DINOZOR, 'hakem-dinozor': HAKEM_DINOZOR,
    'hava-durumu-dinozor': HAVA_DURUMU_DINOZOR, 'nakliyeci-dinozor': NAKLIYECI_DINOZOR,
    'kaleci-dinozor': KALECI_DINOZOR,
    'lale-tarlasi': LALE_TARLASI, 'papatya-zinciri': PAPATYA_ZINCIRI, 'ebegumeci': EBEGUMECI, 'lupin': LUPIN,
    'dugun-cicegi': DUGUN_CICEGI, 'aynisefa': AYNISEFA, 'cicekli-caydanlik': CICEKLI_CAYDANLIK,
    'cicekli-ucurtma': CICEKLI_UCURTMA, 'cicekli-kitap': CICEKLI_KITAP, 'cicekli-pasta': CICEKLI_PASTA,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
