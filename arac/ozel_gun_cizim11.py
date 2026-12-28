"""Özel gün kâğıtları, 11. bölüm (28 Aralık 2026, günlük kütüphane eklemesi):
- Kuş Günü (National Bird Day): kuşları tanımak ve korumak için her yıl 5 Ocak'ta kutlanan gün.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: dalda ötücü kuş, kuş yuvası ve yumurtalar, kuş evi, yem kabı, tohum, ağaç dalı, kuş tüyü.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut
from ozel_gun_cizim2 import odev_kalibi


def kus(cx, cy, s, renk='#E5484D', renkli=False, ayna=False):
    """Dala konmuş ötücü kuş (sağa bakar; ayna: sola)."""
    sx = -s if ayna else s
    ic = (f'<path d="M-14,2 L-26,10 L-24,14 L-11,8 Z"{dol("#8B5A2B", renkli)}/>'                 # kuyruk
          f'<path d="M-14,4 C-14,-8 -4,-12 4,-10 C12,-8 14,0 12,6 C9,14 -6,16 -14,4 Z"{dol(renk, renkli)}/>'  # gövde
          f'<path d="M-2,4 C2,12 8,12 11,6 C9,2 4,0 -2,4 Z"{dol("#FCE9C8", renkli)}/>'                # göğüs
          f'<circle cx="9" cy="-11" r="7"{dol(renk, renkli)}/>'                                       # baş
          f'<path d="M15,-12 L21,-10 L15,-8 Z"{dol("#F5A623", renkli)}/>'                             # gaga
          '<circle cx="11" cy="-12.5" r="1.1" fill="#222" stroke="none"/>'
          f'<path d="M-10,-2 C-6,-8 2,-8 6,-2 C2,4 -6,4 -10,-2 Z"{dol("#8B5A2B", renkli)}/>'           # kanat
          '<path d="M-6,-1 L2,-1 M-7,1.5 L1,1.5" fill="none" stroke-width="0.6"/>'
          '<path d="M0,13 L-1,18 M4,13 L5,18" fill="none"/>')                                         # bacaklar
    return f'<g transform="translate({f(cx)} {f(cy)}) scale({f(sx)} {f(s)})">{ic}</g>'


def dal(x0, y0, x1, y1, renkli=False, yaprak=True):
    out = (f'<path d="M{f(x0)},{f(y0 - 2)} L{f(x1)},{f(y1 - 1.2)} L{f(x1)},{f(y1 + 1.2)} L{f(x0)},{f(y0 + 2)} Z"'
           f'{dol("#8B5A2B", renkli)}/>')
    if yaprak:
        for t, yon in ((0.3, -1), (0.55, 1), (0.8, -1)):
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            out += (f'<path d="M{f(x)},{f(y)} C{f(x + 4)},{f(y + yon * 4)} {f(x + 10)},{f(y + yon * 6)} '
                    f'{f(x + 12)},{f(y + yon * 9)} C{f(x + 6)},{f(y + yon * 9)} {f(x + 1)},{f(y + yon * 5)} {f(x)},{f(y)} Z"'
                    f'{dol("#3BA55C", renkli)}/>')
    return out


def yuva(cx, cy, s, renkli=False):
    """Yumurtalı kuş yuvası."""
    out = ''.join(f'<ellipse cx="{f(cx + dx * s)}" cy="{f(cy - 3 * s)}" rx="{f(4 * s)}" ry="{f(5 * s)}"'
                  f'{dol("#BFE3F5", renkli)}/>' for dx in (-6, 0, 6))
    out += (f'<path d="M{f(cx - 16 * s)},{f(cy - 2 * s)} C{f(cx - 14 * s)},{f(cy + 10 * s)} {f(cx + 14 * s)},'
            f'{f(cy + 10 * s)} {f(cx + 16 * s)},{f(cy - 2 * s)} Z"{dol("#C9A26B", renkli)}/>')
    out += ''.join(f'<path d="M{f(cx + a * s)},{f(cy + b * s)} l{f(8 * s)},{f(-2 * s)}" fill="none" stroke-width="0.6"/>'
                   for a, b in ((-12, 1), (-4, 3), (4, 2), (-9, 5), (0, 6)))
    return out


def kus_evi(cx, taban, s, renkli=False):
    out = (f'<path d="M{f(cx - 1.5 * s)},{f(taban)} L{f(cx + 1.5 * s)},{f(taban)} L{f(cx + 1.5 * s)},{f(taban - 30 * s)} '
           f'L{f(cx - 1.5 * s)},{f(taban - 30 * s)} Z"{dol("#8B5A2B", renkli)}/>')
    out += (f'<path d="M{f(cx - 12 * s)},{f(taban - 30 * s)} L{f(cx + 12 * s)},{f(taban - 30 * s)} L{f(cx + 12 * s)},'
            f'{f(taban - 56 * s)} L{f(cx - 12 * s)},{f(taban - 56 * s)} Z"{dol("#F5C518", renkli)}/>')
    out += (f'<path d="M{f(cx - 17 * s)},{f(taban - 54 * s)} L{f(cx)},{f(taban - 70 * s)} L{f(cx + 17 * s)},'
            f'{f(taban - 54 * s)} Z"{dol("#E5484D", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 46 * s)}" r="{f(4.5 * s)}" fill="#333"/>'
    out += (f'<path d="M{f(cx)},{f(taban - 37 * s)} L{f(cx)},{f(taban - 34 * s)}" stroke-width="1.4"/>'
            f'<path d="M{f(cx - 3 * s)},{f(taban - 34 * s)} L{f(cx + 3 * s)},{f(taban - 34 * s)}" stroke-width="1.4"/>')
    return out


def yemlik(cx, cy, s, renkli=False):
    """Asılı yem kabı ve içindeki tohumlar."""
    out = f'<path d="M{f(cx)},{f(cy - 22 * s)} L{f(cx)},{f(cy - 12 * s)}" fill="none"/>'
    out += (f'<path d="M{f(cx - 10 * s)},{f(cy - 6 * s)} L{f(cx)},{f(cy - 12 * s)} L{f(cx + 10 * s)},{f(cy - 6 * s)} Z"'
            f'{dol("#3D7FE0", renkli)}/>')
    out += (f'<path d="M{f(cx - 7 * s)},{f(cy - 6 * s)} L{f(cx + 7 * s)},{f(cy - 6 * s)} L{f(cx + 7 * s)},{f(cy + 6 * s)} '
            f'L{f(cx - 7 * s)},{f(cy + 6 * s)} Z"{dol("#FFFFFF", renkli)}/>')
    out += ''.join(f'<ellipse cx="{f(cx + dx * s)}" cy="{f(cy + dy * s)}" rx="{f(1.3 * s)}" ry="{f(0.8 * s)}"'
                   f'{dol("#C9A26B", renkli)}/>' for dx, dy in ((-4, 2), (0, 3), (4, 1.5), (-2, 0), (2, -1.5), (-4, -2), (3, 4)))
    out += (f'<path d="M{f(cx - 11 * s)},{f(cy + 6 * s)} L{f(cx + 11 * s)},{f(cy + 6 * s)} L{f(cx + 9 * s)},{f(cy + 9 * s)} '
            f'L{f(cx - 9 * s)},{f(cy + 9 * s)} Z"{dol("#3D7FE0", renkli)}/>')
    return out


def tuy(cx, cy, s, renk='#7EC8F5', renkli=False, aci=-30):
    ic = (f'<path d="M0,14 C-6,6 -6,-8 0,-14 C6,-8 6,6 0,14 Z"{dol(renk, renkli)}/>'
          '<path d="M0,18 L0,-12" fill="none"/>'
          + ''.join(f'<path d="M0,{y} l{d * 4},-3" fill="none" stroke-width="0.5"/>' for y in (-6, -1, 4, 9) for d in (-1, 1)))
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({aci}) scale({f(s)})">{ic}</g>'


def kus_boyama():
    out = gunes(176, 58, 9) + bulut(60, 56, 36, 12) + bulut(126, 76, 26, 9)
    out += '<path d="M14,254 C60,244 140,244 196,254 L196,276 L14,276 Z"/>'
    out += '<path d="M150,276 L156,150 L166,150 L174,276 Z"/>'                          # ağaç gövdesi
    out += dal(20, 130, 158, 156) + dal(162, 190, 196, 176, yaprak=False)
    out += yuva(132, 152, 1.2)
    out += kus(48, 108, 1.3) + kus(92, 116, 1.0, ayna=True) + kus(180, 162, 0.85, ayna=True)
    out += kus_evi(60, 254, 1.2) + yemlik(118, 210, 1.3)
    out += f'<path d="M100,188 L118,188" fill="none"/>'
    out += kus(104, 242, 0.8) + tuy(30, 230, 0.9) + tuy(180, 236, 0.8, aci=20)
    return S.cerceve() + g(out)


def kus_afis():
    kenar = g(kus(36, 240, 0.75) + tuy(72, 242, 0.7) + kus(106, 240, 0.75, renk='#3D7FE0', ayna=True)
              + tuy(140, 242, 0.7, renk='#F5C518', aci=30) + kus(176, 240, 0.75, renk='#3BA55C', ayna=True))
    ust = g(yemlik(30, 34, 0.7) + yemlik(181, 34, 0.7))
    return afis_kalibi(kenar, ust)


def kus_kolaj():
    out = kes_kutusu(14, 40, 60, 112) + kus_evi(44, 146, 1.4, True)
    out += kes_kutusu(80, 40, 116, 54) + dal(88, 72, 188, 62, True) + kus(128, 58, 0.9, renkli=True)
    out += kes_kutusu(80, 98, 56, 54) + yuva(108, 128, 1.3, True)
    out += kes_kutusu(140, 98, 56, 54) + yemlik(168, 128, 1.4, True)
    for i, fn in enumerate((lambda x: kus(x + 21, 188, 0.8, '#E5484D', True), lambda x: tuy(x + 21, 186, 1.0, renkli=True),
                            lambda x: kus(x + 21, 188, 0.8, '#3D7FE0', True, ayna=True),
                            lambda x: tuy(x + 21, 186, 1.0, '#F5C518', True, 25))):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 54) + fn(x)
    for i, fn in enumerate((lambda x: gunes(x + 21, 246, 11, True), lambda x: bulut(x + 21, 246, 28, 11, renkli=True),
                            lambda x: kus(x + 21, 250, 0.8, '#3BA55C', True),
                            lambda x: kus(x + 21, 250, 0.8, '#F28C28', True, ayna=True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 218, 42, 56) + fn(x)
    return g(out, kal=0.6)


def kus_odev():
    return odev_kalibi(g(kus(168, 78, 0.7) + tuy(150, 76, 0.5), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['kus-gunu'] = {'boyama': kus_boyama, 'afis': kus_afis, 'kolaj': kus_kolaj, 'odev': kus_odev}
