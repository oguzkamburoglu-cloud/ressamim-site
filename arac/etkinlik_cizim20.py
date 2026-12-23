"""Parti 20 (23 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (karli-telefon-kulubesi, karli-kus-evi, kakao-meyvesi, meyveli-yogurt,
cicekli-gozluk, cicekli-balon, cicekli-dondurma, karda-kamp-atesi, gergedan-bocegi, kartopu-cicegi)
x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim19  # noqa: F401
from etkinlik_cizim4 import deniz, cicek5
from etkinlik_cizim9 import _d


def _kar(*xy):
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


def _zemin(y=190):
    return r(0, y, 200, 6, 2)


def _karli_yer(y=184):
    return p(f'M0,{y} C40,{y - 8} 80,{y + 4} 120,{y - 4} C150,{y - 10} 180,{y} 200,{y - 4} L200,196 L0,196 Z')


# ================= Hayvanlar =================

EMU = C([
    cizgi('M0,188 L200,188') + cizgi('M20,188 l5,-10 l5,10 M170,188 l5,-12 l5,12'),  # 0 kurak ova, otlar
    cizgi('M96,140 L88,186 L76,188 M116,140 L122,186 L134,188'),  # 1 uzun bacaklar
    p('M60,120 C56,84 96,70 128,80 C156,90 164,120 148,138 C126,156 70,152 60,120 Z'),  # 2 tüylü gövde
    cizgi('M80,96 C90,110 100,104 106,118 M120,92 C126,108 136,104 140,120'),  # 3 tüy çizgileri
    p('M70,94 C62,70 64,44 70,30 L80,30 C76,46 76,70 84,92 Z'),  # 4 uzun boyun
    e(74,26,14,11),  # 5 baş
    p('M60,26 L44,30 L60,32 Z') + nokta(76,22,3),  # 6 gaga, göz
], adimlar=[[5, 6], [4], [2], [3], [1], [0]])

ANTILOP = C([
    cizgi('M0,188 L200,188') + cizgi('M150,188 l6,-12 l6,12'),  # 0 savan
    r(64,132,9,54,3) + r(80,136,9,50,3) + r(124,136,9,50,3) + r(140,132,9,54,3),  # 1 ince bacaklar
    p('M56,128 C52,100 80,92 112,94 C142,96 160,106 158,126 C156,144 66,146 56,128 Z'),  # 2 gövde
    cizgi('M64,124 C90,130 130,130 154,122') + cizgi('M156,108 l12,8'),  # 3 yan çizgi, kuyruk
    p('M62,104 C54,86 48,70 44,58 L58,52 C64,68 70,86 76,100 Z'),  # 4 boyun
    e(44,52,16,11,-20),  # 5 baş
    cizgi('M44,42 C38,24 44,10 52,4 M52,44 C52,26 60,14 68,10'),  # 6 uzun düz boynuzlar
    nokta(46,48,3) + e(30,58,4,3) + e(56,40,5,9,30),  # 7 göz, burun, kulak
])

BALINA_KOPEKBALIGI = C([
    deniz(20, 5),  # 0 deniz yüzü
    p('M156,100 L196,72 L184,104 L196,134 Z'),  # 1 kuyruk
    p('M16,104 C20,78 80,70 130,82 C150,88 160,96 160,106 C160,118 140,126 110,130 C60,136 14,126 16,104 Z'),  # 2 dev gövde
    p('M96,80 L110,52 L122,84 Z'),  # 3 sırt yüzgeci
    p('M70,124 L56,156 L92,128 Z'),  # 4 yan yüzgeç
    ''.join(c(x, y, 3) for x, y in [(60,92),(80,88),(100,90),(120,94),(70,108),(92,106),(114,108),(136,104),(140,92)]),  # 5 benekler
    cizgi('M18,108 C34,114 50,114 62,110') + nokta(36,96,3),  # 6 geniş ağız, göz
    c(170,44,5) + c(182,30,4),  # 7 kabarcıklar
])

SEMPANZE = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M60,180 C50,150 56,116 100,112 C144,116 150,150 140,180 Z'),  # 1 gövde
    p('M62,130 C40,140 34,170 46,182 L60,180 C54,164 60,150 70,142 Z') + p('M138,130 C160,140 166,170 154,182 L140,180 C146,164 140,150 130,142 Z'),  # 2 uzun kollar
    c(100,76,40),  # 3 baş
    c(56,74,12) + c(144,74,12),  # 4 kulaklar
    p('M72,72 C72,50 128,50 128,72 C128,92 118,110 100,110 C82,110 72,92 72,72 Z'),  # 5 açık renkli yüz
    nokta(88,70,4) + nokta(112,70,4) + cizgi('M84,62 Q88,58 92,62 M108,62 Q112,58 116,62'),  # 6 gözler, kaşlar
    e(100,94,16,10) + cizgi('M88,96 Q100,104 112,96') + nokta(96,86,2) + nokta(104,86,2),  # 7 ağız, burun delikleri
], adimlar=[[3], [5], [4], [6, 7], [1], [2, 0]])

KANADA_GEYIGI = C([
    cizgi('M0,188 L200,188') + cizgi('M170,188 L170,120 M160,150 L182,140'),  # 0 zemin, kuru ağaç
    r(70,136,12,50,4) + r(92,140,12,46,4) + r(132,140,12,46,4) + r(150,136,12,50,4),  # 1 bacaklar
    p('M62,132 C58,100 90,92 130,94 C160,96 170,116 166,134 C162,150 70,152 62,132 Z'),  # 2 iri gövde
    p('M60,96 C50,80 50,64 56,56 L74,58 C76,72 78,86 84,100 Z'),  # 3 boyun ve hörgüç
    p('M36,62 C34,48 52,42 66,48 C72,60 70,76 60,84 C48,90 30,84 36,62 Z'),  # 4 uzun burunlu baş
    p('M58,46 C40,40 30,26 32,10 L40,22 L44,8 L50,24 L56,10 L58,30 Z') + p('M66,46 C84,40 94,26 92,10 L84,22 L80,8 L74,24 L68,10 L66,30 Z'),  # 5 kürek boynuzlar
    nokta(56,60,3) + e(38,78,5,4) + cizgi('M54,86 C54,96 60,100 62,92'),  # 6 göz, burun, gerdan sakalı
])

GEKKO = C([
    r(10,30,180,150,10),  # 0 taş duvar
    ''.join(cizgi(f'M{x},30 L{x},180') for x in (70, 130)) + cizgi('M10,90 L190,90 M10,140 L190,140'),  # 1 taş araları
    p('M100,64 C120,64 126,90 122,120 C118,150 110,166 100,170 C90,166 82,150 78,120 C74,90 80,64 100,64 Z'),  # 2 gövde
    cizgi('M100,170 C104,186 120,186 126,176'),  # 3 kıvrık kuyruk
    c(100,50,18),  # 4 baş
    c(91,44,6) + c(109,44,6) + nokta(91,44,3) + nokta(109,44,3) + cizgi('M92,58 Q100,62 108,58'),  # 5 iri gözler, gülümseme
    ''.join(cizgi(f'M{x1},{y1} L{x2},{y2}') + c(x2, y2, 5) for x1, y1, x2, y2 in
            [(82,84,56,70),(118,84,144,70),(84,140,58,156),(116,140,142,156)]),  # 6 bacaklar ve yapışkan parmaklar
    ''.join(c(100, y, 4) for y in (90, 110, 130)),  # 7 sırt benekleri
], adimlar=[[4], [5], [2], [6], [3, 7], [0, 1]])

GERGEDAN_BOCEGI = C([
    r(0,186,200,10),  # 0 toprak
    ayna(cizgi('M80,90 L50,76 L36,88 M80,120 L48,122 L36,136 M84,146 L56,162 L48,176')),  # 1 altı bacak
    e(100,130,34,46),  # 2 parlak kabuk
    cizgi('M100,86 L100,176'),  # 3 kanat çizgisi
    e(100,76,24,18),  # 4 göğüs
    p('M92,62 C90,40 96,20 100,8 C104,20 110,40 108,62 Z'),  # 5 kocaman boynuz
    ayna(cizgi('M86,62 C74,50 70,44 66,36')) + nokta(90,68,3) + nokta(110,68,3),  # 6 antenler, gözler
], adimlar=[[2], [3], [4], [5], [6], [1, 0]])

ARA_PAPAGANI = C([
    cizgi('M0,172 C60,168 140,176 200,170'),  # 0 dal
    p('M104,150 C110,170 112,186 106,198 L96,198 C96,184 98,168 96,152 Z'),  # 1 uzun kuyruk
    p('M74,96 C70,70 90,52 112,56 C132,62 134,90 128,120 C122,146 112,158 100,158 C84,156 76,126 74,96 Z'),  # 2 gövde
    p('M118,88 C140,100 146,130 132,154 C124,140 120,116 118,88 Z'),  # 3 kanat
    cizgi('M122,106 l14,10 M124,122 l12,10 M126,138 l8,8'),  # 4 kanat tüyleri
    c(96,50,20),  # 5 baş
    p('M78,46 C66,48 64,64 74,70 C76,60 78,54 84,52 Z'),  # 6 kıvrık gaga
    e(100,46,8,10) + nokta(102,46,3),  # 7 yüz lekesi, göz
    e(96,170,8,4) + e(110,170,8,4),  # 8 ayaklar
])

DINGO = C([
    cizgi('M0,188 L200,188') + c(170,40,14),  # 0 kızıl toprak, güneş
    p('M150,120 C172,112 184,96 182,80 C176,98 162,108 146,110 Z'),  # 1 kabarık kuyruk
    r(66,140,12,46,4) + r(84,144,12,42,4) + r(124,144,12,42,4) + r(140,140,12,46,4),  # 2 bacaklar
    p('M60,136 C56,108 84,100 116,102 C144,104 156,116 154,134 C152,150 64,152 60,136 Z'),  # 3 gövde
    p('M30,96 C30,76 50,64 70,70 C82,76 86,96 80,112 C66,120 40,116 30,96 Z'),  # 4 baş
    p('M44,72 L40,46 L58,66 Z') + p('M66,68 L74,44 L80,70 Z'),  # 5 dik kulaklar
    p('M30,96 C20,98 14,104 18,110 C26,112 36,108 40,104 Z') + e(16,104,4,3) + nokta(52,86,3),  # 6 burun, göz
], adimlar=[[4], [5], [6], [3], [2], [1, 0]])

FOK_YAVRUSU = C([
    p('M0,150 C50,140 150,140 200,150 L200,196 L0,196 Z'),  # 0 buz
    p('M150,140 C170,136 186,144 188,158 C176,154 164,152 150,152 Z'),  # 1 arka yüzgeçler
    e(110,140,60,28),  # 2 tombul beyaz gövde
    c(64,112,30),  # 3 yuvarlak baş
    c(54,104,7) + c(78,104,7) + nokta(54,104,4) + nokta(78,104,4),  # 4 kocaman kara gözler
    e(66,122,7,5) + cizgi('M60,128 Q66,132 72,128') + cizgi('M50,124 l-14,-2 M50,128 l-14,4 M82,124 l14,-2 M82,128 l14,4'),  # 5 burun, ağız, bıyık
    e(86,160,14,6,-20),  # 6 ön yüzgeç
])

# ================= Kış =================

KARDAN_PANDA = C([
    _karli_yer(),  # 0 karlı yer
    c(100,140,44),  # 1 alt kar topu
    c(100,74,32),  # 2 baş kar topu
    c(74,48,11) + c(126,48,11),  # 3 kara kulaklar
    e(88,72,9,11,-20) + e(112,72,9,11,20) + nokta(88,72,3) + nokta(112,72,3),  # 4 göz lekeleri
    e(100,88,6,4) + cizgi('M94,96 Q100,100 106,96'),  # 5 burun, ağız
    cizgi('M58,128 L26,104 M142,128 L174,104') + cizgi('M30,108 l-8,-2 M170,108 l8,-2'),  # 6 dal kollar
    p('M70,104 C80,114 120,114 130,104 L132,116 C120,124 80,124 68,116 Z') + r(118,112,12,26,3),  # 7 atkı
    c(100,140,4) + c(100,158,4),  # 8 düğmeler
    _kar((30, 30), (170, 30), (160, 70)),  # 9 kar taneleri
], adimlar=[[2], [3], [4, 5], [1], [6, 7], [8, 9, 0]])

KARDAN_FLAMINGO = C([
    _karli_yer(),  # 0 karlı yer
    cizgi('M100,186 L100,150 M100,150 L86,158 L98,166'),  # 1 tek ince bacak
    e(110,130,40,24),  # 2 kar topu gövde
    p('M120,116 C150,110 160,126 150,140 C140,130 130,124 120,116 Z'),  # 3 kanat
    p('M80,124 C64,110 60,80 70,60 C76,48 90,46 96,54 C88,64 80,80 90,110 Z'),  # 4 kıvrık boyun
    c(84,50,12),  # 5 baş
    p('M72,50 L60,58 C60,66 66,70 70,64 L74,56 Z') + nokta(86,46,2.6),  # 6 bükük gaga, göz
    p('M74,38 C80,26 92,26 96,38 Z') + c(85,24,5),  # 7 ponponlu bere
    _kar((30, 40), (160, 40), (180, 90)),  # 8 kar taneleri
])

PATENCI_KEDI = C([
    e(100,180,90,12),  # 0 buz pisti
    cizgi('M80,150 L70,172 M116,150 L132,170') + r(56,170,30,6,3) + r(122,168,30,6,3),  # 1 bacaklar ve patenler
    p('M74,150 C70,120 80,96 100,96 C120,96 130,120 126,150 Z'),  # 2 gövde, kazak
    cizgi('M78,126 L122,126'),  # 3 kazak çizgisi
    cizgi('M78,110 L48,92 M122,110 L152,96'),  # 4 açık kollar
    c(100,70,26),  # 5 baş
    p('M80,52 L80,30 L94,46 Z') + p('M120,52 L120,30 L106,46 Z'),  # 6 kulaklar
    nokta(90,68,3) + nokta(110,68,3) + e(100,78,4,3) + cizgi('M76,80 l-16,-2 M124,80 l16,-2'),  # 7 yüz, bıyıklar
    cizgi('M126,140 C150,150 160,130 150,120'),  # 8 kuyruk
])

KARDA_KAMP_ATESI = C([
    _karli_yer(186),  # 0 karlı yer
    ayna(rr(46,150,70,12,6,-18)),  # 1 çapraz odunlar
    p('M100,40 C120,70 132,90 128,120 C124,142 112,150 100,150 C88,150 76,142 72,120 C68,90 80,70 100,40 Z'),  # 2 büyük alev
    p('M100,86 C110,100 114,112 112,126 C110,138 104,142 100,142 C96,142 90,138 88,126 C86,112 90,100 100,86 Z'),  # 3 iç alev
    ayna(c(40,170,12) + c(28,160,9)),  # 4 taşlar
    ayna(cizgi('M60,60 l-6,-8 M50,90 l-10,-2')),  # 5 kıvılcımlar
    ayna(_kar((30, 30))),  # 6 kar taneleri
])

KARLI_TELEFON_KULUBESI = C([
    _karli_yer(),  # 0 karlı kaldırım
    r(60,40,80,146,4),  # 1 kulübe
    p('M54,44 C54,20 146,20 146,44 Z'),  # 2 kubbe çatı
    p('M50,40 C60,26 140,26 150,40 C140,46 60,46 50,40 Z'),  # 3 çatıdaki kar
    r(70,58,60,12,2),  # 4 tabela
    ''.join(r(x, y, 24, 26, 1) for x in (72, 104) for y in (80, 112)),  # 5 cam bölmeler
    r(84,148,32,24,3) + c(100,160,4),  # 6 telefon kutusu
    ayna(_kar((24, 40), (30, 110))),  # 7 kar taneleri
])

KAYAKCI_TAVSAN = C([
    p('M0,120 L200,170 L200,196 L0,196 Z'),  # 0 karlı yokuş
    cizgi('M20,150 L180,190') + cizgi('M30,140 L190,180'),  # 1 kayaklar
    cizgi('M70,118 L58,154 M120,130 L124,168'),  # 2 batonlar
    p('M84,150 C76,124 84,100 104,100 C120,102 126,126 118,156 Z'),  # 3 montlu gövde
    cizgi('M90,116 L70,120 M116,120 L122,132'),  # 4 kollar
    c(102,80,20),  # 5 baş
    e(92,44,7,22,-10) + e(112,44,7,22,10),  # 6 uzun kulaklar
    r(88,72,30,10,5) + nokta(108,80,2.6) + e(120,86,3,2),  # 7 kayak gözlüğü, göz, burun
])

KARLI_KUS_EVI = C([
    _karli_yer(),  # 0 karlı yer
    r(94,110,12,78),  # 1 direk
    r(64,66,72,50,3),  # 2 kulübe
    cokgen([(56, 70), (100, 30), (144, 70)]),  # 3 çatı
    p('M60,64 L100,26 L140,64 C130,58 120,64 110,52 C104,60 96,60 90,52 C80,64 70,58 60,64 Z'),  # 4 çatıdaki kar
    c(100,88,10) + r(96,104,8,4,2),  # 5 delik, tünek
    ayna(e(50,100,10,8) + c(44,92,6) + p('M38,92 L32,94 L38,96 Z')),  # 6 iki serçe
    ayna(_kar((20, 30), (40, 150))),  # 7 kar taneleri
])

KIZAKLI_PANDA = C([
    p('M0,140 C60,130 120,150 200,138 L200,196 L0,196 Z'),  # 0 karlı tepe
    p('M40,156 L160,156 C176,156 182,140 176,134') + r(50,144,104,12,4),  # 1 kızak
    e(100,124,36,28),  # 2 gövde
    c(100,80,24),  # 3 baş
    c(80,60,8) + c(120,60,8),  # 4 kara kulaklar
    e(91,80,7,9,-20) + e(109,80,7,9,20) + nokta(91,80,2.6) + nokta(109,80,2.6) + e(100,92,4,3),  # 5 göz lekeleri, burun
    e(70,124,10,14,-30) + e(130,124,10,14,30),  # 6 kara kollar
    p('M82,100 C90,108 110,108 118,100 L120,108 C110,114 90,114 80,108 Z') + r(112,106,10,20,3),  # 7 atkı
])

KARLI_BISIKLET = C([
    _karli_yer(),  # 0 karlı yol
    _teker(50,150,30),  # 1 arka teker
    _teker(150,150,30),  # 2 ön teker
    cizgi('M50,150 L86,110 L130,110 L150,150 M86,110 L100,150 L130,110'),  # 3 kadro
    e(80,102,14,5) + cizgi('M80,104 L84,112'),  # 4 sele
    cizgi('M130,110 L126,86 L142,82'),  # 5 gidon
    r(124,62,30,20,3) + p('M120,62 C126,54 152,54 158,62 Z'),  # 6 sepet ve içindeki kar
    p('M36,120 C40,112 62,112 66,120 Z') + p('M136,120 C140,112 162,112 166,120 Z'),  # 7 çamurluklardaki kar
    _kar((30, 40), (90, 30), (170, 30)),  # 8 kar taneleri
])

KARDAN_LAMA = C([
    _karli_yer(),  # 0 karlı yer
    c(110,146,38),  # 1 gövde kar topu
    p('M84,122 C80,100 82,74 88,60 L110,60 C108,80 108,104 112,120 Z'),  # 2 uzun kar boyun
    e(96,50,20,16),  # 3 baş
    e(88,30,5,12,-10) + e(106,30,5,12,10),  # 4 dik kulaklar
    nokta(90,48,3) + nokta(104,48,3) + e(86,60,6,4) + cizgi('M82,66 Q86,70 90,66'),  # 5 yüz
    p('M82,96 C92,104 108,104 116,96 L118,106 C106,112 92,112 80,106 Z') + r(106,104,10,22,3),  # 6 renkli atkı
    cizgi('M144,140 L176,120 M76,150 L44,136'),  # 7 dal kollar
    _kar((30, 40), (170, 40)),  # 8 kar taneleri
])

# ================= Taşıtlar =================

MOPET = C([
    _zemin(),  # 0 yol
    _teker(46,160,24),  # 1 arka teker
    _teker(156,160,24),  # 2 ön teker
    p('M30,150 C30,124 60,116 92,120 L110,140 L140,140 L156,160 L70,160 C60,150 40,148 30,150 Z'),  # 3 gövde
    r(54,108,46,12,6),  # 4 sele
    cizgi('M140,140 L132,96 L150,90') + c(150,104,7),  # 5 gidon, far
    r(20,110,30,26,3),  # 6 arka sepet
], adimlar=[[3], [1, 2], [4], [5], [6], [0]])

DOLMUS = C([
    _zemin(),  # 0 yol
    r(14,70,172,96,14),  # 1 minibüs gövdesi
    ''.join(r(x, 84, 32, 28, 4) for x in (24, 62, 100)) + r(140,84,36,34,6),  # 2 pencereler, ön cam
    r(64,46,72,22,4),  # 3 tavandaki tabela
    cizgi('M14,128 L186,128'),  # 4 yan şerit
    _teker(50,166,18) + _teker(150,166,18),  # 5 tekerler
    c(180,140,6) + r(100,118,20,42,2),  # 6 far, kapı
])

TUR_OTOBUSU = C([
    _zemin(),  # 0 yol
    r(14,96,176,70,10),  # 1 alt kat
    r(14,60,176,36,4),  # 2 üstü açık üst kat
    ''.join(c(x, 54, 9) for x in (40, 74, 108, 142)),  # 3 yolcuların başları
    ''.join(r(x, 108, 28, 24, 4) for x in (24, 60, 96)) + r(140,104,40,34,6),  # 4 pencereler
    cizgi('M14,78 L190,78') + ''.join(cizgi(f'M{x},60 L{x},96') for x in (56, 92, 128, 164)),  # 5 korkuluk
    _teker(50,166,18) + _teker(154,166,18),  # 6 tekerler
    c(184,148,6),  # 7 far
])

YUK_MAVNASI = C([
    deniz(160, 6),  # 0 nehir
    p('M10,128 L190,128 L178,164 L22,164 Z'),  # 1 uzun yassı tekne
    r(30,96,40,32,2) + r(76,96,40,32,2),  # 2 yük kasaları
    r(130,70,46,58,3),  # 3 kaptan köşkü
    r(138,80,30,18,2),  # 4 pencere
    r(160,46,10,24) + c(165,34,6) + c(174,20,5),  # 5 baca ve duman
    c(30,140,5) + c(50,140,5),  # 6 can simidi yuvaları
])

TEKERLEKLI_SANDALYE = C([
    _zemin(),  # 0 yol
    c(80,150,38) + c(80,150,30) + c(80,150,5),  # 1 büyük teker ve tutamak çemberi
    cizgi('M54,112 L120,112 L136,170 M120,112 L120,60 L134,56'),  # 2 çerçeve, arkalık
    r(50,104,72,12,4),  # 3 oturak
    r(110,60,12,54,4),  # 4 sırt yastığı
    c(140,176,10),  # 5 ön küçük teker
    cizgi('M54,112 L50,150 L36,164') + r(26,164,22,6,3),  # 6 ayaklık
])

KAMP_ROMORKU = C([
    _zemin(),  # 0 yol
    p('M30,150 L30,100 C30,60 60,50 100,50 C150,50 170,70 170,110 L170,150 Z'),  # 1 damla biçimli römork
    r(46,82,36,24,8),  # 2 pencere
    r(110,84,30,56,4) + c(134,112,3),  # 3 kapı
    cizgi('M30,126 L170,126'),  # 4 yan şerit
    _teker(80,160,18),  # 5 teker
    cizgi('M170,146 L196,154') + c(196,154,4),  # 6 çeki demiri
])

KAHVE_KAMYONETI = C([
    _zemin(),  # 0 yol
    r(10,70,130,96,10),  # 1 kasa
    r(140,96,52,70,10),  # 2 kabin
    r(150,104,34,28,4),  # 3 ön cam
    r(24,86,84,40,4) + cizgi('M20,86 L112,86 L104,74 L28,74 Z'),  # 4 satış penceresi ve tente
    r(40,46,52,26,12) + p('M58,52 C58,64 74,64 74,52 Z') + cizgi('M76,56 C84,56 84,64 76,64'),  # 5 tavandaki fincan tabelası
    _teker(44,166,18) + _teker(160,166,18),  # 6 tekerler
    r(24,134,84,10,3),  # 7 tezgâh
])

BISIKLET_ROMORKU = C([
    _zemin(),  # 0 yol
    _teker(150,156,26) + _teker(104,156,26),  # 1 bisiklet tekerleri
    cizgi('M104,156 L124,120 L150,156 M124,120 L142,120 L150,100 M118,112 L132,112'),  # 2 bisiklet kadrosu
    p('M20,170 L20,110 C20,96 70,90 74,110 L74,170 Z'),  # 3 çocuk römorku
    cizgi('M24,112 L70,112') + c(46,124,12),  # 4 tente ve içindeki çocuk
    _teker(46,174,14),  # 5 römork tekeri
    cizgi('M74,150 L104,156') + cizgi('M70,96 L66,60') + p('M66,60 L90,68 L66,76 Z'),  # 6 bağlantı ve bayrak
])

ELEKTRIKLI_KAYKAY = C([
    _zemin(),  # 0 yol
    p('M20,150 C20,140 30,138 40,138 L160,138 C170,138 180,140 180,150 C176,154 24,154 20,150 Z'),  # 1 tahta
    _teker(52,166,12) + _teker(148,166,12),  # 2 tekerler
    r(72,152,56,10,3),  # 3 pil kutusu
    cizgi('M100,138 L100,70'),  # 4 —
    r(70,40,60,32,8),  # 5 kumanda
    p('M84,48 L92,48 L86,58 L96,58 L84,70 L88,60 L80,60 Z'),  # 6 şimşek işareti
])

KUM_YELKENLISI = C([
    p('M0,170 C60,162 140,174 200,166 L200,196 L0,196 Z'),  # 0 kum
    cizgi('M30,160 L170,160 M90,160 L90,172'),  # 1 üçgen şasi
    _teker(30,168,10) + _teker(170,168,10) + _teker(90,176,8),  # 2 üç teker
    cizgi('M110,160 L110,20'),  # 3 direk
    p('M112,24 L112,150 L180,150 Z'),  # 4 büyük yelken
    p('M108,40 L108,140 L60,140 Z'),  # 5 küçük yelken
    c(150,40,12) + cizgi('M150,20 l0,-6 M170,40 l6,0 M130,40 l-6,0'),  # 6 güneş
])

# ================= Meyve ve sebze =================

JAKA_MEYVESI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M50,40 C80,20 140,30 150,80 C160,130 140,180 90,180 C40,180 30,120 40,80 C42,60 44,50 50,40 Z'),  # 1 iri meyve
    ''.join(cizgi(f'M{x},{y} l6,-6 l6,6') for x, y in
            [(60,70),(80,60),(100,64),(120,70),(64,100),(86,96),(108,96),(128,102),(70,130),(92,128),(114,132),(80,156),(104,156)]),  # 2 dikenli kabuk
    cizgi('M90,34 C88,22 96,14 104,12'),  # 3 sap
    p('M150,170 C150,140 186,140 186,170 Z'),  # 4 kesilmiş dilim
    ''.join(e(x, 160, 5, 8) for x in (158, 168, 178)),  # 5 sarı tanecikler
])

LONGAN = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    cizgi('M100,10 C100,30 90,40 80,60 M100,30 C110,44 120,54 130,70 M96,40 C80,70 60,90 56,110'),  # 1 dallı sap
    p('M100,10 C80,4 66,10 60,24 C78,24 90,18 100,10 Z'),  # 2 yaprak
    ''.join(c(x, y, 16) for x, y in [(80,76),(130,86),(56,124),(98,108),(140,124),(84,150),(120,156)]),  # 3 salkım
    c(170,168,16) + c(170,168,9) + nokta(170,168,4),  # 4 soyulmuş longan
])

NEKTARIN = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    c(80,120,50),  # 1 bütün nektarin
    cizgi('M80,70 C70,100 70,140 80,170'),  # 2 oluk
    p('M82,72 C86,56 100,48 116,50 C110,62 98,70 82,72 Z'),  # 3 yaprak
    p('M140,180 C130,150 150,130 172,134 C192,140 196,170 182,182 Z'),  # 4 yarım nektarin
    e(166,158,10,13),  # 5 çekirdek
])

KAKAO_MEYVESI = C([
    r(94,4,12,40,3),  # 0 ağaç dalı
    p('M100,40 C140,50 150,110 140,150 C134,176 112,190 100,190 C88,190 66,176 60,150 C50,110 60,50 100,40 Z'),  # 1 kakao kabuğu
    ''.join(cizgi(f'M{x1},56 C{x2},110 {x2},150 {x3},184') for x1, x2, x3 in [(80,72,88),(100,100,100),(120,128,112)]),  # 2 oluklar
    ayna(p('M94,30 C70,20 50,30 40,50 C60,52 80,44 94,30 Z')),  # 3 iki yaprak
    ayna(e(40,170,10,14)),  # 4 iki kakao çekirdeği
], adimlar=[[1], [2], [0], [3], [4]])

CIN_LAHANASI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M70,184 C60,150 64,110 80,90 L120,90 C136,110 140,150 130,184 Z'),  # 1 beyaz saplar
    p('M80,96 C40,80 30,30 70,10 C90,20 98,60 90,96 Z'),  # 2 sol yaprak
    p('M120,96 C160,80 170,30 130,10 C110,20 102,60 110,96 Z'),  # 3 sağ yaprak
    p('M92,96 C80,60 90,20 100,6 C110,20 120,60 108,96 Z'),  # 4 orta yaprak
    cizgi('M100,180 L100,20 M84,170 L76,40 M116,170 L124,40'),  # 5 damarlar
])

SEMIZOTU = C([
    r(40,150,120,40,6),  # 0 saksı
    r(34,142,132,14,4),  # 1 saksı ağzı
    cizgi('M100,142 C80,120 60,110 40,100 M100,142 C120,120 140,110 160,100 M100,142 C100,110 100,90 100,70'),  # 2 kırmızımsı saplar
    ''.join(e(x, y, 8, 5, a) for x, y, a in [(50,100,20),(62,110,30),(150,100,-20),(138,110,-30),(100,74,90),(100,92,90)]),  # 3 etli yapraklar
    ''.join(e(x, y, 7, 4, a) for x, y, a in [(76,120,40),(124,120,-40),(88,100,60),(112,100,-60)]),  # 4 küçük yapraklar
    cicek5(100,62,0.35) + cicek5(40,92,0.3),  # 5 minik sarı çiçekler
])

KEKIK = C([
    r(50,150,100,40,6) + r(44,142,112,12,4),  # 0 saksı
    cizgi('M100,142 C90,110 70,90 60,60 M100,142 C110,110 130,90 140,60 M100,142 L100,40'),  # 1 odunsu saplar
    ''.join(e(x, y, 5, 3, a) for x, y, a in
            [(66,80,30),(56,66,-20),(80,104,40),(134,80,-30),(144,66,20),(120,104,-40),(94,60,0),(106,80,0),(94,100,0)]),  # 2 minik yapraklar
    c(60,52,6) + c(140,52,6) + c(100,34,7),  # 3 mor çiçek başları
    p('M156,120 C172,112 188,120 186,134 C176,130 166,128 156,120 Z'),  # 4 kopmuş dal yaprağı
])

MERCIMEK = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M30,110 L170,110 C166,150 140,176 100,176 C60,176 34,150 30,110 Z'),  # 1 kase
    e(100,110,70,12),  # 2 kase ağzı
    ''.join(e(x, y, 6, 4) for x, y in [(60,108),(76,104),(92,110),(110,104),(126,108),(142,106),(84,114),(118,114)]),  # 3 mercimek taneleri
    r(140,20,40,70,6) + r(146,12,28,10,3),  # 4 kavanoz
    ''.join(e(x, y, 4, 3) for x, y in [(152,50),(164,56),(156,66),(170,70),(150,78),(166,40)]),  # 5 kavanozdaki taneler
    rr(20,40,60,10,5,30),  # 6 kepçe
])

MEYVELI_YOGURT = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M50,70 L150,70 L138,180 L62,180 Z'),  # 1 bardak
    cizgi('M54,100 L146,100 M58,140 L142,140'),  # 2 katlar
    ayna(c(76,120,8) + c(84,160,7)),  # 3 içteki meyveler
    p('M50,70 C50,50 80,44 100,44 C120,44 150,50 150,70 Z'),  # 4 yoğurt tepesi
    c(100,34,12) + cizgi('M100,22 L100,14'),  # 5 kiraz
    ayna(e(78,50,8,5,-20)),  # 6 çilek dilimleri
])

KARALAHANA = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    r(92,140,16,46,4),  # 1 kalın sap
    p('M100,150 C60,150 30,120 40,80 C50,60 70,70 76,90 C70,50 90,30 100,20 C110,30 130,50 124,90 C130,70 150,60 160,80 C170,120 140,150 100,150 Z'),  # 2 kıvırcık yapraklar
    cizgi('M100,146 L100,30 M100,120 L60,90 M100,120 L140,90 M100,90 L76,60 M100,90 L124,60'),  # 3 damarlar
    ''.join(cizgi(f'M{x},{y} q4,-6 8,0 q4,-6 8,0') for x, y in [(40,84),(150,84),(72,44),(112,44)]),  # 4 kıvırcık kenar
    p('M150,184 C150,160 186,160 186,184 Z') + cizgi('M168,184 L168,164'),  # 5 kesilmiş yaprak
])

# ================= Dinozorlar =================

MUCIT_DINOZOR = C([
    _zemin(),  # 0 atölye zemini
    r(124,110,72,10,3) + r(132,120,8,70) + r(180,120,8,70),  # 1 tezgâh
    *_d(-6,70,0.66),  # 2–7 dinozor
    p('M150,110 L150,74 L168,74 L168,110 Z') + c(159,64,10) + cizgi('M152,82 l-10,-6 M166,82 l10,-6'),  # 8 küçük robot icat
    c(40,40,14) + r(34,54,12,8,2) + cizgi('M40,18 l0,-8 M22,30 l-6,-6 M58,30 l6,-6'),  # 9 parlayan fikir ampulü
])

YELKENCI_DINOZOR = C([
    deniz(176, 5),  # 0 deniz
    p('M20,150 L180,150 L160,178 L40,178 Z'),  # 1 tekne
    cizgi('M150,150 L150,20'),  # 2 direk
    p('M152,26 L152,140 L196,140 Z'),  # 3 yelken
    *[s for s in _d(-6,44,0.62)],  # 4–9 dinozor
    p('M70,72 C72,60 96,58 98,72 Z') + r(66,70,36,5,2),  # 10 denizci şapkası
])

JUDOCU_DINOZOR = C([
    r(0,184,200,12),  # 0 minder
    *_d(-6,64,0.66),  # 1–6 dinozor
    e(53,150,27,23) + cizgi('M40,132 L53,150 L66,132'),  # 7 judo giysisi
    r(26,152,54,7,3) + cizgi('M60,159 L56,176 M66,159 L72,176'),  # 8 kuşak
    r(150,20,40,40,4) + c(170,40,10),  # 9 duvardaki daire bayrak
])

FRIZBICI_DINOZOR = C([
    cizgi('M0,188 L200,188') + ''.join(cizgi(f'M{x},188 l3,-8 l3,8') for x in range(10, 200, 30)),  # 0 çimen
    *_d(-6,66,0.66),  # 1–6 dinozor
    e(150,70,26,8,-12) + e(150,68,16,4,-12),  # 7 uçan frizbi
    cizgi('M110,90 C120,80 124,76 130,74') + cizgi('M100,60 l8,4 M104,48 l8,6'),  # 8 hareket çizgileri
    c(36,30,12),  # 9 güneş
])

IP_ATLAYAN_DINOZOR = C([
    _zemin(),  # 0 avlu
    cizgi('M10,180 C10,40 170,10 180,180'),  # 1 dönen ip
    *_d(4,52,0.62),  # 2–7 dinozor
    r(4,172,12,18,5) + r(174,172,12,18,5),  # 8 ip sapları
    cizgi('M70,186 l-10,6 M110,186 l10,6'),  # 9 zıplama çizgileri
])

KUM_KALESI_YAPAN_DINOZOR = C([
    p('M0,160 C60,150 140,166 200,156 L200,196 L0,196 Z'),  # 0 kumsal
    *_d(-10,58,0.62),  # 1–6 dinozor
    r(120,124,60,40,2) + ''.join(r(x, 112, 12, 12) for x in (120, 144, 168)) + r(140,94,20,30) + p('M150,74 L150,94 M150,74 L162,80 L150,86'),  # 7 kum kalesi ve bayrak
    p('M90,160 L112,160 L108,180 L94,180 Z') + cizgi('M92,160 C96,148 106,148 110,160'),  # 8 kova
    rr(66,164,8,26,3,-30),  # 9 kürek
], adimlar=[[5], [6], [4], [3], [1, 2], [7, 8, 9, 0]])

BALONCUK_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 çimen
    *_d(-10,66,0.66),  # 1–6 dinozor
    cizgi('M80,124 L110,92') + c(116,86,9),  # 7 baloncuk çubuğu
    c(140,60,18) + c(170,36,12) + c(176,90,14) + c(150,110,8),  # 8 büyük baloncuklar
    c(130,26,6) + c(190,64,5) + c(112,50,5),  # 9 küçük baloncuklar
])

CEMBERCI_DINOZOR = C([
    _zemin(),  # 0 sahne
    *_d(4,64,0.62),  # 1–6 dinozor
    cizgi('M14,148 a46,10 0 1 0 92,0 a46,10 0 1 0 -92,0'),  # 7 bel çemberi
    cizgi('M6,140 a54,13 0 1 0 108,0 a54,13 0 1 0 -108,0'),  # 8 ikinci çember
    cizgi('M10,140 l-6,-6 M10,156 l-8,4 M130,140 l6,-6 M130,156 l8,4'),  # 9 dönme çizgileri
])

YAPBOZ_YAPAN_DINOZOR = C([
    _zemin(),  # 0 zemin
    r(96,150,100,12,3) + r(104,162,8,28) + r(180,162,8,28),  # 1 masa
    *_d(-2,88,0.56),  # 2–7 dinozor
    r(110,120,78,30,2) + cizgi('M136,120 L136,150 M162,120 L162,150 M110,135 L188,135'),  # 8 yapboz
    p('M140,92 L156,92 C156,86 164,86 164,92 L172,92 L172,108 L140,108 Z'),  # 9 elindeki parça
])

HEDIYE_PAKETLEYEN_DINOZOR = C([
    _zemin(),  # 0 zemin
    *_d(-2,82,0.58),  # 1–6 dinozor
    r(108,128,70,60,3) + cizgi('M143,128 L143,188 M108,158 L178,158'),  # 7 büyük paket ve kurdele
    p('M143,128 C126,108 120,122 143,128 C166,108 172,122 143,128 Z'),  # 8 fiyonk
    r(150,40,40,30,2) + cizgi('M170,40 L170,70') + r(160,20,20,20,2),  # 9 üst üste kutular
])

# ================= Çiçekler =================

KARTOPU_CICEGI = C([
    cizgi('M0,188 L200,188'),  # 0 bahçe
    r(94,120,12,68,3),  # 1 gövde
    ayna(p('M94,150 C70,140 50,150 40,164 C60,168 80,164 94,156 Z')),  # 2 alt yapraklar
    c(100,76,54),  # 3 top çalı
    ''.join(cicek5(100 + x, 76 + y, 0.4) for x, y in [(0,0),(-30,-20),(30,-20),(-30,22),(30,22),(0,-40),(0,40),(-44,0),(44,0)]),  # 4 küçük beyaz çiçekler
    ayna(e(52,120,14,8,30)),  # 5 yan yapraklar
])

GELIN_TACI = C([
    cizgi('M0,188 L200,188'),  # 0 bahçe
    cizgi('M100,188 C80,150 50,110 20,80 M100,188 C120,150 150,110 180,80 M100,188 C96,140 90,90 80,40 M100,188 C110,140 120,90 130,46'),  # 1 eğik dallar
    ''.join(c(x, y, 9) for x, y in [(24,86),(36,100),(52,118),(176,86),(164,100),(148,118),(82,46),(86,66),(92,90),(128,52),(124,74),(116,98)]),  # 2 beyaz çiçek kümeleri
    ''.join(e(x, y, 7, 4, a) for x, y, a in [(46,130,30),(156,130,-30),(98,120,90),(112,130,-60)]),  # 3 yapraklar
    p('M170,30 C180,20 194,24 190,36 C184,40 176,38 170,30 Z') + cizgi('M180,34 l6,8'),  # 4 kelebek
])

CICEKLI_KAYKAY = C([
    _zemin(),  # 0 park yolu
    p('M16,140 C16,128 30,126 40,128 L160,128 C170,126 184,128 184,140 C180,146 20,146 16,140 Z'),  # 1 tahta
    _teker(50,156,11) + _teker(150,156,11),  # 2 tekerler
    ''.join(cicek5(x, 136, 0.45) for x in (60, 100, 140)),  # 3 tahtadaki çiçek desenleri
    cizgi('M40,128 C34,90 40,60 50,40') + cicek5(50,36,0.9),  # 4 tahtadan çıkan çiçek
    e(150,96,16,8,-30) + cizgi('M140,104 L136,128'),  # 5 yaprak ve sap
])

CICEKLI_CAY_FINCANI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    e(100,176,74,10),  # 1 fincan tabağı
    p('M40,100 L160,100 C156,150 136,172 100,172 C64,172 44,150 40,100 Z'),  # 2 fincan
    cizgi('M160,110 C190,110 190,150 150,150'),  # 3 kulp
    e(100,100,60,8),  # 4 çay yüzeyi
    cicek5(76,136,0.6) + cicek5(120,136,0.6),  # 5 fincandaki çiçek desenleri
    cizgi('M80,86 C74,70 86,62 80,46 M110,86 C104,70 116,62 110,46'),  # 6 buhar
    cicek5(160,40,0.7),  # 7 tepedeki çiçek
])

CICEKLI_BULUT = C([
    p('M30,110 C20,80 50,60 70,70 C76,40 120,30 136,60 C160,50 186,70 176,100 C190,120 170,136 150,128 C120,140 60,140 40,128 C24,130 18,118 30,110 Z'),  # 0 bulut
    ''.join(cicek5(x, y, 0.55) for x, y in [(60,96),(100,76),(140,96),(100,112)]),  # 1 buluttaki çiçekler
    ''.join(cizgi(f'M{x},146 C{x - 6},160 {x + 6},170 {x},186') for x in (60, 100, 140)),  # 2 yağmur saplar
    ''.join(cicek5(x, 186, 0.5) for x in (60, 100, 140)),  # 3 yere düşen çiçekler
    nokta(80,104,3) + nokta(120,104,3) + cizgi('M92,116 Q100,122 108,116'),  # 4 gülen yüz
])

CICEKLI_KIRPI = C([
    cizgi('M0,186 L200,186'),  # 0 çimen
    p('M40,170 C30,120 70,80 120,84 C160,88 180,130 170,170 Z'),  # 1 dikenli sırt
    ''.join(cicek5(x, y, 0.45) for x, y in [(80,110),(110,96),(140,108),(100,130),(140,140),(70,144)]),  # 2 dikenlere takılmış çiçekler
    p('M40,170 C30,150 30,130 50,124 C60,140 70,160 70,172 Z'),  # 3 yüz
    nokta(46,142,3) + c(30,152,5),  # 4 göz, burun
    e(80,176,10,5) + e(150,176,10,5),  # 5 ayaklar
], adimlar=[[1], [3], [4], [5], [2], [0]])

CICEKLI_GOZLUK = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    ayna(c(64,100,34)),  # 1 iki yuvarlak cam
    p('M90,94 C96,86 104,86 110,94'),  # 2 köprü
    ayna(cizgi('M30,96 L10,86 L14,130')),  # 3 saplar
    ayna(cicek5(30,62,0.6) + cicek5(56,58,0.5)),  # 4 çerçevedeki çiçekler
    ayna(e(64,100,14,8,-30)),  # 5 cam parıltısı
])

CICEKLI_BALON = C([
    cizgi('M100,144 C92,160 108,172 100,196'),  # 0 balon ipi
    p('M100,20 C150,20 166,70 150,110 C138,136 112,144 100,144 C88,144 62,136 50,110 C34,70 50,20 100,20 Z'),  # 1 balon
    p('M92,144 L108,144 L104,152 L96,152 Z'),  # 2 düğüm
    ayna(cicek5(76,70,0.7)) + cicek5(100,104,0.7),  # 3 baloncuk çiçek desenleri
    ayna(e(70,44,8,14,30)),  # 4 parıltı
    ayna(cicek5(30,180,0.5)),  # 5 yerdeki çiçekler
])

CICEKLI_OTOBUS = C([
    _zemin(),  # 0 yol
    r(10,70,180,96,14),  # 1 otobüs
    ''.join(r(x, 84, 30, 28, 4) for x in (22, 58, 94, 130)),  # 2 pencereler
    r(170,84,16,50,4),  # 3 ön cam
    ''.join(cicek5(x, 140, 0.55) for x in (36, 76, 116, 150)),  # 4 yandaki çiçekler
    p('M20,70 C30,50 60,56 70,70 C80,52 110,52 120,70 C130,52 160,52 170,70 Z'),  # 5 tavandaki çiçek saksıları
    _teker(48,166,18) + _teker(152,166,18),  # 6 tekerler
])

CICEKLI_DONDURMA = C([
    p('M66,96 L134,96 L100,190 Z'),  # 0 külah
    cizgi('M76,110 L116,160 M124,110 L84,160 M88,96 L126,140 M112,96 L74,140'),  # 1 külah deseni
    ayna(c(80,86,24)),  # 2 iki top dondurma
    c(100,56,26),  # 3 üst top
    cicek5(100,28,0.7),  # 4 tepede çiçek
    ayna(cicek5(74,78,0.4)) + cicek5(100,58,0.4),  # 5 toplardaki minik çiçekler
])


YENI = {
    'emu': EMU, 'antilop': ANTILOP, 'balina-kopekbaligi': BALINA_KOPEKBALIGI, 'sempanze': SEMPANZE,
    'kanada-geyigi': KANADA_GEYIGI, 'gekko': GEKKO, 'gergedan-bocegi': GERGEDAN_BOCEGI,
    'ara-papagani': ARA_PAPAGANI, 'dingo': DINGO, 'fok-yavrusu': FOK_YAVRUSU,
    'kardan-panda': KARDAN_PANDA, 'kardan-flamingo': KARDAN_FLAMINGO, 'patenci-kedi': PATENCI_KEDI,
    'karda-kamp-atesi': KARDA_KAMP_ATESI, 'karli-telefon-kulubesi': KARLI_TELEFON_KULUBESI,
    'kayakci-tavsan': KAYAKCI_TAVSAN, 'karli-kus-evi': KARLI_KUS_EVI, 'kizakli-panda': KIZAKLI_PANDA,
    'karli-bisiklet': KARLI_BISIKLET, 'kardan-lama': KARDAN_LAMA,
    'mopet': MOPET, 'dolmus': DOLMUS, 'tur-otobusu': TUR_OTOBUSU, 'yuk-mavnasi': YUK_MAVNASI,
    'tekerlekli-sandalye': TEKERLEKLI_SANDALYE, 'kamp-romorku': KAMP_ROMORKU, 'kahve-kamyoneti': KAHVE_KAMYONETI,
    'bisiklet-romorku': BISIKLET_ROMORKU, 'elektrikli-kaykay': ELEKTRIKLI_KAYKAY, 'kum-yelkenlisi': KUM_YELKENLISI,
    'jaka-meyvesi': JAKA_MEYVESI, 'longan': LONGAN, 'nektarin': NEKTARIN, 'kakao-meyvesi': KAKAO_MEYVESI,
    'cin-lahanasi': CIN_LAHANASI, 'semizotu': SEMIZOTU, 'kekik': KEKIK, 'mercimek': MERCIMEK,
    'meyveli-yogurt': MEYVELI_YOGURT, 'karalahana': KARALAHANA,
    'mucit-dinozor': MUCIT_DINOZOR, 'yelkenci-dinozor': YELKENCI_DINOZOR, 'judocu-dinozor': JUDOCU_DINOZOR,
    'frizbici-dinozor': FRIZBICI_DINOZOR, 'ip-atlayan-dinozor': IP_ATLAYAN_DINOZOR,
    'kum-kalesi-yapan-dinozor': KUM_KALESI_YAPAN_DINOZOR, 'baloncuk-yapan-dinozor': BALONCUK_YAPAN_DINOZOR,
    'cemberci-dinozor': CEMBERCI_DINOZOR, 'yapboz-yapan-dinozor': YAPBOZ_YAPAN_DINOZOR,
    'hediye-paketleyen-dinozor': HEDIYE_PAKETLEYEN_DINOZOR,
    'kartopu-cicegi': KARTOPU_CICEGI, 'gelin-taci': GELIN_TACI, 'cicekli-kaykay': CICEKLI_KAYKAY,
    'cicekli-cay-fincani': CICEKLI_CAY_FINCANI, 'cicekli-bulut': CICEKLI_BULUT, 'cicekli-kirpi': CICEKLI_KIRPI,
    'cicekli-gozluk': CICEKLI_GOZLUK, 'cicekli-balon': CICEKLI_BALON, 'cicekli-otobus': CICEKLI_OTOBUS,
    'cicekli-dondurma': CICEKLI_DONDURMA,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
