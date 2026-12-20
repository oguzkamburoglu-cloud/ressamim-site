"""Özel gün kâğıtları, 3. bölüm (20 Aralık 2026, günlük kütüphane eklemesi):
- Çin Bahar Bayramı (Ay Yeni Yılı, 6 Şubat 2027; Keçi yılı).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; bayrak, bina, çiçek ve simgeler. Kâğıtlar dilsizdir.
Dinî simge yok: fener, erik çiçeği, kırmızı zarf, Çin düğümü, havai fişek ve yılın hayvanı keçi.
"""
import math

import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import K, g, dol, cicek5, flama_dizisi, kes_kutusu, afis_kalibi
from ozel_gun_cizim2 import havai_fisek, odev_kalibi

KIRMIZI = '#D7261E'
ALTIN = '#F5C518'


def cin_feneri(cx, cy, s, renkli=False):
    """Yuvarlak kırmızı Çin feneri: üstte ip ve kapak, dilimli gövde, altta püskül."""
    out = (f'<path d="M{f(cx)},{f(cy - 20 * s)} L{f(cx)},{f(cy - 13 * s)}" fill="none"/>'
           f'<rect x="{f(cx - 6 * s)}" y="{f(cy - 13 * s)}" width="{f(12 * s)}" height="{f(3 * s)}" rx="{f(0.8 * s)}"{dol(ALTIN, renkli)}/>'
           f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(13 * s)}" ry="{f(11 * s)}"{dol(KIRMIZI, renkli)}/>'
           f'<rect x="{f(cx - 6 * s)}" y="{f(cy + 10 * s)}" width="{f(12 * s)}" height="{f(3 * s)}" rx="{f(0.8 * s)}"{dol(ALTIN, renkli)}/>')
    for k in (-8, -3.5, 3.5, 8):
        out += (f'<path d="M{f(cx + k * 0.55 * s)},{f(cy - 10.5 * s)} Q{f(cx + k * 1.55 * s)},{f(cy)} '
                f'{f(cx + k * 0.55 * s)},{f(cy + 10.5 * s)}" fill="none" stroke-width="0.5"/>')
    for k in (-2, 0, 2):
        out += f'<path d="M{f(cx + k * s)},{f(cy + 13 * s)} L{f(cx + k * 1.4 * s)},{f(cy + 21 * s)}" fill="none" stroke-width="0.7"{"" if not renkli else f" stroke={chr(34)}{KIRMIZI}{chr(34)}"}/>'
    return out


def erik_dali(x0, y0, s, renkli=False, ayna=False):
    """Erik çiçekli dal: kıvrık dal, beş yapraklı pembe çiçekler, tomurcuklar."""
    k = -1 if ayna else 1
    d = (f'<path d="M{f(x0)},{f(y0)} C{f(x0 + k * 20 * s)},{f(y0 - 6 * s)} {f(x0 + k * 30 * s)},{f(y0 - 22 * s)} '
         f'{f(x0 + k * 52 * s)},{f(y0 - 28 * s)} M{f(x0 + k * 24 * s)},{f(y0 - 11 * s)} C{f(x0 + k * 30 * s)},{f(y0 + 2 * s)} '
         f'{f(x0 + k * 40 * s)},{f(y0 + 4 * s)} {f(x0 + k * 48 * s)},{f(y0 + 2 * s)}" fill="none" stroke-width="{f(1.8 * s)}"'
         f'{" stroke=" + chr(34) + "#6B3E1F" + chr(34) if renkli else ""}/>')
    for (dx, dy, r) in ((14, -4, 0.55), (30, -20, 0.62), (46, -27, 0.5), (38, 3, 0.55), (52, -30, 0.35)):
        d += cicek5(x0 + k * dx * s, y0 + dy * s, r * s, '#F7A1C4', ALTIN, renkli)
    for (dx, dy) in ((22, -14), (44, 1)):
        d += f'<circle cx="{f(x0 + k * dx * s)}" cy="{f(y0 + dy * s)}" r="{f(1.6 * s)}"{dol("#E5487A", renkli)}/>'
    return d


def kirmizi_zarf(cx, cy, s, renkli=False):
    """Kırmızı zarf (yazısız): kapaklı dikdörtgen, ortada altın daire."""
    w, h = 22 * s, 32 * s
    x, y = cx - w / 2, cy - h / 2
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(1.5 * s)}"{dol(KIRMIZI, renkli)}/>'
            f'<path d="M{f(x)},{f(y + 2 * s)} L{f(cx)},{f(y + 11 * s)} L{f(x + w)},{f(y + 2 * s)}" fill="none"/>'
            f'<circle cx="{f(cx)}" cy="{f(y + 11 * s)}" r="{f(3.2 * s)}"{dol(ALTIN, renkli)}/>'
            f'<circle cx="{f(cx)}" cy="{f(cy + 6 * s)}" r="{f(5 * s)}" fill="none" stroke-width="0.6"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy + 6 * s)}" r="{f(2.2 * s)}" fill="none" stroke-width="0.6"/>')


