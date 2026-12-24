"""Özel gün kâğıtları, 7. bölüm (24 Aralık 2026, günlük kütüphane eklemesi):
- Dünya Sulak Alanlar Günü (2 Şubat 2027, Birleşmiş Milletler; 1971 Ramsar Sözleşmesi).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: sazlık, nilüfer, balıkçıl, ördek, kurbağa, yusufçuk, balık.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, nilufer, bulut
from ozel_gun_cizim2 import odev_kalibi


def saz(x, taban, boy, renkli=False):
    """Kamış: ince gövde, ucunda kahverengi püskül, yanında bir uzun yaprak."""
    out = f'<path d="M{f(x)},{f(taban)} L{f(x + 1.2)},{f(taban - boy)}" fill="none" stroke-width="1.2"/>'
    out += (f'<rect x="{f(x - 0.8)}" y="{f(taban - boy - 2)}" width="{f(4)}" height="{f(14)}" rx="2"'
            f'{dol("#8B5A2B", renkli)}/>')
    out += (f'<path d="M{f(x)},{f(taban)} C{f(x - 4)},{f(taban - boy * .4)} {f(x - 8)},{f(taban - boy * .7)} '
            f'{f(x - 11)},{f(taban - boy * .8)} C{f(x - 6)},{f(taban - boy * .55)} {f(x - 2)},{f(taban - boy * .3)} '
            f'{f(x + 1)},{f(taban)} Z"{dol("#3BA55C", renkli)}/>')
    return out


def balikcil(cx, taban, s, renkli=False):
    """Suda duran balıkçıl: uzun bacaklar, gövde, S boyun, sivri gaga."""
    out = (f'<path d="M{f(cx - 2 * s)},{f(taban)} L{f(cx - 1 * s)},{f(taban - 22 * s)} M{f(cx + 3 * s)},{f(taban)} '
           f'L{f(cx + 2 * s)},{f(taban - 22 * s)}" fill="none" stroke-width="1.2"/>')
    out += (f'<path d="M{f(cx - 14 * s)},{f(taban - 30 * s)} C{f(cx - 8 * s)},{f(taban - 40 * s)} {f(cx + 8 * s)},'
            f'{f(taban - 40 * s)} {f(cx + 10 * s)},{f(taban - 30 * s)} C{f(cx + 6 * s)},{f(taban - 20 * s)} {f(cx - 6 * s)},'
            f'{f(taban - 20 * s)} {f(cx - 14 * s)},{f(taban - 30 * s)} Z"{dol("#BFD3E6", renkli)}/>')
    out += (f'<path d="M{f(cx + 7 * s)},{f(taban - 34 * s)} C{f(cx + 14 * s)},{f(taban - 42 * s)} {f(cx + 4 * s)},'
            f'{f(taban - 50 * s)} {f(cx + 10 * s)},{f(taban - 58 * s)} L{f(cx + 13 * s)},{f(taban - 56 * s)} '
            f'C{f(cx + 8 * s)},{f(taban - 50 * s)} {f(cx + 18 * s)},{f(taban - 42 * s)} {f(cx + 10 * s)},{f(taban - 32 * s)} Z"'
            f'{dol("#DCE8F4", renkli)}/>')
    out += f'<circle cx="{f(cx + 12 * s)}" cy="{f(taban - 59 * s)}" r="{f(4 * s)}"{dol("#DCE8F4", renkli)}/>'
    out += (f'<path d="M{f(cx + 15 * s)},{f(taban - 60 * s)} L{f(cx + 27 * s)},{f(taban - 58 * s)} L{f(cx + 15 * s)},'
            f'{f(taban - 57 * s)} Z"{dol("#F5C518", renkli)}/>')
    out += f'<circle cx="{f(cx + 13 * s)}" cy="{f(taban - 60 * s)}" r="{f(0.8 * s)}" fill="#222" stroke="none"/>'
    return out


def ordek(cx, cy, s, renkli=False, ayna=False):
    k = -1 if ayna else 1
    out = (f'<path d="M{f(cx - 12 * s * k)},{f(cy)} C{f(cx - 12 * s * k)},{f(cy - 9 * s)} {f(cx + 6 * s * k)},{f(cy - 9 * s)} '
           f'{f(cx + 9 * s * k)},{f(cy - 2 * s)} L{f(cx + 9 * s * k)},{f(cy + 2 * s)} C{f(cx)},{f(cy + 5 * s)} '
           f'{f(cx - 8 * s * k)},{f(cy + 5 * s)} {f(cx - 12 * s * k)},{f(cy)} Z"{dol("#A9744F", renkli)}/>')
    out += f'<circle cx="{f(cx + 9 * s * k)}" cy="{f(cy - 7 * s)}" r="{f(4.5 * s)}"{dol("#3BA55C", renkli)}/>'
    out += (f'<path d="M{f(cx + 13 * s * k)},{f(cy - 8 * s)} L{f(cx + 18 * s * k)},{f(cy - 6.5 * s)} L{f(cx + 13 * s * k)},'
            f'{f(cy - 5 * s)} Z"{dol("#F5A524", renkli)}/>')
    out += f'<circle cx="{f(cx + 10 * s * k)}" cy="{f(cy - 8 * s)}" r="{f(0.8 * s)}" fill="#222" stroke="none"/>'
    out += (f'<path d="M{f(cx - 4 * s * k)},{f(cy - 3 * s)} C{f(cx)},{f(cy - 5 * s)} {f(cx + 4 * s * k)},{f(cy - 3 * s)} '
            f'{f(cx + 3 * s * k)},{f(cy)}" fill="none"/>')
    return out


def kurbaga(cx, cy, s, renkli=False):
    out = f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(10 * s)}" ry="{f(7 * s)}"{dol("#3BA55C", renkli)}/>'
    for x in (-5, 5):
        out += f'<circle cx="{f(cx + x * s)}" cy="{f(cy - 7 * s)}" r="{f(3.2 * s)}"{dol("#3BA55C", renkli)}/>'
        out += f'<circle cx="{f(cx + x * s)}" cy="{f(cy - 7 * s)}" r="{f(1.2 * s)}" fill="#222" stroke="none"/>'
    out += f'<path d="M{f(cx - 4 * s)},{f(cy - 1 * s)} Q{f(cx)},{f(cy + 2 * s)} {f(cx + 4 * s)},{f(cy - 1 * s)}" fill="none"/>'
    for x in (-1, 1):
        out += (f'<path d="M{f(cx + x * 8 * s)},{f(cy + 4 * s)} C{f(cx + x * 15 * s)},{f(cy + 3 * s)} {f(cx + x * 14 * s)},'
                f'{f(cy + 8 * s)} {f(cx + x * 6 * s)},{f(cy + 8 * s)}"{dol("#3BA55C", renkli)}/>')
    return out


def yusufcuk(cx, cy, s, renkli=False):
    out = ''
    for a in (-25, 25, 155, 205):
        out += (f'<ellipse cx="{f(8 * s)}" cy="0" rx="{f(8 * s)}" ry="{f(2.4 * s)}" '
                f'transform="translate({f(cx)} {f(cy)}) rotate({a})"{dol("#DCEBFA", renkli)}/>')
    out += (f'<path d="M{f(cx)},{f(cy - 3 * s)} L{f(cx + 1 * s)},{f(cy + 18 * s)} L{f(cx - 1 * s)},{f(cy + 18 * s)} Z"'
            f'{dol("#3D7FE0", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(cy - 4 * s)}" r="{f(2.6 * s)}"{dol("#3D7FE0", renkli)}/>'
    return out


def balik(cx, cy, s, renkli=False, renk='#F5A524'):
    return (f'<path d="M{f(cx - 9 * s)},{f(cy)} C{f(cx - 4 * s)},{f(cy - 6 * s)} {f(cx + 5 * s)},{f(cy - 6 * s)} '
            f'{f(cx + 8 * s)},{f(cy)} C{f(cx + 5 * s)},{f(cy + 6 * s)} {f(cx - 4 * s)},{f(cy + 6 * s)} {f(cx - 9 * s)},{f(cy)} Z '
            f'M{f(cx + 8 * s)},{f(cy)} L{f(cx + 14 * s)},{f(cy - 5 * s)} L{f(cx + 14 * s)},{f(cy + 5 * s)} Z"{dol(renk, renkli)}/>'
            f'<circle cx="{f(cx - 5 * s)}" cy="{f(cy - 1 * s)}" r="{f(0.8 * s)}" fill="#222" stroke="none"/>')


def nilufer_yapragi(cx, cy, s, renkli=False):
    return (f'<path d="M{f(cx)},{f(cy)} L{f(cx + 12 * s)},{f(cy - 3 * s)} A{f(12 * s)},{f(5 * s)} 0 1 1 {f(cx + 12 * s)},'
            f'{f(cy + 2 * s)} Z"{dol("#3BA55C", renkli)}/>')


def su_dalgasi(x0, x1, y):
    out = ''
    x = x0
    while x < x1 - 12:
        out += f'<path d="M{f(x)},{f(y)} q3,-2 6,0 t6,0" fill="none" stroke-width="0.8"/>'
        x += 16
    return out


def sulak_boyama():
    out = gunes(30, 58, 9) + bulut(150, 62, 34, 12)
    out += '<path d="M14,170 C60,164 150,164 196,170 L196,262 L14,262 Z"/>'
    for x, b in ((30, 110), (38, 96), (46, 120), (168, 104), (176, 118), (184, 92)):
        out += saz(x, 186, b)
    out += balikcil(150, 200, 1.6)
    out += ordek(72, 190, 1.3)
    out += ordek(104, 196, 0.9, ayna=True)
    out += nilufer_yapragi(30, 230, 1.4) + nilufer_yapragi(100, 246, 1.0) + nilufer(84, 234, 1.4)
    out += kurbaga(42, 222, 1.0)
    out += balik(150, 246, 1.2) + balik(174, 230, 0.9)
    out += yusufcuk(110, 120, 1.3)
    out += su_dalgasi(20, 190, 206) + su_dalgasi(28, 190, 254)
    return S.cerceve() + g(out)


def sulak_afis():
    kenar = g(saz(30, 250, 24) + saz(38, 250, 20) + kurbaga(105, 240, 0.9) + nilufer(150, 246, 0.9) +
              saz(176, 250, 22) + yusufcuk(70, 230, 0.7))
    return afis_kalibi(kenar, '')


def sulak_kolaj():
    out = kes_kutusu(14, 40, 92, 112) + balikcil(52, 146, 1.45, True)
    out += kes_kutusu(112, 40, 84, 54) + ordek(150, 74, 1.5, True)
    out += kes_kutusu(112, 98, 84, 54) + kurbaga(154, 128, 1.5, True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 54) + saz(x + 24, 206, 36, True)
    for i, fn in enumerate((lambda x: nilufer(x + 21, 240, 1.0, renkli=True),
                            lambda x: ordek(x + 20, 248, 1.1, True),
                            lambda x: yusufcuk(x + 21, 232, 0.9, True),
                            lambda x: balik(x + 19, 238, 1.3, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 218, 42, 56) + fn(x)
    return g(out, kal=0.6)


def sulak_odev():
    return odev_kalibi(g(nilufer(176, 60, 0.6) + saz(160, 66, 18), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['dunya-sulak-alanlar-gunu'] = {'boyama': sulak_boyama, 'afis': sulak_afis, 'kolaj': sulak_kolaj,
                                           'odev': sulak_odev}
