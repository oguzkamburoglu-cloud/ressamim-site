"""Parti 8 (11 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (vatoz, balon-baligi, yusufcuk, goril, rakun, greyfurt, cicekli-semsiye,
cicekli-cit, monoray, kus-yemligi) x=100'e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, kalin, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import dalgali, ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim7  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import _dino, ters

# ================= Hayvanlar =================

VATOZ = C([
    p('M100,30 C130,40 186,80 194,104 C170,112 130,120 112,136 L88,136 C70,120 30,112 6,104 C14,80 70,40 100,30 Z'),  # 0 gövde
    kalin('M100,136 C100,160 104,180 110,196', 5),  # 1 kuyruk
    ayna(e(78, 128, 10, 6, 30)),  # 2 yüzgeçler
    ayna(nokta(90, 60, 4)) + cizgi('M92,76 Q100,82 108,76'),  # 3 gözler, ağız
    ayna(c(60, 92, 5) + c(76, 104, 4) + c(46, 100, 3)),  # 4 benekler
], adimlar=[[0], [1], [2], [3], [4]])

BALON_BALIGI = C([
    ayna(p('M38,100 L10,80 L10,120 Z')),  # 0 yüzgeçler
    c(100, 104, 64),  # 1 gövde
    ayna(''.join(cokgen([(100 + 64 * x, 104 + 64 * y), (100 + 76 * x, 104 + 76 * y + 4), (100 + 62 * x + 4, 104 + 62 * y + 8)])
                 for x, y in [(0.26, -0.96), (0.7, -0.7), (0.96, -0.26), (0.96, 0.26), (0.7, 0.7), (0.26, 0.96)])),  # 2 dikenler
    ayna(c(78, 86, 12) + nokta(80, 88, 5)),  # 3 gözler
    e(100, 128, 12, 8),  # 4 ağız
    ayna(cizgi('M62,112 l6,0 M70,124 l6,0')),  # 5 benekler
], adimlar=[[1], [0], [3, 4], [2], [5]])

KAKADU = C([
    r(6, 160, 188, 12, 6),  # 0 dal
    p('M100,120 C120,140 130,170 126,196 L106,196 C104,176 96,150 90,130 Z'),  # 1 kuyruk
    e(96, 116, 36, 48, 10),  # 2 gövde
    p('M90,52 C80,20 94,6 104,4 C100,20 108,30 120,26 C114,36 116,44 124,46 C114,52 104,54 96,56 Z'),  # 3 tepelik
    c(94, 66, 26),  # 4 baş
    p('M70,64 C56,66 56,82 66,86 L76,78 Z') + nokta(92, 60, 4) + c(104, 74, 6),  # 5 gaga, göz, yanak
    p('M108,96 C134,110 136,146 120,160 C112,140 106,118 108,96 Z'),  # 6 kanat
], adimlar=[[4], [3], [5], [2], [6], [1, 0]])

GORIL = C([
    ayna(kalin('M58,110 C34,130 30,170 40,190', 22)),  # 0 kollar
    p('M60,110 C60,90 140,90 140,110 L150,180 C150,192 50,192 50,180 Z'),  # 1 gövde
    e(100, 150, 30, 30),  # 2 göğüs
    ayna(c(64, 70, 10)),  # 3 kulaklar
    p('M100,26 C130,26 140,50 136,74 C134,100 120,108 100,108 C80,108 66,100 64,74 C60,50 70,26 100,26 Z'),  # 4 baş
    p('M100,60 C122,60 128,74 126,88 C122,100 112,104 100,104 C88,104 78,100 74,88 C72,74 78,60 100,60 Z'),  # 5 yüz
    ayna(nokta(90, 54, 4)) + ayna(e(94, 78, 3, 2, 0, 'currentColor')) + cizgi('M90,92 Q100,96 110,92 M80,46 Q100,40 120,46'),  # 6 yüz çizgileri
], adimlar=[[4], [3], [5, 6], [1], [0], [2]])

RAKUN = C([
    r(64, 136, 72, 56, 24),  # 0 gövde
    ayna(cokgen([(56, 64), (54, 26), (82, 46)])),  # 0 kulaklar
    p('M100,40 C140,40 160,70 160,100 C160,130 140,150 100,150 C60,150 40,130 40,100 C40,70 60,40 100,40 Z'),  # 1 baş
    ayna(p('M52,94 C60,76 84,76 96,90 C92,108 70,112 52,94 Z')),  # 2 maske
    ayna(c(78, 92, 7) + nokta(78, 92, 3.5)),  # 3 gözler
    p('M100,104 C114,104 124,118 120,132 C112,142 88,142 80,132 C76,118 86,104 100,104 Z'),  # 4 burun bölgesi
    e(100, 114, 7, 5, 0, 'currentColor') + cizgi('M100,119 L100,126 M92,130 Q100,134 108,130'),  # 6 burun
], adimlar=[[2], [1], [3, 4], [5, 6], [0]])

SOLUCAN = C([
    p('M6,170 C60,160 140,160 194,170 L194,196 L6,196 Z'),  # 0 toprak
    kalin('M40,160 C40,120 80,120 90,140 C100,160 140,160 140,120 C140,90 120,80 110,90', 22),  # 1 gövde
    c(112, 76, 22),  # 2 baş
    nokta(104, 72, 4) + nokta(120, 72, 4) + cizgi('M104,86 Q112,92 120,86'),  # 3 yüz
    cizgi('M54,130 L64,138 M118,150 L126,142 M130,112 L142,116'),  # 4 halkalar
    p('M150,166 C160,140 180,140 186,150 C176,156 164,162 150,166 Z') + ''.join(c(x, 182, 4) for x in (30, 70, 120, 170)),  # 5 yaprak, taşlar
], adimlar=[[1], [2], [3], [4], [0, 5]])

YUSUFCUK = C([
    ayna(e(64, 76, 46, 14, -10) + e(68, 104, 40, 12, 10)),  # 0 kanatlar
    r(94, 66, 12, 120, 6),  # 1 kuyruk
    e(100, 70, 12, 18),  # 2 göğüs
    c(100, 44, 14),  # 3 baş
    ayna(c(92, 40, 7) + nokta(92, 40, 3)),  # 4 gözler
    ayna(cizgi('M40,74 L84,74 M48,104 L86,104')) + ''.join(cizgi(f'M96,{y} L104,{y}') for y in range(100, 180, 14)),  # 5 damarlar, halkalar
], adimlar=[[3, 4], [2], [1], [0], [5]])

KOSTEBEK = C([
    p('M6,150 C40,120 160,120 194,150 L194,196 L6,196 Z'),  # 0 toprak tepesi
    e(100, 126, 50, 40),  # 1 gövde
    ayna(p('M56,130 L40,124 L36,134 L42,144 L58,142 Z') + cizgi('M40,128 L32,124 M38,134 L30,134 M42,142 L34,146')),  # 2 kazıcı eller
    e(100, 98, 24, 20),  # 3 burun bölgesi
    e(100, 90, 9, 7, 0, 'currentColor') + ayna(nokta(84, 78, 2.5)) + ayna(cizgi('M90,98 L70,96 M90,102 L72,106')),  # 4 burun, gözler, bıyık
    ''.join(c(x, y, 5) for x, y in [(30, 170), (60, 180), (140, 176), (170, 166), (100, 184)]),  # 5 taşlar
], adimlar=[[1], [3], [4], [2], [0, 5]])

ARMADILLO = C([
    p('M160,130 C180,140 190,160 196,180 C180,166 166,156 150,150 Z'),  # 0 kuyruk
    r(56, 140, 16, 36, 6) + r(124, 140, 16, 36, 6),  # 1 bacaklar
    p('M40,140 C40,80 160,80 160,140 Z'),  # 2 kabuk
    ''.join(cizgi(f'M{x},{88 if 70 < x < 130 else 100} L{x},140') for x in (60, 80, 100, 120, 140)),  # 3 kabuk bantları
    p('M44,130 C30,120 20,124 8,134 C20,144 34,148 50,140 Z') + cokgen([(36, 122), (38, 104), (46, 124)]),  # 4 baş, kulak
    nokta(30, 130, 3) + ''.join(c(x, 116, 2.5) for x in (70, 90, 110, 130)),  # 5 göz, benekler
], adimlar=[[2], [3], [4, 5], [1], [0]])

CEKIRGE = C([
    p('M6,180 C60,170 140,170 194,180 L194,196 L6,196 Z'),  # 0 çimen
    kalin('M110,120 L150,70 L170,172', 8),  # 1 arka bacak
    e(110, 120, 64, 18, -8),  # 2 gövde
    p('M70,104 C110,80 160,90 176,108 C150,112 110,116 70,114 Z'),  # 3 kanat
    c(52, 120, 18),  # 4 baş
    nokta(46, 114, 4) + cizgi('M44,104 C30,70 40,40 60,30 M54,104 C50,80 60,50 80,40') + kalin('M64,134 L56,172 M80,136 L84,172', 5),  # 5 göz, antenler, ön bacaklar
    ''.join(cizgi(f'M{x},180 L{x - 4},162 M{x + 6},180 L{x + 10},164') for x in (20, 80, 130, 180)),  # 6 otlar
], adimlar=[[2], [4, 5], [3], [1], [0, 6]])

# ================= Kış =================

CAYDANLIK = C([
    p('M50,170 C40,120 50,80 100,80 C150,80 160,120 150,170 Z'),  # 0 gövde
    p('M50,120 C30,110 20,90 10,82 L18,76 C30,86 40,100 54,104 Z'),  # 1 ağız
    p('M70,80 C70,40 130,40 130,80'),  # 2 sap
    e(100, 80, 26, 8) + c(100, 70, 6),  # 3 kapak
    r(40, 166, 120, 12, 6) + cizgi('M60,130 L140,130'),  # 4 taban, şerit
    p('M10,60 C0,40 20,30 10,10 M24,64 C14,44 34,34 24,14'),  # 5 buhar
], adimlar=[[0], [1], [2], [3], [4], [5]])

KESTANE_ARABASI = C([
    c(60, 176, 16) + c(140, 176, 16) + c(60, 176, 5) + c(140, 176, 5),  # 0 tekerler
    r(30, 110, 140, 56, 6),  # 1 araba gövdesi
    r(40, 90, 120, 24, 4) + ''.join(cizgi(f'M{x},90 L{x},114') for x in range(56, 160, 16)),  # 2 ızgara
    ''.join(e(x, 84, 9, 7) for x in (60, 82, 104, 126, 148)),  # 3 kestaneler
    cizgi('M30,110 L6,90 M44,40 L44,90 M156,40 L156,90') + p('M30,40 L170,40 L160,20 L40,20 Z'),  # 4 sap, tente
    p('M90,74 C86,60 96,56 92,44 M110,74 C106,60 116,56 112,44'),  # 5 duman
], adimlar=[[1], [0], [2], [3], [4], [5]])

KIZAKTA_PENGUEN = C([
    p('M6,160 C60,150 140,150 194,160 L194,196 L6,196 Z'),  # 0 kar
    p('M30,150 L170,150 C186,150 192,136 186,128 M40,150 L44,138 M160,150 L156,138') + r(36, 126, 126, 14, 4),  # 1 kızak
    e(100, 96, 30, 38),  # 2 gövde
    e(100, 104, 18, 28),  # 3 karın
    ayna(p('M72,90 C60,100 58,116 62,124 C70,114 74,104 76,96 Z')),  # 4 kanatlar
    ayna(nokta(92, 72, 3.5)) + cokgen([(94, 80), (106, 80), (100, 88)]) + c(100, 52, 8) + p('M76,64 C76,44 124,44 124,64 Z'),  # 5 yüz, bere
], adimlar=[[2], [3], [5], [4], [1], [0]])

KUS_YEMLIGI = C([
    r(96, 120, 8, 76),  # 0 direk
    cokgen([(40, 70), (100, 24), (160, 70)]),  # 1 çatı
    r(56, 70, 88, 50) + c(100, 92, 12),  # 2 ev, delik
    r(44, 116, 112, 8, 3),  # 3 tabla
    ayna(e(70, 104, 14, 10) + c(60, 96, 8) + cokgen([(52, 96), (44, 98), (52, 100)]) + nokta(60, 94, 2)),  # 4 kuşlar
    ayna(p('M40,70 C46,76 54,76 60,70 Z')) + ayna(c(30, 30, 3) + c(20, 120, 3)),  # 5 kar, kar taneleri
], adimlar=[[0], [1], [2], [3], [4], [5]])

KAYAKCI_TILKI = C([
    p('M60,180 L190,150 L192,158 L62,188 Z') + cizgi('M70,120 L60,184 M140,110 L150,170'),  # 0 kayaklar, batonlar
    p('M80,130 C60,140 30,150 10,140 C30,130 50,118 72,112 Z'),  # 1 kuyruk
    p('M80,90 C110,90 130,110 126,150 L84,160 C70,140 70,110 80,90 Z'),  # 2 gövde
    cokgen([(86, 50), (84, 20), (100, 40)]) + cokgen([(122, 46), (130, 18), (136, 46)]),  # 3 kulaklar
    p('M110,36 C130,36 140,50 138,64 L160,78 L130,84 C110,90 90,80 86,64 C84,48 94,36 110,36 Z'),  # 4 baş
    nokta(116, 58, 3.5) + nokta(160, 78, 4) + r(84, 84, 46, 8, 4),  # 5 göz, burun, atkı
], adimlar=[[4], [3], [5], [2], [1], [0]])

BATTANIYELI_KEDI = C([
    r(10, 150, 180, 40, 10),  # 0 koltuk
    p('M30,160 C30,110 60,90 100,90 C140,90 170,110 170,160 Z'),  # 1 battaniye
    ''.join(cizgi(f'M{x},{y} L{x + 20},{y}') for x, y in [(50, 130), (90, 120), (130, 134), (60, 150), (110, 150)]),  # 2 battaniye deseni
    ayna(cokgen([(76, 66), (78, 34), (96, 56)])),  # 3 kulaklar
    c(100, 74, 28),  # 4 baş
    ayna(cizgi('M84,72 Q88,76 92,72')) + cokgen([(96, 82), (104, 82), (100, 87)]) + ayna(cizgi('M92,86 L66,82 M92,90 L68,94')),  # 5 uyuyan yüz
], adimlar=[[4], [3], [5], [1], [2], [0]])

BUZDAGI = C([
    deniz(140, 6),  # 0 deniz
    p('M30,140 L60,60 L80,80 L104,30 L130,70 L150,56 L176,140 Z'),  # 1 buzdağı
    cizgi('M104,30 L96,70 L110,90 M60,60 L66,100 M150,56 L146,90'),  # 2 çatlaklar
    p('M40,140 L160,140 L140,190 L60,190 Z'),  # 3 su altı kısmı
    e(150, 118, 10, 16) + e(150, 122, 6, 10) + c(150, 98, 8) + cokgen([(156, 98), (164, 100), (156, 102)]),  # 4 penguen
], adimlar=[[1], [2], [0], [3], [4]])

KARTOPU_ATAN_AYI = C([
    p('M6,170 C60,160 140,160 194,170 L194,196 L6,196 Z'),  # 0 kar
    c(56, 50, 12) + c(104, 50, 12),  # 1 kulaklar
    e(80, 130, 40, 42),  # 2 gövde
    kalin('M110,110 C130,100 140,80 146,64', 16),  # 3 kaldırılmış kol
    c(80, 72, 30),  # 4 baş
    e(80, 84, 12, 9) + e(80, 80, 5, 4, 0, 'currentColor') + nokta(70, 66, 3.5) + nokta(90, 66, 3.5) + r(52, 98, 56, 10, 5),  # 5 yüz, atkı
    c(150, 54, 14) + c(178, 30, 10) + cizgi('M164,44 L170,38'),  # 6 kartopları
], adimlar=[[4], [1], [5], [2], [3], [6, 0]])

KARDINAL_KUSU = C([
    p('M6,150 C60,140 140,140 194,130 L194,140 C140,150 60,150 6,160 Z') + p('M20,146 C30,130 60,130 70,140 C60,150 40,154 20,146 Z'),  # 0 karlı dal
    p('M110,120 L160,170 L140,176 L100,128 Z'),  # 1 kuyruk
    e(100, 104, 34, 30, 20),  # 2 gövde
    p('M90,40 L100,10 L110,44 C130,50 132,80 118,90 L78,90 C66,70 72,46 90,40 Z'),  # 3 baş, tepelik
    p('M70,66 L50,72 L70,80 Z') + p('M76,60 C84,58 92,66 90,78 L74,80 Z'),  # 4 gaga, maske
    nokta(96, 62, 3.5) + p('M100,96 C120,96 136,112 130,128 C116,124 104,112 100,96 Z'),  # 5 göz, kanat
], adimlar=[[3], [4, 5], [2], [1], [0]])

TERLIK = C([
    p('M20,150 C20,120 50,110 80,116 C96,120 100,140 96,160 C90,180 30,180 20,150 Z'),  # 0 terlik 1
    p('M30,140 C34,120 70,116 84,130 C80,150 50,156 30,140 Z') + ''.join(c(x, 120, 6) for x in (40, 56, 72)),  # 1 kürk, ponpon
    p('M104,130 C104,100 134,90 164,96 C180,100 184,120 180,140 C174,160 114,160 104,130 Z'),  # 2 terlik 2
    p('M114,120 C118,100 154,96 168,110 C164,130 134,136 114,120 Z') + c(126, 100, 6) + c(142, 96, 6) + c(158, 100, 6),  # 3 kürk, ponpon
    cizgi('M30,40 l6,0 M33,37 l0,6 M170,30 l6,0 M173,27 l0,6') + r(4, 176, 192, 12, 4),  # 4 yıldızlar, halı
], adimlar=[[0], [1], [2], [3], [4]])

# ================= Taşıtlar =================

HAVA_YASTIKLI_TEKNE = C([
    deniz(170, 5),  # 0 su
    p('M10,150 C10,130 30,124 50,124 L160,124 C186,124 196,136 196,150 C196,166 180,170 160,170 L40,170 C20,170 10,164 10,150 Z'),  # 1 hava yastığı
    p('M30,124 L40,90 L150,90 L170,124 Z'),  # 2 gövde
    ''.join(r(x, 98, 18, 14, 3) for x in (54, 80, 106)) + p('M136,98 L150,98 L160,112 L136,112 Z'),  # 3 camlar
    c(56, 64, 24) + c(56, 64, 8) + cizgi('M56,40 L56,88 M32,64 L80,64') + r(50, 86, 12, 6),  # 4 pervane
], adimlar=[[1], [2], [3], [4], [0]])

MONORAY = C([
    r(80, 150, 40, 46),  # 0 ray direği
    r(10, 140, 180, 12, 4),  # 1 ray
    p('M40,140 L40,60 C40,30 160,30 160,60 L160,140 Z'),  # 2 gövde
    p('M54,56 C60,44 140,44 146,56 L146,96 L54,96 Z'),  # 3 cam
    ayna(c(64, 118, 9)) + r(86, 110, 28, 16, 4),  # 4 farlar, amblem
    ayna(r(44, 132, 20, 8, 3)),  # 5 tutucular
], adimlar=[[1, 0], [2], [3], [4], [5]])

TUK_TUK = C([
    p('M30,130 L30,70 C30,50 50,40 80,40 L150,40 C164,40 170,50 170,64 L170,130 Z'),  # 0 kabin
    r(30, 34, 140, 10, 4),  # 1 tente kenarı
    p('M40,90 L40,70 C40,58 52,52 70,52 L70,90 Z') + p('M120,52 L158,52 L158,90 L120,90 Z'),  # 2 açıklıklar
    r(24, 126, 162, 14, 5),  # 3 taban
    c(50, 150, 16) + c(160, 150, 16) + c(50, 150, 5) + c(160, 150, 5),  # 4 tekerler
    c(100, 100, 10) + r(174, 106, 12, 10, 3),  # 5 amblem, far
], adimlar=[[0], [1], [2], [3], [4], [5]])

CIM_BICME_MAKINESI = C([
    p('M6,176 L194,176 L194,196 L6,196 Z') + ''.join(cizgi(f'M{x},176 L{x - 3},166 M{x + 5},176 L{x + 8},168') for x in range(110, 194, 14)),  # 0 çim
    r(30, 120, 120, 40, 10),  # 1 gövde
    r(50, 100, 50, 24, 6) + r(56, 70, 40, 34, 8),  # 2 koltuk
    cizgi('M120,120 L136,84') + e(138, 82, 12, 4),  # 3 direksiyon
    c(54, 168, 14) + c(130, 162, 20) + c(54, 168, 5) + c(130, 162, 7),  # 4 tekerler
    cizgi('M10,176 L30,166 M14,170 L30,160') + r(150, 130, 18, 20, 4),  # 5 çıkan çim, motor
], adimlar=[[1], [2], [3], [4], [0, 5]])

YOL_SUPURGESI = C([
    p('M10,140 L10,90 L24,70 L64,70 L64,140 Z'),  # 0 kabin
    p('M20,76 L58,76 L58,100 L14,100 Z'),  # 1 cam
    r(64, 80, 120, 60, 10),  # 2 hazne
    c(40, 150, 16) + c(150, 150, 16) + c(40, 150, 5) + c(150, 150, 5),  # 3 tekerler
    c(90, 170, 18) + daire_etrafi(90, 170, 0, 12, lambda a: cizgi('M0,-18 L0,-26')),  # 4 fırça
    r(100, 96, 60, 20, 4) + c(110, 56, 6) + cizgi('M110,62 L110,80'),  # 5 şerit, ışık
], adimlar=[[0, 1], [2], [3], [4], [5]])

SU_BISIKLETI = C([
    deniz(160, 6),  # 0 su
    p('M10,140 C30,160 170,160 190,140 L190,128 L10,128 Z'),  # 1 gövde
    p('M50,128 C50,80 150,80 150,128'),  # 2 kemer
    r(70, 104, 26, 24, 6) + r(104, 104, 26, 24, 6),  # 3 koltuklar
    c(100, 136, 16) + daire_etrafi(100, 136, 0, 6, lambda a: cizgi('M0,-16 L0,-22')),  # 4 pedal çarkı
    p('M150,128 L176,80 L190,82') + c(30, 40, 12),  # 5 dümen, güneş
], adimlar=[[1], [2], [3], [4], [5, 0]])

OTO_TASIYICI = C([
    p('M6,150 L6,100 L18,80 L46,80 L46,150 Z'),  # 0 kabin
    p('M14,86 L40,86 L40,106 L10,106 Z'),  # 1 cam
    cizgi('M50,140 L194,140 M50,96 L194,96 M60,96 L60,140 M190,96 L190,140') + r(50, 136, 146, 8, 3),  # 2 iki katlı rampa
    p('M66,96 L70,80 L90,74 L110,74 L120,86 L130,96 Z') + p('M140,96 L144,80 L164,74 L182,74 L190,96 Z'),  # 3 üst arabalar
    p('M66,136 L70,120 L90,114 L110,114 L120,126 L130,136 Z') + p('M140,136 L144,120 L164,114 L182,114 L190,136 Z'),  # 4 alt arabalar
    c(28, 160, 14) + c(110, 160, 14) + c(170, 160, 14) + c(28, 160, 5) + c(110, 160, 5) + c(170, 160, 5),  # 5 tekerler
], adimlar=[[0, 1], [2], [3], [4], [5]])

KURYE_MOTORU = C([
    c(46, 156, 24) + c(156, 156, 24) + c(46, 156, 7) + c(156, 156, 7),  # 0 tekerler
    p('M46,156 L80,120 L140,120 L156,156 M140,120 L150,70 L170,66'),  # 1 kadro
    p('M60,130 C60,110 130,110 136,130 C130,150 70,150 60,130 Z'),  # 2 gövde
    r(20, 70, 54, 46, 6) + cizgi('M20,84 L74,84'),  # 3 kutu
    e(96, 108, 22, 6) + r(160, 60, 16, 8, 3),  # 4 sele, far
    c(47, 100, 9),  # 5 kutu amblemi
], adimlar=[[0], [1], [2], [3], [4, 5]])

BUZKIRAN_GEMI = C([
    p('M6,130 C30,100 60,96 90,100 L190,104 L180,150 L20,150 Z'),  # 0 gövde
    r(90, 64, 70, 40, 4) + r(110, 40, 40, 24, 4),  # 1 köprü üstü
    ''.join(r(x, 74, 12, 12, 2) for x in (98, 118, 138)) + r(118, 46, 24, 10, 2),  # 2 camlar
    r(60, 40, 18, 60, 3) + p('M58,40 L80,40 L76,30 L62,30 Z'),  # 3 baca
    p('M6,150 L194,150 L194,196 L6,196 Z') + p('M20,156 L40,148 L60,160 Z') + p('M150,156 L176,148 L186,162 Z'),  # 4 buz parçaları
    cizgi('M20,130 L180,130'),  # 5 şerit
], adimlar=[[0], [1], [2], [3], [4, 5]])

YANGIN_UCAGI = C([
    p('M20,90 C20,76 40,70 60,70 L170,70 C186,70 194,80 194,90 C194,100 186,110 170,110 L60,110 C40,110 20,104 20,90 Z'),  # 0 gövde
    p('M90,90 L70,30 L100,30 L130,90 Z'),  # 1 kanat
    p('M30,80 L10,50 L30,50 L50,76 Z'),  # 2 kuyruk
    ''.join(c(x, 86, 5) for x in (150, 166)) + r(110, 106, 50, 10, 3),  # 3 camlar, su deposu
    ''.join(p(f'M{x},122 C{x - 6},136 {x - 6},144 {x},150 C{x + 6},144 {x + 6},136 {x},122 Z') for x in (110, 130, 150)),  # 4 su damlaları
    p('M30,196 L50,160 L60,176 L76,150 L90,196 Z'),  # 5 alev
], adimlar=[[0], [1], [2], [3], [4], [5]])

# ================= Meyve ve sebze =================

GREYFURT = C([
    c(100, 104, 74),  # 0 kabuk
    c(100, 104, 64),  # 1 iç
    daire_etrafi(100, 104, 0, 12, lambda a: p('M-3,-8 L-14,-58 Q0,-62 14,-58 L3,-8 Z')),  # 2 dilimler
    c(100, 104, 6),  # 3 orta
], adimlar=[[0], [1], [2], [3]])

MISKET_LIMONU = C([
    e(80, 110, 56, 44, -20),  # 0 bütün limon
    e(34, 128, 6, 4, -20) + e(128, 92, 6, 4, -20),  # 1 uçlar
    p('M80,66 C80,40 100,24 124,20 C120,44 100,62 80,66 Z'),  # 2 yaprak
    c(150, 150, 34) + c(150, 150, 26),  # 3 dilim
    daire_etrafi(150, 150, 0, 8, lambda a: cizgi('M0,-4 L0,-24')),  # 4 dilim çizgileri
], adimlar=[[0], [1], [2], [3], [4]])

BRUKSELAHANASI = C([
    cizgi('M100,40 L100,196') + ''.join(cizgi(f'M100,{y} L{x},{y - 6}') for x, y in [(60, 70), (140, 92), (60, 116), (140, 140), (60, 162)]),  # 0 sap
    ''.join(c(x, y, 18) for x, y in [(52, 66), (148, 88), (52, 112), (148, 136), (52, 158)]),  # 1 lahanalar
    ''.join(cizgi(f'M{x},{y - 18} C{x - 10},{y - 4} {x - 10},{y + 6} {x},{y + 18} M{x},{y - 18} C{x + 10},{y - 4} {x + 10},{y + 6} {x},{y + 18}')
            for x, y in [(52, 66), (148, 88), (52, 112), (148, 136), (52, 158)]),  # 2 yaprak çizgileri
    p('M100,40 C80,20 70,10 76,4 C90,8 100,20 100,40 Z') + p('M100,40 C120,20 130,10 124,4 C110,8 100,20 100,40 Z'),  # 3 tepe yaprakları
], adimlar=[[0], [1], [2], [3]])

KIZILCIK = C([
    cizgi('M100,10 C90,30 70,40 50,50 M100,10 C110,40 130,50 150,56 M100,10 L100,70'),  # 0 saplar
    p('M100,20 C120,6 150,6 160,20 C140,30 120,30 100,20 Z'),  # 1 yaprak
    e(50, 80, 18, 28) + e(150, 86, 18, 28) + e(100, 104, 20, 30),  # 2 meyveler
    e(64, 150, 18, 28, -20) + e(136, 156, 18, 28, 20),  # 3 dökülen meyveler
    ''.join(c(x - 6, y - 10, 3) for x, y in [(50, 80), (150, 86), (100, 104), (64, 150), (136, 156)]),  # 4 parıltılar
], adimlar=[[0, 1], [2], [3], [4]])

TRABZON_HURMASI = C([
    p('M100,50 C150,50 176,80 176,120 C176,160 140,180 100,180 C60,180 24,160 24,120 C24,80 50,50 100,50 Z'),  # 0 meyve
    daire_etrafi(100, 54, 0, 4, lambda a: p('M0,0 C-10,-6 -16,-14 -14,-22 C-6,-18 0,-10 0,0 Z')),  # 1 çanak yapraklar
    r(96, 22, 8, 22, 3),  # 2 sap
    cizgi('M60,90 C56,110 58,130 66,146'),  # 3 parıltı
], adimlar=[[0], [1], [2], [3]])

GUAVA = C([
    p('M60,40 C100,30 130,60 130,100 C130,150 100,170 70,170 C40,170 16,146 20,100 C24,60 40,44 60,40 Z'),  # 0 bütün guava
    p('M60,40 C56,30 60,20 70,16 M64,30 C80,20 96,24 104,30 C96,40 80,40 64,30 Z'),  # 1 sap, yaprak
    c(150, 150, 36),  # 2 yarım kabuk
    c(150, 150, 26),  # 3 iç
    ''.join(c(150 + dx, 150 + dy, 2.5) for dx, dy in [(-10, -6), (0, -12), (10, -6), (-8, 6), (8, 6), (0, 0), (0, 12)]),  # 4 çekirdekler
], adimlar=[[0], [1], [2], [3], [4]])

YESIL_SOGAN = C([
    ''.join(p(f'M{x - 6},120 L{x - 4},20 Q{x},10 {x + 4},20 L{x + 6},120 Z') for x in (70, 90, 110, 130)),  # 0 yeşil saplar
    ''.join(e(x, 150, 12, 22) for x in (70, 90, 110, 130)),  # 1 beyaz soğanlar
    ''.join(cizgi(f'M{x},172 L{x - 4},186 M{x},172 L{x},188 M{x},172 L{x + 4},186') for x in (70, 90, 110, 130)),  # 2 kökler
    r(56, 116, 88, 14, 5),  # 3 bağ
], adimlar=[[0], [1], [2], [3]])

MAYDANOZ = C([
    cizgi('M100,190 L100,110 M100,150 L70,90 M100,150 L130,90 M100,130 L90,60 M100,130 L114,56'),  # 0 saplar
    ''.join(dalgali(x, y, 14, 7, 3) for x, y in [(66, 80), (134, 80), (88, 50), (116, 46), (100, 96)]),  # 1 yaprak kümeleri
    ''.join(cizgi(f'M{x - 8},{y} L{x + 8},{y} M{x},{y - 8} L{x},{y + 8}') for x, y in [(66, 80), (134, 80), (88, 50), (116, 46), (100, 96)]),  # 2 damarlar
    r(86, 160, 28, 12, 4),  # 3 bağ
], adimlar=[[0], [1], [2], [3]])

KUMKAT = C([
    cizgi('M30,40 C80,40 130,60 170,90'),  # 0 dal
    ''.join(e(x, y, 14, 20, a) for x, y, a in [(60, 74, 10), (100, 88, -10), (140, 110, 15)]),  # 1 meyveler
    ''.join(p(f'M{x},{y} C{x + 10},{y - 16} {x + 30},{y - 16} {x + 34},{y} C{x + 24},{y + 8} {x + 10},{y + 8} {x},{y} Z') for x, y in [(40, 40), (110, 58), (150, 80)]),  # 2 yapraklar
    e(70, 160, 30, 20) + e(70, 160, 22, 14) + daire_etrafi(70, 160, 0, 6, lambda a: cizgi('M0,0 L0,-13')),  # 3 dilim
    ''.join(c(x - 4, y - 8, 2.5) for x, y in [(60, 74), (100, 88), (140, 110)]),  # 4 parıltılar
], adimlar=[[0], [1], [2], [3], [4]])

CARKIFELEK = C([
    c(64, 90, 46),  # 0 bütün meyve
    ''.join(c(x, y, 3) for x, y in [(50, 74), (74, 70), (40, 96), (80, 104), (60, 116)]),  # 1 benekler
    cizgi('M64,44 C64,30 70,20 80,14'),  # 2 sap
    c(140, 140, 46),  # 3 yarım kabuk
    c(140, 140, 36),  # 4 iç
    ''.join(c(140 + dx, 140 + dy, 4) for dx, dy in [(-16, -10), (0, -18), (16, -10), (-18, 8), (18, 8), (0, 0), (-6, 20), (8, 20)]),  # 5 çekirdekler
], adimlar=[[0], [1, 2], [3], [4], [5]])

# ================= Dinozorlar =================

_D = _dino()

POLIS_DINOZOR = C([
    *[ters(x) for x in _D],  # 0–5 dinozor (aynalı)
    ters(p('M110,56 C110,36 160,36 160,56 Z') + r(104, 52, 62, 8, 3) + cokgen(yildiz(134, 44, 6, 2.5))),  # 6 şapka
    r(10, 30, 30, 12, 3) + r(18, 42, 14, 60, 2) + c(25, 22, 6),  # 7 trafik lambası direği
    ters(cizgi('M120,124 L150,110')) + c(48, 120, 10) + c(48, 120, 4),  # 8 düdük
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

CIFTCI_DINOZOR = C([
    r(120, 120, 72, 50, 6) + cizgi('M120,135 L192,135 M120,150 L192,150'),  # 0 saman balyası
    *[g(-10, 30, x, 0.8) for x in _D],  # 1–6 dinozor
    g(-10, 30, e(134, 50, 34, 6) + p('M116,50 C116,32 152,32 152,50 Z'), 0.8),  # 7 hasır şapka
    cizgi('M96,120 L130,30 M124,30 L120,14 M130,30 L130,12 M136,30 L140,14'),  # 8 dirgen
], adimlar=[[5], [6, 7], [2, 3], [4], [1, 8], [0]])

YUZUCU_DINOZOR = C([
    *[g(0, 40, x) for i, x in enumerate(_D) if i != 2],  # 0–4 dinozor (bacaklar suyun altında)
    p('M0,160 Q25,150 50,160 T100,160 T150,160 T200,160 L200,200 L0,200 Z'),  # 5 su
    e(96, 156, 52, 14) + e(96, 156, 34, 7),  # 6 simit
    c(170, 40, 16) + ''.join(cizgi(f'M{x},130 q6,-6 12,0') for x in (20, 160)),  # 7 güneş
], adimlar=[[3], [4], [0, 1], [2], [6], [5, 7]])

TROMPETCI_DINOZOR = C([
    *_D,  # 0–5 dinozor
    p('M144,74 L170,62 C178,56 186,66 186,74 C186,82 178,92 170,86 L144,80 Z') + r(150, 80, 4, 10) + r(160, 80, 4, 10),  # 6 trompet
    cizgi('M172,40 l0,-14 l10,4 M172,40 a4,3 0 1 1 -1,0 M150,24 l0,-14 l10,4 M150,24 a4,3 0 1 1 -1,0'),  # 7 notalar
    r(130, 150, 60, 40, 4) + cizgi('M140,160 L180,160 M140,170 L180,170'),  # 8 nota sehpası
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

FOTOGRAFCI_DINOZOR = C([
    *[ters(g(10, 0, x)) for x in _D],  # 0–5 dinozor (aynalı)
    cizgi('M150,110 L130,190 M150,110 L170,190 M150,110 L150,190'),  # 6 üçayak
    r(124, 80, 52, 34, 5) + c(150, 97, 12) + c(150, 97, 6) + r(130, 72, 14, 8, 2),  # 7 fotoğraf makinesi
    cokgen(yildiz(186, 70, 10, 4, 8)),  # 8 flaş
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

GARSON_DINOZOR = C([
    *[g(0, -14, x) for x in _D],  # 0–5 dinozor (yükseltilmiş)
    e(150, 92, 30, 5) + cizgi('M110,116 L140,96'),  # 6 tepsi
    p('M136,88 L142,64 L150,64 L156,88 Z') + p('M158,88 C158,76 172,76 172,88 Z'),  # 7 bardak, kek
    g(0, -14, p('M104,106 L112,96 L120,106 L112,116 Z'), 1),  # 8 papyon
    r(20, 180, 160, 8, 3),  # 9 zemin
], adimlar=[[3], [4], [0, 1], [2], [5, 8], [6, 7, 9]])

MARANGOZ_DINOZOR = C([
    r(4, 120, 90, 14, 3) + r(12, 134, 10, 56) + r(76, 134, 10, 56),  # 0 tezgâh
    *[g(60, 50, x, 0.7) for x in _D],  # 1–6 dinozor
    r(14, 104, 70, 16, 2) + cizgi('M30,104 L30,120 M50,104 L50,120'),  # 7 tahta
    cizgi('M140,140 L110,108') + r(96, 94, 26, 14, 3),  # 8 çekiç
], adimlar=[[5], [6], [2, 3], [4], [1, 8], [0, 7]])

DAGCI_DINOZOR = C([
    p('M0,196 L0,150 L120,60 L200,120 L200,196 Z'),  # 0 dağ
    *[g(20, -10, x, 0.85, -12) for x in _D],  # 1–6 dinozor (eğik)
    cizgi('M120,60 L120,20') + p('M120,20 L146,28 L120,36 Z'),  # 7 bayrak
    r(30, 70, 26, 34, 6) + cizgi('M43,70 L43,62'),  # 8 sırt çantası
], adimlar=[[5], [6], [2, 3], [4], [1, 8], [0, 7]])

TENISCI_DINOZOR = C([
    r(4, 120, 6, 70) + cizgi('M10,124 L70,124 M10,140 L70,140 M10,156 L70,156 M10,172 L70,172 M24,124 L24,190 M40,124 L40,190 M56,124 L56,190'),  # 0 file
    *[ters(g(20, 10, x, 0.85)) for x in _D],  # 1–6 dinozor (aynalı)
    e(70, 84, 16, 20, -30) + cizgi('M78,100 L94,124'),  # 7 raket
    c(30, 50, 8) + cizgi('M24,46 Q30,52 36,46'),  # 8 top
], adimlar=[[5], [6], [2, 3], [4], [1, 7], [0, 8]])

KAPTAN_DINOZOR = C([
    deniz(176, 6),  # 0 deniz
    p('M10,140 L190,140 L170,180 L30,180 Z'),  # 1 gemi gövdesi
    *[g(40, 10, x, 0.7) for x in _D],  # 2–7 dinozor
    g(40, 10, p('M112,56 C112,40 156,40 156,56 Z') + r(106, 52, 58, 7, 3), 0.7),  # 8 kaptan şapkası
    c(40, 120, 16) + c(40, 120, 5) + daire_etrafi(40, 120, 0, 8, lambda a: cizgi('M0,-16 L0,-22')),  # 9 dümen
], adimlar=[[6], [7, 8], [3, 4], [5], [2, 9], [0, 1]])

# ================= Çiçekler =================

CIGDEM = C([
    p('M6,180 C60,170 140,170 194,180 L194,196 L6,196 Z'),  # 0 toprak
    ''.join(cizgi(f'M{x},176 L{x},120') + p(f'M{x},170 C{x - 10},140 {x - 8},120 {x - 4},110 L{x - 2},170 Z') for x in (50, 100, 150)),  # 1 saplar, yapraklar
    ''.join(p(f'M{x},120 C{x - 22},110 {x - 22},80 {x - 10},64 C{x - 4},76 {x + 4},76 {x + 10},64 C{x + 22},80 {x + 22},110 {x},120 Z') for x in (50, 100, 150)),  # 2 çiçekler
    ''.join(cizgi(f'M{x},120 L{x},84 M{x - 4},84 L{x + 4},84') for x in (50, 100, 150)),  # 3 ortalar
], adimlar=[[0], [1], [2], [3]])

GARDENYA = C([
    ''.join(g(x, y, p('M0,0 C10,-20 40,-24 50,-8 C40,6 14,10 0,0 Z'), 1, a) for x, y, a in [(100, 120, 20), (100, 120, 160), (100, 120, 80), (100, 120, -60)]),  # 0 yapraklar
    daire_etrafi(100, 90, 0, 6, lambda a: p('M0,0 C-20,-10 -24,-36 -8,-46 C4,-40 10,-20 0,0 Z')),  # 1 dış taç
    daire_etrafi(100, 90, 30, 5, lambda a: p('M0,0 C-12,-6 -14,-22 -4,-28 C4,-24 6,-12 0,0 Z')),  # 2 iç taç
    c(100, 90, 6),  # 3 orta
], adimlar=[[0], [1], [2], [3]])

MINE_CICEGI = C([
    cizgi('M60,190 L60,100 M100,190 L100,70 M140,190 L140,96') + ''.join(e(x, 150, 14, 5, a) for x, a in [(50, -30), (110, 30), (130, -30)]),  # 0 saplar, yapraklar
    ''.join(c(cx + dx, cy + dy, 9) for cx, cy in [(60, 90), (100, 60), (140, 86)] for dx, dy in [(0, -12), (11, -4), (7, 10), (-7, 10), (-11, -4)]),  # 1 çiçek kümeleri
    ''.join(c(cx + dx, cy + dy, 2) for cx, cy in [(60, 90), (100, 60), (140, 86)] for dx, dy in [(0, -12), (11, -4), (7, 10), (-7, 10), (-11, -4), (0, 0)]),  # 2 ortalar
], adimlar=[[0], [1], [2]])

KAHKAHA_CICEGI = C([
    cizgi('M30,196 C20,150 60,140 50,110 C40,80 80,60 70,30 C64,14 80,6 90,10'),  # 0 sarmaşık
    ''.join(g(x, y, p('M0,0 C10,-16 30,-16 32,0 C24,12 8,12 0,0 Z'), 1, a) for x, y, a in [(40, 150, -20), (54, 110, 20), (66, 70, -30)]),  # 1 yapraklar
    ''.join(p(f'M{x},{y} L{x - 26},{y - 30} C{x - 20},{y - 46} {x + 20},{y - 46} {x + 26},{y - 30} Z') + c(x, y - 34, 6) for x, y in [(130, 100), (110, 170), (160, 160)]),  # 2 boru çiçekler
    ''.join(cizgi(f'M{x},{y} L{x},{y - 28} M{x},{y} L{x - 16},{y - 34} M{x},{y} L{x + 16},{y - 34}') for x, y in [(130, 100), (110, 170), (160, 160)]),  # 3 çizgiler
], adimlar=[[0], [1], [2], [3]])

PROTEA = C([
    cizgi('M100,140 L100,196') + p('M100,170 C80,160 70,170 70,180 C84,184 94,180 100,170 Z') + p('M100,160 C120,150 130,160 130,170 C116,174 106,170 100,160 Z'),  # 0 sap, yapraklar
    ''.join(g(100, 130, p('M0,0 C-8,-20 -6,-40 0,-50 C6,-40 8,-20 0,0 Z'), 1, a) for a in (-75, -50, -25, 0, 25, 50, 75)),  # 1 dış taç
    p('M100,124 C80,120 74,90 80,70 C90,60 110,60 120,70 C126,90 120,120 100,124 Z'),  # 2 iç
    ''.join(cizgi(f'M{x},{y} l4,-6') for x, y in [(90, 80), (100, 76), (110, 82), (88, 96), (100, 94), (112, 98), (94, 110), (106, 112)]),  # 3 doku
], adimlar=[[0], [1], [2], [3]])

CICEKLI_SALINCAK = C([
    p('M30,20 L170,20 L170,30 L30,30 Z'),  # 0 dal
    cizgi('M50,30 L50,150 M150,30 L150,150'),  # 1 halatlar
    r(36, 150, 128, 14, 4),  # 2 oturak
    ''.join(cicek5(x, y, 0.6) for x, y in [(50, 60), (150, 70), (50, 110), (150, 120), (100, 157)]),  # 3 çiçekler
    ''.join(e(x, y, 8, 4, a) for x, y, a in [(42, 80, -30), (158, 90, 30), (42, 130, 30), (158, 140, -30)]),  # 4 yapraklar
    p('M6,190 C60,180 140,180 194,190 L194,196 L6,196 Z'),  # 5 çimen
], adimlar=[[0], [1], [2], [3], [4], [5]])

CICEKLI_CIT = C([
    ''.join(p(f'M{x},190 L{x},96 L{x + 10},84 L{x + 20},96 L{x + 20},190 Z') for x in (10, 46, 82, 118, 154)),  # 0 çit tahtaları
    r(4, 120, 192, 10, 2) + r(4, 160, 192, 10, 2),  # 1 yatay tahtalar
    ayna(''.join(cicek5(x, y, 0.8) for x, y in [(36, 80), (72, 70), (28, 140)]) + cicek5(100, 64, 0.9)),  # 2 çiçekler
    ayna(''.join(cizgi(f'M{x},{y + 10} L{x},{y + 40}') for x, y in [(36, 80), (72, 70)])),  # 3 saplar
    ayna(e(52, 108, 10, 4, -30) + e(86, 100, 10, 4, 30)),  # 4 yapraklar
], adimlar=[[0], [1], [3], [2], [4]])

CICEKLI_SEMSIYE = C([
    p('M20,90 C20,30 180,30 180,90 C166,80 150,80 140,90 C126,80 112,80 100,90 C88,80 74,80 60,90 C48,80 34,80 20,90 Z'),  # 0 şemsiye
    cizgi('M100,90 L100,170 Q100,184 88,184 Q78,184 78,174') + c(100, 30, 4),  # 1 sap
    ayna(cizgi('M100,34 C80,50 66,70 60,90')),  # 2 kaburgalar
    ayna(cicek5(60, 62, 0.6)) + cicek5(100, 56, 0.7),  # 3 çiçek desenleri
    ayna(''.join(p(f'M{x},{y} C{x - 4},{y + 8} {x + 4},{y + 8} {x},{y} Z') for x, y in [(30, 110), (50, 140), (24, 170)])),  # 4 damlalar
], adimlar=[[0], [1], [2], [3], [4]])

KOVANLI_CICEK = C([
    cizgi('M150,190 L150,90') + p('M150,150 C130,140 116,146 112,156 C126,162 140,160 150,150 Z'),  # 0 sap, yaprak
    daire_etrafi(150, 70, 0, 8, lambda a: e(0, -20, 8, 14)),  # 1 taç
    c(150, 70, 10),  # 2 göbek
    p('M20,180 L20,120 C20,90 90,90 90,120 L90,180 Z') + cizgi('M20,120 L90,120 M20,140 L90,140 M20,160 L90,160') + e(55, 168, 8, 6, 0, 'currentColor'),  # 3 kovan
    ''.join(e(x, y, 7, 5) + e(x - 2, y - 7, 4, 3) + e(x + 4, y - 7, 4, 3) for x, y in [(110, 40), (100, 110), (40, 70)]),  # 4 arılar
    r(6, 180, 188, 10, 3),  # 5 zemin
], adimlar=[[3], [0], [1], [2], [4], [5]])

ACELYA = C([
    p('M60,160 L140,160 L130,196 L70,196 Z') + r(54, 150, 92, 14, 4),  # 0 saksı
    p('M30,150 C20,110 50,70 100,70 C150,70 180,110 170,150 Z'),  # 1 çalı
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 5, lambda a: e(0, -9, 7, 9)) + c(0, 0, 3)) for x, y in [(60, 100), (100, 84), (140, 100), (80, 126), (120, 126), (44, 136), (156, 136)]),  # 2 çiçekler
    ''.join(e(x, y, 7, 3, a) for x, y, a in [(80, 96, 30), (122, 96, -30), (100, 110, 0), (62, 124, -20), (140, 124, 20)]),  # 3 yapraklar
], adimlar=[[0], [1], [3], [2]])

YENI = {
    'vatoz': VATOZ, 'balon-baligi': BALON_BALIGI, 'kakadu': KAKADU, 'goril': GORIL, 'rakun': RAKUN,
    'solucan': SOLUCAN, 'yusufcuk': YUSUFCUK, 'kostebek': KOSTEBEK, 'armadillo': ARMADILLO, 'cekirge': CEKIRGE,
    'caydanlik': CAYDANLIK, 'kestane-arabasi': KESTANE_ARABASI, 'kizakta-penguen': KIZAKTA_PENGUEN,
    'kus-yemligi': KUS_YEMLIGI, 'kayakci-tilki': KAYAKCI_TILKI, 'battaniyeli-kedi': BATTANIYELI_KEDI,
    'buzdagi': BUZDAGI, 'kartopu-atan-ayi': KARTOPU_ATAN_AYI, 'kardinal-kusu': KARDINAL_KUSU, 'terlik': TERLIK,
    'hava-yastikli-tekne': HAVA_YASTIKLI_TEKNE, 'monoray': MONORAY, 'tuk-tuk': TUK_TUK,
    'cim-bicme-makinesi': CIM_BICME_MAKINESI, 'yol-supurgesi': YOL_SUPURGESI, 'su-bisikleti': SU_BISIKLETI,
    'oto-tasiyici': OTO_TASIYICI, 'kurye-motoru': KURYE_MOTORU, 'buzkiran-gemi': BUZKIRAN_GEMI,
    'yangin-ucagi': YANGIN_UCAGI,
    'greyfurt': GREYFURT, 'misket-limonu': MISKET_LIMONU, 'brukselahanasi': BRUKSELAHANASI, 'kizilcik': KIZILCIK,
    'trabzon-hurmasi': TRABZON_HURMASI, 'guava': GUAVA, 'yesil-sogan': YESIL_SOGAN, 'maydanoz': MAYDANOZ,
    'kumkat': KUMKAT, 'carkifelek': CARKIFELEK,
    'polis-dinozor': POLIS_DINOZOR, 'ciftci-dinozor': CIFTCI_DINOZOR, 'yuzucu-dinozor': YUZUCU_DINOZOR,
    'trompetci-dinozor': TROMPETCI_DINOZOR, 'fotografci-dinozor': FOTOGRAFCI_DINOZOR,
    'garson-dinozor': GARSON_DINOZOR, 'marangoz-dinozor': MARANGOZ_DINOZOR, 'dagci-dinozor': DAGCI_DINOZOR,
    'tenisci-dinozor': TENISCI_DINOZOR, 'kaptan-dinozor': KAPTAN_DINOZOR,
    'cigdem': CIGDEM, 'gardenya': GARDENYA, 'mine-cicegi': MINE_CICEGI, 'kahkaha-cicegi': KAHKAHA_CICEGI,
    'protea': PROTEA, 'cicekli-salincak': CICEKLI_SALINCAK, 'cicekli-cit': CICEKLI_CIT,
    'cicekli-semsiye': CICEKLI_SEMSIYE, 'kovanli-cicek': KOVANLI_CICEK, 'acelya': ACELYA,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