def cin_dugumu(cx, cy, s, renkli=False):
    """Çin düğümü: döndürülmüş kare örgü, üstte ilmek, altta püskül."""
    out = f'<path d="M{f(cx)},{f(cy - 20 * s)} L{f(cx)},{f(cy - 13 * s)}" fill="none"/>'
    out += (f'<path d="M{f(cx)},{f(cy - 13 * s)} L{f(cx + 12 * s)},{f(cy)} L{f(cx)},{f(cy + 13 * s)} '
            f'L{f(cx - 12 * s)},{f(cy)} Z"{dol(KIRMIZI, renkli)}/>')
    for t in (-0.5, 0, 0.5):
        out += (f'<path d="M{f(cx - 6 * s + t * 12 * s)},{f(cy - 6.5 * s - t * 13 * s + t * 13 * s)} '
                f'L{f(cx + 6 * s + t * 12 * s)},{f(cy + 6.5 * s)}" fill="none" stroke-width="0.4"/>')
    for k in (-1, 1):
        out += f'<circle cx="{f(cx + k * 14 * s)}" cy="{f(cy)}" r="{f(2.4 * s)}"{dol(KIRMIZI, renkli)}/>'
        out += f'<circle cx="{f(cx)}" cy="{f(cy + k * 15 * s)}" r="{f(1.8 * s)}"{dol(KIRMIZI, renkli)}/>'
    for k in (-2, 0, 2):
        out += f'<path d="M{f(cx + k * 0.6 * s)},{f(cy + 17 * s)} L{f(cx + k * 1.3 * s)},{f(cy + 28 * s)}" fill="none" stroke-width="0.7"/>'
    return out


def keci(cx, taban, s, renkli=False):
    """Yılın hayvanı keçi (2027): yan duran, kıvrık boynuzlu, sakallı, sevimli keçi."""
    beyaz = '#F4EEE3'
    out = ''
    for dx in (-16, -9, 10, 17):
        out += f'<rect x="{f(cx + dx * s - 2.4 * s)}" y="{f(taban - 16 * s)}" width="{f(4.8 * s)}" height="{f(16 * s)}" rx="{f(1.5 * s)}"{dol(beyaz, renkli)}/>'
        out += f'<rect x="{f(cx + dx * s - 2.4 * s)}" y="{f(taban - 3 * s)}" width="{f(4.8 * s)}" height="{f(3 * s)}"{dol("#6B5B4B", renkli)}/>'
    out += (f'<path d="M{f(cx + 24 * s)},{f(taban - 30 * s)} L{f(cx + 31 * s)},{f(taban - 37 * s)} '
            f'L{f(cx + 27 * s)},{f(taban - 27 * s)} Z"{dol(beyaz, renkli)}/>')
    out += f'<ellipse cx="{f(cx)}" cy="{f(taban - 25 * s)}" rx="{f(26 * s)}" ry="{f(13 * s)}"{dol(beyaz, renkli)}/>'
    out += (f'<path d="M{f(cx - 18 * s)},{f(taban - 31 * s)} L{f(cx - 24 * s)},{f(taban - 44 * s)} '
            f'L{f(cx - 14 * s)},{f(taban - 36 * s)} Z"{dol(beyaz, renkli)}/>')
    hx, hy = cx - 28 * s, taban - 48 * s
    out += (f'<path d="M{f(hx - 2 * s)},{f(hy - 8 * s)} C{f(hx - 6 * s)},{f(hy - 20 * s)} {f(hx + 10 * s)},{f(hy - 24 * s)} '
            f'{f(hx + 12 * s)},{f(hy - 12 * s)} C{f(hx + 8 * s)},{f(hy - 18 * s)} {f(hx + 2 * s)},{f(hy - 16 * s)} '
            f'{f(hx + 4 * s)},{f(hy - 8 * s)} Z"{dol("#C9A26B", renkli)}/>')
    out += (f'<path d="M{f(hx - 8 * s)},{f(hy - 6 * s)} C{f(hx - 10 * s)},{f(hy - 14 * s)} {f(hx + 6 * s)},{f(hy - 14 * s)} '
            f'{f(hx + 8 * s)},{f(hy - 4 * s)} L{f(hx + 4 * s)},{f(hy + 10 * s)} C{f(hx + 2 * s)},{f(hy + 15 * s)} '
            f'{f(hx - 8 * s)},{f(hy + 15 * s)} {f(hx - 10 * s)},{f(hy + 9 * s)} Z"{dol(beyaz, renkli)}/>')
    out += (f'<ellipse cx="{f(hx + 11 * s)}" cy="{f(hy - 3 * s)}" rx="{f(6 * s)}" ry="{f(2.4 * s)}" '
            f'transform="rotate(20 {f(hx + 11 * s)} {f(hy - 3 * s)})"{dol(beyaz, renkli)}/>')
    out += (f'<path d="M{f(hx - 6 * s)},{f(hy + 13 * s)} L{f(hx - 4 * s)},{f(hy + 22 * s)} L{f(hx - 1 * s)},{f(hy + 13.5 * s)} Z"'
            f'{dol(beyaz, renkli)}/>')
    out += (f'<circle cx="{f(hx - 2 * s)}" cy="{f(hy - 1 * s)}" r="{f(1.3 * s)}" fill="#222" stroke="none"/>'
            f'<circle cx="{f(hx - 7.5 * s)}" cy="{f(hy + 9 * s)}" r="{f(0.7 * s)}" fill="#222" stroke="none"/>'
            f'<path d="M{f(hx - 9 * s)},{f(hy + 12 * s)} Q{f(hx - 6 * s)},{f(hy + 13.5 * s)} {f(hx - 3 * s)},{f(hy + 12 * s)}" '
            f'fill="none" stroke-width="0.6"/>')
    out += (f'<path d="M{f(hx + 3 * s)},{f(hy + 4 * s)} C{f(hx + 5 * s)},{f(hy + 8 * s)} {f(hx + 9 * s)},{f(hy + 11 * s)} '
            f'{f(cx - 18 * s)},{f(taban - 34 * s)}" fill="none" stroke-width="0.8"/>')
    return out


