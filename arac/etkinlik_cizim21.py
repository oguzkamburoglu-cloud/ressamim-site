"""Parti 21 (24 Aralık 2026): her boyama teması için 10 yeni özgün çizim (200×200 kutu).

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
Simetri sayfasında kullanılanlar (akrep, karli-cesme, karli-tren-istasyonu, sus-sogani, cicekli-roket,
cicekli-sandalye, alabas, pomelo, jakaranda, kardan-maymun) x=100’e göre simetrik çizildi.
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


# ================= Hayvanlar =================

KARA_PANTER = C([
    cizgi('M0,188 L200,188') + p('M160,188 C164,176 184,176 188,188 Z'),  # 0 zemin, taş
    p('M150,110 C176,100 190,70 180,50 C176,46 170,50 173,56 C182,76 170,96 148,102 Z'),  # 1 kıvrık kuyruk
    r(52,130,14,56,6) + r(72,134,14,52,6) + r(122,134,14,52,6) + r(140,130,14,56,6),  # 2 bacaklar
    p('M44,120 C40,96 70,88 100,90 C132,90 158,96 158,118 C158,140 50,144 44,120 Z'),  # 3 uzun gövde
    p('M26,78 L28,60 L42,72 Z') + p('M50,70 L58,56 L62,74 Z'),  # 4 kulaklar
    c(42,92,22),  # 5 baş
    nokta(34,88,3) + nokta(50,88,3) + e(42,100,7,4) + cizgi('M30,104 l-14,-2 M30,108 l-14,4 M54,104 l14,-2 M54,108 l14,4'),  # 6 yüz, bıyıklar
])

KOMODO_EJDERI = C([
    cizgi('M0,188 L200,188') + cizgi('M160,188 l6,-10 l6,10'),  # 0 zemin
    p('M140,148 C170,150 190,160 198,176 C180,168 160,166 136,166 Z'),  # 1 uzun kuyruk
    p('M56,156 L44,184 L62,184 L70,160 Z') + p('M84,160 L80,186 L96,186 L98,162 Z') + p('M112,158 L108,186 L124,186 L126,160 Z') + p('M132,156 L140,184 L156,184 L144,154 Z'),  # 2 bacaklar
    p('M40,150 C44,132 80,126 110,128 C130,130 146,138 146,152 C146,166 120,170 90,170 C60,170 38,164 40,150 Z'),  # 3 iri gövde
    p('M44,144 C34,132 20,132 8,138 C2,144 6,150 14,152 C24,154 36,156 46,156 Z'),  # 4 baş
    nokta(22,141,3) + cizgi('M10,148 L36,150') + cizgi('M8,146 l-7,-4 M8,146 l-7,4'),  # 5 göz, ağız, çatal dil
    ''.join(c(x, y, 3) for x, y in [(70,140),(90,138),(110,140),(80,154),(100,154),(120,150)]),  # 6 pullar
], adimlar=[[4, 5], [3], [1], [2], [6], [0]])

BABUN = C([
    cizgi('M0,188 L200,188') + p('M30,188 C40,174 160,174 170,188 Z'),  # 0 kaya
    cizgi('M140,170 C170,150 172,120 160,110'),  # 1 kuyruk
    p('M60,176 C50,140 70,108 100,108 C130,108 150,140 140,176 Z'),  # 2 gövde
    r(56,140,16,40,8) + r(128,140,16,40,8) + e(80,178,18,8) + e(120,178,18,8),  # 3 kollar, ayaklar
    c(64,70,8) + c(136,70,8),  # 4 kulaklar
    c(100,74,36),  # 5 yeleli baş
    p('M84,60 C84,50 116,50 116,60 L112,100 C108,108 92,108 88,100 Z'),  # 6 uzun burunlu yüz
    nokta(93,66,3.5) + nokta(107,66,3.5) + nokta(96,96,2) + nokta(104,96,2) + cizgi('M86,56 Q100,52 114,56'),  # 7 gözler, burun
], adimlar=[[5], [6], [7], [4], [2], [3, 1, 0]])

MISK_OKUZU = C([
    cizgi('M0,188 L200,188') + _kar((24,40),(176,30),(110,24)),  # 0 karlı tundra
    r(60,150,14,36,4) + r(80,152,14,34,4) + r(126,152,14,34,4) + r(146,150,14,36,4),  # 1 bacaklar
    p('M40,120 C40,84 80,72 120,76 C160,80 176,104 172,136 C170,160 160,164 150,160 C140,168 130,160 120,166 '
      'C110,160 100,168 90,162 C80,168 70,160 60,166 C48,160 40,150 40,120 Z'),  # 2 uzun tüylü gövde
    cizgi('M76,100 C80,120 76,140 78,156 M104,96 C108,120 104,140 106,160 M134,100 C138,120 134,140 136,158'),  # 3 tüy çizgileri
    e(40,118,20,24),  # 4 baş
    p('M24,98 C10,96 6,112 14,124 C18,116 20,108 30,104 Z') + p('M56,98 C70,96 74,112 66,124 C62,116 60,108 50,104 Z'),  # 5 kıvrık boynuzlar
    nokta(32,116,3) + nokta(48,116,3) + e(40,132,8,5),  # 6 yüz
])

AY_BALIGI = C([
    deniz(20, 5),  # 0 deniz
    p('M96,54 L110,8 L124,56 Z'),  # 1 üst yüzgeç
    p('M96,146 L110,190 L124,144 Z'),  # 2 alt yüzgeç
    p('M30,100 C30,56 70,40 110,44 C140,46 150,60 150,70 C160,80 160,120 150,130 C150,140 140,154 110,156 C70,160 30,144 30,100 Z'),  # 3 yuvarlak gövde
    p('M150,70 C166,74 170,90 166,100 C170,110 166,126 150,130 Z'),  # 4 kısa kuyruk
    c(56,86,7) + nokta(56,86,3) + e(36,104,4,5) + e(82,100,5,10),  # 5 göz, ağız, solungaç
    c(14,60,5) + c(20,44,3) + c(180,30,4),  # 6 kabarcıklar
], adimlar=[[3], [5], [1, 2], [4], [6, 0]])

FENER_BALIGI = C([
    p('M0,180 C40,172 80,186 120,178 C150,172 180,182 200,176 L200,196 L0,196 Z'),  # 0 deniz dibi
    p('M150,100 L190,74 L184,104 L190,134 Z'),  # 1 kuyruk
    p('M40,104 C40,64 100,52 140,70 C158,80 158,124 140,134 C100,154 40,144 40,104 Z'),  # 2 gövde
    p('M40,104 C52,118 76,124 96,118 L92,112 C74,116 56,112 46,102 Z') + cizgi('M52,110 l3,-6 l3,6 M64,114 l3,-6 l3,6 M76,116 l3,-6 l3,6'),  # 3 dişli ağız
    cizgi('M90,62 C86,30 60,20 44,30') + c(44,38,8),  # 4 ışıklı olta
    c(80,84,9) + nokta(80,84,4),  # 5 göz
    p('M110,124 L104,150 L126,128 Z') + p('M120,66 L130,48 L140,70 Z'),  # 6 yüzgeçler
    cizgi('M30,32 l-8,-4 M32,42 l-10,0 M44,22 l0,-10'),  # 7 ışık çizgileri
])

UCAN_BALIK = C([
    deniz(150, 6),  # 0 deniz
    cizgi('M30,150 C30,140 36,136 40,140 M44,150 C46,138 52,136 54,142'),  # 1 su sıçraması
    p('M80,90 L60,40 L118,82 Z') + p('M96,108 L74,142 L114,108 Z'),  # 2 kanat gibi yüzgeçler
    p('M40,100 C50,84 120,80 150,94 C156,98 156,104 150,108 C120,120 50,116 40,100 Z'),  # 3 gövde
    p('M150,100 L184,80 L172,102 L188,124 Z'),  # 4 çatal kuyruk
    c(56,98,5) + nokta(56,98,2) + cizgi('M42,102 l6,0'),  # 5 göz, ağız
    c(170,30,14),  # 6 güneş
])

AKREP = C([
    p('M0,176 C50,170 150,182 200,174 L200,196 L0,196 Z'),  # 0 kum
    ayna(cizgi('M86,96 L60,84 L50,70 M86,108 L56,104 L44,94 M88,120 L58,124 L46,118 M90,132 L62,142 L52,140')),  # 1 bacaklar
    ayna(p('M90,80 L70,60 L62,40 C56,34 48,36 50,44 L54,52 L46,50 C42,40 50,30 60,30 C70,30 74,40 74,52 L94,74 Z')),  # 2 kıskaçlar
    c(100,150,9) + c(100,166,8) + c(100,180,7) + p('M94,184 L100,196 L106,184 Z'),  # 3 kuyruk boğumları, iğne
    e(100,110,16,34),  # 4 gövde
    nokta(94,84,2.5) + nokta(106,84,2.5) + cizgi('M86,104 L114,104 M85,116 L115,116 M86,128 L114,128'),  # 5 gözler, boğumlar
])

SUMRU = C([
    deniz(160, 5),  # 0 deniz
    p('M96,96 L140,50 L150,56 L112,100 Z'),  # 1 arka kanat
    p('M50,100 C60,88 110,86 140,96 C150,100 150,106 140,108 C110,116 64,114 50,100 Z'),  # 2 gövde
    p('M140,100 L190,82 L162,104 L192,120 L140,106 Z'),  # 3 çatal kuyruk
    p('M80,104 L50,150 L64,154 L104,108 Z'),  # 4 ön kanat
    c(56,98,14) + p('M43,94 C46,82 66,80 70,94 Z'),  # 5 baş ve başlık
    p('M43,100 L18,104 L43,106 Z') + nokta(54,96,3),  # 6 sivri gaga, göz
    c(30,36,12),  # 7 güneş
], adimlar=[[5, 6], [2], [3], [1, 4], [0, 7]])

LORI = C([
    p('M0,140 C60,130 140,150 200,136 L200,148 C140,162 60,142 0,152 Z') + cizgi('M150,140 l20,-30 l10,4'),  # 0 dal
    e(100,118,34,26),  # 1 gövde
    r(66,124,14,26,7) + r(120,124,14,26,7) + r(84,128,12,22,6) + r(104,128,12,22,6),  # 2 dala tutunan kol ve bacaklar
    c(76,50,7) + c(124,50,7),  # 3 kulaklar
    c(100,72,30),  # 4 baş
    e(88,72,11,13) + e(112,72,11,13),  # 5 göz halkaları
    c(88,72,6) + c(112,72,6) + nokta(88,72,3) + nokta(112,72,3) + nokta(100,88,2.5) + cizgi('M100,44 L100,62'),  # 6 iri gözler
    e(30,128,10,5,-20) + e(176,124,10,5,20),  # 7 yapraklar
])

# ================= Kış =================

KARDAN_MAYMUN = C([
    r(0,184,200,12,2),  # 0 karlı zemin
    c(100,150,36),  # 1 alt kar topu
    ayna(cizgi('M68,124 L40,104 M50,111 l-6,-10')),  # 2 dal kollar
    ayna(c(68,86,10)),  # 3 kulaklar
    c(100,86,30),  # 4 baş
    p('M80,86 C80,70 120,70 120,86 C120,106 80,106 80,86 Z'),  # 5 yüz
    ayna(nokta(91,84,3.5)) + cizgi('M92,96 Q100,100 108,96') + c(100,140,4) + c(100,158,4),  # 6 göz, ağız, düğmeler
    p('M76,62 C76,42 124,42 124,62 Z') + r(70,58,60,8,4) + c(100,38,7),  # 7 ponponlu bere
])

KARDAN_ORDEK = C([
    _karli_yer(184),  # 0 karlı yer
    e(96,150,50,32),  # 1 gövde topu
    p('M140,134 L170,118 L156,146 Z'),  # 2 kuyruk
    c(70,96,26),  # 3 baş topu
    e(40,104,16,7),  # 4 gaga
    nokta(66,90,3.5) + p('M90,140 C110,124 136,130 140,146 C120,150 100,150 90,140 Z'),  # 5 göz, kanat
    r(56,116,40,10,5) + r(82,120,10,22,4),  # 6 atkı
    p('M48,84 C48,62 92,62 92,84 Z') + c(70,62,6),  # 7 bere
], adimlar=[[3], [4, 5], [1], [2], [6, 7], [0]])

KARDAN_KANGURU = C([
    _karli_yer(184),  # 0 karlı yer
    p('M120,160 C150,170 176,176 190,184 C170,186 140,184 116,176 Z'),  # 1 kuyruk
    e(80,180,22,7) + e(118,180,20,7),  # 2 ayaklar
    e(98,142,36,38),  # 3 gövde topu
    p('M80,150 C80,176 116,176 116,150 Z') + c(98,150,8),  # 4 kesesi ve yavrusu
    e(84,54,6,16,-15) + e(108,54,6,16,15),  # 5 kulaklar
    e(96,84,20,24),  # 6 baş
    nokta(90,80,3) + nokta(102,80,3) + e(96,96,5,3) + cizgi('M72,120 L54,110 M124,120 L142,110'),  # 7 yüz, dal kollar
    r(78,104,40,9,4),  # 8 atkı
])

PATENCI_AYI = C([
    p('M0,170 C60,164 140,176 200,168 L200,196 L0,196 Z') + cizgi('M30,184 l30,0 M120,188 l40,0'),  # 0 buz
    rr(60,128,18,40,8,-20) + rr(112,130,18,38,8,20),  # 1 bacaklar
    r(40,166,40,6,3) + cizgi('M44,172 l0,5 M76,172 l0,5 M40,177 l42,0') + r(116,164,40,6,3) + cizgi('M120,170 l0,5 M152,170 l0,5 M116,175 l42,0'),  # 2 patenler
    e(96,108,36,36),  # 3 gövde
    rr(36,86,14,40,7,50) + rr(142,86,14,40,7,-50),  # 4 açık kollar
    c(76,42,8) + c(116,42,8),  # 5 kulaklar
    c(96,60,24),  # 6 baş
    e(96,68,10,7) + nokta(96,64,3) + nokta(88,54,3) + nokta(104,54,3),  # 7 burun, gözler
    r(76,82,40,8,4),  # 8 atkı
])

KARLI_CESME = C([
    r(0,184,200,12,2),  # 0 karlı meydan
    p('M30,150 L170,150 L160,184 L40,184 Z'),  # 1 havuz
    p('M26,146 C40,138 60,150 80,142 C90,138 110,138 120,142 C140,150 160,138 174,146 L174,154 L26,154 Z'),  # 2 havuz kenarındaki kar
    r(88,90,24,56,3),  # 3 sütun
    p('M60,86 L140,86 L128,104 L72,104 Z'),  # 4 üst çanak
    p('M56,84 C70,74 90,82 100,74 C110,82 130,74 144,84 Z'),  # 5 çanaktaki kar
    ayna(cizgi('M76,104 l2,10 l2,-10 M88,104 l2,12 l2,-12 M40,154 l2,10 l2,-10 M58,154 l2,12 l2,-12')),  # 6 buz sarkıtları
    c(100,62,10) + r(96,70,8,6),  # 7 tepe süsü
    ayna(_kar((24,40),(50,20))),  # 8 kar taneleri
])

KARLI_KAMYONET = C([
    r(0,184,200,8,2),  # 0 yol
    p('M20,120 L110,120 L110,96 C110,86 116,80 126,80 L156,80 L176,112 L186,116 L186,160 L20,160 Z'),  # 1 kasa ve kabin
    p('M120,88 L152,88 L166,112 L120,112 Z'),  # 2 cam
    _teker(54,164,18) + _teker(150,164,18),  # 3 tekerlekler
    p('M118,80 C126,70 150,70 158,80 Z') + p('M22,120 C30,108 50,112 60,106 C72,112 92,106 108,120 Z'),  # 4 tavandaki ve kasadaki kar
    r(180,124,8,10,2) + r(16,126,6,10,2),  # 5 farlar
    cizgi('M114,120 L114,156 M124,126 l10,0'),  # 6 kapı çizgisi
    _kar((30,40),(80,30),(176,40)),  # 7 kar taneleri
])

KIZAKLI_KURBAGA = C([
    p('M0,150 L200,186 L200,196 L0,196 Z'),  # 0 karlı yokuş
    p('M40,150 L150,170 L146,178 L36,158 Z') + cizgi('M40,162 C28,160 26,148 34,146 M146,180 L170,184 C180,186 182,176 176,174'),  # 1 kızak
    e(96,138,34,22,10),  # 2 gövde
    e(64,150,14,6,10) + e(130,160,14,6,10),  # 3 bacaklar
    e(100,108,30,20,10),  # 4 baş
    c(82,90,10) + c(112,94,10) + nokta(82,90,4) + nokta(112,94,4),  # 5 iri gözler
    cizgi('M84,114 Q100,122 118,116') + rr(72,124,50,8,4,10),  # 6 gülüş, atkı
    _kar((30,40),(160,36),(110,30)),  # 7 kar taneleri
])

KARTOPU_YAPAN_PENGUEN = C([
    _karli_yer(184),  # 0 karlı yer
    c(140,160,26) + c(184,180,6),  # 1 büyük kartopu
    e(70,130,30,46),  # 2 gövde
    e(74,138,18,34),  # 3 karın
    e(40,130,8,20,20) + e(104,140,8,20,-50),  # 4 yüzgeçler
    e(58,178,12,5) + e(86,178,12,5),  # 5 ayaklar
    p('M80,96 L96,100 L80,104 Z') + nokta(74,94,3),  # 6 gaga, göz
    p('M48,90 C48,66 90,66 90,90 Z') + c(70,68,6),  # 7 bere
])

KARLI_TREN_ISTASYONU = C([
    r(0,184,200,12,2),  # 0 karlı peron
    r(30,90,140,94,2),  # 1 bina
    p('M20,92 L100,50 L180,92 Z'),  # 2 çatı
    p('M20,90 L100,48 L180,90 L172,94 L100,56 L28,94 Z'),  # 3 çatıdaki kar
    c(100,74,10) + cizgi('M100,74 L100,68 M100,74 L105,76'),  # 4 saat
    p('M84,184 L84,140 C84,128 116,128 116,140 L116,184 Z'),  # 5 kapı
    ayna(r(44,110,26,30,3) + cizgi('M57,110 L57,140 M44,125 L70,125')),  # 6 pencereler
    ayna(cizgi('M12,184 L12,142') + c(12,136,6)),  # 7 lambalar
    ayna(_kar((40,30))),  # 8 kar taneleri
])

ATLI_KIZAK = C([
    _karli_yer(184),  # 0 karlı yer
    p('M110,150 L190,150 L186,120 L176,120 L170,140 L120,140 L116,124 L106,124 Z')
    + cizgi('M100,168 L190,168 C198,168 198,160 192,158 M120,150 L120,168 M176,150 L176,168'),  # 1 kızak
    r(30,140,8,40,3) + r(44,142,8,38,3) + r(70,142,8,38,3) + r(84,140,8,40,3),  # 2 atın bacakları
    e(60,130,36,20),  # 3 atın gövdesi
    p('M34,126 C30,110 28,96 26,88 L8,96 C4,98 4,106 10,106 L22,104 C22,114 24,122 26,132 Z') + e(26,82,5,8,20),  # 4 boyun, baş, kulak
    cizgi('M30,88 C34,100 36,112 40,122') + nokta(16,98,2.5) + cizgi('M96,124 C108,130 108,144 100,152'),  # 5 yele, göz, kuyruk
    cizgi('M12,102 C50,110 90,120 110,140'),  # 6 dizgin
    c(38,134,4) + c(48,136,4),  # 7 çıngıraklar
])

# ================= Taşıtlar =================

TUNEL_ACMA_MAKINESI = C([
    cizgi('M0,184 L200,184') + cizgi('M0,40 C60,30 140,30 200,40'),  # 0 tünel
    r(50,80,130,90,10),  # 1 silindir gövde
    c(50,125,48),  # 2 kesici kafa
    cizgi('M50,81 L50,169 M6,125 L94,125 M19,94 L81,156 M19,156 L81,94') + c(50,125,10),  # 3 kollar
    ''.join(c(x, y, 4) for x, y in [(50,91),(84,125),(50,159),(16,125),(74,101),(74,149),(26,149),(26,101)]),  # 4 kesici dişler
    cizgi('M110,80 L110,170 M150,80 L150,170'),  # 5 halkalar
    r(100,170,80,10,3) + ''.join(c(x, 176, 5) for x in (110, 130, 150, 170)),  # 6 yürüyen bant
    c(160,96,6),  # 7 lamba
])

BALYA_MAKINESI = C([
    cizgi('M0,184 L200,184') + ''.join(cizgi(f'M{x},184 l3,-6') for x in range(10, 200, 20)),  # 0 biçilmiş tarla
    p('M40,90 L150,90 C160,90 166,100 166,110 L166,160 L40,160 Z'),  # 1 makine gövdesi
    c(110,125,30),  # 2 yuvarlak kapak
    cizgi('M90,125 a20,20 0 1,0 40,0 a14,14 0 1,0 -28,0 a8,8 0 1,0 16,0'),  # 3 sarmal
    _teker(70,162,18),  # 4 tekerlek
    cizgi('M40,120 L6,130') + r(26,150,40,14,4),  # 5 çeki demiri, toplayıcı
    c(176,166,18) + cizgi('M164,154 C170,166 170,174 166,180'),  # 6 rulo balya
    c(170,36,12),  # 7 güneş
])

TANKER_GEMISI = C([
    deniz(150, 6),  # 0 deniz
    p('M10,120 L190,120 L176,160 L24,160 Z'),  # 1 gövde
    cizgi('M30,120 L30,112 L150,112 L150,120') + ''.join(c(x, 112, 5) for x in (50, 80, 110, 140)),  # 2 güverte boruları
    r(150,72,34,40,3) + r(156,62,22,10,2),  # 3 köprü
    r(154,80,26,8,2),  # 4 camlar
    r(162,40,12,22,2),  # 5 baca
    cizgi('M20,140 L182,140'),  # 6 gövde çizgisi
    c(172,30,6) + c(182,20,5),  # 7 duman
    cizgi('M40,50 q8,-8 16,0 q8,-8 16,0'),  # 8 martı
])

KABLOLU_TRAMVAY = C([
    r(0,180,200,16) + cizgi('M0,186 L200,186'),  # 0 sokak ve ray
    r(30,78,140,42,2) + cizgi('M60,78 L60,120 M90,78 L90,120 M110,78 L110,120 M140,78 L140,120'),  # 1 açık bölme ve direkler
    r(30,120,140,44,4),  # 2 alt gövde
    r(34,108,132,8,2),  # 3 oturak
    r(26,66,148,12,4) + r(40,58,120,10,3),  # 4 çatı
    c(60,170,10) + c(140,170,10),  # 5 tekerlekler
    c(100,48,6) + c(38,142,5) + c(162,142,5),  # 6 zil, farlar
    cizgi('M100,164 L100,184'),  # 7 kablo kolu
])

DREZIN = C([
    r(0,174,200,6,2) + ''.join(r(x, 180, 14, 8, 2) for x in range(6, 200, 30)),  # 0 ray ve traversler
    r(40,140,120,14,3),  # 1 platform
    _teker(64,162,14) + _teker(136,162,14),  # 2 tekerlekler
    p('M94,140 L100,90 L106,140 Z'),  # 3 ayak
    r(50,84,100,8,4) + r(46,80,8,16,3) + r(146,80,8,16,3),  # 4 pompa kolu
    c(100,88,6),  # 5 mil
    cizgi('M20,120 l-14,0 M24,132 l-16,0'),  # 6 hız çizgileri
    c(170,30,12),  # 7 güneş
])

HIDROFOIL = C([
    deniz(150, 5),  # 0 deniz
    r(50,130,8,34,2) + r(140,130,8,34,2),  # 1 ayaklar
    r(36,160,36,6,3) + r(126,160,36,6,3),  # 2 su kanatları
    p('M20,100 L170,100 C186,100 190,112 184,130 L30,130 Z'),  # 3 gövde
    p('M60,100 L66,70 L150,70 L160,100 Z'),  # 4 kabin
    ''.join(r(x, 78, 16, 14, 3) for x in (72, 94, 116, 136)),  # 5 camlar
    cizgi('M10,150 C20,144 30,150 40,144 M160,150 c10,-6 20,0 30,-6'),  # 6 köpük
    cizgi('M150,70 L150,50') + p('M150,50 L166,56 L150,62 Z'),  # 7 bayrak
])

KAYAKLI_UCAK = C([
    _karli_yer(184),  # 0 karlı yer
    rr(30,170,70,7,3,0) + rr(110,170,70,7,3,0) + cizgi('M60,170 L66,128 M80,170 L74,128 M140,170 L134,128 M156,170 L150,128'),  # 1 kayaklar
    p('M28,110 C28,96 44,90 60,90 L160,96 L190,82 L192,100 L170,120 C120,136 44,136 28,124 Z'),  # 2 gövde
    r(50,80,100,8,3) + cizgi('M70,88 L80,108 M130,88 L120,108'),  # 3 üst kanat
    e(22,112,4,22) + c(22,112,4),  # 4 pervane
    r(64,98,20,12,3) + r(90,98,20,12,3),  # 5 camlar
    p('M168,96 L178,62 L190,62 L186,96 Z'),  # 6 kuyruk
])

GIROKOPTER = C([
    cizgi('M0,186 L200,186'),  # 0 pist
    e(100,30,90,6) + r(96,30,8,48,2),  # 1 pervane ve direk
    e(100,104,50,28),  # 2 gövde
    cizgi('M146,104 L180,96') + p('M176,80 L190,80 L192,112 L176,108 Z'),  # 3 kuyruk
    e(158,102,4,20),  # 4 arka pervane
    p('M66,100 C70,82 96,78 104,94 L104,106 L66,106 Z'),  # 5 kokpit camı
    cizgi('M80,128 L74,166 M120,128 L126,166 M60,166 L140,166') + c(74,174,8) + c(126,174,8),  # 6 tekerlekler
    c(86,92,8),  # 7 pilot
], adimlar=[[2], [5, 7], [3, 4], [1], [6, 0]])

UCAK_CEKICI = C([
    r(0,180,200,16,2) + cizgi('M10,188 l30,0 M80,188 l30,0 M150,188 l30,0'),  # 0 apron
    p('M200,40 L130,40 C100,40 84,58 84,76 C84,94 100,106 130,106 L200,106 Z'),  # 1 uçağın burnu
    p('M100,58 C106,50 118,48 130,50 L130,64 L96,66 Z') + ''.join(c(x, 72, 5) for x in (156, 176, 196)),  # 2 kokpit camı, pencereler
    r(140,106,8,38,2) + c(144,152,12),  # 3 burun tekerleği
    r(10,140,110,28,6) + r(20,120,40,22,4),  # 4 çekici gövdesi
    _teker(36,170,12) + _teker(96,170,12),  # 5 tekerlekler
    cizgi('M120,154 L134,154'),  # 6 çeki demiri
    r(34,112,10,8,3),  # 7 tepe lambası
])

SISME_BOT = C([
    deniz(140, 6),  # 0 deniz
    p('M20,110 C20,96 30,90 44,90 L170,90 C186,90 192,104 186,118 L176,140 L40,140 C28,140 20,126 20,110 Z'),  # 1 şişme gövde
    p('M44,104 L166,104 L160,126 L48,126 Z'),  # 2 iç taban
    r(120,70,40,10,3) + r(150,58,24,34,4),  # 3 motor
    cizgi('M30,100 C40,96 50,96 60,100 M80,98 C90,94 100,94 110,98'),  # 4 tutma ipi
    r(70,82,22,22,6) + c(81,72,10),  # 5 can yelekli çocuk
    cizgi('M178,140 c6,-6 12,0 18,-6'),  # 6 köpük
    c(36,36,12),  # 7 güneş
])

# ================= Meyve ve sebze =================

ALABAS = C([
    r(0,184,200,12,2),  # 0 tezgâh
    ayna(cizgi('M86,108 C78,80 66,60 54,44') + e(48,36,16,10,-40)),  # 1 yan saplar, yapraklar
    cizgi('M100,104 L100,44') + e(100,32,10,16),  # 2 orta yaprak
    c(100,140,44),  # 3 yumru
    ayna(cizgi('M74,124 q4,-6 8,0 M68,148 q4,-6 8,0')) + cizgi('M96,166 q4,-6 8,0'),  # 4 yaprak izleri
    cizgi('M100,184 L100,192'),  # 5 kök
])

HINDIBA = C([
    _masa(),  # 0 masa
    p('M60,176 C40,150 46,90 70,60 C80,48 90,48 96,60 C110,90 110,150 96,176 Z'),  # 1 hindiba başı
    cizgi('M78,170 C66,140 66,100 78,66 M86,172 C96,140 96,100 84,62'),  # 2 yaprak çizgileri
    p('M120,176 C110,150 116,120 134,110 C150,120 156,150 146,176 Z') + cizgi('M134,120 L134,170'),  # 3 kesilmiş yarısı
    cizgi('M170,176 L170,90 M170,130 L156,120'),  # 4 çiçek sapı
    cicek5(170,80,0.9,8),  # 5 mavi çiçek
    e(180,150,10,4,-30),  # 6 yaprak
])

ZERDECAL = C([
    _masa(),  # 0 masa
    p('M110,140 L190,140 C186,170 170,180 150,180 C130,180 114,170 110,140 Z'),  # 1 kase
    p('M114,140 C124,118 176,118 186,140 Z'),  # 2 toz yığını
    p('M50,142 C30,100 40,50 70,28 C80,68 74,110 60,142 Z') + cizgi('M54,140 C56,100 62,64 70,30'),  # 3 zerdeçal yaprağı
    p('M20,160 C20,140 40,134 56,140 C70,130 90,134 96,146 C104,140 112,148 106,160 C90,172 30,176 20,160 Z'),  # 4 kök
    e(86,136,9,7,20) + c(26,168,9) + c(26,168,4),  # 5 kök çıkıntısı, kesilmiş dilim
    cizgi('M40,150 q4,6 0,12 M60,148 q4,6 0,12 M80,148 q4,6 0,12'),  # 6 kök halkaları
])

BEKTASI_UZUMU = C([
    cizgi('M10,40 C60,50 120,40 190,60'),  # 0 dal
    e(48,70,22,16,20) + e(156,82,22,16,-20),  # 1 yapraklar
    cizgi('M70,46 L70,80 M100,44 L96,94 M130,48 L136,84'),  # 2 saplar
    c(70,100,20) + c(96,116,22) + c(136,104,20),  # 3 meyveler
    cizgi('M70,82 C62,94 62,106 70,118 M70,82 C78,94 78,106 70,118 M96,96 C86,110 86,122 96,136 '
          'M96,96 C106,110 106,122 96,136 M136,86 C128,98 128,110 136,122 M136,86 C144,98 144,110 136,122'),  # 4 meyve çizgileri
    c(72,152,10) + c(96,150,10) + c(120,152,10),  # 5 kasedeki meyveler
    p('M40,154 L160,154 C156,180 130,188 100,188 C70,188 44,180 40,154 Z'),  # 6 kase
])

ALIC = C([
    cizgi('M20,180 C60,140 100,120 180,30') + cizgi('M100,124 L150,140'),  # 0 dal
    p('M60,120 l-20,-10 l6,-8 l-10,-10 l14,-4 l2,-14 l14,8 l10,-8 l2,16 Z')
    + p('M140,80 l20,-6 l-4,-10 l14,-6 l-10,-10 l8,-12 l-16,2 l-6,-12 l-6,14 Z'),  # 1 dilimli yapraklar
    cizgi('M110,116 L100,140 M110,116 L118,146 M110,116 L130,132 M150,140 L146,160 M150,140 L162,156'),  # 2 meyve sapları
    c(100,148,9) + c(118,154,9) + c(132,140,9) + c(146,168,9) + c(164,164,9),  # 3 meyveler
    ''.join(cizgi(f'M{x - 3},{y + 5} l3,3 l3,-3') for x, y in [(100,148),(118,154),(132,140),(146,168),(164,164)]),  # 4 meyve uçları
    cizgi('M70,150 l-10,-4 M160,54 l10,4'),  # 5 dikenler
], adimlar=[[0], [1], [2], [3], [4, 5]])

IGDE = C([
    cizgi('M10,60 C60,60 120,70 190,50'),  # 0 dal
    ''.join(e(x, y, 18, 5, a) for x, y, a in [(40,48,-20),(80,74,20),(120,52,-15),(160,70,25),(56,78,30)]),  # 1 dar yapraklar
    cizgi('M70,62 L70,90 M100,66 L104,96 M140,62 L142,90'),  # 2 saplar
    e(70,104,10,15) + e(104,110,10,15) + e(142,104,10,15),  # 3 oval meyveler
    ''.join(nokta(x, y, 1.5) for x, y in [(66,100),(74,108),(100,106),(108,114),(138,100),(146,108)]),  # 4 benekler
    ''.join(e(x, 150, 9, 13) for x in (76, 98, 120)),  # 5 kasedeki meyveler
    p('M50,150 L150,150 C146,178 124,186 100,186 C76,186 54,178 50,150 Z'),  # 6 kase
])

KECIBOYNUZU = C([
    _masa(),  # 0 masa
    cizgi('M20,30 C80,30 140,40 190,30'),  # 1 dal
    p('M60,34 C54,70 56,110 66,140 C74,144 78,138 74,130 C66,104 66,70 70,36 Z')
    + p('M110,38 C112,74 120,110 134,134 C142,136 144,128 138,122 C126,100 120,72 120,38 Z'),  # 2 sarkan kabuklar
    e(40,48,16,8,30) + e(160,48,16,8,-30) + e(150,24,14,7,10),  # 3 yapraklar
    cizgi('M64,60 C62,90 64,110 70,130 M116,60 C120,90 124,108 134,126'),  # 4 kabuk çizgileri
    p('M20,168 C60,160 110,160 150,166 C158,170 156,178 148,178 C110,174 60,176 22,178 C14,176 14,170 20,168 Z'),  # 5 masadaki kabuk
    ''.join(e(x, 170, 4, 3) for x in (164, 174, 184)),  # 6 çekirdekler
])

ALTIN_CILEK = C([
    _masa(),  # 0 masa
    p('M60,100 C30,110 30,150 60,170 C90,150 90,110 60,100 Z'),  # 1 kapalı fener kabuk
    cizgi('M60,100 L60,170 M60,100 C46,120 46,150 60,170 M60,100 C74,120 74,150 60,170 M60,100 L64,86'),  # 2 kabuk çizgileri, sap
    p('M130,120 C100,100 96,70 110,60 C120,80 126,100 134,118 Z') + p('M138,118 C150,90 170,76 186,80 C176,100 160,114 142,124 Z')
    + p('M126,126 C100,130 86,150 90,170 C108,160 122,146 132,132 Z'),  # 3 açılmış kabuk
    c(136,140,22),  # 4 meyve
    c(128,132,4),  # 5 parlaklık
    c(170,172,8) + c(186,172,7),  # 6 küçük meyveler
])

KIVANO = C([
    _masa(),  # 0 masa
    e(70,130,44,30,-15),  # 1 bütün meyve
    ''.join(ucgen(x, y, 4, 8) for x, y in [(50,116),(70,108),(92,114),(46,140),(66,134),(88,138),(60,156),(82,156)]),  # 2 boynuzlar
    e(150,150,36,26),  # 3 kesilmiş yarı
    e(150,150,28,19) + ''.join(e(x, y, 3, 2) for x, y in [(138,144),(150,140),(162,146),(140,156),(156,158),(150,150)]),  # 4 içi ve çekirdekler
    ''.join(ucgen(x, y, 3, 6) for x, y in [(124,138),(176,138),(150,126)]),  # 5 kenardaki dikenler
])

POMELO = C([
    _masa(),  # 0 masa
    p('M100,48 C150,48 170,100 160,140 C150,176 50,176 40,140 C30,100 50,48 100,48 Z'),  # 1 iri meyve
    ayna(e(80,40,20,8,-20)) + r(96,36,8,16,3),  # 2 sap, yapraklar
    ayna(''.join(nokta(x, y, 1.8) for x, y in [(70,90),(62,120),(80,140),(76,110),(90,160)])) + nokta(100,120,1.8),  # 3 kabuk gözenekleri
    ayna(p('M8,180 C8,160 28,150 44,160 L44,180 Z')),  # 4 dilimler
])

# ================= Dinozorlar =================

KRIKETCI_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(150,140,4,48) + r(160,140,4,48) + r(170,140,4,48) + cizgi('M148,140 L176,140'),  # 0 saha, kale
    *_d(-2,76,0.62),  # 1–6 dinozor
    rr(76,116,9,44,4,30),  # 7 sopa
    c(124,118,6) + cizgi('M119,115 q5,4 10,0'),  # 8 top
    p('M66,104 C68,92 90,90 92,102 Z') + r(88,99,12,4,2),  # 9 kep
])

RAGBICI_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M150,188 L150,60 M190,188 L190,60 M150,120 L190,120'),  # 0 saha, kale direkleri
    *_d(-2,69,0.66),  # 1–6 dinozor
    e(90,150,14,9,-30) + cizgi('M82,154 L98,146'),  # 7 oval top
    cizgi('M42,150 L74,150 M40,160 L76,160'),  # 8 forma çizgileri
    cizgi('M120,100 l12,0 M122,112 l14,0'),  # 9 hız çizgileri
])

UZUN_ATLAYAN_DINOZOR = C([
    r(0,184,120,6,2) + p('M120,176 C140,170 180,170 200,176 L200,190 L120,190 Z'),  # 0 koşu yolu, kum havuzu
    *_d(40,40,0.6),  # 1–6 havada dinozor
    cizgi('M6,150 C26,110 40,90 56,84'),  # 7 sıçrayış yayı
    e(150,182,6,3) + e(166,182,6,3),  # 8 kumdaki izler
    cizgi('M190,176 L190,130') + p('M190,130 L172,136 L190,142 Z'),  # 9 bayrak
])

SIRIKLA_ATLAYAN_DINOZOR = C([
    r(110,160,90,28,6),  # 0 minder
    r(116,100,4,60) + r(190,100,4,60) + cizgi('M116,100 L194,100'),  # 1 çıta
    cizgi('M20,186 C50,140 100,100 130,72'),  # 2 sırık
    *_d(70,4,0.5),  # 3–8 dinozor
    cizgi('M60,40 l-10,-4 M60,52 l-12,0'),  # 9 hareket çizgileri
])

ORIGAMICI_DINOZOR = C([
    cizgi('M0,190 L200,190') + r(96,150,100,10,3) + r(104,160,8,30) + r(178,160,8,30),  # 0 zemin, masa
    *_d(-2,86,0.58),  # 1–6 dinozor
    p('M130,148 L150,120 L160,140 L190,118 L176,148 Z'),  # 7 kâğıt turna
    p('M120,40 L180,60 L120,70 L132,58 Z'),  # 8 duvardaki kâğıt uçak
    p('M70,140 L88,130 L94,146 L76,154 Z'),  # 9 elindeki kâğıt
])

HAYVAN_BAKICISI_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M120,188 L120,130 M160,188 L160,130 M198,188 L198,130 M120,140 L198,140 M120,166 L198,166'),  # 0 çit
    *_d(-2,80,0.6),  # 1–6 dinozor
    p('M66,150 L88,150 L84,172 L70,172 Z') + cizgi('M66,150 C70,140 84,140 88,150'),  # 7 kova
    p('M72,150 l6,-10 l6,10 Z'),  # 8 kovadaki balık
    e(140,170,12,18) + c(140,146,9) + p('M132,146 L124,148 L132,150 Z') + nokta(138,144,2),  # 9 penguen
    p('M66,106 C68,94 92,92 92,104 Z') + r(88,101,12,4,2),  # 10 şapka
])

UKULELECI_DINOZOR = C([
    *_d(10,44,0.8, ek_sonra=[
        e(106,150,18,14,-35) + e(122,138,14,11,-35) + rr(128,100,7,40,2,40) + c(114,144,4),  # 6 ukulele
    ]),
    r(4,186,192,8,3),  # 7 sahne
    cizgi('M30,40 l0,-14 l10,4 M30,40 a4,3 0 1 1 -1,0 M170,40 l0,-14 l10,4 M170,40 a4,3 0 1 1 -1,0'),  # 8 notalar
], adimlar=[[4], [5], [3], [1, 0], [2], [6], [7, 8]])

DIS_FIRCALAYAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + r(130,110,60,10,3) + r(150,120,20,68,2) + r(134,30,52,60,6),  # 0 lavabo, ayna
    *_d(-2,76,0.62),  # 1–6 dinozor
    rr(88,117,30,5,2,-10) + r(116,110,6,8,1),  # 7 diş fırçası
    c(100,108,4) + c(106,102,3) + c(94,100,3),  # 8 köpükler
    r(170,92,14,18,2) + cizgi('M174,92 L172,80 M180,92 L182,78'),  # 9 bardak
])

BANYO_YAPAN_DINOZOR = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    *_d(20,40,0.7),  # 1–6 dinozor
    p('M10,120 L190,120 L180,170 C176,180 168,184 160,184 L40,184 C32,184 24,180 20,170 Z') + r(40,184,10,4,2) + r(150,184,10,4,2),  # 7 küvet
    c(40,114,10) + c(58,108,12) + c(80,112,9) + c(130,112,11) + c(150,114,9) + c(176,110,8),  # 8 köpükler
    cizgi('M196,10 L196,30 L176,30') + p('M164,26 L180,26 L184,40 L160,40 Z') + e(164,104,10,7) + c(172,96,5),  # 9 duş başlığı, ördek
])

CAMASIR_ASAN_DINOZOR = C([
    cizgi('M0,188 L200,188') + cizgi('M110,188 L110,40 M196,188 L196,40 M110,50 L196,50'),  # 0 direkler, ip
    *_d(-2,76,0.62),  # 1–6 dinozor
    p('M120,50 L136,50 L140,80 L116,80 Z') + p('M150,50 L170,50 L168,90 L162,90 L160,64 L158,90 L152,90 Z') + r(178,50,14,20,2),  # 7 çamaşırlar
    r(126,46,4,8) + r(158,46,4,8) + r(184,46,4,8),  # 8 mandallar
    p('M80,166 L108,166 L104,188 L84,188 Z') + cizgi('M80,172 L108,172') + r(70,140,8,16,2),  # 9 sepet, elindeki çorap
])

# ================= Çiçekler =================

HEZAREN = C([
    p('M60,150 L140,150 L130,190 L70,190 Z') + r(54,142,92,10,3),  # 0 saksı
    cizgi('M100,142 L100,30 M100,120 L80,100 M100,110 L122,92'),  # 1 saplar
    e(76,132,16,6,20) + e(124,132,16,6,-20),  # 2 yapraklar
    ''.join(cicek5(100 + dx, y, 0.45) for dx, y in [(0,30),(-10,46),(10,46),(-12,64),(12,64),(-12,82),(12,82),(0,98)]),  # 3 başak çiçekler
    cicek5(80,100,0.4) + cicek5(122,92,0.4),  # 4 yan çiçekler
    e(160,60,8,6) + cizgi('M156,56 l0,8 M162,56 l0,8') + e(158,52,5,3),  # 5 arı
], adimlar=[[0], [1], [2], [3], [4, 5]])

LISYANTUS = C([
    r(0,184,200,12,2),  # 0 masa
    p('M80,184 C64,160 70,130 84,120 L116,120 C130,130 136,160 120,184 Z'),  # 1 vazo
    cizgi('M100,120 L70,60 M100,120 L100,40 M100,120 L136,64'),  # 2 saplar
    e(84,100,14,5,50) + e(118,96,14,5,-50),  # 3 yapraklar
    c(70,56,18) + c(100,36,18) + c(136,60,18),  # 4 gül gibi çiçekler
    ''.join(cizgi(f'M{x - 10},{y} a10,10 0 1,0 20,0 a6,6 0 1,0 -12,0') for x, y in [(70,56),(100,36),(136,60)]),  # 5 taç yaprak kıvrımları
    e(52,82,5,9,-30) + e(152,86,5,9,30),  # 6 tomurcuklar
])

JAKARANDA = C([
    r(0,184,200,12,2),  # 0 zemin
    p('M92,184 L96,120 L80,100 L86,96 L100,112 L114,96 L120,100 L104,120 L108,184 Z'),  # 1 gövde, dallar
    p('M30,90 C20,60 50,30 80,36 C90,20 110,20 120,36 C150,30 180,60 170,90 C160,110 40,110 30,90 Z'),  # 2 taç
    ayna(''.join(cicek5(x, y, 0.35) for x, y in [(50,70),(70,50),(80,82),(60,92)])) + cicek5(100,40,0.35) + cicek5(100,72,0.35),  # 3 mor çiçek kümeleri
    ayna(''.join(e(x, 180, 4, 2) for x in (30, 56, 74))),  # 4 dökülen yapraklar
])

SUS_SOGANI = C([
    r(0,184,200,12,2),  # 0 zemin
    ayna(cizgi('M70,184 C70,140 66,100 60,82')) + cizgi('M100,184 L100,66'),  # 1 saplar
    ayna(p('M90,184 C70,170 50,170 36,176 C56,160 76,160 94,172 Z')),  # 2 yapraklar
    ayna(c(60,60,22)) + c(100,40,26),  # 3 top çiçekler
    ayna(''.join(cizgi(f'M{x - 3},{y} l6,0 M{x},{y - 3} l0,6') for x, y in [(52,52),(66,50),(58,66),(70,64),(48,64)]))
    + ''.join(cizgi(f'M{x - 3},{y} l6,0 M{x},{y - 3} l0,6') for x, y in [(90,30),(100,24),(110,30),(92,46),(108,46),(100,54)]),  # 4 yıldız çiçekçikler
])

PAMPAS_OTU = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M100,184 C80,150 60,130 30,120 M100,184 C90,150 86,120 80,110 M100,184 C110,150 120,130 160,118 M100,184 C104,150 106,130 104,116'),  # 1 ot yaprakları
    cizgi('M80,98 C86,140 96,170 100,184 M100,94 L100,184 M126,102 C114,140 104,170 100,184'),  # 2 saplar
    e(70,60,14,40,-20) + e(100,50,14,44) + e(132,64,14,40,22),  # 3 püsküller
    cizgi('M64,40 q6,6 0,12 q6,6 0,12 M96,26 q6,6 0,12 q6,6 0,12 M136,44 q6,6 0,12 q6,6 0,12'),  # 4 püskül dokusu
    _kelebek(172,36),  # 5 kelebek
])

ASTER = C([
    r(0,184,200,12,2),  # 0 zemin
    cizgi('M60,184 L60,90 M100,184 L100,60 M140,184 L140,100'),  # 1 saplar
    e(80,150,14,5,-30) + e(120,140,14,5,30) + e(48,130,12,4,30),  # 2 yapraklar
    cicek5(60,80,1.1,14) + cicek5(100,50,1.3,14) + cicek5(140,90,1.1,14),  # 3 çok yapraklı çiçekler
    c(60,80,7) + c(100,50,8) + c(140,90,7),  # 4 göbekler
    _kelebek(172,36),  # 5 kelebek
])

CICEKLI_PENGUEN = C([
    p('M0,176 C60,170 140,180 200,172 L200,196 L0,196 Z'),  # 0 buz
    e(100,118,38,56),  # 1 gövde
    e(100,128,24,42),  # 2 karın
    e(60,120,9,24,20) + e(140,120,9,24,-20),  # 3 yüzgeçler
    e(86,174,12,5) + e(114,174,12,5),  # 4 ayaklar
    p('M92,82 L100,94 L108,82 Z') + nokta(90,74,3.5) + nokta(110,74,3.5),  # 5 gaga, gözler
    ''.join(cicek5(x, y, 0.4) for x, y in [(76,64),(90,56),(110,56),(124,64)]),  # 6 çiçek taç
    cicek5(100,130,0.6) + cizgi('M146,112 L152,96') + cicek5(152,90,0.5),  # 7 karındaki ve elindeki çiçek
])

CICEKLI_SINCAP = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    p('M120,170 C170,170 190,120 170,80 C160,60 136,60 140,80 C150,100 150,130 120,150 Z'),  # 1 kabarık kuyruk
    e(96,146,30,32),  # 2 gövde
    e(80,178,14,6) + e(112,178,14,6),  # 3 ayaklar
    c(84,96,22),  # 4 baş
    p('M70,82 L68,64 L80,76 Z') + p('M92,76 L98,60 L102,78 Z') + nokta(76,94,3) + nokta(94,94,3) + nokta(86,104,2.5),  # 5 kulaklar, yüz
    cizgi('M100,150 L110,122') + cicek5(112,112,0.6),  # 6 elindeki çiçek
    cicek5(160,100,0.4) + cicek5(150,140,0.4),  # 7 kuyruktaki çiçekler
], adimlar=[[4], [5], [2], [3], [1], [6, 7, 0]])

CICEKLI_ROKET = C([
    r(0,184,200,12,2),  # 0 rampa
    ayna(p('M70,140 L44,180 L74,170 Z')),  # 1 kanatçıklar
    p('M100,20 C130,40 136,90 130,170 L70,170 C64,90 70,40 100,20 Z'),  # 2 gövde
    c(100,80,16) + c(100,80,10),  # 3 pencere
    cicek5(100,122,0.5) + ayna(cicek5(84,148,0.35)),  # 4 gövdedeki çiçekler
    p('M84,170 L116,170 L110,184 L90,184 Z'),  # 5 motor
    cicek5(100,14,0.45),  # 6 tepedeki çiçek
    ayna(cizgi('M30,40 l6,0 M33,37 l0,6 M44,90 l6,0 M47,87 l0,6')),  # 7 yıldızlar
])

CICEKLI_SANDALYE = C([
    r(0,184,200,12,2),  # 0 zemin
    ayna(r(56,100,8,84,2)),  # 1 arka ayaklar
    r(46,120,108,16,3),  # 2 oturak
    ayna(r(52,136,10,48,2)),  # 3 ön ayaklar
    r(56,30,88,70,10),  # 4 arkalık
    cicek5(100,64,1.0) + ayna(cicek5(72,44,0.4)),  # 5 arkalıktaki çiçekler
    ayna(cicek5(70,128,0.3)) + cicek5(100,128,0.3),  # 6 oturaktaki çiçekler
])


YENI = {
    'kara-panter': KARA_PANTER, 'komodo-ejderi': KOMODO_EJDERI, 'babun': BABUN, 'misk-okuzu': MISK_OKUZU,
    'ay-baligi': AY_BALIGI, 'fener-baligi': FENER_BALIGI, 'ucan-balik': UCAN_BALIK, 'akrep': AKREP,
    'sumru': SUMRU, 'lori': LORI,
    'kardan-maymun': KARDAN_MAYMUN, 'kardan-ordek': KARDAN_ORDEK, 'kardan-kanguru': KARDAN_KANGURU,
    'patenci-ayi': PATENCI_AYI, 'karli-cesme': KARLI_CESME, 'karli-kamyonet': KARLI_KAMYONET,
    'kizakli-kurbaga': KIZAKLI_KURBAGA, 'kartopu-yapan-penguen': KARTOPU_YAPAN_PENGUEN,
    'karli-tren-istasyonu': KARLI_TREN_ISTASYONU, 'atli-kizak': ATLI_KIZAK,
    'tunel-acma-makinesi': TUNEL_ACMA_MAKINESI, 'balya-makinesi': BALYA_MAKINESI, 'tanker-gemisi': TANKER_GEMISI,
    'kablolu-tramvay': KABLOLU_TRAMVAY, 'drezin': DREZIN, 'hidrofoil': HIDROFOIL, 'kayakli-ucak': KAYAKLI_UCAK,
    'girokopter': GIROKOPTER, 'ucak-cekici': UCAK_CEKICI, 'sisme-bot': SISME_BOT,
    'alabas': ALABAS, 'hindiba': HINDIBA, 'zerdecal': ZERDECAL, 'bektasi-uzumu': BEKTASI_UZUMU, 'alic': ALIC,
    'igde': IGDE, 'keciboynuzu': KECIBOYNUZU, 'altin-cilek': ALTIN_CILEK, 'kivano': KIVANO, 'pomelo': POMELO,
    'kriketci-dinozor': KRIKETCI_DINOZOR, 'ragbici-dinozor': RAGBICI_DINOZOR,
    'uzun-atlayan-dinozor': UZUN_ATLAYAN_DINOZOR, 'sirikla-atlayan-dinozor': SIRIKLA_ATLAYAN_DINOZOR,
    'origamici-dinozor': ORIGAMICI_DINOZOR, 'hayvan-bakicisi-dinozor': HAYVAN_BAKICISI_DINOZOR,
    'ukuleleci-dinozor': UKULELECI_DINOZOR, 'dis-fircalayan-dinozor': DIS_FIRCALAYAN_DINOZOR,
    'banyo-yapan-dinozor': BANYO_YAPAN_DINOZOR, 'camasir-asan-dinozor': CAMASIR_ASAN_DINOZOR,
    'hezaren': HEZAREN, 'lisyantus': LISYANTUS, 'jakaranda': JAKARANDA, 'sus-sogani': SUS_SOGANI,
    'pampas-otu': PAMPAS_OTU, 'aster': ASTER, 'cicekli-penguen': CICEKLI_PENGUEN, 'cicekli-sincap': CICEKLI_SINCAP,
    'cicekli-roket': CICEKLI_ROKET, 'cicekli-sandalye': CICEKLI_SANDALYE,
}
assert len(YENI) == 60
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
