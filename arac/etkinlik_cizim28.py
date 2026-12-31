"""Parti 28 (31 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar x=100’e göre simetrik çizildi.
Dinozorlar yere basar: _d(x, y, s) için y = zemin − 180·s, x ≥ −2.
"""
import math

from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, cokgen, yildiz, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim3 import rr, ucgen
from etkinlik_cizim4 import g
from etkinlik_cizim9 import _d
from etkinlik_cizim20 import _kar, _teker, _karli_yer
from etkinlik_cizim27 import _yer, _yol, _bulut, _cicek, _kabin, _cam, _dalgali, _gunes


def _cim(y=186):
    return cizgi(f'M0,{y} L200,{y}') + cizgi(f'M24,{y} l3,-9 l3,9 M170,{y} l3,-9 l3,9')


def _yaprak(x, y, L=16, a=0):
    return g(x, y, p(f'M0,0 C{L * 0.3},-{L * 0.35} {L * 0.7},-{L * 0.35} {L},0 C{L * 0.7},{L * 0.35} {L * 0.3},{L * 0.35} 0,0 Z'), 1, a)


# ================= Hayvanlar =================

TARLA_KUSU = C([
    _cim(186) + cizgi('M150,186 C152,160 150,140 156,120 M170,186 C168,166 172,150 168,132'),  # 0 tarla, ekin sapları
    p('M60,128 L22,120 L28,136 L62,140 Z'),  # 1 kuyruk
    cizgi('M90,150 l-4,34 l-8,2 M104,150 l4,34 l8,2'),  # 2 bacaklar
    e(92, 132, 38, 22, -8),  # 3 gövde
    p('M66,126 C82,112 106,114 114,130 C96,140 76,138 66,126 Z') + cizgi('M80,128 l10,4 M92,124 l10,6'),  # 4 kanat
    c(126, 102, 18),  # 5 baş
    p('M116,88 L122,66 L132,86 Z'),  # 6 tepe tüyü
    p('M142,102 L158,106 L142,110 Z') + nokta(130, 98, 2.5) + c(84, 144, 2) + c(100, 146, 2) + c(110, 140, 2),  # 7 gaga, göz, çizgiler
    c(156, 116, 6) + c(168, 130, 5) + c(150, 140, 5),  # 8 başaklar
], adimlar=[[3], [5], [6], [1], [4], [7], [2], [0, 8]])

BILDIRCIN = C([
    _cim(186) + e(160, 182, 22, 6),  # 0 yer, taş
    cizgi('M92,160 l-4,24 M108,160 l4,24'),  # 1 bacaklar
    e(98, 136, 46, 32),  # 2 tombul gövde
    p('M66,128 C80,112 110,114 120,132 C100,144 78,142 66,128 Z') + cizgi('M76,130 l14,2 M86,124 l14,4'),  # 3 kanat
    c(140, 96, 20),  # 4 baş
    cizgi('M138,76 C140,62 150,58 154,64') + e(154, 66, 5, 4),  # 5 başındaki tüy damlası
    p('M158,96 L170,100 L158,104 Z') + nokta(146, 92, 2.5) + cizgi('M128,104 C136,112 148,112 156,106'),  # 6 gaga, göz, gerdan
    c(70, 148, 2.5) + c(84, 156, 2.5) + c(100, 160, 2.5) + c(116, 156, 2.5),  # 7 benekler
])

CALI_KUSU = C([
    cizgi('M0,170 C60,160 140,180 200,168') + _yaprak(30, 164, 18, -20) + _yaprak(160, 172, 18, 10),  # 0 dal, yapraklar
    p('M78,120 L60,70 L74,72 L90,116 Z'),  # 1 dik kuyruk
    cizgi('M98,156 l-4,12 M112,156 l2,12'),  # 2 ayaklar
    c(104, 132, 28),  # 3 yuvarlak gövde
    p('M84,128 C94,116 116,118 120,132 C104,140 90,138 84,128 Z') + cizgi('M92,130 l18,2'),  # 4 kanat
    c(132, 104, 15),  # 5 baş
    p('M146,102 L160,104 L146,108 Z') + nokta(136, 100, 2.5) + cizgi('M124,94 C132,90 140,92 146,96'),  # 6 gaga, göz, kaş çizgisi
])

KARA_KURBAGASI = C([
    _cim(186) + ayna(e(30, 182, 20, 6)),  # 0 yer, taşlar
    ayna(p('M60,150 C34,156 26,176 40,184 L74,184 Z')),  # 1 arka bacaklar
    e(100, 142, 50, 38),  # 2 gövde
    ayna(r(72, 162, 12, 22, 5) + e(76, 184, 12, 4)),  # 3 ön ayaklar
    ayna(c(78, 104, 13)),  # 4 iri gözler
    ayna(nokta(78, 104, 5)) + cizgi('M70,132 C90,144 110,144 130,132'),  # 5 göz bebekleri, ağız
    ayna(c(76, 152, 4) + c(90, 164, 3) + c(122, 120, 3)) + c(100, 160, 4),  # 6 siğiller
])

KALKAN_BALIGI = C([
    p('M0,176 C50,168 150,184 200,172 L200,196 L0,196 Z') + cizgi('M30,176 C28,160 34,150 30,140 M170,174 C172,160 166,150 170,138'),  # 0 kumlu dip, otlar
    p('M44,110 L14,90 L20,110 L14,130 Z'),  # 1 kuyruk
    p('M44,110 C60,60 140,56 166,96 C176,112 166,140 140,152 C100,168 54,150 44,110 Z'),  # 2 yassı gövde
    cizgi('M60,96 C90,70 140,68 160,92 M60,124 C90,150 140,150 156,130'),  # 3 yüzgeç kenarı
    c(140, 98, 6) + c(150, 112, 6) + nokta(140, 98, 2.5) + nokta(150, 112, 2.5),  # 4 iki göz aynı yüzde
    cizgi('M162,124 l-8,2'),  # 5 ağız
    c(90, 100, 4) + c(110, 120, 5) + c(80, 124, 3) + c(118, 96, 3) + c(100, 136, 3),  # 6 benekler
])

LEVREK = C([
    p('M0,170 C40,160 80,178 120,168 C150,160 180,174 200,166 L200,196 L0,196 Z'),  # 0 deniz dibi
    p('M40,100 L10,76 L16,100 L10,124 Z'),  # 1 kuyruk
    p('M74,74 L84,54 L96,56 L104,52 L114,56 L118,72 Z') + p('M122,76 L132,62 L142,78 Z'),  # 2 dikenli sırt yüzgeçleri
    p('M38,100 C60,70 130,64 170,84 C184,92 184,106 172,112 C130,128 62,124 38,100 Z'),  # 3 gövde
    p('M96,118 L90,132 L110,120 Z') + p('M134,104 L126,120 L146,108 Z'),  # 4 alt yüzgeçler
    cizgi('M150,84 C144,94 144,104 150,112') + cizgi('M56,100 C90,104 130,102 150,96'),  # 5 solungaç, yan çizgi
    nokta(164, 92, 3) + cizgi('M182,100 l-10,2'),  # 6 göz, ağız
], adimlar=[[3], [1], [2], [4], [5], [6], [0]])

