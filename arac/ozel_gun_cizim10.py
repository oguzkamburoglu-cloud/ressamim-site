"""Özel gün kâğıtları, 10. bölüm (27 Aralık 2026, günlük kütüphane eklemesi):
- Penguen Farkındalık Günü (Penguin Awareness Day): penguenleri ve yaşadıkları soğuk denizleri tanımak için her yıl
  20 Ocak'ta kutlanan gün.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: penguen, penguen yavrusu, buz kütlesi, buzdağı, balık, dalga, kar tanesi.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut
from ozel_gun_cizim2 import odev_kalibi
from ozel_gun_cizim4 import kar_tanesi


def penguen(cx, taban, s, renkli=False, yavru=False):
    """Ayakta duran penguen (yavru: tüylü gri, daha tombul)."""
    govde = '#9AA3AD' if yavru else '#2B2F36'
    out = (f'<path d="M{f(cx)},{f(taban - 48 * s)} C{f(cx + 16 * s)},{f(taban - 48 * s)} {f(cx + 20 * s)},{f(taban - 20 * s)} '
           f'{f(cx + 16 * s)},{f(taban - 6 * s)} C{f(cx + 12 * s)},{f(taban)} {f(cx - 12 * s)},{f(taban)} {f(cx - 16 * s)},'
           f'{f(taban - 6 * s)} C{f(cx - 20 * s)},{f(taban - 20 * s)} {f(cx - 16 * s)},{f(taban - 48 * s)} {f(cx)},'
           f'{f(taban - 48 * s)} Z"{dol(govde, renkli)}/>')
    out += (f'<path d="M{f(cx)},{f(taban - 38 * s)} C{f(cx + 11 * s)},{f(taban - 36 * s)} {f(cx + 12 * s)},{f(taban - 14 * s)} '
            f'{f(cx + 9 * s)},{f(taban - 6 * s)} C{f(cx + 5 * s)},{f(taban - 2 * s)} {f(cx - 5 * s)},{f(taban - 2 * s)} '
            f'{f(cx - 9 * s)},{f(taban - 6 * s)} C{f(cx - 12 * s)},{f(taban - 14 * s)} {f(cx - 11 * s)},{f(taban - 36 * s)} '
            f'{f(cx)},{f(taban - 38 * s)} Z"{dol("#FFFFFF", renkli)}/>')
    if not yavru:
        out += (f'<path d="M{f(cx - 9 * s)},{f(taban - 40 * s)} C{f(cx - 12 * s)},{f(taban - 34 * s)} {f(cx - 8 * s)},'
                f'{f(taban - 32 * s)} {f(cx - 5 * s)},{f(taban - 34 * s)} Z"{dol("#F5C518", renkli)}/>')
        out += (f'<path d="M{f(cx + 9 * s)},{f(taban - 40 * s)} C{f(cx + 12 * s)},{f(taban - 34 * s)} {f(cx + 8 * s)},'
                f'{f(taban - 32 * s)} {f(cx + 5 * s)},{f(taban - 34 * s)} Z"{dol("#F5C518", renkli)}/>')
    out += (f'<path d="M{f(cx - 2.5 * s)},{f(taban - 41 * s)} L{f(cx + 2.5 * s)},{f(taban - 41 * s)} L{f(cx)},'
            f'{f(taban - 36 * s)} Z"{dol("#F28C28", renkli)}/>')
    for dx in (-4.5, 4.5):
        out += f'<circle cx="{f(cx + dx * s)}" cy="{f(taban - 43 * s)}" r="{f(1.1 * s)}" fill="#fff" stroke="#222"/>'
        out += f'<circle cx="{f(cx + dx * s)}" cy="{f(taban - 43 * s)}" r="{f(0.5 * s)}" fill="#222" stroke="none"/>'
    for yon in (-1, 1):
        out += (f'<path d="M{f(cx + yon * 15 * s)},{f(taban - 34 * s)} C{f(cx + yon * 24 * s)},{f(taban - 26 * s)} '
                f'{f(cx + yon * 24 * s)},{f(taban - 16 * s)} {f(cx + yon * 19 * s)},{f(taban - 12 * s)} '
                f'C{f(cx + yon * 17 * s)},{f(taban - 20 * s)} {f(cx + yon * 16 * s)},{f(taban - 26 * s)} '
                f'{f(cx + yon * 15 * s)},{f(taban - 30 * s)} Z"{dol(govde, renkli)}/>')
        out += (f'<path d="M{f(cx + yon * 3 * s)},{f(taban - 1 * s)} l{f(yon * 7 * s)},{f(1 * s)} l{f(-yon * 4 * s)},'
                f'{f(-4 * s)} Z"{dol("#F28C28", renkli)}/>')
    return out


def balik(cx, cy, s, renkli=False):
    out = (f'<path d="M{f(cx - 10 * s)},{f(cy)} C{f(cx - 4 * s)},{f(cy - 7 * s)} {f(cx + 6 * s)},{f(cy - 7 * s)} '
           f'{f(cx + 10 * s)},{f(cy)} C{f(cx + 6 * s)},{f(cy + 7 * s)} {f(cx - 4 * s)},{f(cy + 7 * s)} {f(cx - 10 * s)},'
           f'{f(cy)} Z"{dol("#7FB7E6", renkli)}/>')
    out += (f'<path d="M{f(cx + 9 * s)},{f(cy)} L{f(cx + 16 * s)},{f(cy - 5 * s)} L{f(cx + 16 * s)},{f(cy + 5 * s)} Z"'
            f'{dol("#7FB7E6", renkli)}/>')
    out += f'<circle cx="{f(cx - 5 * s)}" cy="{f(cy - 1 * s)}" r="{f(0.9 * s)}" fill="#222" stroke="none"/>'
    return out


def buzdagi(x0, x1, taban, tepe, renkli=False):
    w = x1 - x0
    return (f'<path d="M{f(x0)},{f(taban)} L{f(x0 + w * 0.2)},{f(tepe + 14)} L{f(x0 + w * 0.38)},{f(tepe + 20)} '
            f'L{f(x0 + w * 0.55)},{f(tepe)} L{f(x0 + w * 0.75)},{f(tepe + 16)} L{f(x1)},{f(taban)} Z"{dol("#DCEBFA", renkli)}/>'
            f'<path d="M{f(x0 + w * 0.55)},{f(tepe)} L{f(x0 + w * 0.5)},{f(taban)}" fill="none" stroke-width="0.6"/>')


def buz(x0, x1, y, h, renkli=False):
    return (f'<path d="M{f(x0)},{f(y)} L{f(x1)},{f(y)} L{f(x1 - 6)},{f(y + h)} L{f(x0 + 4)},{f(y + h)} Z"'
            f'{dol("#FFFFFF", renkli)}/>')


def penguen_boyama():
    out = gunes(176, 60, 8) + bulut(56, 60, 34, 12)
    out += buzdagi(104, 196, 150, 86) + buzdagi(14, 92, 150, 104)
    out += '<path d="M14,150 L196,150 L196,276 L14,276 Z"/>'
    out += buz(20, 150, 186, 12) + buz(120, 192, 236, 10)
    out += penguen(56, 186, 1.25) + penguen(84, 186, 0.6, yavru=True) + penguen(116, 186, 1.0)
    out += penguen(162, 236, 0.9)
    out += balik(60, 230, 1.1) + balik(96, 254, 0.9) + balik(124, 262, 0.8)
    out += ''.join(f'<path d="M{x},{y} c4,-3 8,-3 12,0 c4,3 8,3 12,0" fill="none"/>' for x, y in ((24, 214), (96, 214), (34, 262), (160, 266)))
    out += ''.join(kar_tanesi(x, y, 3.6) for x, y in ((100, 92), (34, 88), (150, 110), (130, 72)))
    return S.cerceve() + g(out)


def penguen_afis():
    kenar = g(penguen(36, 252, 0.45) + balik(70, 244, 0.8) + penguen(105, 252, 0.4, yavru=True) + balik(140, 244, 0.8)
              + penguen(176, 252, 0.45))
    ust = g(kar_tanesi(30, 52, 5) + kar_tanesi(181, 52, 5))
    return afis_kalibi(kenar, ust)


def penguen_kolaj():
    out = kes_kutusu(14, 40, 60, 112) + penguen(44, 144, 1.5, True)
    out += kes_kutusu(80, 40, 116, 54) + buzdagi(86, 190, 90, 46, True)
    out += kes_kutusu(80, 98, 56, 54) + penguen(108, 148, 0.95, True, yavru=True)
    out += kes_kutusu(140, 98, 56, 54) + balik(166, 124, 1.5, True)
    for i, fn in enumerate((lambda x: balik(x + 19, 186, 1.1, True), lambda x: kar_tanesi(x + 21, 186, 9),
                            lambda x: penguen(x + 21, 208, 0.9, True), lambda x: balik(x + 19, 186, 1.1, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 54) + fn(x)
    for i, fn in enumerate((lambda x: gunes(x + 21, 246, 11, True), lambda x: bulut(x + 21, 246, 28, 11, renkli=True),
                            lambda x: buz(x + 4, x + 38, 240, 12, True), lambda x: penguen(x + 21, 268, 0.85, True, yavru=True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 218, 42, 56) + fn(x)
    return g(out, kal=0.6)


def penguen_odev():
    return odev_kalibi(g(penguen(170, 80, 0.5) + balik(152, 74, 0.5), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['penguen-gunu'] = {'boyama': penguen_boyama, 'afis': penguen_afis, 'kolaj': penguen_kolaj,
                                'odev': penguen_odev}
