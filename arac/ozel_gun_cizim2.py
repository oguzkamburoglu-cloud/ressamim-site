"""Özel gün kâğıtları, 2. bölüm (17 Aralık 2026):
- Her güne 4. kâğıt: "çiz ve yaz" ödev kâğıdı (üstte resim alanı, altta ilkokul yazı çizgileri).
- Türkiye'nin okul günleri: 12 Mart İstiklal Marşı, 23 Nisan, 29 Ekim, 24 Kasım Öğretmenler Günü.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; bayrak, bina, çiçek ve simgeler. Kâğıtlar dilsizdir.
"""
import math

import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import (K, g, dol, poly, hilal, yildiz5, kalp, cicek5, nilufer, ucurtma, guvercin, flama_dizisi,
                            gunes, bayrak_pk, bayrak_in, direk, kes_kutusu, afis_kalibi)

KIRMIZI = '#E30A17'


# ---------------- Ödev kâğıdı ----------------

def isaret_odev():
    Y = 21
    resim = (f'<rect x="82" y="{Y - 9}" width="20" height="12" rx="1.5" fill="#DCEBFA" stroke="{K}" stroke-width="0.5"/>'
             f'<circle cx="88" cy="{Y - 4}" r="2.2" fill="#F5C518" stroke="{K}" stroke-width="0.3"/>'
             f'<path d="M84,{Y + 1} l5,-4 l4,3 l3,-2 l4,3" fill="none" stroke="#3BA55C" stroke-width="0.6"/>')
    cizgi = ''.join(f'<path d="M82,{Y + y} L102,{Y + y}" stroke="#888" stroke-width="0.5"/>' for y in (6, 9))
    return resim + cizgi + S.kalem(110, Y + 7, 0.9)


def odev_kalibi(amblem):
    """Üstte resim çerçevesi (köşede günün küçük simgesi), altta 7 sıra yazı kılavuzu."""
    alan = '<rect x="20" y="40" width="170" height="136" rx="6" fill="#fff" stroke="#222" stroke-width="1.2"/>'
    sira = ''
    for y in range(186, 275, 13):
        sira += (f'<path d="M22,{y} L188,{y}" stroke="#9a9a9a" stroke-width="0.5"/>'
                 f'<path d="M22,{y + 4.5} L188,{y + 4.5}" stroke="#c4c4c4" stroke-width="0.4" stroke-dasharray="1.6 1.4"/>'
                 f'<path d="M22,{y + 9} L188,{y + 9}" stroke="#9a9a9a" stroke-width="0.5"/>')
    return alan + sira + amblem


# ---------------- Türkiye simgeleri ----------------

def bayrak_tr(x, y, w, renkli=False):
    """Türk bayrağı (3:2): kırmızı zemin, beyaz ay ve yıldız."""
    h = w * 2 / 3
    G = h
    out = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{dol(KIRMIZI, renkli)}/>'
    cx, cy = x + 0.5 * G, y + h / 2
    out += hilal(cx, cy, 0.25 * G, 0.2 * G, 0.0625 * G, 0, '#fff', renkli)
    out += yildiz5(cx + 0.0625 * G + 0.2 * G + 0.04 * G + 0.125 * G * 0.9, cy, 0.125 * G, '#fff', renkli, aci=180)
    return out