MERCAN = C([
    p('M0,180 C60,172 140,172 200,180 L200,196 L0,196 Z'),  # 0 kumlu dip
    ayna(cizgi('M92,180 C90,150 70,130 60,100 M76,138 C60,130 46,120 40,96 M66,116 C74,96 72,80 78,64')),  # 1 dallar (çizgi)
    ayna(p('M90,180 C88,150 66,130 56,104 L64,100 C74,126 94,146 98,180 Z')),  # 2 kalın kollar
    ayna(c(60, 100, 9) + c(40, 94, 8) + c(78, 62, 8)),  # 3 uç yumrular
    c(100, 74, 12) + r(96, 84, 8, 96, 4),  # 4 orta kol
    ayna(p('M24,150 C30,140 42,144 40,152 C38,162 26,162 24,150 Z') + nokta(30, 150, 2)) + ayna(c(150, 46, 3) + c(144, 34, 2)),  # 5 küçük balıklar, kabarcıklar
])

MARABU = C([
    p('M0,178 C50,170 150,184 200,174 L200,196 L0,196 Z'),  # 0 bataklık kenarı
    cizgi('M96,130 L92,180 L82,184 M112,130 L116,180 L126,184'),  # 1 uzun bacaklar
    p('M70,110 C60,80 80,60 110,62 C140,64 150,90 140,120 C130,138 84,138 70,110 Z'),  # 2 gövde
    p('M76,104 C90,84 120,84 132,104 C116,116 90,116 76,104 Z') + cizgi('M88,104 l10,6 M104,100 l10,8'),  # 3 kanat
    p('M126,72 C128,58 132,48 132,40 L142,40 C142,50 140,62 138,74 Z') + e(134, 82, 9, 12),  # 4 çıplak boyun, kese
    c(138, 34, 11),  # 5 baş
    p('M146,30 L186,50 L146,40 Z') + nokta(140, 30, 2),  # 6 kalın uzun gaga, göz
])

PANDA_YAVRUSU = C([
    _cim(186) + ayna(cizgi('M18,186 C20,150 16,120 22,90') + cizgi('M14,140 l8,4 M18,110 l8,4')),  # 0 yer, bambular
    ayna(e(76, 168, 16, 14)),  # 1 arka ayaklar
    e(100, 142, 38, 36),  # 2 gövde
    ayna(e(66, 134, 12, 20, 20)),  # 3 kollar
    ayna(c(74, 66, 12)),  # 4 kulaklar
    c(100, 90, 32),  # 5 baş
    ayna(e(88, 88, 8, 10, 20)) + ayna(nokta(88, 88, 3)) + e(100, 102, 6, 4) + cizgi('M94,110 q6,4 12,0'),  # 6 göz lekeleri, burun, ağız
    e(100, 140, 10, 8) + cizgi('M92,134 l16,0'),  # 7 kucağındaki bambu parçası
])

KUM_KEDISI = C([
    p('M0,170 C50,150 110,160 150,172 C170,178 190,174 200,168 L200,196 L0,196 Z') + e(164, 170, 18, 8),  # 0 kum tepesi, taş
    cizgi('M66,146 C40,156 26,144 30,126') + cizgi('M30,136 l6,2 M31,130 l6,2'),  # 1 halkalı kuyruk
    e(98, 136, 38, 26),  # 2 gövde
    ayna(p('M60,64 L56,30 L84,56 Z')) ,  # 3 kocaman kulaklar
    c(100, 82, 30),  # 4 geniş baş
    ayna(e(88, 80, 6, 8) + nokta(88, 82, 3)) + p('M96,94 L104,94 L100,99 Z') + cizgi('M100,99 l0,5 M92,106 q8,4 16,0') + ayna(cizgi('M88,98 l-20,-2 M88,102 l-18,4')),  # 5 yüz
    r(76, 146, 12, 16, 5) + r(108, 146, 12, 16, 5),  # 6 ön patiler
])


# ================= Kış =================

KARDAN_FARE = C([
    _yer(),  # 0 karlı yer
    cizgi('M140,170 C170,166 186,150 184,128'),  # 1 kuyruk
    e(100, 152, 42, 30),  # 2 kar gövde
    r(70, 118, 60, 10, 4) + ayna(cizgi('M82,128 l0,14')),  # 3 atkı
    ayna(c(72, 74, 15) + c(72, 74, 8)),  # 4 yuvarlak kulaklar
    c(100, 94, 26),  # 5 kar baş
    ayna(nokta(90, 88, 3)) + c(100, 102, 4) + ayna(cizgi('M92,104 l-16,-2 M92,108 l-14,4')),  # 6 gözler, burun, bıyıklar
    _kar((30, 40), (170, 40), (40, 110)),  # 7 kar taneleri
])

KARDAN_KARGA = C([
    _karli_yer(186) + cizgi('M150,186 L150,160 M136,160 L164,160'),  # 0 karlı yer, çit
    p('M66,150 L30,160 L36,170 L66,164 Z'),  # 1 kuyruk
    e(96, 154, 36, 28),  # 2 kar gövde
    p('M72,146 C84,130 108,132 116,148 C98,158 80,158 72,146 Z'),  # 3 kanat
    c(118, 106, 24),  # 4 kar baş
    r(98, 84, 40, 8, 3) + r(104, 62, 28, 24, 3),  # 5 şapka
    p('M140,104 L170,112 L140,118 Z') + nokta(124, 102, 3) + r(98, 126, 40, 8, 3),  # 6 gaga, göz, atkı
    _kar((30, 40), (60, 80), (170, 50)),  # 7 kar
])

KARDAN_BALIK = C([
    _karli_yer(186),  # 0 karlı yer
    p('M54,130 L20,104 L28,130 L20,156 Z'),  # 1 kar kuyruğu
    e(104, 132, 56, 36),  # 2 kar gövde
    p('M92,98 L104,76 L124,98 Z') + p('M96,166 L104,182 L118,166 Z'),  # 3 yüzgeçler
    r(130, 108, 10, 50, 4) + cizgi('M135,158 l-6,14 M135,158 l6,14'),  # 4 atkı
    nokta(146, 120, 4) + cizgi('M152,146 C158,146 162,142 162,138'),  # 5 taş göz, gülen ağız
    r(132, 70, 34, 8, 3) + r(138, 52, 22, 20, 3),  # 6 şapka
    _kar((40, 50), (170, 40), (70, 80)),  # 7 kar
], adimlar=[[2], [1], [3], [5], [4], [6], [0, 7]])

KARDAN_KERTENKELE = C([
    _karli_yer(186),  # 0 karlı yer
    p('M50,160 C30,164 16,156 10,144 C24,150 38,150 52,148 Z'),  # 1 kıvrık kuyruk
    ayna(e(70, 176, 10, 6)) + e(130, 176, 10, 6),  # 2 ayaklar
    e(96, 158, 50, 20),  # 3 uzun kar gövde
    e(152, 136, 26, 18, -15),  # 4 kar baş
    nokta(158, 128, 3) + cizgi('M164,144 C170,144 174,140 176,136') + r(120, 140, 12, 30, 4),  # 5 göz, ağız, atkı
    r(140, 108, 30, 8, 3) + c(155, 104, 8),  # 6 bere
    _kar((40, 60), (90, 40), (170, 60)),  # 7 kar
])

