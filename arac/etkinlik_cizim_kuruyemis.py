"""Tıklama getiren aramalar için genişletme (25 Aralık 2026): kuruyemişler, ceviz çeşitleri ve
tıklanan meyve ve hayvanların yeni çizimleri (200×200 kutu). Bütün çizimler özgündür.

Kurallar etkinlik_cizim.py ile aynı: parçalar beyaz dolgulu, sonra gelen öncekinin üstüne çizilir.
"""
from etkinlik_cizim import C, c, e, r, p, cizgi, nokta, CIZIMLER
from etkinlik_cizim2 import ayna
from etkinlik_cizim4 import g


def _ceviz_ici(x, y, s=1.0):
    """Yarım cevizin içi: iki loblu kıvrımlı ceviz içi (merkez x, y)."""
    return g(x, y, p('M0,-30 C-14,-34 -30,-24 -28,-8 C-36,4 -30,24 -16,28 C-8,36 0,30 0,24 '
                      'C0,30 8,36 16,28 C30,24 36,4 28,-8 C30,-24 14,-34 0,-30 Z')
             + cizgi('M0,-28 L0,24 M-20,-10 q8,4 14,-2 M-22,10 q8,-4 14,4 M20,-10 q-8,4 -14,-2 M22,10 q-8,-4 -14,4'), s)


def _yaprak(x, y, uz, aci):
    return g(x, y, p(f'M0,0 C{uz * 0.3},-{uz * 0.28} {uz * 0.7},-{uz * 0.28} {uz},0 '
                     f'C{uz * 0.7},{uz * 0.28} {uz * 0.3},{uz * 0.28} 0,0 Z') + cizgi(f'M0,0 L{uz * 0.9},0'), 1, aci)


# ================= Ceviz çeşitleri =================

KIRIK_CEVIZ = C([
    cizgi('M0,184 L200,184'),  # 0 masa
    e(62, 120, 50, 58, -12) + e(62, 120, 40, 48, -12),  # 1 sol yarım kabuk
    e(146, 126, 44, 52, 10) + e(146, 126, 35, 43, 10),  # 2 sağ yarım kabuk
    _ceviz_ici(62, 120, 1.15),  # 3 sol ceviz içi
    _ceviz_ici(146, 126, 1.0),  # 4 sağ ceviz içi
    e(104, 36, 26, 22) + cizgi('M78,36 L130,36 M88,28 q8,4 14,-2 M106,28 q8,4 14,-2 M90,44 q8,-4 12,2'),  # 5 bütün ceviz
    p('M150,184 l8,-12 l6,8 l6,-10 l4,14 Z') + p('M20,184 l6,-8 l6,8 Z'),  # 6 kabuk kırıntıları
], adimlar=[[1], [3], [2], [4], [5], [6, 0]])

_CEVIZ_K = (lambda: e(0, 0, 20, 17) + cizgi('M-20,0 L20,0 M-12,-6 q6,3 10,-2 M2,-6 q6,3 10,-2 M-10,7 q6,-3 10,2'))()
CEVIZ_SEPETI = C([
    cizgi('M0,188 L200,188'),  # 0 zemin
    cizgi('M40,110 C40,-4 160,-4 160,110'),  # 1 sap
    g(62, 96, _CEVIZ_K, 1.0, -10) + g(138, 96, _CEVIZ_K, 1.0, 12) + g(100, 92, _CEVIZ_K, 1.05)
    + g(80, 72, _CEVIZ_K, 0.95, 8) + g(120, 72, _CEVIZ_K, 0.95, -6) + g(100, 54, _CEVIZ_K, 0.9),  # 2 cevizler
    p('M26,110 L174,110 L156,180 L44,180 Z'),  # 3 sepet
    cizgi('M34,130 L166,130 M40,152 L160,152 M70,110 L74,180 M100,110 L100,180 M130,110 L126,180'),  # 4 örgü
    g(30, 176, _CEVIZ_K, 0.7, 20) + g(176, 178, _CEVIZ_K, 0.7, -15),  # 5 yere düşen cevizler
], adimlar=[[3], [4], [2], [1], [5, 0]])

# ================= Kuruyemişler =================