def birinci_meclis(cx, taban, s):
    """Ankara Ulus'taki ilk Meclis binasının sade çizimi: iki katlı taş bina, ortada çıkıntılı giriş."""
    w, h = 120 * s, 46 * s
    out = f'<rect x="{f(cx - w / 2)}" y="{f(taban - h)}" width="{f(w)}" height="{f(h)}"/>'
    out += (f'<path d="M{f(cx - w / 2 - 4 * s)},{f(taban - h)} L{f(cx - w / 2 + 10 * s)},{f(taban - h - 12 * s)} '
            f'L{f(cx + w / 2 - 10 * s)},{f(taban - h - 12 * s)} L{f(cx + w / 2 + 4 * s)},{f(taban - h)} Z"/>')
    # orta giriş bölümü
    gw = 30 * s
    out += f'<rect x="{f(cx - gw / 2)}" y="{f(taban - h - 6 * s)}" width="{f(gw)}" height="{f(h + 6 * s)}"/>'
    out += (f'<path d="M{f(cx - gw / 2 - 3 * s)},{f(taban - h - 6 * s)} L{f(cx)},{f(taban - h - 18 * s)} '
            f'L{f(cx + gw / 2 + 3 * s)},{f(taban - h - 6 * s)} Z"/>')
    out += (f'<path d="M{f(cx - 7 * s)},{f(taban)} L{f(cx - 7 * s)},{f(taban - 16 * s)} A{f(7 * s)},{f(7 * s)} 0 0 1 '
            f'{f(cx + 7 * s)},{f(taban - 16 * s)} L{f(cx + 7 * s)},{f(taban)} Z"/>')
    # pencereler (alt kat kemerli, üst kat dikdörtgen)
    for k in (-1, 1):
        for i in range(3):
            px = cx + k * (gw / 2 + 8 * s + i * 13 * s) - 4 * s
            out += f'<rect x="{f(px)}" y="{f(taban - h + 6 * s)}" width="{f(8 * s)}" height="{f(11 * s)}" rx="{f(0.8 * s)}"/>'
            out += (f'<path d="M{f(px)},{f(taban - 6 * s)} L{f(px)},{f(taban - 16 * s)} A{f(4 * s)},{f(4 * s)} 0 0 1 '
                    f'{f(px + 8 * s)},{f(taban - 16 * s)} L{f(px + 8 * s)},{f(taban - 6 * s)} Z"/>')
    out += f'<path d="M{f(cx - w / 2)},{f(taban - h / 2 + 2 * s)} L{f(cx + w / 2)},{f(taban - h / 2 + 2 * s)}" fill="none"/>'
    out += f'<rect x="{f(cx - w / 2 - 6 * s)}" y="{f(taban)}" width="{f(w + 12 * s)}" height="{f(4 * s)}"/>'
    return out


def cocuk(cx, taban, s, kiz=False, renk=None, renkli=False, kol=True):
    """Sade çocuk: yuvarlak baş, elbise ya da tişört-pantolon, iki yana açık kollar."""
    out = ''
    if kol:
        out += f'<path d="M{f(cx - 7 * s)},{f(taban - 24 * s)} L{f(cx - 15 * s)},{f(taban - 17 * s)} M{f(cx + 7 * s)},{f(taban - 24 * s)} L{f(cx + 15 * s)},{f(taban - 17 * s)}" fill="none" stroke-width="1.6"/>'
    out += (f'<path d="M{f(cx - 3 * s)},{f(taban - 10 * s)} L{f(cx - 3 * s)},{f(taban)} M{f(cx + 3 * s)},{f(taban - 10 * s)} '
            f'L{f(cx + 3 * s)},{f(taban)}" fill="none" stroke-width="1.6"/>')
    if kiz:
        out += (f'<path d="M{f(cx - 5 * s)},{f(taban - 28 * s)} L{f(cx + 5 * s)},{f(taban - 28 * s)} L{f(cx + 10 * s)},'
                f'{f(taban - 9 * s)} L{f(cx - 10 * s)},{f(taban - 9 * s)} Z"{dol(renk or "#F78DA7", renkli)}/>')
    else:
        out += (f'<rect x="{f(cx - 6.5 * s)}" y="{f(taban - 28 * s)}" width="{f(13 * s)}" height="{f(15 * s)}" rx="{f(2 * s)}"'
                f'{dol(renk or "#3D7FE0", renkli)}/>'
                f'<rect x="{f(cx - 5.5 * s)}" y="{f(taban - 14 * s)}" width="{f(11 * s)}" height="{f(6 * s)}"{dol("#2C3E66", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 34 * s)}" r="{f(6.5 * s)}"{dol("#F1C27D", renkli)}/>'
    if kiz:
        out += (f'<circle cx="{f(cx - 7 * s)}" cy="{f(taban - 37 * s)}" r="{f(2.6 * s)}"{dol("#6B3E1F", renkli)}/>'
                f'<circle cx="{f(cx + 7 * s)}" cy="{f(taban - 37 * s)}" r="{f(2.6 * s)}"{dol("#6B3E1F", renkli)}/>')
    out += (f'<circle cx="{f(cx - 2.2 * s)}" cy="{f(taban - 35 * s)}" r="{f(0.7 * s)}" fill="#222" stroke="none"/>'
            f'<circle cx="{f(cx + 2.2 * s)}" cy="{f(taban - 35 * s)}" r="{f(0.7 * s)}" fill="#222" stroke="none"/>'
            f'<path d="M{f(cx - 2.4 * s)},{f(taban - 32 * s)} Q{f(cx)},{f(taban - 30 * s)} {f(cx + 2.4 * s)},{f(taban - 32 * s)}" '
            f'fill="none" stroke-width="0.6"/>')
    return out


def balon(cx, cy, s, renk='#E5484D', renkli=False):
    return (f'<path d="M{f(cx)},{f(cy + 11 * s)} C{f(cx + 2 * s)},{f(cy + 18 * s)} {f(cx - 3 * s)},{f(cy + 24 * s)} '
            f'{f(cx)},{f(cy + 32 * s)}" fill="none" stroke-width="0.6"/>'
            f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(8 * s)}" ry="{f(10 * s)}"{dol(renk, renkli)}/>'
            f'<path d="M{f(cx - 1.6 * s)},{f(cy + 11.5 * s)} L{f(cx + 1.6 * s)},{f(cy + 11.5 * s)} L{f(cx)},{f(cy + 9.6 * s)} Z"'
            f'{dol(renk, renkli)}/>')