KAYAKCI_ORDEK = C([
    p('M0,140 L200,186 L200,196 L0,196 Z'),  # 0 karlı yamaç
    cizgi('M30,150 L170,182') + cizgi('M40,138 L180,170'),  # 1 kayaklar
    cizgi('M90,154 L92,140 M120,160 L122,146'),  # 2 bacaklar
    e(104, 120, 32, 24, 10),  # 3 gövde
    p('M90,114 C100,104 118,106 122,118 C108,126 96,124 90,114 Z'),  # 4 kanat
    c(132, 86, 16) + p('M146,88 L164,92 L146,98 Z'),  # 5 baş, gaga
    nokta(136, 82, 2.5) + r(120, 66, 26, 8, 3) + c(133, 64, 5) + cizgi('M70,110 L56,166 M138,120 L150,176'),  # 6 göz, bere, batonlar
], adimlar=[[3], [5], [4], [2], [1], [6], [0]])

PATENCI_KURBAGA = C([
    e(100, 180, 96, 12) + cizgi('M30,178 C60,184 80,184 100,178 M120,182 C140,186 160,186 180,180'),  # 0 buzlu göl, iz
    cizgi('M80,150 L74,166 M120,150 L130,166'),  # 1 bacaklar
    r(60, 166, 30, 6, 2) + r(116, 166, 30, 6, 2) + cizgi('M62,174 L90,174 M118,174 L146,174'),  # 2 patenler
    e(100, 126, 34, 30),  # 3 gövde
    r(70, 104, 60, 10, 4) + cizgi('M120,114 l10,24'),  # 4 atkı
    e(100, 86, 30, 20),  # 5 baş
    c(84, 66, 10) + c(116, 66, 10) + nokta(84, 66, 4) + nokta(116, 66, 4) + cizgi('M86,94 q14,8 28,0'),  # 6 gözler, ağız
    cizgi('M66,120 L40,104 M134,120 L160,104'),  # 7 açık kollar
])

KIZAKLI_KOALA = C([
    p('M0,130 C60,140 140,170 200,176 L200,196 L0,196 Z'),  # 0 karlı yamaç
    p('M40,150 L160,172 L156,182 L36,160 Z') + cizgi('M30,146 C34,140 40,140 42,146 M52,162 l-4,12 M140,178 l-4,12'),  # 1 kızak
    e(100, 140, 32, 26),  # 2 gövde
    ayna(c(74, 86, 14)) ,  # 3 tüylü kulaklar
    c(100, 104, 26),  # 4 baş
    e(100, 112, 8, 10) + ayna(nokta(90, 100, 3)),  # 5 iri burun, gözler
    r(76, 124, 48, 8, 3) + cizgi('M80,132 l-8,18'),  # 6 atkı
    _kar((30, 40), (170, 40), (150, 100)),  # 7 kar
])

KARLI_KUTUPHANE = C([
    _yer(),  # 0 karlı yer
    r(30, 90, 140, 96, 2),  # 1 bina
    p('M20,92 L100,48 L180,92 Z'),  # 2 alınlık çatı
    p('M24,92 C60,84 140,84 176,92 L176,98 L24,98 Z'),  # 3 çatıdaki kar
    ayna(r(40, 104, 12, 70) + r(62, 104, 12, 70)),  # 4 sütunlar
    r(88, 132, 24, 54, 12) + r(84, 110, 32, 16, 2),  # 5 kapı, tabela
    r(78, 178, 44, 8, 2) + ayna(r(90, 114, 6, 8) + r(98, 114, 4, 8)),  # 6 basamak, tabeladaki kitaplar
    c(100, 70, 8) + _kar((14, 30), (186, 30), (100, 20)),  # 7 yuvarlak pencere, kar
])

KARLI_ITFAIYE = C([
    _yol(186),  # 0 yol
    r(20, 80, 120, 106, 2) + p('M16,82 C60,74 100,74 144,82 L144,90 L16,90 Z'),  # 1 bina, çatıdaki kar
    r(32, 116, 44, 70, 2) + r(84, 116, 44, 70, 2) + cizgi('M32,132 L76,132 M32,148 L76,148 M84,132 L128,132 M84,148 L128,148'),  # 2 garaj kapıları
    r(56, 94, 48, 14, 2),  # 3 tabela
    r(146, 60, 30, 126, 2) + r(142, 52, 38, 10, 2),  # 4 kule
    r(154, 74, 14, 18, 2) + r(154, 104, 14, 18, 2) + c(161, 40, 8),  # 5 kule pencereleri, çan
    _kar((30, 40), (110, 30), (190, 30)) + cizgi('M184,186 L184,160 M178,160 L190,160'),  # 6 kar, yangın musluğu
])

KARLI_POSTANE = C([
    _yer(),  # 0 karlı yer
    r(36, 92, 128, 94, 2),  # 1 bina
    p('M28,94 L52,62 L148,62 L172,94 Z') + p('M30,94 C70,86 130,86 170,94 L170,100 L30,100 Z'),  # 2 çatı, kar
    r(86, 130, 28, 56, 2) + c(108, 160, 2),  # 3 kapı
    r(46, 112, 30, 26, 2) + r(124, 112, 30, 26, 2) + cizgi('M61,112 L61,138 M139,112 L139,138'),  # 4 pencereler
    p('M84,104 L116,104 L116,122 L84,122 Z') + cizgi('M84,104 L100,114 L116,104'),  # 5 zarf tabela
    r(14, 150, 18, 30, 6) + r(20, 180, 6, 6) + _kar((30, 30), (180, 40), (100, 30)),  # 6 posta kutusu, kar
])


# ================= Taşıtlar =================

CIFT_KATLI_TRAMVAY = C([
    r(0, 186, 200, 4, 1) + cizgi('M0,194 L200,194') + cizgi('M100,10 L100,34'),  # 0 raylar, katener
    cizgi('M100,34 L88,48 L112,48 Z'),  # 1 pantograf
    r(20, 48, 160, 126, 10),  # 2 iki katlı gövde
    cizgi('M20,108 L180,108') + r(20, 160, 160, 8, 2),  # 3 kat çizgisi, alt şerit
    r(30, 58, 26, 32, 3) + r(64, 58, 26, 32, 3) + r(98, 58, 26, 32, 3) + r(132, 58, 38, 32, 3),  # 4 üst pencereler
    r(30, 118, 26, 30, 3) + r(64, 118, 26, 30, 3) + r(98, 118, 30, 42, 2) + r(136, 118, 34, 30, 3),  # 5 alt pencereler, kapı
    _teker(52, 180, 9) + _teker(148, 180, 9) + c(172, 164, 4),  # 6 tekerlekler, far
])

HAVALIMANI_ITFAIYE = C([
    _yol(186),  # 0 pist
    r(10, 102, 150, 64, 10),  # 1 iri gövde
    p('M140,102 L178,102 L194,130 L194,166 L140,166 Z'),  # 2 kabin
    p('M148,110 L174,110 L186,130 L148,130 Z'),  # 3 ön cam
    r(30, 92, 40, 10, 3) + cizgi('M70,96 L120,70') + p('M120,70 L132,62 L128,76 Z'),  # 4 tavandaki su topu
    cizgi('M132,64 C150,48 170,46 190,52 M134,70 C154,58 172,58 190,64'),  # 5 su fışkırması
    r(22, 118, 110, 10, 2) + r(22, 136, 110, 10, 2),  # 6 yan şeritler
    _teker(40, 170, 14) + _teker(86, 170, 14) + _teker(160, 170, 14),  # 7 altı teker (görünen üç)
])

