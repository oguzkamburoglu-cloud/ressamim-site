"""Özel gün kâğıtları, 15. bölüm (1 Ocak 2027, günlük kütüphane eklemesi):
- Lastik Ördek Günü (National Rubber Ducky Day): her yıl 13 Ocak'ta banyo oyuncağı sarı lastik ördeği kutlamak
  için kutlanan eğlenceli gün.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: lastik ördekler (büyük ve yavru), ayaklı küvet, köpük kabarcıkları, sabun, sünger, oyuncak tekne,
duş başlığı ve fayanslı duvar.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes
from ozel_gun_cizim2 import odev_kalibi

SARI, TURUNCU, MAVI, ACIK_MAVI, PEMBE, YESIL, KIRMIZI = '#F5C518', '#F28C28', '#3D7FE0', '#BFE0F7', '#F49AC2', '#3BA55C', '#E5484D'


def ordek(cx, taban, s=1.0, renkli=False, ters=False):
    """Lastik ördek: yuvarlak gövde, yukarı kalkık kuyruk, yuvarlak baş, turuncu gaga, kanat."""
    k = -1 if ters else 1
    o = (f'<path d="M{f(cx - 22 * s * k)},{f(taban - 18 * s)} C{f(cx - 26 * s * k)},{f(taban - 30 * s)} {f(cx - 20 * s * k)},{f(taban - 34 * s)} '
         f'{f(cx - 14 * s * k)},{f(taban - 24 * s)} C{f(cx - 4 * s * k)},{f(taban - 28 * s)} {f(cx + 14 * s * k)},{f(taban - 28 * s)} {f(cx + 22 * s * k)},{f(taban - 18 * s)} '
         f'C{f(cx + 26 * s * k)},{f(taban - 8 * s)} {f(cx + 16 * s * k)},{f(taban)} {f(cx)},{f(taban)} C{f(cx - 16 * s * k)},{f(taban)} {f(cx - 24 * s * k)},{f(taban - 8 * s)} '
         f'{f(cx - 22 * s * k)},{f(taban - 18 * s)} Z"{dol(SARI, renkli)}/>')
    o += f'<circle cx="{f(cx + 8 * s * k)}" cy="{f(taban - 36 * s)}" r="{f(12 * s)}"{dol(SARI, renkli)}/>'
    o += (f'<path d="M{f(cx + 18 * s * k)},{f(taban - 36 * s)} C{f(cx + 26 * s * k)},{f(taban - 38 * s)} {f(cx + 30 * s * k)},{f(taban - 34 * s)} '
          f'{f(cx + 28 * s * k)},{f(taban - 31 * s)} C{f(cx + 24 * s * k)},{f(taban - 29 * s)} {f(cx + 20 * s * k)},{f(taban - 30 * s)} {f(cx + 17 * s * k)},{f(taban - 32 * s)} Z"{dol(TURUNCU, renkli)}/>')
    o += f'<circle cx="{f(cx + 11 * s * k)}" cy="{f(taban - 39 * s)}" r="{f(1.7 * s)}" fill="#222"/>'
    o += (f'<path d="M{f(cx - 8 * s * k)},{f(taban - 18 * s)} C{f(cx - 2 * s * k)},{f(taban - 22 * s)} {f(cx + 8 * s * k)},{f(taban - 20 * s)} '
          f'{f(cx + 10 * s * k)},{f(taban - 14 * s)} C{f(cx + 4 * s * k)},{f(taban - 10 * s)} {f(cx - 4 * s * k)},{f(taban - 12 * s)} {f(cx - 8 * s * k)},{f(taban - 18 * s)} Z"{dol(SARI, renkli)}/>')
    return o


def kabarcik(cx, cy, r, renkli=False):
    o = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}"{dol(ACIK_MAVI, renkli)}/>'
    o += f'<path d="M{f(cx - r * .5)},{f(cy - r * .2)} A{f(r * .55)},{f(r * .55)} 0 0 1 {f(cx - r * .1)},{f(cy - r * .6)}" fill="none" stroke-width="0.6"/>'
    return o


def sabun(cx, cy, s=1.0, renkli=False):
    return (f'<rect x="{f(cx - 12 * s)}" y="{f(cy - 7 * s)}" width="{f(24 * s)}" height="{f(14 * s)}" rx="{f(5 * s)}"{dol(PEMBE, renkli)}/>'
            + kabarcik(cx - 6 * s, cy - 10 * s, 3 * s, renkli) + kabarcik(cx + 2 * s, cy - 12 * s, 2.2 * s, renkli))


def sunger(cx, cy, s=1.0, renkli=False):
    o = f'<rect x="{f(cx - 14 * s)}" y="{f(cy - 9 * s)}" width="{f(28 * s)}" height="{f(18 * s)}" rx="{f(3 * s)}"{dol(SARI, renkli)}/>'
    o += f'<rect x="{f(cx - 14 * s)}" y="{f(cy + 3 * s)}" width="{f(28 * s)}" height="{f(6 * s)}" rx="{f(2 * s)}"{dol(YESIL, renkli)}/>'
    o += ''.join(f'<circle cx="{f(cx + dx * s)}" cy="{f(cy + dy * s)}" r="{f(1.2 * s)}" fill="#fff"/>' for dx, dy in ((-8, -4), (-2, -1), (5, -5), (9, -1)))
    return o


def tekne(cx, taban, s=1.0, renkli=False):
    o = (f'<path d="M{f(cx - 20 * s)},{f(taban - 10 * s)} L{f(cx + 20 * s)},{f(taban - 10 * s)} L{f(cx + 14 * s)},{f(taban)} '
         f'L{f(cx - 14 * s)},{f(taban)} Z"{dol(KIRMIZI, renkli)}/>')
    o += f'<path d="M{f(cx)},{f(taban - 10 * s)} L{f(cx)},{f(taban - 38 * s)}" fill="none"/>'
    o += f'<path d="M{f(cx + 2 * s)},{f(taban - 36 * s)} L{f(cx + 18 * s)},{f(taban - 14 * s)} L{f(cx + 2 * s)},{f(taban - 14 * s)} Z"{dol("#fff", renkli)}/>'
    return o


def kuvet(x0, x1, ust, alt):
    o = f'<path d="M{x0},{ust} L{x1},{ust} C{x1},{alt - 6} {x1 - 14},{alt} {x1 - 30},{alt} L{x0 + 30},{alt} C{x0 + 14},{alt} {x0},{alt - 6} {x0},{ust} Z"/>'
    o += f'<rect x="{x0 - 4}" y="{ust - 5}" width="{x1 - x0 + 8}" height="6" rx="3"/>'
    for x in (x0 + 24, x1 - 24):
        o += f'<path d="M{x - 5},{alt - 2} L{x - 8},{alt + 12} L{x + 2},{alt + 12} L{x + 4},{alt - 1} Z"/>'
    return o


def ordek_boyama():
    # fayanslı banyo: ayaklı küvet, köpükler, ördek ailesi; duvarda duş başlığı, rafta sabun ve sünger
    out = '<rect x="20" y="40" width="170" height="236" rx="4"/>'
    out += ''.join(f'<path d="M20,{y} L190,{y}" fill="none" stroke-width="0.5"/>' for y in range(62, 150, 22))
    out += ''.join(f'<path d="M{x},40 L{x},150" fill="none" stroke-width="0.5"/>' for x in range(42, 190, 22))
    out += '<path d="M150,44 L150,60 L130,60" fill="none" stroke-width="2"/><path d="M118,56 L136,56 L132,66 L122,66 Z"/>'
    out += ''.join(f'<path d="M{x},70 L{x - 2},{78}" fill="none" stroke-width="0.6"/>' for x in (123, 127, 131))
    out += '<path d="M28,104 L78,104 L78,110 L28,110 Z"/>' + sabun(42, 97, 0.8) + sunger(64, 95, 0.7)
    out += kuvet(32, 178, 150, 236)
    d = 'M34,170'
    for k in range(12):
        d += f' q6,{-4 if k % 2 else 4} 12,0'
    out += f'<path d="{d}" fill="none"/>'
    for x, y, r in ((40, 150, 8), (54, 144, 10), (70, 148, 7), (150, 146, 9), (166, 150, 7), (120, 142, 6), (88, 130, 4), (140, 124, 5), (60, 122, 3.5)):
        out += kabarcik(x, y, r)
    out += ordek(104, 172, 1.2) + ordek(68, 176, 0.6) + ordek(148, 176, 0.6, ters=True) + ordek(44, 176, 0.5)
    out += '<path d="M20,252 L190,252" fill="none"/>' + tekne(170, 268, 0.6) + ordek(44, 270, 0.55)
    return S.cerceve() + g(out)


def ordek_afis():
    kenar = g(ordek(36, 252, 0.7) + kabarcik(62, 236, 6) + ordek(90, 252, 0.6, ters=True) + sabun(122, 246, 0.8)
              + ordek(150, 252, 0.7) + kabarcik(176, 238, 5))
    ust = g(ordek(30, 44, 0.28) + ordek(181, 44, 0.28, ters=True))
    return afis_kalibi(kenar, ust)


def ordek_kolaj():
    out = kes_kutusu(14, 40, 92, 72) + ordek(60, 104, 1.45, True)
    out += kes_kutusu(112, 40, 84, 72) + ordek(154, 104, 1.3, True, ters=True)
    out += kes_kutusu(14, 118, 60, 66) + ordek(44, 176, 0.95, True)
    out += kes_kutusu(80, 118, 54, 66) + tekne(107, 176, 1.15, True)
    out += kes_kutusu(140, 118, 56, 66) + sunger(168, 152, 1.2, True)
    for i, fn in enumerate((lambda x: sabun(x + 21, 240, 1.2, True), lambda x: kabarcik(x + 21, 232, 14, True),
                            lambda x: ordek(x + 21, 262, 0.7, True, ters=True), lambda x: gunes(x + 21, 232, 9, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 190, 42, 84) + fn(x)
    return g(out, kal=0.6)


def ordek_odev():
    return odev_kalibi(g(ordek(160, 90, 0.42) + kabarcik(176, 78, 3) + ordek(178, 92, 0.3, ters=True), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['lastik-ordek-gunu'] = {'boyama': ordek_boyama, 'afis': ordek_afis, 'kolaj': ordek_kolaj, 'odev': ordek_odev}