def fener(cx, cy, s, renkli=False):
    """Fener alayı feneri: ipli, kaburgalı kâğıt fener, üstünde ay yıldız."""
    out = (f'<path d="M{f(cx)},{f(cy - 22 * s)} L{f(cx)},{f(cy - 15 * s)}" fill="none"/>'
           f'<rect x="{f(cx - 5 * s)}" y="{f(cy - 15 * s)}" width="{f(10 * s)}" height="{f(3 * s)}" rx="{f(0.8 * s)}"/>'
           f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(11 * s)}" ry="{f(13 * s)}"{dol(KIRMIZI, renkli)}/>'
           f'<rect x="{f(cx - 5 * s)}" y="{f(cy + 12 * s)}" width="{f(10 * s)}" height="{f(3 * s)}" rx="{f(0.8 * s)}"/>')
    out += ''.join(f'<path d="M{f(cx + k * s)},{f(cy - 12.5 * s)} Q{f(cx + k * 1.9 * s)},{f(cy)} {f(cx + k * s)},{f(cy + 12.5 * s)}" '
                   f'fill="none" stroke-width="0.5"/>' for k in (-6, 6))
    out += hilal(cx - 1 * s, cy, 4 * s, 3.2 * s, 1 * s, 0, '#fff', renkli) + yildiz5(cx + 3.6 * s, cy, 1.8 * s, '#fff', renkli, 180)
    return out


def havai_fisek(cx, cy, R, renk='#F5C518', renkli=False):
    out = ''
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = cx + R * 0.35 * math.cos(a), cy + R * 0.35 * math.sin(a)
        x2, y2 = cx + R * math.cos(a), cy + R * math.sin(a)
        out += f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" fill="none" stroke-width="0.9"/>'
        out += f'<circle cx="{f(x2 + 2 * math.cos(a))}" cy="{f(y2 + 2 * math.sin(a))}" r="1.1"{dol(renk, renkli)}/>'
    return out


def lale(cx, taban, s, renk='#E5484D', renkli=False):
    return (f'<path d="M{f(cx)},{f(taban)} L{f(cx)},{f(taban - 22 * s)}" fill="none" stroke-width="1"/>'
            f'<ellipse cx="{f(cx - 4 * s)}" cy="{f(taban - 8 * s)}" rx="{f(2.4 * s)}" ry="{f(7 * s)}" transform="rotate(-25 {f(cx - 4 * s)} {f(taban - 8 * s)})"{dol("#3BA55C", renkli)}/>'
            f'<path d="M{f(cx - 6 * s)},{f(taban - 22 * s)} L{f(cx - 7 * s)},{f(taban - 34 * s)} L{f(cx - 3 * s)},{f(taban - 30 * s)} '
            f'L{f(cx)},{f(taban - 36 * s)} L{f(cx + 3 * s)},{f(taban - 30 * s)} L{f(cx + 7 * s)},{f(taban - 34 * s)} '
            f'L{f(cx + 6 * s)},{f(taban - 22 * s)} Q{f(cx)},{f(taban - 18 * s)} {f(cx - 6 * s)},{f(taban - 22 * s)} Z"{dol(renk, renkli)}/>')