YUZEN_PAZAR_TEKNESI = C([
    _dalgali(162),  # 0 kanal suyu
    p('M10,140 L190,140 C180,160 160,166 140,166 L60,166 C40,166 20,160 10,140 Z'),  # 1 uzun tekne
    c(56, 130, 12) + c(80, 128, 12) + c(68, 118, 10),  # 2 meyve yığını
    p('M100,140 L104,120 L136,120 L140,140 Z') + e(120, 118, 18, 5),  # 3 sebze sepeti
    c(160, 104, 12) + p('M146,140 C146,120 174,120 174,140 Z'),  # 4 satıcı
    p('M130,96 C140,74 180,74 190,96 Z') + cizgi('M160,96 L160,82'),  # 5 hasır şapka
    cizgi('M188,112 L168,160') + e(186, 106, 6, 10, 20),  # 6 kürek
    cizgi('M0,40 L200,40') + ayna(cizgi('M20,40 l0,10 M60,40 l0,10')) + p('M30,40 L50,40 L40,52 Z'),  # 7 kanal üstü süs ipi
])

FRIGORIFIK_KAMYON = C([
    _yol(),  # 0 yol
    r(10, 74, 120, 88, 4),  # 1 soğuk kasa
    r(108, 54, 26, 20, 3) + cizgi('M114,60 l14,8 M114,68 l14,-8'),  # 2 soğutucu ünite
    cokgen(yildiz(60, 116, 22, 9, 6)),  # 3 kar tanesi işareti
    _kabin(132, 110, 56, 52),  # 4 kabin
    _cam(140, 118),  # 5 cam
    _teker(40, 166, 15) + _teker(96, 166, 15) + _teker(166, 166, 15),  # 6 tekerlekler
])

ILACLAMA_TRAKTORU = C([
    _cim(186) + cizgi('M10,186 l4,-12 l4,12 M40,186 l4,-12 l4,12'),  # 0 tarla
    r(70, 104, 76, 48, 6) + r(140, 122, 40, 30, 4),  # 1 traktör gövdesi, motor
    r(88, 62, 46, 42, 3) + r(94, 68, 34, 26, 2),  # 2 kabin, cam
    e(36, 120, 30, 22) + r(30, 94, 12, 8, 2),  # 3 ilaç tankı
    cizgi('M6,146 L70,146') + ayna(cizgi('M14,146 l-4,10 M34,146 l0,10')) + cizgi('M54,146 l4,10'),  # 4 püskürtme kolu, memeler
    _teker(100, 160, 26) + _teker(168, 166, 18),  # 5 büyük ve küçük tekerlek
    cizgi('M160,122 L160,104') + c(160, 98, 6),  # 6 egzoz, duman
])

DORT_KISILIK_BISIKLET = C([
    _yol(186),  # 0 yol
    r(14, 56, 172, 10, 3) + cizgi('M26,66 L26,96 M174,66 L174,96') + ayna(cizgi('M40,66 l0,-6 M70,66 l0,-6')),  # 1 tente
    r(18, 128, 164, 10, 3) + cizgi('M40,138 L40,160 M160,138 L160,160'),  # 2 şasi
    _teker(40, 166, 18) + _teker(160, 166, 18),  # 3 tekerlekler
    r(30, 100, 60, 28, 4) + r(110, 100, 60, 28, 4),  # 4 iki koltuk
    c(52, 84, 10) + c(76, 84, 10) + c(124, 84, 10) + c(148, 84, 10),  # 5 dört yolcu başı
    cizgi('M90,120 L104,112 M150,120 L164,112') + c(100, 150, 5) + c(130, 150, 5),  # 6 direksiyon, pedallar
])

CAPA_MAKINESI = C([
    p('M0,176 C40,170 80,182 120,174 C150,168 180,178 200,172 L200,196 L0,196 Z') + cizgi('M10,186 C40,182 60,190 90,186'),  # 0 toprak
    cizgi('M130,120 L188,64 M120,112 L178,56') + r(170, 50, 24, 10, 4),  # 1 iki uzun sap
    r(84, 100, 54, 40, 6),  # 2 motor
    r(92, 84, 30, 16, 3) + c(126, 92, 5),  # 3 depo, kapak
    c(76, 160, 20) + ayna(cizgi('M60,160 l-8,-6')) + cizgi('M56,160 L96,160 M76,140 L76,180 M62,146 L90,174 M90,146 L62,174'),  # 4 çapa bıçakları
    _teker(138, 160, 16),  # 5 tekerlek
    c(54, 136, 4) + c(46, 126, 3) + c(100, 152, 3),  # 6 sıçrayan toprak
])

ARAZOZ = C([
    _yol(),  # 0 yol
    e(70, 120, 62, 34),  # 1 su tankı
    cizgi('M18,120 L122,120') + r(56, 80, 28, 8, 3),  # 2 tank çizgisi, kapak
    _kabin(132, 106, 56, 54),  # 3 kabin
    _cam(140, 114),  # 4 cam
    r(10, 154, 30, 6, 2) + cizgi('M12,160 C0,170 4,180 10,186 M24,160 C20,172 22,180 26,186 M36,160 C40,172 38,180 44,186'),  # 5 püskürtücü, su
    _teker(70, 164, 15) + _teker(162, 164, 15),  # 6 tekerlekler
])

SURUCUSUZ_ARABA = C([
    _yol(186) + cizgi('M20,189 l20,0 M80,189 l20,0 M140,189 l20,0'),  # 0 yol çizgileri
    p('M12,150 C12,128 30,118 54,116 L70,96 C80,86 124,86 140,96 L160,116 C180,118 190,130 190,150 L190,166 L12,166 Z'),  # 1 gövde
    p('M76,100 L100,100 L100,116 L62,116 Z') + p('M106,100 L130,100 L146,116 L106,116 Z'),  # 2 camlar
    r(86, 74, 30, 14, 6) + cizgi('M101,74 L101,66') + c(101, 62, 4),  # 3 tavan algılayıcısı
    cizgi('M120,60 C130,52 140,52 148,58 M124,48 C136,38 150,40 160,50'),  # 4 sinyal halkaları
    r(176, 132, 12, 8, 3) + r(12, 132, 10, 8, 3),  # 5 farlar
    _teker(52, 166, 16) + _teker(150, 166, 16),  # 6 tekerlekler
], adimlar=[[1], [2], [6], [5], [3], [4], [0]])

HAVA_KIZAGI = C([
    _karli_yer(184),  # 0 karlı düzlük
    p('M20,150 L150,150 C166,150 176,140 180,130 L40,130 C30,130 20,138 20,150 Z'),  # 1 gövde
    cizgi('M14,168 L170,168 C180,168 186,162 186,156') + cizgi('M50,150 L50,168 M130,150 L130,168'),  # 2 kızak ayakları
    p('M60,130 L72,104 L124,104 L136,130 Z') + p('M76,110 L98,110 L98,126 L70,126 Z'),  # 3 kabin, cam
    r(14, 112, 16, 18, 3),  # 4 motor
    e(14, 90, 6, 28) + e(14, 138, 6, 6, 0) + c(14, 112, 4),  # 5 pervane
    cizgi('M2,70 C0,80 0,100 2,110 M26,70 C28,80 28,100 26,110'),  # 6 dönüş çizgileri
], adimlar=[[1], [2], [3], [4], [5], [6], [0]])


