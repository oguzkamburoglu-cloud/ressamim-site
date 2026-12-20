"""Parti 17 (20 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (kus-banyosu, buz-magarasi, karli-degirmen, trafik-isigi, kontrol-kulesi, nar-kasesi,
mantar-evi, mandalina-sepeti, cicekli-agac-evi, gloksinya) x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna, dalgali
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim16  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim9 import _d


def _kar(*xy):
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


def _zemin(y=190):
    return r(0, y, 200, 6, 2)


# ================= Hayvanlar =================

PUMA = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    p('M156,120 C184,128 192,160 176,176 C172,160 166,146 150,136 Z'),  # 1 uzun kuyruk
    r(70,130,14,56,6) + r(92,134,14,52,6) + r(132,134,14,52,6) + r(150,130,14,56,6),  # 2 bacaklar
    e(112,124,52,24),  # 3 gövde
    c(52,92,10) + c(82,88,10),  # 4 kulaklar
    e(66,106,26,24),  # 5 baş
    e(62,120,12,9) + p('M58,112 L66,112 L62,117 Z','currentColor') + nokta(56,100,3.2) + nokta(76,100,3.2) + cizgi('M50,120 L30,118 M74,120 L94,118'),  # 6 ağız, gözler, bıyık
], adimlar=[[5], [4], [6], [3], [2], [1, 0]])

KARAKULAK = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M128,170 C150,170 156,160 150,150 L140,156 C138,162 132,164 124,162 Z'),  # 1 kısa kuyruk
    e(100,150,36,36),  # 2 gövde
    e(82,184,12,6) + e(118,184,12,6),  # 3 patiler
    cokgen([(70,80),(56,24),(88,66)]) + cokgen([(130,80),(144,24),(112,66)]) + cizgi('M56,24 l-4,-14 M144,24 l4,-14'),  # 4 püsküllü uzun kulaklar
    c(100,90,30),  # 5 baş
    nokta(88,86,4) + nokta(112,86,4) + p('M95,98 L105,98 L100,104 Z','currentColor') + cizgi('M100,104 L100,110 M90,112 Q100,118 110,112 M84,78 L80,68 M116,78 L120,68'),  # 6 yüz
], adimlar=[[5], [4], [6], [2], [3, 1, 0]])

GIBON = C([
    cizgi('M10,18 C60,30 140,30 190,18'),  # 0 sarmaşık dal
    cizgi('M64,26 C60,50 60,70 70,90') + cizgi('M140,26 C150,50 146,70 132,88'),  # 1 uzun kollar
    e(100,110,26,32),  # 2 gövde
    cizgi('M88,138 C80,160 84,176 74,186 M112,138 C120,160 116,176 126,186'),  # 3 bacaklar
    c(100,70,20),  # 4 baş
    e(100,76,12,10) + nokta(94,70,2.5) + nokta(106,70,2.5) + cizgi('M96,80 Q100,83 104,80'),  # 5 yüz
    c(62,26,6) + c(142,26,6),  # 6 eller
], adimlar=[[4], [5], [2], [1, 6], [3], [0]])

SAKA_KUSU = C([
    cizgi('M10,150 C60,140 120,150 190,136') + cizgi('M150,142 C160,126 172,120 186,120'),  # 0 dal
    p('M126,104 L176,118 L166,130 Z'),  # 1 kuyruk
    e(100,108,36,26,-10),  # 2 gövde
    p('M80,110 C96,98 130,100 140,114 C120,124 96,124 80,110 Z') + cizgi('M98,110 L130,114'),  # 3 kanat çizgili
    c(66,80,20),  # 4 baş
    e(58,80,9,9) + nokta(64,76,3) + cokgen([(46,80),(32,84),(46,88)]),  # 5 kırmızı yüz, göz, gaga
    r(88,132,4,16) + r(104,132,4,16),  # 6 ayaklar
], adimlar=[[4], [5], [2], [3], [1], [6, 0]])

TURNA = C([
    cizgi('M0,190 L200,190') + cizgi('M30,190 l0,-14 M40,190 l2,-18 M170,190 l-2,-16 M180,190 l0,-12'),  # 0 sazlar
    cizgi('M100,130 L92,188 M112,130 L120,188'),  # 1 uzun bacaklar
    e(110,116,40,22,-8),  # 2 gövde
    p('M130,108 C160,104 176,120 170,136 C160,126 146,124 132,124 Z'),  # 3 kuyruk tüyleri
    cizgi('M76,110 C66,90 64,64 74,46'),  # 4 uzun boyun
    c(76,42,10) + e(76,34,5,3) + cokgen([(66,42),(40,48),(66,46)]) + nokta(78,40,2.2),  # 5 baş, tepe, gaga
], adimlar=[[2], [4], [5], [3], [1], [0]])

YUMAKLA_OYNAYAN_KEDI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    c(156,160,24) + cizgi('M136,150 C150,140 170,170 176,156 M138,170 C150,160 168,180 178,168 M156,136 L156,184'),  # 1 yün yumağı
    cizgi('M132,160 C110,176 80,180 60,176'),  # 2 açılan ip
    p('M40,160 C14,156 8,130 20,118 C24,114 30,118 26,124 C20,140 30,150 46,150 Z'),  # 3 kuyruk
    e(70,150,36,28),  # 4 gövde
    cokgen([(70,82),(66,54),(88,72)]) + cokgen([(118,82),(124,54),(100,72)]),  # 5 kulaklar
    c(94,98,28),  # 6 baş
    nokta(84,94,4) + nokta(104,94,4) + p('M90,106 L98,106 L94,111 Z','currentColor') + cizgi('M94,111 Q90,116 86,113 M94,111 Q98,116 102,113'),  # 7 yüz
    e(118,170,14,8,-20) + e(90,182,12,6),  # 8 patiler
], adimlar=[[6], [5], [7], [4], [8], [1, 2], [3, 0]])

KUS_BANYOSU = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    ayna(p('M70,190 L80,176 L100,176 Z')) + r(90,110,20,68,3),  # 1 ayak, sütun
    p('M40,100 C40,124 160,124 160,100 Z') + r(36,94,128,10,5),  # 2 çanak
    cizgi('M50,100 Q75,94 100,100 Q125,106 150,100'),  # 3 su
    ayna(e(64,80,14,12) + c(52,68,8) + cokgen([(44,68),(36,70),(44,72)]) + nokta(50,66,1.8) + p('M74,80 L86,74 L84,86 Z')),  # 4 iki kuş
    ayna(c(80,140,3) + c(70,150,2)),  # 5 damlalar
], adimlar=[[2], [1], [3], [4], [5, 0]])

PIRANA = C([
    deniz(30,4) + ''.join(c(x, y, 3) for x, y in [(150,60),(160,46),(40,150)]),  # 0 su yüzü, kabarcıklar
    p('M140,104 L184,78 L178,104 L184,130 Z'),  # 1 kuyruk
    p('M80,80 L98,44 L116,80 Z') + p('M80,130 L96,162 L112,130 Z'),  # 2 yüzgeçler
    p('M30,104 C40,60 120,56 146,104 C120,152 40,148 30,104 Z'),  # 3 gövde
    cokgen([(36,112),(42,118),(48,112),(54,118),(60,112)], False) + cizgi('M32,112 L66,112'),  # 4 dişli ağız
    c(56,92,7) + nokta(56,92,3) + cizgi('M110,84 Q118,104 110,124'),  # 5 göz, solungaç
    cizgi('M16,186 C24,170 16,160 24,150 M186,186 C178,170 186,160 178,150'),  # 6 yosunlar
], adimlar=[[3], [1], [2], [4, 5], [0, 6]])

KAPLAN_YAVRUSU = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M136,168 C170,172 182,146 168,132 C164,128 158,132 162,138 C168,152 156,160 134,158 Z'),  # 1 kuyruk
    e(100,150,40,34),  # 2 gövde
    c(70,62,12) + c(130,62,12),  # 3 kulaklar
    c(100,88,32),  # 4 baş
    nokta(88,84,4.5) + nokta(112,84,4.5) + e(100,102,12,9) + p('M95,96 L105,96 L100,101 Z','currentColor') + cizgi('M100,101 L100,106'),  # 5 yüz
    cizgi('M100,56 L100,68 M90,58 L92,68 M110,58 L108,68 M70,90 L80,92 M130,90 L120,92 M72,140 L84,146 M128,140 L116,146 M74,160 L86,162 M126,160 L114,162'),  # 6 çizgiler
    e(82,184,12,6) + e(118,184,12,6),  # 7 patiler
], adimlar=[[4], [3], [5], [2], [7], [6], [1, 0]])

AHIRDAKI_AT = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    p('M20,190 L20,70 L100,24 L180,70 L180,190 Z'),  # 1 ahır
    r(50,92,100,98,2),  # 2 kapı boşluğu
    cizgi('M50,140 L150,140 M50,140 L100,92 M150,140 L100,92'),  # 3 kapı tahtaları
    p('M70,140 C60,110 70,90 92,92 L116,98 C126,102 126,116 116,118 L104,116 C100,124 104,134 100,140 Z'),  # 4 atın başı
    p('M70,116 C66,100 74,92 82,92') + nokta(100,104,3) + c(118,110,2),  # 5 yele, göz, burun
    cokgen([(86,94),(92,80),(96,95)]),  # 6 kulak
    r(84,40,32,22,2) + cizgi('M100,40 L100,62 M84,51 L116,51'),  # 7 pencere
], adimlar=[[1], [2], [7], [4], [6, 5], [3, 0]])

# ================= Kış =================

KARDAN_SINCAP = C([
    _zemin(),  # 0 kar
    p('M130,176 C176,170 186,110 150,80 C140,72 124,80 132,92 C152,112 150,150 124,160 Z'),  # 1 kardan kabarık kuyruk
    e(96,150,34,36),  # 2 gövde
    cokgen([(80,70),(76,46),(92,62)]) + cokgen([(112,70),(116,46),(102,62)]),  # 3 kulaklar
    c(96,90,24),  # 4 baş
    nokta(88,86,3) + nokta(104,86,3) + c(96,96,3,'currentColor') + cizgi('M96,99 L96,104'),  # 5 kömür gözler, burun
    rr(72,108,48,8,3,0) + rr(110,110,8,24,3,10),  # 6 atkı
    e(96,184,20,6) + c(80,140,6) + c(112,140,6),  # 7 kozalak, eller
], adimlar=[[4], [3], [5], [2], [6], [1], [7, 0]])

KIZAKLI_TAVSAN = C([
    cizgi('M0,170 L200,120') + _kar((30,40),(160,30),(100,70)),  # 0 yokuş, kar taneleri
    r(40,138,110,10,4,) + cizgi('M40,160 C40,150 150,124 168,124 C176,124 176,134 168,134'),  # 1 kızak tahtası ve kayağı
    e(94,120,26,22),  # 2 gövde
    e(76,72,7,22,-10) + e(96,70,7,22,10),  # 3 uzun kulaklar
    c(88,94,18),  # 4 baş
    nokta(82,92,3) + nokta(96,92,3) + c(89,100,2.5,'currentColor') + r(72,108,34,6,3),  # 5 yüz, atkı
    c(118,128,6) + cizgi('M70,110 L50,130'),  # 6 kuyruk, ip
], adimlar=[[4], [3], [5], [2], [1], [6, 0]])

KAYAKCI_KOPEK = C([
    cizgi('M0,188 L200,140') + _kar((40,40),(150,30)),  # 0 yamaç
    rr(30,160,140,6,3,-14) + cizgi('M40,40 L60,176 M150,40 L160,150'),  # 1 kayak ve batonlar
    e(100,130,26,30),  # 2 gövde, mont
    e(78,92,8,18,20) + e(122,92,8,18,-20),  # 3 sarkık kulaklar
    c(100,92,22),  # 4 baş
    e(100,102,10,7) + nokta(92,88,3) + nokta(108,88,3) + c(100,98,3,'currentColor'),  # 5 yüz
    p('M80,80 C80,58 120,58 120,80 Z') + c(100,58,6),  # 6 bere
    c(70,120,6) + c(132,120,6),  # 7 eldivenler
], adimlar=[[4], [3, 5], [6], [2], [7], [1, 0]])

KAKAO_ICEN_AYI = C([
    r(0,176,200,20,2),  # 0 masa
    e(98,140,44,40),  # 1 gövde
    c(66,56,12) + c(130,56,12),  # 2 kulaklar
    c(98,82,32),  # 3 baş
    e(98,96,12,9) + nokta(86,78,3.5) + nokta(110,78,3.5) + e(98,90,5,3,0,'currentColor'),  # 4 yüz
    r(110,120,34,38,6) + p('M144,128 C158,128 158,150 144,150'),  # 5 kupa
    cizgi('M118,112 C114,100 124,96 120,84 M130,112 C126,100 136,96 132,84'),  # 6 buhar
    c(108,140,9) + c(148,140,9),  # 7 pençeler
    ''.join(c(x, 116, 3) for x in (118, 126, 134)),  # 8 marşmelov
], adimlar=[[3], [2], [4], [1], [5], [7], [6, 8, 0]])

BUZ_MAGARASI = C([
    _zemin(),  # 0 kar
    p('M10,190 C10,80 60,30 100,30 C140,30 190,80 190,190 Z'),  # 1 dış kaya
    p('M50,190 C50,110 74,80 100,80 C126,80 150,110 150,190 Z'),  # 2 mağara ağzı
    ayna(cokgen([(62,104),(68,130),(74,100)]) + cokgen([(80,86),(86,114),(92,84)])),  # 3 sarkıtlar
    ayna(cizgi('M30,90 L46,110 M24,130 L40,140')),  # 4 buz çatlakları
    ayna(c(80,160,10) + cokgen([(72,152),(80,136),(88,152)])),  # 5 buz kristalleri
], adimlar=[[1], [2], [3], [4], [5, 0]])

KUTUP_KURDU = C([
    _zemin(),  # 0 kar
    p('M150,140 C180,140 192,120 186,100 C176,120 162,124 148,126 Z'),  # 1 kabarık kuyruk
    r(64,140,14,46,5) + r(84,142,14,44,5) + r(128,142,14,44,5) + r(148,140,14,46,5),  # 2 bacaklar
    e(112,130,48,24),  # 3 gövde
    cokgen([(48,78),(52,54),(64,74)]) + cokgen([(68,74),(76,52),(82,76)]),  # 4 sivri kulaklar
    p('M50,80 C60,72 80,72 88,82 L90,108 C80,118 62,118 50,108 L24,104 C18,100 20,92 28,92 Z'),  # 5 baş ve burun
    nokta(62,90,3) + nokta(78,90,3) + c(24,98,3.5,'currentColor') + cizgi('M30,106 L46,108'),  # 6 yüz
    _kar((150,40),(40,30),(110,60)),  # 7 kar
], adimlar=[[5], [4], [6], [3], [2], [1, 0, 7]])

KIZAKTA_KARDAN_ADAM = C([
    cizgi('M0,120 L200,190'),  # 0 yokuş
    rr(30,124,120,10,4,19) + cizgi('M24,110 C14,120 30,134 40,130'),  # 1 kızak
    c(96,118,30),  # 2 alt kar topu
    c(96,72,22),  # 3 baş
    nokta(88,68,3) + nokta(104,68,3) + cokgen([(96,74),(124,80),(96,80)]),  # 4 kömür gözler, havuç burun
    r(80,36,32,16,2) + r(72,50,48,6,2),  # 5 silindir şapka
    cizgi('M70,100 L40,84 M122,100 L150,80') + rr(74,88,44,8,3,0),  # 6 dal kollar, atkı
    ''.join(nokta(96, y, 3) for y in (104, 118, 132)) + _kar((30,40),(170,40),(160,110)),  # 7 düğmeler, kar
], adimlar=[[2], [3], [4], [5], [6], [1], [7, 0]])

KARDAN_KURBAGA = C([
    _zemin(),  # 0 kar
    e(100,148,56,38),  # 1 gövde
    c(66,92,18) + c(134,92,18),  # 2 göz tümsekleri
    e(100,110,46,28),  # 3 baş
    nokta(66,92,6) + nokta(134,92,6) + cizgi('M74,118 Q100,134 126,118'),  # 4 kömür gözler, gülümseme
    e(56,184,18,6) + e(144,184,18,6),  # 5 ayaklar
    rr(64,132,72,8,3,0) + rr(118,136,8,22,3,-10),  # 6 atkı
], adimlar=[[1], [3], [2], [4], [5], [6, 0]])

KARLI_DEGIRMEN = C([
    _zemin(),  # 0 kar
    p('M70,190 L80,80 L120,80 L130,190 Z'),  # 1 kule
    p('M74,82 C74,40 126,40 126,82 Z') + p('M70,62 C80,40 120,40 130,62 L124,72 C112,58 88,58 76,72 Z'),  # 2 kubbe ve kar
    ayna(rr(18,40,74,14,2,40)) + ayna(rr(18,40,74,14,2,-40)),  # 3 kanatlar
    c(100,82,8),  # 4 göbek
    r(90,150,20,40,10) + r(88,110,24,22,3),  # 5 kapı, pencere
    _kar((20,120),(180,120),(30,160),(170,160)),  # 6 kar taneleri
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

KARLI_BANK = C([
    _zemin(),  # 0 kar
    r(150,40,8,150,2) + p('M140,40 L168,40 L162,20 L146,20 Z') + r(142,14,24,8,3),  # 1 sokak lambası
    r(20,120,120,12,4) + r(20,96,120,10,4) + r(20,80,120,10,4),  # 2 bank tahtaları
    r(28,132,8,58,2) + r(124,132,8,58,2),  # 3 ayaklar
    p('M18,80 C40,68 120,68 142,80 Z') + p('M18,120 C40,110 120,110 142,120 Z'),  # 4 üstündeki kar
    e(60,112,10,8) + c(52,104,6) + cokgen([(46,104),(40,106),(46,108)]) + nokta(52,102,1.5),  # 5 bankta küçük kuş
    _kar((40,30),(100,50),(180,100),(70,160)),  # 6 kar taneleri
], adimlar=[[2], [3], [4], [1], [5], [6, 0]])

# ================= Taşıtlar =================

KAGNI = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    r(96,96,96,40,4) + cizgi('M96,116 L192,116'),  # 1 tahta kasa
    c(144,152,32) + cizgi('M144,120 L144,184 M112,152 L176,152 M122,130 L166,174 M166,130 L122,174') + c(144,152,7),  # 2 tahta tekerlek
    e(56,120,34,22),  # 3 öküz gövdesi
    r(30,134,10,52,4) + r(50,136,10,50,4) + r(68,136,10,50,4) + r(80,134,10,52,4),  # 4 bacaklar
    e(22,104,14,16) + cizgi('M14,92 C4,86 6,76 14,80 M30,92 C40,86 40,76 32,80') + nokta(20,102,2.5),  # 5 baş, boynuzlar
    cizgi('M36,96 L96,116'),  # 6 boyunduruk oku
    ''.join(e(x, 90, 10, 8) for x in (116, 140, 164)),  # 7 saman çuvalları
], adimlar=[[1], [2], [3], [5], [4], [6, 7, 0]])

OTOPARK = C([
    r(0,170,200,26,2),  # 0 zemin
    cizgi('M10,120 L10,170 M70,120 L70,170 M130,120 L130,170 M190,120 L190,170'),  # 1 park çizgileri
    r(16,126,48,28,8) + r(24,112,32,18,6),  # 2 birinci araba
    _teker(28,158,8) + _teker(52,158,8),  # 3 tekerler
    r(136,126,48,28,8) + r(144,112,32,18,6),  # 4 ikinci araba
    _teker(148,158,8) + _teker(172,158,8),  # 5 tekerler
    r(84,30,32,32,6) + p('M94,56 L94,36 L104,36 C112,36 112,48 104,48 L94,48'),  # 6 P tabelası
    r(98,62,4,58),  # 7 direk
], adimlar=[[0], [1], [2, 3], [4, 5], [6, 7]])

TRAFIK_ISIGI = C([
    _zemin(),  # 0 yol
    r(92,110,16,80,3),  # 1 direk
    r(70,20,60,100,12),  # 2 kutu
    c(100,42,12) + c(100,70,12) + c(100,98,12),  # 3 lambalar
    ayna(p('M70,36 L56,36 L64,50 L70,50 Z') + p('M70,64 L56,64 L64,78 L70,78 Z') + p('M70,92 L56,92 L64,106 L70,106 Z')),  # 4 siperlikler
    ayna(r(30,160,40,10,2)),  # 5 yaya geçidi
], adimlar=[[2], [3], [4], [1], [5, 0]])

BATISKAF = C([
    deniz(20,4),  # 0 su
    c(100,112,44),  # 1 küre gövde
    r(76,52,48,24,6) + r(94,36,12,18,3),  # 2 üst kule
    c(100,112,18) + c(100,112,10),  # 3 lomboz
    ayna(r(40,104,16,16,3) + c(34,112,4)),  # 4 yan ışıklar
    ayna(cizgi('M70,150 L54,176 M130,150 L146,176')) + r(40,176,120,6,3),  # 5 ayaklar
    ''.join(c(x, y, 3) for x, y in [(160,70),(168,56),(30,150)]) + cizgi('M10,190 C20,176 12,166 20,156'),  # 6 kabarcıklar, yosun
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

YOLCU_VAGONU = C([
    cizgi('M4,176 L196,176') + ''.join(r(x, 178, 14, 6, 1) for x in range(8, 186, 24)),  # 0 ray ve traversler
    r(12,74,176,86,10),  # 1 vagon gövdesi
    p('M8,80 C40,56 160,56 192,80 Z'),  # 2 kubbeli çatı
    ''.join(r(x, 90, 26, 26, 4) for x in (24, 60, 114, 150)) + r(92,92,18,60,3),  # 3 pencereler, kapı
    cizgi('M12,128 L92,128 M110,128 L188,128'),  # 4 şerit
    _teker(46,164,12) + _teker(154,164,12),  # 5 tekerler
], adimlar=[[1], [2], [3], [4], [5], [0]])

OTOBUS_DURAGI = C([
    cizgi('M0,188 L200,188'),  # 0 kaldırım
    r(20,40,8,148,2) + r(172,40,8,148,2) + r(14,30,172,14,4),  # 1 direkler, çatı
    r(32,56,136,80,4),  # 2 cam pano
    r(44,142,112,10,4) + r(52,152,8,36) + r(140,152,8,36),  # 3 bank
    c(184,70,12) + r(182,82,4,20),  # 4 durak tabelası
    c(76,118,10) + e(76,146,14,18) + r(116,120,26,22,4) + r(124,114,10,6,2),  # 5 bekleyen çocuk, çanta
], adimlar=[[1], [2], [3], [4], [5, 0]])

KONTEYNER_VINCI = C([
    deniz(176,4),  # 0 su
    r(30,40,10,150) + r(110,40,10,150) + r(20,30,170,12,3),  # 1 vinç ayakları ve kolu
    r(150,42,8,30) + r(132,72,44,24,3),  # 2 halat ve asılı konteyner
    cizgi('M140,76 L140,92 M150,76 L150,92 M160,76 L160,92 M170,76 L170,92'),  # 3 konteyner oluğu
    r(40,140,70,26,3) + r(46,114,58,26,3),  # 4 yığılı konteynerler
    r(14,166,186,12,4),  # 5 iskele
    r(60,10,30,20,3),  # 6 kabin
], adimlar=[[1], [6], [2, 3], [4], [5, 0]])

KOPRUDEKI_TREN = C([
    deniz(180,4),  # 0 nehir
    r(0,120,200,12,2) + ''.join(p(f'M{x},132 L{x},180 C{x + 10},152 {x + 40},152 {x + 50},180 L{x + 50},132 Z') for x in (0, 75, 150)),  # 1 kemerli köprü
    r(20,82,56,36,6) + r(28,66,22,18,3) + r(60,62,10,22,2),  # 2 lokomotif, kabin, baca
    r(86,86,50,32,6) + r(144,86,50,32,6),  # 3 vagonlar
    ''.join(c(x, 118, 6) for x in (34, 62, 100, 122, 158, 180)),  # 4 tekerler
    c(70,46,8) + c(84,32,10) + c(102,22,12),  # 5 duman
], adimlar=[[1], [2], [3], [4], [5, 0]])

KONTROL_KULESI = C([
    _zemin(),  # 0 zemin
    p('M84,190 L88,80 L112,80 L116,190 Z'),  # 1 kule gövdesi
    p('M60,80 L140,80 L150,40 L50,40 Z'),  # 2 cam kabin
    r(46,30,108,12,4) + r(96,8,8,22),  # 3 çatı, anten
    ayna(cizgi('M76,42 L72,78')) + cizgi('M100,42 L100,78'),  # 4 cam bölmeleri
    r(92,160,16,30,4) + ayna(r(18,180,36,4,2)),  # 5 kapı, pist çizgileri
], adimlar=[[1], [2], [3], [4], [5, 0]])

ELEKTRIKLI_SCOOTER = C([
    cizgi('M0,186 L200,186'),  # 0 yol
    r(40,156,110,12,5),  # 1 basamak
    cizgi('M142,160 L160,50') + r(140,44,40,8,4),  # 2 gidon
    _teker(40,170,14) + _teker(150,170,14),  # 3 tekerler
    r(70,148,30,10,3) + c(166,62,5),  # 4 batarya, far
], adimlar=[[1], [2], [3], [4, 0]])

# ================= Meyve ve sebze =================

MANDALINA_SEPETI = C([
    cizgi('M0,188 L200,188'),  # 0 masa
    p('M36,110 C36,70 164,70 164,110') + p('M40,110 C40,78 160,78 160,110'),  # 1 sap
    ''.join(c(x, y, 18) for x, y in [(70,112),(100,104),(130,112),(86,90),(116,90)]),  # 2 mandalinalar
    ayna(e(80,74,7,3,-30)) + e(100,88,7,3),  # 3 yapraklar
    p('M28,116 L172,116 L156,186 L44,186 Z'),  # 4 sepet
    cizgi('M36,140 L164,140 M40,164 L160,164 M70,116 L72,186 M100,116 L100,186 M130,116 L128,186'),  # 5 örgü
], adimlar=[[4], [1], [2], [3], [5, 0]])

NAR_KASESI = C([
    cizgi('M0,188 L200,188'),  # 0 masa
    p('M30,120 C30,184 170,184 170,120 Z') + r(70,180,60,8,3),  # 1 kase
    c(76,98,24) + c(124,98,24),  # 2 iki nar
    ayna(cokgen([(68,74),(76,62),(84,74)])),  # 3 taç uçları
    ayna(e(100,112,10,14) + ''.join(c(x, y, 3) for x, y in [(94,104),(104,108),(96,118)])),  # 4 açık nar taneleri
    ayna(c(50,128,4) + c(62,134,4)),  # 5 dökülen taneler
], adimlar=[[1], [2], [3], [4], [5, 0]])

HAVUC_YIYEN_TAVSAN = C([
    cizgi('M0,188 L200,188'),  # 0 çimen
    p('M150,188 C140,150 130,130 128,118 C136,116 142,118 146,124 C152,140 160,170 160,188 Z'),  # 1 havuç
    cizgi('M130,116 C122,100 124,90 132,84 M136,116 C134,100 142,92 150,90'),  # 2 havuç yaprakları
    e(78,150,34,32),  # 3 gövde
    e(64,54,8,26,-10) + e(88,52,8,26,10),  # 4 kulaklar
    c(78,94,22),  # 5 baş
    nokta(70,90,3) + nokta(86,90,3) + c(78,100,3,'currentColor') + r(74,104,8,6,1),  # 6 yüz, dişler
    c(44,160,8) + e(100,140,10,7,-30),  # 7 kuyruk, pati
], adimlar=[[5], [4], [6], [3], [7], [1, 2, 0]])

MANTAR_EVI = C([
    cizgi('M0,190 L200,190'),  # 0 çimen
    r(66,110,68,80,10),  # 1 sap gövde
    p('M20,114 C20,40 180,40 180,114 Z'),  # 2 şapka çatı
    ayna(c(56,80,9) + c(84,60,7)) + c(100,92,8),  # 3 benekler
    r(88,150,24,40,12) + nokta(106,172,2),  # 4 kapı
    ayna(c(78,130,8)),  # 5 yuvarlak pencereler
    ayna(cicek5(30,180,0.6)),  # 6 çiçekler
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

KAYISI_AGACI = C([
    cizgi('M0,190 L200,190'),  # 0 çimen
    p('M90,190 L94,120 L106,120 L110,190 Z') + cizgi('M100,130 L76,108 M100,128 L126,104'),  # 1 gövde, dallar
    dalgali(100,82,58,12,6),  # 2 taç
    ''.join(c(x, y, 7) for x, y in [(70,70),(96,56),(124,64),(140,90),(80,98),(110,94),(60,92)]),  # 3 kayısılar
    ''.join(c(x, 186, 6) for x in (60, 140)),  # 4 yere düşenler
    r(140,160,40,26,3),  # 5 kasa
], adimlar=[[1], [2], [3], [4, 5, 0]])

PATATES_TARLASI = C([
    cizgi('M0,110 L200,110'),  # 0 toprak üstü
    ''.join(cizgi(f'M{x},110 C{x - 6},90 {x - 16},80 {x - 18},72 M{x},110 C{x + 6},90 {x + 16},80 {x + 18},72') + e(x - 18, 70, 6, 4) + e(x + 18, 70, 6, 4) for x in (40, 100, 160)),  # 1 yapraklar
    r(0,110,200,80,2),  # 2 toprak kesiti
    ''.join(e(x, y, 14, 10) for x, y in [(30,140),(56,160),(96,136),(118,166),(158,142),(178,168)]),  # 3 patatesler
    cizgi('M40,110 L30,130 M100,110 L96,126 M160,110 L158,132'),  # 4 kökler
], adimlar=[[2], [0], [1], [4], [3]])

BOGURTLEN_CALISI = C([
    cizgi('M0,188 L200,188'),  # 0 çimen
    cizgi('M100,188 C90,140 60,110 30,90 M100,188 C110,140 140,110 170,86 M100,188 L100,70'),  # 1 dallar
    ''.join(p(f'M{x},{y} C{x - 14},{y - 10} {x - 10},{y - 26} {x},{y - 20} C{x + 10},{y - 26} {x + 14},{y - 10} {x},{y} Z') for x, y in [(40,100),(80,120),(130,118),(160,96),(100,80),(70,160),(140,158)]),  # 2 yapraklar
    ''.join(dalgali(x, y, 7, 6, 2) for x, y in [(56,112),(112,108),(146,124),(90,90),(60,140),(124,146),(160,80),(36,82)]),  # 3 böğürtlenler
    r(150,164,40,24,3),  # 4 kova
], adimlar=[[1], [2], [3], [4, 0]])

ANANAS_TARLASI = C([
    cizgi('M0,190 L200,190') + cizgi('M0,150 L200,150'),  # 0 sıra çizgileri
    ''.join(e(x, 130, 14, 18) for x in (40, 100, 160)),  # 1 arka sıradaki ananaslar
    ''.join(cokgen([(x - 10, 114), (x, 92), (x + 10, 114)]) for x in (40, 100, 160)),  # 2 arka yapraklar
    ''.join(e(x, 168, 18, 22) for x in (70, 130)),  # 3 öndeki ananaslar
    ''.join(cokgen([(x - 14, 148), (x - 4, 120), (x, 146), (x + 4, 120), (x + 14, 148)]) for x in (70, 130)),  # 4 ön yapraklar
    c(170,40,18) + cizgi('M170,12 L170,4 M196,40 L192,40 M150,22 L146,18'),  # 5 güneş
], adimlar=[[0], [1, 2], [3, 4], [5]])

SEBZE_EL_ARABASI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M40,110 L160,110 L144,150 L56,150 Z'),  # 1 kasa
    cizgi('M160,116 L196,92 M144,150 L150,180'),  # 2 kollar, ayak
    _teker(50,166,18),  # 3 tekerlek
    c(76,100,16) + e(112,98,22,14) + p('M140,108 C140,80 150,70 154,66 C158,72 156,94 150,108 Z'),  # 4 domates, lahana, havuç
    cizgi('M76,84 L72,76 M154,66 L150,54 M154,66 L162,58') + cizgi('M100,90 Q112,80 124,90'),  # 5 saplar
], adimlar=[[1], [2], [3], [4], [5, 0]])

LIMONLU_SURAHI = C([
    cizgi('M0,188 L200,188'),  # 0 masa
    p('M64,60 L136,60 L144,180 L56,180 Z'),  # 1 sürahi
    ayna(cizgi('M64,60 L56,44 L80,44')) + p('M144,80 C172,84 172,140 140,140'),  # 2 ağız, kulp
    cizgi('M60,96 L140,96'),  # 3 su yüzü
    c(100,130,18) + cizgi('M100,112 L100,148 M84,124 L116,136 M84,136 L116,124'),  # 4 limon dilimi
    ayna(e(78,112,6,3,-30)) + c(86,160,4) + c(116,154,4),  # 5 nane yaprakları, kabarcıklar
], adimlar=[[1], [2], [3], [4], [5, 0]])

# ================= Dinozor meslekleri =================

TRAMBOLINCI_DINOZOR = C([
    e(100,172,90,14) + cizgi('M20,172 L26,196 M180,172 L174,196 M100,186 L100,196'),  # 0 trambolin
    *_d(20,-10,0.7),  # 1–6 havada dinozor
    cizgi('M44,148 C40,140 48,136 44,128 M150,150 C154,142 146,138 150,130'),  # 7 zıplama çizgileri
])

ESKRIMCI_DINOZOR = C([
    _zemin(),  # 0 pist
    *_d(-2,40,0.7, ek_sonra=[cizgi('M126,122 L196,72') + c(126,122,6)]),  # 1–7 dinozor, kılıç
])

HENTBOLCU_DINOZOR = C([
    _zemin(),  # 0 saha
    r(130,60,64,100,2) + cizgi('M140,60 L140,160 M150,60 L150,160 M160,60 L160,160 M170,60 L170,160 M180,60 L180,160 M130,80 L194,80 M130,100 L194,100 M130,120 L194,120 M130,140 L194,140'),  # 1 kale ağı
    *_d(-2,44,0.66, ek_sonra=[c(128,64,14) + cizgi('M116,60 C124,56 132,56 140,60')]),  # 2–8 dinozor, top
])

KSILOFONCU_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(0,30,0.66),  # 1–6 dinozor
    ''.join(r(96 + i * 16, 140 - i * 2, 14, 28 - i * 3, 2) for i in range(6)) + cizgi('M92,170 L192,170 M100,170 L106,190 M186,170 L180,190'),  # 7 ksilofon
    cizgi('M86,112 L112,140 M92,116 L130,136') + c(112,140,4) + c(130,136,4),  # 8 tokmaklar
])

VIYOLONSELCI_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(4,30,0.66, True),  # 1–6 dinozor
    p('M40,64 C26,70 26,96 38,104 C20,112 20,160 50,172 C80,160 80,112 62,104 C74,96 74,70 60,64 Z') + cizgi('M50,20 L50,64 M50,172 L50,190 M44,120 L56,120 M44,140 L56,140'),  # 7 viyolonsel
    cizgi('M8,126 L100,118'),  # 8 yay
])

SIMITCI_DINOZOR = C([
    _zemin(),  # 0 kaldırım
    *_d(-2,30,0.66),  # 1–6 dinozor
    e(150,92,40,8) + c(150,80,12) + c(150,80,4) + c(128,84,10) + c(128,84,3) + c(172,84,10) + c(172,84,3),  # 7 başta simit tablası
    cizgi('M120,96 L136,92'),  # 8 kol tutuşu
])

CAYCI_DINOZOR = C([
    _zemin(),  # 0 zemin
    *_d(2,30,0.66,True),  # 1–6 dinozor (aynalı: sağda, çaycıdan farklı dursun)
    cizgi('M78,110 L50,96 M22,96 L50,96 L50,76') + c(50,74,4),  # 7 askılı tepsi
    ''.join(p(f'M{x - 6},120 L{x + 6},120 L{x + 4},100 L{x - 4},100 Z') + e(x, 120, 8, 3) for x in (30, 50, 70)) + p('M24,120 L76,120 L72,124 L28,124 Z'),  # 8 ince belli bardaklar ve tepsi
])

YONETMEN_DINOZOR = C([
    _zemin(),  # 0 set
    r(140,130,40,6,2) + cizgi('M144,136 L136,190 M176,136 L184,190 M140,160 L180,160') + r(140,100,40,26,2),  # 1 yönetmen sandalyesi
    *_d(-2,40,0.62),  # 2–7 dinozor
    p('M104,70 L146,60 L148,72 L106,82 Z') + r(106,82,42,26,2) + cizgi('M114,66 L120,78 M126,63 L132,75 M138,61 L144,73'),  # 8 klaket
])

KUKLACI_DINOZOR = C([
    r(110,120,90,70,2) + r(104,112,96,12,3),  # 0 kukla sahnesi
    *_d(-6,40,0.62),  # 1–6 dinozor
    cizgi('M126,40 L126,96 M144,40 L144,96 M120,40 L150,40') + c(135,104,10) + p('M124,114 L146,114 L150,140 L120,140 Z'),  # 7 ipli kukla
    p('M120,112 L130,100 L140,112 L150,100 L160,112 Z'),  # 8 perde
])

KITAPCI_DINOZOR = C([
    r(120,20,76,170,3) + cizgi('M120,70 L196,70 M120,120 L196,120 M120,170 L196,170'),  # 0 kitap rafı
    ''.join(r(124 + i * 12, 30 + (i % 2) * 6, 10, 40 - (i % 2) * 6, 1) for i in range(6)) + ''.join(r(124 + i * 12, 80 + (i % 3) * 4, 10, 40 - (i % 3) * 4, 1) for i in range(6)),  # 1 kitaplar
    *_d(-6,40,0.6),  # 2–7 dinozor
    r(80,122,24,30,2) + cizgi('M92,122 L92,152'),  # 8 tuttuğu kitap
])

# ================= Çiçekler =================

GAZANYA = C([
    cizgi('M0,190 L200,190'),  # 0 toprak
    cizgi('M100,190 L100,120') + e(80,170,20,6,-30) + e(120,170,20,6,30),  # 1 sap, yapraklar
    ''.join(g(100, 90, e(0, -40, 10, 26), 1, a) for a in range(0, 360, 30)),  # 2 taç yapraklar
    ''.join(g(100, 90, e(0, -26, 5, 10), 1, a) for a in range(15, 375, 30)),  # 3 desen lekeleri
    c(100,90,16) + c(100,90,7),  # 4 göbek
], adimlar=[[4], [2], [3], [1, 0]])

HELIKONYA = C([
    cizgi('M0,190 L200,190'),  # 0 toprak
    cizgi('M100,190 C96,150 104,110 100,30'),  # 1 zikzak sap
    ''.join(p(f'M100,{y} L{100 + s * 54},{y - 20} C{100 + s * 40},{y + 6} {100 + s * 20},{y + 10} 100,{y + 12} Z') for y, s in [(46,1),(76,-1),(106,1),(136,-1)]),  # 2 gaga biçimli kılçıklar
    ''.join(e(100 + s * 70, 168, 30, 10, s * 20) for s in (-1, 1)),  # 3 alt yapraklar
], adimlar=[[1], [2], [3, 0]])

GLOKSINYA = C([
    cizgi('M0,190 L200,190'),  # 0 masa
    p('M66,150 L134,150 L126,190 L74,190 Z') + r(60,140,80,12,4),  # 1 saksı
    ayna(e(64,132,30,12,-10)),  # 2 kadife yapraklar
    ayna(cizgi('M90,140 L68,110')) + cizgi('M100,140 L100,90'),  # 3 saplar
    ayna(dalgali(64,96,14,5,3)) + dalgali(100,72,16,5,3),  # 4 kadife çan çiçekler
    ayna(c(64,96,6) + nokta(62,94,1.8) + nokta(67,99,1.8)) + c(100,72,7) + nokta(98,70,2) + nokta(103,75,2),  # 5 çiçek ağızları, benekler
], adimlar=[[1], [2], [3], [4], [5, 0]])

INKA_ZAMBAGI = C([
    p('M70,150 L130,150 L136,190 L64,190 Z'),  # 0 vazo
    cizgi('M100,150 L80,70 M100,150 L100,60 M100,150 L124,72'),  # 1 saplar
    ''.join(g(x, y, ''.join(g(0, 0, e(0, -12, 6, 12), 1, a) for a in range(0, 360, 60)) + c(0, 0, 4), 0.9) for x, y in [(80,66),(100,50),(124,68)]),  # 2 altı yapraklı çiçekler
    ''.join(cizgi(f'M{x - 3},{y - 6} l-2,-4 M{x + 3},{y - 6} l2,-4') for x, y in [(80,66),(100,50),(124,68)]),  # 3 çizgili desen
    e(80,110,14,5,-40) + e(122,110,14,5,40),  # 4 yapraklar
], adimlar=[[0], [1], [2], [3, 4]])

CICEKLI_KAPLUMBAGA = C([
    cizgi('M0,186 L200,186'),  # 0 çimen
    e(40,140,16,12) + nokta(34,136,2.5) + cizgi('M30,146 Q36,150 42,146'),  # 1 baş
    r(60,160,16,24,6) + r(132,160,16,24,6),  # 2 ayaklar
    p('M48,160 C48,90 160,90 160,160 Z'),  # 3 kabuk
    cizgi('M56,160 L152,160 M80,110 L80,160 M104,100 L104,160 M128,110 L128,160'),  # 4 kabuk desen
    cicek5(84,92,0.7) + cicek5(110,80,0.8) + cicek5(134,96,0.6),  # 5 sırttaki çiçekler
], adimlar=[[3], [1], [2], [4], [5, 0]])

CICEKLI_TIRTIL = C([
    cizgi('M0,180 C60,170 140,190 200,176'),  # 0 yaprak sapı
    ''.join(c(x, y, 16) for x, y in [(160,150),(132,142),(104,146),(76,140)]),  # 1 boğumlar
    c(44,120,22),  # 2 baş
    nokta(36,116,3) + nokta(52,116,3) + cizgi('M38,128 Q44,134 50,128') + cizgi('M36,100 L28,82 M50,100 L56,82'),  # 3 yüz, antenler
    cicek5(28,80,0.5) + cicek5(56,80,0.5) + ''.join(cicek5(x, y - 18, 0.45) for x, y in [(160,150),(104,146)]),  # 4 anten çiçekleri, sırt çiçekleri
    ''.join(cizgi(f'M{x},{y + 16} l0,8') for x, y in [(160,150),(132,142),(104,146),(76,140)]),  # 5 ayaklar
], adimlar=[[2], [1], [3], [4], [5, 0]])

CICEKLI_AGAC_EVI = C([
    cizgi('M0,190 L200,190'),  # 0 çimen
    p('M88,190 L92,110 L108,110 L112,190 Z'),  # 1 ağaç gövdesi
    dalgali(100,60,58,12,5),  # 2 taç
    r(64,90,72,40,3) + p('M58,92 L100,64 L142,92 Z'),  # 3 kulübe
    r(92,104,16,26,2) + ayna(r(72,102,12,12,2)),  # 4 kapı, pencereler
    ayna(cicek5(64,130,0.5) + cicek5(80,134,0.4)) + ayna(cizgi('M86,130 L86,186')) + ayna(cizgi('M86,140 L114,140 M86,160 L114,160 M86,180 L114,180')),  # 5 saksılar, merdiven
    ayna(cicek5(60,40,0.6) + cicek5(80,26,0.5)) + cicek5(100,30,0.6),  # 6 taçtaki çiçekler
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

CICEKLI_ZURAFA = C([
    cizgi('M0,190 L200,190'),  # 0 çimen
    r(70,130,10,60,4) + r(88,130,10,60,4) + r(130,130,10,60,4) + r(148,130,10,60,4),  # 1 bacaklar
    e(114,124,50,22),  # 2 gövde
    p('M70,120 L58,40 L76,36 L90,116 Z'),  # 3 uzun boyun
    e(54,36,20,13,-10) + cizgi('M50,22 L48,12 M60,22 L62,12') + c(48,10,3) + c(62,10,3),  # 4 baş, boynuzlar
    nokta(52,32,2.5) + c(38,40,2),  # 5 göz, burun
    cicek5(44,6,0.4) + cicek5(66,4,0.4) + cicek5(74,24,0.35),  # 6 başta çiçek tacı
    ''.join(c(x, y, 5) for x, y in [(100,118),(124,128),(146,118),(68,80),(74,104)]),  # 7 benekler
], adimlar=[[2], [3], [4], [5], [1], [6, 7, 0]])

CICEKLI_TAVSAN = C([
    cizgi('M0,188 L200,188'),  # 0 çimen
    e(100,150,36,34),  # 1 gövde
    e(84,52,9,28,-8) + e(116,52,9,28,8),  # 2 kulaklar
    c(100,96,26),  # 3 baş
    nokta(90,92,3) + nokta(110,92,3) + c(100,102,3,'currentColor') + cizgi('M100,105 Q94,112 90,108 M100,105 Q106,112 110,108'),  # 4 yüz
    ''.join(cicek5(x, y, 0.45) for x, y in [(82,72),(100,68),(118,72)]),  # 5 çiçek tacı
    cizgi('M100,180 L100,140 M94,150 L100,140 L106,150') + cicek5(100,132,0.55) + e(80,180,12,6) + e(120,180,12,6),  # 6 elinde çiçek, patiler
], adimlar=[[3], [2], [4], [1], [6], [5, 0]])

CICEKLI_DENIZ_FENERI = C([
    deniz(182,4),  # 0 deniz
    p('M40,190 C50,160 150,160 160,190 Z'),  # 1 kaya
    p('M80,166 L88,60 L112,60 L120,166 Z'),  # 2 fener gövdesi
    cizgi('M84,130 L116,130 M86,96 L114,96'),  # 3 şeritler
    r(80,40,40,22,3) + p('M76,42 L100,20 L124,42 Z'),  # 4 lamba odası, çatı
    ''.join(cicek5(x, y, 0.5) for x, y in [(56,170),(70,160),(132,160),(146,170)]),  # 5 kayadaki çiçekler
    cizgi('M120,50 L160,40 M120,54 L160,64') + r(94,140,12,26,5),  # 6 ışık, kapı
], adimlar=[[2], [4], [3], [1], [5], [6, 0]])


YENI = {
    'puma': PUMA, 'karakulak': KARAKULAK, 'gibon': GIBON, 'saka-kusu': SAKA_KUSU, 'turna': TURNA,
    'yumakla-oynayan-kedi': YUMAKLA_OYNAYAN_KEDI, 'kus-banyosu': KUS_BANYOSU, 'pirana': PIRANA,
    'kaplan-yavrusu': KAPLAN_YAVRUSU, 'ahirdaki-at': AHIRDAKI_AT,
    'kardan-sincap': KARDAN_SINCAP, 'kizakli-tavsan': KIZAKLI_TAVSAN, 'kayakci-kopek': KAYAKCI_KOPEK,
    'kakao-icen-ayi': KAKAO_ICEN_AYI, 'buz-magarasi': BUZ_MAGARASI, 'kutup-kurdu': KUTUP_KURDU,
    'kizakta-kardan-adam': KIZAKTA_KARDAN_ADAM, 'kardan-kurbaga': KARDAN_KURBAGA, 'karli-degirmen': KARLI_DEGIRMEN, 'karli-bank': KARLI_BANK,
    'kagni': KAGNI, 'otopark': OTOPARK, 'trafik-isigi': TRAFIK_ISIGI, 'batiskaf': BATISKAF,
    'yolcu-vagonu': YOLCU_VAGONU, 'otobus-duragi': OTOBUS_DURAGI, 'konteyner-vinci': KONTEYNER_VINCI,
    'koprudeki-tren': KOPRUDEKI_TREN, 'kontrol-kulesi': KONTROL_KULESI, 'elektrikli-scooter': ELEKTRIKLI_SCOOTER,
    'mandalina-sepeti': MANDALINA_SEPETI, 'nar-kasesi': NAR_KASESI, 'havuc-yiyen-tavsan': HAVUC_YIYEN_TAVSAN,
    'mantar-evi': MANTAR_EVI, 'kayisi-agaci': KAYISI_AGACI, 'patates-tarlasi': PATATES_TARLASI,
    'bogurtlen-calisi': BOGURTLEN_CALISI, 'ananas-tarlasi': ANANAS_TARLASI, 'sebze-el-arabasi': SEBZE_EL_ARABASI,
    'limonlu-surahi': LIMONLU_SURAHI,
    'trambolinci-dinozor': TRAMBOLINCI_DINOZOR, 'eskrimci-dinozor': ESKRIMCI_DINOZOR,
    'hentbolcu-dinozor': HENTBOLCU_DINOZOR, 'ksilofoncu-dinozor': KSILOFONCU_DINOZOR,
    'viyolonselci-dinozor': VIYOLONSELCI_DINOZOR, 'simitci-dinozor': SIMITCI_DINOZOR, 'cayci-dinozor': CAYCI_DINOZOR,
    'yonetmen-dinozor': YONETMEN_DINOZOR, 'kuklaci-dinozor': KUKLACI_DINOZOR, 'kitapci-dinozor': KITAPCI_DINOZOR,
    'gazanya': GAZANYA, 'helikonya': HELIKONYA, 'gloksinya': GLOKSINYA, 'inka-zambagi': INKA_ZAMBAGI,
    'cicekli-kaplumbaga': CICEKLI_KAPLUMBAGA, 'cicekli-tirtil': CICEKLI_TIRTIL, 'cicekli-agac-evi': CICEKLI_AGAC_EVI,
    'cicekli-zurafa': CICEKLI_ZURAFA, 'cicekli-tavsan': CICEKLI_TAVSAN, 'cicekli-deniz-feneri': CICEKLI_DENIZ_FENERI,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