_PEKAN = p('M0,-40 C16,-40 20,-20 20,0 C20,22 14,40 0,40 C-14,40 -20,22 -20,0 C-20,-20 -16,-40 0,-40 Z')
PEKAN_CEVIZI = C([
    cizgi('M0,184 L200,184'),  # 0 masa
    g(54, 104, _PEKAN, 1.4, -18) + g(118, 92, _PEKAN, 1.3, 14),  # 1 iki pekan
    g(54, 104, cizgi('M-10,-30 C-14,-10 -14,10 -10,30 M10,-30 C14,-10 14,10 10,30 M0,-38 L0,38'), 1.4, -18)
    + g(118, 92, cizgi('M-10,-30 C-14,-10 -14,10 -10,30 M10,-30 C14,-10 14,10 10,30 M0,-38 L0,38'), 1.3, 14),  # 2 çizgiler
    e(158, 158, 30, 18, -8),  # 3 yarım pekan içi
    cizgi('M130,160 C140,150 150,166 160,154 C168,146 176,160 186,152 M136,166 q20,6 44,-6'),  # 4 kıvrımlar
], adimlar=[[1], [2], [3], [4, 0]])

MAKADAMYA = C([
    cizgi('M0,184 L200,184'),  # 0 masa
    p('M40,60 C40,22 100,14 110,52 C116,84 92,110 66,104 C46,98 40,82 40,60 Z')
    + p('M110,52 C130,30 170,40 168,74 C166,104 132,112 118,96 Z'),  # 1 açılmış yeşil kabuk
    c(96, 74, 26),  # 2 kabuktaki makadamya
    c(60, 150, 30) + cizgi('M40,138 q20,-10 40,0'),  # 3 sert kabuklu makadamya
    c(138, 150, 30) + p('M118,136 C126,120 152,120 160,138 Z'),  # 4 kırık kabuk
    c(138, 156, 20),  # 5 içi
    nokta(88, 66, 3) + nokta(52, 160, 3) + cizgi('M140,52 l8,-10 M150,62 l12,-4'),  # 6 benekler, kabuk çizgisi
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

_BREZILYA = p('M0,-40 C14,-34 30,-4 26,24 C24,36 -24,36 -26,24 C-30,-4 -14,-34 0,-40 Z')
BREZILYA_CEVIZI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    c(150, 62, 38) + c(150, 62, 30),  # 1 kapsül (ağacın meyvesi)
    g(56, 100, _BREZILYA, 1.2, -14) + g(110, 132, _BREZILYA, 1.15, 18) + g(52, 160, _BREZILYA, 0.9, 70),  # 2 cevizler
    g(56, 100, cizgi('M0,-36 L-4,30 M-14,-16 L-18,26 M14,-16 L16,26'), 1.2, -14)
    + g(110, 132, cizgi('M0,-36 L-4,30 M-14,-16 L-18,26 M14,-16 L16,26'), 1.15, 18),  # 3 sırtlar
    e(160, 164, 24, 12, -10) + cizgi('M140,166 q20,-10 40,-4'),  # 4 kabuksuz iç
    cizgi('M150,62 L150,32 M150,62 L178,52 M150,62 L168,86 M150,62 L132,86 M150,62 L122,52') + c(150, 62, 6),  # 5 kapsüldeki tohum bölmeleri
], adimlar=[[1], [5], [2], [3], [4, 0]])

CAM_FISTIGI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M70,30 C110,30 120,90 104,130 C96,150 52,150 44,130 C28,90 36,30 70,30 Z'),  # 1 kozalak
    cizgi('M48,54 Q74,70 98,54 M40,80 Q74,98 110,80 M40,106 Q74,124 108,106 M70,30 L74,146 M52,40 L60,140 M90,40 L94,140'),  # 2 pullar
    cizgi('M70,30 C70,20 74,14 80,10'),  # 3 sap
    ''.join(g(x, y, e(0, 0, 10, 5), 1, a) for x, y, a in
            [(136, 120, 20), (160, 130, -30), (182, 116, 60), (140, 150, -10), (166, 160, 15), (186, 146, -50),
             (152, 100, 80), (128, 176, 30), (160, 180, -20), (186, 176, 40)]),  # 4 çam fıstıkları
], adimlar=[[1], [2], [3], [4, 0]])

_PALAMUT = (lambda: e(0, 10, 16, 22) + p('M-20,-6 C-20,-26 20,-26 20,-6 C10,-2 -10,-2 -20,-6 Z')
            + cizgi('M0,-22 L2,-32 M-12,-12 l8,0 M4,-14 l8,0'))()