# ================= Meyve ve sebzeler =================

KAKULE = C([
    r(10, 160, 180, 10, 4),  # 0 tahta
    p('M40,150 C30,120 46,96 70,90 C88,112 80,140 60,156 Z') + cizgi('M62,94 C66,120 62,140 54,154'),  # 1 büyük kapsül
    p('M100,150 C96,124 110,106 128,104 C138,124 132,146 116,156 Z') + cizgi('M126,108 C126,126 122,142 114,154'),  # 2 ikinci kapsül
    p('M140,154 C140,136 152,126 166,126 C172,140 166,154 154,160 Z'),  # 3 küçük kapsül
    e(70, 170, 30, 8) + c(56, 166, 3) + c(68, 166, 3) + c(80, 166, 3),  # 4 açılmış kapsül, tohumlar
    cizgi('M100,90 C110,70 130,60 150,62') + _yaprak(150, 62, 30, -10) + _yaprak(110, 74, 26, -60),  # 5 sap, yapraklar
])

TARCIN = C([
    r(10, 168, 180, 10, 4),  # 0 masa
    rr(30, 120, 120, 18, 9, -10) + e(36, 128, 6, 9, -10),  # 1 alttaki tarçın çubuğu
    rr(50, 100, 120, 18, 9, 8) + e(56, 98, 6, 9, 8),  # 2 üstteki tarçın çubuğu
    cizgi('M40,128 C44,124 48,128 46,132 M60,96 C64,92 68,96 66,100'),  # 3 kıvrımlar
    p('M120,168 C110,150 120,138 140,138 C160,138 170,150 160,168 Z') + e(140, 140, 20, 5),  # 4 kâse
    c(132, 140, 3) + c(144, 138, 3) + c(152, 142, 2),  # 5 toz tarçın
    cizgi('M160,60 C150,50 160,40 150,30 M176,64 C166,54 176,44 166,34') + c(36, 54, 12) + c(46, 46, 8),  # 6 koku, elma dilimi
])

HARDAL = C([
    _cim(186),  # 0 toprak
    cizgi('M100,186 L100,60 M100,140 L70,100 M100,120 L136,84 M100,100 L80,64'),  # 1 dallanan saplar
    _yaprak(100, 170, 34, -30) + _yaprak(100, 170, 34, -150),  # 2 alt yapraklar
    ''.join(c(x, y, 6) for x, y in [(100, 54), (92, 60), (108, 60), (70, 94), (64, 102), (76, 104), (136, 78), (144, 86), (130, 88), (80, 58), (74, 64), (86, 64)]),  # 3 küçük sarı çiçekler
    cizgi('M114,150 l20,-8 M86,130 l-18,-4'),  # 4 tohum kınları
    r(140, 150, 40, 36, 4) + r(144, 140, 32, 10, 3),  # 5 hardal kavanozu
])

KOLZA = C([
    p('M0,150 C60,140 140,140 200,150 L200,196 L0,196 Z'),  # 0 tarla
    ''.join(cizgi(f'M{x},150 L{x},{y}') for x, y in [(30, 90), (60, 70), (100, 60), (140, 72), (170, 88)]),  # 1 saplar
    ''.join(e(x, y, 12, 16) for x, y in [(30, 84), (60, 64), (100, 54), (140, 66), (170, 82)]),  # 2 sarı çiçek salkımları
    ''.join(c(x + dx, y + dy, 3) for x, y in [(30, 84), (60, 64), (100, 54), (140, 66), (170, 82)] for dx, dy in [(-4, -4), (4, 0), (-2, 6)]),  # 3 çiçekçikler
    _gunes(172, 30, 12),  # 4 güneş
    _yaprak(60, 120, 20, -30) + _yaprak(140, 116, 20, -150),  # 5 yapraklar
    cizgi('M20,170 C60,162 140,162 180,170 M10,186 C60,178 140,178 190,186'),  # 6 tarla sıraları
])

ARPA = C([
    _cim(186),  # 0 toprak
    cizgi('M70,186 C70,150 66,110 60,80 M100,186 L100,70 M130,186 C130,150 136,110 142,84'),  # 1 saplar
    ''.join(e(x, y - i * 9, 4, 6) for x, y in [(60, 84), (100, 74), (142, 88)] for i in range(4)),  # 2 taneler
    ''.join(cizgi(f'M{x},{y - i * 9} l-8,-20 M{x},{y - i * 9} l8,-20') for x, y in [(60, 84), (100, 74), (142, 88)] for i in range(2, 4)),  # 3 uzun kılçıklar
    _yaprak(70, 150, 30, -160) + _yaprak(130, 140, 30, -20),  # 4 yapraklar
    p('M150,186 C150,170 160,160 176,160 C192,160 198,172 196,186 Z') + cizgi('M156,172 L190,172'),  # 5 arpa çuvalı
])

DARI = C([
    _cim(186),  # 0 toprak
    cizgi('M80,186 C80,140 84,100 96,70 M120,186 C122,150 130,120 146,96'),  # 1 eğik saplar
    p('M96,70 C110,64 120,80 118,110 C114,130 104,130 100,112 C96,96 92,80 96,70 Z'),  # 2 büyük salkım
    p('M146,96 C156,94 162,108 160,128 C156,140 148,140 146,126 C144,114 142,102 146,96 Z'),  # 3 ikinci salkım
    ''.join(c(x, y, 2.5) for x, y in [(104, 84), (110, 96), (106, 108), (152, 108), (154, 120)]),  # 4 taneler
    _yaprak(80, 150, 36, -150) + _yaprak(122, 156, 30, -30),  # 5 yapraklar
    c(40, 60, 8) + p('M40,68 L36,80 L44,80 Z') + nokta(42, 58, 1.5) + p('M48,60 L54,62 L48,64 Z'),  # 6 küçük kuş
])

KINOA = C([
    _cim(186),  # 0 toprak
    cizgi('M100,186 L100,90 M100,150 L70,120 M100,140 L130,112'),  # 1 saplar
    _yaprak(100, 170, 30, -30) + _yaprak(100, 170, 30, -150),  # 2 alt yapraklar
    p('M100,40 C120,50 122,80 100,96 C78,80 80,50 100,40 Z'),  # 3 tepe salkımı
    p('M70,92 C84,96 84,118 70,124 C58,116 58,98 70,92 Z') + p('M130,84 C144,90 144,110 130,116 C118,108 118,92 130,84 Z'),  # 4 yan salkımlar
    ''.join(c(x, y, 2.5) for x, y in [(96, 56), (104, 66), (96, 78), (70, 104), (130, 98)]),  # 5 taneler
    p('M140,186 C136,170 150,162 170,162 C190,162 196,176 186,186 Z') + e(166, 164, 22, 5),  # 6 kinoa kâsesi
])

