"""Özel gün kâğıtları, 13. bölüm (30 Aralık 2026, günlük kütüphane eklemesi):
- Ev Bitkileri Günü (Houseplant Appreciation Day): her yıl 10 Ocak'ta evdeki saksı bitkilerini sulamak, bakmak ve
  onlara teşekkür etmek için kutlanan gün. Kışın içeride yeşil bir köşe kurmayı anlatır.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: saksıda kaktüs, delikli büyük yapraklı bitki, paşa kılıcı, sukulent, sarkan sarmaşık, sulama kabı,
pencere kenarı, Güneş, damlalar.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut
from ozel_gun_cizim2 import odev_kalibi

SAKSI = '#E0875A'
YESIL = '#3BA55C'
ACIK = '#8DC63F'


def saksi(cx, taban, w, h, renkli=False):
    """Kenarlı toprak saksı (taban genişliği w*0.75)."""
    return (f'<path d="M{f(cx - w / 2)},{f(taban - h)} L{f(cx + w / 2)},{f(taban - h)} L{f(cx + w * 0.38)},{f(taban)} '
            f'L{f(cx - w * 0.38)},{f(taban)} Z"{dol(SAKSI, renkli)}/>'
            f'<rect x="{f(cx - w / 2 - 2)}" y="{f(taban - h - 5)}" width="{f(w + 4)}" height="6" rx="1.5"{dol("#C96B44", renkli)}/>')


def kaktus(cx, taban, s=1.0, renkli=False):
    out = saksi(cx, taban, 22 * s, 16 * s, renkli)
    u = taban - 21 * s
    out += (f'<path d="M{f(cx - 6 * s)},{f(u)} L{f(cx - 6 * s)},{f(u - 34 * s)} C{f(cx - 6 * s)},{f(u - 42 * s)} {f(cx + 6 * s)},{f(u - 42 * s)} '
            f'{f(cx + 6 * s)},{f(u - 34 * s)} L{f(cx + 6 * s)},{f(u)} Z"{dol(YESIL, renkli)}/>')
    out += (f'<path d="M{f(cx - 6 * s)},{f(u - 14 * s)} L{f(cx - 13 * s)},{f(u - 14 * s)} C{f(cx - 17 * s)},{f(u - 14 * s)} {f(cx - 17 * s)},{f(u - 18 * s)} '
            f'{f(cx - 17 * s)},{f(u - 20 * s)} L{f(cx - 17 * s)},{f(u - 28 * s)} C{f(cx - 17 * s)},{f(u - 32 * s)} {f(cx - 11 * s)},{f(u - 32 * s)} '
            f'{f(cx - 11 * s)},{f(u - 28 * s)} L{f(cx - 11 * s)},{f(u - 20 * s)} L{f(cx - 6 * s)},{f(u - 20 * s)} Z"{dol(YESIL, renkli)}/>')
    out += (f'<path d="M{f(cx + 6 * s)},{f(u - 20 * s)} L{f(cx + 12 * s)},{f(u - 20 * s)} L{f(cx + 12 * s)},{f(u - 30 * s)} '
            f'C{f(cx + 12 * s)},{f(u - 34 * s)} {f(cx + 18 * s)},{f(u - 34 * s)} {f(cx + 18 * s)},{f(u - 30 * s)} L{f(cx + 18 * s)},{f(u - 20 * s)} '
            f'C{f(cx + 18 * s)},{f(u - 16 * s)} {f(cx + 16 * s)},{f(u - 14 * s)} {f(cx + 12 * s)},{f(u - 14 * s)} L{f(cx + 6 * s)},{f(u - 14 * s)} Z"{dol(YESIL, renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(u - 42 * s)}" r="{f(3.2 * s)}"{dol("#E5484D", renkli)}/>'
    return out


def delikli(cx, taban, s=1.0, renkli=False):
    """Büyük, kenarı yarıklı yapraklı saksı bitkisi (üç yaprak)."""
    out = saksi(cx, taban, 30 * s, 20 * s, renkli)
    u = taban - 25 * s
    for dx, dy, a in ((-16, -40, -28), (16, -44, 26), (0, -58, 0)):
        x, y = cx + dx * s, u + dy * s
        out += f'<path d="M{f(cx)},{f(u)} Q{f(cx + dx * 0.3 * s)},{f(u + dy * 0.6 * s)} {f(x)},{f(y + 10 * s)}" fill="none"/>'
        out += (f'<g transform="translate({f(x)} {f(y)}) rotate({a}) scale({s:.3f})">'
                f'<path d="M0,12 C-18,8 -22,-12 -8,-20 C-4,-22 4,-22 8,-20 C22,-12 18,8 0,12 Z"{dol(YESIL, renkli)}/>'
                '<path d="M0,12 L0,-18 M-15,-4 L-6,-2 M15,-4 L6,-2 M-13,-13 L-5,-9 M13,-13 L5,-9" fill="none" stroke-width="0.9"/>'
                f'<ellipse cx="-8" cy="2" rx="2.2" ry="1.4"/><ellipse cx="8" cy="2" rx="2.2" ry="1.4"/></g>')
    return out


def pasa_kilici(cx, taban, s=1.0, renkli=False):
    out = saksi(cx, taban, 20 * s, 15 * s, renkli)
    u = taban - 20 * s
    for dx, h, e in ((-7, 34, -4), (-2, 44, -1), (3, 40, 2), (8, 30, 5)):
        x0 = cx + dx * s
        out += (f'<path d="M{f(x0 - 3 * s)},{f(u)} C{f(x0 - 4 * s)},{f(u - h * 0.5 * s)} {f(x0 + e * s - 2 * s)},{f(u - h * 0.8 * s)} {f(x0 + e * s)},{f(u - h * s)} '
                f'C{f(x0 + e * s + 2 * s)},{f(u - h * 0.8 * s)} {f(x0 + 4 * s)},{f(u - h * 0.5 * s)} {f(x0 + 3 * s)},{f(u)} Z"{dol(ACIK, renkli)}/>')
    return out


def sukulent(cx, taban, s=1.0, renkli=False):
    out = saksi(cx, taban, 22 * s, 12 * s, renkli)
    u = taban - 18 * s
    for a, r_ in ((-60, 12), (-30, 13), (0, 14), (30, 13), (60, 12), (-15, 9), (15, 9)):
        out += (f'<path transform="translate({f(cx)} {f(u)}) rotate({a}) scale({s:.3f})" '
                f'd="M0,0 C-5,-{r_ * 0.4} -4,-{r_} 0,-{r_} C4,-{r_} 5,-{r_ * 0.4} 0,0 Z"{dol(ACIK, renkli)}/>')
    return out


def sarmasik(cx, ust, renkli=False):
    """Rafta duran saksıdan sola, rafın dışına sarkan sarmaşık."""
    out = ''
    for dx, L in ((-6, 46), (-2, 34)):
        x = cx + dx
        out += (f'<path d="M{f(x)},{f(ust + 3)} C{f(x - 12)},{f(ust)} {f(x - 16)},{f(ust + 18)} {f(x - 14)},{f(ust + L)}" '
                'fill="none"/>')
        for k in range(1, 5):
            t = k / 4.4
            px = (1 - t) ** 3 * x + 3 * (1 - t) ** 2 * t * (x - 12) + 3 * (1 - t) * t * t * (x - 16) + t ** 3 * (x - 14)
            py = (1 - t) ** 3 * (ust + 3) + 3 * (1 - t) ** 2 * t * ust + 3 * (1 - t) * t * t * (ust + 18) + t ** 3 * (ust + L)
            out += f'<path d="M{f(px)},{f(py)} c-6,-1 -7,5 -1,6 c3,0 3,-4 1,-6 Z"{dol(YESIL, renkli)}/>'
    return out + saksi(cx, ust + 16, 20, 14, renkli)


def sulama_kabi(cx, cy, s=1.0, renkli=False):
    return (f'<path d="M{f(cx - 14 * s)},{f(cy - 10 * s)} L{f(cx + 10 * s)},{f(cy - 10 * s)} L{f(cx + 8 * s)},{f(cy + 12 * s)} '
            f'L{f(cx - 12 * s)},{f(cy + 12 * s)} Z"{dol("#7EC8F5", renkli)}/>'
            f'<path d="M{f(cx + 9 * s)},{f(cy - 2 * s)} L{f(cx + 26 * s)},{f(cy - 16 * s)} L{f(cx + 28 * s)},{f(cy - 13 * s)} '
            f'L{f(cx + 9 * s)},{f(cy + 4 * s)} Z"{dol("#7EC8F5", renkli)}/>'
            f'<rect x="{f(cx + 25 * s)}" y="{f(cy - 19 * s)}" width="{f(6 * s)}" height="{f(6 * s)}" rx="1" '
            f'transform="rotate(-40 {f(cx + 28 * s)} {f(cy - 16 * s)})"{dol("#7EC8F5", renkli)}/>'
            f'<path d="M{f(cx - 14 * s)},{f(cy - 6 * s)} C{f(cx - 24 * s)},{f(cy - 6 * s)} {f(cx - 24 * s)},{f(cy + 8 * s)} '
            f'{f(cx - 13 * s)},{f(cy + 8 * s)}" fill="none" stroke-width="2"/>')


def damla(cx, cy, r_=2.4, renkli=False):
    return (f'<path d="M{f(cx)},{f(cy - r_ * 1.8)} C{f(cx + r_)},{f(cy - r_ * 0.4)} {f(cx + r_)},{f(cy + r_)} {f(cx)},{f(cy + r_)} '
            f'C{f(cx - r_)},{f(cy + r_)} {f(cx - r_)},{f(cy - r_ * 0.4)} {f(cx)},{f(cy - r_ * 1.8)} Z"{dol("#9CC9F5", renkli)}/>')


def bitki_boyama():
    # pencere, dışarıda kar ve güneş; pencere kenarında dört saksı, rafta sarkan sarmaşık, yanda sulama kabı
    out = '<rect x="30" y="40" width="150" height="120" rx="3"/><rect x="36" y="46" width="138" height="108"/>'
    out += '<path d="M105,46 L105,154 M36,100 L174,100" fill="none" stroke-width="2"/>'
    out += gunes(150, 70, 10) + bulut(70, 68, 34, 13)
    out += ''.join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x, y in ((48, 118), (62, 132), (80, 112), (92, 140), (122, 124), (140, 140), (160, 114), (166, 134)))
    out += '<path d="M24,160 L186,160 L186,168 L24,168 Z"/>'
    out += kaktus(46, 160, 0.9) + delikli(84, 160, 0.95) + pasa_kilici(128, 160, 1.0) + sukulent(162, 160, 1.0)
    out += '<path d="M150,196 L196,196 L196,201 L150,201 Z"/>' + sarmasik(168, 180)
    out += '<path d="M14,262 C60,256 150,256 196,262 L196,276 L14,276 Z"/>'
    out += sulama_kabi(44, 238, 1.3)
    out += ''.join(damla(x, y) for x, y in ((86, 224), (90, 234), (80, 234)))
    out += sukulent(118, 262, 1.3) + kaktus(178, 262, 0.7)
    return S.cerceve() + g(out)


def bitki_afis():
    kenar = g(kaktus(36, 252, 0.55) + sukulent(72, 252, 0.8) + pasa_kilici(106, 252, 0.6) + delikli(140, 252, 0.5)
              + sulama_kabi(174, 240, 0.6))
    ust = g(damla(30, 34, 3.5) + damla(181, 34, 3.5))
    return afis_kalibi(kenar, ust)


def bitki_kolaj():
    out = kes_kutusu(14, 40, 92, 104) + delikli(60, 138, 1.15, True)
    out += kes_kutusu(112, 40, 84, 104) + pasa_kilici(154, 138, 1.6, True)
    out += kes_kutusu(14, 150, 60, 62) + kaktus(44, 208, 0.75, True)
    out += kes_kutusu(80, 150, 54, 62) + sukulent(107, 206, 1.25, True)
    out += kes_kutusu(140, 150, 56, 62) + sulama_kabi(160, 184, 0.95, True)
    for i, fn in enumerate((lambda x: gunes(x + 21, 242, 10, True), lambda x: sarmasik(x + 21, 220, True),
                            lambda x: ''.join(damla(x + 12 + k * 9, 242 + (k % 2) * 8, 3.2, True) for k in range(3)),
                            lambda x: saksi(x + 21, 262, 28, 22, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 216, 42, 58) + fn(x)
    return g(out, kal=0.6)


def bitki_odev():
    return odev_kalibi(g(kaktus(172, 90, 0.42) + sukulent(154, 90, 0.45), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['ev-bitkileri-gunu'] = {'boyama': bitki_boyama, 'afis': bitki_afis, 'kolaj': bitki_kolaj, 'odev': bitki_odev}
