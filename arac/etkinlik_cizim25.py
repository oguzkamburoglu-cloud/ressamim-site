"""Parti 25 (28 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (markhor, kakapo, kardan-inek, karli-kameriye, kardan-tavus,
cherimoya, baobab-meyvesi, kalanso, muskari, cicekli-geyik) x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import deniz, cicek5, g
from etkinlik_cizim9 import _d
from etkinlik_cizim5 import ters
from etkinlik_cizim20 import _kar, _teker, _karli_yer


def _dal(y=150, x0=0, x1=200, k=10):
    return r(x0, y, x1 - x0, k, k / 2)


def _dalga(y):
    return cizgi(f'M0,{y} q12,-6 25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0')


# ================= Hayvanlar =================

AY_AY = C([
    _dal(150) + cizgi('M150,150 l20,-30 M60,160 l-14,26'),  # 0 dal
    p('M40,140 C10,130 6,90 22,64 C30,90 36,110 54,124 Z') + cizgi('M20,80 l8,4 M18,98 l9,2 M24,114 l9,0'),  # 1 kabarık kuyruk
    r(70, 136, 10, 18, 4) + r(116, 136, 10, 18, 4),  # 2 bacaklar
    e(98, 122, 40, 24),  # 3 gövde
    p('M138,92 C150,70 180,60 192,66 C184,84 166,96 150,100 Z') + p('M120,90 C112,62 124,40 140,40 C142,62 138,80 132,94 Z'),  # 4 kocaman kulaklar
    c(140, 104, 22),  # 5 baş
    c(132, 100, 8) + c(152, 100, 8) + nokta(132, 100, 4) + nokta(152, 100, 4) + c(144, 116, 3),  # 6 iri gözler, burun
    cizgi('M120,130 C126,146 128,150 140,152 M140,152 l14,0'),  # 7 uzun ince parmak
], adimlar=[[5], [4], [6], [3], [1, 2, 7], [0]])

SAKI_MAYMUNU = C([
    _dal(142) + cizgi('M40,142 l-20,-30 M150,152 l10,30'),  # 0 dal
    p('M110,150 C120,170 116,190 104,198 L96,196 C106,186 108,170 100,154 Z'),  # 1 sarkan uzun kuyruk
    e(100, 118, 34, 30),  # 2 tüylü gövde
    ayna(e(78, 140, 10, 8)),  # 3 eller dalda
    c(100, 74, 30) + cizgi('M74,60 l-8,-6 M80,50 l-4,-8 M100,44 l0,-8 M120,50 l4,-8 M126,60 l8,-6'),  # 4 kabarık baş tüyleri
    e(100, 80, 18, 20),  # 5 açık renk yüz
    ayna(nokta(93, 76, 3)) + e(100, 88, 4, 3) + cizgi('M94,94 Q100,98 106,94'),  # 6 gözler, burun, ağız
], adimlar=[[4], [5], [6], [2], [1, 3], [0]])

KUSKUS = C([
    _dal(132, 0, 200, 12) + cizgi('M160,132 l20,-26 M40,144 l-12,30'),  # 0 dal
    cizgi('M64,140 C40,150 30,170 46,180 C58,188 70,176 60,166') + cizgi('M60,140 C44,140 40,130 50,124'),  # 1 dala dolanan kuyruk
    r(80, 126, 12, 16, 5) + r(118, 126, 12, 16, 5),  # 2 bacaklar
    e(104, 112, 40, 24),  # 3 tombul gövde
    c(146, 84, 24),  # 4 yuvarlak baş
    ayna(c(126, 64, 5)) if False else c(130, 64, 5) + c(160, 64, 5),  # 5 küçük kulaklar
    c(138, 82, 6) + c(156, 82, 6) + nokta(138, 82, 3) + nokta(156, 82, 3) + e(148, 96, 5, 3),  # 6 iri gözler, burun
])

MARKHOR = C([
    cizgi('M0,188 L200,188') + p('M0,188 L20,160 L40,188 Z') + p('M160,188 L180,160 L200,188 Z'),  # 0 dağ zemini
    ayna(r(78, 150, 12, 36, 4)),  # 1 bacaklar
    e(100, 140, 44, 26),  # 2 gövde
    ayna(cizgi('M88,58 C72,50 84,40 72,32 C60,24 74,14 62,6')),  # 3 burgu boynuzlar
    ayna(e(70, 70, 12, 5, -20)),  # 4 kulaklar
    p('M78,66 C78,52 122,52 122,66 L116,100 C112,112 88,112 84,100 Z'),  # 5 uzun baş
    p('M86,106 C88,130 112,130 114,106 C108,114 92,114 86,106 Z'),  # 6 uzun sakal
    ayna(nokta(90, 74, 4)) + ayna(e(94, 100, 2, 3)),  # 7 gözler, burun
])

HOATZIN = C([
    deniz(176) + cizgi('M20,150 L190,140'),  # 0 su, dal
    p('M60,120 C30,130 12,150 6,160 L24,160 C36,148 52,138 70,132 Z'),  # 1 uzun kuyruk
    e(92, 112, 34, 26, -10),  # 2 gövde
    p('M80,104 C92,96 112,100 116,116 C104,112 92,112 80,110 Z'),  # 3 kanat
    r(92, 134, 4, 10) + r(102, 132, 4, 10),  # 4 bacaklar
    c(126, 74, 16),  # 5 küçük baş
    cizgi('M120,58 l-8,-20 M124,58 l-2,-22 M128,58 l4,-22 M132,60 l10,-18 M136,64 l14,-12'),  # 6 dikenli tepelik
    c(130, 72, 5) + nokta(130, 72, 2) + p('M140,76 L152,80 L140,84 Z'),  # 7 göz, gaga
])

KAKAPO = C([
    p('M0,186 C40,178 160,178 200,186 L200,196 L0,196 Z') + ayna(cizgi('M30,182 l4,-12 l4,12'))
    + ayna(p('M24,182 C12,150 16,118 30,100 C34,128 36,156 40,182 Z') + cizgi('M30,108 L32,178 M22,140 l9,6 M24,124 l7,6 M22,158 l10,6')),  # 0 orman tabanı, eğrelti
    ayna(p('M84,170 L78,186 M86,170 L86,186 M88,170 L94,186')),  # 1 ayaklar
    p('M50,120 C50,70 150,70 150,120 C150,160 130,176 100,176 C70,176 50,160 50,120 Z'),  # 2 tombul gövde
    ayna(p('M56,120 C44,140 50,164 66,168 C64,148 64,132 70,120 Z')),  # 3 kanatlar
    p('M62,76 C62,40 138,40 138,76 C138,98 120,106 100,106 C80,106 62,98 62,76 Z'),  # 4 baykuş gibi yüz diski
    ayna(c(86, 72, 8) + nokta(86, 72, 4)) + p('M94,82 C94,96 106,96 106,82 L100,78 Z'),  # 5 gözler, gaga
    ayna(cizgi('M70,90 l-10,4 M72,96 l-10,6 M66,82 l-10,0')),  # 6 bıyık tüyler
    ayna(cizgi('M76,130 q6,6 12,0 M84,150 q6,6 12,0')),  # 7 tüy desenleri
])

MANDARIN_ORDEGI = C([
    deniz(170),  # 0 su
    p('M40,150 C40,124 70,118 110,120 C140,122 162,134 160,150 C150,168 50,168 40,150 Z'),  # 1 gövde
    p('M104,124 C112,104 132,98 138,110 C134,120 126,126 112,130 Z'),  # 2 dik yelken tüyleri
    p('M120,100 C110,80 112,60 130,56 C150,54 158,74 150,92 C146,104 136,108 128,108 Z'),  # 3 baş ve boyun
    p('M128,70 C140,60 156,66 162,80 C150,78 140,78 130,78 Z'),  # 4 tepe tüyü
    p('M150,76 L170,80 L150,86 Z') + c(140, 74, 4) + nokta(140, 74, 2),  # 5 gaga, göz
    cizgi('M60,140 C80,130 100,132 118,140 M64,150 C84,142 104,144 120,152'),  # 6 kanat çizgileri
])

YER_DOMUZU = C([
    cizgi('M0,186 L200,186') + p('M156,186 C160,150 172,140 180,140 C188,140 196,160 198,186 Z'),  # 0 zemin, karınca tepesi
    r(54, 150, 14, 36, 5) + r(110, 150, 14, 36, 5),  # 1 bacaklar
    p('M20,150 C6,150 4,160 14,166 L40,150 Z'),  # 2 kuyruk
    p('M30,150 C30,110 60,96 92,100 C120,104 130,120 130,150 C110,162 50,162 30,150 Z'),  # 3 kamburlu gövde
    p('M120,110 C134,104 150,112 172,134 L176,144 L168,148 C150,136 136,130 122,130 Z'),  # 4 uzun burun
    p('M120,108 C114,86 118,70 126,66 C132,80 132,96 128,110 Z'),  # 5 uzun kulak
    nokta(136, 116, 3) + e(172, 144, 3, 2),  # 6 göz, burun deliği
    ''.join(c(x, y, 2) for x, y in ((178, 160), (186, 170), (170, 172))),  # 7 karınca delikleri
])

AGAC_KANGURUSU = C([
    _dal(110, 0, 200, 12) + cizgi('M40,110 l-20,-30 M170,122 l16,30'),  # 0 dal
    p('M88,128 C84,150 86,178 92,196 L100,196 C96,178 96,150 100,130 Z'),  # 1 sarkan uzun kuyruk
    e(100, 104, 30, 26),  # 2 gövde
    ayna(e(80, 116, 10, 7)) + e(124, 120, 12, 7),  # 3 patiler dalda
    c(100, 66, 22),  # 4 baş
    ayna(c(82, 46, 8)),  # 5 yuvarlak kulaklar
    ayna(nokta(92, 64, 3)) + e(100, 76, 5, 3),  # 6 gözler, burun
])

KALAO = C([
    _dal(150) + cizgi('M30,150 l-14,-30'),  # 0 dal
    p('M50,130 C30,150 20,176 26,196 L40,196 C40,176 50,156 62,140 Z'),  # 1 uzun kuyruk
    e(80, 120, 30, 24, -10),  # 2 gövde
    r(76, 140, 4, 12) + r(88, 140, 4, 12),  # 3 bacaklar
    c(104, 84, 18),  # 4 baş
    p('M116,82 C140,70 170,80 192,104 C170,100 140,96 118,96 Z'),  # 5 kocaman gaga
    p('M112,74 C130,58 162,64 176,80 C160,76 136,74 118,80 Z'),  # 6 gaga üstündeki boynuz
    c(104, 80, 5) + nokta(104, 80, 2),  # 7 göz
], adimlar=[[4], [5, 6], [7], [2], [1, 3], [0]])

# ================= Kış =================

KARDAN_PELIKAN = C([
    _karli_yer(186),  # 0 karlı zemin
    c(96, 148, 38),  # 1 alt kar topu
    ayna(cizgi('M60,136 L34,118 M40,122 l-6,-10')) if False else cizgi('M60,136 L34,118 M40,122 l-6,-10 M132,136 L158,118 M152,122 l6,-10'),  # 2 dal kanatlar
    c(96, 88, 26),  # 3 baş topu
    p('M110,92 C140,90 170,96 180,104 C170,120 136,122 112,108 Z') + cizgi('M112,98 L178,104'),  # 4 torbalı uzun gaga
    nokta(96, 82, 4),  # 5 göz
    p('M74,66 L118,66 L114,58 C110,44 82,44 78,58 Z') + r(70, 64, 52, 6, 3),  # 6 şapka
    c(96, 136, 4) + c(96, 156, 4),  # 7 düğmeler
])

KARDAN_ARI = C([
    _karli_yer(186),  # 0 karlı zemin
    ayna(p('M70,110 C40,80 30,110 52,124 Z')),  # 1 dal kanatlar
    c(100, 146, 38),  # 2 alt kar topu
    cizgi('M66,134 C86,142 114,142 134,134 M64,154 C86,162 114,162 136,154'),  # 3 çizgiler
    c(100, 88, 26),  # 4 baş topu
    ayna(cizgi('M92,64 C88,50 80,44 74,40') + c(73, 39, 4)),  # 5 antenler
    ayna(nokta(91, 84, 4)) + cizgi('M92,96 Q100,102 108,96'),  # 6 gözler, gülümseme
    p('M74,108 C88,116 112,116 126,108 L126,118 C112,124 88,124 74,118 Z') + r(110, 116, 10, 20, 2),  # 7 atkı
])

KARDAN_INEK = C([
    _karli_yer(186),  # 0 karlı zemin
    c(100, 146, 40),  # 1 alt kar topu
    ayna(cizgi('M62,136 L36,120 M42,124 l-4,-10')),  # 2 dal kollar
    ayna(cizgi('M82,62 C76,50 64,48 60,54')),  # 3 boynuzlar
    ayna(e(68, 74, 12, 6, -20)),  # 4 kulaklar
    c(100, 84, 28),  # 5 baş topu
    e(100, 98, 20, 12) + ayna(e(94, 98, 3, 4)),  # 6 burun ve delikleri
    ayna(nokta(90, 78, 4)),  # 7 gözler
    p('M92,116 L108,116 L112,132 L88,132 Z'),  # 8 çan
])

KARDAN_EJDERHA = C([
    _karli_yer(186),  # 0 karlı zemin
    p('M128,160 C160,166 186,156 194,140 C182,148 160,150 136,146 Z'),  # 1 kuyruk
    c(100, 150, 36),  # 2 kar gövde
    ''.join(ucgen(x, y, 6, 12) for x, y in ((80, 116), (100, 112), (120, 118), (140, 140))),  # 3 sırt dikenleri
    p('M70,140 C40,112 34,140 50,156 Z'),  # 4 kanat
    p('M88,118 C84,96 86,80 96,70 L112,74 C106,86 104,100 106,118 Z'),  # 5 boyun
    p('M90,72 C90,52 120,46 136,56 L150,66 C146,80 120,86 96,84 Z'),  # 6 baş
    cizgi('M104,50 l-6,-14 M116,48 l2,-14') + nokta(118, 62, 4) + c(144, 66, 2),  # 7 boynuzlar, göz, burun deliği
])

KARTOPU_YAPAN_AYI = C([
    _karli_yer(186),  # 0 karlı zemin
    c(150, 150, 34) + cizgi('M128,140 q10,-6 20,0 M140,164 q10,-6 20,0'),  # 1 kocaman kartopu
    r(50, 160, 16, 26, 6) + r(84, 160, 16, 26, 6),  # 2 bacaklar
    e(74, 140, 34, 30),  # 3 gövde
    e(108, 130, 14, 9, -20),  # 4 kartopunu iten pati
    c(78, 90, 24),  # 5 baş
    ayna(c(62, 70, 7)) if False else c(62, 70, 7) + c(94, 70, 7),  # 6 kulaklar
    e(84, 98, 9, 7) + nokta(84, 96, 3) + nokta(72, 86, 3) + nokta(90, 86, 3),  # 7 burun, gözler
], adimlar=[[5], [6, 7], [3], [2, 4], [1], [0]])

PATENCI_FIL = C([
    p('M0,184 L200,184 L200,196 L0,196 Z') + cizgi('M20,190 l30,0 M120,190 l40,0'),  # 0 buz
    r(70, 150, 16, 28, 5) + r(104, 150, 16, 28, 5),  # 1 bacaklar
    p('M62,180 L92,180 M98,180 L128,180') + cizgi('M60,184 l4,-4 M96,184 l4,-4'),  # 2 patenler
    e(96, 128, 44, 32),  # 3 gövde
    p('M46,110 C26,104 22,130 36,138 C44,132 48,122 50,116 Z'),  # 4 kulak
    c(60, 100, 26),  # 5 baş
    p('M40,112 C28,124 30,144 40,150 L46,146 C38,138 40,124 50,118 Z') + nokta(56, 94, 3),  # 6 hortum, göz
    p('M66,120 C76,128 96,128 106,120 L106,130 C96,138 76,138 66,130 Z') + r(96, 128, 10, 22, 2),  # 7 atkı
], adimlar=[[5], [4, 6], [3], [7], [1, 2], [0]])

KARLI_KAMERIYE = C([
    _karli_yer(186),  # 0 karlı zemin
    ayna(p('M22,180 L38,134 L54,180 Z') + p('M28,150 L38,120 L48,150 Z')),  # 1 çamlar
    r(56, 170, 88, 12, 2),  # 2 taban
    r(62, 104, 8, 66) + r(130, 104, 8, 66),  # 3 direkler
    r(74, 140, 52, 6, 2) + r(76, 146, 4, 24) + r(120, 146, 4, 24),  # 4 bank
    p('M52,108 L148,108 L100,64 Z'),  # 5 çatı
    p('M66,96 C82,84 118,84 134,96 L100,64 Z'),  # 6 çatıdaki kar
    c(100, 58, 6) + cizgi('M70,118 C85,130 115,130 130,118'),  # 7 tepe topu, süs kemeri
    _kar((20, 40), (180, 40), (60, 30), (140, 30)),  # 8 kar taneleri
])

BUZ_FENERLERI = C([
    _karli_yer(184),  # 0 karlı zemin
    r(26, 120, 40, 62, 4) + cizgi('M30,140 l32,0 M30,160 l32,0'),  # 1 sol buz feneri
    p('M80,182 L86,90 L114,90 L120,182 Z'),  # 2 orta uzun fener
    r(134, 130, 44, 52, 4),  # 3 sağ fener
    r(40, 146, 12, 20, 2) + p('M46,146 C40,136 46,128 46,128 C46,128 52,136 46,146 Z'),  # 4 sol mum
    r(94, 130, 12, 24, 2) + p('M100,130 C94,118 100,110 100,110 C100,110 106,118 100,130 Z'),  # 5 orta mum
    r(150, 154, 12, 20, 2) + p('M156,154 C150,144 156,136 156,136 C156,136 162,144 156,154 Z'),  # 6 sağ mum
    _kar((20, 40), (70, 60), (150, 50), (184, 90)),  # 7 kar taneleri
])

KARLI_MANTARLAR = C([
    _karli_yer(186),  # 0 karlı zemin
    r(44, 130, 22, 52, 8) + r(110, 110, 30, 72, 10) + r(160, 148, 16, 34, 6),  # 1 mantar sapları
    p('M14,134 C14,96 96,96 96,134 Z'),  # 2 sol mantar şapkası
    p('M70,116 C70,60 180,60 180,116 Z'),  # 3 büyük mantar şapkası
    p('M146,152 C146,128 190,128 190,152 Z'),  # 4 küçük mantar şapkası
    p('M22,116 C34,96 76,96 88,116 C70,108 40,108 22,116 Z') + p('M84,84 C104,62 146,62 166,84 C140,76 110,76 84,84 Z'),  # 5 şapkalardaki kar
    c(40, 124, 5) + c(70, 122, 4) + c(100, 100, 6) + c(150, 96, 7) + c(126, 82, 4) + c(170, 142, 3),  # 6 benekler
    _kar((20, 40), (100, 30), (180, 50)),  # 7 kar taneleri
])

KARDAN_TAVUS = C([
    _karli_yer(186),  # 0 karlı zemin
    p('M30,140 C10,60 60,10 100,10 C140,10 190,60 170,140 Z'),  # 1 yelpaze kuyruk
    ayna(c(46, 104, 9) + c(62, 64, 9) + c(84, 36, 9)) + c(100, 30, 9),  # 2 kuyruk gözleri
    c(100, 150, 34),  # 3 alt kar topu
    ayna(cizgi('M68,146 L44,134 M50,138 l-4,-8')),  # 4 dal kanatlar
    c(100, 98, 22),  # 5 baş topu
    ayna(cizgi('M96,76 L90,60') + c(89, 58, 4)) + cizgi('M100,76 L100,58') + c(100, 56, 4),  # 6 taç tüyleri
    ayna(nokta(92, 94, 3)) + p('M95,102 L105,102 L100,112 Z') + c(100, 144, 4) + c(100, 162, 4),  # 7 gözler, gaga, düğmeler
])

# ================= Taşıtlar =================

KUTUPHANE_TEKNESI = C([
    deniz(170),  # 0 deniz
    p('M10,140 L190,140 L174,176 L26,176 Z'),  # 1 tekne gövdesi
    r(40, 92, 120, 48, 4),  # 2 kamara
    p('M34,92 L100,70 L166,92 Z'),  # 3 çatı
    ''.join(r(48 + i * 9, 102, 7, 30) for i in range(5)) + ''.join(r(112 + i * 9, 106, 7, 26) for i in range(5)),  # 4 raflardaki kitaplar
    cizgi('M100,96 L100,140'),  # 5 raf ayracı
    ''.join(c(x, 158, 5) for x in (50, 80, 120, 150)),  # 6 lombozlar
])

PASTA_KAMYONETI = C([
    cizgi('M0,188 L200,188'),  # 0 yol
    p('M14,170 L14,110 L120,110 L120,96 L160,96 C176,96 186,120 190,140 L190,170 Z'),  # 1 kamyonet gövdesi
    p('M128,104 L158,104 C168,104 176,122 178,136 L128,136 Z'),  # 2 ön cam
    r(30, 82, 70, 28, 4) + r(40, 60, 50, 22, 4),  # 3 çatıda iki katlı pasta
    cizgi('M30,92 q9,8 17,0 t17,0 t17,0 t19,0 M40,70 q8,6 16,0 t16,0 t18,0'),  # 4 krema
    r(62, 44, 6, 16) + p('M65,44 C60,36 65,30 65,30 C65,30 70,36 65,44 Z'),  # 5 mum
    _teker(50, 170, 16) + _teker(156, 170, 16),  # 6 tekerlekler
    r(26, 122, 40, 30, 4) + r(74, 122, 40, 30, 4),  # 7 vitrin pencereleri
])

PAMUK_SEKER_ARABASI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M20,60 C40,34 140,34 160,60 Z') + cizgi('M90,60 L90,110'),  # 1 şemsiye
    r(30, 110, 120, 50, 4),  # 2 araba kasası
    p('M60,110 C60,88 120,88 120,110 Z'),  # 3 makine kazanı
    _teker(54, 170, 14) + _teker(126, 170, 14),  # 4 tekerlekler
    cizgi('M150,124 L186,110'),  # 5 itme kolu
    cizgi('M170,170 L170,96 M184,170 L184,90') + c(170, 86, 12) + c(184, 78, 12) + cizgi('M160,170 L160,104') + c(160, 96, 10),  # 6 çubukta pamuk şekerler
])

KURTARMA_JIPI = C([
    cizgi('M0,188 L200,188') + p('M150,188 L170,172 L196,188 Z'),  # 0 zemin, kaya
    p('M26,166 L26,120 L62,120 L76,86 L138,86 L148,120 L174,124 L176,166 Z'),  # 1 cip gövdesi
    p('M80,94 L104,94 L104,120 L68,120 Z') + p('M110,94 L134,94 L142,120 L110,120 Z'),  # 2 camlar
    r(88, 74, 36, 12, 4),  # 3 tepe lambası
    r(176, 140, 10, 16, 3) + cizgi('M186,148 l0,20'),  # 4 vinç
    _teker(56, 166, 19) + _teker(146, 166, 19),  # 5 iri tekerlekler
    c(24, 140, 13) + c(24, 140, 5),  # 6 yedek lastik
])

SU_ALTI_SCOOTERI = C([
    cizgi('M0,40 q12,-6 25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0 t25,0') + p('M0,190 C40,180 60,188 100,186 C140,184 170,178 200,186 L200,196 L0,196 Z'),  # 0 su yüzeyi, kum
    p('M110,110 C110,96 170,96 180,104 C186,110 186,122 180,128 C170,136 110,132 110,118 Z'),  # 1 scooter gövdesi
    c(176, 116, 10) + cizgi('M110,104 l-8,-8 M110,128 l-8,8'),  # 2 ışık, pervane
    p('M30,130 C20,120 26,100 44,100 L106,108 L106,122 L50,134 Z'),  # 3 dalgıç gövdesi
    p('M20,124 L0,110 L4,140 Z'),  # 4 palet
    c(52, 92, 16) + p('M44,84 C50,78 64,80 66,90 L58,98 L44,96 Z'),  # 5 baş ve maske
    r(30, 86, 10, 34, 4),  # 6 tüp
    c(80, 70, 5) + c(88, 56, 4) + c(84, 44, 3) + g(150, 160, p('M0,0 C10,-10 20,-10 26,0 C20,10 10,10 0,0 Z M26,0 L34,-6 L34,6 Z')),  # 7 kabarcıklar, balık
])

FENER_GEMISI = C([
    deniz(168),  # 0 deniz
    p('M10,136 L190,136 L172,172 L28,172 Z'),  # 1 gövde
    ''.join(c(x, 152, 5) for x in (40, 70, 130, 160)),  # 2 lombozlar
    r(88, 70, 24, 66),  # 3 fener kulesi
    r(82, 50, 36, 22, 2),  # 4 fener odası
    p('M80,50 L100,34 L120,50 Z'),  # 5 kubbe
    cizgi('M78,60 L40,50 M78,62 L40,70 M122,60 L160,50 M122,62 L160,70'),  # 6 ışık
    cizgi('M30,136 L30,100 M170,136 L170,104') + r(150, 116, 30, 20, 2),  # 7 direkler, kamara
], adimlar=[[1], [3], [4, 5], [6], [2, 7], [0]])

HASTANE_GEMISI = C([
    deniz(170),  # 0 deniz
    p('M4,130 L196,130 L176,174 L20,174 Z'),  # 1 uzun beyaz gövde
    r(30, 96, 140, 34, 3),  # 2 alt güverte
    r(50, 70, 100, 26, 3),  # 3 üst güverte
    r(110, 44, 22, 26, 2),  # 4 baca
    p('M100,160 C90,152 84,144 90,138 C94,134 100,138 100,142 C100,138 106,134 110,138 C116,144 110,152 100,160 Z'),  # 5 kalp işareti
    ''.join(c(x, 112, 4) for x in range(42, 170, 18)) + ''.join(r(x, 78, 10, 10, 2) for x in range(58, 146, 18)),  # 6 pencereler
])

KITAP_BISIKLETI = C([
    cizgi('M0,190 L200,190'),  # 0 yol
    _teker(40, 166, 22) + _teker(156, 166, 22),  # 1 tekerlekler
    cizgi('M40,166 L88,166 L118,120 L156,166 M88,166 L76,120 M118,120 L116,96 M104,96 l24,0'),  # 2 kadro, gidon
    r(64, 112, 26, 8, 4),  # 3 sele
    r(6, 104, 64, 44, 3),  # 4 ön kitap kasası
    ''.join(rr(12 + i * 11, 80, 9, 28, 1, -6 + i * 3) for i in range(5)),  # 5 kitaplar
    p('M2,104 L74,104 L66,92 L10,92 Z') if False else cizgi('M6,124 L70,124'),  # 6 kasa çizgisi
], adimlar=[[1], [2], [3], [4, 6], [5], [0]])

PIKNIK_ARABASI = C([
    cizgi('M0,188 L200,188') + cizgi('M10,188 l4,-8 l4,8 M180,188 l4,-10 l4,10'),  # 0 çimen
    r(30, 120, 110, 36, 4),  # 1 çekme arabası kasası
    _teker(50, 168, 14) + _teker(120, 168, 14),  # 2 tekerlekler
    cizgi('M140,136 L184,110') + r(180, 100, 14, 14, 4),  # 3 çekme kolu
    p('M50,120 L46,94 L104,94 L100,120 Z') + cizgi('M54,94 C54,72 96,72 96,94'),  # 4 piknik sepeti
    p('M104,120 C104,100 136,100 136,120 Z'),  # 5 dürülmüş örtü
    cizgi('M46,104 L104,104 M60,94 l0,26 M76,94 l0,26 M90,94 l0,26'),  # 6 sepet örgüsü
])

KAZIK_CAKMA = C([
    p('M0,180 L200,180 L200,196 L0,196 Z') + cizgi('M10,188 l20,0 M60,188 l20,0'),  # 0 zemin
    r(14, 160, 120, 20, 10) + ''.join(c(x, 170, 6) for x in (28, 56, 84, 112)),  # 1 paletler
    r(20, 120, 96, 40, 4),  # 2 gövde
    r(30, 82, 46, 38, 3) + r(38, 90, 30, 18, 2),  # 3 sürücü kabini
    r(176, 14, 12, 166, 2) + cizgi('M176,40 L188,52 M176,70 L188,82 M176,100 L188,112 M176,130 L188,142'),  # 4 direk
    cizgi('M110,122 L176,28 M104,122 L176,104'),  # 5 destek kolları
    r(138, 40, 38, 30, 3),  # 6 tokmak
    r(148, 70, 18, 120, 2),  # 7 kazık
])

# ================= Meyve ve sebze =================

CHERIMOYA = C([
    r(30, 180, 140, 8, 4),  # 0 tabak
    p('M100,178 C50,170 36,110 60,82 C76,64 92,66 100,78 C108,66 124,64 140,82 C164,110 150,170 100,178 Z'),  # 1 kalp biçimli meyve
    ''.join(ayna(cizgi(f'M{x},{y} q8,-8 16,0')) for x, y in ((66, 110), (80, 132), (70, 150), (88, 156), (84, 96))),  # 2 pul desenleri
    cizgi('M100,78 L100,60'),  # 3 sap
    ayna(p('M100,62 C84,48 70,50 64,58 C76,64 88,64 100,62 Z')),  # 4 yapraklar
])

PEPINO = C([
    r(10, 178, 180, 10, 4),  # 0 tabak
    e(70, 136, 52, 40),  # 1 bütün pepino
    cizgi('M30,120 C50,110 80,112 110,124 M24,140 C50,132 84,134 118,146 M34,160 C56,154 82,156 106,164'),  # 2 mor çizgiler
    p('M66,96 l-6,-10 l12,4 l6,-8 l4,10 Z'),  # 3 sap
    p('M130,176 C120,150 130,124 156,122 C182,124 194,150 186,176 Z'),  # 4 kesilmiş yarı
    e(158, 156, 16, 12) + ''.join(nokta(x, y, 2) for x, y in ((152, 152), (162, 158), (156, 162), (164, 150))),  # 5 çekirdekli iç
])

JABUTIKABA = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    p('M70,190 C76,150 70,100 60,40 L90,40 C96,90 104,150 112,190 Z') + p('M60,40 C40,20 30,24 20,30 M90,40 C110,14 130,20 150,26'),  # 1 gövde ve dallar
    cizgi('M90,40 C110,14 130,20 150,26 M60,40 C40,20 30,24 20,30'),  # 2 dal çizgileri
    ''.join(c(x, y, 7) for x, y in ((66, 70), (82, 80), (70, 100), (90, 110), (76, 130), (96, 140), (82, 160), (100, 170), (64, 150))),  # 3 gövdedeki meyveler
    r(130, 170, 50, 16, 6) + c(146, 164, 7) + c(164, 164, 7) + c(155, 152, 7),  # 4 kâsede meyveler
    p('M20,30 C10,18 14,10 24,14 Z M150,26 C164,14 172,20 168,30 Z'),  # 5 yapraklar
])

LUKUMA = C([
    r(10, 180, 180, 8, 4),  # 0 tabak
    p('M20,176 C8,140 30,112 58,98 C86,112 108,140 96,176 Z'),  # 1 bütün meyve
    e(74, 94, 12, 5, -30) + cizgi('M58,98 L64,92'),  # 2 yaprak, sap
    p('M110,176 C104,146 124,124 150,124 C176,124 196,146 190,176 Z'),  # 3 kesik yarım
    cizgi('M116,170 C122,142 178,142 184,170'),  # 4 kabuk çizgisi
    e(150, 160, 14, 16),  # 5 çekirdek
])

MIRABEL = C([
    cizgi('M0,40 C60,30 120,40 200,30'),  # 0 dal
    ''.join(p(f'M{x},{y} C{x - 16},{y - 14} {x - 10},{y - 28} {x + 6},{y - 26} C{x + 2},{y - 12} {x},{y - 6} {x},{y} Z') for x, y in ((40, 64), (110, 66), (170, 56))),  # 1 yapraklar
    cizgi('M60,38 L56,80 M70,38 L80,88 M130,40 L126,84 M150,36 L156,82'),  # 2 saplar
    c(56, 90, 12) + c(80, 98, 12) + c(126, 94, 12) + c(156, 92, 12),  # 3 daldaki erikler
    r(40, 176, 120, 12, 6),  # 4 kâse
    c(74, 166, 13) + c(100, 164, 13) + c(126, 166, 13) + c(88, 146, 13) + c(114, 146, 13),  # 5 kâsedeki erikler
])

YUZU = C([
    r(10, 180, 180, 8, 4),  # 0 tabak
    p('M30,130 C30,90 110,90 110,130 C110,176 30,176 30,130 Z'),  # 1 bütün yuzu
    ''.join(c(x, y, 2) for x, y in ((48, 120), (64, 110), (84, 116), (56, 140), (76, 136), (94, 140), (64, 160), (86, 158))),  # 2 pütürlü kabuk
    cizgi('M70,98 L70,86') + p('M70,88 C80,70 100,70 104,78 C94,84 82,88 70,88 Z'),  # 3 sap, yaprak
    c(152, 150, 28),  # 4 kesilmiş yarı
    c(152, 150, 20) + ''.join(cizgi(f'M152,150 l{dx},{dy}') for dx, dy in ((0, -20), (17, -10), (17, 10), (0, 20), (-17, 10), (-17, -10))),  # 5 dilimli iç
], adimlar=[[1], [2], [3], [4], [5], [0]])

CHAYOTE = C([
    r(20, 180, 160, 8, 4),  # 0 tabak
    p('M70,180 C30,176 30,120 60,100 C70,90 76,74 90,70 C104,74 110,90 120,100 C150,120 150,176 110,180 Z'),  # 1 armut biçimli meyve
    cizgi('M90,72 C80,110 76,150 80,178 M90,72 C100,110 104,150 100,178 M90,72 C66,110 54,150 60,176 M90,72 C114,110 126,150 120,176'),  # 2 boğumlar
    cizgi('M90,70 C96,56 110,50 120,56') + p('M120,56 C140,40 166,48 170,64 C150,66 134,64 120,56 Z'),  # 3 sap, yaprak
    cizgi('M140,60 C150,74 160,70 162,82 C164,92 156,96 150,90'),  # 4 sülük
])

ASAI = C([
    p('M40,150 L160,150 C156,180 140,190 100,190 C60,190 44,180 40,150 Z'),  # 0 kâse
    ''.join(c(x, y, 8) for x, y in ((60, 144), (78, 140), (96, 142), (114, 140), (132, 142), (70, 128), (88, 126), (106, 126), (124, 128), (98, 112))),  # 1 kâsedeki meyveler
    cizgi('M150,20 C130,40 120,60 116,90'),  # 2 sap
    cizgi('M150,20 C170,40 180,50 196,52 M150,20 C140,40 130,44 120,40 M150,20 C160,10 180,8 196,14'),  # 3 palmiye yaprak sapları
    ''.join(c(x, y, 5) for x, y in ((116, 92), (124, 98), (108, 98), (120, 106), (112, 106), (130, 88))),  # 4 salkım
    r(10, 160, 24, 30, 4) + p('M10,160 L22,140 L34,160 Z'),  # 5 kaşık kabı
])

BAOBAB_MEYVESI = C([
    cizgi('M0,40 C40,30 160,30 200,40'),  # 0 dal
    ayna(cizgi('M60,34 L56,70 M90,32 L90,60')),  # 1 uzun saplar
    ayna(p('M56,70 C30,74 26,140 56,150 C82,140 80,74 56,70 Z')),  # 2 kadife kabuklu meyveler
    ayna(p('M90,60 C80,62 80,90 90,94 C100,90 100,62 90,60 Z')),  # 3 küçük meyveler
    ayna(p('M20,40 C10,26 16,16 28,22 Z')),  # 4 yapraklar
    r(50, 176, 100, 10, 5) + ayna(p('M70,176 C62,160 92,156 96,170 Z')) + c(100, 168, 6),  # 5 kesilmiş meyve tabağı
])

MARULA = C([
    cizgi('M0,30 C70,40 130,30 200,40'),  # 0 dal
    ''.join(p(f'M{x},{y} C{x - 8},{y + 16} {x + 8},{y + 26} {x + 14},{y + 10} Z') for x, y in ((20, 34), (50, 36), (150, 34), (180, 38))),  # 1 yapraklar
    cizgi('M80,36 L80,56 M110,34 L114,60'),  # 2 saplar
    e(80, 70, 14, 16) + e(114, 74, 14, 16),  # 3 daldaki marulalar
    r(20, 178, 160, 10, 4),  # 4 tabak
    e(60, 158, 22, 22) + e(100, 156, 22, 22),  # 5 tabaktaki meyveler
    e(150, 162, 22, 18) + e(150, 162, 10, 9),  # 6 kesilmiş, çekirdekli yarı
])

# ================= Dinozorlar =================

_SALATA_PARCALAR = [
    r(110, 150, 86, 8, 2) + r(118, 158, 6, 30) + r(182, 158, 6, 30) + cizgi('M0,188 L200,188'),  # 0 masa, zemin
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M122,132 C122,116 136,114 140,130 Z M138,132 C140,112 158,112 160,132 Z'),  # 7 marul yaprakları
    p('M116,130 L170,130 L164,150 L122,150 Z') + cizgi('M120,138 L166,138'),  # 8 salata kâsesi
    cizgi('M144,100 L136,128 M156,100 L150,128') + e(144, 96, 5, 8, 15) + e(157, 96, 5, 8, 10),  # 9 salata kaşıkları
    c(182, 140, 9) + p('M178,132 L182,126 L186,132 Z'),  # 10 domates
]
SALATA_YAPAN_DINOZOR = C([ters(q) for q in _SALATA_PARCALAR])

KARAHINDIBA_UFLEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M140,188 l4,-10 l4,10 M176,188 l4,-8 l4,8'),  # 0 çimen
    *_d(14, 80, 0.6),  # 1–6 dinozor
    cizgi('M96,156 L140,112') + c(146, 104, 12) + cizgi('M146,104 l0,-10 M146,104 l9,-5 M146,104 l9,5 M146,104 l0,10 M146,104 l-9,5 M146,104 l-9,-5'),  # 7 karahindiba
    ''.join(cizgi(f'M{x},{y} l-5,7') + c(x, y, 4) for x, y in ((172, 88), (186, 58), (160, 60), (190, 112), (176, 30), (146, 36))),  # 8 uçan tohumlar
])

CICEK_SULAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 70, 0.64),  # 1–6 dinozor
    p('M108,120 L144,120 L140,150 L112,150 Z') + cizgi('M144,126 L170,110') + cizgi('M110,124 C96,124 96,144 110,146'),  # 7 kova biçimli emzik
    cizgi('M170,110 l6,10 M174,108 l8,8 M176,104 l10,6'),  # 8 su damlaları
    cicek5(160, 160, 0.6) + cicek5(186, 156, 0.6) + cizgi('M160,188 L160,168 M186,188 L186,164'),  # 9 çiçekler
])

MUM_UFLEYEN_DINOZOR = C([
    r(100, 150, 96, 8, 2) + r(108, 158, 6, 30) + r(182, 158, 6, 30) + cizgi('M0,188 L200,188'),  # 0 masa
    *_d(-2, 46, 0.78, ek_sonra=[p('M120,30 L134,0 L148,30 Z') + c(134, 0, 4)]),  # 1–7 dinozor, parti şapkası
    r(140, 120, 50, 30, 4) + cizgi('M140,132 q6,6 12,0 t12,0 t12,0 t14,0'),  # 8 doğum günü pastası
    r(152, 100, 4, 20) + r(164, 100, 4, 20) + r(176, 100, 4, 20) + cizgi('M154,96 l0,-6 M166,96 l0,-6 M178,96 l0,-6'),  # 9 mumlar
])

TEBESIRLE_CIZEN_DINOZOR = C([
    r(0, 176, 200, 20, 2),  # 0 kaldırım
    *_d(44, 52, 0.7, True),  # 1–6 dinozor
    cizgi('M80,140 L64,168') + r(60, 166, 8, 6, 1),  # 7 tebeşir
    c(26, 186, 7) + cizgi('M26,176 l0,-4 M36,186 l4,0 M16,186 l-4,0') + p('M44,194 L44,184 L54,178 L64,184 L64,194 Z'),  # 8 yerdeki tebeşir resimleri
])

SAPKA_DENEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(150, 40, 40, 110, 20) + r(166, 150, 8, 38) + r(150, 184, 40, 6, 2),  # 1 boy aynası
    *_d(6, 66, 0.68, ek_sonra=[p('M122,50 L148,50 L146,26 L124,26 Z') + r(114, 48, 42, 6, 3)]),  # 2–8 dinozor, silindir şapka
    r(130, 160, 14, 28, 2) + e(137, 156, 14, 5) + p('M128,150 C128,140 146,140 146,150 Z'),  # 9 askıdaki şapka
])

DURBUNLU_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(166, 60, 12, 128, 4) + c(172, 50, 30),  # 0 zemin, ağaç
    *_d(-2, 70, 0.66),  # 1–6 dinozor
    r(106, 76, 12, 18, 4) + r(118, 70, 12, 18, 4),  # 7 dürbün
    p('M150,40 C156,32 166,34 168,42 L176,40 L170,46 C164,52 154,50 150,40 Z') + nokta(160, 40, 2),  # 8 daldaki kuş
])

HARITA_OKUYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(162, 70, 8, 118) + p('M150,74 L196,74 L200,84 L196,94 L150,94 Z') + p('M182,104 L136,104 L130,114 L136,124 L182,124 Z'),  # 0 zemin, yön tabelası
    *_d(-2, 60, 0.7),  # 1–6 dinozor
    p('M100,90 L140,84 L146,124 L106,130 Z') + cizgi('M114,88 L120,128 M128,86 L134,126'),  # 7 açık harita
    cizgi('M108,104 C116,98 124,110 132,104 C138,100 140,110 144,108'),  # 8 haritadaki yol
])

KAR_KUREYEN_DINOZOR = C([
    _karli_yer(188),  # 0 karlı zemin
    *_d(66, 60, 0.7, True),  # 1–6 dinozor
    cizgi('M70,110 L40,170') + p('M28,166 L52,174 L46,190 L22,182 Z'),  # 7 kürek
    p('M0,170 C6,150 30,150 34,172 Z'),  # 8 kar yığını
    _kar((20, 40), (60, 20), (150, 30), (186, 70)),  # 9 kar taneleri
])

CAY_ICEN_DINOZOR = C([
    r(110, 140, 86, 8, 2) + r(118, 148, 6, 40) + r(182, 148, 6, 40) + cizgi('M0,188 L200,188'),  # 0 masa
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    p('M150,140 C140,110 180,110 176,140 Z') + cizgi('M176,124 C190,124 192,110 186,104') + p('M146,124 C136,120 134,112 138,108 Z') + c(163, 112, 4),  # 7 demlik
    r(108, 108, 16, 16, 3) + cizgi('M124,112 C132,112 132,120 124,120'),  # 8 elindeki fincan
    cizgi('M112,104 C108,96 116,92 112,84 M120,104 C116,96 124,92 120,84'),  # 9 buhar
], adimlar=[[4], [5], [6, 3], [1, 2], [7, 8, 9], [0]])

# ================= Çiçekler =================

KALANSO = C([
    p('M36,160 L164,160 L154,192 L46,192 Z') + r(30,152,140,10,3),  # 0 geniş saksı
    ''.join(e(x, 142, 15, 10, a) for x, a in ((48, -15), (78, 10), (122, -10), (152, 15))) + e(100, 136, 14, 11),  # 1 etli yapraklar
    cizgi('M60,136 L64,124 M84,132 L86,124 M100,126 L100,122 M116,132 L114,124 M140,136 L136,124'),  # 2 saplar
    ''.join(c(x, y, 5.6) for x, y in ((87.0, 86), (100.0, 86), (113.0, 86), (61.0, 98), (74.0, 98), (87.0, 98), (100.0, 98), (113.0, 98), (126.0, 98), (139.0, 98), (54.5, 110), (67.5, 110), (80.5, 110), (93.5, 110), (106.5, 110), (119.5, 110), (132.5, 110), (145.5, 110), (54.5, 122), (67.5, 122), (80.5, 122), (93.5, 122), (106.5, 122), (119.5, 122), (132.5, 122), (145.5, 122))),  # 3 kubbe çiçek kümesi
    nokta(100, 86, 2) + nokta(74, 110, 2) + nokta(126, 110, 2),  # 4 çiçek ortaları
])

ITIR = C([
    p('M60,150 L140,150 L132,190 L68,190 Z') + r(54, 142, 92, 10, 3),  # 0 saksı
    ''.join(p(f'M{x},{y} c-12,-4 -16,-18 -8,-24 c4,-8 14,-6 16,0 c4,-8 16,-6 16,4 c6,6 2,18 -8,20 Z') for x, y in ((70, 140), (100, 136), (130, 140), (84, 118), (118, 116))),  # 1 dilimli yapraklar
    cizgi('M100,116 L100,60 M86,104 L70,64 M114,104 L134,66'),  # 2 saplar
    ''.join(cicek5(x, y, 0.45) for x, y in ((100, 54), (68, 58), (136, 60), (90, 44), (114, 46))),  # 3 küçük çiçek kümeleri
])

NEMESIA = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    ''.join(e(x, 176, 10, 5, a) for x, a in ((40, -20), (90, 20), (130, -20), (170, 20))),  # 1 dip yapraklar
    cizgi('M40,186 L44,90 M90,186 L84,70 M130,186 L136,96 M170,186 L166,110'),  # 2 saplar
    ''.join(p(f'M{x},{y} c-14,-4 -16,-16 -6,-18 c4,-6 12,-6 12,2 c0,-8 8,-8 12,-2 c10,2 8,14 -6,18 c4,6 2,16 -6,16 c-8,0 -10,-10 -6,-16 Z') for x, y in ((44, 94), (84, 74), (136, 100), (166, 114), (60, 130), (110, 128))),  # 3 iki dudaklı çiçekler
    cizgi('M44,140 l16,-10 M90,150 l20,-22'),  # 4 yan saplar
])

BATTANIYE_CICEGI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    cizgi('M60,188 C60,160 66,130 70,100 M140,188 C140,170 136,150 134,130') + e(50, 160, 14, 6, -30) + e(150, 168, 14, 6, 30),  # 1 saplar, yapraklar
    g(70, 80, ''.join(p(f'M0,0 L-8,-36 C-4,-42 4,-42 8,-36 Z', ) .replace('<path', f'<path transform="rotate({a})"') for a in range(0, 360, 30))),  # 2 büyük çiçeğin dilimleri
    g(70, 80, ''.join(cizgi('M0,-18 L0,-28').replace('<path', f'<path transform="rotate({a})"') for a in range(0, 360, 30)) + c(0, 0, 14)),  # 3 bant ve orta
    g(134, 116, ''.join(p('M0,0 L-6,-26 C-3,-30 3,-30 6,-26 Z').replace('<path', f'<path transform="rotate({a})"') for a in range(0, 360, 36)) + c(0, 0, 10)),  # 4 küçük çiçek
])

COREKOTU_CICEGI = C([
    p('M70,190 L130,190 L124,130 L76,130 Z') + e(100, 130, 24, 6),  # 0 vazo
    cizgi('M90,130 L64,70 M100,130 L100,50 M110,130 L140,70') + e(80, 104, 10, 4, 60) + e(122, 100, 10, 4, -60),  # 1 saplar, yapraklar
    ''.join(cizgi(''.join(f'M{x},{y} l{dx},{dy} ' for dx, dy in ((0, -22), (16, -16), (22, 0), (16, 16), (-16, 16), (-22, 0), (-16, -16), (6, -21), (-6, -21), (21, 6), (-21, 6)))) for x, y in ((64, 60), (100, 40), (140, 60))),  # 2 tüy gibi yapraklar
    ''.join(cicek5(x, y, 1.0) for x, y in ((64, 60), (100, 40), (140, 60))),  # 3 beş yapraklı çiçekler
    ''.join(c(x, y, 6) + cizgi(f'M{x},{y - 6} l0,-6 M{x - 5},{y - 3} l-4,-4 M{x + 5},{y - 3} l4,-4') for x, y in ((64, 60), (100, 40), (140, 60))),  # 4 tohum kapsülü
])

KANA = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M70,188 C40,150 36,110 50,86 C66,110 74,150 80,188 Z') + p('M130,188 C160,150 164,116 150,90 C134,116 126,150 120,188 Z'),  # 1 geniş yapraklar
    cizgi('M100,188 L100,70'),  # 2 uzun sap
    p('M100,130 C120,120 136,124 140,136 C126,140 112,138 100,130 Z'),  # 3 orta yaprak
    p('M100,70 C84,60 80,40 92,34 C96,46 100,56 100,70 Z') + p('M100,70 C116,60 122,40 110,30 C106,44 100,56 100,70 Z') + p('M100,84 C80,82 70,70 76,60 C86,68 94,76 100,84 Z'),  # 4 kırmızı çiçek
    cizgi('M100,70 L100,40'),  # 5 çiçek ortası
], adimlar=[[2], [1], [3], [4], [5], [0]])

MUSKARI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    ayna(p('M70,188 C60,150 56,120 60,100 C66,124 72,160 78,188 Z')),  # 1 ince yapraklar
    ayna(cizgi('M80,188 L80,90')) + cizgi('M100,188 L100,70'),  # 2 saplar
    ayna(''.join(e(80 + dx, y, 5, 6) for dx, y in ((-6, 96), (6, 96), (0, 106), (-6, 116), (6, 116), (0, 126), (-6, 136), (6, 136), (0, 90)))),  # 3 yan üzüm çiçekleri
    ''.join(e(100 + dx, y, 5, 6) for dx, y in ((-7, 76), (7, 76), (0, 86), (-7, 96), (7, 96), (0, 106), (-7, 116), (7, 116), (0, 68))),  # 4 orta üzüm çiçeği
])

CIRIS = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    ''.join(p(f'M{x},188 C{x - 20},170 {x - 30},160 {x - 36},150 C{x - 20},156 {x - 8},170 {x},188 Z') for x in (60, 120, 170)),  # 1 dip yaprakları
    cizgi('M60,188 L60,40 M120,188 L120,60 M170,188 L170,90'),  # 2 uzun saplar
    ''.join(p(f'M{x},{y} C{x - 10},{y + 20} {x - 12},{y + 60} {x - 8},{y + 90} L{x + 8},{y + 90} C{x + 12},{y + 60} {x + 10},{y + 20} {x},{y} Z') for x, y in ((60, 30), (120, 50), (170, 80))),  # 3 tilki kuyruğu çiçek başakları
    ''.join(cizgi(f'M{x - 6},{y + 30} l12,0 M{x - 8},{y + 50} l16,0 M{x - 8},{y + 70} l16,0') for x, y in ((60, 30), (120, 50), (170, 80))),  # 4 çiçek sıraları
])

KEDIOTU = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    ''.join(e(x, y, 12, 4, a) for x, y, a in ((80, 150, -30), (120, 150, 30), (84, 120, -30), (116, 120, 30))),  # 1 tüylü yapraklar
    cizgi('M100,188 L100,70 M100,140 L60,80 M100,130 L146,90'),  # 2 saplar
    p('M70,70 C70,52 130,52 130,70 Z') + p('M40,80 C40,64 80,64 80,80 Z') + p('M126,90 C126,74 166,74 166,90 Z'),  # 3 şemsiye çiçek kümeleri
    ''.join(c(x, y, 3) for x, y in ((80, 62), (92, 58), (104, 58), (116, 62), (50, 72), (62, 70), (72, 74), (136, 82), (148, 80), (158, 84))),  # 4 minik çiçekler
])

CICEKLI_GEYIK = C([
    cizgi('M0,188 L200,188') + ayna(cicek5(30, 176, 0.5)),  # 0 çayır
    ayna(r(78, 140, 12, 46, 4)),  # 1 bacaklar
    e(100, 140, 36, 24),  # 2 gövde
    ayna(cizgi('M86,52 C76,36 66,30 56,16 M72,36 L58,40 M64,26 L68,14')),  # 3 boynuzlar
    ayna(e(70, 66, 14, 6, -20)),  # 4 kulaklar
    p('M78,62 C78,46 122,46 122,62 C122,90 108,108 100,108 C92,108 78,90 78,62 Z'),  # 5 baş
    ayna(nokta(90, 70, 4)) + e(100, 100, 6, 4),  # 6 gözler, burun
    ayna(cicek5(60, 18, 0.45) + cicek5(70, 36, 0.4)) + ayna(cicek5(84, 120, 0.5)),  # 7 boynuzlardaki ve boyundaki çiçekler
])


YENI = {
    'ay-ay': AY_AY, 'saki-maymunu': SAKI_MAYMUNU, 'kuskus': KUSKUS, 'markhor': MARKHOR, 'hoatzin': HOATZIN,
    'kakapo': KAKAPO, 'mandarin-ordegi': MANDARIN_ORDEGI, 'yer-domuzu': YER_DOMUZU,
    'agac-kangurusu': AGAC_KANGURUSU, 'kalao': KALAO,
    'kardan-pelikan': KARDAN_PELIKAN, 'kardan-ari': KARDAN_ARI, 'kardan-inek': KARDAN_INEK,
    'kardan-ejderha': KARDAN_EJDERHA, 'kartopu-yuvarlayan-ayi': KARTOPU_YAPAN_AYI, 'patenci-fil': PATENCI_FIL,
    'karli-kameriye': KARLI_KAMERIYE, 'buz-fenerleri': BUZ_FENERLERI, 'karli-mantarlar': KARLI_MANTARLAR,
    'kardan-tavus': KARDAN_TAVUS,
    'kutuphane-teknesi': KUTUPHANE_TEKNESI, 'pasta-kamyoneti': PASTA_KAMYONETI,
    'pamuk-seker-arabasi': PAMUK_SEKER_ARABASI, 'kurtarma-cipi': KURTARMA_JIPI,
    'su-alti-scooteri': SU_ALTI_SCOOTERI, 'fener-gemisi': FENER_GEMISI, 'hastane-gemisi': HASTANE_GEMISI,
    'kitap-bisikleti': KITAP_BISIKLETI, 'piknik-arabasi': PIKNIK_ARABASI, 'kazik-cakma-makinesi': KAZIK_CAKMA,
    'cherimoya': CHERIMOYA, 'pepino': PEPINO, 'jabutikaba': JABUTIKABA, 'lukuma': LUKUMA, 'mirabel': MIRABEL,
    'yuzu': YUZU, 'chayote': CHAYOTE, 'asai': ASAI, 'baobab-meyvesi': BAOBAB_MEYVESI, 'marula': MARULA,
    'salata-yapan-dinozor': SALATA_YAPAN_DINOZOR, 'karahindiba-ufleyen-dinozor': KARAHINDIBA_UFLEYEN_DINOZOR,
    'cicek-sulayan-dinozor': CICEK_SULAYAN_DINOZOR, 'mum-ufleyen-dinozor': MUM_UFLEYEN_DINOZOR,
    'tebesirle-cizen-dinozor': TEBESIRLE_CIZEN_DINOZOR, 'sapka-deneyen-dinozor': SAPKA_DENEYEN_DINOZOR,
    'durbunlu-dinozor': DURBUNLU_DINOZOR, 'harita-okuyan-dinozor': HARITA_OKUYAN_DINOZOR,
    'kar-kureyen-dinozor': KAR_KUREYEN_DINOZOR, 'cay-icen-dinozor': CAY_ICEN_DINOZOR,
    'kalanso': KALANSO, 'itir': ITIR, 'nemesia': NEMESIA, 'battaniye-cicegi': BATTANIYE_CICEGI,
    'corekotu-cicegi': COREKOTU_CICEGI, 'kana-cicegi': KANA, 'muskari': MUSKARI, 'ciris': CIRIS, 'kediotu': KEDIOTU,
    'cicekli-geyik': CICEKLI_GEYIK,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