MELISA = C([
    r(60, 150, 80, 36, 6) + r(54, 140, 92, 12, 4),  # 0 saksı
    cizgi('M100,140 L100,60 M100,120 L70,90 M100,110 L132,82'),  # 1 saplar
    ''.join(g(x, y, p('M0,0 C10,-12 24,-12 30,0 C24,12 10,12 0,0 Z') + cizgi('M4,0 L26,0'), 1, a) for x, y, a in [(100, 60, -60), (100, 60, -120), (70, 90, -150), (70, 90, -100), (132, 82, -30), (132, 82, -80), (100, 120, -10), (100, 120, -170)]),  # 2 dişli yapraklar
    c(100, 56, 6),  # 3 tepe tomurcuğu
    cizgi('M30,150 C36,140 30,130 36,120 M44,150 C50,140 44,130 50,120'),  # 4 koku
    p('M150,184 L150,150 L184,150 L184,184 Z') + cizgi('M184,160 C196,160 196,176 184,176') + e(166, 150, 18, 4),  # 5 çay fincanı
])

EKMEK_AGACI = C([
    r(10, 176, 180, 10, 4),  # 0 masa
    ayna(_yaprak(100, 58, 50, -150)),  # 1 büyük yapraklar
    cizgi('M100,58 L100,74'),  # 2 sap
    c(100, 120, 48),  # 3 yuvarlak meyve
    ''.join(cizgi(f'M{100 + dx - 6},{120 + dy} l6,-5 l6,5') for dx in (-30, -15, 0, 15, 30) for dy in (-24, -8, 8, 24) if dx * dx + dy * dy < 1300),  # 4 pütürlü kabuk
    ayna(e(40, 170, 18, 8)),  # 5 dilimler
])

KURU_ERIK = C([
    p('M20,150 C20,180 180,180 180,150 Z') + e(100, 150, 80, 14),  # 0 kâse
    ''.join(e(x, y, 16, 12, a) for x, y, a in [(60, 140, -20), (92, 134, 10), (124, 140, -10), (150, 146, 20), (76, 124, 15), (110, 120, -15)]),  # 1 buruşuk kuru erikler
    ''.join(cizgi(f'M{x - 8},{y} C{x - 2},{y - 4} {x + 2},{y + 4} {x + 8},{y}') for x, y in [(60, 140), (92, 134), (124, 140), (150, 146), (76, 124), (110, 120)]),  # 2 kırışıklar
    e(150, 60, 20, 24) + cizgi('M150,36 C152,28 156,24 162,22') + _yaprak(156, 30, 22, -20),  # 3 taze erik
    cizgi('M140,52 C144,60 144,70 140,78'),  # 4 erik oluğu
    ''.join(c(x, 40, 2) for x in (40, 56, 72)) + cizgi('M30,60 C50,50 70,70 90,60'),  # 5 süs
])


# ================= Dinozorlar =================

YATAK_TOPLAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(112, 130, 84, 26, 3) + r(116, 156, 6, 32) + r(186, 156, 6, 32) + r(186, 106, 10, 50, 3),  # 1 yatak
    p('M112,130 C130,120 170,120 196,130 L196,142 L112,142 Z'),  # 2 düzeltilen yorgan
    e(130, 124, 16, 8),  # 3 yastık
    *_d(-2, 62, 0.7),  # 4–9 dinozor
    c(160, 60, 10) + cizgi('M160,50 L160,46 M168,52 l3,-3'),  # 10 duvardaki saat
])

OYUNCAK_TOPLAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    r(130, 136, 64, 52, 4) + r(126, 128, 72, 10, 3),  # 1 oyuncak kutusu
    c(146, 124, 10) + r(164, 108, 18, 24, 2) + cizgi('M173,108 L173,96'),  # 2 kutudaki top, blok, bayrak
    *_d(-2, 66, 0.66),  # 3–8 dinozor
    r(100, 168, 22, 20, 2) + c(110, 160, 0.1),  # 9 yerdeki küp
    p('M60,188 L76,168 L92,188 Z') + c(30, 178, 10),  # 10 yerdeki üçgen blok, top
])

ORDEK_BESLEYEN_DINOZOR = C([
    p('M100,170 C120,156 190,156 200,166 L200,196 L100,196 Z') + cizgi('M0,188 L100,188'),  # 0 gölet, zemin
    *_d(-2, 64, 0.68),  # 1–6 dinozor
    p('M140,160 C140,150 160,148 168,156 C176,150 186,154 182,164 Z') + c(166, 146, 8),  # 7 ördek
    p('M174,146 L184,148 L174,150 Z') + nokta(168, 144, 1.5),  # 8 ördek gagası, gözü
    c(108, 156, 2) + c(118, 162, 2) + c(128, 158, 2) + p('M76,148 L92,140 L96,152 L82,158 Z'),  # 9 ekmek kırıntıları, torba
])

EL_YIKAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(120, 120, 76, 68, 3),  # 0 zemin, dolap
    p('M116,120 L196,120 L190,134 L122,134 Z'),  # 1 lavabo
    cizgi('M170,120 L170,98 L150,98 L150,106'),  # 2 musluk
    *_d(-2, 62, 0.7),  # 3–8 dinozor
    cizgi('M150,108 L150,124 M146,110 L146,122') + ''.join(c(x, y, 4) for x, y in [(110, 108), (120, 98), (100, 98), (130, 88)]),  # 9 su, köpükler
    r(178, 104, 14, 10, 4),  # 10 sabun
])

ALISVERIS_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(-2, 64, 0.68),  # 1–6 dinozor
    p('M108,122 L192,122 L184,164 L116,164 Z') + cizgi('M100,112 L108,122 M116,164 L112,176 L184,176'),  # 7 alışveriş arabası
    _teker(122, 182, 5) + _teker(178, 182, 5),  # 8 tekerler
    c(132, 112, 10) + e(156, 110, 8, 14) + r(168, 100, 14, 22, 2) + cizgi('M156,96 l4,-8'),  # 9 karpuz, şişe, kutu
])

KAR_TANESI_YAKALAYAN_DINOZOR = C([
    _karli_yer(188),  # 0 karlı yer
    *_d(-2, 58, 0.72),  # 1–6 dinozor
    p('M108,106 C112,98 122,96 126,102 C122,108 112,110 108,106 Z'),  # 7 dışarı çıkan dil
    _kar((140, 40), (170, 70), (120, 30), (40, 30), (190, 110), (160, 140)),  # 8 kar taneleri
    r(64, 128, 30, 8, 3),  # 9 atkı
])

MODEL_UCAK_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(100, 138, 100, 8, 2) + cizgi('M108,146 L108,188 M192,146 L192,188'),  # 0 zemin, masa
    *_d(4, 82, 0.59),  # 1–6 dinozor
    e(150, 120, 34, 8) + p('M140,112 L150,92 L160,112 Z') + p('M176,118 L190,106 L190,124 Z'),  # 7 maket uçak
    c(118, 132, 4) + r(170, 128, 16, 10, 2),  # 8 yapıştırıcı, boya kutusu
    cizgi('M60,0 L60,22 M150,0 L150,40') + e(60, 30, 26, 7) + p('M54,24 L62,10 L70,24 Z') + p('M80,28 L90,20 L90,36 Z')
    + e(150, 50, 22, 6) + p('M146,45 L152,34 L158,45 Z'),  # 9 tavandan sarkan maket uçaklar
])