def kitap_acik(cx, cy, s, renkli=False, cizgili=True):
    out = (f'<path d="M{f(cx)},{f(cy - 14 * s)} C{f(cx - 10 * s)},{f(cy - 18 * s)} {f(cx - 22 * s)},{f(cy - 16 * s)} '
           f'{f(cx - 28 * s)},{f(cy - 13 * s)} L{f(cx - 28 * s)},{f(cy + 14 * s)} C{f(cx - 22 * s)},{f(cy + 11 * s)} '
           f'{f(cx - 10 * s)},{f(cy + 10 * s)} {f(cx)},{f(cy + 14 * s)} Z"{dol("#FFF8E7", renkli)}/>'
           f'<path d="M{f(cx)},{f(cy - 14 * s)} C{f(cx + 10 * s)},{f(cy - 18 * s)} {f(cx + 22 * s)},{f(cy - 16 * s)} '
           f'{f(cx + 28 * s)},{f(cy - 13 * s)} L{f(cx + 28 * s)},{f(cy + 14 * s)} C{f(cx + 22 * s)},{f(cy + 11 * s)} '
           f'{f(cx + 10 * s)},{f(cy + 10 * s)} {f(cx)},{f(cy + 14 * s)} Z"{dol("#FFF8E7", renkli)}/>')
    if cizgili:
        for k in range(4):
            yy = cy - 7 * s + k * 5 * s
            out += (f'<path d="M{f(cx - 23 * s)},{f(yy)} L{f(cx - 5 * s)},{f(yy)} M{f(cx + 5 * s)},{f(yy)} '
                    f'L{f(cx + 23 * s)},{f(yy)}" fill="none" stroke-width="0.4"/>')
    return out


def tuy_kalem(cx, cy, s, renkli=False):
    """Mürekkep hokkası ve tüy kalem."""
    out = (f'<path d="M{f(cx - 8 * s)},{f(cy)} L{f(cx + 8 * s)},{f(cy)} L{f(cx + 6 * s)},{f(cy - 10 * s)} '
           f'L{f(cx - 6 * s)},{f(cy - 10 * s)} Z"{dol("#2C3E66", renkli)}/>'
           f'<rect x="{f(cx - 4 * s)}" y="{f(cy - 13 * s)}" width="{f(8 * s)}" height="{f(3 * s)}"/>')
    out += (f'<path d="M{f(cx + 1 * s)},{f(cy - 12 * s)} C{f(cx + 6 * s)},{f(cy - 26 * s)} {f(cx + 14 * s)},{f(cy - 38 * s)} '
            f'{f(cx + 22 * s)},{f(cy - 44 * s)} C{f(cx + 20 * s)},{f(cy - 32 * s)} {f(cx + 12 * s)},{f(cy - 20 * s)} '
            f'{f(cx + 1 * s)},{f(cy - 12 * s)} Z"{dol("#fff", renkli)}/>'
            f'<path d="M{f(cx + 1 * s)},{f(cy - 12 * s)} L{f(cx + 18 * s)},{f(cy - 38 * s)}" fill="none" stroke-width="0.5"/>')
    return out


def kara_tahta(x, y, w, h, renkli=False):
    out = (f'<rect x="{f(x - 3)}" y="{f(y - 3)}" width="{f(w + 6)}" height="{f(h + 6)}" rx="2"{dol("#A0522D", renkli)}/>'
           f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"{dol("#2E5E3E", renkli)}/>'
           f'<rect x="{f(x + w * 0.1)}" y="{f(y + h)}" width="{f(w * 0.8)}" height="2.4"{dol("#A0522D", renkli)}/>')
    return out


def elma(cx, cy, s, renkli=False):
    return (f'<path d="M{f(cx)},{f(cy - 7 * s)} C{f(cx - 4 * s)},{f(cy - 11 * s)} {f(cx - 12 * s)},{f(cy - 9 * s)} '
            f'{f(cx - 12 * s)},{f(cy)} C{f(cx - 12 * s)},{f(cy + 9 * s)} {f(cx - 5 * s)},{f(cy + 12 * s)} {f(cx)},{f(cy + 9 * s)} '
            f'C{f(cx + 5 * s)},{f(cy + 12 * s)} {f(cx + 12 * s)},{f(cy + 9 * s)} {f(cx + 12 * s)},{f(cy)} '
            f'C{f(cx + 12 * s)},{f(cy - 9 * s)} {f(cx + 4 * s)},{f(cy - 11 * s)} {f(cx)},{f(cy - 7 * s)} Z"{dol("#E5484D", renkli)}/>'
            f'<path d="M{f(cx)},{f(cy - 7 * s)} L{f(cx + 1 * s)},{f(cy - 13 * s)}" fill="none"/>'
            f'<ellipse cx="{f(cx + 5 * s)}" cy="{f(cy - 12 * s)}" rx="{f(4 * s)}" ry="{f(2 * s)}" '
            f'transform="rotate(-20 {f(cx + 5 * s)} {f(cy - 12 * s)})"{dol("#3BA55C", renkli)}/>')