MESE_PALAMUDU = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    p('M30,40 C40,30 52,40 56,30 C64,40 76,32 80,44 C92,46 90,60 100,62 C92,72 100,84 90,88 '
      'C80,96 70,86 62,96 C56,84 42,90 40,78 C30,74 36,62 28,58 C34,52 26,46 30,40 Z'),  # 1 meşe yaprağı
    cizgi('M30,40 L96,86 M50,44 L52,62 M66,40 L66,68 M84,56 L74,74 M38,64 L56,66 M58,92 L64,72'),  # 2 damarlar
    g(126, 80, _PALAMUT, 1.4, 10) + g(160, 108, _PALAMUT, 1.25, -12),  # 3 dalda palamutlar
    cizgi('M100,40 C120,46 140,52 160,74 M126,52 L128,48'),  # 4 dal
    g(54, 150, _PALAMUT, 1.3, -30) + g(110, 160, _PALAMUT, 1.1, 40),  # 5 yere düşenler
], adimlar=[[1], [2], [4], [3], [5, 0]])

_AY = p('M0,-14 C7,-10 8,4 4,14 L-4,14 C-8,4 -7,-10 0,-14 Z') + cizgi('M0,-12 L0,12')
AY_CEKIRDEGI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M24,120 C24,180 176,180 176,120 Z') + r(78, 172, 44, 10, 3),  # 1 kase
    p('M24,120 C40,90 160,90 176,120 Z'),  # 2 çekirdek yığını
    ''.join(g(x, y, _AY, 1.4, a) for x, y, a in
            [(60, 108, -20), (84, 100, 10), (108, 98, -10), (132, 102, 25), (152, 112, -30), (96, 114, 80),
             (72, 116, 50)]),  # 3 çekirdekler
    ''.join(g(x, y, _AY, 1.5, a) for x, y, a in [(30, 60, 30), (60, 40, -20), (150, 44, 15), (178, 70, -40), (100, 30, 90)]),  # 4 dökülen çekirdekler
], adimlar=[[1], [2], [3], [4, 0]])

_KABAK_C = e(0, 0, 9, 15) + e(0, 1, 6, 11)
KABAK_CEKIRDEGI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M20,120 C20,60 110,50 120,110 C122,140 100,170 70,170 C40,170 20,150 20,120 Z'),  # 1 kabak dilimi
    p('M40,120 C40,90 90,82 100,114 C102,134 90,150 70,150 C52,150 40,140 40,120 Z'),  # 2 dilimin içi
    ''.join(g(x, y, _KABAK_C, 1.0, a) for x, y, a in [(60, 116, -20), (80, 112, 10), (70, 136, 30), (88, 134, -10)]),  # 3 içindeki çekirdekler
    ''.join(g(x, y, _KABAK_C, 1.4, a) for x, y, a in
            [(140, 120, 20), (166, 138, -30), (146, 160, 60), (176, 166, 10), (160, 94, -20)]),  # 4 çekirdekler
    p('M66,60 C66,46 74,38 82,34 L86,40 C80,46 78,52 78,60 Z'),  # 5 sap
], adimlar=[[1], [2], [5], [3], [4, 0]])

_LEB = c(0, 0, 9) + cizgi('M-3,-8 Q4,-4 2,4')
LEBLEBI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M30,112 C30,176 170,176 170,112 Z') + e(100, 112, 70, 10),  # 1 kase
    ''.join(g(x, y, _LEB, 1.2, a) for x, y, a in
            [(56, 104, 0), (78, 100, 40), (100, 98, -30), (122, 100, 70), (144, 104, 10), (66, 90, 20), (90, 86, -60),
             (112, 86, 30), (134, 90, 100), (100, 74, 0)]),  # 2 leblebiler
    ''.join(g(x, y, _LEB, 1.3, a) for x, y, a in [(24, 176, 30), (180, 172, -20), (160, 182, 60)]),  # 3 dökülenler
    cizgi('M44,140 q10,-6 20,0 q10,6 20,0 M116,140 q10,-6 20,0 q10,6 20,0'),  # 4 kase deseni
    p('M150,30 C150,60 186,60 186,30 Z') + e(168, 30, 18, 6),  # 5 küçük çanak
    g(162, 26, _LEB, 0.8) + g(176, 28, _LEB, 0.8),  # 6 çanaktakiler
], adimlar=[[1], [2], [4], [3], [5, 6, 0]])

