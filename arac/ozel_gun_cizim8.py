"""Özel gün kâğıtları, 8. bölüm (25 Aralık 2026, günlük kütüphane eklemesi):
- Uluslararası Temiz Enerji Günü (26 Ocak 2027, Birleşmiş Milletler A/RES/77/327; IRENA'nın kuruluş günü).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: rüzgâr türbini, güneş paneli, güneş, çatısı panelli ev, su çarkı, ağaç, kuş.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut
from ozel_gun_cizim2 import odev_kalibi


def turbin(cx, taban, boy, s=1.0, aci=0, renkli=False):
    """Rüzgâr türbini: sivrilen kule, göbek, üç kanat."""
    ust = taban - boy
    out = (f'<path d="M{f(cx - 2.6 * s)},{f(taban)} L{f(cx - 1 * s)},{f(ust)} L{f(cx + 1 * s)},{f(ust)} '
           f'L{f(cx + 2.6 * s)},{f(taban)} Z"{dol("#F2F4F7", renkli)}/>')
    for k in range(3):
        a = aci + k * 120
        out += (f'<path transform="translate({f(cx)} {f(ust)}) rotate({a})" d="M0,0 C{f(3 * s)},{f(-6 * s)} '
                f'{f(2.4 * s)},{f(-20 * s)} 0,{f(-26 * s)} C{f(-1.4 * s)},{f(-18 * s)} {f(-1.6 * s)},{f(-6 * s)} 0,0 Z"'
                f'{dol("#FFFFFF", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(ust)}" r="{f(2.2 * s)}"{dol("#BFC8D2", renkli)}/>'
    return out


def panel(x, y, w, h, renkli=False, egim=4):
    """Güneş paneli: eğik dikdörtgen, ızgara, ayak."""
    out = (f'<path d="M{f(x + egim)},{f(y)} L{f(x + w + egim)},{f(y)} L{f(x + w)},{f(y + h)} L{f(x)},{f(y + h)} Z"'
           f'{dol("#3D7FE0", renkli)}/>')
    for i in (1, 2, 3):
        xx = x + w * i / 4
        out += f'<path d="M{f(xx + egim)},{f(y)} L{f(xx)},{f(y + h)}" fill="none" stroke-width="0.6"/>'
    out += (f'<path d="M{f(x + egim / 2)},{f(y + h / 2)} L{f(x + w + egim / 2)},{f(y + h / 2)}" fill="none" '
            f'stroke-width="0.6"/>')
    out += (f'<path d="M{f(x + w / 2)},{f(y + h)} L{f(x + w / 2)},{f(y + h + 6)} M{f(x + w / 2 - 4)},{f(y + h + 6)} '
            f'L{f(x + w / 2 + 4)},{f(y + h + 6)}" fill="none"/>')
    return out


def ev(cx, taban, s, renkli=False):
    """Çatısında güneş paneli olan ev."""
    out = (f'<rect x="{f(cx - 18 * s)}" y="{f(taban - 24 * s)}" width="{f(36 * s)}" height="{f(24 * s)}"'
           f'{dol("#F6E2B3", renkli)}/>')
    out += (f'<path d="M{f(cx - 22 * s)},{f(taban - 23 * s)} L{f(cx)},{f(taban - 42 * s)} L{f(cx + 22 * s)},'
            f'{f(taban - 23 * s)} Z"{dol("#E5484D", renkli)}/>')
    out += (f'<path d="M{f(cx + 3 * s)},{f(taban - 37 * s)} L{f(cx + 9 * s)},{f(taban - 32 * s)} L{f(cx + 1 * s)},'
            f'{f(taban - 26 * s)} L{f(cx - 5 * s)},{f(taban - 31 * s)} Z"{dol("#3D7FE0", renkli)}/>')
    out += (f'<rect x="{f(cx - 4 * s)}" y="{f(taban - 13 * s)}" width="{f(8 * s)}" height="{f(13 * s)}"'
            f'{dol("#A9744F", renkli)}/>')
    for x in (-13, 7):
        out += (f'<rect x="{f(cx + x * s)}" y="{f(taban - 19 * s)}" width="{f(6 * s)}" height="{f(6 * s)}"'
                f'{dol("#DCEBFA", renkli)}/>')
    return out


def su_carki(cx, cy, R, renkli=False):
    out = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#A9744F", renkli)}/>'
    out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R * 0.35)}"{dol("#F6E2B3", renkli)}/>'
    for a in range(0, 360, 45):
        out += (f'<path transform="translate({f(cx)} {f(cy)}) rotate({a})" d="M0,{f(-R * 0.35)} L0,{f(-R)} '
                f'M{f(-R * 0.18)},{f(-R)} L{f(R * 0.18)},{f(-R - R * 0.22)}" fill="none"/>')
    return out


def agac(cx, taban, s, renkli=False):
    out = (f'<rect x="{f(cx - 1.6 * s)}" y="{f(taban - 12 * s)}" width="{f(3.2 * s)}" height="{f(12 * s)}"'
           f'{dol("#8B5A2B", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 18 * s)}" r="{f(8 * s)}"{dol("#3BA55C", renkli)}/>'
    return out


def kus(cx, cy, s):
    return (f'<path d="M{f(cx - 5 * s)},{f(cy)} Q{f(cx - 2.5 * s)},{f(cy - 3 * s)} {f(cx)},{f(cy)} '
            f'Q{f(cx + 2.5 * s)},{f(cy - 3 * s)} {f(cx + 5 * s)},{f(cy)}" fill="none"/>')


def enerji_boyama():
    out = gunes(34, 64, 11) + bulut(120, 60, 34, 12) + kus(160, 90, 1.4) + kus(176, 80, 1.0)
    out += '<path d="M14,176 C60,150 120,158 196,168 L196,276 L14,276 Z"/>'
    out += turbin(62, 172, 70, 1.3, 10) + turbin(112, 166, 86, 1.5, 40) + turbin(162, 172, 64, 1.2, 75)
    out += ev(56, 232, 1.2)
    out += panel(110, 204, 34, 14) + panel(150, 210, 34, 14)
    out += '<path d="M14,252 C60,246 140,262 196,252 L196,276 L14,276 Z"/>'
    out += su_carki(160, 252, 13)
    out += agac(24, 240, 1.0) + agac(96, 244, 0.8)
    return S.cerceve() + g(out)


def enerji_afis():
    kenar = g(turbin(38, 250, 28, 0.65, 20) + panel(60, 234, 26, 10) + gunes(105, 238, 7) +
              panel(124, 234, 26, 10) + turbin(172, 250, 28, 0.65, 70))
    return afis_kalibi(kenar, '')


def enerji_kolaj():
    out = kes_kutusu(14, 40, 60, 112) + turbin(44, 146, 66, 1.05, 15, True)
    out += kes_kutusu(80, 40, 116, 54) + ev(138, 88, 1.15, True)
    out += kes_kutusu(80, 98, 56, 54) + gunes(108, 125, 13, True)
    out += kes_kutusu(140, 98, 56, 54) + su_carki(168, 125, 15, True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 54) + panel(x + 3, 174, 32, 14, True)
    for i, fn in enumerate((lambda x: agac(x + 21, 268, 1.6, True),
                            lambda x: turbin(x + 21, 270, 28, 0.6, 30, True),
                            lambda x: bulut(x + 21, 246, 28, 11, renkli=True),
                            lambda x: agac(x + 21, 268, 1.3, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 218, 42, 56) + fn(x)
    return g(out, kal=0.6)


def enerji_odev():
    return odev_kalibi(g(turbin(176, 76, 18, 0.45, 20) + panel(152, 66, 14, 6), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['temiz-enerji-gunu'] = {'boyama': enerji_boyama, 'afis': enerji_afis, 'kolaj': enerji_kolaj,
                                    'odev': enerji_odev}