PIJAMA_GIYEN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(150, 140, 46, 48, 3),  # 0 zemin, komodin
    *_d(-2, 62, 0.7),  # 1–6 dinozor
    cizgi('M30,140 C40,150 60,152 80,148 M40,160 C50,166 66,166 76,162'),  # 7 pijama çizgileri
    p('M82,100 L114,66 L108,100 Z') + c(114, 66, 4),  # 8 gece külahı
    r(164, 116, 16, 24, 3) + p('M160,116 L184,116 L178,100 L166,100 Z') + _kar((60, 30), (40, 60)),  # 9 lamba, yıldız
])

RUZGAR_GULU_TUTAN_DINOZOR = C([
    _cim(188),  # 0 çimen
    *_d(-2, 60, 0.72),  # 1–6 dinozor
    cizgi('M90,150 L150,70'),  # 7 sap
    ''.join(g(150, 70, p('M0,0 L0,-26 C10,-20 12,-10 0,0 Z'), 1, a) for a in (0, 90, 180, 270)) + c(150, 70, 3),  # 8 rüzgâr gülü
    cizgi('M180,40 C186,36 192,40 196,36 M176,100 C182,96 188,100 194,96'),  # 9 rüzgâr
])

DOMATES_TOPLAYAN_DINOZOR = C([
    _cim(188),  # 0 bahçe
    cizgi('M150,188 L150,70 M176,188 L176,80') + cizgi('M150,110 L176,120 M150,150 L176,156'),  # 1 sırıklar
    _yaprak(150, 90, 18, -30) + _yaprak(176, 100, 18, 200) + _yaprak(150, 130, 18, 210),  # 2 yapraklar
    c(160, 100, 8) + c(170, 138, 8) + c(158, 166, 8),  # 3 domatesler
    *_d(-2, 64, 0.68),  # 4–9 dinozor
    p('M86,150 L130,150 L124,174 L92,174 Z') + cizgi('M90,150 C100,130 116,130 126,150') + c(104, 150, 7) + c(116, 148, 7),  # 10 sepet
])


# ================= Çiçekler =================

AFRIKA_PAPATYASI = C([
    ayna(p('M70,150 L76,186 L124,186 L130,150 Z')) + r(64, 140, 72, 12, 4),  # 0 saksı
    ayna(cizgi('M100,140 C96,116 86,100 70,86')) + cizgi('M100,140 L100,72'),  # 1 saplar
    ayna(_yaprak(100, 136, 30, -160)),  # 2 yapraklar
    ayna(_cicek(70, 82, 1.0, 8, 12)),  # 3 yan papatyalar
    _cicek(100, 62, 1.3, 10, 13),  # 4 orta papatya
    ayna(c(70, 82, 6)) + c(100, 62, 8),  # 5 koyu göbekler
])

AFRIKA_MENEKSESI = C([
    ayna(p('M66,140 L74,186 L126,186 L134,140 Z')) + r(60, 130, 80, 12, 4),  # 0 saksı
    ayna(e(64, 124, 30, 14, -20)) + ayna(e(84, 112, 24, 12, -50)),  # 1 tüylü yuvarlak yapraklar
    ayna(_cicek(78, 86, 0.6)) + _cicek(100, 78, 0.7),  # 2 küçük mor çiçekler
    ayna(_cicek(118, 98, 0.5)),  # 3 yan çiçekler
    ayna(cizgi('M40,40 l6,6 M34,60 l8,2')),  # 4 ışık çizgileri
])

BADEM_CICEGI = C([
    r(120, 140, 50, 46, 10) + e(145, 140, 25, 6),  # 0 vazo
    cizgi('M140,140 C120,110 90,90 40,70 M144,140 C150,100 160,70 180,40 M100,96 C96,80 100,60 110,40'),  # 1 dallar
    ''.join(_cicek(x, y, 0.55) for x, y in [(40, 70), (66, 82), (110, 40), (180, 40), (166, 64), (98, 66)]),  # 2 açmış çiçekler
    ''.join(e(x, y, 4, 6) for x, y in [(52, 74), (86, 92), (104, 54), (172, 52), (154, 84)]),  # 3 tomurcuklar
    cizgi('M20,186 L200,186'),  # 4 masa
    c(40, 170, 6) + c(70, 180, 5),  # 5 düşen yaprakçıklar
])

GULIBRISIM = C([
    _cim(186),  # 0 çimen
    p('M94,186 C96,160 96,130 92,110 L108,110 C104,130 104,160 106,186 Z'),  # 1 gövde
    _bulut(100, 82, 70, 14),  # 2 yayvan tepe
    ''.join(cizgi(f'M{x},{y} l-6,-12 M{x},{y} l0,-14 M{x},{y} l6,-12') for x, y in [(50, 70), (80, 50), (120, 46), (150, 66), (100, 90), (64, 100), (136, 98)]),  # 3 ipek püskül çiçekler
    ''.join(c(x, y, 3) for x, y in [(50, 70), (80, 50), (120, 46), (150, 66), (100, 90), (64, 100), (136, 98)]),  # 4 çiçek dipleri
    r(140, 160, 50, 8, 3) + cizgi('M146,168 L146,186 M184,168 L184,186'),  # 5 bank
])

ALTIN_YAGMUR = C([
    _cim(186) + r(20, 166, 40, 6, 2),  # 0 çimen, bank
    cizgi('M100,186 L100,60 M100,90 L50,50 M100,80 L156,44'),  # 1 gövde, dallar
    ''.join(cizgi(f'M{x},{y} L{x},{y + 40}') for x, y in [(60, 56), (80, 66), (120, 62), (140, 52), (100, 60)]),  # 2 sarkan salkım sapları
    ''.join(e(x, y + 8 + i * 10, 5, 4) for x, y in [(60, 56), (80, 66), (120, 62), (140, 52), (100, 60)] for i in range(4)),  # 3 sarı çiçekler
    _yaprak(50, 50, 24, -150) + _yaprak(156, 44, 24, -20),  # 4 yapraklar
    c(170, 150, 10) + p('M170,160 L164,176 L176,176 Z'),  # 5 çiçek koklayan kuşçuk
])

CICEKLI_AHTAPOT = C([
    p('M0,180 C60,172 140,172 200,180 L200,196 L0,196 Z'),  # 0 kumlu dip
    ayna(p('M76,120 C50,140 40,170 20,176 C40,176 60,156 86,130 Z') + p('M88,130 C80,156 76,172 62,184 C80,180 92,160 96,134 Z')),  # 1 kollar
    e(100, 96, 40, 40),  # 2 baş
    ayna(c(86, 96, 7) + nokta(86, 98, 3)) + cizgi('M90,116 q10,8 20,0'),  # 3 gözler, gülümseme
    ayna(_cicek(74, 58, 0.5)) + _cicek(100, 52, 0.6),  # 4 çiçek tacı
    ayna(c(56, 30, 3) + c(48, 20, 2)),  # 5 kabarcıklar
])