_KAYISI_K = p('M0,-18 C16,-18 22,-6 20,6 C18,18 6,20 0,14 C-6,20 -18,18 -20,6 C-22,-6 -16,-18 0,-18 Z') \
    + cizgi('M0,-16 L0,10 M-12,-4 q4,6 0,12 M12,-4 q-4,6 0,12')
KURU_KAYISI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    e(100, 140, 86, 30),  # 1 tabak
    e(100, 136, 70, 22),  # 2 tabak içi
    ''.join(g(x, y, _KAYISI_K, 1.3, a) for x, y, a in [(60, 130, -10), (100, 124, 8), (140, 132, -6), (82, 146, 20), (120, 148, -18)]),  # 3 kuru kayısılar
    cizgi('M40,40 C70,20 130,20 160,40'),  # 4 ip
    ''.join(g(x, y, _KAYISI_K, 1.0, a) for x, y, a in [(56, 52, 10), (100, 46, 0), (144, 52, -10)]),  # 5 ipe dizili kayısılar
], adimlar=[[1, 2], [3], [4], [5, 0]])

_INCIR_K = e(0, 0, 20, 17) + c(0, 0, 4) + cizgi('M0,-17 L0,-8 M-14,-8 l6,4 M14,-8 l-6,4 M-12,10 l6,-4 M12,10 l-6,-4')
KURU_INCIR = C([
    cizgi('M10,30 C20,120 180,120 190,30'),  # 0 ip
    ''.join(g(x, y, _INCIR_K, 1.2, a) for x, y, a in [(30, 66, 30), (58, 90, 18), (88, 102, 6), (118, 102, -6),
                                                       (146, 92, -18), (172, 68, -30)]),  # 1 ipe dizili incirler
    cizgi('M10,30 l-6,-10 M190,30 l6,-10'),  # 2 ip uçları
    e(100, 166, 70, 20),  # 3 tabak
    g(74, 156, _INCIR_K, 1.1, 10) + g(124, 158, _INCIR_K, 1.1, -14) + g(100, 148, _INCIR_K, 1.0, 0),  # 4 tabaktaki incirler
], adimlar=[[0, 2], [1], [3], [4]])

_UZUM_K = e(0, 0, 8, 6) + cizgi('M-4,-2 q4,3 8,0')
KURU_UZUM = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M50,30 L130,30 L136,150 L44,150 Z'),  # 1 kutu
    p('M50,30 L60,14 L120,14 L130,30 Z'),  # 2 kutu kapağı
    e(90, 84, 30, 30),  # 3 etiket
    ''.join(g(x, y, _UZUM_K, 1.1, a) for x, y, a in [(80, 76, 10), (98, 74, -20), (88, 94, 30), (106, 92, 0)]),  # 4 etiketteki üzümler
    ''.join(g(x, y, _UZUM_K, 1.4, a) for x, y, a in
            [(150, 160, 20), (172, 170, -10), (130, 172, 40), (160, 180, 0), (186, 178, 60), (60, 172, -30),
             (30, 178, 10), (154, 140, -40)]),  # 5 dökülen kuru üzümler
], adimlar=[[1], [2], [3], [4], [5, 0]])

KURUYEMIS_TABAGI = C([
    cizgi('M0,190 L200,190'),  # 0 masa
    c(100, 108, 84) + c(100, 108, 30),  # 1 bölmeli tabak
    cizgi('M100,24 L100,78 M100,138 L100,192 M16,108 L70,108 M130,108 L184,108'),  # 2 bölmeler
    g(56, 62, _CEVIZ_K, 0.9, -10) + g(76, 46, _CEVIZ_K, 0.7, 20),  # 3 cevizler
    ''.join(g(x, y, _LEB, 1.0, a) for x, y, a in [(130, 56, 0), (148, 70, 40), (128, 76, -30), (154, 50, 70)]),  # 4 leblebiler
    ''.join(g(x, y, _AY, 1.1, a) for x, y, a in [(48, 140, 30), (64, 156, -20), (78, 136, 60), (60, 124, -50)]),  # 5 ay çekirdekleri
    ''.join(g(x, y, _KAYISI_K, 0.8, a) for x, y, a in [(128, 140, 10), (152, 132, -20), (144, 158, 0)]),  # 6 kuru kayısılar
    e(100, 108, 14, 10) + cizgi('M100,98 L100,118'),  # 7 ortada badem
], adimlar=[[1], [2], [3], [4], [5], [6, 7, 0]])

