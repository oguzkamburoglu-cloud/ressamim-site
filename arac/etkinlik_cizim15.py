"""Parti 15 (18 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (karda-cadir, karli-ambar, bostan-korkulugu, patates-cuvali, mantar-sepeti,
amarilis, cicekli-kapi, cicekli-cesme, cicek-dukkani, cicekli-kuyu) x=100’e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, CIZIMLER
from etkinlik_cizim2 import ayna, dalgali
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim14  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim9 import _d


def _kar(*xy):
    """Küçük artı biçimli kar taneleri."""
    return ''.join(cizgi(f'M{x - 5},{y} l10,0 M{x},{y - 5} l0,10') for x, y in xy)


def _teker(x, y, R):
    return c(x, y, R) + c(x, y, R * 0.4)


# ================= Hayvanlar =================

KOC = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    e(168,110,8,12,20),  # 1 kuyruk
    r(72,140,12,46,4) + r(92,144,12,42,4) + r(128,144,12,42,4) + r(148,140,12,46,4),  # 2 bacaklar
    dalgali(116,114,42,12,6),  # 3 yünlü gövde
    e(56,102,20,28,20),  # 4 baş
    p('M58,82 C66,52 102,56 98,84 C94,102 72,100 74,86 C76,76 88,78 88,86 Z'),  # 5 kıvrık boynuz
    nokta(52,96,3.5) + cizgi('M40,122 Q46,126 52,122') + e(44,116,3,2,0,'currentColor'),  # 6 göz, ağız
], adimlar=[[3], [4], [5], [6], [2, 1, 0]])

KELAYNAK = C([
    p('M14,192 C24,164 90,160 118,174 C150,162 188,170 194,192 Z'),  # 0 kaya
    cizgi('M96,144 L90,170 M110,144 L114,168'),  # 1 bacaklar
    e(112,118,44,28,-15),  # 2 gövde
    p('M142,104 L188,120 L150,130 Z'),  # 3 kanat ucu
    p('M86,106 C72,100 66,80 72,64 L90,70 C88,84 94,96 102,100 Z') + cizgi('M76,90 l-8,6 M80,98 l-6,8 M88,102 l-2,9'),  # 4 tüylü boyun
    c(78,56,14),  # 5 baş
    p('M66,54 C42,58 28,76 22,100 C32,82 46,68 68,64 Z'),  # 6 kıvrık gaga
    nokta(80,52,3) + cizgi('M88,48 l10,-8 M90,54 l12,-4'),  # 7 göz, tepe tüyleri
])

BALIKCIL = C([
    deniz(172,4),  # 0 su
    cizgi('M112,126 L112,178 M112,150 L126,140 L114,132'),  # 1 bacaklar (biri büküklü)
    e(118,110,36,20,-20),  # 2 gövde
    p('M142,100 L186,130 L144,120 Z'),  # 3 kuyruk tüyü
    p('M94,106 C70,96 88,70 74,56 L86,50 C100,66 84,88 104,98 Z'),  # 4 S boyun
    e(76,44,15,10),  # 5 baş
    p('M64,40 L20,50 L64,48 Z') + nokta(80,42,3) + cizgi('M88,38 L110,30'),  # 6 gaga, göz, tepe tüyü
    g(40,160, e(0,0,10,5) + p('M10,0 L18,-6 L18,6 Z')),  # 7 balık
])

ORANGUTAN = C([
    r(4,18,192,12,6),  # 0 dal
    ayna(p('M52,32 C38,60 42,92 62,112 L76,100 C62,84 58,60 66,32 Z')),  # 1 uzun kollar
    ayna(e(59,28,12,8)),  # 2 eller
    e(100,130,40,44),  # 3 gövde
    ayna(e(78,176,16,10)),  # 4 ayaklar
    ayna(c(68,78,8)),  # 5 kulaklar
    c(100,78,30),  # 6 baş
    e(100,88,20,15) + ayna(nokta(90,72,3.5)) + cizgi('M92,92 Q100,98 108,92') + ayna(nokta(96,84,1.5)),  # 7 yüz
], adimlar=[[0], [6, 5], [7], [3], [1, 2], [4]])

ARI_KUSU = C([
    cizgi('M10,146 C60,134 140,140 190,132') + cizgi('M104,126 L102,140 M116,126 L118,138'),  # 0 dal, ayaklar
    p('M126,116 L184,166 L174,172 L118,128 Z'),  # 1 uzun kuyruk
    e(112,110,30,20,25),  # 2 gövde
    p('M100,104 C112,96 134,104 138,124 C122,122 108,116 100,104 Z'),  # 3 kanat
    c(78,82,18),  # 4 baş
    p('M62,80 L26,90 L62,88 Z') + p('M66,74 L94,78 L94,84 L64,82 Z'),  # 5 gaga, göz bandı
    nokta(78,78,3) + cizgi('M70,96 Q80,104 92,96'),  # 6 göz, gerdan
    g(22,98, e(0,0,8,5) + e(-3,-7,4,5,-30) + e(3,-7,4,5,30) + cizgi('M-2,-4 L-2,4 M2,-4 L2,4')),  # 7 gagadaki arı
])

JAGUAR = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    p('M162,104 C190,100 196,132 186,152 C184,134 176,120 158,116 Z'),  # 1 kuyruk
    r(54,120,14,66,6) + r(74,124,14,62,6) + r(128,124,14,62,6) + r(148,120,14,66,6),  # 2 bacaklar
    e(108,112,58,28),  # 3 gövde
    c(34,62,8) + c(60,58,8),  # 4 kulaklar
    c(46,84,26),  # 5 baş
    e(38,96,12,9) + p('M32,90 L44,90 L38,96 Z','currentColor') + nokta(40,78,3.5) + nokta(56,78,3.5),  # 6 yüz
    ''.join(c(x, y, 6) + nokta(x, y, 2) for x, y in [(90,100),(116,96),(140,104),(104,124),(132,126),(156,114),(78,120)]),  # 7 benekler
], adimlar=[[3], [5, 4], [6], [2], [1, 0], [7]])

BUZAGI = C([
    cizgi('M0,186 L200,186'),  # 0 yer
    cizgi('M154,112 C162,122 162,140 158,152') + e(158,156,4,6),  # 1 kuyruk
    r(68,134,12,52,4) + r(88,138,12,48,4) + r(128,138,12,48,4) + r(148,134,12,52,4),  # 2 bacaklar
    e(110,116,48,28),  # 3 gövde
    p('M98,98 C112,90 128,102 122,118 C112,124 98,116 98,98 Z') + p('M134,118 C144,110 156,116 152,130 C144,134 134,130 134,118 Z'),  # 4 lekeler
    e(38,74,11,6,-30) + e(86,74,11,6,30),  # 5 kulaklar
    e(62,86,22,24),  # 6 baş
    e(62,102,16,10) + nokta(54,82,3) + nokta(70,82,3) + nokta(56,102,2) + nokta(68,102,2) + c(62,122,5) + cizgi('M48,114 Q62,122 76,114'),  # 7 yüz, çan
], adimlar=[[3], [6, 5], [7], [2], [4, 1, 0]])

TAY = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M152,96 C168,100 172,116 168,128 C162,118 156,110 148,106 Z'),  # 1 kuyruk
    r(88,110,9,78,4) + r(102,112,9,76,4) + r(134,112,9,76,4) + r(148,110,9,78,4),  # 2 uzun bacaklar
    e(120,102,38,20),  # 3 gövde
    p('M92,100 L74,54 L94,46 L108,96 Z'),  # 4 boyun
    e(70,54,13,24,60),  # 5 baş
    p('M80,40 L84,24 L90,40 Z') + cizgi('M92,48 L100,62 M96,56 L106,72 M100,66 L110,84'),  # 6 kulak, yele
    nokta(76,46,3) + nokta(52,62,2),  # 7 göz, burun
], adimlar=[[3], [4, 5], [6, 7], [2], [1, 0]])

KUS_YUVASI = C([
    cizgi('M0,152 C60,140 140,150 200,138'),  # 0 dal
    e(58,118,16,20) + e(80,114,16,20) + e(102,120,15,18),  # 1 yumurtalar
    p('M16,118 C16,168 144,168 144,118 Z') + cizgi('M26,134 C60,144 100,144 134,134 M32,148 C60,156 100,156 128,148'),  # 2 yuva
    cizgi('M162,126 L160,142 M172,126 L172,142'),  # 3 ayaklar
    e(168,112,22,15),  # 4 anne kuş
    p('M182,104 L196,94 L196,116 Z') + p('M162,106 C172,98 186,104 184,116 Z'),  # 5 kuyruk, kanat
    c(150,96,12) + p('M138,94 L126,98 L138,100 Z') + nokta(148,92,2.5),  # 6 baş, gaga
])

KOPEK_YAVRUSU = C([
    cizgi('M0,182 L200,182'),  # 0 yer
    p('M156,148 C172,132 184,136 180,144 C176,152 166,156 156,160 Z'),  # 1 kuyruk
    e(120,156,46,22),  # 2 yatan gövde
    e(88,176,16,8) + e(120,178,14,7),  # 3 patiler
    c(66,118,30),  # 4 baş
    e(40,126,10,22,15) + e(92,126,10,22,-15),  # 5 sarkık kulaklar
    e(66,132,12,9) + e(66,126,5,3.5,0,'currentColor') + nokta(56,112,4) + nokta(76,112,4) + cizgi('M60,138 Q66,142 72,138'),  # 6 yüz
    c(22,166,14) + cizgi('M10,160 C18,166 28,166 36,160'),  # 7 top
], adimlar=[[4], [5, 6], [2], [3], [1, 7, 0]])

# ================= Kış =================

PENGUEN_YAVRUSU = C([
    r(0,168,200,26,2),  # 0 buz
    ayna(e(80,168,14,7)),  # 1 ayaklar
    dalgali(100,116,52,16,5),  # 2 tüylü gövde
    ayna(e(48,128,10,26,20)),  # 3 kanatçıklar
    e(100,104,30,26),  # 4 yüz maskesi
    ayna(nokta(88,98,4)) + p('M94,110 L106,110 L100,118 Z'),  # 5 göz, gaga
    _kar((24,30), (176,40), (150,16)),  # 6 kar taneleri
], adimlar=[[2], [4], [5], [3], [1, 0, 6]])

KARDA_CADIR = C([
    p('M0,168 C60,160 140,160 200,168 L200,196 L0,196 Z'),  # 0 kar
    p('M30,168 L100,50 L170,168 Z'),  # 1 çadır
    p('M100,64 L80,168 L120,168 Z'),  # 2 kapı aralığı
    ayna(cizgi('M100,50 L88,30')),  # 3 çapraz direkler
    ayna(cizgi('M44,146 L14,176')),  # 4 ipler
    c(100,150,8) + r(96,138,8,4,1),  # 5 fener
    ayna(_kar((30,40), (60,22), (20,100))),  # 6 kar taneleri
])

BUZ_HEYKELI = C([
    r(50,162,100,30,4),  # 0 kaide
    p('M40,152 C40,122 70,112 100,120 C130,112 166,114 168,98 C186,122 170,156 120,158 L60,158 C48,158 40,156 40,152 Z'),  # 1 kuğu gövdesi
    p('M70,126 C50,102 56,62 76,52 C92,46 100,62 90,68 C78,74 72,92 86,120 Z'),  # 2 boyun
    p('M78,54 L58,60 L78,64 Z') + nokta(84,58,3),  # 3 gaga, göz
    p('M104,124 C120,102 150,98 162,106 C150,120 126,128 104,124 Z'),  # 4 kanat
    cizgi('M30,30 l0,12 M24,36 l12,0 M150,40 l0,12 M144,46 l12,0 M176,20 l0,10 M171,25 l10,0'),  # 5 parıltılar
])

KAYAKCI_COCUK = C([
    p('M0,118 L200,186 L200,196 L0,196 Z'),  # 0 yamaç
    rr(36,148,128,6,3,19),  # 1 kayaklar
    e(92,150,9,5) + e(110,156,9,5),  # 2 botlar
    r(86,112,11,38,4) + r(104,116,11,38,4),  # 3 bacaklar
    r(78,70,44,50,12),  # 4 mont
    c(100,52,17) + p('M83,48 C83,28 117,28 117,48 Z') + c(100,28,6),  # 5 baş, bere
    ayna(nokta(94,54,2.5)) + cizgi('M95,60 Q100,64 105,60') + r(82,68,36,8,4) + p('M112,70 L132,82 L128,88 L110,76 Z'),  # 6 yüz, atkı
    cizgi('M80,90 L58,156 M120,90 L140,168'),  # 7 kayak sopaları
])

ATKILI_ZURAFA = C([
    p('M80,196 L94,84 L122,84 L136,196 Z'),  # 0 boyun
    ''.join(p(f'M{x},{y} l10,-4 l6,8 l-6,8 l-10,-2 Z') for x, y in [(98,140),(114,160),(96,176),(116,186)]),  # 1 lekeler
    cizgi('M96,40 L92,20 M120,40 L124,20') + c(92,18,5) + c(124,18,5),  # 2 boynuzlar
    e(78,52,14,6,-20) + e(138,52,14,6,20),  # 3 kulaklar
    e(108,64,30,26),  # 4 baş
    e(108,80,20,12) + nokta(102,80,2) + nokta(114,80,2) + nokta(98,58,3.5) + nokta(118,58,3.5),  # 5 yüz
    r(82,100,54,18,6) + p('M118,114 L126,158 L140,154 L130,112 Z') + cizgi('M126,158 l-2,8 M133,156 l0,8 M140,154 l2,8'),  # 6 atkı
    _kar((30,30), (40,120), (170,90), (160,160), (24,170)),  # 7 kar taneleri
])

KARLI_AMBAR = C([
    p('M0,176 C60,168 140,168 200,176 L200,196 L0,196 Z'),  # 0 kar
    p('M36,176 L36,90 L100,46 L164,90 L164,176 Z'),  # 1 ambar
    p('M28,94 L100,40 L172,94 L164,100 L100,54 L36,100 Z'),  # 2 karlı çatı
    r(72,120,56,56,2) + cizgi('M72,120 L128,176 M128,120 L72,176 M100,120 L100,176'),  # 3 büyük kapı
    r(88,72,24,24,2) + cizgi('M88,84 L112,84'),  # 4 saman penceresi
    ayna(r(46,116,16,16,2)),  # 5 yan pencereler
    ayna(_kar((20,30), (60,20), (14,120))),  # 6 kar taneleri
])

KARLI_SALINCAK = C([
    p('M0,174 C60,166 140,166 200,174 L200,196 L0,196 Z'),  # 0 kar
    cizgi('M30,176 L56,40 L82,176 M118,176 L144,40 L170,176') + r(50,34,100,10,4),  # 1 salıncak çerçevesi
    cizgi('M86,44 L86,130 M114,44 L114,130') + r(78,128,44,8,3),  # 2 ipler, oturak
    p('M80,128 C82,112 118,112 120,128 Z'),  # 3 oturaktaki kar
    p('M50,36 C60,26 140,26 150,36 Z'),  # 4 kirişteki kar
    g(150,160, e(0,0,10,7) + c(-9,-6,5) + p('M-14,-6 L-20,-4 L-14,-2 Z') + nokta(-9,-7,1.5)),  # 5 kardaki kuş
    _kar((20,60), (180,70), (100,90)),  # 6 kar taneleri
])

TELDEKI_KUSLAR = C([
    cizgi('M24,196 L24,30 M176,196 L176,30') + r(14,30,20,8,2) + r(166,30,20,8,2),  # 0 direkler
    cizgi('M24,60 C70,90 130,90 176,60'),  # 1 tel
    p('M24,58 C70,86 130,86 176,58 L176,52 C130,80 70,80 24,52 Z'),  # 2 teldeki kar
    ''.join(g(x, y, e(0,0,13,11) + c(-2,-14,8) + p('M-10,-14 L-16,-12 L-10,-10 Z') + nokta(-4,-15,1.5)
              + p('M10,-2 L20,4 L10,6 Z'), s) for x, y, s in [(60,64,1.4), (100,72,1.5), (140,64,1.4)]),  # 3 kuşlar
    _kar((50,130), (100,150), (150,124), (80,176), (130,180)),  # 6 kar taneleri
])

KIZAKLI_KEDI = C([
    p('M0,168 C60,160 140,166 200,160 L200,196 L0,196 Z'),  # 0 kar
    cizgi('M30,150 L150,150 C170,150 176,136 166,130') + cizgi('M50,140 L50,150 M130,140 L130,150') + r(40,132,104,10,3),  # 1 kızak
    p('M60,132 C40,120 28,98 40,92 C46,104 56,116 70,124 Z'),  # 2 kuyruk
    e(96,112,36,26),  # 3 gövde
    cokgen([(110,64),(112,40),(124,58)]) + cokgen([(140,62),(148,40),(152,64)]),  # 4 kulaklar
    c(132,76,24),  # 5 baş
    nokta(124,74,3.5) + nokta(142,74,3.5) + p('M130,82 L136,82 L133,86 Z','currentColor') + cizgi('M120,84 L102,82 M146,84 L162,82'),  # 6 yüz
    r(108,96,44,10,5) + p('M110,100 L80,88 L82,98 L108,106 Z'),  # 7 uçuşan atkı
])

KARDAN_KIRPI = C([
    p('M0,174 C60,166 140,166 200,174 L200,196 L0,196 Z'),  # 0 kar
    ''.join(ucgen(x, y, 8, 18) for x, y in [(60,112),(78,98),(98,92),(118,94),(138,104),(154,118),(166,134)]),  # 1 dal dikenler
    e(110,144,62,34),  # 2 kardan gövde
    p('M50,150 L22,150 L50,136 Z') + nokta(22,150,3),  # 3 burun
    nokta(62,138,4) + cizgi('M40,156 Q50,162 58,156'),  # 4 göz, ağız
    e(80,176,10,6) + e(140,176,10,6),  # 5 ayaklar
    _kar((30,40), (100,30), (170,60)),  # 6 kar taneleri
])

# ================= Taşıtlar =================

SUT_KAMYONU = C([
    cizgi('M0,178 L200,178'),  # 0 yol
    r(10,96,130,54,26),  # 1 süt tankı
    p('M34,110 C44,100 60,108 54,122 C46,128 34,124 34,110 Z') + p('M84,124 C94,114 110,122 104,136 C96,140 84,136 84,124 Z') + p('M110,104 C118,100 128,106 124,114 C118,118 110,114 110,104 Z'),  # 2 inek lekeleri
    r(140,100,50,58,8) + r(150,108,30,22,3),  # 3 kabin, cam
    r(10,148,182,12,3),  # 4 şasi
    _teker(40,166,14) + _teker(100,166,14) + _teker(166,166,14),  # 5 tekerler
    r(58,72,20,24,3) + r(62,66,12,8,2),  # 6 tank üstünde süt şişesi
])

BISIKLET_TAKSI = C([
    cizgi('M0,182 L200,182'),  # 0 yol
    _teker(40,156,24) + _teker(150,160,20) + _teker(186,160,8),  # 1 tekerler
    cizgi('M40,156 L74,118 L104,156 M74,118 L66,100 M58,100 L74,100 M74,118 L40,156'),  # 2 bisiklet kadrosu
    r(96,126,90,20,6) + r(108,104,60,24,4),  # 3 yolcu koltuğu
    p('M100,104 C100,40 196,40 196,104 Z') + cizgi('M106,104 L106,128 M190,104 L190,128'),  # 4 tente
    c(76,62,12) + r(66,74,20,30,6) + cizgi('M72,104 L64,130 M82,104 L90,132'),  # 5 sürücü
    cizgi('M80,82 L62,98'),  # 6 kol
])

DENIZ_OTOBUSU = C([
    deniz(160,5),  # 0 deniz
    p('M10,130 L190,130 L176,162 L24,162 Z'),  # 1 gövde
    r(30,96,140,34,8),  # 2 kabin
    ''.join(r(x, 104, 16, 16, 4) for x in range(40, 160, 22)),  # 3 pencereler
    r(66,76,50,20,4) + r(132,64,10,32,2),  # 4 kaptan köşkü, baca
    ''.join(c(x, 146, 4) for x in (40,70,100,130,160)),  # 5 lomboz
    e(40,30,22,10) + e(170,40,16,8),  # 6 bulutlar
])

GREYDER = C([
    cizgi('M0,182 L200,182'),  # 0 yol
    r(10,110,150,14,4),  # 1 uzun gövde
    r(130,64,56,60,6) + r(140,72,36,26,3),  # 2 kabin, cam
    p('M60,136 L120,136 L112,160 L68,160 Z') + cizgi('M78,124 L72,136 M102,124 L108,136'),  # 3 bıçak
    _teker(26,156,20) + _teker(150,156,22) + _teker(186,156,10),  # 4 tekerler
    r(6,96,30,16,3) + r(186,98,10,16,2),  # 5 ön ağırlık, arka lamba
    c(158,52,6) + cizgi('M158,58 L158,64'),  # 6 döner lamba
])

BUHARLI_LOKOMOTIF = C([
    cizgi('M0,184 L200,184') + cizgi('M0,190 L200,190'),  # 0 ray
    r(30,96,110,52,26),  # 1 kazan
    r(136,70,52,80,4) + r(146,82,30,24,3) + r(130,62,64,10,3),  # 2 kabin
    r(50,60,18,36,3) + p('M44,60 L74,60 L70,52 L48,52 Z'),  # 3 baca
    c(70,34,12) + c(92,22,14) + c(120,16,10),  # 4 duman
    _teker(60,166,18) + _teker(104,166,18) + _teker(160,168,14) + cizgi('M60,166 L104,166'),  # 5 tekerler, biyel
    p('M30,140 L8,176 L40,176 Z') + c(30,110,8),  # 6 mahmuz, fener
], adimlar=[[1], [2], [3, 4], [5], [6, 0]])

VINCLI_KAMYON = C([
    cizgi('M0,184 L200,184'),  # 0 yol
    r(10,140,180,16,3),  # 1 şasi
    r(140,96,50,46,6) + r(150,104,30,20,3),  # 2 kabin
    r(60,126,40,16,3) + rr(46,72,110,12,4,-32),  # 3 vinç kolu
    cizgi('M140,42 L140,90') + cizgi('M134,90 C134,100 146,100 146,92'),  # 4 halat, kanca
    r(118,100,44,34,3) + cizgi('M118,100 L162,134 M162,100 L118,134'),  # 5 sandık
    _teker(40,162,16) + _teker(80,162,16) + _teker(166,162,16),  # 6 tekerler
])

DONDURMA_TEKNESI = C([
    deniz(164,5),  # 0 deniz
    p('M14,128 L186,128 L168,162 L30,162 Z'),  # 1 tekne
    r(46,84,108,44,4) + r(60,94,80,20,3),  # 2 satış kabini, tezgâh
    p('M40,86 L160,86 L150,70 L50,70 Z') + cizgi('M70,70 L66,86 M90,70 L88,86 M110,70 L112,86 M130,70 L134,86'),  # 3 çizgili tente
    p('M90,70 L100,38 L110,70 Z') + c(100,32,12) + c(92,24,8) + c(108,24,8),  # 4 dondurma tabelası
    cizgi('M30,144 L170,144'),  # 5 bordür
    c(176,30,12),  # 6 güneş
])

POSTA_BISIKLETI = C([
    cizgi('M0,182 L200,182'),  # 0 yol
    _teker(44,154,26) + _teker(156,154,26),  # 1 tekerler
    cizgi('M44,154 L84,108 L128,108 L156,154 M84,108 L100,154 L128,108 M128,108 L124,90 M114,90 L136,90 M84,108 L80,96 M72,96 L90,96'),  # 2 kadro, gidon, sele
    r(128,64,48,34,4) + cizgi('M138,74 L166,74 M138,84 L160,84'),  # 3 ön sepette mektuplar
    r(16,90,56,40,4) + p('M16,90 L44,108 L72,90'),  # 4 arka posta kutusu
    ''.join(r(x, y, 22, 14, 2) + cizgi(f'M{x},{y} L{x + 11},{y + 8} L{x + 22},{y}') for x, y in [(130,30),(96,40)]),  # 5 uçuşan mektuplar
    c(176,30,12),  # 6 güneş
])

ROMORKLU_TRAKTOR = C([
    cizgi('M0,182 L200,182'),  # 0 yol
    r(100,110,94,34,3) + cizgi('M80,138 L100,138'),  # 1 römork
    r(108,84,24,26,3) + r(136,84,24,26,3) + r(164,84,24,26,3) + r(122,58,24,26,3) + r(150,58,24,26,3),  # 2 saman balyaları
    _teker(124,160,14) + _teker(170,160,14),  # 3 römork tekerleri
    r(10,104,70,40,4) + r(38,66,34,40,3) + r(44,74,22,20,2),  # 4 traktör gövdesi, kabin
    _teker(58,152,26) + _teker(20,162,14),  # 5 traktör tekerleri
    r(20,82,8,22,2) + c(26,72,6),  # 6 egzoz, duman
])

CAM_TABANLI_TEKNE = C([
    r(0,90,200,108,2) + cizgi('M0,90 C30,84 50,96 80,90 C110,84 130,96 160,90 C180,86 190,92 200,90'),  # 0 deniz
    p('M20,70 L180,70 L164,100 L36,100 Z'),  # 1 tekne
    r(56,40,88,30,4) + r(66,48,20,14,3) + r(114,48,20,14,3),  # 2 kabin
    r(70,100,60,8,2),  # 3 cam taban
    g(60,140, e(0,0,14,8) + p('M14,0 L24,-8 L24,8 Z') + nokta(-6,-2,2)) + g(140,160, e(0,0,12,7) + p('M-12,0 L-22,-7 L-22,7 Z') + nokta(5,-2,2)),  # 4 balıklar
    p('M90,196 C88,176 96,164 100,150 C104,164 112,176 110,196 Z') + p('M120,196 C120,182 126,174 130,168 C132,178 134,186 132,196 Z'),  # 5 yosunlar
    c(100,128,6) + c(108,116,4),  # 6 kabarcıklar
])

# ================= Meyve ve sebze =================

ZEYTIN_AGACI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M86,188 C92,160 76,140 90,118 C96,108 104,108 110,118 C124,140 108,160 116,188 Z') + cizgi('M96,170 C100,150 92,140 100,124'),  # 1 kıvrık gövde
    e(100,72,80,44),  # 2 taç
    ''.join(e(x, y, 10, 4, a) for x, y, a in [(50,60,-20),(70,90,10),(130,56,20),(150,88,-10),(100,46,0),(90,100,30),(120,100,-30)]),  # 3 yapraklar
    ''.join(e(x, y, 4, 6) for x, y in [(60,76),(84,62),(114,74),(140,70),(74,104),(128,96),(104,60)]),  # 4 zeytinler
    ayna(e(40,188,14,6)),  # 5 çimen
])

DUT_AGACI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    r(88,120,24,68,4) + cizgi('M100,120 L70,96 M100,120 L130,92'),  # 1 gövde, dallar
    c(100,70,64),  # 2 taç
    ''.join(e(x, y, 10, 7, a) for x, y, a in [(56,54,-30),(84,30,10),(130,40,30),(150,80,-20),(70,96,20)]),  # 3 yapraklar
    ''.join(g(x, y, ''.join(c(dx, dy, 3) for dx, dy in [(0,0),(5,0),(-5,0),(0,5),(5,5),(-5,5),(0,10),(0,-5)])) for x, y in [(66,66),(100,56),(124,74),(96,96),(138,100)]),  # 4 dutlar
    r(130,160,40,28,3) + cizgi('M130,170 L170,170'),  # 5 dut kasası
])

KURTLU_ELMA = C([
    p('M100,52 C140,30 190,60 180,120 C172,170 130,186 100,170 C70,186 28,170 20,120 C10,60 60,30 100,52 Z'),  # 0 elma
    cizgi('M100,52 C100,40 104,30 110,22'),  # 1 sap
    p('M108,34 C120,18 146,20 150,30 C136,40 120,42 108,34 Z'),  # 2 yaprak
    c(132,104,22),  # 3 delik
    c(130,94,16) + p('M118,104 C118,124 146,124 146,104 Z'),  # 4 kurt
    nokta(124,92,2.5) + nokta(136,92,2.5) + cizgi('M124,100 Q130,104 136,100') + r(120,76,22,6,2) + r(126,66,10,12,2),  # 5 yüz, şapka
    e(54,84,10,16,-20),  # 6 parlama
])

BOSTAN_KORKULUGU = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    r(96,90,8,98,2) + r(30,90,140,8,3),  # 1 direk, kollar
    p('M66,90 L134,90 L142,150 L58,150 Z') + ayna(r(76,104,8,8,1)),  # 2 gömlek, yamalar
    ayna(cizgi('M30,94 l-10,-6 M30,94 l-12,2 M30,94 l-8,10')),  # 3 saman eller
    c(100,64,24),  # 4 baş
    p('M66,46 L134,46 L124,40 L114,14 L86,14 L76,40 Z'),  # 5 şapka
    ayna(nokta(92,62,3)) + cizgi('M90,74 Q100,80 110,74'),  # 6 yüz
    ayna(e(40,176,18,12) + cizgi('M40,164 l2,-6')),  # 7 kabaklar
])

KARPUZ_TARLASI = C([
    cizgi('M0,110 C60,104 140,108 200,100'),  # 0 ufuk
    cizgi('M0,170 C40,150 60,190 100,166 C140,146 160,186 200,160'),  # 1 asma
    ''.join(e(x, y, 30, 20) for x, y in [(44,150),(130,140),(90,170)]),  # 2 karpuzlar
    ''.join(cizgi(f'M{x - 18},{y - 8} C{x - 6},{y - 16} {x + 6},{y + 16} {x + 18},{y + 8}') for x, y in [(44,150),(130,140),(90,170)]),  # 3 çizgiler
    ''.join(e(x, y, 10, 5, a) for x, y, a in [(160,170,20),(20,176,-20),(176,130,-30)]),  # 4 yapraklar
    c(160,50,22),  # 5 güneş
    e(60,40,24,10),  # 6 bulut
])

PATATES_CUVALI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M50,60 C40,100 40,160 56,188 L144,188 C160,160 160,100 150,60 Z'),  # 1 çuval
    ayna(p('M50,60 L66,40 L80,60 Z')),  # 2 çuval kulakları
    r(76,52,48,10,4),  # 3 bağ ipi
    r(70,110,60,36,4) + cizgi('M80,124 L120,124 M80,134 L112,134'),  # 4 etiket
    ayna(e(30,178,16,10,-10)),  # 5 dökülen patatesler
    ayna(nokta(24,176,1.5) + nokta(34,180,1.5)),  # 6 patates gözleri
])

PORTAKAL_DILIMLERI = C([
    e(100,160,92,26),  # 0 tabak
    c(64,112,36),  # 1 bütün portakal
    cizgi('M64,76 L66,66') + e(76,66,10,5,-20),  # 2 sap, yaprak
    c(138,140,30) + c(138,140,24),  # 3 yarım portakal
    ''.join(cizgi(f'M138,140 L{138 + 24 * x},{140 + 24 * y}') for x, y in [(1,0),(0.5,0.87),(-0.5,0.87),(-1,0),(-0.5,-0.87),(0.5,-0.87)]),  # 4 dilim çizgileri
    p('M150,96 C160,70 194,80 186,104 Z') + p('M10,150 C10,120 46,122 44,150 Z'),  # 5 kesik dilimler
    nokta(54,104,1.5) + nokta(70,118,1.5) + nokta(62,124,1.5),  # 6 kabuk gözenekleri
])

MUZ_AGACI = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    p('M90,188 C94,140 94,110 96,80 L108,80 C110,110 110,140 114,188 Z') + cizgi('M96,120 L110,124 M94,150 L112,154'),  # 1 gövde
    p('M100,80 C60,40 20,50 8,70 C40,70 70,72 100,84 Z') + p('M104,80 C140,30 180,40 194,60 C160,64 130,72 104,86 Z'),  # 2 yan yapraklar
    p('M100,80 C90,40 100,14 112,6 C110,30 108,56 104,84 Z'),  # 3 tepe yaprağı
    ''.join(p(f'M{x},{y} C{x - 6},{y + 14} {x - 2},{y + 26} {x + 8},{y + 30} C{x + 4},{y + 20} {x + 4},{y + 10} {x + 6},{y} Z')
            for x, y in [(116,96),(124,98),(132,96),(120,116),(130,118)]),  # 4 muz salkımı
    cizgi('M120,90 L120,96') + e(128,154,8,14),  # 5 salkım sapı, muz çiçeği
])

HAVUC_DEMETI = C([
    ''.join(p(f'M{x},{y} C{x + 16},{y + 4} {x + 6},{y + 70} {x + 2},{y + 110} C{x - 6},{y + 70} {x - 16},{y + 4} {x},{y} Z')
            for x, y in [(70,80),(100,74),(130,80)]),  # 0 havuçlar
    ''.join(cizgi(f'M{x - 8},{y} l6,2 M{x + 6},{y + 20} l-6,2 M{x - 6},{y + 40} l6,2') for x, y in [(70,100),(100,94),(130,100)]),  # 1 havuç çizgileri
    ''.join(p(f'M{x},{y} C{x - 20},{y - 30} {x - 14},{y - 60} {x - 4},{y - 70} C{x - 2},{y - 40} {x},{y - 20} {x + 2},{y} Z')
            for x, y in [(66,82),(96,76),(126,82)]) + ''.join(p(f'M{x},{y} C{x + 18},{y - 30} {x + 22},{y - 50} {x + 14},{y - 64} C{x + 8},{y - 40} {x + 4},{y - 20} {x},{y} Z') for x, y in [(74,82),(104,76),(134,82)]),  # 2 yeşillikler
    r(56,96,90,14,6),  # 3 kurdele
    p('M100,104 C80,120 70,130 74,140 C88,132 96,120 100,108 Z') + p('M100,104 C120,120 130,130 126,140 C112,132 104,120 100,108 Z'),  # 4 fiyonk uçları
    cizgi('M0,192 L200,192'),  # 5 masa
])

MANTAR_SEPETI = C([
    cizgi('M10,188 L190,188'),  # 0 masa
    cizgi('M40,96 C40,12 160,12 160,96'),  # 1 kulp
    ayna(r(62,74,14,30,6)) + r(93,70,14,34,6),  # 2 mantar sapları
    ayna(p('M46,80 C46,52 92,52 92,80 Z')) + p('M76,72 C76,40 124,40 124,72 Z'),  # 3 mantar şapkaları
    ayna(c(60,68,4) + c(76,62,3)) + c(100,52,4),  # 4 benekler
    p('M28,96 L172,96 L156,184 L44,184 Z'),  # 5 sepet
    cizgi('M34,118 L166,118 M38,140 L162,140 M42,162 L158,162') + ''.join(cizgi(f'M{x},96 L{x + (100 - x) * 0.1},184') for x in (60,80,100,120,140)),  # 6 örgü
])

# ================= Dinozorlar =================

MADENCI_DINOZOR = C([
    p('M0,196 L0,10 L200,10 L200,196 L180,196 L180,30 L20,30 L20,196 Z'),  # 0 maden tüneli
    *_d(16,40,0.72, ek_sonra=[p('M112,50 C112,30 156,30 156,50 Z') + r(106,48,56,6,2) + c(134,36,6) + cizgi('M140,36 L170,26 M140,38 L172,40'),  # baret, lamba
                             cizgi('M126,140 L146,96') + p('M126,90 C140,84 160,92 166,104 C152,98 140,96 130,100 Z')]),  # 1–8 dinozor, kazma
    r(130,150,50,26,3) + _teker(142,180,7) + _teker(168,180,7) + ''.join(c(x, 146, 8) for x in (142,158,170)),  # 9 kömür arabası
])

PINPONGCU_DINOZOR = C([
    r(96,136,100,12,2) + cizgi('M110,148 L110,190 M182,148 L182,190') + r(144,120,4,16,1) + cizgi('M144,120 L148,120'),  # 0 masa, file
    *_d(-6,26,0.72, ek_sonra=[c(150,128,12) + rr(140,140,6,16,2,-30)]),  # 1–7 dinozor, raket
    c(176,70,6) + cizgi('M168,76 C160,86 150,90 140,94'),  # 8 top
    r(0,190,200,6,2),  # 9 zemin
])

BOWLINGCI_DINOZOR = C([
    r(0,176,200,8,2),  # 0 pist
    *_d(-10,44,0.72, True, ek_sonra=[c(70,138,14) + nokta(64,134,2) + nokta(72,132,2)]),  # 1–7 dinozor, top
    ''.join(p(f'M{x},176 C{x - 8},160 {x - 6},146 {x - 2},140 C{x - 6},132 {x - 4},122 {x},122 C{x + 4},122 {x + 6},132 {x + 2},140 C{x + 6},146 {x + 8},160 {x},176 Z') + cizgi(f'M{x - 4},136 L{x + 4},136')
            for x in (36,56,76)) + ''.join(p(f'M{x},150 C{x - 6},140 {x - 5},130 {x - 2},126 C{x - 5},120 {x - 3},112 {x},112 C{x + 3},112 {x + 5},120 {x + 2},126 C{x + 5},130 {x + 6},140 {x},150 Z') for x in (46,66)),  # 8 labutlar
])

KUNDURACI_DINOZOR = C([
    r(110,130,86,10,2) + cizgi('M120,140 L120,190 M186,140 L186,190'),  # 0 tezgâh
    p('M126,130 C126,110 140,108 146,112 L150,122 C164,120 184,122 186,130 Z'),  # 1 tezgâhtaki ayakkabı
    *_d(0,30,0.7, ek_sonra=[cizgi('M124,138 L160,104') + r(152,92,22,12,2)]),  # 2–8 dinozor, çekiç
    r(10,10,60,40,4) + p('M20,40 C20,28 30,26 34,28 L36,32 C46,30 58,32 60,40 Z'),  # 9 tabela
    r(0,190,200,6,2),  # 10 zemin
])

FLUTCU_DINOZOR = C([
    r(0,190,200,6,2),  # 0 sahne
    *_d(-2,40,0.74, ek_sonra=[rr(120,82,80,7,3,8) + ''.join(nokta(x, 87 + (x - 130) * 0.14, 1.8) for x in (150,162,174,186)), e(128,104,7,10)]),  # 1–8 dinozor, flüt, el
    cizgi('M166,40 l0,-16 l12,4 M166,40 a5,4 0 1 1 -1,0 M186,60 l0,-16 l10,4 M186,60 a5,4 0 1 1 -1,0'),  # 9 notalar
])

ORKESTRA_SEFI_DINOZOR = C([
    r(0,190,200,6,2),  # 0 sahne
    r(130,140,56,8,2) + cizgi('M158,148 L158,190 M144,190 L172,190') + rr(132,104,52,36,2,-10),  # 1 nota sehpası
    cizgi('M140,116 L176,110 M140,124 L170,118'),  # 2 notalar sayfada
    *_d(-2,30,0.74, ek_sonra=[cizgi('M124,126 L168,70') + p('M112,82 L144,82 L128,98 Z')]),  # 3–9 dinozor, baton, papyon
    cizgi('M36,30 l0,-16 l12,4 M36,30 a5,4 0 1 1 -1,0'),  # 10 nota
])

REHBER_DINOZOR = C([
    r(140,40,40,150,2) + p('M136,40 L160,8 L184,40 Z') + c(160,64,12) + r(150,140,20,50,2),  # 0 saat kulesi
    cizgi('M160,64 L160,56 M160,64 L166,66'),  # 1 saat kolları
    *_d(0,40,0.7, ek_sonra=[cizgi('M126,140 L126,30') + p('M126,30 L160,38 L126,48 Z'), r(112,46,44,6,3)]),  # 2–9 dinozor, rehber bayrağı, kep
    r(0,190,200,6,2),  # 10 zemin
])

CAMBAZ_DINOZOR = C([
    cizgi('M14,196 L14,80 M186,196 L186,80') + r(6,74,16,8,2) + r(178,74,16,8,2),  # 0 direkler
    cizgi('M14,80 L186,80') ,  # 1 ip  (dinozor ipte duruyor)
    *_d(34,-14,0.6, ek_sonra=[cizgi('M20,120 L196,150')]),  # 2–8 dinozor, denge sopası
    ''.join(c(x, y, 4) for x, y in [(30,30),(60,16),(150,20),(176,40)]),  # 9 sirk ışıkları
    e(100,180,70,14),  # 10 güvenlik ağı
])

MUHABIR_DINOZOR = C([
    cizgi('M44,120 L24,190 M44,120 L64,190 M44,120 L44,190') + r(20,92,44,30,4) + c(70,106,10) + r(28,82,16,10,2),  # 0 sehpadaki kamera
    *_d(2,36,0.72, True, ek_sonra=[cizgi('M78,140 L60,104') + e(58,98,8,11) + r(52,108,12,6,2)]),  # 1–7 dinozor, mikrofon
    r(0,190,200,6,2),  # 8 zemin
])

CILINGIR_DINOZOR = C([
    r(130,40,64,150,4) + c(144,120,5) + r(140,130,8,14,2),  # 0 kapı, kilit
    r(140,52,44,40,3) + r(140,100,44,4,1),  # 1 kapı pervazı
    *_d(0,40,0.72, ek_sonra=[c(150,128,12) + c(150,128,5) + r(162,124,30,8,2) + r(184,132,4,8,1) + r(176,132,4,6,1)]),  # 2–8 dinozor, kocaman anahtar
    r(0,190,200,6,2),  # 9 zemin
])

# ================= Çiçekler =================

SIKLAMEN = C([
    p('M60,150 L140,150 L130,192 L70,192 Z') + r(54,140,92,14,3),  # 0 saksı
    ''.join(p(f'M{x},{y} C{x - 22},{y - 22} {x - 4},{y - 32} {x},{y - 16} C{x + 4},{y - 32} {x + 22},{y - 22} {x},{y} Z') for x, y in [(70,148),(100,150),(130,148),(84,132),(118,132)]),  # 1 kalp yapraklar
    cizgi('M100,140 C96,110 84,80 70,64 M100,140 C104,110 116,76 132,60 M100,140 C100,100 100,70 100,48'),  # 2 saplar
    ''.join(g(x, y, p('M0,0 C-14,-10 -16,-30 -8,-36 C-4,-24 0,-12 0,0 Z') + p('M0,0 C14,-10 16,-30 8,-36 C4,-24 0,-12 0,0 Z') + p('M0,0 C-4,-16 4,-16 0,0 Z') + cizgi('M-4,4 L4,4'), 1, a)
            for x, y, a in [(70,64,-20),(100,48,0),(132,60,20)]),  # 3 ters çiçekler
    ayna(cizgi('M76,170 L124,170')),  # 4 saksı çizgisi
], adimlar=[[0], [1], [2], [3], [4]])

ORMAN_GULU = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    p('M16,190 C10,130 40,80 100,80 C160,80 190,130 184,190 Z'),  # 1 çalı
    ''.join(e(x, y, 14, 6, a) for x, y, a in [(40,150,-30),(160,150,30),(70,170,10),(130,170,-10),(100,140,0),(30,110,-50),(170,110,50)]),  # 2 yapraklar
    ''.join(g(x, y, ''.join(g(0, 0, e(0, -9, 6, 9), 1, a2) for a2 in range(0, 360, 72)) + c(0, 0, 3)) for x, y in [(60,110),(100,96),(140,110)]),  # 3 çiçek kümeleri (orta)
    ''.join(g(x, y, ''.join(g(0, 0, e(0, -7, 5, 7), 1, a2) for a2 in range(0, 360, 72)) + c(0, 0, 2.5)) for x, y in [(80,122),(120,122),(42,130),(158,130)]),  # 4 küçük kümeler
    e(40,30,22,10) + c(166,34,14),  # 5 bulut, güneş
])

AMARILIS = C([
    p('M70,160 L130,160 L122,194 L78,194 Z') + r(64,150,72,12,3),  # 0 saksı
    e(100,146,16,10),  # 1 soğan
    ayna(p('M96,140 C80,110 60,90 46,84 C64,96 80,120 92,142 Z')),  # 2 yapraklar
    r(96,60,8,84,3),  # 3 uzun sap
    ayna(p('M100,62 L64,40 C60,52 62,62 70,70 Z')) + p('M100,62 L84,24 C96,18 108,18 116,24 Z'),  # 4 boru çiçekler
    ayna(cizgi('M92,56 L74,50 M94,52 L80,40')) + c(100,62,6),  # 5 erkek organlar, çiçek merkezi
])

CICEKLI_KAPI = C([
    r(20,186,160,8,2),  # 0 basamak
    r(40,30,120,156,4),  # 1 duvar kemeri
    p('M60,186 L60,80 C60,40 140,40 140,80 L140,186 Z'),  # 2 kapı
    cizgi('M100,46 L100,186') + ayna(c(92,120,4)),  # 3 kapı ortası, kulplar
    c(100,82,20) + c(100,82,12),  # 4 çelenk
    ''.join(cicek5(100 + 16 * x, 82 + 16 * y, 0.45) for x, y in [(0,-1),(0.87,-0.5),(0.87,0.5),(0,1),(-0.87,0.5),(-0.87,-0.5)]),  # 5 çelenk çiçekleri
    ayna(p('M14,150 L40,150 L36,186 L18,186 Z') + cicek5(20,136,0.6) + cicek5(34,130,0.6)),  # 6 saksılar
])

CICEKLI_CESME = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    e(100,172,80,16) + r(20,150,160,22,4),  # 1 havuz
    r(90,96,20,56,3),  # 2 ayak
    e(100,96,50,10) + p('M50,96 C60,112 140,112 150,96 Z'),  # 3 üst çanak
    r(94,58,12,38,3) + c(100,52,8),  # 4 fıskiye
    ayna(cizgi('M96,48 C80,40 70,60 64,96 M92,54 C84,56 80,70 78,96')),  # 5 su
    ayna(cicek5(34,146,0.7) + cicek5(56,146,0.6) + cicek5(12,180,0.6)),  # 6 çiçekler
])

CICEKLI_BANK = C([
    cizgi('M0,188 L200,188'),  # 0 yer
    r(30,120,120,10,3) + r(30,90,120,10,3) + r(30,104,120,10,3),  # 1 bank tahtaları
    cizgi('M40,130 L36,188 M140,130 L144,188 M40,90 L40,130 M140,90 L140,130'),  # 2 bank ayakları
    r(170,40,8,148,2) + p('M160,40 L188,40 L182,22 L166,22 Z') + c(174,14,6),  # 3 sokak lambası
    p('M12,160 L40,160 L36,188 L16,188 Z') + p('M150,160 L176,160 L172,188 L154,188 Z'),  # 4 saksılar
    cicek5(20,148,0.7) + cicek5(34,142,0.7) + cicek5(158,148,0.7) + cicek5(170,142,0.7),  # 5 çiçekler
    g(96,78, e(0,0,10,7) + c(-9,-6,5) + p('M-14,-6 L-20,-4 L-14,-2 Z') + nokta(-9,-7,1.5)),  # 6 bankta kuş
])

CICEK_PERISI = C([
    ayna(p('M98,98 C70,60 40,64 42,90 C44,110 72,114 98,104 Z') + p('M98,108 C76,120 60,140 70,150 C82,156 96,130 100,112 Z')),  # 0 kanatlar
    ''.join(p(f'M100,110 C{100 + dx},{130} {100 + dx * 1.4},{160} {100 + dx},{176} C{100 + dx * 0.4},{170} {100 + dx * 0.2},{140} 100,110 Z') for dx in (-34,-14,14,34)),  # 1 yaprak etek
    r(90,96,20,22,6),  # 2 gövde
    cizgi('M94,176 L92,192 M106,176 L108,192'),  # 3 bacaklar
    c(100,76,18) + p('M82,74 C80,54 120,54 118,74 C112,62 88,62 82,74 Z'),  # 4 baş, saç
    ayna(nokta(94,76,2.5)) + cizgi('M95,84 Q100,88 105,84') + ''.join(cicek5(x, 56, 0.4) for x in (88,100,112)),  # 5 yüz, çiçek taç
    cizgi('M112,104 L150,70') + cicek5(152,66,0.8),  # 6 çiçekli değnek
])

CICEK_DUKKANI = C([
    r(20,60,160,130,2),  # 0 dükkân
    p('M14,60 L186,60 L180,36 L20,36 Z') + ''.join(p(f'M{x},60 a10,10 0 0 0 20,0') for x in range(20, 180, 20)),  # 1 tente
    r(76,110,48,80,2) + c(116,150,3),  # 2 kapı
    ayna(r(30,80,40,40,2) + cizgi('M50,80 L50,120')),  # 3 vitrinler
    ayna(p('M32,150 L56,150 L52,188 L36,188 Z') + p('M58,160 L72,160 L70,188 L60,188 Z')),  # 4 kovalar
    ayna(cicek5(38,140,0.6) + cicek5(50,136,0.6) + cicek5(65,150,0.5)),  # 5 kovadaki çiçekler
    r(70,40,60,14,3),  # 6 tabela
])

CICEKLI_YEL_DEGIRMENI = C([
    cizgi('M0,150 C60,144 140,146 200,140'),  # 0 tepe
    p('M80,150 L88,70 L112,70 L120,150 Z') + r(94,120,12,30,2),  # 1 değirmen gövdesi, kapı
    p('M84,72 L100,50 L116,72 Z'),  # 2 çatı
    ''.join(g(100, 64, r(-5, -60, 10, 54, 2) + cizgi('M-5,-50 L5,-50 M-5,-36 L5,-36 M-5,-22 L5,-22'), 1, a) for a in (20,110,200,290)),  # 3 kanatlar
    c(100,64,6),  # 4 göbek
    ''.join(cizgi(f'M{x},196 L{x},172') + p(f'M{x - 7},172 L{x - 7},160 L{x - 3},166 L{x},158 L{x + 3},166 L{x + 7},160 L{x + 7},172 C{x + 7},178 {x - 7},178 {x - 7},172 Z') for x in (16,40,64,136,160,184)),  # 5 lale tarlası
])

CICEKLI_KUYU = C([
    cizgi('M0,190 L200,190'),  # 0 yer
    r(50,124,100,66,4) + cizgi('M50,146 L150,146 M50,168 L150,168 M84,124 L84,146 M116,146 L116,168 M84,168 L84,190 M116,168 L116,190'),  # 1 taş kuyu
    ayna(r(54,60,8,64,2)),  # 2 direkler
    p('M36,64 L100,24 L164,64 Z'),  # 3 çatı
    cizgi('M62,84 L138,84 M100,84 L100,108') + r(88,108,24,18,3),  # 4 makara, kova
    ayna(cicek5(40,178,0.7) + cicek5(24,184,0.6) + cicek5(58,116,0.5)),  # 5 çiçekler
    ayna(cizgi('M62,72 C66,80 60,90 64,100')),  # 6 sarmaşık
])

YENI = {
    'koc': KOC, 'kelaynak': KELAYNAK, 'balikcil': BALIKCIL, 'orangutan': ORANGUTAN, 'ari-kusu': ARI_KUSU,
    'jaguar': JAGUAR, 'buzagi': BUZAGI, 'tay': TAY, 'kus-yuvasi': KUS_YUVASI, 'kopek-yavrusu': KOPEK_YAVRUSU,
    'penguen-yavrusu': PENGUEN_YAVRUSU, 'karda-cadir': KARDA_CADIR, 'buz-heykeli': BUZ_HEYKELI,
    'kayakci-cocuk': KAYAKCI_COCUK, 'atkili-zurafa': ATKILI_ZURAFA, 'karli-ambar': KARLI_AMBAR,
    'karli-salincak': KARLI_SALINCAK, 'teldeki-kuslar': TELDEKI_KUSLAR, 'kizakli-kedi': KIZAKLI_KEDI,
    'kardan-kirpi': KARDAN_KIRPI,
    'sut-kamyonu': SUT_KAMYONU, 'bisiklet-taksi': BISIKLET_TAKSI, 'deniz-otobusu': DENIZ_OTOBUSU, 'greyder': GREYDER,
    'buharli-lokomotif': BUHARLI_LOKOMOTIF, 'vincli-kamyon': VINCLI_KAMYON, 'dondurma-teknesi': DONDURMA_TEKNESI,
    'posta-bisikleti': POSTA_BISIKLETI, 'romorklu-traktor': ROMORKLU_TRAKTOR, 'cam-tabanli-tekne': CAM_TABANLI_TEKNE,
    'zeytin-agaci': ZEYTIN_AGACI, 'dut-agaci': DUT_AGACI, 'kurtlu-elma': KURTLU_ELMA, 'bostan-korkulugu': BOSTAN_KORKULUGU,
    'karpuz-tarlasi': KARPUZ_TARLASI, 'patates-cuvali': PATATES_CUVALI, 'portakal-dilimleri': PORTAKAL_DILIMLERI,
    'muz-agaci': MUZ_AGACI, 'havuc-demeti': HAVUC_DEMETI, 'mantar-sepeti': MANTAR_SEPETI,
    'madenci-dinozor': MADENCI_DINOZOR, 'pinpongcu-dinozor': PINPONGCU_DINOZOR, 'bowlingci-dinozor': BOWLINGCI_DINOZOR,
    'kunduraci-dinozor': KUNDURACI_DINOZOR, 'flutcu-dinozor': FLUTCU_DINOZOR, 'orkestra-sefi-dinozor': ORKESTRA_SEFI_DINOZOR,
    'rehber-dinozor': REHBER_DINOZOR, 'cambaz-dinozor': CAMBAZ_DINOZOR, 'muhabir-dinozor': MUHABIR_DINOZOR,
    'cilingir-dinozor': CILINGIR_DINOZOR,
    'siklamen': SIKLAMEN, 'orman-gulu': ORMAN_GULU, 'amarilis': AMARILIS, 'cicekli-kapi': CICEKLI_KAPI,
    'cicekli-cesme': CICEKLI_CESME, 'cicekli-bank': CICEKLI_BANK, 'cicek-perisi': CICEK_PERISI,
    'cicek-dukkani': CICEK_DUKKANI, 'cicekli-yel-degirmeni': CICEKLI_YEL_DEGIRMENI, 'cicekli-kuyu': CICEKLI_KUYU,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