CICEKLI_PAPAGAN = C([
    cizgi('M10,150 L190,150'),  # 0 tünek
    p('M90,150 L80,196 L96,196 L102,150 Z'),  # 1 uzun kuyruk
    e(100, 116, 24, 34),  # 2 gövde
    p('M80,104 C70,130 80,150 96,150 C88,130 88,116 80,104 Z'),  # 3 kanat
    c(104, 74, 20),  # 4 baş
    p('M118,72 C130,70 132,84 120,90 Z') + nokta(108, 70, 3),  # 5 kıvrık gaga, göz
    _cicek(96, 52, 0.55) + _cicek(116, 56, 0.45),  # 6 başında çiçekler
    _cicek(40, 120, 0.7) + _cicek(160, 120, 0.7),  # 7 yan çiçekler
], adimlar=[[2], [4], [5], [3], [1], [0], [6, 7]])

CICEKLI_FARE = C([
    _cim(186),  # 0 çimen
    cizgi('M60,170 C30,176 20,160 26,146'),  # 1 kuyruk
    e(100, 150, 40, 30),  # 2 gövde
    c(84, 92, 14) + c(124, 92, 14),  # 3 kulaklar
    c(104, 116, 26),  # 4 baş
    nokta(96, 112, 3) + nokta(114, 112, 3) + c(105, 124, 3) + cizgi('M96,126 l-14,-2 M114,126 l14,-2'),  # 5 yüz
    p('M130,160 C140,140 150,120 160,110') + _cicek(160, 104, 0.6),  # 6 elindeki çiçek
    _cicek(30, 120, 0.5) + _cicek(176, 150, 0.45),  # 7 çevredeki çiçekler
], adimlar=[[2], [4], [3], [5], [1], [6], [0, 7]])

CICEKLI_YENGEC = C([
    p('M0,176 C60,168 140,168 200,176 L200,196 L0,196 Z'),  # 0 kum
    ayna(cizgi('M70,150 L44,166 L36,180 M74,158 L54,176 L50,188 M66,140 L40,150 L30,162')),  # 1 bacaklar
    ayna(p('M62,118 C40,110 30,90 44,76 C50,90 58,96 66,104 Z') + p('M44,76 C30,70 30,56 40,52 C46,60 48,68 44,76 Z')),  # 2 kıskaçlar
    e(100, 136, 42, 28),  # 3 kabuk
    ayna(cizgi('M90,110 L88,96') + c(88, 92, 5) + nokta(88, 92, 2)),  # 4 sap gözler
    cizgi('M90,144 q10,8 20,0'),  # 5 gülümseme
    _cicek(100, 122, 0.5) + ayna(_cicek(78, 128, 0.35)),  # 6 kabuğundaki çiçekler
])

CICEKLI_UCAK = C([
    _bulut(40, 160, 20) + _bulut(170, 170, 16),  # 0 bulutlar
    p('M20,100 C20,86 40,80 60,80 L160,80 C180,80 196,92 196,100 C196,108 180,116 160,116 L60,116 C40,116 20,112 20,100 Z'),  # 1 gövde
    p('M90,100 L70,150 L100,150 L120,100 Z') + p('M88,80 L76,50 L96,50 L112,80 Z'),  # 2 kanatlar
    p('M30,96 L12,64 L28,64 L46,92 Z'),  # 3 kuyruk
    c(170, 96, 8) + c(140, 96, 6) + c(120, 96, 6),  # 4 pencereler
    _cicek(60, 98, 0.55) + _cicek(100, 132, 0.5) + _cicek(92, 60, 0.4),  # 5 gövdedeki çiçekler
    cizgi('M196,100 l4,-14 M196,100 l4,14'),  # 6 pervane
])


YENI = {
    'tarla-kusu': TARLA_KUSU, 'bildircin': BILDIRCIN, 'cali-kusu': CALI_KUSU, 'kara-kurbagasi': KARA_KURBAGASI,
    'kalkan-baligi': KALKAN_BALIGI, 'levrek': LEVREK, 'mercan': MERCAN, 'marabu': MARABU,
    'panda-yavrusu': PANDA_YAVRUSU, 'kum-kedisi': KUM_KEDISI,
    'kardan-fare': KARDAN_FARE, 'kardan-karga': KARDAN_KARGA, 'kardan-balik': KARDAN_BALIK,
    'kardan-kertenkele': KARDAN_KERTENKELE, 'kayakci-ordek': KAYAKCI_ORDEK, 'patenci-kurbaga': PATENCI_KURBAGA,
    'kizakli-koala': KIZAKLI_KOALA, 'karli-kutuphane': KARLI_KUTUPHANE, 'karli-itfaiye': KARLI_ITFAIYE,
    'karli-postane': KARLI_POSTANE,
    'cift-katli-tramvay': CIFT_KATLI_TRAMVAY, 'havalimani-itfaiye-araci': HAVALIMANI_ITFAIYE,
    'yuzen-pazar-teknesi': YUZEN_PAZAR_TEKNESI, 'frigorifik-kamyon': FRIGORIFIK_KAMYON,
    'ilaclama-traktoru': ILACLAMA_TRAKTORU, 'dort-kisilik-bisiklet': DORT_KISILIK_BISIKLET,
    'capa-makinesi': CAPA_MAKINESI, 'arazoz': ARAZOZ, 'surucusuz-araba': SURUCUSUZ_ARABA, 'hava-kizagi': HAVA_KIZAGI,
    'kakule': KAKULE, 'tarcin': TARCIN, 'hardal': HARDAL, 'kolza': KOLZA, 'arpa': ARPA, 'dari': DARI,
    'kinoa': KINOA, 'melisa': MELISA, 'ekmek-agaci': EKMEK_AGACI, 'kuru-erik': KURU_ERIK,
    'yatak-toplayan-dinozor': YATAK_TOPLAYAN_DINOZOR, 'oyuncak-toplayan-dinozor': OYUNCAK_TOPLAYAN_DINOZOR,
    'ordek-besleyen-dinozor': ORDEK_BESLEYEN_DINOZOR, 'el-yikayan-dinozor': EL_YIKAYAN_DINOZOR,
    'alisveris-yapan-dinozor': ALISVERIS_YAPAN_DINOZOR, 'kar-tanesi-yakalayan-dinozor': KAR_TANESI_YAKALAYAN_DINOZOR,
    'model-ucak-yapan-dinozor': MODEL_UCAK_YAPAN_DINOZOR, 'pijama-giyen-dinozor': PIJAMA_GIYEN_DINOZOR,
    'ruzgar-gulu-tutan-dinozor': RUZGAR_GULU_TUTAN_DINOZOR, 'domates-toplayan-dinozor': DOMATES_TOPLAYAN_DINOZOR,
    'afrika-papatyasi': AFRIKA_PAPATYASI, 'afrika-menekse': AFRIKA_MENEKSESI, 'badem-cicegi': BADEM_CICEGI,
    'gulibrisim': GULIBRISIM, 'altin-yagmur': ALTIN_YAGMUR, 'cicekli-ahtapot': CICEKLI_AHTAPOT,
    'cicekli-papagan': CICEKLI_PAPAGAN, 'cicekli-fare': CICEKLI_FARE, 'cicekli-yengec': CICEKLI_YENGEC,
    'cicekli-ucak': CICEKLI_UCAK,
}
assert len(YENI) == 60, len(YENI)
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