# ================= Tıklanan meyveler =================

ELMA_DILIMLERI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M24,90 C24,40 70,30 80,50 C90,30 136,40 136,90 Z') + p('M24,90 C24,150 60,170 80,160 C100,170 136,150 136,90 Z'),  # 1 yarım elma
    p('M40,96 C40,70 66,62 80,74 C94,62 120,70 120,96 C120,130 96,146 80,140 C64,146 40,130 40,96 Z'),  # 2 elmanın içi
    p('M74,100 C74,90 86,90 86,100 C86,112 74,112 74,100 Z') + e(72, 112, 3, 6, -20) + e(88, 112, 3, 6, 20),  # 3 çekirdek evi
    cizgi('M80,50 C80,36 84,26 90,20') + p('M88,28 C96,14 116,14 122,22 C112,32 96,34 88,28 Z'),  # 4 sap ve yaprak
    p('M140,130 C150,100 186,100 196,130 Z') + p('M140,160 C150,134 186,134 196,160 Z')
    + p('M146,186 C156,162 184,162 194,186 Z'),  # 5 dilimler
    cizgi('M150,128 q18,-10 36,0 M150,158 q18,-10 36,0 M156,184 q14,-10 30,0'),  # 6 dilim kabukları
], adimlar=[[1], [2], [3], [4], [5], [6, 0]])

_AYVA_M = p('M0,-34 C10,-34 14,-26 18,-20 C34,-14 38,10 30,26 C22,40 -22,40 -30,26 C-38,10 -34,-14 -18,-20 '
            'C-14,-26 -10,-34 0,-34 Z') + cizgi('M-14,-10 q-8,14 -4,30 M4,-30 l0,-6')
AYVA_DALI = C([
    cizgi('M0,40 C40,50 80,40 120,56 C150,68 176,66 200,60'),  # 0 dal
    _yaprak(30, 44, 56, 60) + _yaprak(108, 50, 60, -40) + _yaprak(170, 64, 50, 50),  # 1 yapraklar
    g(70, 108, _AYVA_M, 1.5, -6) + g(146, 124, _AYVA_M, 1.3, 10),  # 2 ayvalar
    cizgi('M70,58 L70,56 M68,56 C68,62 70,66 70,58 M146,82 L144,64'),  # 3 saplar
    cizgi('M50,90 l-4,-2 M90,96 l4,-2 M80,128 l4,2 M130,110 l-4,-2 M160,140 l4,2'),  # 4 ayva tüyleri
    p('M86,186 C90,176 104,176 108,186 Z') + p('M150,186 l4,-8 l4,8 Z') + cizgi('M0,186 L200,186'),  # 5 zemin, taşlar
], adimlar=[[0], [1], [2], [3, 4], [5]])

_ZEYTIN = e(0, 0, 10, 14) + c(0, -8, 2.5)
ZEYTIN_KASESI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M30,116 C30,176 170,176 170,116 Z') + e(100, 116, 70, 10),  # 1 kase
    ''.join(g(x, y, _ZEYTIN, 1.2, a) for x, y, a in
            [(52, 104, -30), (76, 100, 20), (100, 98, -10), (124, 100, 30), (148, 104, -20), (64, 86, 40),
             (88, 82, -20), (112, 82, 10), (136, 86, -40), (100, 66, 0)]),  # 2 zeytinler
    cizgi('M44,144 q14,-10 28,0 q14,10 28,0 q14,-10 28,0 q14,10 28,0'),  # 3 kase deseni
    cizgi('M150,40 C160,30 176,22 196,20') + _yaprak(150, 40, 30, -70) + _yaprak(162, 32, 30, 10) + _yaprak(176, 26, 30, -60),  # 4 zeytin dalı
    g(40, 176, _ZEYTIN, 1.2, 70) + g(172, 178, _ZEYTIN, 1.2, -60),  # 5 masadaki zeytinler
], adimlar=[[1], [2], [3], [4], [5, 0]])

_DUT_K = (lambda: e(0, 0, 9, 14) + ''.join(c(x, y, 3.2) for x, y in
                                           [(-4, -8), (4, -8), (-5, 0), (5, 0), (-4, 8), (4, 8), (0, -12), (0, 12)]))()