def kitap_yigini(cx, taban, s, renkli=False):
    renk = ['#3D7FE0', '#F5C518', '#3BA55C']
    out = ''
    for i, (w, rk) in enumerate(zip((44, 38, 42), renk)):
        y = taban - (i + 1) * 8 * s
        dx = (i % 2) * 3 * s
        out += (f'<rect x="{f(cx - w * s / 2 + dx)}" y="{f(y)}" width="{f(w * s)}" height="{f(8 * s)}" rx="{f(1.2 * s)}"{dol(rk, renkli)}/>'
                f'<path d="M{f(cx + w * s / 2 + dx - 5 * s)},{f(y + 1.5 * s)} L{f(cx + w * s / 2 + dx - 5 * s)},{f(y + 6.5 * s)}" fill="none" stroke-width="0.5"/>')
    return out


def buket(cx, taban, s, renkli=False):
    out = ''
    for dx, uc in ((-10, -38), (-4, -44), (3, -42), (9, -36)):
        out += f'<path d="M{f(cx)},{f(taban - 6 * s)} L{f(cx + dx * s)},{f(taban + uc * s + 6 * s)}" fill="none"/>'
    out += cicek5(cx - 10 * s, taban - 36 * s, 1.4 * s, '#F78DA7', '#F5C518', renkli)
    out += cicek5(cx - 3 * s, taban - 44 * s, 1.5 * s, '#fff', '#F5C518', renkli)
    out += cicek5(cx + 4 * s, taban - 38 * s, 1.3 * s, '#8E5BD0', '#F5C518', renkli)
    out += lale(cx + 10 * s, taban - 8 * s, 0.9 * s, '#E5484D', renkli)
    out += (f'<path d="M{f(cx - 10 * s)},{f(taban - 20 * s)} L{f(cx + 10 * s)},{f(taban - 20 * s)} L{f(cx + 4 * s)},{f(taban)} '
            f'L{f(cx - 4 * s)},{f(taban)} Z"{dol("#F6E2B3", renkli)}/>'
            f'<path d="M{f(cx)},{f(taban - 14 * s)} l-6,-3 l0,6 Z M{f(cx)},{f(taban - 14 * s)} l6,-3 l0,6 Z"{dol("#E5484D", renkli)}/>')
    return out


# ---------------- 12 Mart: İstiklal Marşı'nın Kabulü ----------------

def im_boyama():
    out = direk(54, 54, 238) + bayrak_tr(54, 56, 92)
    out += '<path d="M14,252 L196,252" fill="none"/>'
    out += kitap_acik(132, 214, 1.4) + tuy_kalem(26, 250, 1.1)
    for x in (172, 188):
        out += lale(x, 252, 1.0)
    out += gunes(176, 54, 9)
    return S.cerceve() + g(out)


def im_afis():
    kenar = g(bayrak_tr(26, 228, 26) + bayrak_tr(158, 228, 26) + kitap_acik(105, 240, 0.7))
    ust = g(yildiz5(30, 52, 5) + yildiz5(180, 52, 5))
    return afis_kalibi(kenar, ust)


def im_kolaj():
    out = kes_kutusu(14, 40, 104, 74) + bayrak_tr(18, 44, 96, True)
    out += kes_kutusu(124, 40, 72, 74) + kitap_acik(160, 77, 1.1, True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 120, 42, 32) + bayrak_tr(x + 3, 123, 36, True)
    for i in range(2):
        out += kes_kutusu(14 + i * 52, 158, 48, 62) + tuy_kalem(30 + i * 52, 214, 1.0, True)
    for i in range(4):
        x = 122 + (i % 2) * 38
        y = 158 + (i // 2) * 32
        out += kes_kutusu(x - 4, y, 34, 30) + yildiz5(x + 13, y + 15, 12, '#fff').replace('/>', f' fill="{KIRMIZI}"/>')
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 226, 28, 48) + lale(x + 14, 270, 1.05, ['#E5484D', '#F5C518', '#F78DA7'][i % 3], True)
    return g(out, kal=0.6)


