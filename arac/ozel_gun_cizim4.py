"""Özel gün kâğıtları, 4. bölüm (21 Aralık 2026, günlük kütüphane eklemesi):
- Yeni Yıl (1 Ocak 2027).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Dinî simge yok: Noel ağacı, Noel Baba ve yıldız süsü kullanılmadı. Gece yarısını gösteren saat,
havai fişek, balon, konfeti, kar tanesi ve kutlayan çocuklar var.
"""
import math

import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, flama_dizisi, kes_kutusu, afis_kalibi
from ozel_gun_cizim2 import cocuk
from ozel_gun_cizim2 import havai_fisek, odev_kalibi, balon

ALTIN = '#F5C518'
GECE = '#1F3B73'
RENKLER = ['#E5484D', '#3D7FE0', '#3BA55C', '#F5A524', '#8E5BD6', '#F78DA7']


def saat(cx, cy, R, renkli=False):
    """Gece yarısını gösteren duvar saati: iki akrep-yelkovan da 12'de, rakam yerine çizgiler."""
    out = (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R * 1.12)}"{dol("#B07A3B", renkli)}/>'
           f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#FFF8E6", renkli)}/>')
    for i in range(12):
        a = math.radians(i * 30 - 90)
        r1 = R * (0.78 if i % 3 == 0 else 0.86)
        out += (f'<path d="M{f(cx + r1 * math.cos(a))},{f(cy + r1 * math.sin(a))} L{f(cx + R * 0.94 * math.cos(a))},'
                f'{f(cy + R * 0.94 * math.sin(a))}" fill="none" stroke-width="{0.9 if i % 3 == 0 else 0.5}"/>')
    out += (f'<path d="M{f(cx)},{f(cy)} L{f(cx)},{f(cy - R * 0.5)}" fill="none" stroke-width="1.8"/>'
            f'<path d="M{f(cx)},{f(cy)} L{f(cx)},{f(cy - R * 0.72)}" fill="none" stroke-width="1"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R * 0.06)}"{dol("#222", renkli)}/>')
    return out


def kar_tanesi(cx, cy, R):
    out = ''
    for i in range(6):
        a = math.radians(i * 60)
        x2, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        out += f'<path d="M{f(cx)},{f(cy)} L{f(x2)},{f(y2)}" fill="none" stroke-width="0.6"/>'
        for k in (-1, 1):
            b = a + k * math.radians(35)
            mx, my = cx + R * 0.6 * math.cos(a), cy + R * 0.6 * math.sin(a)
            out += (f'<path d="M{f(mx)},{f(my)} L{f(mx + R * 0.3 * math.cos(b))},{f(my + R * 0.3 * math.sin(b))}" '
                    f'fill="none" stroke-width="0.5"/>')
    return out


def konfeti(x0, y0, x1, y1, n, tohum, renkli=False):
    import random
    r = random.Random(tohum)
    out = ''
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        a = r.uniform(0, 180)
        renk = RENKLER[i % len(RENKLER)]
        if i % 3 == 0:
            out += f'<circle cx="{f(x)}" cy="{f(y)}" r="1.2"{dol(renk, renkli)}/>'
        else:
            out += (f'<rect x="{f(x - 1.6)}" y="{f(y - 0.7)}" width="3.2" height="1.4" '
                    f'transform="rotate({f(a)} {f(x)} {f(y)})"{dol(renk, renkli)}/>')
    return out


def parti_sapkasi(cx, taban, s, renk='#3D7FE0', renkli=False):
    return (f'<path d="M{f(cx - 7 * s)},{f(taban)} L{f(cx)},{f(taban - 18 * s)} L{f(cx + 7 * s)},{f(taban)} Z"{dol(renk, renkli)}/>'
            f'<path d="M{f(cx - 4.5 * s)},{f(taban - 6 * s)} L{f(cx + 4.5 * s)},{f(taban - 6 * s)} M{f(cx - 2.2 * s)},'
            f'{f(taban - 12 * s)} L{f(cx + 2.2 * s)},{f(taban - 12 * s)}" fill="none" stroke-width="0.5"/>'
            f'<circle cx="{f(cx)}" cy="{f(taban - 19.5 * s)}" r="{f(2 * s)}"{dol(ALTIN, renkli)}/>')


def kutlayan_cocuk(cx, taban, s, kiz, renk, renkli=False):
    return cocuk(cx, taban, s, kiz, renk, renkli) + parti_sapkasi(cx, taban - 40 * s, 0.55 * s, renk, renkli)


def ny_boyama():
    out = saat(105, 92, 30)
    out += havai_fisek(40, 70, 18) + havai_fisek(170, 66, 16) + havai_fisek(160, 128, 10) + havai_fisek(48, 130, 9)
    out += flama_dizisi(16, 194, 40, 6, [None] * 12)
    out += kar_tanesi(26, 160, 6) + kar_tanesi(184, 160, 6) + kar_tanesi(104, 150, 4)
    out += balon(30, 196, 1.3) + balon(46, 190, 1.1) + balon(178, 192, 1.3)
    out += kutlayan_cocuk(78, 250, 1.35, False, None) + kutlayan_cocuk(132, 250, 1.35, True, None)
    out += '<path d="M14,250 L196,250" fill="none"/>'
    out += ''.join(f'<rect x="{x}" y="{y}" width="3" height="1.4" transform="rotate({a} {x} {y})"/>'
                   for x, y, a in ((60, 160, 20), (150, 170, -30), (96, 178, 45), (118, 200, 10), (70, 206, -20)))
    return S.cerceve() + g(out)


def ny_afis():
    kenar = g(balon(34, 226, 1.1) + balon(48, 222, 0.9) + balon(176, 226, 1.1) + balon(162, 222, 0.9)
              + saat(105, 238, 9))
    ust = g(havai_fisek(30, 52, 6) + havai_fisek(181, 52, 6))
    return afis_kalibi(kenar, ust)


def ny_kolaj():
    out = kes_kutusu(14, 40, 86, 84) + saat(57, 82, 32, True)
    out += kes_kutusu(106, 40, 90, 84)
    out += (f'<rect x="108" y="42" width="86" height="80" rx="2" fill="{GECE}"/>'
            + havai_fisek(130, 70, 14, ALTIN, True) + havai_fisek(170, 64, 12, '#F78DA7', True)
            + havai_fisek(156, 100, 10, '#5FD3F3', True))
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 130, 28, 50) + balon(x + 14, 146, 1.05, RENKLER[i], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 186, 42, 50) + kutlayan_cocuk(x + 21, 232, 1.0, i % 2 == 1, RENKLER[(i * 2 + 1) % 6], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 242, 42, 34)
        if i < 2:
            out += flama_dizisi(x + 2, x + 40, 246, 2, RENKLER[i:] + RENKLER[:i], True, 9)
        else:
            out += konfeti(x + 3, 245, x + 39, 273, 26, i, True)
    return g(out, kal=0.6)


def ny_odev():
    return odev_kalibi(g(saat(176, 58, 9) + havai_fisek(34, 58, 8), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['yeni-yil'] = {'boyama': ny_boyama, 'afis': ny_afis, 'kolaj': ny_kolaj, 'odev': ny_odev}
