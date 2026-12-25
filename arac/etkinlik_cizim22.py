"""Parti 22 (25 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (quokka, kardan-zebra, karli-atlikarinca, karli-ruzgar-turbini, tarim-dronu,
yildiz-anason, kirmizi-lahana, kaplan-cicegi, yabani-havuc-cicegi, hasir-saksi) x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import deniz, cicek5
from etkinlik_cizim9 import _d
from etkinlik_cizim20 import _kar, _teker, _karli_yer


def _masa(y=180):
    return r(0, y, 200, 196 - y, 2)


def _kelebek(x, y):
    return e(x - 4, y, 8, 5, 30) + e(x + 4, y + 6, 8, 5, -30) + cizgi(f'M{x},{y - 4} L{x},{y + 12}')


def _nota(x, y):
    return cizgi(f'M{x},{y} l0,-14 l10,4 M{x},{y} a4,3 0 1 1 -1,0')


# ================= Hayvanlar =================

KARAKAL = C([
    cizgi('M0,188 L200,188') + p('M140,188 C146,178 170,178 176,188 Z'),  # 0 zemin, taş
    p('M150,150 C170,150 178,140 176,128 C172,124 166,128 168,134 C168,142 160,144 150,142 Z'),  # 1 kısa kuyruk
    r(70,146,14,40,6) + r(90,150,14,36,6) + r(126,150,14,36,6) + r(144,146,14,40,6),  # 2 bacaklar
    p('M62,140 C58,112 90,104 116,106 C146,108 162,118 160,140 C158,160 66,162 62,140 Z'),  # 3 gövde
    p('M50,70 L40,24 L66,60 Z') + p('M86,62 L104,22 L100,66 Z'),  # 4 büyük kulaklar
    c(72,88,28),  # 5 baş
    nokta(62,84,3.5) + nokta(82,84,3.5) + p('M68,96 L76,96 L72,101 Z') + cizgi('M72,101 Q66,108 60,104 M72,101 Q78,108 84,104 M58,96 l-16,-2 M58,100 l-16,4 M86,96 l16,-2 M86,100 l16,4'),  # 6 yüz, bıyıklar
], adimlar=[[5], [4], [6], [3], [2], [1, 0]])

MARA = C([
    cizgi('M0,188 L200,188') + cizgi('M20,188 l4,-10 l4,10 M170,188 l4,-12 l4,12'),  # 0 zemin, otlar
    r(130,140,10,46,4) + r(146,136,10,50,4) + r(64,140,8,46,4) + r(78,142,8,44,4),  # 1 uzun bacaklar
    p('M56,136 C54,110 90,100 120,104 C150,106 166,118 164,136 C162,156 60,158 56,136 Z'),  # 2 gövde
    p('M60,120 C46,104 40,86 44,72 L62,76 C62,90 66,104 74,114 Z'),  # 3 boyun
    e(46,62,22,15,-10),  # 4 baş
    e(48,40,6,14,-10) + e(62,42,6,14,10),  # 5 kulaklar
    nokta(48,58,3.5) + nokta(26,64,2.5) + cizgi('M120,108 C130,120 140,124 160,124'),  # 6 göz, burun, kalça çizgisi
])

WOMBAT = C([
    cizgi('M0,184 L200,184') + p('M150,184 C150,150 196,150 196,184 Z') + p('M162,184 C162,164 184,164 184,184 Z'),  # 0 zemin, yuva
    p('M20,150 C14,110 50,90 90,92 C130,92 150,120 144,152 C140,176 26,178 20,150 Z'),  # 1 tombul gövde
    e(40,174,14,8) + e(76,178,14,7) + e(112,178,14,7) + e(136,172,12,7),  # 2 ayaklar
    c(36,96,8) + c(66,90,8),  # 3 kulaklar
    e(50,118,30,26),  # 4 baş
    e(46,132,13,9) + nokta(40,108,3) + nokta(62,108,3),  # 5 burun, gözler
    cizgi('M40,134 l12,0 M90,120 q6,-4 12,0 M100,140 q6,-4 12,0'),  # 6 burun çizgisi, tüyler
])

IMPALA = C([
    cizgi('M0,188 L200,188') + cizgi('M150,188 l6,-14 l6,14 M30,188 l4,-10 l4,10'),  # 0 savana
    r(76,134,8,52,3) + r(90,136,8,50,3) + r(134,136,8,50,3) + r(148,134,8,52,3),  # 1 ince bacaklar
    p('M70,130 C68,108 100,100 130,102 C156,104 166,116 162,132 C158,148 74,150 70,130 Z'),  # 2 gövde
    p('M162,118 C172,114 176,120 172,128 Z'),  # 3 kuyruk
    p('M72,118 C62,100 58,84 60,70 L76,72 C76,86 80,100 88,108 Z'),  # 4 boyun
    p('M52,66 C46,56 54,46 66,48 C76,50 80,60 76,68 L60,84 C54,82 54,74 52,66 Z'),  # 5 baş
    cizgi('M58,52 C50,36 54,22 46,10 M70,52 C74,36 70,22 78,10') + e(48,58,4,8,-40) + e(78,56,4,8,40),  # 6 lir boynuzlar, kulaklar
    nokta(64,62,3) + cizgi('M80,124 C100,126 130,126 156,120'),  # 7 göz, gövde çizgisi
])

QUOKKA = C([
    r(0,184,200,12,2),  # 0 zemin
    ayna(e(78,180,14,7)),  # 1 ayaklar
    e(100,140,40,44),  # 2 gövde
    e(100,150,24,28),  # 3 karın
    ayna(e(74,128,8,16,30)),  # 4 kollar
    ayna(c(70,58,13) + c(70,58,6)),  # 5 yuvarlak kulaklar
    c(100,82,32),  # 6 baş
    ayna(nokta(88,78,3.5)) + e(100,92,5,4) + cizgi('M88,100 Q100,112 112,100'),  # 7 gülen yüz
])

KAZUAR = C([
    cizgi('M0,188 L200,188') + p('M10,188 C16,170 30,170 36,188 Z'),  # 0 zemin
    r(96,140,10,46,3) + r(118,140,10,46,3) + cizgi('M94,186 l-8,0 M106,186 l8,0 M116,186 l-8,0 M128,186 l8,0'),  # 1 güçlü bacaklar
    p('M70,120 C70,90 110,80 140,90 C170,100 176,130 160,146 C140,160 80,156 70,120 Z'),  # 2 tüylü gövde
    cizgi('M100,100 q6,10 0,20 M120,96 q6,12 0,24 M140,100 q6,10 0,20'),  # 3 tüy çizgileri
    p('M74,110 C66,90 62,70 64,56 L80,56 C80,70 84,90 88,104 Z'),  # 4 boyun
    cizgi('M70,50 q-4,-8 2,-12 M74,50 q2,-8 8,-10'),  # 5 tepe tüyleri
    e(70,60,12,10) + p('M60,60 L40,66 L60,68 Z'),  # 6 baş, gaga
    nokta(70,58,2.5) + p('M72,70 C74,84 66,86 66,74 Z'),  # 7 göz, sarkık gerdan
])

KARABATAK = C([
    deniz(160, 5) + p('M20,160 C30,120 110,116 130,160 Z'),  # 0 deniz, kaya
    p('M70,118 C40,90 20,60 30,40 C60,50 80,80 86,112 Z') + p('M100,112 C120,80 150,60 176,64 C170,90 140,110 110,122 Z'),  # 1 açık kanatlar
    p('M78,130 C70,108 80,90 96,90 C110,92 116,110 108,134 Z'),  # 2 gövde
    p('M90,92 C88,80 90,66 96,58 L104,60 C100,70 100,82 102,92 Z'),  # 3 boyun
    e(100,54,10,8),  # 4 baş
    p('M108,52 L130,56 L126,60 L108,58 Z') + nokta(102,52,2.5),  # 5 kancalı gaga, göz
    e(86,134,8,4) + e(102,134,8,4),  # 6 ayaklar
])

DENIZ_EJDERI = C([
    p('M0,184 C40,176 80,190 120,182 C150,176 180,186 200,180 L200,196 L0,196 Z'),  # 0 deniz dibi
    cizgi('M30,184 C26,160 36,140 30,120 M170,184 C176,164 166,150 172,130'),  # 1 deniz otları
    p('M60,60 C80,56 100,70 104,90 C108,110 96,130 104,150 C110,164 122,170 120,180 C110,176 96,166 92,150 C86,130 96,110 90,94 C86,82 76,76 64,74 Z'),  # 2 kıvrık gövde
    p('M60,60 L30,58 L30,66 L64,74 Z'),  # 3 boru ağız
    e(66,66,8,9),  # 4 baş
    p('M90,80 L76,64 L94,72 Z') + p('M104,96 L126,84 L112,104 Z') + p('M96,120 L76,118 L94,128 Z') + p('M106,140 L128,138 L110,150 Z'),  # 5 yaprak çıkıntılar
    nokta(66,64,2.5) + c(150,40,5) + c(160,26,3),  # 6 göz, kabarcıklar
], adimlar=[[4, 3], [2], [5], [6], [0, 1]])

OSELO = C([
    cizgi('M0,188 L200,188') + p('M150,188 C150,170 190,170 190,188 Z'),  # 0 zemin, çalı
    p('M144,130 C170,130 186,150 190,170 C184,172 180,160 170,152 C160,144 150,144 142,142 Z'),  # 1 kuyruk
    r(54,140,14,46,6) + r(74,144,14,42,6) + r(116,144,14,42,6) + r(134,140,14,46,6),  # 2 bacaklar
    p('M48,132 C46,108 80,100 106,102 C134,104 152,112 150,132 C148,152 50,154 48,132 Z'),  # 3 gövde
    p('M30,72 L32,52 L46,66 Z') + p('M60,66 L72,50 L72,70 Z'),  # 4 kulaklar
    c(50,90,24),  # 5 baş
    nokta(42,86,3) + nokta(58,86,3) + e(50,98,6,4) + cizgi('M40,102 l-16,-2 M60,102 l16,-2'),  # 6 yüz
    ''.join(e(x, y, 6, 4) for x, y in [(70,118),(90,112),(110,116),(130,120),(80,134),(104,132),(126,136),(160,148)]),  # 7 benekler
])

KINKAJU = C([
    p('M0,90 C60,84 140,96 200,88 L200,100 C140,108 60,96 0,102 Z'),  # 0 dal
    p('M130,100 C160,110 170,140 150,160 C140,170 126,166 128,156 C140,150 150,134 136,116 Z'),  # 1 dala dolanan kuyruk
    e(100,124,34,26),  # 2 gövde
    r(70,92,12,26,6) + r(118,92,12,26,6) + e(86,148,10,8) + e(114,148,10,8),  # 3 tutunan kollar, ayaklar
    c(80,52,7) + c(120,52,7),  # 4 kulaklar
    c(100,66,24),  # 5 baş
    nokta(90,62,4) + nokta(110,62,4) + e(100,76,6,4),  # 6 iri gözler, burun
    e(36,104,10,5,-20) + e(170,80,10,5,20),  # 7 yapraklar
])

# ================= Kış =================

KARDAN_ZEBRA = C([
    r(0,184,200,12,2),  # 0 karlı zemin
    c(100,148,38),  # 1 alt kar topu
    ayna(cizgi('M66,124 L40,100 M50,110 l-8,-8')),  # 2 dal kollar
    ayna(e(78,48,6,14,-15)),  # 3 kulaklar
    e(100,86,26,32),  # 4 uzun baş
    p('M90,54 L94,40 L100,52 L106,40 L110,54 Z'),  # 5 yele
    ayna(cizgi('M78,76 l12,4 M76,90 l12,2 M84,128 q8,-8 16,0')) + cizgi('M92,128 q8,-8 16,0'),  # 6 çizgiler
    ayna(nokta(90,80,3.5)) + e(100,106,12,8) + ayna(nokta(95,106,2)) + c(100,150,4),  # 7 gözler, burun, düğme
])

KARDAN_TUKAN = C([
    _karli_yer(184),  # 0 karlı yer
    c(90,146,36),  # 1 gövde topu
    p('M120,150 L150,176 L126,174 Z'),  # 2 kuyruk
    c(84,88,26),  # 3 baş topu
    p('M104,78 C130,70 160,80 164,92 C150,100 124,100 106,98 Z') + cizgi('M106,88 C130,86 150,90 164,92'),  # 4 kocaman gaga
    nokta(80,82,3.5) + c(80,82,7),  # 5 göz
    p('M62,66 C62,46 104,46 104,66 Z') + c(83,46,6),  # 6 bere
    r(64,108,40,9,4) + r(90,112,9,20,3),  # 7 atkı
], adimlar=[[3], [4], [5, 6], [1], [2, 7], [0]])

KARDAN_KUNDUZ = C([
    _karli_yer(184),  # 0 karlı yer
    e(146,170,34,12,-10) + cizgi('M124,166 l40,6 M130,176 l34,-2'),  # 1 yassı kuyruk
    c(90,146,36),  # 2 gövde topu
    c(70,72,8) + c(110,72,8),  # 3 kulaklar
    c(90,94,26),  # 4 baş
    r(83,106,7,10,1) + r(91,106,7,10,1) + nokta(82,88,3) + nokta(98,88,3) + e(90,100,5,3),  # 5 dişler, yüz
    cizgi('M58,140 L32,124 M40,129 l-4,-8 M122,140 L148,124'),  # 6 dal kollar
    r(66,116,48,9,4),  # 7 atkı
])

KIZAKLI_KIRPI = C([
    p('M0,150 L200,180 L200,196 L0,196 Z'),  # 0 karlı yokuş
    p('M40,150 L150,166 L146,174 L36,158 Z') + cizgi('M40,160 C28,158 26,146 34,144 M146,176 L170,180 C180,182 182,172 176,170'),  # 1 kızak
    p('M60,148 C56,116 80,100 104,102 C128,104 144,124 140,156 Z'),  # 2 dikenli sırt
    ''.join(cizgi(f'M{x},{y} l{dx},{dy}') for x, y, dx, dy in [(70,120,-8,-8),(84,108,-4,-10),(100,104,0,-12),(116,106,6,-10),(130,116,8,-8),(78,134,-8,-4),(124,132,10,-4)]),  # 3 dikenler
    p('M130,140 C140,130 160,132 166,142 C160,152 140,154 130,150 Z'),  # 4 yüz
    nokta(146,140,3) + nokta(166,142,3),  # 5 göz, burun
    r(100,144,40,8,4),  # 6 atkı
    _kar((30,40),(80,30),(160,50)),  # 7 kar taneleri
])

KAYAKCI_ZURAFA = C([
    _karli_yer(184),  # 0 karlı yer
    rr(30,172,90,6,3,8) + rr(60,176,90,6,3,8),  # 1 kayaklar
    r(70,140,10,36,3) + r(100,142,10,36,3),  # 2 bacaklar
    e(90,130,34,22),  # 3 gövde
    p('M104,118 C112,90 118,60 124,40 L136,44 C132,64 124,94 120,120 Z'),  # 4 uzun boyun
    e(140,34,16,11,20) + e(128,22,4,8) + cizgi('M134,22 l2,-10 M140,24 l4,-10'),  # 5 baş, kulak, boynuzlar
    nokta(140,30,2.5) + r(104,84,26,7,3) + ''.join(c(x, y, 4) for x, y in [(76,124),(92,134),(104,124)]),  # 6 göz, atkı, benekler
    cizgi('M64,128 L40,184 M114,128 L150,180'),  # 7 kayak sopaları
], adimlar=[[3], [4], [5], [2], [1], [6, 7, 0]])

PATENCI_FOK = C([
    p('M0,168 C60,162 140,174 200,166 L200,196 L0,196 Z') + cizgi('M30,182 l30,0 M120,186 l40,0'),  # 0 buz
    p('M40,150 C60,120 110,110 140,120 C160,128 164,150 150,158 C120,168 70,168 40,150 Z'),  # 1 gövde
    p('M40,150 L14,140 L20,156 L10,166 L42,160 Z'),  # 2 kuyruk yüzgeci
    rr(70,156,40,6,3,0) + cizgi('M76,162 l0,6 M104,162 l0,6 M70,168 l42,0'),  # 3 paten
    c(146,108,22),  # 4 baş
    nokta(140,102,3) + nokta(156,104,3) + e(158,114,6,4) + cizgi('M164,114 l14,-4 M164,118 l14,2'),  # 5 yüz, bıyıklar
    e(118,136,8,18,40),  # 6 ön yüzgeç
    r(126,124,30,8,4),  # 7 atkı
])

KARLI_RUZGAR_TURBINI = C([
    _karli_yer(184),  # 0 karlı tepe
    p('M94,184 L97,70 L103,70 L106,184 Z'),  # 1 kule
    e(100,64,9,9),  # 2 göbek
    p('M98,60 C96,40 98,20 100,8 C102,20 104,40 102,60 Z'),  # 3 üst kanat
    ayna(p('M94,68 C76,78 58,90 46,98 C58,96 78,86 96,74 Z')),  # 4 yan kanatlar
    ayna(_kar((30,40),(52,130))),  # 5 kar taneleri
    p('M94,184 C94,176 106,176 106,184 Z') + ayna(p('M60,184 C66,172 80,172 84,184 Z')),  # 6 kar yığınları
])

KARLI_ATLIKARINCA = C([
    _karli_yer(186),  # 0 karlı yer
    r(30,160,140,20,4),  # 1 platform
    ayna(r(54,70,4,90) + r(98,70,4,90)),  # 2 direkler
    p('M24,70 L100,30 L176,70 Z'),  # 3 çatı
    p('M22,70 L100,28 L178,70 L170,74 L100,36 L30,74 Z') + c(100,22,6),  # 4 çatıdaki kar, tepe
    ayna(p('M40,120 C40,108 56,104 66,110 L76,102 C80,104 80,112 72,116 C72,128 62,132 50,130 Z') + r(46,128,4,14,1) + r(60,128,4,14,1)),  # 5 atlar
    ayna(cizgi('M34,74 l0,8 M48,74 l0,10 M62,74 l0,8')) + cizgi('M100,74 l0,10'),  # 6 buz sarkıtları
    ayna(_kar((14,30))),  # 7 kar taneleri
])

KARDAN_DEVE = C([
    _karli_yer(184),  # 0 karlı yer
    c(66,136,22) + c(118,136,22),  # 1 iki hörgüç
    e(92,160,56,24),  # 2 gövde
    r(66,166,10,16,3) + r(116,166,10,16,3),  # 3 ayak taşları
    p('M140,146 C150,120 150,96 156,80 L168,84 C164,100 160,122 152,150 Z'),  # 4 boyun
    e(166,70,18,13,15),  # 5 baş
    nokta(166,66,3) + e(180,74,4,3) + p('M154,58 C154,44 176,44 178,56 Z'),  # 6 yüz, bere
    r(140,100,24,7,3) + cizgi('M40,150 L20,130 M28,138 l-8,0'),  # 7 atkı, dal kol
])

KAR_KUREYEN_AYI = C([
    _karli_yer(184),  # 0 karlı yer
    p('M130,184 C130,150 196,150 196,184 Z'),  # 1 kar yığını
    r(60,150,16,32,7) + r(88,150,16,32,7),  # 2 bacaklar
    e(82,126,30,34),  # 3 gövde
    rr(108,94,6,74,2,40) + p('M144,156 L170,150 L176,172 L148,176 Z'),  # 4 kürek
    rr(96,112,30,12,6,30),  # 5 kol
    c(62,56,8) + c(98,56,8),  # 6 kulaklar
    c(80,76,22),  # 7 baş
    e(80,84,9,6) + nokta(80,80,3) + nokta(72,70,3) + nokta(88,70,3) + r(60,96,40,8,4),  # 8 yüz, atkı
])

# ================= Taşıtlar =================

CIFT_KATLI_TREN = C([
    r(0,178,200,6,2) + ''.join(r(x, 184, 14, 6, 2) for x in range(6, 200, 30)),  # 0 ray, traversler
    r(10,60,150,108,8),  # 1 iki katlı vagon
    p('M160,70 L176,70 C190,70 194,90 194,110 L194,168 L160,168 Z'),  # 2 burun
    ''.join(r(x, 74, 22, 22, 3) for x in (20, 50, 80, 110)),  # 3 üst pencereler
    ''.join(r(x, 112, 22, 22, 3) for x in (20, 50, 80, 110)),  # 4 alt pencereler
    p('M164,80 L180,80 C186,84 188,92 188,102 L164,102 Z'),  # 5 sürücü camı
    c(40,172,9) + c(70,172,9) + c(120,172,9) + c(150,172,9),  # 6 tekerlekler
    cizgi('M10,104 L194,104') + r(184,140,8,10,2),  # 7 kat çizgisi, far
])

VINC_GEMISI = C([
    deniz(156, 6),  # 0 deniz
    p('M10,128 L190,128 L176,166 L24,166 Z'),  # 1 gövde
    r(130,96,40,32,3) + r(136,102,28,8,2),  # 2 köprü
    r(60,50,12,78,2),  # 3 vinç kulesi
    p('M66,52 L170,30 L172,36 L70,60 Z'),  # 4 vinç kolu
    cizgi('M168,36 L168,90') + r(156,90,24,16,2),  # 5 halat ve konteyner
    cizgi('M20,146 L180,146'),  # 6 gövde çizgisi
    r(20,112,30,16,2) + r(84,112,30,16,2),  # 7 güvertedeki konteynerler
])

ARABA_TASIYICI = C([
    r(0,182,200,10,2),  # 0 yol
    p('M150,100 L176,100 L192,126 L192,166 L150,166 Z') + p('M158,108 L174,108 L184,126 L158,126 Z'),  # 1 çekici kabin
    r(10,134,14,16,2) + r(126,134,14,16,2),  # 2 tekne kızakları
    p('M2,96 L150,96 L136,136 L22,136 Z'),  # 3 tekne gövdesi
    r(48,72,50,24,4) + r(56,78,14,10,2) + r(76,78,14,10,2),  # 4 kamara, camlar
    cizgi('M18,110 L140,110') + c(118,118,5) + c(36,118,5),  # 5 bordür, lombozlar
    _teker(30,166,12) + _teker(70,166,12) + _teker(166,168,12),  # 6 tekerlekler
    r(6,150,144,10,2),  # 7 şasi
])

MISIR_ARABASI = C([
    r(0,184,200,8,2),  # 0 kaldırım
    _teker(60,164,18) + _teker(140,164,18),  # 1 tekerlekler
    r(34,120,132,30,4),  # 2 araba gövdesi
    r(44,70,112,50,4) + cizgi('M44,96 L156,96'),  # 3 camlı vitrin, raf
    ''.join(e(x, 88, 7, 14) + cizgi(f'M{x-4},82 l8,0 M{x-4},90 l8,0') for x in (62, 86, 110, 134)) + r(50,104,100,10,3),  # 4 haşlanmış mısırlar, kazan
    cizgi('M100,70 L100,30') + p('M40,36 C60,14 140,14 160,36 Z'),  # 5 şemsiye
    cizgi('M166,128 L190,118 M166,142 L190,118'),  # 6 itme kolu
    r(70,128,60,14,3),  # 7 tabela
])

ELEKTRIKLI_OTOBUS = C([
    r(0,180,200,12,2),  # 0 yol
    r(10,70,180,94,12),  # 1 gövde
    ''.join(r(x, 82, 26, 30, 3) for x in (20, 54, 88, 122)) + p('M158,82 L180,82 L180,112 L158,112 Z'),  # 2 camlar
    r(18,124,24,36,2) + r(124,124,24,36,2),  # 3 kapılar
    _teker(48,166,15) + _teker(152,166,15),  # 4 tekerlekler
    r(70,56,60,14,4),  # 5 batarya kutusu
    p('M96,128 L88,144 L98,144 L92,158 L108,138 L98,138 L104,128 Z'),  # 6 şimşek işareti
    r(180,140,8,10,2) + r(12,140,6,10,2),  # 7 farlar
])

TARIM_DRONU = C([
    r(0,184,200,12,2),  # 0 tarla
    ayna(r(40,80,60,6,3) + r(40,120,60,6,3)),  # 1 kollar
    r(76,76,48,54,12),  # 2 gövde
    ayna(e(36,82,26,5) + e(36,122,26,5)),  # 3 pervaneler
    ayna(c(36,82,5) + c(36,122,5)),  # 4 motorlar
    r(84,130,32,14,4) + ayna(cizgi('M90,144 L84,160 M94,144 L94,164')),  # 5 ilaç deposu, püskürtme
    ayna(cizgi('M20,184 l4,-14 l4,14 M50,184 l4,-14 l4,14')) + cizgi('M96,184 l4,-14 l4,14'),  # 6 ekinler
    c(100,98,8),  # 7 kamera
])

BUHARLI_TREN = C([
    r(0,178,200,6,2) + ''.join(r(x, 184, 14, 6, 2) for x in range(6, 200, 30)),  # 0 ray, traversler
    r(30,100,100,52,6),  # 1 kazan
    r(120,66,60,86,4) + r(130,76,40,30,3),  # 2 kabin, cam
    p('M44,100 L40,70 L64,70 L60,100 Z') + r(36,62,32,10,3),  # 3 baca
    c(40,32,12) + c(60,20,9) + c(80,12,6),  # 4 duman
    _teker(56,160,18) + _teker(110,160,18) + _teker(158,164,14),  # 5 tekerlekler
    p('M30,150 L10,172 L30,172 Z'),  # 6 ön kalkan
    cizgi('M56,160 L110,160') + c(22,120,8),  # 7 biyel, far
])

DENGE_BISIKLETI = C([
    r(0,182,200,8,2),  # 0 yol
    _teker(46,156,24) + _teker(154,156,24),  # 1 tekerlekler
    p('M46,156 L90,110 L140,110 L154,156 L148,158 L136,118 L96,118 L52,160 Z'),  # 2 kadro (pedalsız)
    e(92,104,18,6),  # 3 sele
    rr(138,74,6,40,2,-14),  # 4 gidon borusu
    r(128,68,36,8,4),  # 5 gidon
    cizgi('M10,130 l16,0 M4,142 l16,0'),  # 6 hız çizgileri
    c(170,40,14),  # 7 güneş
])

TOMRUK_KAMYONU = C([
    r(0,182,200,10,2),  # 0 yol
    p('M150,96 L174,96 L192,124 L192,164 L150,164 Z') + p('M158,104 L172,104 L184,124 L158,124 Z'),  # 1 kabin
    r(8,148,142,14,2),  # 2 kasa tabanı
    ''.join(c(x, 132, 13) for x in (26, 54, 82, 110)) + ''.join(c(x, 108, 13) for x in (40, 68, 96)) + c(54,84,13) + c(82,84,13),  # 3 kütük uçları
    ''.join(c(x, 132, 5) for x in (26, 54, 82, 110)) + ''.join(c(x, 108, 5) for x in (40, 68, 96)) + c(54,84,5) + c(82,84,5),  # 4 yıllık halkalar
    r(124,90,8,58,2) + r(6,96,8,52,2),  # 5 dikmeler
    _teker(34,166,13) + _teker(110,166,13) + _teker(170,168,13),  # 6 tekerlekler
    cizgi('M14,120 L124,120'),  # 7 bağlama zinciri
], adimlar=[[1], [2], [5], [3], [4, 7], [0, 6]])

MERDIVENLI_ARAC = C([
    r(0,182,200,10,2),  # 0 apron
    r(170,10,30,172,2) + r(176,80,18,22,2) + r(176,30,18,22,2),  # 1 bina, pencereler
    r(10,140,110,26,4) + p('M20,140 L30,116 L70,116 L76,140 Z') + r(32,120,34,14,2),  # 2 araç ve kabin
    p('M80,140 L178,104 L178,114 L90,148 Z'),  # 3 merdiven
    r(150,96,22,16,2) + r(154,86,14,10,2),  # 4 eşya platformu, koli
    cizgi('M80,124 L178,88 M178,88 L178,104'),  # 5 korkuluk
    _teker(34,170,12) + _teker(96,170,12),  # 6 tekerlekler
    r(40,108,8,8,2),  # 7 tepe lambası
])

# ================= Meyve ve sebze =================

FEIJOA = C([
    _masa(),  # 0 masa
    e(60,130,30,44,-15),  # 1 bütün meyve
    cizgi('M52,90 l4,-8 l6,6 M60,88 l-2,-8'),  # 2 uç
    c(140,140,36),  # 3 kesilmiş yarım
    c(140,140,22),  # 4 krem iç
    ''.join(e(140 + 12 * __import__('math').cos(a), 140 + 12 * __import__('math').sin(a), 4, 6, a * 57) for a in (0, 1.57, 3.14, 4.71)),  # 5 çekirdek odaları
    e(110,40,18,8,-20) + e(150,34,18,8,20) + cizgi('M100,40 C120,50 140,46 170,30'),  # 6 dal, yapraklar
])

HUNNAP = C([
    cizgi('M10,40 C60,30 140,50 190,36'),  # 0 dal
    ''.join(e(x, y, 14, 7, a) for x, y, a in [(40,54,30),(90,30,-20),(130,58,20),(170,52,-30)]),  # 1 yapraklar
    cizgi('M60,40 L64,70 M110,44 L106,80 M150,44 L154,74'),  # 2 saplar
    e(64,86,14,18) + e(106,96,14,18) + e(154,90,14,18),  # 3 oval meyveler
    cizgi('M58,80 q6,6 12,0 M100,90 q6,6 12,0 M148,84 q6,6 12,0'),  # 4 parlaklık
    p('M40,150 L160,150 C156,178 130,188 100,188 C70,188 44,178 40,150 Z'),  # 5 kase
    e(76,146,12,9) + e(100,142,12,9) + e(124,146,12,9),  # 6 kasedeki meyveler
])

CARAMBOLA = C([
    r(0,184,200,12,2),  # 0 tezgâh
    p('M100,30 L122,84 L178,92 L134,128 L148,180 L100,150 L52,180 L66,128 L22,92 L78,84 Z'),  # 1 yıldız dilim
    p('M100,64 L112,94 L146,98 L120,118 L128,150 L100,132 L72,150 L80,118 L54,98 L88,94 Z'),  # 2 iç yıldız
    cizgi('M100,64 L100,112 M146,98 L100,112 M128,150 L100,112 M72,150 L100,112 M54,98 L100,112'),  # 3 dilim çizgileri
    ayna(e(88,104,3,5,40)) + e(100,90,3,5),  # 4 çekirdekler
    c(100,112,6),  # 5 orta
])

KUDRET_NARI = C([
    cizgi('M20,20 C40,40 30,70 50,90 C60,100 80,96 90,110'),  # 0 sarmaşık
    e(30,60,14,8,40) + e(70,94,12,7,-20) + e(130,36,14,8,-30),  # 1 yapraklar
    cizgi('M90,110 L98,124 M140,40 C150,60 150,80 146,96'),  # 2 saplar
    p('M98,124 C80,130 70,160 90,186 C110,196 130,186 132,160 C134,140 118,122 98,124 Z'),  # 3 tırtıklı meyve
    ''.join(e(x, y, 4, 2) for x, y in [(90,144),(110,140),(100,160),(118,166),(88,170),(106,180)]),  # 4 tırtıklar
    p('M146,96 C130,104 128,130 140,150 C156,150 168,126 160,104 Z') + cizgi('M144,104 C150,120 150,136 146,148'),  # 5 açılmış meyve
    c(150,118,3) + c(152,132,3) + c(148,144,3),  # 6 kırmızı tohumlar
])

YESIL_FASULYE = C([
    _masa(),  # 0 masa
    p('M20,150 C60,140 120,150 180,140 C182,146 180,150 176,152 C120,164 60,156 22,158 Z'),  # 1 uzun fasulye 1
    p('M30,120 C70,108 130,118 170,104 C174,110 172,116 168,118 C130,132 70,124 32,128 Z'),  # 2 fasulye 2
    p('M40,92 C80,80 130,92 160,74 C164,80 162,86 158,88 C130,104 80,96 42,100 Z'),  # 3 fasulye 3
    ''.join(c(x, y, 4) for x, y in [(60,152),(90,151),(120,150),(150,147),(70,122),(100,121),(130,118),(80,95),(110,94),(140,88)]),  # 4 tohum kabartıları
    cizgi('M180,140 l10,-6 M170,104 l10,-8 M160,74 l8,-10'),  # 5 sap uçları
    p('M110,40 C130,24 160,30 170,50 C150,60 126,58 110,40 Z') + cizgi('M110,40 C130,44 150,46 170,50'),  # 6 yaprak
])

YABAN_TURPU = C([
    r(0,184,200,12,2),  # 0 tezgâh
    p('M90,60 C70,40 60,20 66,6 C80,14 90,30 96,56 Z') + p('M106,56 C112,30 130,10 144,12 C140,30 126,46 110,62 Z'),  # 1 yapraklar
    p('M84,60 C80,90 84,130 96,178 C100,182 104,182 106,178 C118,130 120,90 116,60 Z'),  # 2 uzun kök
    cizgi('M92,80 l8,2 M94,100 l10,0 M96,122 l8,2 M98,144 l6,0'),  # 3 kök halkaları
    cizgi('M86,96 l-14,6 M114,112 l14,4 M92,140 l-12,8'),  # 4 kılcal kökler
    e(160,164,28,12) + c(160,160,10),  # 5 rendelenmiş tabak
    r(20,120,30,60,4) + cizgi('M26,130 l18,0 M26,142 l18,0 M26,154 l18,0 M26,166 l18,0'),  # 6 rende
])

EDAMAME = C([
    _masa(),  # 0 masa
    p('M30,180 L170,180 C170,150 140,140 100,140 C60,140 30,150 30,180 Z'),  # 1 kase
    p('M40,60 C50,40 100,30 140,46 C150,52 150,62 140,66 C100,78 52,80 40,60 Z'),  # 2 bakla kabuğu
    c(64,58,12) + c(94,54,12) + c(124,56,12),  # 3 taneler
    cizgi('M140,50 l18,-10'),  # 4 sap
    e(70,140,16,7,-10) + e(110,136,16,7,8) + e(140,142,14,6,-6),  # 5 kasedeki baklalar
    e(180,110,8,6) + e(166,96,8,6),  # 6 çıkmış taneler
], adimlar=[[2], [3], [4], [1], [5], [6, 0]])

MOR_HAVUC = C([
    r(0,184,200,12,2),  # 0 tezgâh
    p('M40,60 C60,60 100,100 160,170 C164,176 158,180 152,176 C90,120 46,90 34,72 C32,66 34,60 40,60 Z'),  # 1 mor havuç
    cizgi('M60,80 l8,-6 M84,104 l8,-6 M110,128 l8,-6 M134,152 l6,-6'),  # 2 halkalar
    cizgi('M38,62 C30,40 36,20 50,10 M40,60 C40,36 56,24 70,22 M36,64 C20,50 10,40 6,24'),  # 3 yeşil saplar
    e(50,10,6,10,-20) + e(70,22,10,6) + e(6,24,6,10,20),  # 4 yaprak uçları
    c(150,90,24) + c(150,90,14),  # 5 kesilmiş dilim
    cizgi('M150,76 L150,104 M136,90 L164,90'),  # 6 dilim çizgisi
])

DEMIRHINDI = C([
    r(0,184,200,12,2),  # 0 tezgâh
    p('M20,120 C40,90 90,80 130,92 C150,98 166,110 172,124 C160,118 146,112 130,110 C90,102 50,110 28,130 Z'),  # 1 uzun kabuk
    cizgi('M60,100 q4,8 0,16 M90,94 q4,8 0,16 M120,96 q4,8 0,14'),  # 2 boğumlar
    p('M40,176 C40,150 70,140 100,146 C130,150 150,164 150,178 Z'),  # 3 açılmış kabuk
    e(70,160,12,8,-10) + e(98,158,12,8) + e(124,164,12,8,10),  # 4 meyve etli tohumlar
    cizgi('M172,124 C180,110 186,94 182,80') + e(186,70,8,4,-60),  # 5 sap, yaprak
    e(176,166,8,6) + e(160,174,6,4),  # 6 çekirdekler
])

KIRMIZI_LAHANA = C([
    _masa(186),  # 0 tezgâh
    p('M40,120 C40,70 70,46 100,46 C130,46 160,70 160,120 C160,160 130,182 100,182 C70,182 40,160 40,120 Z'),  # 1 kesilmiş yarım
    p('M54,120 C54,80 80,60 100,60 C120,60 146,80 146,120 C146,152 124,170 100,170 C76,170 54,152 54,120 Z'),  # 2 iç katman
    ayna(cizgi('M100,68 C80,80 70,100 76,124 C80,140 72,152 66,160 M100,80 C88,92 84,110 88,128')),  # 3 kıvrımlı damarlar
    p('M92,140 L100,90 L108,140 C108,160 92,160 92,140 Z'),  # 4 sap
    ayna(e(30,60,16,10,-30)),  # 5 dış yapraklar
])

# ================= Dinozorlar =================

CURLINGCI_DINOZOR = C([
    p('M0,170 C60,164 140,176 200,168 L200,196 L0,196 Z') + c(170,182,14) + c(170,182,6),  # 0 buz, hedef
    *_d(-2,62,0.64),  # 1–6 dinozor
    p('M100,170 C100,160 130,160 130,170 L130,176 L100,176 Z') + cizgi('M108,160 C108,150 122,150 122,160'),  # 7 curling taşı
    rr(70,120,8,60,3,-30) + r(56,170,30,6,3),  # 8 süpürge
    cizgi('M140,172 l16,0 M136,180 l14,0'),  # 9 kayma çizgileri
])

KARTOPU_OYNAYAN_DINOZOR = C([
    _karli_yer(186),  # 0 karlı yer
    *_d(10,64,0.66),  # 1–6 dinozor
    c(94,140,10),  # 7 elindeki kartopu
    c(150,80,8) + cizgi('M136,84 l-10,2 M138,92 l-10,4'),  # 8 uçan kartopu
    p('M150,186 C150,150 196,150 196,186 Z') + c(172,140,10),  # 9 kardan kale
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [8, 9, 0]])

TIRMANICI_DINOZOR = C([
    r(130,0,70,196) + ''.join(e(x, y, 7, 5, a) for x, y, a in [(150,30,20),(176,60,-20),(146,90,0),(180,120,30),(150,150,-10),(176,176,0)]),  # 0 tırmanma duvarı ve tutamaklar
    *_d(-2,40,0.72, True),  # 1–6 dinozor
    cizgi('M120,0 L120,60') + r(70,120,40,8,3),  # 7 ip, emniyet kemeri
    p('M94,72 C96,56 124,54 126,70 Z'),  # 8 kask
    cizgi('M0,190 L130,190'),  # 9 zemin
])

TEFCI_DINOZOR = C([
    r(4,186,192,8,3),  # 0 sahne
    *_d(-2,52,0.74),  # 1–6 dinozor
    c(132,124,20) + c(132,124,12) + ''.join(r(x, y, 6, 4, 1) for x, y in [(116,110),(144,108),(146,136),(114,138)]),  # 7 tef ve ziller
    cizgi('M160,104 l10,-6 M162,124 l12,0 M160,144 l10,6'),  # 8 ses çizgileri
    _nota(30,50) + _nota(176,40),  # 9 notalar
], adimlar=[[4], [5], [1, 2], [3], [6, 7], [8, 9, 0]])

SALINCAKTA_DINOZOR = C([
    cizgi('M0,190 L200,190') + cizgi('M10,190 L40,10 L160,10 L190,190') + cizgi('M40,10 L160,10'),  # 0 salıncak çerçevesi
    cizgi('M80,10 L70,130 M130,10 L132,130'),  # 1 zincirler
    *_d(40,26,0.6),  # 2–7 dinozor
    r(60,130,80,8,3),  # 8 oturak
    cizgi('M20,150 c6,-4 12,0 18,-4 M170,140 c6,-4 12,0 18,-4'),  # 9 rüzgâr çizgileri
])

KAYDIRAKTAN_KAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(150,40,8,148,2) + r(186,40,8,148,2) + cizgi('M150,70 L194,70 M150,100 L194,100 M150,130 L194,130 M150,160 L194,160'),  # 1 merdiven
    r(146,34,52,10,3),  # 2 platform
    p('M146,44 L10,176 L10,188 L28,188 L156,58 Z'),  # 3 kaydırak
    *_d(50,42,0.5),  # 4–9 dinozor
])

TAHTEREVALLI_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M90,188 L100,150 L110,188 Z'),  # 1 dayanak
    rr(10,148,180,10,4,-12),  # 2 tahta
    *_d(-2,38,0.62),  # 3–8 dinozor
    p('M150,120 C150,100 178,100 178,120 C178,134 150,134 150,120 Z') + c(164,96,12) + nokta(160,94,2) + nokta(168,94,2) + cizgi('M158,102 q6,4 12,0'),  # 9 karşıdaki ayıcık
], adimlar=[[6], [7], [3, 4], [5], [8], [0, 1, 2, 9]])

ATLIKARINCADA_DINOZOR = C([
    cizgi('M0,190 L200,190') + r(10,170,180,14,4),  # 0 zemin, platform
    p('M4,40 L100,6 L196,40 Z') + r(96,40,8,130,2),  # 1 çatı, direk
    *_d(20,40,0.6),  # 2–7 dinozor
    p('M60,150 C56,130 76,120 100,124 L130,122 C138,116 148,118 150,126 L140,134 C136,150 118,156 96,156 C80,156 64,156 60,150 Z')
    + r(70,154,6,16,2) + r(120,154,6,16,2),  # 8 at
    cizgi('M20,40 L20,60 M180,40 L180,60') + c(20,64,5) + c(180,64,5),  # 9 lambalar
])

HAMAKTA_DINOZOR = C([
    cizgi('M0,190 L200,190') + r(14,40,14,150,4) + r(172,40,14,150,4) + e(21,32,19,18) + e(179,32,19,18),  # 0 ağaçlar
    cizgi('M20,70 L40,110 M180,70 L160,110'),  # 1 ipler
    p('M30,110 C60,170 140,170 170,110 C130,130 70,130 30,110 Z'),  # 2 hamak
    *_d(30,0,0.62),  # 3–8 dinozor
    cizgi('M150,20 l8,0 l-8,8 l8,0 M166,8 l6,0 l-6,6 l6,0'),  # 9 uyku Z'leri
])

FIDAN_DIKEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + p('M140,188 C140,176 180,176 180,188 Z'),  # 0 zemin, toprak
    *_d(-2,62,0.64),  # 1–6 dinozor
    r(156,120,6,62,2) + e(150,116,12,7,-30) + e(170,110,12,7,30) + e(158,98,8,12),  # 7 fidan
    rr(96,120,6,64,2,20) + p('M100,176 L118,174 L120,190 L100,190 Z'),  # 8 kürek
    p('M118,150 L134,150 L132,166 L120,166 Z') + cizgi('M134,154 l10,6 M134,158 l8,10'),  # 9 sulama kabı
])

YAGMURDA_ZIPLAYAN_DINOZOR = C([
    e(100,186,80,8) + cizgi('M30,176 l-6,-8 M170,176 l6,-8'),  # 0 su birikintisi ve sıçrama
    *_d(14,30,0.72),  # 1–6 dinozor
    r(56,148,16,30,4) + r(82,148,16,30,4),  # 7 yağmur botları
    p('M120,20 C120,0 190,0 190,20 Z') + cizgi('M155,20 L140,70'),  # 8 şemsiye
    cizgi('M20,20 l-4,10 M40,40 l-4,10 M60,14 l-4,10 M10,70 l-4,10 M180,60 l-4,10'),  # 9 yağmur damlaları
])

# ================= Çiçekler =================

IRIS = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M100,184 L100,90'),  # 1 sap
    ayna(p('M96,184 C80,150 70,120 66,90 C80,110 90,140 100,170 Z')),  # 2 kılıç yapraklar
    p('M100,96 C86,80 84,50 100,30 C116,50 114,80 100,96 Z'),  # 3 dik taç yaprak
    ayna(p('M100,96 C80,90 56,96 50,120 C66,124 86,114 100,100 Z')),  # 4 sarkık taç yapraklar
    ayna(cizgi('M92,100 C80,104 70,110 64,116')) + cizgi('M100,90 L100,50'),  # 5 sakal çizgileri
    ayna(_kelebek(170,40)),  # 6 kelebekler
])

VERBENA = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M100,184 C100,140 80,100 60,70 M100,184 C100,140 120,110 146,80 M100,184 L100,60'),  # 1 dallanan saplar
    e(80,150,16,6,-30) + e(122,140,16,6,30) + e(88,110,12,5,-40),  # 2 yapraklar
    ''.join(cicek5(60 + 9 * __import__('math').cos(a), 64 + 9 * __import__('math').sin(a), 0.32) for a in (0, 1.26, 2.51, 3.77, 5.03)) + cicek5(60,64,0.32),  # 3 sol küme
    ''.join(cicek5(100 + 10 * __import__('math').cos(a), 50 + 10 * __import__('math').sin(a), 0.34) for a in (0, 1.26, 2.51, 3.77, 5.03)) + cicek5(100,50,0.34),  # 4 orta küme
    ''.join(cicek5(146 + 9 * __import__('math').cos(a), 72 + 9 * __import__('math').sin(a), 0.32) for a in (0, 1.26, 2.51, 3.77, 5.03)) + cicek5(146,72,0.32),  # 5 sağ küme
    _kelebek(30,30),  # 6 kelebek
])

ADACAYI_CICEGI = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M60,184 L60,60 M100,184 L100,40 M140,184 L140,70'),  # 1 saplar
    e(48,170,18,8,-20) + e(112,166,18,8,20) + e(150,172,16,7,20) + e(86,174,16,7,-20),  # 2 yapraklar
    ''.join(e(60 + (8 if i % 2 else -8), y, 7, 4, 30 if i % 2 else -30) for i, y in enumerate(range(66, 140, 12))),  # 3 sol başak
    ''.join(e(100 + (8 if i % 2 else -8), y, 7, 4, 30 if i % 2 else -30) for i, y in enumerate(range(46, 130, 12))),  # 4 orta başak
    ''.join(e(140 + (8 if i % 2 else -8), y, 7, 4, 30 if i % 2 else -30) for i, y in enumerate(range(76, 150, 12))),  # 5 sağ başak
    e(170,40,8,5) + e(176,46,8,5,40) + cizgi('M164,44 l-6,4'),  # 6 arı
])

AGAPANT = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M100,184 L100,90'),  # 1 uzun sap
    ayna(p('M96,184 C70,170 50,160 30,166 C50,150 76,156 100,176 Z')),  # 2 kayış yapraklar
    ayna(cizgi('M100,90 L70,60 M100,90 L80,46 M100,90 L60,80')) + cizgi('M100,90 L100,40'),  # 3 çiçek sapçıkları
    ayna(e(68,56,6,10,-40) + e(78,42,6,10,-20) + e(56,78,6,10,-60)) + e(100,34,6,10),  # 4 boru çiçekler
    c(100,90,6),  # 5 göbek
    ayna(_kelebek(30,30)),  # 6 kelebekler
])

KOSMOS = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M60,184 C64,140 58,110 60,80 M140,184 C136,150 142,120 140,60'),  # 1 ince saplar
    cizgi('M62,140 l-14,-10 l-6,4 M62,140 l-10,-16 M138,130 l14,-10 l6,4 M138,130 l10,-16'),  # 2 tüy yapraklar
    ''.join(f'<g transform="rotate({a} 60 70)">' + e(60, 50, 9, 18) + '</g>' for a in range(0, 360, 45)),  # 3 sol çiçek yaprakları
    ''.join(f'<g transform="rotate({a} 140 54)">' + e(140, 32, 10, 20) + '</g>' for a in range(0, 360, 45)),  # 4 sağ çiçek yaprakları
    c(60,70,8) + c(140,54,9),  # 5 göbekler
    e(100,160,6,10) + cizgi('M100,170 L100,184'),  # 6 tomurcuk
], adimlar=[[5], [4], [3], [1], [2, 6], [0]])

KALA = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M80,184 C80,140 76,110 70,80 M124,184 C124,150 128,120 134,90'),  # 1 saplar
    p('M100,184 C70,170 40,150 36,120 C60,130 84,150 104,176 Z') + p('M104,184 C130,170 166,156 170,126 C146,134 122,152 104,178 Z'),  # 2 ok yapraklar
    p('M70,80 C50,70 44,40 60,20 C70,30 90,40 96,60 C90,72 80,80 70,80 Z'),  # 3 sol huni çiçek
    p('M134,90 C154,80 164,50 150,30 C140,40 118,48 112,70 C118,82 124,90 134,90 Z'),  # 4 sağ huni çiçek
    e(74,58,3,12,20) + e(130,66,3,12,-20),  # 5 sarı başaklar
])

CICEKLI_BALINA = C([
    deniz(160, 6),  # 0 deniz
    p('M20,120 C20,80 70,60 120,64 C160,68 176,100 170,130 C166,150 140,160 100,160 C50,160 20,150 20,120 Z'),  # 1 gövde
    p('M168,120 L196,96 L190,124 L198,150 Z'),  # 2 kuyruk
    p('M24,128 C60,150 120,152 160,138 C140,158 60,162 24,128 Z'),  # 3 karın
    nokta(48,104,4) + cizgi('M30,124 Q44,132 60,126') + e(90,136,14,7,20),  # 4 göz, ağız, yüzgeç
    cizgi('M80,62 C76,40 66,30 56,26 M80,62 C84,40 94,30 104,26'),  # 5 su fıskiyesi
    cicek5(56,22,0.5) + cicek5(104,22,0.5) + cicek5(80,40,0.45),  # 6 fıskiyedeki çiçekler
    cicek5(120,96,0.5) + cicek5(146,110,0.4),  # 7 sırttaki çiçekler
])

CICEKLI_SEPET = C([
    r(0,184,200,12,2),  # 0 masa
    p('M40,120 L160,120 L146,184 L54,184 Z'),  # 1 sepet
    cizgi('M44,140 L156,140 M48,160 L152,160') + ayna(cizgi('M70,120 L74,184')) + cizgi('M100,120 L100,184'),  # 2 örgü
    r(34,114,132,10,3),  # 3 ağız bandı
    ayna(cicek5(60,108,0.8)) + cicek5(100,100,0.9),  # 4 çiçekler
    ayna(e(78,116,10,5,-20)),  # 5 yapraklar
    ayna(cicek5(80,90,0.45)),  # 6 küçük çiçekler
])

CICEKLI_LAMA = C([
    cizgi('M0,188 L200,188') + cizgi('M160,188 l4,-10 l4,10'),  # 0 zemin
    r(70,140,10,46,3) + r(86,142,10,44,3) + r(130,142,10,44,3) + r(146,140,10,46,3),  # 1 bacaklar
    p('M60,130 C58,108 90,100 120,102 C150,104 166,114 164,134 C160,152 64,154 60,130 Z'),  # 2 yünlü gövde
    p('M66,118 C58,90 56,66 60,50 L80,50 C80,70 82,96 88,112 Z'),  # 3 uzun boyun
    e(68,42,16,13) + e(60,24,4,10,-10) + e(76,24,4,10,10),  # 4 baş, kulaklar
    nokta(64,40,2.5) + nokta(74,40,2.5) + e(68,50,5,3),  # 5 yüz
    cicek5(58,32,0.35) + cicek5(80,32,0.35) + cicek5(69,28,0.3),  # 6 çiçek taç
    cicek5(100,118,0.5) + cicek5(130,116,0.5) + cizgi('M66,80 C70,82 80,82 84,80') + cicek5(76,84,0.35),  # 7 sırttaki çiçekler, kolye
])

CICEKLI_ORDEK = C([
    deniz(150, 5),  # 0 gölet
    p('M40,130 C40,104 70,96 100,100 C140,104 166,118 160,140 C150,156 60,158 40,130 Z'),  # 1 gövde
    p('M156,120 L180,104 L170,128 Z'),  # 2 kuyruk
    p('M60,110 C56,90 58,70 66,60 L80,64 C76,76 76,92 80,104 Z'),  # 3 boyun
    c(70,50,18),  # 4 baş
    p('M52,52 L30,56 L52,62 Z') + nokta(68,46,3),  # 5 gaga, göz
    cicek5(70,30,0.5) + cicek5(84,36,0.35),  # 6 başındaki çiçek
    p('M90,120 C110,108 136,112 140,128 C120,134 100,132 90,120 Z') + cicek5(30,166,0.4) + cicek5(170,170,0.4),  # 7 kanat, nilüferler
])


YENI = {
    'serval': KARAKAL, 'mara': MARA, 'dag-sicani': WOMBAT, 'impala': IMPALA, 'quokka': QUOKKA,
    'nandu': KAZUAR, 'karabatak': KARABATAK, 'deniz-ejderi': DENIZ_EJDERI, 'oselo': OSELO, 'kinkaju': KINKAJU,
    'kardan-zebra': KARDAN_ZEBRA, 'kardan-tukan': KARDAN_TUKAN, 'kardan-kunduz': KARDAN_KUNDUZ,
    'kizakli-kirpi': KIZAKLI_KIRPI, 'kayakci-zurafa': KAYAKCI_ZURAFA, 'patenci-fok': PATENCI_FOK,
    'karli-ruzgar-turbini': KARLI_RUZGAR_TURBINI, 'karli-atlikarinca': KARLI_ATLIKARINCA,
    'kardan-deve': KARDAN_DEVE, 'kar-kureyen-ayi': KAR_KUREYEN_AYI,
    'cift-katli-tren': CIFT_KATLI_TREN, 'vinc-gemisi': VINC_GEMISI, 'tekne-tasiyan-kamyon': ARABA_TASIYICI,
    'misir-arabasi': MISIR_ARABASI, 'elektrikli-otobus': ELEKTRIKLI_OTOBUS, 'tarim-dronu': TARIM_DRONU,
    'nostaljik-tren': BUHARLI_TREN, 'denge-bisikleti': DENGE_BISIKLETI, 'tomruk-kamyonu': TOMRUK_KAMYONU,
    'esya-asansoru': MERDIVENLI_ARAC,
    'feijoa': FEIJOA, 'hunnap': HUNNAP, 'yildiz-anason': CARAMBOLA, 'kudret-nari': KUDRET_NARI,
    'borulce': YESIL_FASULYE, 'yaban-turpu': YABAN_TURPU, 'edamame': EDAMAME, 'mor-havuc': MOR_HAVUC,
    'kirmizi-lahana': KIRMIZI_LAHANA, 'demirhindi': DEMIRHINDI,
    'curlingci-dinozor': CURLINGCI_DINOZOR, 'kartopu-oynayan-dinozor': KARTOPU_OYNAYAN_DINOZOR,
    'tirmanma-duvarinda-dinozor': TIRMANICI_DINOZOR, 'tefci-dinozor': TEFCI_DINOZOR, 'salincakta-dinozor': SALINCAKTA_DINOZOR,
    'kaydiraktan-kayan-dinozor': KAYDIRAKTAN_KAYAN_DINOZOR, 'tahterevalli-dinozor': TAHTEREVALLI_DINOZOR,
    'atlikarincada-dinozor': ATLIKARINCADA_DINOZOR, 'hamakta-dinozor': HAMAKTA_DINOZOR,
    'fidan-diken-dinozor': FIDAN_DIKEN_DINOZOR, 'yagmurda-ziplayan-dinozor': YAGMURDA_ZIPLAYAN_DINOZOR,
    'kaplan-cicegi': IRIS, 'civanpercemi': VERBENA, 'liatris': ADACAYI_CICEGI, 'yabani-havuc-cicegi': AGAPANT, 'rudbekya': KOSMOS,
    'melek-borusu': KALA, 'cicekli-balina': CICEKLI_BALINA, 'hasir-saksi': CICEKLI_SEPET, 'cicekli-lama': CICEKLI_LAMA,
    'cicekli-ordek': CICEKLI_ORDEK,
}
assert len(YENI) == 61
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