def im_odev():
    return odev_kalibi(g(bayrak_tr(160, 46, 22) + tuy_kalem(36, 68, 0.6), kal=0.8))


# ---------------- 23 Nisan: Ulusal Egemenlik ve Çocuk Bayramı ----------------

def n23_boyama():
    out = birinci_meclis(105, 160, 1.25)
    out += direk(105, 76, 116) + bayrak_tr(105, 76, 30)
    out += '<path d="M14,252 L196,252" fill="none"/>'
    xs = (28, 54, 80, 106, 132, 158, 182)
    for i, x in enumerate(xs):
        out += cocuk(x, 250, 1.05, kiz=bool(i % 2), kol=False)
    for a, b in zip(xs, xs[1:]):
        out += f'<path d="M{a + 7},{250 - 22} Q{(a + b) / 2},{250 - 14} {b - 7},{250 - 22}" fill="none" stroke-width="1.6"/>'
    out += ucurtma(34, 64, 0.9, aci=-12) + balon(182, 54, 1.0) + balon(164, 60, 0.85)
    out += gunes(70, 52, 7)
    return S.cerceve() + g(out)


def n23_afis():
    kenar = g(cocuk(36, 250, 0.8, False) + cocuk(174, 250, 0.8, True) + bayrak_tr(92, 228, 26))
    ust = g(balon(30, 48, 0.45) + balon(180, 48, 0.45))
    return afis_kalibi(kenar, ust)


def n23_kolaj():
    out = kes_kutusu(14, 40, 104, 74) + bayrak_tr(18, 44, 96, True)
    out += kes_kutusu(124, 40, 72, 74) + ucurtma(160, 70, 1.25, '#3D7FE0', '#F5C518', True)
    renk = ['#E5484D', '#3D7FE0', '#3BA55C', '#8E5BD0', '#F5A623', '#F78DA7']
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 120, 28, 50) + cocuk(x + 14, 166, 0.9, kiz=bool(i % 2), renk=renk[i], renkli=True)
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 176, 28, 48) + balon(x + 14, 190, 1.0, renk[(i + 2) % 6], True)
    out += kes_kutusu(14, 230, 182, 44) + flama_dizisi(18, 192, 236, 6, [KIRMIZI, '#fff'] * 7, True, 16)
    return g(out, kal=0.6)


def n23_odev():
    return odev_kalibi(g(balon(172, 58, 0.6) + balon(182, 62, 0.5, '#3D7FE0') + ucurtma(36, 60, 0.45), kal=0.8))


# ---------------- 29 Ekim: Cumhuriyet Bayramı ----------------

def c29_boyama():
    out = '<path d="M14,252 L196,252" fill="none"/>'
    out += direk(105, 70, 252) + bayrak_tr(105, 72, 70)
    out += flama_dizisi(16, 194, 160, 8, [None] * 14)
    out += havai_fisek(40, 70, 20) + havai_fisek(174, 128, 14) + havai_fisek(60, 120, 11)
    for x in (34, 70, 140, 176):
        out += fener(x, 210, 1.1)
        out += f'<path d="M{x},{210 + 16} L{x},{250}" fill="none" stroke-width="1.4"/>'
    return S.cerceve() + g(out)


def c29_afis():
    kenar = g(fener(34, 238, 0.8) + fener(176, 238, 0.8) + bayrak_tr(90, 228, 30))
    ust = g(yildiz5(30, 52, 5) + yildiz5(180, 52, 5))
    return afis_kalibi(kenar, ust)


def c29_kolaj():
    out = kes_kutusu(14, 40, 104, 74) + bayrak_tr(18, 44, 96, True)
    out += kes_kutusu(124, 40, 72, 74) + havai_fisek(160, 77, 28, '#F5C518', True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 120, 42, 32) + bayrak_tr(x + 3, 123, 36, True)
    for i in range(5):
        x = 14 + i * 36.5
        out += kes_kutusu(x, 158, 34, 48) + fener(x + 17, 184, 1.05, True)
    out += kes_kutusu(14, 212, 182, 30) + flama_dizisi(18, 192, 216, 3, [KIRMIZI, '#fff'] * 7, True, 18)
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 248, 28, 26) + yildiz5(x + 14, 261, 11, '#fff').replace('/>', f' fill="{["#F5C518", KIRMIZI][i % 2]}"/>')
    return g(out, kal=0.6)