DUT_KASESI = C([
    cizgi('M0,186 L200,186'),  # 0 masa
    p('M30,116 C30,176 170,176 170,116 Z') + e(100, 116, 70, 10),  # 1 kase
    ''.join(g(x, y, _DUT_K, 1.2, a) for x, y, a in
            [(56, 102, -30), (80, 98, 20), (104, 96, -10), (128, 100, 30), (150, 106, -20), (70, 82, 50),
             (96, 78, -20), (120, 80, 10)]),  # 2 dutlar
    cizgi('M48,140 L152,140 M58,156 L142,156'),  # 3 kase çizgileri
    _yaprak(108, 60, 44, -60) + cizgi('M104,64 L100,72'),  # 4 yaprak
    g(38, 174, _DUT_K, 1.2, 70) + g(170, 176, _DUT_K, 1.2, -50),  # 5 masadaki dutlar
], adimlar=[[1], [2], [3], [4], [5, 0]])

_YC = p('M0,-10 C8,-10 10,0 6,8 C4,12 -4,12 -6,8 C-10,0 -8,-10 0,-10 Z') + nokta(-2, -2, 1.2) + nokta(3, 2, 1.2) \
    + nokta(-1, 6, 1.2) + cizgi('M-6,-10 l6,4 l6,-4')
YABAN_CILEGI = C([
    cizgi('M0,186 L200,186'),  # 0 zemin
    cizgi('M100,186 C96,150 70,120 60,90 M100,186 C104,150 130,120 140,80 M100,186 C100,150 100,110 100,70 '
          'M100,150 C120,150 140,140 150,130 M100,160 C80,156 60,146 46,136'),  # 1 saplar
    ''.join(g(x, y, _yaprak(0, 0, 30, 0), 1, a) for x, y, a in
            [(60, 90, -120), (60, 90, -60), (60, 90, -180), (140, 80, -60), (140, 80, 0), (140, 80, -120)]),  # 2 üçlü yapraklar
    c(100, 62, 8) + ''.join(e(100 + 14 * dx, 62 + 14 * dy, 8, 6, a) for dx, dy, a in
                             [(0, -1, 90), (0.95, -0.3, 18), (0.6, 0.8, -54), (-0.6, 0.8, 54), (-0.95, -0.3, -18)]),  # 3 çiçek
    g(150, 140, _YC, 1.5) + g(46, 146, _YC, 1.5) + g(126, 160, _YC, 1.3),  # 4 yaban çilekleri
    c(100, 62, 6),  # 5 çiçek ortası
], adimlar=[[1], [2], [3, 5], [4, 0]])

# ================= Tıklanan hayvanlar =================

ZURAFA_YAVRUSU = C([
    cizgi('M0,188 L200,188') + cizgi('M150,188 l4,-10 l4,10 M20,188 l4,-8 l4,8'),  # 0 zemin, otlar
    r(66, 128, 10, 58, 4) + r(84, 130, 10, 56, 4) + r(118, 130, 10, 56, 4) + r(136, 128, 10, 58, 4),  # 1 bacaklar
    cizgi('M150,112 C160,118 162,130 158,142') + p('M154,140 l8,8 l-10,0 Z'),  # 2 kuyruk
    e(106, 116, 46, 24),  # 3 gövde
    p('M70,112 C64,90 60,72 60,54 L80,54 C80,70 84,88 92,104 Z'),  # 4 boyun
    e(62, 46, 26, 18, -10) + e(42, 52, 12, 10),  # 5 baş ve burun
    r(56, 18, 5, 14, 2) + r(70, 18, 5, 14, 2) + c(58.5, 18, 5) + c(72.5, 18, 5)
    + e(86, 36, 10, 5, 20) + e(36, 34, 10, 5, -30),  # 6 boynuzcuklar, kulaklar
    nokta(64, 42, 5) + c(66, 40, 1.5, '#fff') + nokta(38, 50, 2) + cizgi('M40,58 q6,4 10,0'),  # 7 kocaman göz, burun, ağız
    c(96, 110, 7) + c(118, 104, 6) + c(126, 124, 7) + c(80, 122, 6) + c(104, 128, 5) + c(70, 80, 5) + c(76, 98, 5),  # 8 benekler
], adimlar=[[3], [4], [5], [6, 7], [1, 2], [8, 0]])