def fener_ipi(x0, x1, y, sarkma, ipler):
    """Üstte sarkan ip ve iplerden sarkan fenerler (x, boy)."""
    out = f'<path d="M{f(x0)},{f(y)} Q{f((x0 + x1) / 2)},{f(y + 2 * sarkma)} {f(x1)},{f(y)}" fill="none"/>'
    for x, boy, s in ipler:
        t = (x - x0) / (x1 - x0)
        yy = y + 2 * sarkma * 2 * t * (1 - t)
        out += f'<path d="M{f(x)},{f(yy)} L{f(x)},{f(yy + boy)}" fill="none" stroke-width="0.6"/>'
        out += cin_feneri(x, yy + boy + 20 * s, s)
    return out


# ---------------- Çin Bahar Bayramı ----------------

def cn_boyama():
    out = fener_ipi(16, 194, 40, 5, [(40, 2, 1.1), (80, 8, 0.95), (130, 8, 0.95), (170, 2, 1.1)])
    out += havai_fisek(105, 98, 14) + havai_fisek(34, 118, 10) + havai_fisek(178, 116, 10)
    out += keci(124, 248, 2.0)
    out += erik_dali(12, 244, 0.8) + cin_dugumu(28, 168, 0.95)
    out += '<path d="M14,248 L196,248" fill="none"/>'
    out += ''.join(f'<path d="M{x},{252} q4,-5 8,0" fill="none" stroke-width="0.7"/>' for x in (30, 60, 150, 176))
    return S.cerceve() + g(out)


def cn_afis():
    kenar = g(cin_feneri(36, 236, 0.8) + cin_feneri(174, 236, 0.8) + keci(110, 250, 0.7))
    ust = g(cicek5(30, 52, 0.9) + cicek5(180, 52, 0.9))
    return afis_kalibi(kenar, ust)


def cn_kolaj():
    out = kes_kutusu(14, 40, 104, 80) + keci(70, 116, 1.15, True)
    out += kes_kutusu(124, 40, 72, 80) + havai_fisek(160, 80, 26, ALTIN, True)
    for i in range(5):
        x = 14 + i * 36.5
        out += kes_kutusu(x, 126, 34, 46) + cin_feneri(x + 17, 150, 0.95, True)
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 178, 28, 38) + kirmizi_zarf(x + 14, 197, 0.92, True)
    for i in range(3):
        x = 14 + i * 61
        out += kes_kutusu(x, 222, 58, 34) + erik_dali(x + 3, 250, 0.98, True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 260, 42, 16) + flama_dizisi(x + 2, x + 40, 262, 1.5, [KIRMIZI, ALTIN] * 4, True, 7)
    return g(out, kal=0.6)


def cn_odev():
    return odev_kalibi(g(cin_feneri(176, 58, 0.55) + cicek5(34, 58, 0.7), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['cin-bahar-bayrami'] = {'boyama': cn_boyama, 'afis': cn_afis, 'kolaj': cn_kolaj, 'odev': cn_odev}
