"""Parti 24 (27 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (manul, takin, kardan-hipopotam, kardan-horoz, karli-bahce-kapisi,
karli-kopek-kulubesi, seker-elmasi, kestane-kabagi, mavi-top-dikeni, kum-zambagi) x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import deniz, cicek5, g
from etkinlik_cizim9 import _d
from etkinlik_cizim20 import _kar, _teker, _karli_yer


def _nota_(x, y):
    return cizgi(f'M{x},{y} l0,-14 l10,4 M{x},{y} a4,3 0 1 1 -1,0')


# ================= Hayvanlar =================

MANUL = C([
    p('M0,186 L200,186 L200,196 L0,196 Z') + p('M10,186 C16,160 50,160 56,186 Z') + p('M150,186 C156,164 186,164 192,186 Z'),  # 0 kayalık zemin
    ayna(e(74, 180, 16, 8)),  # 1 patiler
    e(100, 146, 50, 40),  # 2 kabarık gövde
    ayna(p('M56,74 L50,56 L70,64 Z')),  # 3 alçak küçük kulaklar
    p('M48,86 C48,56 152,56 152,86 C152,116 128,126 100,126 C72,126 48,116 48,86 Z'),  # 4 geniş yassı yüz
    ayna(c(82, 84, 9) + nokta(82, 84, 4)) + p('M94,98 L106,98 L100,106 Z'),  # 5 yuvarlak gözler, burun
    ayna(cizgi('M60,74 l6,8 M70,70 l4,8')) + ayna(cizgi('M100,106 C96,114 88,114 84,110')) + ayna(cizgi('M60,100 l-20,-4 M60,106 l-20,4')),  # 6 alın çizgileri, ağız, bıyıklar
    ayna(cizgi('M60,140 l10,10 M64,160 l10,6')),  # 7 kabarık tüyler
])

TAKIN = C([
    cizgi('M0,188 L200,188') + p('M150,188 L170,150 L190,188 Z') + p('M10,188 L26,160 L42,188 Z'),  # 0 dağlık zemin
    ayna(r(70, 150, 14, 36, 5)),  # 1 kalın bacaklar
    e(100, 136, 50, 34),  # 2 iri gövde
    ayna(cizgi('M86,62 C70,50 50,54 46,70 C44,78 52,80 56,74')),  # 3 kıvrık boynuzlar
    ayna(e(64, 82, 12, 6, -20)),  # 4 kulaklar
    p('M70,80 C70,56 130,56 130,80 C130,112 116,124 100,124 C84,124 70,112 70,80 Z'),  # 5 geniş burunlu baş
    ayna(nokta(86, 84, 4)) + ayna(e(92, 110, 3, 4)),  # 6 gözler, burun delikleri
])

EKIDNA = C([
    cizgi('M0,182 L200,182') + p('M150,182 C152,170 170,166 176,182 Z'),  # 0 zemin, karınca yuvası
    r(56, 160, 12, 22, 4) + r(118, 160, 12, 22, 4),  # 1 kısa bacaklar
    p('M30,160 C30,110 80,96 120,104 C150,110 160,136 156,160 Z'),  # 2 gövde
    ''.join(ucgen(x, y, 5, 12) for x, y in ((50, 120), (66, 108), (84, 102), (102, 102), (120, 106), (138, 116), (60, 138), (80, 128), (100, 124), (120, 128), (140, 140))),  # 3 dikenler
    p('M152,140 C170,140 186,146 196,152 L194,156 C180,154 166,156 154,156 Z'),  # 4 uzun ince burun
    nokta(158, 138, 3),  # 5 göz
    cizgi('M196,154 l4,4 M196,154 l4,-1'),  # 6 dil
], adimlar=[[2], [3], [4], [5, 6], [1], [0]])

KOATI = C([
    r(0, 150, 200, 12, 5),  # 0 dal
    p('M50,130 C30,110 26,70 34,30 L46,32 C40,70 46,104 62,124 Z'),  # 1 dik çizgili kuyruk
    cizgi('M30,44 l14,4 M30,62 l14,2 M32,80 l14,0 M36,98 l14,-2 M44,114 l12,-6'),  # 2 kuyruk halkaları
    r(70, 140, 10, 14, 4) + r(84, 140, 10, 14, 4) + r(126, 140, 10, 14, 4) + r(140, 140, 10, 14, 4),  # 3 bacaklar
    p('M56,134 C54,110 90,102 124,104 C150,106 160,120 156,136 C150,148 62,150 56,134 Z'),  # 4 gövde
    p('M148,120 C150,100 170,96 180,108 L198,124 L192,130 C180,132 160,132 148,128 Z'),  # 5 uzun burunlu baş
    c(158, 100, 6),  # 6 kulak
    nokta(170, 112, 3) + e(195, 127, 3, 3),  # 7 göz, burun
], adimlar=[[4], [5, 6], [7], [3], [1, 2], [0]])

TURAKO = C([
    r(0, 140, 200, 10, 5) + cizgi('M40,150 L24,180 M160,150 L176,184'),  # 0 dal
    p('M76,136 C60,150 50,170 46,192 L58,192 C64,172 74,156 88,142 Z'),  # 1 uzun kuyruk
    e(100, 112, 28, 32, 15),  # 2 gövde
    p('M86,96 C72,112 74,136 90,146 C96,126 96,110 92,98 Z'),  # 3 kanat
    c(116, 70, 20),  # 4 baş
    p('M106,52 C100,36 104,22 112,18 C114,30 118,38 120,50 C124,36 132,30 138,30 C134,42 130,50 124,56 Z'),  # 5 tepe tüyü
    p('M134,70 L150,76 L134,82 Z') + c(122, 66, 6) + nokta(122, 66, 3),  # 6 gaga, halkalı göz
    r(94, 136, 6, 10, 2) + r(108, 136, 6, 10, 2),  # 7 ayaklar
])

SEKRETER_KUSU = C([
    cizgi('M0,190 L200,190') + cizgi('M20,190 l4,-12 l4,12 M170,190 l4,-12 l4,12'),  # 0 savan zemini
    cizgi('M96,120 L90,188 L80,190 M90,188 L98,190 M110,120 L120,188 L130,190 M120,188 L112,190'),  # 1 upuzun bacaklar
    p('M60,110 C60,80 100,70 130,80 C150,88 148,116 130,124 C110,132 70,130 60,110 Z'),  # 2 gövde
    p('M60,104 C40,110 20,124 10,136 L16,140 C30,130 48,120 64,116 Z'),  # 3 uzun kuyruk tüyleri
    p('M120,84 C122,70 124,56 130,46 L140,50 C134,60 132,72 132,86 Z'),  # 4 boyun
    c(140, 40, 12),  # 5 baş
    cizgi('M132,32 L114,18 M134,30 L118,10 M138,28 L128,6 M142,28 L140,4'),  # 6 tepe tüyleri
    p('M150,38 C160,38 164,44 158,48 L150,46 Z') + nokta(142, 38, 2.5) + e(146, 40, 6, 4),  # 7 kanca gaga, göz, göz lekesi
])

YALICAPKINI = C([
    deniz(176, 5),  # 0 su
    r(0, 146, 200, 8, 4) + cizgi('M160,146 L184,122 M40,154 L22,176'),  # 1 dal
    p('M86,140 C80,150 74,162 70,170 L80,170 C86,160 92,150 96,142 Z'),  # 2 kısa kuyruk
    e(104, 114, 22, 26, 10),  # 3 tombul gövde
    p('M90,102 C80,120 84,140 96,146 C100,130 100,114 96,104 Z'),  # 4 kanat
    c(116, 80, 20),  # 5 iri baş
    p('M130,76 L180,84 L132,90 Z'),  # 6 uzun sivri gaga
    nokta(122, 76, 3) + cizgi('M104,90 C110,96 120,96 126,92') + r(96, 132, 6, 14, 2) + r(110, 132, 6, 14, 2),  # 7 göz, boyun bandı, ayaklar
], adimlar=[[5], [6], [7], [3, 4], [2], [1, 0]])

BILBI = C([
    p('M0,182 C50,176 120,186 200,178 L200,196 L0,196 Z') + p('M150,180 C156,166 180,166 186,180 Z'),  # 0 kumlu zemin, tümsek
    p('M40,150 C24,146 14,154 10,166 L20,168 C24,160 32,156 44,158 Z'),  # 1 siyah beyaz kuyruk
    e(48, 174, 12, 6) + e(110, 176, 14, 6),  # 2 ayaklar
    e(80, 146, 44, 32),  # 3 tombul gövde
    p('M110,70 C100,40 104,20 112,16 C122,24 124,50 120,78 Z') + p('M126,74 C126,44 134,24 142,22 C150,32 146,58 136,82 Z'),  # 4 upuzun kulaklar
    p('M104,120 C100,96 116,78 136,84 C150,90 160,104 178,116 L180,122 C164,126 140,130 116,130 Z'),  # 5 sivri burunlu baş
    nokta(132, 102, 3.5) + e(180, 119, 3, 3) + cizgi('M170,124 l12,6 M170,122 l14,0'),  # 6 göz, burun, bıyık
    e(126, 150, 8, 14, 20),  # 7 ön pati
])

PABUC_GAGALI = C([
    p('M0,178 C40,172 80,182 120,176 C150,172 180,180 200,176 L200,196 L0,196 Z') + cizgi('M20,176 l-4,-30 M28,176 l4,-36 M176,178 l-2,-30 M184,178 l4,-34'),  # 0 bataklık, sazlar
    cizgi('M92,150 L90,180 M108,150 L110,180'),  # 1 uzun bacaklar
    e(100, 120, 36, 40),  # 2 gövde
    p('M70,106 C60,130 66,150 80,158 C84,140 84,120 80,104 Z'),  # 3 kanat
    c(108, 60, 22),  # 4 iri baş
    p('M122,58 C140,52 166,58 170,70 C172,80 150,90 126,78 Z'),  # 5 pabuç gibi kocaman gaga
    nokta(112, 54, 3.5) + cizgi('M100,40 l-4,-8 M106,38 l-2,-9'),  # 6 göz, tepe tüyü
])

DIKDIK = C([
    cizgi('M0,188 L200,188') + p('M150,188 C150,170 186,170 190,188 Z'),  # 0 zemin, çalı
    r(70, 132, 6, 54, 3) + r(82, 134, 6, 52, 3) + r(120, 134, 6, 52, 3) + r(132, 132, 6, 54, 3),  # 1 ince bacaklar
    p('M60,130 C58,108 90,100 120,102 C142,104 150,116 146,132 C142,146 64,148 60,130 Z'),  # 2 küçük gövde
    p('M136,116 C140,100 146,86 150,74 L160,78 C156,90 150,104 148,118 Z'),  # 3 boyun
    p('M150,74 C146,58 160,50 174,56 L190,66 L184,74 C172,80 158,82 150,74 Z'),  # 4 sivri burunlu baş
    e(150, 52, 6, 12, -20) + cizgi('M160,54 l-2,-14 M166,56 l2,-14'),  # 5 kulak, küçük boynuzlar
    c(164, 64, 5) + nokta(164, 64, 3) + nokta(188, 70, 2),  # 6 iri göz, burun
])


# ================= Kış =================

KARDAN_HIPOPOTAM = C([
    _karli_yer(184),  # 0 karlı zemin
    e(100, 150, 64, 36),  # 1 alt kar topu
    ayna(cizgi('M44,146 L20,128 M30,136 L24,124')),  # 2 dal kollar
    ayna(c(78, 64, 8)),  # 3 kulaklar
    e(100, 86, 40, 24),  # 4 baş
    e(100, 108, 46, 20),  # 5 geniş burun
    ayna(nokta(86, 80, 4) + e(90, 108, 4, 5)),  # 6 gözler, burun delikleri
    p('M66,118 C80,126 120,126 134,118 L134,128 C120,136 80,136 66,128 Z') + ayna(r(74, 128, 8, 16, 2)),  # 7 atkı ve uçları
])

KARDAN_HOROZ = C([
    _karli_yer(186),  # 0 karlı zemin
    c(100, 148, 38),  # 1 alt kar topu
    ayna(p('M70,156 C28,148 14,104 30,74 C42,98 54,118 74,128 Z')),  # 2 kuyruk tüyü yelpazesi
    c(100, 86, 24),  # 3 baş topu
    p('M84,58 C82,46 90,44 94,52 C94,40 106,40 106,52 C110,44 118,46 116,58 Z'),  # 4 ibik
    p('M92,88 L100,100 L108,88 Z') + p('M96,100 C94,110 106,110 104,100 Z'),  # 5 gaga, sakal
    ayna(nokta(90, 78, 4)),  # 6 gözler
    ayna(c(100, 136, 4)) + c(100, 160, 4),  # 7 düğmeler
], adimlar=[[3], [4], [5, 6], [1], [2, 7], [0]])

KARDAN_SALYANGOZ = C([
    _karli_yer(184),  # 0 karlı zemin
    p('M20,180 C20,166 60,164 110,166 L170,168 C186,170 190,180 180,184 L24,184 Z'),  # 1 kardan gövde
    c(96, 120, 46),  # 2 kar kabuk
    cizgi('M96,120 m-8,0 a8,8 0 1 1 16,0 a16,16 0 1 1 -32,0 a24,24 0 1 1 48,0 a32,32 0 1 1 -64,0'),  # 3 kabuk spirali
    p('M150,168 C150,140 156,120 166,110 C180,104 190,116 186,134 C184,150 180,160 178,168 Z'),  # 4 baş ve boyun
    cizgi('M164,112 L156,86 M176,108 L182,84') + c(156, 84, 5) + c(182, 82, 5),  # 5 boynuzlar
    nokta(168, 126, 3) + nokta(180, 126, 3) + cizgi('M168,138 Q174,144 180,138'),  # 6 yüz
    p('M150,150 C160,156 180,156 188,148 L190,156 C180,164 160,164 150,158 Z'),  # 7 atkı
], adimlar=[[2], [3], [4], [5, 6], [1, 7], [0]])

KARDAN_YENGEC = C([
    _karli_yer(184),  # 0 karlı zemin
    ayna(cizgi('M60,150 L30,170 L26,184 M64,158 L40,176 L38,186 M70,164 L54,180')),  # 1 dal bacaklar
    e(100, 140, 52, 34),  # 2 kar gövde
    ayna(cizgi('M60,120 L36,96')),  # 3 kollar
    ayna(p('M36,96 C14,90 12,64 30,58 L36,76 L48,66 C54,80 48,94 36,96 Z')),  # 4 kıskaçlar
    ayna(cizgi('M86,110 L82,86') + c(82, 82, 8) + nokta(82, 82, 3.5)),  # 5 sap gözler
    cizgi('M88,146 Q100,156 112,146') + ayna(c(80, 132, 3)),  # 6 gülümseme, kömür düğmeler
    p('M60,104 C60,80 140,80 140,104 L128,104 C128,92 72,92 72,104 Z'),  # 7 bere
])

KIZAKLI_BAYKUS = C([
    p('M0,140 L200,196 L0,196 Z'),  # 0 karlı yokuş
    p('M30,150 L150,182 L146,192 L26,160 Z') + cizgi('M150,182 C164,186 166,174 158,168'),  # 1 kızak
    cizgi('M44,162 L40,174 M134,184 L130,196'),  # 2 kızak ayakları
    e(90, 136, 32, 36, 12),  # 3 tombul gövde
    e(66, 138, 10, 22, 30) + e(114, 150, 10, 22, -10),  # 4 kanatlar
    p('M66,90 L72,70 L84,86 Z') + p('M112,96 L122,78 L126,98 Z'),  # 5 kulak tüyleri
    e(96, 104, 30, 24, 12),  # 6 baş
    c(84, 100, 10) + c(108, 106, 10) + nokta(84, 100, 4) + nokta(108, 106, 4) + p('M94,108 L98,120 L102,110 Z') + p('M70,120 C90,130 110,134 126,128 L126,138 C110,144 88,140 70,132 Z'),  # 7 gözler, gaga, atkı
])

KAYAKCI_MAYMUN = C([
    p('M0,100 L200,160 L200,196 L0,196 Z') + _kar((30, 30)) + _kar((170, 40)),  # 0 karlı yokuş, kar
    rr(30, 120, 150, 6, 3, 16.7) + cizgi('M34,118 C24,112 26,104 32,104'),  # 1 kayaklar
    r(84, 118, 10, 18, 3) + r(110, 124, 10, 18, 3),  # 2 bacaklar
    cizgi('M76,96 L60,134 M126,98 L150,150'),  # 3 batonlar
    e(100, 100, 24, 26, 10),  # 4 gövde
    cizgi('M80,112 C56,120 48,100 60,92'),  # 5 kıvrık kuyruk
    cizgi('M84,90 L76,96 M118,90 L126,98'),  # 6 kollar
    c(104, 58, 20) + c(82, 56, 8) + c(126, 56, 8) + e(106, 64, 12, 10) + nokta(98, 54, 3) + nokta(112, 54, 3) + cizgi('M100,68 Q106,72 112,68') + p('M86,46 C88,30 120,30 122,46 Z') + c(104, 30, 5),  # 7 baş, kulaklar, yüz, ponponlu bere
])

PATENCI_ZURAFA = C([
    e(100, 184, 96, 10) + cizgi('M30,184 l20,0 M120,186 l30,0'),  # 0 buz pisti
    cizgi('M86,140 L78,172 M110,140 L122,170') + rr(64, 172, 28, 6, 3, 0) + rr(110, 170, 28, 6, 3, 0) + cizgi('M66,180 l26,0 M112,178 l26,0'),  # 1 bacaklar, patenler
    e(98, 124, 32, 22),  # 2 gövde
    p('M110,110 C116,80 122,50 128,30 L140,32 C134,56 128,84 124,112 Z'),  # 3 uzun boyun
    e(140, 26, 16, 10, 15) + cizgi('M134,16 l-2,-10 M142,16 l2,-10') + c(132, 6, 3) + c(144, 6, 3),  # 4 baş, boynuzlar
    nokta(142, 22, 2.5) + e(152, 30, 3, 2),  # 5 göz, burun
    ''.join(c(x, y, 5) for x, y in ((86, 118), (104, 126), (96, 110), (120, 96), (126, 66))),  # 6 benekler
    p('M112,90 C120,94 132,94 136,88 L138,98 C128,104 118,102 112,98 Z') + cizgi('M114,98 L106,118'),  # 7 atkı
])

KARLI_KOPEK_KULUBESI = C([
    _karli_yer(184),  # 0 karlı zemin
    r(44, 100, 112, 84, 2),  # 1 kulübe gövdesi
    p('M30,104 L100,40 L170,104 Z'),  # 2 çatı
    p('M30,104 C40,96 50,108 62,98 C74,90 84,104 100,96 C116,104 126,90 138,98 C150,108 160,96 170,104 L100,40 Z'),  # 3 çatıdaki kar
    p('M76,184 L76,140 C76,116 124,116 124,140 L124,184 Z'),  # 4 kapı
    e(100, 176, 22, 10) + ayna(c(90, 160, 6)) + ayna(nokta(92, 162, 2.5)) + e(100, 168, 5, 4),  # 5 kapıdan bakan köpek burnu ve gözleri
    r(88, 70, 24, 12, 3),  # 6 isim levhası
    ayna(c(70, 190, 6) + c(80, 192, 4)),  # 7 kar topakları
])

KARLI_BAHCE_KAPISI = C([
    _karli_yer(186),  # 0 karlı zemin
    ayna(r(22, 60, 22, 126, 2)),  # 1 taş direkler
    ayna(p('M18,60 C24,48 42,48 48,60 Z')),  # 2 direk üstündeki kar
    ayna(r(50, 110, 46, 6) + r(50, 150, 46, 6)),  # 3 kapı kanatlarının yatay çıtaları
    ayna(cizgi('M56,186 L56,90 M68,186 L68,80 M80,186 L80,74 M92,186 L92,70')),  # 4 dikey parmaklıklar
    ayna(p('M52,92 C64,72 84,64 96,66 L96,72 C84,70 66,78 54,96 Z')),  # 5 kemerli üst
    ayna(c(80, 130, 8) + c(80, 130, 3)),  # 6 süs halkaları
    ayna(p('M50,88 C60,80 70,86 80,76 C88,70 94,72 98,70')) + _kar((110, 30)) + _kar((90, 20)) + _kar((160, 30)),  # 7 kemer üstü kar, kar taneleri
])

KARLI_CIT = C([
    _karli_yer(186),  # 0 karlı zemin
    r(0, 120, 200, 10) + r(0, 156, 200, 10),  # 1 yatay tahtalar
    ''.join(p(f'M{x},186 L{x},96 L{x + 10},84 L{x + 20},96 L{x + 20},186 Z') for x in (14, 54, 94, 134, 174)),  # 2 sivri uçlu tahtalar
    ''.join(p(f'M{x - 2},96 C{x + 2},84 {x + 18},84 {x + 22},96 C{x + 14},92 {x + 6},92 {x - 2},96 Z') for x in (14, 54, 94, 134, 174)),  # 3 uçlardaki kar
    e(64, 70, 12, 10) + c(74, 62, 7) + p('M80,62 L88,64 L80,66 Z') + nokta(76, 60, 2) + cizgi('M60,80 l-2,6 M66,80 l2,6'),  # 4 çitteki kuş
    e(144, 72, 12, 10) + c(134, 64, 7) + p('M128,64 L120,66 L128,68 Z') + nokta(132, 62, 2) + cizgi('M140,82 l-2,6 M146,82 l2,6'),  # 5 ikinci kuş
    _kar((30, 30)) + _kar((100, 20)) + _kar((176, 40)) + _kar((110, 60)),  # 6 kar taneleri
])


# ================= Taşıtlar =================

GULET = C([
    deniz(160, 5),  # 0 deniz
    p('M10,130 C40,150 150,152 196,122 L184,160 C140,170 50,170 22,160 Z'),  # 1 ahşap gövde
    r(70, 108, 70, 22, 3) + ''.join(r(x, 113, 10, 10, 2) for x in (80, 100, 120)),  # 2 kabin ve lumbuzlar
    r(60, 30, 5, 80, 2) + r(130, 46, 5, 64, 2),  # 3 iki direk
    p('M58,34 L20,96 L58,96 Z') + p('M128,50 L96,100 L128,100 Z'),  # 4 yelkenler
    cizgi('M10,130 L4,118 M196,122 L200,112') + cizgi('M65,32 L196,120 M60,34 L10,128'),  # 5 baş bastonu ve halatlar
    cizgi('M30,148 L176,140'),  # 6 tahta çizgisi
    cizgi('M10,174 c10,-8 20,-8 30,0 M160,176 c8,-6 16,-6 24,0'),  # 7 dalgalar
])

CARPISAN_ARABA = C([
    cizgi('M0,188 L200,188') + cizgi('M0,14 L200,14 M0,24 L200,24 M40,14 L40,24 M100,14 L100,24 M160,14 L160,24'),  # 0 zemin ve tavan ızgarası
    p('M20,166 C20,148 30,140 50,140 L150,140 C170,140 180,148 180,166 C180,180 170,184 150,184 L50,184 C30,184 20,180 20,166 Z'),  # 1 kalın lastik tampon
    p('M36,146 C36,116 52,100 80,100 L150,100 C164,100 168,112 168,146 Z'),  # 2 araba gövdesi
    p('M120,100 L120,70 C120,60 150,60 150,70 L150,100 Z'),  # 3 koltuk arkalığı
    c(90, 92, 14) + c(90, 92, 4) + cizgi('M90,106 L96,120'),  # 4 direksiyon
    r(144, 24, 6, 46, 2),  # 5 elektrik direği
    p('M147,24 L141,30 L147,32 L141,40 L155,30 L149,28 L155,22 Z'),  # 6 kıvılcım
    c(70, 128, 10),  # 7 yandaki numara yuvarlağı
])

ESEK_ARABASI = C([
    cizgi('M0,186 L200,186') + cizgi('M184,186 l4,-10 l4,10'),  # 0 yol
    r(20, 110, 90, 40, 4),  # 1 araba kasası
    ''.join(c(x, 104, 9) for x in (34, 54, 74, 94)),  # 2 kasadaki karpuzlar
    _teker(64, 160, 24),  # 3 büyük tahta teker
    cizgi('M64,136 L64,184 M40,160 L88,160 M47,143 L81,177 M47,177 L81,143'),  # 4 teker parmakları
    cizgi('M110,130 L150,130'),  # 5 oklar
    r(136, 128, 6, 56, 3) + r(150, 128, 6, 56, 3) + r(174, 128, 6, 56, 3) + r(186, 128, 6, 56, 3) + e(166, 120, 30, 18),  # 6 eşek gövdesi ve bacakları
    p('M184,112 C188,90 194,82 200,84 L200,118 Z') + e(186, 80, 4, 16, -10) + e(196, 78, 4, 16, 10),  # 7 baş ve uzun kulaklar
])

MARS_GEZGINI = C([
    p('M0,184 C40,176 80,186 120,178 C150,172 180,182 200,178 L200,196 L0,196 Z') + p('M150,178 C154,164 172,164 176,178 Z') + c(20, 30, 10),  # 0 kızıl gezegen zemini, kaya, uzak ay
    r(40, 110, 120, 36, 6),  # 1 gövde
    p('M30,100 L170,100 L160,90 L40,90 Z'),  # 2 güneş paneli
    cizgi('M60,90 L56,100 M90,90 L90,100 M120,90 L124,100 M150,90 L156,100'),  # 3 panel çizgileri
    r(130, 40, 6, 50, 2) + r(118, 26, 32, 18, 4) + c(126, 35, 4) + c(142, 35, 4),  # 4 kamera direği ve gözleri
    cizgi('M50,146 L40,164 M100,146 L100,164 M150,146 L160,164'),  # 5 askılar
    _teker(40, 170, 12) + _teker(100, 170, 12) + _teker(160, 170, 12),  # 6 tekerlekler
    cizgi('M60,110 L40,70 L30,74') + c(28, 76, 5),  # 7 kol ve kepçe
])

KUREK_TEKNESI = C([
    deniz(150, 5),  # 0 su
    p('M6,136 L194,136 C180,150 30,150 6,136 Z'),  # 1 ince uzun tekne
    ''.join(e(x, 116, 9, 14) for x in (50, 90, 130)),  # 2 kürekçilerin gövdeleri
    ''.join(c(x, 94, 9) for x in (50, 90, 130)),  # 3 başlar
    ''.join(cizgi(f'M{x},120 L{x - 30},170') for x in (50, 90, 130)),  # 4 kürekler
    ''.join(e(x - 32, 172, 8, 4, 30) for x in (50, 90, 130)),  # 5 kürek palaları
    ''.join(p(f'M{x - 10},90 C{x - 10},80 {x + 10},80 {x + 10},90 Z') for x in (50, 90, 130)),  # 6 şapkalar
    cizgi('M150,150 c8,-6 16,-6 24,0 M20,152 c8,-6 16,-6 24,0'),  # 7 dalgacıklar
])

GUNES_ENERJILI_ARABA = C([
    cizgi('M0,184 L200,184') + c(170, 30, 14) + cizgi('M170,8 l0,6 M192,30 l-6,0 M186,14 l-4,4 M154,14 l4,4'),  # 0 yol, güneş
    p('M8,150 C8,136 40,126 100,124 C160,126 192,136 192,150 C192,160 8,160 8,150 Z'),  # 1 yassı gövde
    p('M20,136 L180,136 L170,126 L30,126 Z'),  # 2 üstteki güneş paneli
    cizgi('M50,126 L46,136 M80,126 L78,136 M110,126 L110,136 M140,126 L142,136'),  # 3 panel çizgileri
    p('M82,124 C82,104 118,104 118,124 Z'),  # 4 damla biçimli kokpit
    _teker(40, 162, 14),  # 5 arka teker
    _teker(160, 162, 14),  # 6 ön teker
    cizgi('M90,112 C96,106 104,106 110,112'),  # 7 kokpit parıltısı
])

YATIK_BISIKLET = C([
    cizgi('M0,184 L200,184'),  # 0 yol
    _teker(40, 160, 22),  # 1 arka teker
    _teker(168, 166, 16),  # 2 ön teker
    cizgi('M40,160 L168,166 M40,160 L70,130 M150,150 L168,166'),  # 3 alçak kadro
    p('M50,138 C44,110 60,100 76,104 L82,140 Z'),  # 4 sırtlıklı yatık sele
    c(140, 150, 8) + cizgi('M132,146 l-6,-6 M148,154 l6,6'),  # 5 öndeki pedallar
    cizgi('M40,160 L140,150 M46,168 L140,158'),  # 6 zincir
    r(118, 110, 5, 40, 2) + rr(106, 104, 30, 6, 3, -10) + cizgi('M60,104 L54,40') + p('M54,40 L84,48 L56,58 Z'),  # 7 gidon, bayrak
])

TARAK_GEMISI = C([
    deniz(150, 5),  # 0 deniz
    p('M10,140 L190,140 L176,168 L24,168 Z'),  # 1 gövde
    r(120, 96, 50, 44, 3) + r(130, 104, 12, 10, 2) + r(150, 104, 12, 10, 2),  # 2 köprü üstü
    r(150, 70, 12, 26, 2),  # 3 baca
    cizgi('M40,140 L20,60 M60,140 L20,60'),  # 4 kule
    cizgi('M20,60 L80,60 M20,60 L30,150') ,  # 5 halat ve bom
    p('M22,150 L42,150 L44,166 C40,174 24,174 20,166 Z'),  # 6 tarak kepçesi
    e(156, 56, 10, 6) + e(170, 44, 12, 7),  # 7 duman
])

EL_ARABASI = C([
    cizgi('M0,184 L200,184') + p('M150,184 C156,170 168,166 176,170 C186,166 196,176 194,184 Z'),  # 0 zemin ve toprak yığını
    p('M30,110 L160,110 L138,150 L56,150 Z'),  # 1 tekne biçimli kasa
    _teker(40, 160, 22),  # 2 tekerlek
    c(40, 160, 6),  # 3 tekerlek göbeği
    cizgi('M56,150 L40,160 M138,150 L182,124 M130,150 L178,118') + r(176, 112, 18, 10, 4),  # 4 kollar ve tutamak
    cizgi('M120,150 L114,182 M140,146 L134,182'),  # 5 ayaklar
    c(66, 104, 14) + c(94, 100, 16) + c(124, 104, 14),  # 6 kasadaki kabaklar
    cizgi('M94,84 C96,76 102,72 108,74 M66,90 l2,-8 M124,90 l-2,-8'),  # 7 kabak sapları
])


DENIZ_AMBULANSI = C([
    deniz(160, 5),  # 0 deniz
    p('M10,140 L180,140 L196,118 L190,160 L24,166 Z'),  # 1 gövde
    p('M60,140 L70,96 L150,96 L160,140 Z'),  # 2 kabin
    r(78, 104, 22, 18, 3) + r(108, 104, 22, 18, 3) + r(136, 104, 12, 18, 3),  # 3 pencereler
    r(36, 146, 40, 10, 2) + r(51, 138, 10, 26, 2),  # 4 yandaki artı işareti
    r(100, 84, 24, 12, 4) + cizgi('M106,84 l-4,-8 M118,84 l4,-8'),  # 5 tepe lambası
    c(170, 150, 9) + c(170, 150, 4),  # 6 can simidi
    cizgi('M4,170 c10,-8 20,-8 30,0 M150,174 c8,-6 16,-6 24,0'),  # 7 dalgalar
])


# ================= Meyve ve sebze =================

AGAC_DOMATESI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M100,10 L100,40 M100,30 L60,20 M100,30 L140,24'),  # 1 dal
    p('M78,76 C70,50 82,36 96,40 C112,36 124,50 118,76 C112,100 84,100 78,76 Z') + cizgi('M96,40 L96,30'),  # 2 asılı yumurta biçimli meyve
    e(60, 24, 14, 6, -10) + e(140, 20, 14, 6, 10),  # 3 yapraklar
    e(76, 154, 26, 30),  # 4 masadaki bütün meyve
    c(160, 164, 22),  # 5 kesilmiş yarı
    c(160, 164, 12) + ''.join(nokta(160 + dx, 164 + dy, 2) for dx, dy in ((-6, -4), (4, -6), (6, 4), (-4, 6), (0, 0))),  # 6 tohumlu iç
])

SEKER_ELMASI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    e(100, 176, 70, 10),  # 1 tabak
    p('M56,120 C50,80 70,60 100,60 C130,60 150,80 144,120 C138,160 62,160 56,120 Z'),  # 2 yuvarlak meyve
    ayna(cizgi('M70,80 C66,100 68,124 76,146 M86,66 C82,90 82,124 88,154')) + cizgi('M100,62 L100,158'),  # 3 boğum çizgileri
    ayna(cizgi('M60,104 C80,96 90,98 100,100 M58,128 C78,120 90,122 100,124')),  # 4 yatay boğumlar
    r(96, 44, 8, 18, 3),  # 5 sap
    ayna(e(80, 42, 16, 7, -20)),  # 6 yapraklar
])

YILAN_MEYVESI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    e(100, 178, 84, 8),  # 1 tabak
    p('M40,120 C30,80 60,56 80,70 C100,84 100,130 80,150 C60,166 46,150 40,120 Z'),  # 2 bütün meyve
    ''.join(cizgi(f'M{x},{y} l6,4 l6,-4') for x, y in ((50, 90), (62, 84), (54, 106), (66, 100), (78, 96), (50, 124), (62, 118), (74, 114), (58, 140), (70, 134))),  # 3 pul pul kabuk
    p('M72,66 L78,50 L86,66 Z'),  # 4 sap
    p('M120,160 C112,130 130,112 150,116 C176,120 182,150 168,168 C156,180 128,180 120,160 Z'),  # 5 soyulmuş meyve
    cizgi('M150,118 L146,174 M128,130 C142,140 160,140 176,132'),  # 6 dilim çizgileri
])

KAN_PORTAKALI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    c(70, 120, 46),  # 1 bütün portakal
    ''.join(nokta(70 + dx, 120 + dy, 1.6) for dx, dy in ((-20, -20), (10, -26), (24, -6), (-26, 8), (0, 10), (16, 22), (-12, 30))),  # 2 kabuk gözenekleri
    cizgi('M70,74 L72,64') + e(86, 64, 14, 6, -20),  # 3 sap ve yaprak
    c(150, 156, 32),  # 4 kesilmiş yarı
    c(150, 156, 24),  # 5 iç halka
    ''.join(cizgi(f'M150,156 L{150 + 24 * x},{156 + 24 * y}') for x, y in ((1, 0), (0.5, 0.87), (-0.5, 0.87), (-1, 0), (-0.5, -0.87), (0.5, -0.87))),  # 6 dilimler
])

YENIDUNYA = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M100,4 L100,40 M100,20 L60,36 M100,20 L150,30'),  # 1 dal
    e(50, 46, 26, 9, 20) + e(160, 40, 28, 9, -15) + e(120, 14, 22, 8, -30),  # 2 uzun yapraklar
    e(84, 66, 16, 20) + e(112, 70, 16, 20) + e(98, 92, 16, 20),  # 3 salkımdaki meyveler
    nokta(84, 46, 2) + nokta(112, 50, 2) + nokta(98, 72, 2),  # 4 meyve uçları
    e(100, 176, 64, 10) + e(80, 156, 18, 20) + e(118, 158, 18, 20),  # 5 tabaktaki meyveler
    c(150, 150, 16) + c(150, 150, 7),  # 6 kesilmiş yarı, iri çekirdek
])

KOCAYEMIS = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    cizgi('M10,30 C60,40 120,30 190,50 M70,36 L80,60 M130,36 L126,70'),  # 1 dal
    e(30, 20, 16, 7, -10) + e(170, 34, 18, 7, 20) + e(100, 24, 16, 6, 5),  # 2 yapraklar
    c(80, 72, 13) + c(126, 82, 13) + c(104, 96, 13),  # 3 dalda yuvarlak meyveler
    ''.join(nokta(x, y, 1.5) for x, y in ((76, 68), (84, 74), (122, 78), (130, 86), (100, 92), (108, 100))),  # 4 pütürlü yüzey
    e(100, 176, 70, 12) + c(60, 156, 14) + c(90, 150, 14) + c(120, 154, 14) + c(146, 158, 14),  # 5 kâsedeki meyveler
    cicek5(170, 120, 0.5) + cicek5(150, 110, 0.4),  # 6 çan çiçekleri
])

BAMBU_FILIZI = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    p('M60,184 L76,60 C80,48 88,48 90,60 L104,184 Z'),  # 1 büyük filiz
    cizgi('M70,140 L96,136 M72,110 L94,106 M74,84 L92,80'),  # 2 kabuk katları
    p('M120,184 L128,120 C130,112 136,112 138,120 L148,184 Z'),  # 3 küçük filiz
    cizgi('M124,160 L144,158 M126,140 L140,138'),  # 4 küçük filiz katları
    r(20, 40, 10, 144, 3) + r(170, 30, 10, 154, 3),  # 5 bambu sapları
    cizgi('M20,90 l10,0 M20,140 l10,0 M170,80 l10,0 M170,130 l10,0') + e(42, 60, 14, 5, -20) + e(158, 50, 14, 5, 20),  # 6 boğumlar, yapraklar
])

LOTUS_KOKU = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M10,120 C10,100 40,96 60,104 C70,92 100,92 110,104 C120,92 150,92 160,104 C176,100 194,110 190,126 C186,142 20,142 10,120 Z'),  # 1 boğumlu uzun kök
    cizgi('M60,104 L60,138 M110,104 L110,138 M160,104 L160,138'),  # 2 boğumlar
    c(100, 160, 26),  # 3 kesilmiş dilim
    c(100, 160, 6) + ''.join(c(100 + 14 * x, 160 + 14 * y, 5) for x, y in ((1, 0), (0.6, 0.8), (-0.3, 0.95), (-0.9, 0.4), (-0.9, -0.4), (-0.3, -0.95), (0.6, -0.8))),  # 4 dilimdeki delikler
    c(160, 168, 16) + c(160, 168, 4) + ''.join(c(160 + 9 * x, 168 + 9 * y, 3) for x, y in ((1, 0), (0, 1), (-1, 0), (0, -1))),  # 5 küçük dilim
])

WASABI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M80,180 C70,140 78,100 100,96 C122,100 130,140 120,180 Z'),  # 1 kalın kök
    cizgi('M84,150 l32,-4 M82,124 l34,-2 M88,108 l26,0'),  # 2 kök halkaları
    cizgi('M96,98 L70,40 M100,96 L100,30 M104,98 L132,40'),  # 3 uzun saplar
    c(64, 32, 18) + c(100, 22, 18) + c(138, 32, 18),  # 4 yuvarlak yapraklar
    cizgi('M64,32 l-8,-8 M64,32 l8,-8 M100,22 l-8,-8 M100,22 l8,-8 M138,32 l-8,-8 M138,32 l8,-8'),  # 5 yaprak damarları
    r(140, 150, 50, 30, 6) + e(165, 156, 18, 6),  # 6 rendelenmiş yeşil hamur kabı
])

KESTANE_KABAGI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M30,130 C26,90 60,70 100,72 C140,70 174,90 170,130 C166,170 34,170 30,130 Z'),  # 1 basık yuvarlak kabak
    ayna(cizgi('M60,82 C50,110 52,140 64,164 M80,74 C74,104 74,140 82,166')) + cizgi('M100,72 L100,168'),  # 2 dilim çizgileri
    p('M94,74 C92,60 96,50 104,46 L110,50 C104,56 104,64 106,74 Z'),  # 3 sap
    ayna(p('M100,60 C80,40 60,44 56,56 C70,58 84,60 100,60 Z')),  # 4 yapraklar
    ayna(cizgi('M110,52 C120,40 132,44 128,54')),  # 5 kıvrık filizler
])


# ================= Dinozorlar =================

CICEK_TOPLAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cicek5(150, 176, 0.6) + cicek5(180, 172, 0.55) + cizgi('M150,188 L150,182 M180,188 L180,178'),  # 0 çayır, çiçekler
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    cizgi('M108,150 L120,120 M108,150 L130,126 M108,150 L112,118'),  # 7 demet sapları
    cicek5(120, 116, 0.45) + cicek5(132, 122, 0.45) + cicek5(110, 112, 0.4),  # 8 demetteki çiçekler
    p('M126,170 L170,170 L164,188 L132,188 Z') + cizgi('M130,170 C130,150 166,150 166,170'),  # 9 sepet
])

TOHUM_EKEN_DINOZOR = C([
    r(0, 184, 200, 12, 2) + cizgi('M130,176 C150,170 170,176 200,172'),  # 0 toprak
    *_d(-2, 62, 0.64),  # 1–6 dinozor
    p('M132,178 C136,170 146,170 150,178 Z') + p('M162,178 C166,170 176,170 180,178 Z'),  # 7 toprak tümsekleri
    nokta(122, 156, 2) + nokta(128, 164, 2) + nokta(118, 168, 2),  # 8 düşen tohumlar
    rr(106, 128, 14, 18, 2, 20) + cizgi('M171,176 L171,158') + e(165, 156, 6, 3, -30) + e(177, 156, 6, 3, 30),  # 9 tohum paketi, fide
])

KULE_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    r(130, 160, 30, 28, 2) + r(162, 160, 30, 28, 2),  # 7 alt bloklar
    r(146, 132, 30, 28, 2),  # 8 orta blok
    rr(110, 126, 26, 24, 2, -10) + p('M150,132 L162,112 L174,132 Z'),  # 9 elindeki blok, üçgen çatı bloğu
])

MEKTUP_YAZAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(104, 154, 92, 8, 2) + r(112, 162, 6, 26, 2) + r(182, 162, 6, 26, 2),  # 1 masa
    *_d(-2, 56, 0.73),  # 2–7 dinozor
    rr(120, 146, 40, 8, 1, -4) + cizgi('M126,148 l26,-2'),  # 8 kâğıt
    rr(104, 130, 4, 26, 2, 30) + r(164, 134, 22, 16, 2) + cizgi('M164,134 L175,144 L186,134'),  # 9 kalem, zarf
])

BALON_SISIREN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    r(118, 150, 12, 38, 2) + r(110, 184, 28, 4, 2) + cizgi('M124,150 L124,142 L108,142'),  # 7 pompa
    cizgi('M130,170 C150,170 156,150 152,134'),  # 8 hortum
    p('M152,134 C130,120 130,70 160,66 C190,70 190,120 156,134 Z') + cizgi('M150,90 C152,80 156,76 162,76'),  # 9 şişen balon
])

BULUT_IZLEYEN_DINOZOR = C([
    p('M0,188 C40,160 140,160 200,188 Z'),  # 0 tepe
    *_d(10, 50, 0.62),  # 1–6 dinozor
    p('M120,40 C120,26 140,22 148,32 C156,20 176,24 176,40 C186,42 186,56 176,58 L124,58 C114,56 112,42 120,40 Z'),  # 7 bulut
    p('M20,30 C20,20 34,18 40,24 C46,16 60,18 60,30 C68,32 66,42 60,42 L24,42 C16,42 14,32 20,30 Z'),  # 8 küçük bulut
    c(180, 100, 14) + cizgi('M180,78 l0,-6 M196,92 l6,-4 M196,110 l6,4'),  # 9 güneş
])

KUS_BESLEYEN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    r(168, 60, 6, 128, 2),  # 7 direk
    p('M140,80 L171,56 L200,80 Z') + r(146, 80, 50, 36, 2) + r(146, 116, 50, 6, 2),  # 8 yemlik
    e(130, 130, 10, 7) + c(122, 124, 5) + p('M116,124 L110,126 L116,128 Z') + nokta(121, 123, 1.5) + e(160, 120, 9, 6) + c(152, 116, 4) + nokta(151, 115, 1.5),  # 9 kuşlar
])

KALIMBACI_DINOZOR = C([
    r(4, 186, 192, 8, 3),  # 0 sahne
    *_d(-2, 52, 0.74),  # 1–6 dinozor
    rr(100, 136, 40, 26, 6, -10),  # 7 kalimba gövdesi
    ''.join(rr(104 + 6 * i, 130 - abs(i - 3) * 2, 3, 16, 1, -10) for i in range(7)),  # 8 metal dilcikler
    _nota_(150, 70) + _nota_(176, 50),  # 9 notalar
])

KASTANYETCI_DINOZOR = C([
    r(4, 186, 192, 8, 3),  # 0 sahne
    *_d(30, 52, 0.74, True),  # 1–6 dinozor
    c(52, 150, 9) + c(52, 150, 4) + c(40, 140, 9),  # 7 kastanyetler
    cizgi('M24,130 l-6,-6 M26,152 l-8,0 M34,160 l-6,6'),  # 8 tıkırtı çizgileri
    _nota_(150, 70) + _nota_(176, 46),  # 9 notalar
])

RESIM_ASAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M0,40 L200,40'),  # 0 zemin, duvar pervazı
    *_d(-2, 56, 0.73),  # 1–6 dinozor
    r(120, 70, 66, 50, 2) + r(128, 78, 50, 34, 1),  # 7 çerçeve
    cizgi('M134,104 L148,90 L158,100 L166,92 L174,104') + c(164, 86, 4),  # 8 çerçevedeki dağ resmi
    rr(98, 128, 6, 26, 2, -30) + rr(100, 120, 16, 8, 2, -30) + cizgi('M153,70 L153,56'),  # 9 çekiç, çivi ipi
])


# ================= Çiçekler =================

KAPLAN_ZAMBAGI = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    cizgi('M100,184 L100,40 M100,90 L50,60 M100,70 L150,50'),  # 1 saplar
    ''.join(e(100 + dx, y, 12, 4, a) for dx, y, a in ((-14, 170, 20), (14, 160, -20), (-14, 140, 20), (14, 128, -20), (-12, 110, 20))),  # 2 ince yapraklar
    ''.join(''.join(p(f'M{x},{y} C{x + 30 * dx},{y + 10 * dy} {x + 36 * dx},{y - 20} {x + 24 * dx},{y - 24} C{x + 20 * dx},{y - 6} {x + 10 * dx},{y} {x},{y} Z') for dx, dy in ((1, 1), (-1, 1))) for x, y in ((100, 44), (50, 64), (150, 54))),  # 3 geriye kıvrık taç yaprakları
    ''.join(''.join(nokta(x + dx, y + dy, 1.8) for dx, dy in ((10, -2), (18, -8), (-10, -2), (-18, -8), (14, 4), (-14, 4))) for x, y in ((100, 44), (50, 64), (150, 54))),  # 4 benekler
    ''.join(cizgi(f'M{x},{y} L{x - 8},{y + 26} M{x},{y} L{x},{y + 30} M{x},{y} L{x + 8},{y + 26}') for x, y in ((100, 44), (50, 64), (150, 54))),  # 5 sarkan ercikler
])

KANTARON = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    cizgi('M100,184 L100,60 M100,140 L56,80 M100,120 L150,70 M100,160 L40,120 M100,150 L170,110'),  # 1 dallanan saplar
    ''.join(e(x, y, 10, 4, a) for x, y, a in ((86, 120, -30), (116, 108, 30), (76, 140, -20), (126, 132, 20), (90, 90, -40), (110, 84, 40))),  # 2 küçük yapraklar
    cicek5(100, 56, 0.7) + cicek5(56, 76, 0.65) + cicek5(150, 66, 0.65) + cicek5(40, 116, 0.6) + cicek5(170, 106, 0.6),  # 3 beş taç yapraklı çiçekler
    ''.join(cizgi(f'M{x},{y} l-4,-6 M{x},{y} l0,-8 M{x},{y} l4,-6') for x, y in ((100, 56), (56, 76), (150, 66), (40, 116), (170, 106))),  # 4 uzun ercikler
    ''.join(c(x, y, 4) for x, y in ((80, 60), (124, 46), (60, 100))),  # 5 tomurcuklar
])

KLIVYA = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M66,184 L72,146 L128,146 L134,184 Z') + r(62, 138, 76, 10, 3),  # 1 saksı
    ''.join(p(f'M100,140 C{100 + dx},{110} {100 + dx * 1.6},80 {100 + dx * 2},{60 + abs(dx)} C{100 + dx * 1.4},86 {100 + dx * 0.6},112 100,140 Z') for dx in (-40, -20, 20, 40)),  # 2 kayış yapraklar
    cizgi('M100,140 L100,70'),  # 3 kalın sap
    cizgi('M100,70 L100,30 M100,70 L72,42 M100,70 L128,42 M100,70 L62,66 M100,70 L138,66') + ''.join(p(f'M{x - 9},{y - 12} C{x - 12},{y + 6} {x - 4},{y + 12} {x},{y + 12} C{x + 4},{y + 12} {x + 12},{y + 6} {x + 9},{y - 12} L{x + 4},{y - 4} L{x},{y - 14} L{x - 4},{y - 4} Z') for x, y in ((100, 30), (72, 42), (128, 42), (62, 66), (138, 66))),  # 4 huni çiçekler
    ''.join(cizgi(f'M{x},{y + 12} l0,8 M{x - 3},{y + 11} l-2,7 M{x + 3},{y + 11} l2,7') for x, y in ((100, 30), (72, 42), (128, 42), (62, 66), (138, 66))),  # 5 ercik uçları
])

MAVI_TOP_DIKENI = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    ayna(cizgi('M100,184 C96,150 70,120 56,92')) + cizgi('M100,184 L100,64'),  # 1 saplar
    ayna(p('M98,170 L80,156 L84,164 L66,152 L72,162 L54,150 L60,164 L46,158 C60,176 80,178 98,174 Z')),  # 2 dikenli yapraklar
    c(100, 46, 22),  # 3 ortadaki top çiçek
    ayna(c(56, 78, 16)),  # 4 yandaki top çiçekler
    ''.join(nokta(100 + dx, 46 + dy, 2) for dx, dy in ((0, 0), (-10, -8), (10, -8), (-12, 6), (12, 6), (0, -16), (0, 14))) + ayna(''.join(nokta(56 + dx, 78 + dy, 2) for dx, dy in ((0, 0), (-7, -6), (7, -6), (-7, 6), (7, 6)))),  # 5 top üstündeki küçük çiçekler
    ''.join(cizgi(f'M{100 + 22 * x:.1f},{46 + 22 * y:.1f} l{5 * x:.1f},{5 * y:.1f}') for x, y in ((1, 0), (0.71, 0.71), (0, 1), (-0.71, 0.71), (-1, 0), (-0.71, -0.71), (0, -1), (0.71, -0.71))),  # 6 dikencikler
])

MUM_CICEGI = C([
    r(0, 184, 200, 12, 2),  # 0 masa
    p('M70,184 L76,150 L124,150 L130,184 Z') + r(66, 142, 68, 10, 3),  # 1 saksı
    cizgi('M100,142 C100,100 60,90 50,60 C44,40 70,24 90,30 M100,142 C110,110 150,100 160,70'),  # 2 sarılan dallar
    e(70, 104, 16, 8, 30) + e(130, 112, 16, 8, -30) + e(60, 40, 14, 7, -30) + e(150, 90, 14, 7, 20),  # 3 etli yapraklar
    ''.join(''.join(g(cx + 20 * dx, cy + 20 * dy, p('M0,-9 L3,-3 L9,0 L3,3 L0,9 L-3,3 L-9,0 L-3,-3 Z')) for dx, dy in ((0, 0), (1, 0), (-1, 0), (0.5, 0.87), (-0.5, 0.87), (0.5, -0.87), (-0.5, -0.87))) for cx, cy in ((80, 34), (156, 60))),  # 4 yıldız çiçek kümeleri
    ''.join(''.join(c(cx + 20 * dx, cy + 20 * dy, 2.5) for dx, dy in ((0, 0), (1, 0), (-1, 0), (0.5, 0.87), (-0.5, 0.87), (0.5, -0.87), (-0.5, -0.87))) for cx, cy in ((80, 34), (156, 60))),  # 5 çiçek göbekleri
])

ZENCEFIL_CICEGI = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    cizgi('M100,184 L100,70 M60,184 L64,110 M140,184 L136,100'),  # 1 saplar
    p('M60,184 C30,150 20,110 30,80 C40,110 50,140 64,184 Z') + p('M140,184 C170,150 180,110 170,80 C160,110 150,140 136,184 Z'),  # 2 uzun yapraklar
    p('M86,74 C84,40 92,20 100,14 C108,20 116,40 114,74 C110,84 90,84 86,74 Z'),  # 3 koni biçimli çiçek başı
    ''.join(cizgi(f'M{100 - w},{y} Q100,{y + 6} {100 + w},{y}') for w, y in ((6, 26), (10, 38), (12, 50), (13, 62), (12, 72))),  # 4 pul pul bürgüler
    p('M54,110 C52,90 60,80 64,76 C70,80 76,92 74,110 Z') + p('M128,100 C126,82 132,72 136,68 C142,72 148,84 146,100 Z'),  # 5 küçük çiçek başları
])

KUM_ZAMBAGI = C([
    p('M0,184 C40,176 80,186 120,180 C150,176 180,184 200,180 L200,196 L0,196 Z'),  # 0 kum
    ayna(p('M90,184 C80,150 60,130 40,124 C60,136 76,156 84,184 Z')),  # 1 kayış yapraklar
    cizgi('M100,184 L100,96'),  # 2 sap
    ayna(''.join(p(f'M100,70 L{100 + 50 * x},{70 + 50 * y} L{100 + 44 * x - 6 * y},{70 + 44 * y + 6 * x} Z') for x, y in ((0.95, -0.3), (0.6, 0.8), (0.3, -0.95)))),  # 3 ince yıldız taç yapraklar
    p('M84,70 L80,50 L88,56 L92,44 L100,52 L108,44 L112,56 L120,50 L116,70 C116,84 84,84 84,70 Z'),  # 4 saçaklı taç
    ayna(cizgi('M96,62 L92,40 M100,60 L100,36')) + ayna(c(92, 38, 2.5)) + c(100, 34, 2.5),  # 5 ercikler
])

PENSTEMON = C([
    r(0, 184, 200, 12, 2),  # 0 toprak
    cizgi('M100,184 L100,30 M60,184 L66,70 M140,184 L136,80'),  # 1 saplar
    e(80, 164, 18, 5, 20) + e(120, 160, 18, 5, -20) + e(84, 130, 14, 4, 20) + e(118, 126, 14, 4, -20),  # 2 yapraklar
    ''.join(p(f'M{x},{y} L{x + 26 * s},{y + 6} C{x + 32 * s},{y + 2} {x + 32 * s},{y + 16} {x + 26 * s},{y + 14} Z') for x, y, s in ((100, 36, 1), (100, 54, -1), (100, 72, 1), (100, 90, -1), (100, 108, 1))),  # 3 ortadaki boru çiçekler
    ''.join(p(f'M{x},{y} L{x + 20 * s},{y + 5} C{x + 25 * s},{y + 2} {x + 25 * s},{y + 13} {x + 20 * s},{y + 11} Z') for x, y, s in ((65, 76, -1), (65, 96, 1), (137, 86, 1), (137, 106, -1))),  # 4 yan çiçekler
    ''.join(c(x, y, 3) for x, y in ((100, 28), (66, 68), (136, 78))),  # 5 tomurcuklar
])

CICEKLI_AT = C([
    cizgi('M0,188 L200,188') + cicek5(20, 176, 0.5) + cicek5(184, 178, 0.45),  # 0 zemin, çiçekler
    r(58, 130, 10, 56, 3) + r(74, 132, 10, 54, 3) + r(120, 132, 10, 54, 3) + r(136, 130, 10, 56, 3),  # 1 bacaklar
    p('M44,112 C30,120 26,150 34,164 C42,150 44,132 52,124 Z'),  # 2 kuyruk
    e(98, 120, 54, 26),  # 3 gövde
    p('M130,110 C136,86 144,64 156,50 L172,60 C160,76 152,96 148,118 Z'),  # 4 boyun
    p('M154,48 C160,34 180,34 192,54 C198,66 194,74 184,74 C174,72 160,64 154,48 Z') + p('M160,40 L162,26 L170,38 Z'),  # 5 baş, kulak
    nokta(172, 50, 3) + e(188, 66, 2, 2) + cizgi('M146,60 C140,70 136,84 132,100'),  # 6 göz, burun, yele
    cicek5(162, 32, 0.4) + cicek5(176, 34, 0.4) + ''.join(cicek5(x, y, 0.4) for x, y in ((138, 102), (146, 84), (154, 66))),  # 7 çiçek taç ve boyundaki çelenk
])

CICEKLI_TILKI = C([
    r(0, 184, 200, 12, 2),  # 0 zemin
    p('M120,180 C160,182 190,160 186,130 C182,110 160,110 156,126 C170,130 172,150 150,160 C138,166 126,170 120,180 Z'),  # 1 kabarık kuyruk
    e(96, 140, 36, 44),  # 2 oturan gövde
    p('M80,120 C90,150 102,150 112,120 C110,160 82,160 80,120 Z'),  # 3 beyaz göğüs
    ayna(p('M70,56 L66,24 L90,46 Z')),  # 4 kulaklar
    p('M62,60 C62,40 138,40 138,60 C138,84 112,100 100,104 C88,100 62,84 62,60 Z'),  # 5 sivri yüz
    ayna(nokta(86, 62, 4)) + c(100, 92, 5),  # 6 gözler, burun
    cicek5(76, 40, 0.45) + cicek5(124, 40, 0.45) + cicek5(170, 140, 0.5) + cicek5(100, 176, 0.5),  # 7 kulaklardaki ve kuyruktaki çiçekler
])


for _ad, _adim in ((GULET, [[1], [2], [3], [4], [5, 6], [0, 7]]),
                   (KESTANE_KABAGI, [[1], [2], [3], [4, 5], [0]]),
                   (MAVI_TOP_DIKENI, [[1], [3], [4], [6], [5], [2], [0]]),
                   (KULE_YAPAN_DINOZOR, [[7, 8], [4], [5], [6], [3, 1, 2], [0, 9]]),
                   (KIZAKLI_BAYKUS, [[6], [5], [7], [3, 4], [1, 2], [0]])):
    _ad['adimlar'] = _adim


YENI = {
    'manul': MANUL, 'takin': TAKIN, 'ekidna': EKIDNA, 'koati': KOATI, 'turako': TURAKO,
    'sekreter-kusu': SEKRETER_KUSU, 'yalicapkini': YALICAPKINI, 'bilbi': BILBI, 'pabuc-gagali': PABUC_GAGALI,
    'dikdik': DIKDIK,
    'kardan-hipopotam': KARDAN_HIPOPOTAM, 'kardan-horoz': KARDAN_HOROZ, 'kardan-salyangoz': KARDAN_SALYANGOZ,
    'kardan-yengec': KARDAN_YENGEC, 'kizakli-baykus': KIZAKLI_BAYKUS, 'kayakci-maymun': KAYAKCI_MAYMUN,
    'patenci-zurafa': PATENCI_ZURAFA, 'karli-kopek-kulubesi': KARLI_KOPEK_KULUBESI,
    'karli-bahce-kapisi': KARLI_BAHCE_KAPISI, 'karli-cit': KARLI_CIT,
    'gulet': GULET, 'carpisan-araba': CARPISAN_ARABA, 'esek-arabasi': ESEK_ARABASI, 'mars-gezgini': MARS_GEZGINI,
    'kurek-teknesi': KUREK_TEKNESI, 'gunes-enerjili-araba': GUNES_ENERJILI_ARABA, 'yatik-bisiklet': YATIK_BISIKLET,
    'tarak-gemisi': TARAK_GEMISI, 'el-arabasi': EL_ARABASI, 'deniz-ambulansi': DENIZ_AMBULANSI,
    'agac-domatesi': AGAC_DOMATESI, 'seker-elmasi': SEKER_ELMASI, 'yilan-meyvesi': YILAN_MEYVESI,
    'kan-portakali': KAN_PORTAKALI, 'yenidunya': YENIDUNYA, 'kocayemis': KOCAYEMIS, 'bambu-filizi': BAMBU_FILIZI,
    'lotus-koku': LOTUS_KOKU, 'wasabi': WASABI, 'kestane-kabagi': KESTANE_KABAGI,
    'cicek-toplayan-dinozor': CICEK_TOPLAYAN_DINOZOR, 'tohum-eken-dinozor': TOHUM_EKEN_DINOZOR,
    'kule-yapan-dinozor': KULE_YAPAN_DINOZOR, 'mektup-yazan-dinozor': MEKTUP_YAZAN_DINOZOR,
    'balon-sisiren-dinozor': BALON_SISIREN_DINOZOR, 'bulut-izleyen-dinozor': BULUT_IZLEYEN_DINOZOR,
    'kus-besleyen-dinozor': KUS_BESLEYEN_DINOZOR, 'kalimbaci-dinozor': KALIMBACI_DINOZOR,
    'kastanyetci-dinozor': KASTANYETCI_DINOZOR, 'resim-asan-dinozor': RESIM_ASAN_DINOZOR,
    'kaplan-zambagi': KAPLAN_ZAMBAGI, 'kantaron': KANTARON, 'klivya': KLIVYA, 'mavi-top-dikeni': MAVI_TOP_DIKENI,
    'mum-cicegi': MUM_CICEGI, 'zencefil-cicegi': ZENCEFIL_CICEGI, 'kum-zambagi': KUM_ZAMBAGI, 'penstemon': PENSTEMON,
    'cicekli-at': CICEKLI_AT, 'cicekli-tilki': CICEKLI_TILKI,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