CEYLAN_YAVRUSU = C([
    cizgi('M0,176 C40,170 160,170 200,176') + cizgi('M30,174 l4,-12 l4,12 M160,172 l4,-14 l4,14 M180,174 l3,-8 l3,8'),  # 0 çimen
    e(110, 146, 56, 26),  # 1 yatan gövde
    p('M70,160 C60,170 40,172 30,166 C40,160 56,156 66,152 Z') + p('M146,162 C156,172 172,174 182,168 C172,162 158,158 150,154 Z'),  # 2 katlanmış bacaklar
    p('M162,136 C172,130 176,138 170,144 Z'),  # 3 kısa kuyruk
    p('M72,138 C64,118 62,100 66,86 L86,90 C84,104 86,118 94,130 Z'),  # 4 boyun
    e(70, 74, 24, 18, 15) + e(50, 86, 10, 8),  # 5 baş, burun
    e(80, 50, 6, 16, 25) + e(64, 52, 6, 16, -10),  # 6 kulaklar
    nokta(72, 72, 4.5) + c(73.5, 70.5, 1.3, '#fff') + nokta(46, 86, 2) + cizgi('M80,60 l2,-6 M70,60 l-2,-6'),  # 7 göz, burun, boynuz tomurcukları
    c(106, 136, 4) + c(124, 132, 4) + c(118, 148, 4) + c(138, 142, 4) + c(96, 150, 3.5),  # 8 beyaz benekler
], adimlar=[[1], [2, 3], [4], [5, 6], [7], [8, 0]])

KANGURU_YAVRUSU = C([
    cizgi('M0,190 L200,190'),  # 0 zemin
    p('M120,170 C150,176 180,180 198,186 L196,190 C170,188 140,186 118,184 Z'),  # 1 kuyruk
    e(70, 182, 30, 8) + e(118, 182, 22, 8),  # 2 ayaklar
    p('M40,120 C30,70 60,40 96,44 C130,48 150,90 140,140 C134,176 52,184 40,120 Z'),  # 3 anne gövde
    p('M58,120 C60,150 124,152 128,120 C120,130 66,130 58,120 Z'),  # 4 kese
    e(94, 112, 20, 18) + e(80, 96, 5, 12, -20) + e(106, 94, 5, 12, 20),  # 5 keseden bakan yavru
    nokta(88, 110, 3.5) + nokta(100, 110, 3.5) + nokta(94, 118, 2.5) + cizgi('M90,122 q4,3 8,0'),  # 6 yavrunun yüzü
    e(96, 22, 7, 16, -12) + e(114, 20, 7, 16, 12) + e(114, 44, 28, 17, -8),  # 7 anne baş, kulaklar
    nokta(116, 40, 3.5) + nokta(141, 42, 2.5) + cizgi('M128,52 q6,2 10,-2')
    + e(66, 98, 6, 14, -25) + e(124, 98, 6, 14, 25),  # 8 anne göz, burun, kollar
], adimlar=[[3], [4], [5, 6], [7], [8], [1, 2, 0]])

YENI = {
    'kirik-ceviz': KIRIK_CEVIZ, 'ceviz-sepeti': CEVIZ_SEPETI,
    'pekan-cevizi': PEKAN_CEVIZI, 'makadamya': MAKADAMYA, 'brezilya-cevizi': BREZILYA_CEVIZI,
    'cam-fistigi': CAM_FISTIGI, 'mese-palamudu': MESE_PALAMUDU, 'ay-cekirdegi': AY_CEKIRDEGI,
    'kabak-cekirdegi': KABAK_CEKIRDEGI, 'leblebi': LEBLEBI, 'kuru-kayisi': KURU_KAYISI, 'kuru-incir': KURU_INCIR,
    'kuru-uzum': KURU_UZUM, 'kuruyemis-tabagi': KURUYEMIS_TABAGI,
    'elma-dilimleri': ELMA_DILIMLERI, 'ayva-dali': AYVA_DALI, 'zeytin-kasesi': ZEYTIN_KASESI,
    'dut-kasesi': DUT_KASESI, 'yaban-cilegi': YABAN_CILEGI,
    'zurafa-yavrusu': ZURAFA_YAVRUSU, 'ceylan-yavrusu': CEYLAN_YAVRUSU, 'kanguru-yavrusu': KANGURU_YAVRUSU,
}
assert len(YENI) == 22
assert not set(YENI) & set(CIZIMLER), set(YENI) & set(CIZIMLER)
CIZIMLER.update(YENI)