def c29_odev():
    return odev_kalibi(g(bayrak_tr(160, 46, 22) + fener(36, 64, 0.55), kal=0.8))


# ---------------- 24 Kasım: Öğretmenler Günü ----------------

def og_boyama():
    out = kara_tahta(30, 56, 150, 78)
    out += gunes(62, 86, 9) + kalp(105, 92, 2.2) + yildiz5(150, 90, 12)
    out += '<path d="M40,124 q10,-8 20,0 t20,0 t20,0 t20,0 t20,0 t20,0" fill="none"/>'
    out += '<rect x="20" y="196" width="170" height="8" rx="2"/><path d="M30,204 L30,252 M180,204 L180,252" fill="none" stroke-width="2"/>'
    out += kitap_yigini(56, 196, 1.0) + elma(108, 186, 0.95) + buket(152, 196, 1.0)
    out += S.kalem(80, 260, 2.2, aci=-10).replace('scale(2.2)', 'scale(2.2)')
    out += '<path d="M14,262 L196,262" fill="none"/>'
    return S.cerceve() + g(out)


def og_afis():
    kenar = g(elma(34, 240, 1.0) + kitap_yigini(176, 250, 0.55) + buket(105, 252, 0.6))
    ust = g(kalp(30, 52, 0.9) + kalp(180, 52, 0.9))
    return afis_kalibi(kenar, ust)


def og_kolaj():
    out = kes_kutusu(14, 40, 120, 82) + kara_tahta(22, 48, 104, 64, True)
    out += kes_kutusu(140, 40, 56, 82) + buket(168, 112, 1.25, True)
    for i in range(5):
        x = 14 + i * 36.5
        out += kes_kutusu(x, 128, 34, 34) + elma(x + 17, 146, 1.05, True)
    for i in range(3):
        x = 14 + i * 61
        out += kes_kutusu(x, 168, 58, 34) + kitap_yigini(x + 28, 198, 0.95, True)
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 208, 28, 28) + kalp(x + 14, 222, 1.6, ['#E5484D', '#F78DA7', '#8E5BD0'][i % 3], True)
    for i in range(3):
        x = 14 + i * 61
        out += kes_kutusu(x, 242, 58, 32) + cicek5(x + 15, 258, 1.6, '#F78DA7', '#F5C518', True) + cicek5(x + 30, 256, 1.8, '#fff', '#F5C518', True) + cicek5(x + 45, 258, 1.6, '#8E5BD0', '#F5C518', True)
    return g(out, kal=0.6)


def og_odev():
    return odev_kalibi(g(elma(176, 60, 0.6) + kalp(34, 58, 1.2), kal=0.8))


# ---------------- Var olan günlerin ödev kâğıtları ----------------

def pk_odev():
    return odev_kalibi(g(bayrak_pk(160, 46, 22) + cicek5(36, 60, 1.4), kal=0.8))


def mlk_odev():
    return odev_kalibi(g(guvercin(172, 62, 0.4, ayna=True) + kalp(34, 58, 1.2), kal=0.8))


def in_odev():
    return odev_kalibi(g(bayrak_in(160, 46, 22) + ucurtma(36, 60, 0.45), kal=0.8))


def kayit(KAGITLAR):
    """Ödev kâğıtlarını ve yeni günleri ozel_gun_cizim.KAGITLAR'a ekler."""
    for slug, fn in (('pakistan-kaid-i-azam-gunu', pk_odev), ('abd-martin-luther-king-gunu', mlk_odev),
                     ('hindistan-cumhuriyet-gunu', in_odev)):
        KAGITLAR[slug]['odev'] = fn
    KAGITLAR.update({
        'istiklal-marsinin-kabulu': {'boyama': im_boyama, 'afis': im_afis, 'kolaj': im_kolaj, 'odev': im_odev},
        '23-nisan-cocuk-bayrami': {'boyama': n23_boyama, 'afis': n23_afis, 'kolaj': n23_kolaj, 'odev': n23_odev},
        '29-ekim-cumhuriyet-bayrami': {'boyama': c29_boyama, 'afis': c29_afis, 'kolaj': c29_kolaj, 'odev': c29_odev},
        'ogretmenler-gunu': {'boyama': og_boyama, 'afis': og_afis, 'kolaj': og_kolaj, 'odev': og_odev},
    })
