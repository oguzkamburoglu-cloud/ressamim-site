"""Parti 7 (10 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (istakoz, kayak-gozlugu, okul-otobusu, meyve-salatasi, kozmos, mandalina,
kurt, geyik, cicekli-kemer, kardan-kedi) x=100'e göre simetrik çizildi.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, kalin, cokgen, yildiz, daire_etrafi, CIZIMLER
from etkinlik_cizim2 import dalgali, ayna
from etkinlik_cizim3 import rr, ucgen
import etkinlik_cizim6  # noqa: F401
from etkinlik_cizim4 import g, deniz, cicek5
from etkinlik_cizim5 import _dino, ters

# ================= Hayvanlar =================

GEYIK = C([
    ayna(cizgi('M80,52 L66,20 M72,36 L56,30 M68,26 L60,10 M74,44 L86,24')),  # 0 boynuzlar
    ayna(e(64, 70, 16, 8, -25)),  # 1 kulaklar
    p('M70,150 C70,120 74,100 100,100 C126,100 130,120 130,150 L130,190 L70,190 Z'),  # 2 boyun, göğüs
    p('M100,50 C128,50 136,72 130,100 C126,124 112,140 100,140 C88,140 74,124 70,100 C64,72 72,50 100,50 Z'),  # 3 baş
    e(100, 126, 14, 10, 0, 'currentColor'),  # 4 burun
    ayna(nokta(86, 88, 5)) + ayna(c(84, 112, 3)) + cizgi('M100,136 L100,140'),  # 5 göz, benekler
], adimlar=[[3], [1], [0], [4, 5], [2]])

KURT = C([
    ayna(cokgen([(60, 70), (66, 22), (90, 52)])),  # 0 kulaklar
    p('M60,110 L40,190 L160,190 L140,110 Z'),  # 1 gövde
    p('M100,40 C130,40 150,60 152,90 L170,104 L132,120 L120,140 L80,140 L68,120 L30,104 L48,90 C50,60 70,40 100,40 Z'),  # 2 baş
    p('M100,96 C116,96 124,110 120,128 Q110,140 100,140 Q90,140 80,128 C76,110 84,96 100,96 Z'),  # 3 burun bölgesi
    e(100, 104, 10, 7, 0, 'currentColor') + cizgi('M100,111 L100,122 M90,126 Q100,132 110,126'),  # 4 burun, ağız
    ayna(nokta(80, 80, 5)) + ayna(cizgi('M64,140 L60,156 M76,140 L74,160')),  # 5 gözler, tüyler
], adimlar=[[2], [0], [3], [4, 5], [1]])

TEMBEL_HAYVAN = C([
    r(4, 30, 192, 14, 7),  # 0 dal
    ayna(kalin('M70,44 C66,70 70,90 80,104', 16)),  # 1 kollar
    e(100, 120, 40, 46),  # 2 gövde
    c(100, 74, 30),  # 3 baş
    e(100, 76, 22, 16),  # 4 yüz maskesi
    ayna(e(88, 74, 7, 5, -20, 'currentColor')) + e(100, 80, 4, 3, 0, 'currentColor') + cizgi('M94,86 Q100,90 106,86'),  # 5 yüz
    ayna(cizgi('M70,40 L66,32 M74,40 L74,30 M78,40 L82,32')),  # 6 tırnaklar
], adimlar=[[0], [3], [4, 5], [2], [1, 6]])

PELIKAN = C([
    deniz(176, 5),  # 0 su
    e(110, 140, 52, 32),  # 1 gövde
    p('M80,130 C90,110 130,110 150,128 C140,150 110,160 80,130 Z'),  # 2 kanat
    kalin('M66,130 C56,100 60,70 70,56', 16),  # 3 boyun
    c(72, 50, 18),  # 4 baş
    p('M58,52 L14,66 L20,72 C34,92 54,84 62,62 Z') + cizgi('M58,58 L18,68'),  # 5 gaga ve kese
    nokta(76, 46, 3.5) + r(110, 168, 4, 12) + r(124, 168, 4, 12),  # 6 göz, bacaklar
], adimlar=[[1], [3, 4], [5], [2], [6], [0]])

TUKAN = C([
    r(10, 160, 180, 12, 6),  # 0 dal
    p('M110,86 C140,86 150,130 140,160 L150,196 L128,196 L122,160 C104,150 96,110 110,86 Z'),  # 1 gövde, kuyruk
    e(116, 76, 26, 24),  # 2 baş
    p('M96,64 C60,52 30,60 22,76 C40,86 70,88 98,88 Z') + cizgi('M24,76 C50,74 76,74 96,76'),  # 3 gaga
    c(122, 70, 9) + nokta(122, 70, 4),  # 4 göz
    e(112, 100, 12, 16),  # 5 göğüs lekesi
    p('M130,110 C150,120 150,150 136,160 C128,140 126,124 130,110 Z'),  # 6 kanat
], adimlar=[[2], [3], [4], [1, 5], [6], [0]])

MUHABBET_KUSU = C([
    r(4, 140, 192, 10, 5),  # 0 tünek
    p('M120,150 L150,196 L132,196 L112,152 Z'),  # 1 kuyruk
    e(104, 110, 32, 42, 10),  # 2 gövde
    c(96, 62, 26),  # 3 baş
    p('M108,96 C132,104 136,136 120,150 C110,130 106,112 108,96 Z'),  # 4 kanat
    p('M76,60 Q66,70 76,76 Z') + nokta(90, 56, 4) + ''.join(c(x, 82, 3) for x in (84, 96, 108)),  # 5 gaga, göz, benekler
    cizgi('M110,82 Q112,96 108,106 M118,86 Q122,100 118,112 M100,150 L96,142 M110,150 L110,140'),  # 6 desen, ayaklar
], adimlar=[[3], [2], [5], [4], [1, 6], [0]])

KERTENKELE = C([
    p('M120,110 C150,120 176,140 190,170 C170,150 150,140 126,128 Z'),  # 0 kuyruk
    ayna(kalin('M78,108 L58,92 L48,96 M122,108 L142,92 L152,96', 7), ),  # 1 ön ayaklar
    kalin('M84,128 L64,150 L56,146 M116,128 L140,148 L148,144', 7),  # 2 arka ayaklar
    p('M100,60 C120,60 126,100 124,130 C120,150 80,150 76,130 C74,100 80,60 100,60 Z'),  # 3 gövde
    p('M100,26 C114,26 120,40 116,60 L84,60 C80,40 86,26 100,26 Z'),  # 4 baş
    ayna(nokta(92, 38, 3.5)) + ''.join(c(100, y, 4) for y in (80, 98, 116)),  # 5 gözler, benekler
], adimlar=[[3], [4, 5], [1], [2], [0]])

ISTAKOZ = C([
    ayna(cizgi('M92,40 C80,20 60,14 40,16 M96,40 C90,24 80,10 66,4')),  # 0 antenler
    ayna(kalin('M84,70 L60,62 L50,48', 7) + e(44, 34, 16, 20, -20) + cizgi('M44,20 L44,40')),  # 1 kıskaçlar
    ayna(cizgi('M86,90 L64,96 M86,104 L64,112 M86,118 L66,128')),  # 2 bacaklar
    p('M100,40 C116,40 120,64 116,90 L84,90 C80,64 84,40 100,40 Z'),  # 3 baş
    ''.join(r(86 - i, 90 + i * 16, 28 + 2 * i, 16, 6) for i in range(5)),  # 4 kuyruk halkaları
    cokgen([(100, 166), (76, 190), (124, 190)]) + cizgi('M100,166 L92,190 M100,166 L108,190'),  # 5 yelpaze
    ayna(nokta(92, 52, 3.5)),  # 6 gözler
], adimlar=[[3, 6], [4], [5], [1], [2, 0]])

TIRTIL = C([
    p('M10,170 C60,150 140,150 190,170 L190,184 C140,166 60,166 10,184 Z'),  # 0 yaprak/dal
    ''.join(c(x, 150 - (8 if i % 2 else 0), 18) for i, x in enumerate(range(150, 50, -24))),  # 1 gövde halkaları
    c(44, 120, 24),  # 2 baş
    cizgi('M36,98 L28,78 M52,98 L58,78') + c(28, 76, 3) + c(58, 76, 3),  # 3 antenler
    nokta(36, 116, 4) + nokta(54, 116, 4) + cizgi('M36,130 Q44,138 52,130'),  # 4 yüz
    ''.join(r(x - 2, 164, 4, 8) for x in range(150, 50, -24)),  # 5 ayaklar
], adimlar=[[2], [1], [4], [3], [5], [0]])

KUGU = C([
    deniz(160, 5),  # 0 su
    p('M60,130 C70,170 160,176 180,130 C170,140 150,136 140,124 C120,140 80,140 60,130 Z'),  # 1 gövde
    p('M90,120 C110,96 150,96 166,112 C150,130 120,132 90,120 Z'),  # 2 kanat
    kalin('M70,130 C40,100 50,50 76,46', 14),  # 3 boyun
    c(80, 46, 14),  # 4 baş
    p('M92,44 L112,52 L92,56 Z') + nokta(82, 42, 3),  # 5 gaga, göz
], adimlar=[[1], [3], [4, 5], [2], [0]])

# ================= Kış =================

PENGUEN_PATEN = C([
    e(100, 186, 80, 8),  # 0 buz
    ayna(p('M76,160 L76,172 L64,176 L94,176 L94,160 Z') + cizgi('M62,182 L96,182')),  # 1 patenler
    e(100, 112, 40, 52),  # 2 gövde
    e(100, 120, 26, 40),  # 3 karın
    ayna(p('M62,96 C44,110 40,130 46,140 C56,130 62,116 66,104 Z')),  # 4 kanatlar
    ayna(nokta(90, 82, 4)) + cokgen([(92, 92), (108, 92), (100, 102)]) + r(66, 100, 68, 10, 5),  # 5 yüz, atkı
], adimlar=[[2], [3], [5], [4], [1], [0]])

KAR_TAVSANI = C([
    p('M6,180 C60,166 140,166 194,180 L194,196 L6,196 Z'),  # 0 kar
    ayna(e(86, 46, 9, 30, -10)),  # 1 kulaklar
    e(110, 140, 46, 36),  # 2 gövde
    c(160, 150, 10),  # 3 kuyruk
    c(100, 92, 28),  # 4 baş
    ayna(nokta(90, 88, 3.5)) + e(100, 100, 4, 3, 0, 'currentColor') + ayna(cizgi('M94,104 L74,100 M94,106 L76,110')),  # 5 yüz
    e(84, 172, 14, 6) + e(118, 172, 14, 6),  # 6 ayaklar
], adimlar=[[4], [1], [5], [2], [3, 6], [0]])

ODUN_YIGINI = C([
    r(20, 176, 160, 10, 3),  # 0 zemin
    ''.join(c(x, y, 18) for x, y in [(44, 156), (82, 156), (120, 156), (158, 156), (63, 122), (101, 122), (139, 122), (82, 88), (120, 88)]),  # 1 kütükler
    ''.join(c(x, y, 9) + c(x, y, 3) for x, y in [(44, 156), (82, 156), (120, 156), (158, 156), (63, 122), (101, 122), (139, 122), (82, 88), (120, 88)]),  # 2 halkalar
    p('M100,8 C112,20 118,34 110,50 C116,42 118,36 116,30 C126,40 124,60 100,66 C78,62 76,40 88,28 C88,36 92,42 96,44 C90,30 94,18 100,8 Z'),  # 3 alev
], adimlar=[[0], [1], [2], [3]])

KAYAK_GOZLUGU = C([
    ayna(p('M44,96 C20,96 10,104 6,116 L6,124 C14,116 26,112 44,112 Z')),  # 0 kayış
    p('M44,80 C70,70 130,70 156,80 C168,86 168,124 156,134 C140,142 118,140 100,122 C82,140 60,142 44,134 C32,124 32,86 44,80 Z'),  # 1 çerçeve
    ayna(p('M52,90 C68,84 86,84 94,90 C96,104 92,118 84,124 C70,128 58,126 52,118 C46,108 46,96 52,90 Z')),  # 2 camlar
    ayna(cizgi('M60,96 L74,92 M60,104 L84,96')),  # 3 parıltı
], adimlar=[[1], [2], [0], [3]])

TERMOMETRE = C([
    r(84, 20, 32, 140, 16),  # 0 gövde
    c(100, 162, 24),  # 1 hazne
    r(94, 60, 12, 100, 6) + c(100, 162, 14),  # 2 civa
    ''.join(cizgi(f'M116,{y} L{128 if i % 2 == 0 else 124},{y}') for i, y in enumerate(range(36, 140, 12))),  # 3 çizgiler
    cokgen(yildiz(44, 50, 18, 6, 6)) + c(160, 60, 4) + c(170, 100, 3) + c(36, 110, 3),  # 4 kar
], adimlar=[[0], [1], [2], [3], [4]])

HUSKY = C([
    p('M150,120 C176,110 184,86 172,74 C168,96 156,106 142,108 Z'),  # 0 kuyruk
    r(66, 140, 16, 44, 6) + r(124, 140, 16, 44, 6),  # 1 bacaklar
    e(104, 128, 50, 32),  # 2 gövde
    cokgen([(46, 56), (50, 26), (66, 50)]) + cokgen([(84, 50), (98, 24), (102, 58)]),  # 3 kulaklar
    p('M74,46 C100,46 108,70 104,90 L84,112 C70,118 40,110 36,96 C30,80 44,48 74,46 Z'),  # 4 baş
    p('M74,66 C88,72 92,86 86,100 C74,104 54,104 46,96 C50,80 60,70 74,66 Z'),  # 5 yüz maskesi
    nokta(66, 74, 4) + nokta(86, 72, 4) + e(44, 94, 6, 5, 0, 'currentColor') + r(80, 104, 40, 8, 4),  # 6 yüz, tasma
], adimlar=[[4], [3], [5, 6], [2], [1], [0]])

KARDAN_KEDI = C([
    p('M6,184 C60,174 140,174 194,184 L194,196 L6,196 Z'),  # 0 kar zemini
    e(100, 146, 52, 40),  # 1 gövde
    ayna(cokgen([(66, 72), (70, 34), (92, 60)])),  # 2 kulaklar
    c(100, 86, 36),  # 3 baş
    ayna(nokta(86, 82, 5)) + cokgen([(94, 94), (106, 94), (100, 102)]) + ayna(cizgi('M90,100 L56,94 M90,104 L58,110')),  # 4 yüz
    ayna(e(78, 176, 14, 8)) + ''.join(c(100, y, 4) for y in (136, 152)),  # 5 patiler, düğmeler
], adimlar=[[3], [2], [4], [1], [5], [0]])

KARLI_SOKAK_LAMBASI = C([
    p('M6,184 C60,176 140,176 194,184 L194,196 L6,196 Z'),  # 0 kar
    r(94, 70, 12, 116) + r(80, 176, 40, 10, 3),  # 1 direk
    p('M76,70 L124,70 L114,30 L86,30 Z') + r(80, 22, 40, 8, 3) + c(100, 14, 5),  # 2 fener
    p('M90,40 L110,40 L108,62 L92,62 Z'),  # 3 ampul camı
    cizgi('M106,110 L150,110') + p('M150,104 L190,104 L184,128 L156,128 Z'),  # 4 tabela
    ''.join(c(x, y, 3) for x, y in [(30, 30), (50, 80), (20, 130), (160, 40), (150, 80), (180, 160), (40, 160)]),  # 5 kar taneleri
], adimlar=[[1], [2], [3], [4], [0, 5]])

KARLI_ARABA = C([
    p('M20,140 L20,116 C20,104 40,100 56,100 L70,76 C76,68 124,68 132,76 L150,100 C170,100 182,106 182,118 L182,140 Z'),  # 0 kasa
    p('M76,82 L124,82 L136,100 L66,100 Z') + cizgi('M100,82 L100,100'),  # 1 camlar
    p('M44,100 C50,84 64,60 100,58 C140,60 152,84 160,100 C150,92 140,94 132,76 C120,68 80,68 70,76 C60,94 50,92 44,100 Z'),  # 2 tavandaki kar
    c(56, 144, 18) + c(150, 144, 18) + c(56, 144, 6) + c(150, 144, 6),  # 3 tekerler
    p('M6,170 C60,160 140,160 194,170 L194,196 L6,196 Z'),  # 4 kar
    r(170, 116, 12, 8, 2) + c(30, 30, 3) + c(170, 40, 3) + c(110, 30, 3),  # 5 far, kar taneleri
], adimlar=[[0], [1], [2], [3], [4, 5]])

BUZ_HOKEYI = C([
    e(100, 176, 90, 14),  # 0 buz
    p('M40,20 L56,16 L104,150 L160,150 L162,164 L96,164 Z'),  # 1 sopa 1
    p('M160,20 L144,16 L96,150 L40,150 L38,164 L104,164 Z'),  # 2 sopa 2
    e(64, 172, 18, 7) + r(46, 164, 36, 8),  # 3 pak
    cizgi('M56,40 L72,36 M66,66 L82,62'),  # 4 bant
], adimlar=[[0], [1], [2], [3], [4]])

# ================= Taşıtlar =================

OKUL_OTOBUSU = C([
    r(30, 30, 140, 140, 18),  # 0 gövde
    r(44, 46, 112, 50, 6) + cizgi('M100,46 L100,96'),  # 1 ön cam
    r(60, 16, 80, 16, 4),  # 2 tabela
    ayna(c(56, 130, 12)) + r(78, 120, 44, 24, 4) + ayna(cizgi('M84,126 L84,138 M92,126 L92,138')),  # 3 farlar, ızgara
    r(24, 156, 152, 14, 6),  # 4 tampon
    ayna(r(38, 170, 26, 22, 6)),  # 5 tekerler
    ayna(r(10, 60, 16, 26, 4) + cizgi('M26,72 L30,72')),  # 6 aynalar
], adimlar=[[0], [1], [2, 6], [3], [4, 5]])

DAMPERLI_KAMYON = C([
    p('M70,120 L60,60 L190,40 L190,120 Z'),  # 0 damper
    p('M10,140 L10,96 L20,72 L60,72 L60,140 Z'),  # 1 kabin
    p('M22,78 L54,78 L54,100 L16,100 Z'),  # 2 cam
    r(6, 120, 190, 22, 4),  # 3 şasi
    c(40, 150, 18) + c(120, 150, 18) + c(162, 150, 18) + c(40, 150, 6) + c(120, 150, 6) + c(162, 150, 6),  # 4 tekerler
    ''.join(c(x, y, 9) for x, y in [(110, 52), (130, 46), (150, 42), (170, 38), (124, 34), (148, 28)]),  # 5 taşlar
], adimlar=[[1, 2], [3], [0], [4], [5]])

GONDOL = C([
    deniz(160, 6),  # 0 su
    p('M10,128 C30,150 170,150 192,120 C196,116 196,104 190,100 C186,120 160,132 100,132 C50,132 26,124 10,112 Z'),  # 1 tekne
    cizgi('M12,112 L6,92 M8,96 L18,96 M8,104 L18,104'),  # 2 baş süsü
    c(130, 66, 10) + p('M118,78 L142,78 L146,124 L114,124 Z') + p('M120,58 L140,58 L136,52 L124,52 Z'),  # 3 kayıkçı
    cizgi('M150,40 L104,160') + e(102, 166, 5, 10, 20),  # 4 kürek
    r(60, 112, 30, 14, 4),  # 5 oturak
], adimlar=[[1], [2], [3], [4], [5, 0]])

SAL = C([
    deniz(150, 6),  # 0 su
    ''.join(r(30 + i * 24, 116, 22, 28, 6) for i in range(6)),  # 1 kütükler
    cizgi('M30,124 L172,124 M30,136 L172,136'),  # 2 halatlar
    cizgi('M100,116 L100,20'),  # 3 direk
    p('M100,26 C140,40 150,80 140,104 L100,104 Z'),  # 4 yelken
    p('M100,20 L80,26 L100,32 Z') + c(170, 30, 12),  # 5 bayrak, güneş
], adimlar=[[1], [2], [3], [4], [5, 0]])

GOLF_ARABASI = C([
    r(36, 30, 128, 10, 4),  # 0 tavan
    cizgi('M50,40 L50,100 M150,40 L150,100'),  # 1 direkler
    p('M20,140 L20,104 L40,100 L170,100 L184,114 L184,140 Z'),  # 2 gövde
    r(90, 76, 40, 24, 6) + r(84, 96, 52, 8, 3),  # 3 koltuk
    c(52, 144, 16) + c(152, 144, 16) + c(52, 144, 5) + c(152, 144, 5),  # 4 tekerler
    cizgi('M140,100 L156,72') + c(158, 70, 5) + r(16, 70, 22, 34, 4) + cizgi('M22,70 L22,50 M30,70 L30,46'),  # 5 direksiyon, çanta
], adimlar=[[2], [0, 1], [3], [4], [5]])

BICERDOVER = C([
    p('M60,140 L60,70 L150,70 L176,100 L176,140 Z'),  # 0 gövde
    r(110, 40, 46, 32, 4) + r(116, 46, 34, 20, 3),  # 1 kabin
    r(4, 110, 56, 30, 4) + ''.join(cizgi(f'M{x},110 L{x},140') for x in range(12, 60, 10)),  # 2 biçme başlığı
    c(90, 150, 26) + c(90, 150, 9),  # 3 büyük teker
    c(156, 156, 16) + c(156, 156, 5),  # 4 küçük teker
    kalin('M80,70 L60,30 L36,30', 10) + ''.join(cizgi(f'M{x},186 L{x + 4},170') for x in range(10, 200, 16)),  # 5 boşaltma borusu, ekin
], adimlar=[[0], [1], [2], [3, 4], [5]])

SURAT_TEKNESI = C([
    deniz(156, 6),  # 0 su
    p('M10,120 L170,120 L196,104 L180,140 L30,140 Z'),  # 1 gövde
    p('M70,120 L90,96 L130,96 L140,120 Z'),  # 2 kabin
    p('M96,100 L126,100 L132,116 L90,116 Z'),  # 3 cam
    r(2, 112, 14, 30, 4),  # 4 motor
    cizgi('M30,150 C20,154 10,150 4,146 M40,160 C26,166 14,162 4,158') + cizgi('M40,128 L160,128'),  # 5 köpük, şerit
], adimlar=[[1], [2, 3], [4], [5], [0]])

TANDEM_BISIKLET = C([
    c(36, 146, 28) + c(164, 146, 28),  # 0 tekerler
    cizgi('M36,146 L64,100 L100,146 L136,100 L164,146 M64,100 L136,100 M100,146 L120,100 M64,100 L58,82 M136,100 L132,80 M150,100 L156,78 L168,76'),  # 1 kadro
    e(56, 80, 12, 4) + e(130, 78, 12, 4),  # 2 seleler
    c(36, 146, 5) + c(164, 146, 5) + c(100, 146, 7),  # 3 göbekler
    r(140, 54, 34, 20, 4) + cokgen(yildiz(60, 30, 14, 6)),  # 4 sepet, yıldız
], adimlar=[[0], [1], [2], [3], [4]])

SU_TANKERI = C([
    p('M10,140 L10,90 L24,70 L60,70 L60,140 Z'),  # 0 kabin
    p('M20,76 L54,76 L54,100 L14,100 Z'),  # 1 cam
    r(64, 70, 128, 60, 30),  # 2 tank
    e(128, 100, 14, 18) + cizgi('M128,86 C122,96 122,104 128,112 C134,104 134,96 128,86'),  # 3 damla amblemi
    r(6, 128, 188, 14, 4),  # 4 şasi
    c(40, 150, 16) + c(130, 150, 16) + c(166, 150, 16) + c(40, 150, 5) + c(130, 150, 5) + c(166, 150, 5),  # 5 tekerler
], adimlar=[[0, 1], [2], [3], [4], [5]])

MINIBUS = C([
    p('M14,140 L14,80 C14,56 30,46 60,46 L170,46 C182,46 188,54 188,66 L188,140 Z'),  # 0 gövde
    p('M24,92 L24,72 C24,60 34,56 50,56 L50,92 Z') + ''.join(r(x, 56, 28, 36, 4) for x in (60, 96, 132)),  # 1 camlar
    p('M14,104 L188,104 L188,114 L14,114 Z'),  # 2 şerit
    c(52, 144, 18) + c(150, 144, 18) + c(52, 144, 6) + c(150, 144, 6),  # 3 tekerler
    r(8, 118, 14, 10, 3),  # 4 far
    r(80, 30, 60, 16, 4) + cizgi('M90,46 L90,30 M130,46 L130,30'),  # 5 bagaj
], adimlar=[[0], [1], [2], [3], [4, 5]])

# ================= Meyve ve sebze =================

MANDALINA = C([
    c(100, 104, 70),  # 0 kabuk
    c(100, 104, 58),  # 1 iç
    daire_etrafi(100, 104, 0, 8, lambda a: p('M-4,-8 L-20,-50 Q0,-58 20,-50 L4,-8 Z')),  # 2 dilimler
    c(100, 104, 7),  # 3 orta
], adimlar=[[0], [1], [2], [3]])

BOGURTLEN = C([
    cizgi('M100,10 C104,30 100,50 96,64'),  # 0 sap
    p('M98,40 C70,20 40,30 30,46 C54,56 80,54 98,40 Z') + p('M100,36 C120,14 150,16 162,30 C140,44 116,46 100,36 Z'),  # 1 yapraklar
    ''.join(c(x, y, 14) for x, y in [(100, 80), (80, 96), (120, 96), (66, 118), (100, 114), (134, 118), (80, 136), (120, 136), (100, 156)]),  # 2 taneler
    ''.join(c(x - 4, y - 4, 3) for x, y in [(100, 80), (80, 96), (120, 96), (66, 118), (100, 114), (134, 118), (80, 136), (120, 136), (100, 156)]),  # 3 parıltılar
], adimlar=[[2], [3], [0], [1]])

MARUL = C([
    p('M100,190 C40,190 10,150 20,110 C24,80 50,64 70,70 C70,40 130,40 130,70 C150,64 176,80 180,110 C190,150 160,190 100,190 Z'),  # 0 dış yapraklar
    p('M100,186 C60,186 40,150 48,120 C56,96 80,92 100,100 C120,92 144,96 152,120 C160,150 140,186 100,186 Z'),  # 1 iç yapraklar
    cizgi('M100,186 L100,110 M100,150 L76,128 M100,150 L124,128 M100,170 L70,156 M100,170 L130,156'),  # 2 damarlar
    p('M70,70 C76,90 90,96 100,100 M130,70 C124,90 110,96 100,100'),  # 3 kıvrımlar
], adimlar=[[0], [1], [2], [3]])

ZENCEFIL = C([
    p('M30,120 C20,100 40,80 60,90 C70,70 100,70 110,88 C130,70 160,74 166,96 C186,100 190,130 170,140 C150,160 120,150 110,140 C90,160 50,156 40,140 C30,140 24,130 30,120 Z'),  # 0 kök
    cizgi('M60,96 C64,110 62,124 56,132 M110,92 C114,110 112,124 106,138 M150,100 C154,116 152,126 146,134'),  # 1 halkalar
    p('M110,88 C108,60 112,40 120,22 C126,42 124,66 116,88 Z'),  # 2 filiz
    c(140, 170, 16) + c(140, 170, 9),  # 3 dilim
], adimlar=[[0], [1], [2], [3]])

LICI = C([
    cizgi('M100,10 L100,40 M100,40 L60,70 M100,40 L140,70 M100,40 L100,80'),  # 0 saplar
    p('M100,24 C80,10 56,16 50,30 C70,36 88,34 100,24 Z'),  # 1 yaprak
    dalgali(56, 100, 26, 14, 2.5) + dalgali(144, 100, 26, 14, 2.5),  # 2 bütün meyveler
    dalgali(100, 140, 32, 16, 2.5),  # 3 ortadaki
    e(100, 144, 22, 24) + e(100, 148, 9, 12),  # 4 açılmış iç, çekirdek
], adimlar=[[0, 1], [2], [3], [4]])

BADEM = C([
    p('M70,30 C110,40 130,90 120,140 C110,170 60,170 50,140 C40,100 40,50 70,30 Z'),  # 0 badem 1
    cizgi('M70,44 C84,80 86,120 80,156 M60,60 Q66,90 62,130 M100,70 Q106,110 100,148'),  # 1 çizgiler
    p('M150,90 C176,100 184,140 174,170 C166,190 130,190 126,170 C120,140 126,100 150,90 Z'),  # 2 badem 2
    cizgi('M150,104 C160,130 160,156 154,176'),  # 3 çizgi
    p('M120,40 C140,20 170,20 180,36 C160,50 140,50 120,40 Z'),  # 4 yaprak
], adimlar=[[0], [1], [2], [3], [4]])

ANTEP_FISTIGI = C([
    e(70, 120, 34, 46, -20),  # 0 kabuk 1
    e(70, 118, 18, 34, -20),  # 1 iç 1
    e(140, 130, 30, 42, 20),  # 2 kabuk 2
    e(140, 128, 16, 30, 20),  # 3 iç 2
    p('M100,20 C120,30 130,50 124,70 C110,60 100,44 100,20 Z') + p('M100,20 C80,30 70,50 76,70 C90,60 100,44 100,20 Z'),  # 4 yapraklar
], adimlar=[[0], [1], [2], [3], [4]])

TATLI_PATATES = C([
    p('M20,110 C30,70 90,60 140,70 C170,76 186,96 180,116 C174,140 130,150 80,146 C40,142 14,136 20,110 Z'),  # 0 patates
    cizgi('M50,96 Q60,100 66,96 M100,84 Q110,88 116,84 M140,100 Q148,104 156,98 M80,126 Q90,130 98,126'),  # 1 çizgiler
    c(150, 168, 20) + c(150, 168, 13),  # 2 dilim
    cizgi('M180,110 C190,104 194,96 196,88') + cizgi('M20,110 C12,112 6,118 4,126'),  # 3 kök uçları
], adimlar=[[0], [1], [3], [2]])

MEYVE_SALATASI = C([
    p('M20,100 L180,100 C180,150 150,180 100,180 C50,180 20,150 20,100 Z'),  # 0 kâse
    r(60, 180, 80, 10, 4),  # 1 ayak
    c(60, 92, 18) + c(140, 92, 18),  # 2 portakal dilimleri
    ayna(daire_etrafi(60, 92, 0, 6, lambda a: cizgi('M0,0 L0,-16'))),  # 3 dilim çizgileri
    c(100, 78, 20) + cizgi('M100,58 L104,46'),  # 4 elma
    ayna(c(80, 64, 9) + cizgi('M80,55 L84,44')),  # 5 kirazlar
    cizgi('M26,124 L174,124 M36,148 L164,148'),  # 6 şeritler
], adimlar=[[0], [1], [2, 3], [4], [5], [6]])

SEBZE_SEPETI = C([
    p('M60,80 C70,40 90,30 110,40 C110,60 96,80 84,90 Z') + cizgi('M70,60 L100,50'),  # 0 havuç yaprağı
    c(70, 100, 26) + cizgi('M70,74 L66,64'),  # 1 domates
    p('M130,40 L150,40 L150,100 L130,100 Z') + p('M130,40 C120,20 130,10 140,20 C150,10 160,20 150,40 Z'),  # 2 pırasa
    p('M100,96 C120,70 160,70 170,100 Z'),  # 3 lahana
    p('M20,100 L180,100 L164,180 L36,180 Z'),  # 4 sepet
    cizgi('M28,120 L172,120 M32,140 L168,140 M36,160 L164,160 M70,100 L74,180 M100,100 L100,180 M130,100 L126,180'),  # 5 örgü
], adimlar=[[4], [5], [1], [2], [3], [0]])

# ================= Dinozorlar =================

_D = _dino()

DALGIC_DINOZOR = C([
    cizgi('M0,14 Q25,4 50,14 T100,14 T150,14 T200,14'),  # 0 su yüzeyi
    *[g(10, 0, x, 0.85) for x in _D],  # 1–6 dinozor
    g(10, 0, c(138, 60, 18) + cizgi('M120,58 L156,58'), 0.85) + kalin('M150,48 L160,20', 6),  # 7 maske, şnorkel
    ''.join(c(x, y, r_) for x, y, r_ in [(176, 40, 5), (186, 60, 3), (170, 76, 4)]) + p('M30,180 C40,150 50,150 44,120 M56,186 C60,166 70,160 66,140'),  # 8 baloncuklar, yosun
    p('M150,160 L170,150 L170,170 Z') + e(140, 160, 12, 8),  # 9 balık
], adimlar=[[5], [6, 7], [2, 3], [4], [1, 8], [9]])

FUTBOLCU_DINOZOR = C([
    r(150, 40, 46, 70) + cizgi('M150,40 L196,60 M150,60 L196,80 M150,80 L196,100 M164,40 L164,110 M180,40 L180,110'),  # 0 kale filesi
    *[ters(x) for x in _D],  # 1–6 dinozor (aynalı)
    c(150, 170, 16) + cokgen([(150, 162), (157, 167), (154, 176), (146, 176), (143, 167)]),  # 7 top
], adimlar=[[5], [6], [2, 3], [4], [1, 7], [0]])

KAMPCI_DINOZOR = C([
    cokgen([(10, 180), (60, 90), (110, 180)]) + cizgi('M60,90 L60,180') + cokgen([(60, 130), (48, 180), (72, 180)]),  # 0 çadır
    *[g(70, 30, x, 0.7) for x in _D],  # 1–6 dinozor
    p('M150,186 L160,170 L170,186 Z') + p('M154,176 C150,160 164,150 160,138 C172,150 170,168 166,176 Z'),  # 7 kamp ateşi
    cokgen(yildiz(30, 30, 9, 4)) + cokgen(yildiz(100, 20, 6, 3)) + p('M170,14 A14,14 0 1 0 186,30 A11,11 0 1 1 170,14 Z'),  # 8 yıldızlar, ay
], adimlar=[[5], [6], [2, 3], [4], [1, 7], [0, 8]])

BALERIN_DINOZOR = C([
    *[g(0, -14, x) for x in _D],  # 0–5 dinozor (yükseltilmiş)
    e(90, 116, 54, 14) + cizgi('M40,116 L50,124 M60,120 L66,128 M120,120 L114,128 M140,116 L130,124'),  # 6 tütü
    p('M130,40 L140,28 L150,40 L140,46 Z') + c(140, 40, 3),  # 7 kurdele
    e(100, 192, 70, 6),  # 8 sahne gölgesi
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

SIHIRBAZ_DINOZOR = C([
    *_D,  # 0–5 dinozor
    cokgen([(110, 56), (134, 10), (160, 56)]) + cokgen(yildiz(134, 36, 6, 2.5)) + r(104, 52, 62, 6, 3),  # 6 şapka
    cizgi('M124,126 L170,92') + ''.join(cokgen(yildiz(x, y, 6, 2.5)) for x, y in [(178, 84), (168, 66), (190, 100)]),  # 7 değnek
    r(150, 160, 44, 30, 4) + c(172, 154, 8),  # 8 şapkadan tavşan kutusu
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

KORSAN_DINOZOR = C([
    deniz(180, 6),  # 0 deniz
    *[ters(g(0, -4, x)) for x in _D],  # 1–6 dinozor (aynalı)
    ters(p('M110,54 C114,34 156,34 160,54 Z') + r(104, 50, 62, 6, 3) + c(134, 42, 4)) + ters(c(138, 58, 6, 'currentColor') + cizgi('M126,52 L156,46')),  # 7 şapka, göz bandı
    cizgi('M40,20 L40,110') + p('M40,24 L70,34 L40,44 Z') + r(140, 150, 50, 30, 4) + cizgi('M140,162 L190,162'),  # 8 bayrak, sandık
], adimlar=[[5], [6], [2, 3], [4], [1, 7], [0, 8]])

KOVBOY_DINOZOR = C([
    *[g(-10, 0, x) for x in _D],  # 0–5 dinozor
    g(-10, 0, p('M112,52 C112,34 156,34 156,52 Z') + e(134, 54, 36, 6), 1),  # 6 şapka
    g(-10, 0, p('M104,100 L130,100 L117,116 Z'), 1),  # 7 mendil
    p('M160,190 L160,120 C160,108 176,108 176,120 L176,190 Z') + p('M176,150 L190,150 L190,130 M160,140 L148,140 L148,124'),  # 8 kaktüs
], adimlar=[[3], [4], [0, 1], [2], [5, 6, 7], [8]])

DEDEKTIF_DINOZOR = C([
    *[ters(x) for x in _D],  # 0–5 dinozor (aynalı)
    ters(p('M112,54 C112,38 158,38 158,54 Z') + r(106, 52, 58, 6, 3)),  # 6 şapka
    c(40, 110, 16) + c(40, 110, 10) + kalin('M52,122 L72,140', 6),  # 7 büyüteç
    ''.join(e(x, 188, 5, 8, -20) for x in (130, 150, 170)),  # 8 ayak izleri
], adimlar=[[3], [4], [0, 1], [2], [5, 6], [7, 8]])

BILIM_INSANI_DINOZOR = C([
    r(4, 150, 80, 8) + r(10, 158, 6, 32) + r(72, 158, 6, 32),  # 0 masa
    *[g(40, 0, x, 0.9) for x in _D],  # 1–6 dinozor
    g(40, 0, cizgi('M114,52 L156,52') + c(130, 52, 6) + c(146, 52, 6), 0.9),  # 7 gözlük
    p('M30,150 L30,120 L22,120 L22,114 L46,114 L46,120 L38,120 L38,150 Z') + p('M50,150 L60,124 L60,110 L68,110 L68,124 L78,150 Z') + c(34, 100, 4) + c(64, 96, 4),  # 8 tüpler
], adimlar=[[5], [6, 7], [2, 3], [4], [1], [0, 8]])

PATENCI_DINOZOR = C([
    e(100, 190, 92, 6),  # 0 buz
    *[g(0, -12, x) for x in _D],  # 1–6 dinozor
    p('M58,168 L88,168 L90,178 L56,178 Z') + p('M96,168 L126,168 L128,178 L94,178 Z') + cizgi('M54,184 L92,184 M92,184 L130,184'),  # 7 patenler
    g(0, -12, r(108, 100, 30, 8, 4), 1) + g(0, -12, p('M110,54 C116,34 152,34 156,54 Z') + c(134, 34, 6), 1),  # 8 atkı, bere
], adimlar=[[5], [6, 8], [2, 3], [4], [1, 7], [0]])

# ================= Çiçekler =================

BEGONVIL = C([
    cizgi('M20,190 C40,140 60,100 100,70 C130,50 160,40 190,40 M60,110 C50,90 40,80 20,74 M110,66 C110,40 120,24 136,14'),  # 0 dallar
    ''.join(g(x, y, daire_etrafi(0, 0, 0, 3, lambda a: p('M0,0 C-10,-6 -12,-18 0,-22 C12,-18 10,-6 0,0 Z'))) for x, y in
            [(40, 150), (70, 108), (100, 74), (140, 50), (176, 42), (30, 78), (124, 22), (90, 120), (150, 80)]),  # 1 çiçek yaprakları
    ''.join(c(x, y, 2.5) for x, y in [(40, 150), (70, 108), (100, 74), (140, 50), (176, 42), (30, 78), (124, 22), (90, 120), (150, 80)]),  # 2 ortalar
], adimlar=[[0], [1], [2]])


def _aslanagzi(x, y):
    return g(x, y, p('M0,-8 C-10,-8 -14,4 -6,8 C-2,10 2,10 6,8 C14,4 10,-8 0,-8 Z') + cizgi('M-4,2 Q0,6 4,2'))


ASLANAGZI = C([
    cizgi('M70,190 L70,60 M130,190 L130,80') + p('M70,150 C50,140 40,150 40,160 C54,164 64,160 70,150 Z') + p('M130,160 C150,150 160,160 160,170 C146,174 136,170 130,160 Z'),  # 0 saplar, yapraklar
    ''.join(_aslanagzi(70 + (8 if i % 2 else -8), y) for i, y in enumerate(range(60, 140, 16))),  # 1 çiçekler 1
    ''.join(_aslanagzi(130 + (8 if i % 2 else -8), y) for i, y in enumerate(range(80, 150, 16))),  # 2 çiçekler 2
], adimlar=[[0], [1], [2]])

KOZMOS = C([
    cizgi('M100,110 L100,196') + ayna(cizgi('M100,160 C80,150 70,140 66,124 M78,148 L70,152 M72,138 L62,140')),  # 0 sap, ince yapraklar
    daire_etrafi(100, 70, 0, 8, lambda a: p('M-6,-12 C-14,-30 -12,-46 -8,-50 L-3,-46 L0,-52 L3,-46 L8,-50 C12,-46 14,-30 6,-12 Z')),  # 1 taç
    c(100, 70, 14),  # 2 göbek
    daire_etrafi(100, 70, 0, 8, lambda a: c(0, -8, 2)),  # 3 noktalar
], adimlar=[[0], [1], [2], [3]])


def _hanimeli(x, y, a):
    return g(x, y, p('M0,0 L-4,-26 C-14,-30 -16,-40 -8,-42 C-4,-36 4,-36 8,-42 C16,-40 14,-30 4,-26 Z') + cizgi('M0,-26 L-4,-46 M0,-26 L4,-46'), 1, a)


HANIMELI = C([
    cizgi('M10,190 C50,160 90,140 190,130') + ''.join(g(x, y, p('M0,0 C10,-14 30,-14 36,0 C30,10 10,10 0,0 Z'), 1, a) for x, y, a in [(50, 162, -20), (110, 140, 10), (150, 134, -10)]),  # 0 dal, yapraklar
    ''.join(_hanimeli(x, y, a) for x, y, a in [(80, 150, -30), (88, 148, 10), (130, 136, -20), (138, 134, 20), (170, 130, 0)]),  # 1 çiçekler
    ''.join(_hanimeli(x, y, a) for x, y, a in [(60, 80, -10), (70, 80, 30)]) + cizgi('M66,80 C60,100 66,120 80,150'),  # 2 sarkan dal
], adimlar=[[0], [1], [2]])

CICEKLI_KAKTUS = C([
    p('M80,180 L80,70 C80,40 120,40 120,70 L120,180 Z'),  # 0 gövde
    p('M80,120 L56,120 C46,120 44,110 44,100 L44,80 C44,70 60,70 60,80 L60,104 L80,104 Z') + p('M120,130 L144,130 C154,130 156,120 156,110 L156,94 C156,84 140,84 140,94 L140,114 L120,114 Z'),  # 1 kollar
    ''.join(cizgi(f'M{x},{y} l-4,-3 M{x},{y} l4,-3') for x, y in [(100, 80), (92, 110), (108, 130), (96, 156), (52, 90), (148, 104)]),  # 2 dikenler
    cicek5(100, 44, 0.9) + cicek5(52, 72, 0.6) + cicek5(148, 86, 0.6),  # 3 çiçekler
    p('M60,170 L140,170 L130,196 L70,196 Z') + r(54, 162, 92, 12, 4),  # 4 saksı
], adimlar=[[4], [0], [1], [2], [3]])


def _kupe(x, y):
    return (cizgi(f'M{x},{y - 30} L{x},{y - 14}') + p(f'M{x},{y - 14} C{x - 20},{y - 10} {x - 22},{y + 6} {x - 14},{y + 10} L{x},{y} L{x + 14},{y + 10} C{x + 22},{y + 6} {x + 20},{y - 10} {x},{y - 14} Z')
            + r(x - 6, y, 12, 20, 6) + cizgi(f'M{x - 2},{y + 20} L{x - 4},{y + 32} M{x + 2},{y + 20} L{x + 4},{y + 32}'))


KUPE_CICEGI = C([
    cizgi('M10,30 C60,40 140,40 190,30') + ''.join(e(x, 32, 12, 6, 15) for x in (30, 90, 150, 176)),  # 0 dal
    _kupe(50, 84) + _kupe(110, 90),  # 1 çiçekler 1
    _kupe(80, 140) + _kupe(160, 124),  # 2 çiçekler 2
    cizgi('M80,110 L84,40 M160,94 L156,36'),  # 3 saplar
], adimlar=[[0], [1], [3], [2]])

CICEKLI_KEMER = C([
    p('M30,190 L30,90 C30,40 170,40 170,90 L170,190 L150,190 L150,90 C150,60 50,60 50,90 L50,190 Z'),  # 0 kemer
    ayna(''.join(cicek5(x, y, 0.8) for x, y in [(40, 170), (40, 130), (40, 92), (60, 58), (90, 44)])),  # 1 çiçekler
    ayna(''.join(e(x, y, 8, 4, a) for x, y, a in [(28, 150, 30), (52, 112, -30), (30, 110, 30), (76, 50, -20), (54, 76, 40)])),  # 2 yapraklar
    e(100, 188, 60, 6),  # 3 yol
], adimlar=[[0], [1], [2], [3]])

CICEKLI_EL_ARABASI = C([
    p('M40,100 L160,100 L140,150 L60,150 Z'),  # 0 kasa
    c(150, 170, 18) + c(150, 170, 6),  # 1 teker
    cizgi('M60,150 L50,186 M140,150 L150,170 M40,100 L10,84 L4,86'),  # 2 sapı, ayak
    cicek5(70, 84, 1) + cicek5(100, 74, 1.1) + cicek5(130, 86, 1) + cizgi('M70,96 L70,100 M100,88 L100,100 M130,98 L130,100'),  # 3 çiçekler
    ''.join(e(x, 96, 8, 4, a) for x, a in [(56, -20), (86, 20), (116, -20), (146, 20)]),  # 4 yapraklar
], adimlar=[[0], [1], [2], [4], [3]])

KELEBEKLI_CICEK = C([
    cizgi('M80,110 L80,196') + p('M80,160 C60,140 36,146 30,160 C46,170 66,170 80,160 Z'),  # 0 sap, yaprak
    daire_etrafi(80, 80, 0, 6, lambda a: e(0, -22, 14, 20)),  # 1 taç
    c(80, 80, 12),  # 2 göbek
    e(156, 50, 18, 14, -30) + e(156, 76, 14, 10, 30) + e(130, 50, 18, 14, 30) + e(130, 76, 14, 10, -30),  # 3 kelebek kanatları
    e(143, 62, 4, 18) + cizgi('M141,46 L134,34 M145,46 L152,34'),  # 4 kelebek gövdesi
], adimlar=[[0], [1], [2], [3], [4]])

CICEKLI_CIZME = C([
    p('M60,80 L120,80 L120,150 L170,160 C184,164 184,190 170,190 L60,190 Z'),  # 0 çizme
    r(54, 72, 72, 16, 4),  # 1 kenar
    cicek5(70, 50, 1) + cicek5(100, 40, 1.1) + cicek5(126, 56, 0.9) + cizgi('M70,62 L74,72 M100,54 L96,72 M126,66 L118,72'),  # 2 çiçekler
    ''.join(c(x, y, 5) for x, y in [(84, 120), (100, 140), (140, 172), (80, 168)]),  # 3 benekler
    p('M60,190 L170,190 L170,196 L60,196 Z') + e(30, 186, 20, 6),  # 4 zemin
], adimlar=[[0], [1], [3], [2], [4]])

YENI = {
    'geyik': GEYIK, 'kurt': KURT, 'tembel-hayvan': TEMBEL_HAYVAN, 'pelikan': PELIKAN, 'tukan': TUKAN,
    'muhabbet-kusu': MUHABBET_KUSU, 'kertenkele': KERTENKELE, 'istakoz': ISTAKOZ, 'tirtil': TIRTIL, 'kugu': KUGU,
    'penguen-paten': PENGUEN_PATEN, 'kar-tavsani': KAR_TAVSANI, 'odun-yigini': ODUN_YIGINI,
    'kayak-gozlugu': KAYAK_GOZLUGU, 'termometre': TERMOMETRE, 'husky': HUSKY, 'kardan-kedi': KARDAN_KEDI,
    'karli-sokak-lambasi': KARLI_SOKAK_LAMBASI, 'karli-araba': KARLI_ARABA, 'buz-hokeyi': BUZ_HOKEYI,
    'okul-otobusu': OKUL_OTOBUSU, 'damperli-kamyon': DAMPERLI_KAMYON, 'gondol': GONDOL, 'sal': SAL,
    'golf-arabasi': GOLF_ARABASI, 'bicerdover': BICERDOVER, 'surat-teknesi': SURAT_TEKNESI,
    'tandem-bisiklet': TANDEM_BISIKLET, 'su-tankeri': SU_TANKERI, 'minibus': MINIBUS,
    'mandalina': MANDALINA, 'bogurtlen': BOGURTLEN, 'marul': MARUL, 'zencefil': ZENCEFIL, 'lici': LICI,
    'badem': BADEM, 'antep-fistigi': ANTEP_FISTIGI, 'tatli-patates': TATLI_PATATES,
    'meyve-salatasi': MEYVE_SALATASI, 'sebze-sepeti': SEBZE_SEPETI,
    'dalgic-dinozor': DALGIC_DINOZOR, 'futbolcu-dinozor': FUTBOLCU_DINOZOR, 'kampci-dinozor': KAMPCI_DINOZOR,
    'balerin-dinozor': BALERIN_DINOZOR, 'sihirbaz-dinozor': SIHIRBAZ_DINOZOR, 'korsan-dinozor': KORSAN_DINOZOR,
    'kovboy-dinozor': KOVBOY_DINOZOR, 'dedektif-dinozor': DEDEKTIF_DINOZOR,
    'bilim-insani-dinozor': BILIM_INSANI_DINOZOR, 'patenci-dinozor': PATENCI_DINOZOR,
    'begonvil': BEGONVIL, 'aslanagzi': ASLANAGZI, 'kozmos': KOZMOS, 'hanimeli': HANIMELI,
    'cicekli-kaktus': CICEKLI_KAKTUS, 'kupe-cicegi': KUPE_CICEGI, 'cicekli-kemer': CICEKLI_KEMER,
    'cicekli-el-arabasi': CICEKLI_EL_ARABASI, 'kelebekli-cicek': KELEBEKLI_CICEK, 'cicekli-cizme': CICEKLI_CIZME,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
