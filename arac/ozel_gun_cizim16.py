"""Özel gün kâğıtları, 16. bölüm (2 Ocak 2027, günlük kütüphane eklemesi):
- Sincap Günü (Squirrel Appreciation Day): her yıl 21 Ocak'ta, kışın da ormanda ve parkta koşturan sincapları
  tanımak ve onlara sevgi göstermek için kutlanan eğlenceli gün.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: kabarık kuyruklu sincaplar (büyük ve yavru), meşe palamudu, ceviz, çam kozalağı, meşe yaprağı,
kovuklu ağaç, karlı dal ve kuş yemliği.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes
from ozel_gun_cizim2 import odev_kalibi

TURUNCU, KAHVE, ACIK_KAHVE, YESIL, SARI, KIRMIZI, MAVI = '#F28C28', '#8B5A2B', '#C8915A', '#3BA55C', '#F5C518', '#E5484D', '#3D7FE0'


def sincap(cx, taban, s=1.0, renkli=False, ters=False, palamut_tut=True):
    """Oturan sincap: arkada yukarı kıvrılan kabarık kuyruk, armut gövde, yuvarlak baş, sivri kulak, ön patilerde
    palamut."""
    k = -1 if ters else 1

    def X(dx):
        return f(cx + dx * s * k)

    def Y(dy):
        return f(taban - dy * s)
    o = (f'<path d="M{X(-8)},{Y(4)} C{X(-34)},{Y(2)} {X(-40)},{Y(30)} {X(-30)},{Y(50)} C{X(-22)},{Y(66)} {X(-34)},{Y(78)} '
         f'{X(-24)},{Y(86)} C{X(-10)},{Y(94)} {X(4)},{Y(82)} {X(-6)},{Y(70)} C{X(-18)},{Y(56)} {X(-14)},{Y(34)} {X(-4)},{Y(20)} Z"{dol(TURUNCU, renkli)}/>')
    o += (f'<path d="M{X(-6)},{Y(0)} C{X(-14)},{Y(14)} {X(-12)},{Y(34)} {X(0)},{Y(42)} C{X(14)},{Y(46)} {X(22)},{Y(34)} {X(20)},{Y(18)} '
          f'C{X(18)},{Y(6)} {X(10)},{Y(0)} {X(-6)},{Y(0)} Z"{dol(TURUNCU, renkli)}/>')
    o += f'<path d="M{X(4)},{Y(6)} C{X(0)},{Y(16)} {X(2)},{Y(28)} {X(10)},{Y(32)} C{X(16)},{Y(26)} {X(16)},{Y(12)} {X(12)},{Y(6)} Z"{dol("#F7E3C6", renkli)}/>'
    o += f'<circle cx="{X(12)}" cy="{Y(50)}" r="{f(11 * s)}"{dol(TURUNCU, renkli)}/>'
    o += f'<path d="M{X(6)},{Y(58)} L{X(4)},{Y(70)} L{X(12)},{Y(60)} Z M{X(14)},{Y(60)} L{X(18)},{Y(71)} L{X(20)},{Y(58)} Z"{dol(TURUNCU, renkli)}/>'
    o += f'<circle cx="{X(16)}" cy="{Y(52)}" r="{f(1.7 * s)}" fill="#222"/>'
    o += f'<circle cx="{X(22.5)}" cy="{Y(47)}" r="{f(1.3 * s)}" fill="#222"/>'
    o += f'<path d="M{X(14)},{Y(43)} C{X(17)},{Y(41)} {X(20)},{Y(42)} {X(21)},{Y(44)}" fill="none" stroke-width="0.6"/>'
    o += f'<ellipse cx="{X(4)}" cy="{Y(1.5)}" rx="{f(7 * s)}" ry="{f(2.6 * s)}"{dol(TURUNCU, renkli)}/>'
    if palamut_tut:
        o += palamut(cx + 14 * s * k, taban - 30 * s, 0.55 * s, renkli)
        o += f'<ellipse cx="{X(10)}" cy="{Y(28)}" rx="{f(3 * s)}" ry="{f(2.2 * s)}"{dol(TURUNCU, renkli)}/>'
    return o


def palamut(cx, cy, s=1.0, renkli=False):
    o = f'<path d="M{f(cx - 9 * s)},{f(cy)} C{f(cx - 9 * s)},{f(cy + 12 * s)} {f(cx - 3 * s)},{f(cy + 17 * s)} {f(cx)},{f(cy + 18 * s)} C{f(cx + 3 * s)},{f(cy + 17 * s)} {f(cx + 9 * s)},{f(cy + 12 * s)} {f(cx + 9 * s)},{f(cy)} Z"{dol(ACIK_KAHVE, renkli)}/>'
    o += f'<path d="M{f(cx - 11 * s)},{f(cy + 1 * s)} C{f(cx - 11 * s)},{f(cy - 7 * s)} {f(cx + 11 * s)},{f(cy - 7 * s)} {f(cx + 11 * s)},{f(cy + 1 * s)} Z"{dol(KAHVE, renkli)}/>'
    o += f'<path d="M{f(cx)},{f(cy - 5 * s)} L{f(cx + 1 * s)},{f(cy - 10 * s)}" fill="none"/>'
    o += ''.join(f'<path d="M{f(cx + dx * s)},{f(cy - 3 * s)} l{f(2 * s)},{f(2 * s)}" fill="none" stroke-width="0.5"/>' for dx in (-7, -3, 1, 5))
    return o


def ceviz(cx, cy, s=1.0, renkli=False):
    o = f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(10 * s)}" ry="{f(9 * s)}"{dol(ACIK_KAHVE, renkli)}/>'
    o += f'<path d="M{f(cx)},{f(cy - 9 * s)} C{f(cx - 3 * s)},{f(cy - 3 * s)} {f(cx + 3 * s)},{f(cy + 3 * s)} {f(cx)},{f(cy + 9 * s)}" fill="none"/>'
    o += f'<path d="M{f(cx - 6 * s)},{f(cy - 4 * s)} q2,3 0,6 M{f(cx + 6 * s)},{f(cy - 4 * s)} q-2,3 0,6" fill="none" stroke-width="0.5"/>'
    return o


def kozalak(cx, cy, s=1.0, renkli=False):
    o = f'<path d="M{f(cx)},{f(cy - 16 * s)} C{f(cx + 12 * s)},{f(cy - 8 * s)} {f(cx + 11 * s)},{f(cy + 10 * s)} {f(cx)},{f(cy + 16 * s)} C{f(cx - 11 * s)},{f(cy + 10 * s)} {f(cx - 12 * s)},{f(cy - 8 * s)} {f(cx)},{f(cy - 16 * s)} Z"{dol(KAHVE, renkli)}/>'
    for j in range(4):
        y = cy - 9 * s + j * 7 * s
        w = (7 - abs(j - 1.5) * 1.6) * s
        o += f'<path d="M{f(cx - w)},{f(y)} q{f(w / 2)},{f(4 * s)} {f(w)},0 q{f(w / 2)},{f(4 * s)} {f(w)},0" fill="none" stroke-width="0.6"/>'
    return o


def mese_yapragi(cx, cy, s=1.0, renkli=False, aci=0):
    pts = [(0, -18), (5, -14), (4, -10), (9, -8), (7, -3), (11, 0), (8, 5), (10, 9), (5, 10), (2, 16), (0, 20)]
    yol = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts + [(-x, y) for x, y in reversed(pts[:-1])]) + ' Z'
    return (f'<g transform="translate({f(cx)} {f(cy)}) rotate({aci}) scale({s})"><path d="{yol}"{dol(TURUNCU, renkli)}/>'
            f'<path d="M0,-16 L0,24" fill="none" stroke-width="0.6"/></g>')


def agac(x, ust, alt, renkli=False):
    o = f'<path d="M{x - 16},{alt} C{x - 12},{alt - 40} {x - 12},{ust + 30} {x - 10},{ust} L{x + 10},{ust} C{x + 12},{ust + 30} {x + 12},{alt - 40} {x + 16},{alt} Z"{dol(KAHVE, renkli)}/>'
    o += f'<ellipse cx="{x}" cy="{ust + 46}" rx="6" ry="9" fill="#222"/>'
    o += f'<path d="M{x + 8},{ust + 18} C{x + 30},{ust + 10} {x + 50},{ust + 12} {x + 70},{ust + 4}" fill="none" stroke-width="3.2"/>'
    o += ''.join(f'<path d="M{x - 6},{y} q-4,6 0,12" fill="none" stroke-width="0.5"/>' for y in range(ust + 70, alt - 10, 24))
    return o


def sincap_boyama():
    # kış parkı: kovuklu ağaç, dalda sincap, yerde palamut toplayan yavru, karlı çalılar, kuş yemliği, güneş
    out = '<rect x="20" y="40" width="170" height="236" rx="4"/>'
    out += gunes(104, 64, 10)
    out += agac(58, 40, 250)
    out += '<path d="M66,136 C100,126 140,132 188,120" fill="none" stroke-width="3.4"/>'
    out += '<path d="M150,128 C158,120 174,118 184,122 C176,128 160,130 150,128 Z" fill="#fff"/>'
    out += sincap(122, 130, 0.62, ters=True)
    out += '<path d="M160,40 L160,70" fill="none"/><path d="M144,72 L160,60 L176,72 Z"/><path d="M148,80 L172,80 L170,86 L150,86 Z"/>'
    out += '<path d="M152,72 L152,80 M168,72 L168,80" fill="none"/>'
    out += ''.join(palamut(x, 74, 0.32) for x in (157, 164))
    out += '<path d="M20,236 C60,226 120,232 190,224 L190,276 L20,276 Z"/>'
    out += '<path d="M120,236 C120,220 146,214 160,222 C170,212 190,216 190,232" />'
    out += sincap(112, 256, 0.8) + sincap(160, 262, 0.55, ters=True, palamut_tut=False)
    for x, y in ((90, 262), (140, 266), (176, 268)):
        out += palamut(x, y, 0.5)
    out += kozalak(34, 262, 0.55) + ceviz(74, 266, 0.55)
    out += mese_yapragi(94, 244, 0.45, aci=40) + mese_yapragi(178, 246, 0.42, aci=-30)
    for x, y in ((92, 96), (132, 92), (180, 150), (100, 170), (150, 180), (124, 206), (90, 146), (176, 204), (136, 160)):
        out += f'<circle cx="{x}" cy="{y}" r="1.6"/>'
    return S.cerceve() + g(out)


def sincap_afis():
    kenar = g(sincap(40, 256, 0.55) + palamut(70, 244, 0.6) + kozalak(96, 246, 0.6) + ceviz(122, 248, 0.7)
              + mese_yapragi(146, 246, 0.5, aci=20) + sincap(172, 256, 0.55, ters=True))
    ust = g(palamut(30, 40, 0.5) + palamut(181, 40, 0.5))
    return afis_kalibi(kenar, ust)


def sincap_kolaj():
    out = kes_kutusu(14, 40, 92, 72) + sincap(58, 108, 0.82, True)
    out += kes_kutusu(112, 40, 84, 72) + sincap(150, 108, 0.75, True, ters=True)
    out += kes_kutusu(14, 118, 60, 66) + palamut(44, 142, 1.6, True)
    out += kes_kutusu(80, 118, 54, 66) + kozalak(107, 151, 1.5, True)
    out += kes_kutusu(140, 118, 56, 66) + ceviz(168, 151, 1.9, True)
    for i, fn in enumerate((lambda x: mese_yapragi(x + 21, 232, 0.95, True, 20), lambda x: mese_yapragi(x + 21, 232, 0.95, True, -25),
                            lambda x: palamut(x + 21, 226, 1.1, True), lambda x: gunes(x + 21, 232, 9, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 190, 42, 84) + fn(x)
    return g(out, kal=0.6)


def sincap_odev():
    return odev_kalibi(g(sincap(164, 96, 0.4) + palamut(182, 90, 0.4), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['sincap-gunu'] = {'boyama': sincap_boyama, 'afis': sincap_afis, 'kolaj': sincap_kolaj, 'odev': sincap_odev}
