"""Parti 18 (21 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (garaj, hangar, karli-saat-kulesi, karli-ciftlik, sera, kavun-sepeti, agapantus,
cicekli-cadir, cicekli-baykus, demiryolu-gecidi) x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim17  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim9 import _d


def _kar(*xy):
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


def _zemin(y=190):
    return r(0, y, 200, 6, 2)


# ================= Hayvanlar =================

VOMBAT = C([
    cizgi('M0,186 L200,186') + cizgi('M150,186 C160,170 180,166 196,170'),  # 0 yer, toprak tümseği
    r(58,150,20,36,8) + r(120,150,20,36,8),  # 1 kısa bacaklar
    e(100,134,62,40),  # 2 tombul gövde
    c(52,78,10) + c(84,72,10),  # 3 kulaklar
    e(66,104,34,28),  # 4 baş
    e(46,112,13,10) + nokta(46,110,4) + nokta(60,98,3) + nokta(80,96,3) + cizgi('M42,122 Q48,126 54,122'),  # 5 burun, gözler, ağız
], adimlar=[[4], [3], [5], [2], [1], [0]])

KAPIBARA = C([
    deniz(176,4),  # 0 su
    r(70,140,16,40,6) + r(130,140,16,40,6),  # 1 bacaklar
    p('M40,120 C40,80 150,74 170,104 C182,126 168,150 140,152 L70,152 C50,152 40,140 40,120 Z'),  # 2 fıçı gövde
    c(56,74,7) + c(76,70,7),  # 3 küçük kulaklar
    p('M30,104 C26,80 50,70 70,76 C84,80 90,100 80,112 L40,118 C34,116 30,112 30,104 Z'),  # 4 kutu gibi baş
    nokta(62,88,3) + e(34,104,5,4) + nokta(34,104,2) + cizgi('M34,112 L44,112'),  # 5 göz, burun, ağız
    p('M86,54 L76,40 L100,46 L104,34 L114,50 L104,60 Z'),  # 6 başındaki kuş
], adimlar=[[4], [3], [5], [2], [1], [6, 0]])

IGUANA = C([
    cizgi('M0,170 C60,160 140,176 200,166'),  # 0 dal
    p('M150,134 C176,140 194,120 190,96 C186,110 176,120 160,122 Z'),  # 1 kuyruk
    r(64,140,10,30,4) + r(124,140,10,30,4),  # 2 bacaklar
    e(104,130,56,20),  # 3 uzun gövde
    ''.join(ucgen(x, 108 + abs(x - 100) * 0.05, 6, 12) for x in range(60, 150, 14)),  # 4 sırt dikenleri
    p('M24,118 C24,98 48,92 62,104 L66,126 C50,132 30,130 24,118 Z'),  # 5 baş
    nokta(42,110,3) + c(52,130,7) + cizgi('M26,120 L46,122'),  # 6 göz, gıdı, ağız
], adimlar=[[5], [6], [3], [4], [1], [2, 0]])

ORKA = C([
    deniz(30,5),  # 0 su yüzü
    p('M150,110 L190,80 L182,112 L192,142 Z'),  # 1 kuyruk
    p('M96,76 L110,36 L124,80 Z'),  # 2 sırt yüzgeci
    p('M14,118 C20,74 120,70 160,112 C120,150 30,154 14,118 Z'),  # 3 gövde
    e(48,100,12,6,-10) + p('M40,128 C70,146 110,142 130,128 C110,132 70,134 40,128 Z'),  # 4 göz lekesi, beyaz karın
    p('M70,134 L60,164 L88,140 Z'),  # 5 yan yüzgeç
    nokta(40,108,2.6) + cizgi('M16,120 Q28,126 40,122'),  # 6 göz, ağız
], adimlar=[[3], [1], [2], [5], [4, 6], [0]])

GUVERCIN = C([
    r(0,176,200,20) + cizgi('M40,176 L40,196 M100,176 L100,196 M160,176 L160,196'),  # 0 kaldırım taşları
    r(94,150,4,24) + r(108,150,4,24) + cizgi('M90,174 L102,174 M104,174 L116,174'),  # 1 ayaklar
    p('M140,110 L186,128 L176,140 L132,128 Z'),  # 2 kuyruk
    e(104,124,46,32),  # 3 gövde
    p('M90,118 C110,104 140,110 148,126 C126,134 104,132 90,118 Z') + cizgi('M110,120 L132,124 M108,126 L128,130'),  # 4 kanat
    c(64,84,20),  # 5 baş
    nokta(60,80,3) + cokgen([(46,88),(32,92),(46,94)]) + p('M76,100 C80,110 74,118 68,112 Z'),  # 6 göz, gaga, boyun parlaklığı
    ''.join(e(x, 184, 4, 3) for x in (20, 60, 170)),  # 7 yemler
], adimlar=[[5], [6], [3], [4], [2], [1, 0, 7]])

KOBAY = C([
    cizgi('M0,186 L200,186'),  # 0 talaş zemin
    r(150,150,40,36,4) + cizgi('M150,160 L190,160') + e(170,148,22,6),  # 1 yem kabı
    e(56,182,10,6) + e(108,182,10,6),  # 2 patiler
    p('M28,140 C28,104 70,92 104,96 C136,100 140,140 128,170 C110,184 46,184 34,170 C30,160 28,150 28,140 Z'),  # 3 yumurta gövde
    cizgi('M70,96 C66,120 76,150 60,176 M104,100 C112,130 100,160 110,178'),  # 4 tüy lekeleri
    e(100,104,9,7) + e(54,100,9,7),  # 5 kulaklar
    nokta(66,120,4) + nokta(96,120,4) + e(80,136,6,4) + cizgi('M80,140 L80,146 M74,148 Q80,152 86,148'),  # 6 yüz
], adimlar=[[3], [5], [6], [4], [2], [1, 0]])

AKSOLOTL = C([
    cizgi('M0,190 L200,190') + cizgi('M20,190 C16,170 26,160 20,140 M180,190 C184,170 174,160 180,144'),  # 0 kum, yosun
    p('M120,130 C160,128 190,110 196,88 C176,104 150,112 120,114 Z'),  # 1 kuyruk
    r(66,140,8,22,3) + r(104,140,8,22,3) + cizgi('M60,162 l6,0 l6,0 M98,162 l14,0'),  # 2 bacaklar
    e(94,128,40,18),  # 3 gövde
    ''.join(cizgi(f'M{x},{y} l{dx},{dy}') + c(x + dx, y + dy, 4) for x, y, dx, dy in
            [(40,84,-16,-14),(36,96,-22,-2),(40,108,-18,10),(88,84,16,-14),(92,96,22,-2),(88,108,18,10)]),  # 4 tüylü solungaçlar
    e(64,96,28,22),  # 5 baş
    nokta(54,92,3) + nokta(74,92,3) + cizgi('M52,106 Q64,114 76,106'),  # 6 gülen yüz
    c(150,60,5) + c(160,40,4) + c(146,26,3),  # 7 kabarcıklar
], adimlar=[[5], [4], [6], [3], [1], [2, 0, 7]])

DENIZ_PAPAGANI = C([
    p('M0,196 L0,170 C40,150 90,156 120,168 C150,160 180,164 200,172 L200,196 Z'),  # 0 kaya
    r(86,148,6,22) + r(104,148,6,22) + p('M80,170 L94,170 L92,164 Z') + p('M100,170 L114,170 L112,164 Z'),  # 1 turuncu ayaklar
    e(98,116,34,40),  # 2 gövde
    p('M98,90 C120,92 130,120 124,150 C114,148 104,130 98,116 Z'),  # 3 kanat
    p('M80,140 C70,110 78,90 98,88 C104,110 100,130 92,148 Z'),  # 4 beyaz göğüs
    c(98,60,26),  # 5 baş
    p('M70,58 C56,56 50,64 54,72 C62,74 70,70 72,66 Z') + cizgi('M58,62 L66,62 M56,68 L66,68') + nokta(88,56,3) + e(90,64,8,4),  # 6 çizgili gaga, göz, yüz
], adimlar=[[5], [6], [2], [4, 3], [1], [0]])

TARSIYER = C([
    cizgi('M60,0 C70,60 66,120 74,200') + cizgi('M66,100 C90,96 120,90 140,70'),  # 0 ağaç gövdesi, dal
    cizgi('M116,170 C140,180 150,196 170,190'),  # 1 ince uzun kuyruk
    e(104,140,26,36),  # 2 gövde
    p('M84,170 L70,186 L86,186 Z') + p('M124,170 L138,186 L122,186 Z') + c(80,120,6) + c(128,120,6),  # 3 ayaklar, eller
    c(72,52,12) + c(136,52,12),  # 4 kulaklar
    c(104,80,32),  # 5 baş
    c(90,78,13) + c(118,78,13) + nokta(90,78,6) + nokta(118,78,6) + p('M101,92 L107,92 L104,96 Z','currentColor') + cizgi('M98,102 Q104,106 110,102'),  # 6 kocaman gözler
], adimlar=[[5], [6], [4], [2], [3], [1, 0]])

KASUAR = C([
    cizgi('M0,190 L200,190') + cizgi('M10,190 l4,-20 l4,20 M180,190 l4,-18 l4,18'),  # 0 yer, otlar
    cizgi('M96,140 L90,186 L80,190 M90,186 L98,190 M120,140 L126,186 L116,190 M126,186 L134,190'),  # 1 bacaklar
    p('M70,120 C70,90 150,80 170,120 C176,140 150,152 110,150 C86,150 70,140 70,120 Z') + cizgi('M100,110 L110,130 M120,104 L130,128 M140,108 L148,130'),  # 2 tüylü gövde
    p('M70,116 C60,90 58,60 64,44 L76,44 C80,64 84,90 88,110 Z'),  # 3 mavi boyun
    p('M60,30 C60,10 80,10 80,30 Z'),  # 4 tepelik
    c(70,40,12) + cokgen([(58,42),(40,48),(58,48)]) + nokta(72,38,2.5),  # 5 baş, gaga, göz
    e(68,62,4,8) + e(76,62,4,8),  # 6 kırmızı sarkıtlar
], adimlar=[[2], [3], [5], [4, 6], [1], [0]])

# ================= Kış =================

KARDAN_ASLAN = C([
    p('M0,196 L0,178 C60,168 140,170 200,178 L200,196 Z'),  # 0 kar
    c(100,150,40),  # 1 kar gövde
    ''.join(c(100 + 46 * x, 86 + 46 * y, 12) for x, y in
            [(-1,0),(-0.7,-0.7),(0,-1),(0.7,-0.7),(1,0),(0.7,0.7),(-0.7,0.7)]),  # 2 kartopu yele
    c(100,86,34),  # 3 baş
    nokta(88,80,4) + nokta(112,80,4) + p('M94,92 L106,92 L100,98 Z','currentColor') + cizgi('M100,98 Q92,104 88,100 M100,98 Q108,104 112,100'),  # 4 yüz
    r(60,118,80,8,4) + r(118,118,10,26,3),  # 5 atkı
    c(100,140,3,'currentColor') + c(100,156,3,'currentColor') + cizgi('M60,150 L36,136 M140,150 L164,136'),  # 6 düğmeler, dal kollar
    _kar((20,30),(176,24),(30,120)),  # 7 kar taneleri
], adimlar=[[1], [3], [2], [4], [5], [6, 0, 7]])

KAYAKCI_PANDA = C([
    p('M0,196 L0,150 L200,186 L200,196 Z'),  # 0 karlı yokuş
    cizgi('M20,148 L180,176') + cizgi('M30,160 L184,188'),  # 1 kayaklar
    cizgi('M64,120 L40,168 M136,124 L150,176') + c(40,168,5) + c(150,176,5),  # 2 batonlar
    e(100,130,34,30),  # 3 gövde
    r(76,150,14,16,4) + r(112,154,14,16,4) + c(64,120,8) + c(136,124,8),  # 4 bacaklar, eller
    c(76,52,11) + c(124,52,11),  # 5 kulaklar
    c(100,76,28),  # 6 baş
    e(88,74,8,10,-20) + e(112,74,8,10,20) + nokta(88,74,3) + nokta(112,74,3) + e(100,88,5,3,0,'currentColor') + p('M74,62 C80,40 120,40 126,62 Z'),  # 7 göz lekeleri, burun, bere
], adimlar=[[6], [5], [7], [3], [4], [2], [1, 0]])

KIZAKLI_TILKI = C([
    p('M0,196 L0,176 C60,160 140,160 200,140 L200,196 Z'),  # 0 karlı tepe
    r(40,150,110,12,4) + cizgi('M40,172 C80,166 120,160 170,146 M60,162 L56,170 M130,156 L128,164'),  # 1 kızak
    p('M130,140 C160,140 180,120 176,100 C168,116 150,124 130,124 Z'),  # 2 kabarık kuyruk
    e(96,128,30,22),  # 3 gövde
    p('M90,104 C70,104 60,90 62,74 L76,44 L86,66 L100,62 L112,40 L120,72 C122,92 110,104 90,104 Z'),  # 4 sivri kulaklı baş
    nokta(82,78,3) + nokta(104,78,3) + c(92,92,3,'currentColor') + r(70,102,52,8,4) + r(110,102,8,22,3),  # 5 yüz, atkı
    cizgi('M120,134 L150,138'),  # 6 ip tutan pati
], adimlar=[[4], [5], [3], [2], [1, 6], [0]])

KARLI_CIFTLIK = C([
    p('M0,196 L0,178 C60,172 140,172 200,178 L200,196 Z'),  # 0 kar
    ayna(cizgi('M10,178 L10,150 M30,178 L30,150 M4,160 L40,160')),  # 1 çitler
    r(54,96,92,82,2),  # 2 ambar
    p('M44,100 L100,50 L156,100 Z') + p('M50,96 L100,56 L150,96 C130,90 70,90 50,96 Z'),  # 3 karlı çatı
    r(80,130,40,48,2) + cizgi('M80,130 L120,178 M120,130 L80,178'),  # 4 kapı
    c(100,82,10) + cizgi('M90,82 L110,82 M100,72 L100,92'),  # 5 yuvarlak pencere
    ayna(_kar((26,40),(46,18))),  # 6 kar taneleri
], adimlar=[[2], [3], [4], [5], [1], [6, 0]])

SOMINE_BASINDA_KEDI = C([
    r(0,186,200,10),  # 0 halı
    r(100,40,96,140,4) + r(94,36,108,12,3),  # 1 şömine
    r(116,100,64,80,30) + cizgi('M120,170 L176,170'),  # 2 ocak boşluğu
    p('M128,170 C126,146 140,136 148,118 C152,138 170,146 166,170 Z') + r(124,168,48,8,3),  # 3 ateş, odunlar
    p('M74,168 C96,170 100,150 90,140 C86,136 82,140 84,146 C88,156 80,160 72,160 Z'),  # 4 kuyruk
    e(50,156,34,24),  # 5 kıvrılmış gövde
    cokgen([(22,126),(20,104),(36,118)]) + cokgen([(52,124),(58,102),(42,116)]),  # 6 kulaklar
    c(38,136,18) + cizgi('M30,136 Q34,140 38,136 M40,136 Q44,140 48,136') + p('M36,142 L40,142 L38,145 Z','currentColor'),  # 7 baş, uyuyan gözler
], adimlar=[[1], [2], [3], [5], [7, 6], [4, 0]])

KAYAKCI_FIL = C([
    p('M0,196 L0,186 L200,150 L200,196 Z'),  # 0 yokuş
    cizgi('M10,184 L196,152') + cizgi('M18,194 L198,162'),  # 1 kayaklar
    r(70,148,18,24,6) + r(116,140,18,24,6),  # 2 bacaklar
    e(104,124,42,32),  # 3 gövde
    e(150,90,18,26,20),  # 4 kulak
    c(130,86,28),  # 5 baş
    p('M112,100 C100,120 90,124 80,118 C76,114 80,110 86,112 C96,114 104,104 108,94 Z'),  # 6 hortum
    nokta(136,80,3) + p('M108,62 C110,40 150,40 154,62 Z') + c(130,36,7),  # 7 göz, ponponlu bere
], adimlar=[[5], [6], [4, 7], [3], [2], [1, 0]])

KARLI_SAAT_KULESI = C([
    p('M0,196 L0,180 C60,174 140,174 200,180 L200,196 Z'),  # 0 kar
    r(70,70,60,110,2),  # 1 kule gövdesi
    r(90,150,20,30,8) + ayna(r(78,110,10,16,2)),  # 2 kapı, pencereler
    c(100,82,20) + nokta(100,82,2) + cizgi('M100,82 L100,68 M100,82 L110,86'),  # 3 saat
    p('M64,70 L100,20 L136,70 Z') + p('M70,66 L100,26 L130,66 C116,60 84,60 70,66 Z'),  # 4 karlı çatı
    ayna(_kar((30,50),(40,120))),  # 5 kar taneleri
], adimlar=[[1], [4], [3], [2], [5, 0]])

KARDAN_YUNUS = C([
    p('M0,196 L0,176 C60,168 140,168 200,176 L200,196 Z'),  # 0 kar
    p('M150,134 L182,120 L174,146 L186,170 L150,152 Z'),  # 1 kuyruk
    p('M30,116 C40,70 130,64 160,140 C120,170 40,168 30,116 Z'),  # 2 kar gövde
    p('M96,72 L112,46 L120,78 Z') + p('M84,150 L70,174 L100,158 Z'),  # 3 yüzgeçler
    p('M30,116 L10,118 L30,126 Z') + nokta(52,102,3.5) + cizgi('M28,126 Q40,132 54,126'),  # 4 burun, göz, gülüş
    p('M44,84 C40,66 70,60 76,78 Z') + c(56,66,6),  # 5 ponponlu bere
    _kar((30,40),(170,40),(140,90)),  # 6 kar taneleri
], adimlar=[[2], [1], [3], [4], [5], [6, 0]])

KARDA_GEYIK = C([
    p('M0,196 L0,180 C60,172 140,176 200,170 L200,196 Z'),  # 0 kar
    ''.join(cokgen([(x, 180), (x + 14, 140), (x + 28, 180)]) for x in (150, 168)),  # 1 karlı çamlar
    r(62,140,9,40,3) + r(80,140,9,40,3) + r(110,140,9,40,3) + r(128,140,9,40,3),  # 2 ince bacaklar
    e(98,132,46,22),  # 3 gövde
    p('M56,126 C50,100 46,80 50,64 L66,66 C66,90 70,110 74,122 Z'),  # 4 boyun
    e(50,60,18,13,-10) + e(70,50,10,5,-30) + e(30,50,10,5,30),  # 5 baş, kulaklar
    cizgi('M44,48 C40,30 30,26 24,14 M36,32 L24,30 M56,46 C60,28 70,24 76,12 M64,30 L78,28'),  # 6 boynuzlar
    nokta(48,58,2.5) + c(36,66,3,'currentColor') + ''.join(c(x, y, 3) for x, y in [(90,124),(104,128),(118,122)]),  # 7 göz, burun, benekler
], adimlar=[[5], [6], [4, 7], [3], [2], [1, 0]])

KIZAKLI_FARE = C([
    p('M0,196 L0,186 L200,160 L200,196 Z'),  # 0 yokuş
    p('M30,150 L150,134 L152,146 L32,162 Z') + cizgi('M20,176 C60,172 120,160 170,148 C180,146 184,138 178,134'),  # 1 kızak
    cizgi('M140,128 C170,120 184,100 176,86'),  # 2 ince kuyruk
    e(96,124,32,22,-8),  # 3 gövde
    c(62,82,16) + c(96,76,16) + c(62,82,8) + c(96,76,8),  # 4 kocaman kulaklar
    c(76,104,22),  # 5 baş
    nokta(68,100,3) + nokta(86,98,3) + c(56,110,4,'currentColor') + cizgi('M54,112 L34,108 M54,114 L36,118'),  # 6 yüz
    _kar((150,30),(30,40),(120,60)),  # 7 kar
], adimlar=[[5], [4], [6], [3], [2], [1, 0, 7]])

# ================= Taşıtlar =================

TEKNE_EV = C([
    deniz(160,5),  # 0 nehir
    p('M14,140 L186,140 L176,166 L24,166 Z'),  # 1 tekne
    r(36,90,128,50,2),  # 2 ev
    p('M28,92 L100,56 L172,92 Z') + r(140,58,12,24),  # 3 çatı, baca
    r(50,104,22,20,2) + r(128,104,22,20,2) + r(88,110,22,30,2),  # 4 pencereler, kapı
    ''.join(c(x, 132, 5) for x in (56, 70, 130, 144)),  # 5 saksı çiçekleri
    cizgi('M144,58 C150,46 140,40 148,28'),  # 6 duman
], adimlar=[[1], [2], [3], [4], [5, 6], [0]])

AKARYAKIT_TANKERI = C([
    _zemin(186),  # 0 yol
    rr(60,70,130,70,34,0),  # 1 tank
    cizgi('M90,70 L90,140 M160,70 L160,140'),  # 2 tank bölümleri
    p('M8,140 L8,90 L30,74 L56,74 L56,140 Z'),  # 3 kabin
    p('M14,104 L28,82 L48,82 L48,104 Z'),  # 4 cam
    r(4,140,190,16,3),  # 5 şasi
    _teker(32,164,14) + _teker(130,164,14) + _teker(166,164,14),  # 6 tekerlekler
    p('M118,92 C112,102 112,110 118,112 C124,110 124,102 118,92 Z'),  # 7 damla işareti
], adimlar=[[3], [4], [1], [2, 7], [5], [6, 0]])

LIMAN = C([
    deniz(140,5),  # 0 deniz
    r(110,120,90,20) + cizgi('M120,140 L120,196 M150,140 L150,196 M180,140 L180,196'),  # 1 iskele
    c(176,108,8) + cizgi('M176,100 L176,90'),  # 2 baba (halat bağı)
    r(130,80,40,40,2) + r(126,74,48,8,2) + r(140,92,20,16,2),  # 3 liman binası
    p('M10,150 L90,150 L80,170 L20,170 Z') + r(30,128,40,22,2),  # 4 küçük gemi
    cizgi('M50,128 L50,96') + p('M50,96 L72,108 L50,116 Z'),  # 5 bayrak direği
    cizgi('M90,150 C110,140 150,124 176,110'),  # 6 halat
    cizgi('M20,40 q6,-6 12,0 q6,-6 12,0 M70,24 q6,-6 12,0 q6,-6 12,0'),  # 7 martılar
], adimlar=[[1], [3], [4], [5], [2, 6], [0, 7]])

GARAJ = C([
    _zemin(186),  # 0 yol
    r(30,70,140,116,2),  # 1 garaj binası
    p('M20,74 L100,26 L180,74 Z'),  # 2 çatı
    r(50,96,100,90,2) + ''.join(cizgi(f'M50,{y} L150,{y}') for y in (114, 132, 150, 168)),  # 3 sarmal kapı
    ayna(r(56,150,24,24,6)),  # 4 içerideki arabanın farları
    c(100,52,10) + cizgi('M100,42 L100,62 M90,52 L110,52'),  # 5 yuvarlak pencere
], adimlar=[[1], [2], [3], [4], [5, 0]])

DEMIRYOLU_GECIDI = C([
    _zemin(186) + cizgi('M0,176 L200,176'),  # 0 yol ve ray
    ayna(r(64,70,8,116,2)),  # 1 direkler
    ayna(p('M30,40 L170,110 L164,122 L24,52 Z')),  # 2 çapraz levha
    ayna(c(68,140,14) + c(68,140,6)),  # 3 yanıp sönen lambalar
    r(56,126,88,8,2),  # 4 lamba kolu
    r(84,150,32,26,3) + c(100,162,6),  # 5 zil kutusu
], adimlar=[[1], [2], [4], [3], [5, 0]])

HANGAR = C([
    _zemin(186),  # 0 pist
    p('M10,186 L10,110 C10,40 190,40 190,110 L190,186 Z'),  # 1 kemer hangar
    p('M40,186 L40,110 C40,70 160,70 160,110 L160,186 Z'),  # 2 açık kapı
    ayna(p('M60,150 L100,140 L100,152 L60,158 Z')),  # 3 içerideki uçak kanatları
    e(100,148,10,24),  # 4 uçak gövdesi
    p('M92,124 L100,112 L108,124 Z') + c(100,152,4),  # 5 burun, pervane
    ayna(cizgi('M30,60 L40,70')),  # 6 çatı çizgileri
], adimlar=[[1], [2], [4], [3], [5], [6, 0]])

DAG_BISIKLETI = C([
    cizgi('M0,186 C40,180 80,190 120,184 C160,178 180,188 200,182') + cizgi('M140,60 L170,20 L200,60'),  # 0 patika, dağ
    _teker(44,150,30) + ''.join(cizgi(f'M{44 + 30 * a},{150 + 30 * b} l4,4') for a, b in [(1,0),(0,1),(-1,0),(0,-1),(0.7,0.7),(-0.7,-0.7)]),  # 1 arka dişli teker
    _teker(156,150,30),  # 2 ön teker
    cizgi('M44,150 L90,150 L128,98 L72,98 Z M72,98 L44,150 M90,150 L66,86'),  # 3 kadro
    e(64,84,14,4),  # 4 sele
    cizgi('M128,98 L156,150 M128,98 L132,76 L146,72') + e(150,72,6,3),  # 5 çatal, gidon
    c(90,150,8) + cizgi('M90,150 L96,164'),  # 6 pedal
], adimlar=[[1, 2], [3], [5], [4, 6], [0]])

UCAK_MERDIVENI = C([
    _zemin(186),  # 0 pist
    p('M0,40 L150,40 C190,40 196,70 196,90 L0,90 Z'),  # 1 uçak gövdesi
    ''.join(c(x, 60, 7) for x in (20, 46, 72, 98)) + r(120,48,22,40,4),  # 2 camlar, kapı
    p('M60,186 L120,90 L148,90 L148,186 Z'),  # 3 merdiven aracı
    ''.join(cizgi(f'M{60 + i * 12},{186 - i * 19} L148,{186 - i * 19}') for i in range(1, 5)),  # 4 basamaklar
    cizgi('M120,90 L120,60 M148,90 L148,60 M120,60 L148,60'),  # 5 korkuluk
    _teker(80,186,8) + _teker(136,186,8),  # 6 tekerlekler
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

GISE = C([
    _zemin(186) + cizgi('M0,176 L60,176 M140,176 L200,176'),  # 0 yol
    r(70,80,60,106,3),  # 1 gişe kulübesi
    r(60,70,80,14,3),  # 2 çatı
    r(80,96,40,30,3),  # 3 pencere
    r(130,120,70,8,3) + r(130,116,6,70) + ''.join(r(146 + i * 16, 120, 8, 8) for i in range(3)),  # 4 bariyer
    c(100,148,8) + c(100,148,3) + r(84,164,32,8,2),  # 5 lamba, tabela
    p('M8,186 L8,146 L24,132 L50,132 L60,150 L60,186 Z') + c(22,186,8),  # 6 bekleyen araba
], adimlar=[[1], [2], [3], [5], [4], [6, 0]])

YUK_VAGONU = C([
    r(0,180,200,6) + ''.join(r(x, 186, 10, 8) for x in range(10, 200, 30)),  # 0 ray, traversler
    r(16,70,168,86,3),  # 1 vagon gövdesi
    r(66,80,68,76,2) + cizgi('M100,80 L100,156'),  # 2 sürgülü kapı
    cizgi('M16,90 L60,90 M140,90 L184,90 M16,130 L60,130 M140,130 L184,130'),  # 3 tahta çıtalar
    r(16,156,168,10,2),  # 4 şasi
    _teker(46,174,10) + _teker(74,174,10) + _teker(126,174,10) + _teker(154,174,10),  # 5 tekerlekler
    r(4,148,12,8,2) + r(184,148,12,8,2),  # 6 bağlantılar
], adimlar=[[1], [2], [3], [4], [5, 6, 0]])

# ================= Meyve ve sebzeler =================


MANGO_AGACI = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    p('M90,186 L94,120 L80,100 L92,100 L100,112 L110,96 L120,98 L108,122 L112,186 Z'),  # 1 gövde
    p('M30,96 C10,70 40,30 80,40 C100,10 150,16 160,44 C196,50 196,100 170,110 C150,130 60,130 30,96 Z'),  # 2 taç
    ''.join(e(x, y, 8, 12, a) for x, y, a in [(60,96,10),(90,112,-10),(130,104,20),(150,80,-10),(70,64,0)]),  # 3 asılı mangolar
    cizgi('M50,60 L60,70 M110,40 L118,50 M140,60 L130,70 M170,90 L160,86'),  # 4 yaprak çizgileri
    r(130,156,46,30,2) + e(146,152,8,10,80) + e(162,154,8,10,100),  # 5 kasa ve mangolar
], adimlar=[[1], [2], [4], [3], [5, 0]])

KIVI_DILIMLERI = C([
    e(100,170,90,16) + e(100,164,82,10),  # 0 tabak
    e(60,110,40,48,-10),  # 1 bütün kivi
    cizgi('M30,90 l-4,-2 M40,70 l-4,-4 M76,64 l4,-4 M90,90 l4,-2 M30,130 l-4,2 M84,140 l4,4'),  # 2 tüyler
    c(130,120,34) + c(130,120,26),  # 3 kivi dilimi kabuk ve iç
    e(130,120,10,7) + ''.join(nokta(130 + 18 * dx, 120 + 18 * dy, 1.8) for dx, dy in
                               [(1,0),(0.7,0.7),(0,1),(-0.7,0.7),(-1,0),(-0.7,-0.7),(0,-1),(0.7,-0.7)]),  # 4 orta, çekirdekler
    c(166,64,20) + c(166,64,15) + e(166,64,5,4),  # 5 küçük dilim
], adimlar=[[1], [2], [3], [4], [5], [0]])

TURP_DEMETI = C([
    r(20,170,160,20,4),  # 0 tezgâh
    cizgi('M70,96 L96,60 M90,100 L100,56 M110,100 L104,56 M130,96 L108,60'),  # 1 saplar
    e(80,40,14,24,-30) + e(100,32,12,26) + e(122,40,14,24,30),  # 2 yapraklar
    c(66,122,22) + c(96,130,24) + c(130,124,22),  # 3 turplar
    cizgi('M66,144 L64,164 M96,154 L98,170 M130,146 L134,164'),  # 4 kökler
    r(84,90,30,12,4),  # 5 bağ
], adimlar=[[3], [4], [1], [2], [5], [0]])

LAHANA_TARLASI = C([
    cizgi('M0,110 C50,100 150,100 200,110') + cizgi('M0,150 L200,150 M0,190 L200,190'),  # 0 tarla sıraları
    c(40,130,20) + c(100,130,20) + c(160,130,20),  # 1 arka lahanalar
    ''.join(cizgi(f'M{x - 12},{130} Q{x},{118} {x + 12},{130}') for x in (40, 100, 160)),  # 2 yaprak çizgileri
    c(60,172,24) + c(140,172,24),  # 3 ön lahanalar
    ''.join(cizgi(f'M{x - 14},{172} Q{x},{158} {x + 14},{172} M{x},{150} L{x},{172}') for x in (60, 140)),  # 4 ön yaprak çizgileri
    cizgi('M100,104 L100,60 M80,72 L120,72') + c(100,50,10) + p('M88,46 L112,46 L106,34 L94,34 Z'),  # 5 korkuluk
    c(170,40,16) + ''.join(cizgi(f'M{170 + 22 * a},{40 + 22 * b} l{6 * a},{6 * b}') for a, b in [(1,0),(0,1),(-1,0),(0,-1)]),  # 6 güneş
], adimlar=[[1], [2], [3], [4], [5, 6, 0]])

SERA = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    p('M20,186 L20,90 L100,40 L180,90 L180,186 Z'),  # 1 sera
    ayna(cizgi('M60,186 L60,65 M20,130 L100,130')) + cizgi('M100,40 L100,186'),  # 2 cam çerçeveler
    ayna(r(28,160,56,20,2)),  # 3 saksı sırası
    ayna(cizgi('M42,160 L42,140 M66,160 L66,136') + c(42,136,5) + c(66,132,5)),  # 4 domates fideleri
    r(86,150,28,36,2),  # 5 kapı
], adimlar=[[1], [2], [5], [3], [4, 0]])

MEYVE_DONDURMASI = C([
    e(100,186,90,8),  # 0 tabak
    rr(20,40,44,90,18,-6) + r(36,128,10,50,3),  # 1 çilekli dondurma, çubuk
    rr(78,30,44,96,18,0) + r(94,126,10,54,3),  # 2 portakallı dondurma, çubuk
    rr(136,40,44,90,18,6) + r(150,128,10,50,3),  # 3 kivili dondurma, çubuk
    ''.join(nokta(x, y, 2) for x, y in [(34,70),(46,90),(40,110)]) + ''.join(cizgi(f'M{x},{y} l8,0') for x, y in [(90,60),(96,80),(90,100)]),  # 4 çekirdekler, dilimler
    c(158,84,12) + ''.join(nokta(158 + 8 * a, 84 + 8 * b, 1.5) for a, b in [(1,0),(0,1),(-1,0),(0,-1)]),  # 5 kivi dilimi
], adimlar=[[2], [1], [3], [4, 5], [0]])

HINDISTAN_CEVIZI_AGACI = C([
    p('M0,196 L0,180 C60,170 140,170 200,180 L200,196 Z'),  # 0 kum
    p('M100,182 C104,140 110,100 104,60 L114,60 C120,100 116,140 116,182 Z'),  # 1 eğik gövde
    ''.join(p(f'M108,60 C{x1},{y1} {x2},{y2} {x3},{y3} C{x2},{y2 + 10} {x1},{y1 + 6} 108,64 Z') for x1, y1, x2, y2, x3, y3 in
            [(80,40,50,40,24,64),(130,36,160,36,186,62),(90,30,80,14,60,8),(124,28,140,12,160,10)]),  # 2 palmiye yaprakları
    c(100,70,8) + c(116,72,8) + c(108,80,8),  # 3 hindistan cevizleri
    c(160,176,12) + e(160,170,8,3),  # 4 yerdeki yarım ceviz
    cizgi('M30,176 Q50,170 70,176'),  # 5 kum dalgası
], adimlar=[[1], [2], [3], [4, 5, 0]])

KIRAZ_KUPESI = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    p('M60,190 C60,150 140,150 140,190 Z'),  # 1 omuzlar
    c(100,96,46),  # 2 baş
    e(54,100,9,14) + e(146,100,9,14),  # 3 kulaklar
    nokta(84,90,4) + nokta(116,90,4) + cizgi('M86,114 Q100,126 114,114'),  # 4 yüz
    p('M54,92 C48,40 152,40 146,92 C134,62 66,62 54,92 Z'),  # 5 saç
    cizgi('M54,108 L48,128 M54,108 L62,130 M146,108 L140,128 M146,108 L154,130') + c(48,134,7) + c(62,136,7) + c(140,134,7) + c(154,136,7),  # 6 kiraz küpeler
], adimlar=[[2], [3], [5], [4], [6], [1, 0]])

KAVUN_SEPETI = C([
    r(0,186,200,10),  # 0 zemin
    p('M30,110 L170,110 L156,186 L44,186 Z'),  # 1 sepet
    ayna(cizgi('M60,110 L66,186 M40,140 L100,140')) + cizgi('M100,110 L100,186'),  # 2 sepet örgüsü
    cizgi('M40,110 C40,50 160,50 160,110'),  # 3 sap
    ayna(e(70,104,30,20)),  # 4 iki kavun
    ayna(cizgi('M50,100 Q70,94 90,100 M54,110 Q70,104 86,110')),  # 5 kavun ağı
    e(100,96,22,14) + cizgi('M80,96 L120,96'),  # 6 ortadaki dilim
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

SALYANGOZLU_MARUL = C([
    cizgi('M0,186 L200,186'),  # 0 toprak
    p('M30,186 C10,140 40,100 80,110 C90,70 140,70 150,110 C190,100 196,150 170,186 Z'),  # 1 marul
    cizgi('M100,186 L100,100 M100,150 L60,130 M100,150 L140,130 M100,120 L74,104 M100,120 L126,104'),  # 2 damarlar
    p('M120,92 C120,80 150,78 166,86 L170,92 Z'),  # 3 salyangoz gövde
    c(140,74,14) + cizgi('M140,74 m-6,0 a6,6 0 1 1 6,6'),  # 4 sarmal kabuk
    cizgi('M166,86 L172,70 M162,86 L164,70') + c(172,68,2.5) + c(164,68,2.5),  # 5 antenler
    ''.join(c(x, y, 3) for x, y in [(40,60),(52,44),(30,40)]),  # 6 su damlaları
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

# ================= Dinozor meslekleri =================

BAGLAMACI_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(-6,70,0.66),  # 1–6 dinozor
    e(84,164,20,14,-30) + rr(96,90,6,70,3,55),  # 7 bağlama gövdesi ve uzun sapı
    cizgi('M100,150 L150,112') + c(156,106,4),  # 8 teller, burgu
    cizgi('M150,40 l0,-14 l10,4 M150,40 a4,3 0 1 1 -1,0 M176,60 l0,-14 l10,4 M176,60 a4,3 0 1 1 -1,0'),  # 9 notalar
])

MIZIKACI_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(-10,70,0.66),  # 1–6 dinozor
    r(84,110,26,10,3) + cizgi('M88,110 L88,120 M94,110 L94,120 M100,110 L100,120 M106,110 L106,120'),  # 7 mızıka
    cizgi('M124,100 C140,90 150,104 166,94 M126,118 C142,110 152,124 168,114'),  # 8 ses dalgaları
    r(146,150,40,40,3) + cizgi('M146,170 L186,170'),  # 9 kasa
])

BINICI_DINOZOR = C([
    cizgi('M0,190 L200,190'),  # 0 çayır
    r(100,140,10,48,4) + r(120,140,10,48,4) + r(156,140,10,48,4) + r(172,140,10,48,4),  # 1 at bacakları
    p('M100,130 C100,108 180,104 186,130 C186,150 104,152 100,130 Z') + p('M186,120 C196,126 198,150 192,160 C186,146 184,136 182,128 Z'),  # 2 at gövdesi, kuyruk
    p('M108,124 L84,80 L96,74 L118,116 Z') + e(80,76,18,11,-30) + c(78,64,3),  # 3 at boynu, başı
    *_d(66,30,0.5),  # 4–9 dinozor
    e(136,118,20,6),  # 10 eyer
])

LIMONATACI_DINOZOR = C([
    _zemin(),  # 0 zemin
    r(110,110,86,80,2) + p('M104,70 L200,70 L196,92 L108,92 Z'),  # 1 tezgâh, tente
    *_d(-6,70,0.66),  # 2–7 dinozor
    r(130,84,30,26,3) + c(124,96,4) + p('M136,86 L154,86 L150,96 L140,96 Z'),  # 8 sürahi
    ''.join(r(x, 96, 10, 14, 2) for x in (166, 180)) + c(180,150,14) + c(180,150,6),  # 9 bardaklar, limon işareti
])

MISIRCI_DINOZOR = C([
    _zemin(),  # 0 kaldırım
    r(116,120,74,46,3) + _teker(130,172,12) + _teker(176,172,12),  # 1 mısır arabası
    r(110,76,86,8,3) + cizgi('M120,84 L120,120 M186,84 L186,120'),  # 2 tente direkleri
    *_d(-8,70,0.66),  # 3–8 dinozor
    ''.join(e(x, 112, 6, 14) + cizgi(f'M{x - 3},{104} l6,0 M{x - 3},{112} l6,0') for x in (138, 154, 170)),  # 9 haşlanmış mısırlar
    e(78,142,6,14,-30),  # 10 elindeki mısır
])

KONDOKTOR_DINOZOR = C([
    r(0,180,200,6) + ''.join(r(x, 186, 10, 8) for x in range(10, 200, 30)),  # 0 ray
    r(110,70,90,110,3) + ''.join(r(x, 84, 22, 24, 2) for x in (122, 160)) + r(138,120,22,60,2),  # 1 vagon, kapı
    *_d(-8,62,0.66),  # 2–7 dinozor
    p('M76,96 C76,84 104,84 104,96 Z') + r(72,94,36,6,3),  # 8 kondüktör şapkası
    c(66,150,4) + r(60,152,12,10,2),  # 9 bilet zımbası
])

GAZETE_DAGITAN_DINOZOR = C([
    _zemin(),  # 0 kaldırım
    r(150,100,46,90,2) + r(162,116,22,26,2),  # 1 ev kapısı
    *_d(-6,70,0.66),  # 2–7 dinozor
    r(50,156,40,30,3) + cizgi('M50,166 L90,166'),  # 8 gazete çantası
    p('M118,120 L140,112 L146,124 L124,132 Z') + cizgi('M124,118 L138,114 M126,124 L140,120'),  # 9 fırlattığı gazete
])

CAM_SILEN_DINOZOR = C([
    _zemin(),  # 0 zemin
    r(110,20,90,170,2) + r(122,40,30,40,2) + r(160,40,30,40,2) + r(122,100,30,40,2) + r(160,100,30,40,2),  # 1 bina, camlar
    *_d(-6,70,0.66),  # 2–7 dinozor
    cizgi('M86,150 L130,110') + r(124,96,24,6,2),  # 8 uzun çekpas
    r(30,170,30,20,3) + cizgi('M30,170 C30,156 60,156 60,170') + c(140,70,4) + c(152,80,3),  # 9 kova, köpükler
])

TIYATROCU_DINOZOR = C([
    r(0,176,200,20),  # 0 sahne
    p('M0,0 L40,0 C40,60 30,120 0,140 Z') + p('M200,0 L160,0 C160,60 170,120 200,140 Z') + r(0,0,200,14),  # 1 perdeler
    *_d(20,40,0.7),  # 2–7 dinozor
    p('M150,80 C150,64 176,64 176,80 C176,96 150,96 150,80 Z') + nokta(158,78,2) + nokta(168,78,2) + cizgi('M156,86 Q163,92 170,86') + cizgi('M150,86 L130,120'),  # 8 çubuklu maske
    ''.join(c(x, 186, 4) for x in (30, 60, 140, 170)),  # 9 sahne ışıkları
])

BISIKLET_TAMIRCISI_DINOZOR = C([
    _zemin(),  # 0 atölye zemini
    _teker(140,160,26) + cizgi('M140,160 L170,110 L190,110 M140,160 L110,120 L170,120'),  # 1 ters bisiklet tekeri ve kadro
    r(150,40,46,8,2) + ''.join(cizgi(f'M{x},48 L{x},70') for x in (160, 176, 190)) + c(160,74,4) + r(172,70,8,10,2) + e(190,74,4,6),  # 2 alet rafı
    *_d(-8,70,0.66),  # 3–8 dinozor
    cizgi('M80,154 L106,150') + c(110,150,5),  # 9 İngiliz anahtarı
])

# ================= Çiçekler =================

GULHATMI = C([
    cizgi('M0,190 L200,190') + r(20,120,6,70) + r(60,120,6,70) + cizgi('M0,140 L90,140 M0,170 L90,170'),  # 0 çit
    cizgi('M120,190 L120,20') + e(104,176,18,8,-20) + e(136,170,18,8,20),  # 1 uzun sap, yapraklar
    ''.join(c(120 + (10 if i % 2 else -10), 150 - i * 24, 14 - i) for i in range(6)),  # 2 sapa dizili çiçekler
    ''.join(c(120 + (10 if i % 2 else -10), 150 - i * 24, 4) for i in range(6)),  # 3 çiçek ortaları
    c(120,18,5) + c(126,26,4),  # 4 tomurcuklar
], adimlar=[[1], [2], [3], [4], [0]])

EKINEZYA = C([
    cizgi('M0,190 L200,190'),  # 0 toprak
    cizgi('M70,190 L74,100 M136,190 L132,110') + e(60,160,16,6,-30) + e(146,160,16,6,30),  # 1 saplar, yapraklar
    ''.join(e(74 + 30 * dx, 90 + 30 * dy, 6, 16, a) for dx, dy, a in [(-1,0.3,70),(-0.7,0.8,30),(0,1,0),(0.7,0.8,-30),(1,0.3,-70)]),  # 2 sarkık yapraklar
    ''.join(e(132 + 26 * dx, 104 + 26 * dy, 5, 14, a) for dx, dy, a in [(-1,0.3,70),(-0.7,0.8,30),(0,1,0),(0.7,0.8,-30),(1,0.3,-70)]),  # 3 ikinci çiçek yaprakları
    p('M58,94 C58,64 90,64 90,94 Z') + p('M118,106 C118,80 146,80 146,106 Z'),  # 4 dikenli koni ortalar
    ''.join(nokta(x, y, 1.8) for x, y in [(68,82),(78,80),(74,90),(126,96),(136,92),(132,100)]),  # 5 koni noktaları
], adimlar=[[1], [4], [2, 3], [5], [0]])

HOROZ_IBIGI = C([
    p('M60,190 L70,150 L130,150 L140,190 Z') + r(56,140,88,12,3),  # 0 saksı
    cizgi('M100,140 L100,90') + e(80,130,18,7,-20) + e(120,130,18,7,20),  # 1 sap, yapraklar
    p('M60,96 C50,70 60,50 70,58 C72,40 86,36 90,50 C94,30 110,30 112,48 C118,34 134,38 132,56 C146,52 152,74 140,96 Z'),  # 2 kıvrımlı ibik çiçek
    cizgi('M70,80 Q100,70 132,80 M74,90 Q100,82 128,90'),  # 3 kıvrım çizgileri
    ''.join(c(x, 165, 4) for x in (84, 100, 116)),  # 4 saksı süsü
], adimlar=[[0], [1], [2], [3], [4]])

AGAPANTUS = C([
    cizgi('M0,190 L200,190'),  # 0 toprak
    ayna(e(70,176,30,7,-30) + e(84,168,30,6,-60)),  # 1 uzun yapraklar
    cizgi('M100,190 L100,100'),  # 2 uzun sap
    ayna(''.join(cizgi(f'M100,100 L{100 - 40 * dx},{100 - 40 * dy}') for dx, dy in [(1,0.3),(0.7,0.8),(0.3,1.1)])) + cizgi('M100,100 L100,56'),  # 3 şemsiye saplar
    ayna(''.join(e(100 - 40 * dx, 100 - 40 * dy, 6, 10) for dx, dy in [(1,0.3),(0.7,0.8),(0.3,1.1)])) + e(100,52,6,10),  # 4 boru çiçekler
], adimlar=[[2], [3], [4], [1], [0]])

LANTANA = C([
    cizgi('M0,190 L200,190'),  # 0 toprak
    cizgi('M100,190 L100,120 M100,150 L50,110 M100,150 L150,104 M100,130 L100,80'),  # 1 dallar
    e(60,140,14,7,-30) + e(140,136,14,7,30) + e(90,170,12,6,-20) + e(116,164,12,6,20),  # 2 yapraklar
    c(46,100,22) + c(152,94,22) + c(100,66,22),  # 3 top çiçek kümeleri
    ''.join(''.join(c(cx + 12 * dx, cy + 12 * dy, 5) for dx, dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]) for cx, cy in [(46,100),(152,94),(100,66)]),  # 4 küçük çiçekler
], adimlar=[[1], [2], [3], [4], [0]])

KOKULU_BEZELYE = C([
    cizgi('M0,190 L200,190') + cizgi('M40,190 L40,20 M160,190 L160,20 M40,60 L160,60 M40,120 L160,120'),  # 0 kafes
    cizgi('M100,190 C80,150 120,120 90,90 C70,70 110,50 100,20') + cizgi('M90,90 C70,90 60,80 50,70 M110,130 C130,126 140,110 150,100'),  # 1 tırmanan sap, sülükler
    e(80,140,12,6,-30) + e(118,104,12,6,30) + e(86,60,12,6,-20),  # 2 yapraklar
    ''.join(p(f'M{x},{y} C{x - 16},{y - 20} {x + 16},{y - 20} {x},{y} Z') + e(x, y - 2, 10, 6) for x, y in [(60,80),(130,92),(104,48),(72,124),(136,140)]),  # 3 kelebek biçimli çiçekler
], adimlar=[[1], [2], [3], [0]])

CICEKLI_KUZU = C([
    cizgi('M0,188 L200,188') + cicek5(20,176,0.45) + cicek5(180,176,0.45),  # 0 çayır, çiçekler
    r(70,148,10,38,3) + r(94,152,10,34,3) + r(118,152,10,34,3) + r(140,148,10,38,3),  # 1 bacaklar
    ''.join(c(x, y, 16) for x, y in [(80,120),(100,112),(122,114),(142,124),(90,138),(116,140),(138,140)]),  # 2 yünlü gövde
    e(60,108,22,18),  # 3 baş
    e(42,98,12,5,-20) + e(78,96,12,5,20),  # 4 kulaklar
    nokta(54,106,3) + nokta(68,106,3) + cizgi('M58,118 Q62,122 66,118'),  # 5 yüz
    ''.join(cicek5(x, y, 0.4) for x, y in [(48,88),(62,84),(76,88)]),  # 6 çiçek tacı
], adimlar=[[3], [4], [5], [2], [1], [6, 0]])

CICEKLI_CADIR = C([
    cizgi('M0,186 L200,186'),  # 0 çimen
    p('M30,186 L100,50 L170,186 Z'),  # 1 çadır
    p('M80,186 L100,120 L120,186 Z'),  # 2 kapı
    cizgi('M100,50 L100,30') + p('M100,30 L118,36 L100,42 Z'),  # 3 bayrak
    ayna(cicek5(60,140,0.5) + cicek5(76,108,0.45) + cicek5(46,170,0.5)),  # 4 çadırdaki çiçekler
    ayna(cizgi('M30,186 L14,190 M170,186')),  # 5 kazıklar
], adimlar=[[1], [2], [3], [4], [5, 0]])

CICEKLI_BAYKUS = C([
    cizgi('M10,170 L190,170') + ayna(e(30,176,12,5)),  # 0 dal, yapraklar
    e(100,120,44,50),  # 1 gövde
    ayna(p('M58,110 C40,130 46,160 64,160 Z')),  # 2 kanatlar
    ayna(c(80,96,17) + nokta(80,96,7)),  # 3 kocaman gözler
    p('M94,110 L106,110 L100,122 Z'),  # 4 gaga
    ayna(cizgi('M80,150 l4,6 M94,154 l4,6')) + ayna(cizgi('M86,168 l0,6 M94,168 l0,6')),  # 5 tüyler, pençeler
    cicek5(100,62,0.55) + ayna(cicek5(74,66,0.45)),  # 6 başta çiçekler
], adimlar=[[1], [3], [4], [2], [5], [6, 0]])

CICEKLI_ROBOT = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    r(70,150,20,40,3) + r(110,150,20,40,3),  # 1 bacaklar
    r(56,90,88,64,6) + c(100,122,12),  # 2 gövde, kalp düğme
    cizgi('M56,110 L30,130 M144,110 L170,96') + c(30,132,6),  # 3 kollar
    r(68,40,64,48,8) + ayna(c(86,62,7)) + r(88,74,24,6,2),  # 4 baş, gözler, ağız
    cizgi('M100,40 L100,24') + cicek5(100,16,0.5),  # 5 anten çiçek
    cizgi('M170,96 L170,70') + cicek5(170,60,0.6) + r(150,150,30,30,3) + cizgi('M164,150 L164,130') + cicek5(164,124,0.45),  # 6 elinde çiçek, saksı
], adimlar=[[4], [5], [2], [3], [1], [6, 0]])


YENI = {
    'vombat': VOMBAT, 'kapibara': KAPIBARA, 'iguana': IGUANA, 'orka': ORKA, 'guvercin': GUVERCIN,
    'kobay': KOBAY, 'aksolotl': AKSOLOTL, 'deniz-papagani': DENIZ_PAPAGANI, 'tarsiyer': TARSIYER, 'kasuar': KASUAR,
    'kardan-aslan': KARDAN_ASLAN, 'kayakci-panda': KAYAKCI_PANDA, 'kizakli-tilki': KIZAKLI_TILKI,
    'karli-ciftlik': KARLI_CIFTLIK, 'somine-basinda-kedi': SOMINE_BASINDA_KEDI, 'kayakci-fil': KAYAKCI_FIL,
    'karli-saat-kulesi': KARLI_SAAT_KULESI, 'kardan-yunus': KARDAN_YUNUS, 'karda-geyik': KARDA_GEYIK, 'kizakli-fare': KIZAKLI_FARE,
    'tekne-ev': TEKNE_EV, 'akaryakit-tankeri': AKARYAKIT_TANKERI, 'liman': LIMAN, 'garaj': GARAJ,
    'demiryolu-gecidi': DEMIRYOLU_GECIDI, 'hangar': HANGAR, 'dag-bisikleti': DAG_BISIKLETI,
    'ucak-merdiveni': UCAK_MERDIVENI, 'gise': GISE, 'yuk-vagonu': YUK_VAGONU,
    'mango-agaci': MANGO_AGACI, 'kivi-dilimleri': KIVI_DILIMLERI, 'turp-demeti': TURP_DEMETI,
    'lahana-tarlasi': LAHANA_TARLASI, 'sera': SERA, 'meyve-dondurmasi': MEYVE_DONDURMASI,
    'hindistan-cevizi-agaci': HINDISTAN_CEVIZI_AGACI, 'kiraz-kupesi': KIRAZ_KUPESI, 'kavun-sepeti': KAVUN_SEPETI,
    'salyangozlu-marul': SALYANGOZLU_MARUL,
    'baglamaci-dinozor': BAGLAMACI_DINOZOR, 'mizikaci-dinozor': MIZIKACI_DINOZOR, 'binici-dinozor': BINICI_DINOZOR,
    'limonataci-dinozor': LIMONATACI_DINOZOR, 'misirci-dinozor': MISIRCI_DINOZOR, 'kondoktor-dinozor': KONDOKTOR_DINOZOR,
    'gazete-dagitan-dinozor': GAZETE_DAGITAN_DINOZOR, 'cam-silen-dinozor': CAM_SILEN_DINOZOR,
    'tiyatrocu-dinozor': TIYATROCU_DINOZOR, 'bisiklet-tamircisi-dinozor': BISIKLET_TAMIRCISI_DINOZOR,
    'gulhatmi': GULHATMI, 'ekinezya': EKINEZYA, 'horoz-ibigi': HOROZ_IBIGI, 'agapantus': AGAPANTUS,
    'lantana': LANTANA, 'kokulu-bezelye': KOKULU_BEZELYE, 'cicekli-kuzu': CICEKLI_KUZU, 'cicekli-cadir': CICEKLI_CADIR,
    'cicekli-baykus': CICEKLI_BAYKUS, 'cicekli-robot': CICEKLI_ROBOT,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
