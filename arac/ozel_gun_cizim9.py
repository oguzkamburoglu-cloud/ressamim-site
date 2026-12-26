"""Özel gün kâğıtları, 9. bölüm (26 Aralık 2026, günlük kütüphane eklemesi):
- Dünya Kar Günü (World Snow Day): Uluslararası Kayak ve Snowboard Federasyonu'nun (FIS) çocukları karla buluşturmak
  için her yıl Ocak ayının üçüncü pazarı düzenlediği gün; 2027'de 17 Ocak.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: karlı dağ, çam ağacı, kardan adam, kızak, kayak takımı, bere, eldiven, kar tanesi.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut
from ozel_gun_cizim2 import odev_kalibi
from ozel_gun_cizim4 import kar_tanesi


def dag(x0, x1, taban, tepe_x, tepe_y, renkli=False):
    """Tepesi karlı dağ."""
    out = (f'<path d="M{f(x0)},{f(taban)} L{f(tepe_x)},{f(tepe_y)} L{f(x1)},{f(taban)} Z"'
           f'{dol("#B9C7D8", renkli)}/>')
    k = (tepe_y + (taban - tepe_y) * 0.3)
    sx = tepe_x - (tepe_x - x0) * 0.3
    ex = tepe_x + (x1 - tepe_x) * 0.3
    out += (f'<path d="M{f(sx)},{f(k)} L{f(tepe_x)},{f(tepe_y)} L{f(ex)},{f(k)} L{f(ex - (ex - tepe_x) * 0.35)},{f(k - 3)} '
            f'L{f(tepe_x)},{f(k + 2)} L{f(sx + (tepe_x - sx) * 0.35)},{f(k - 3)} Z"{dol("#FFFFFF", renkli)}/>')
    return out


def cam(cx, taban, s, renkli=False):
    out = (f'<rect x="{f(cx - 1.8 * s)}" y="{f(taban - 6 * s)}" width="{f(3.6 * s)}" height="{f(6 * s)}"'
           f'{dol("#8B5A2B", renkli)}/>')
    for i, (w, y0, y1) in enumerate(((13, 6, 18), (10, 14, 26), (7, 22, 33))):
        out += (f'<path d="M{f(cx - w * s)},{f(taban - y0 * s)} L{f(cx)},{f(taban - y1 * s)} '
                f'L{f(cx + w * s)},{f(taban - y0 * s)} Z"{dol("#2E8B57", renkli)}/>')
    out += (f'<path d="M{f(cx - 10 * s)},{f(taban - 18 * s)} L{f(cx)},{f(taban - 33 * s)} '
            f'L{f(cx + 4 * s)},{f(taban - 26 * s)}" fill="none" stroke-width="0.5"/>')
    return out


def kardan_adam(cx, taban, s, renkli=False):
    out = f'<circle cx="{f(cx)}" cy="{f(taban - 11 * s)}" r="{f(11 * s)}"{dol("#FFFFFF", renkli)}/>'
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 29 * s)}" r="{f(8 * s)}"{dol("#FFFFFF", renkli)}/>'
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 42 * s)}" r="{f(6 * s)}"{dol("#FFFFFF", renkli)}/>'
    out += (f'<path d="M{f(cx - 6 * s)},{f(taban - 46 * s)} L{f(cx + 6 * s)},{f(taban - 46 * s)} L{f(cx + 4 * s)},'
            f'{f(taban - 54 * s)} L{f(cx - 4 * s)},{f(taban - 54 * s)} Z"{dol("#E5484D", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(taban - 55 * s)}" r="{f(1.8 * s)}"{dol("#FFFFFF", renkli)}/>'
    out += (f'<path d="M{f(cx)},{f(taban - 41.5 * s)} L{f(cx + 7 * s)},{f(taban - 40.5 * s)} L{f(cx)},{f(taban - 39.5 * s)} Z"'
            f'{dol("#F28C28", renkli)}/>')
    for dx in (-2.2, 2.2):
        out += f'<circle cx="{f(cx + dx * s)}" cy="{f(taban - 44 * s)}" r="{f(0.8 * s)}" fill="#222"/>'
    for dy in (25, 31):
        out += f'<circle cx="{f(cx)}" cy="{f(taban - dy * s)}" r="{f(1 * s)}" fill="#222"/>'
    out += (f'<path d="M{f(cx - 7 * s)},{f(taban - 36 * s)} C{f(cx - 2 * s)},{f(taban - 33 * s)} {f(cx + 2 * s)},{f(taban - 33 * s)} '
            f'{f(cx + 7 * s)},{f(taban - 36 * s)} L{f(cx + 8 * s)},{f(taban - 28 * s)} L{f(cx + 4 * s)},{f(taban - 28 * s)} '
            f'L{f(cx + 4 * s)},{f(taban - 34 * s)} C{f(cx)},{f(taban - 33 * s)} {f(cx - 3 * s)},{f(taban - 33 * s)} {f(cx - 7 * s)},'
            f'{f(taban - 34 * s)} Z"{dol("#3D7FE0", renkli)}/>')
    out += (f'<path d="M{f(cx - 7 * s)},{f(taban - 30 * s)} L{f(cx - 17 * s)},{f(taban - 38 * s)} '
            f'M{f(cx + 7 * s)},{f(taban - 30 * s)} L{f(cx + 17 * s)},{f(taban - 38 * s)}" fill="none" stroke-width="0.9"/>')
    return out


def kizak(cx, taban, s, renkli=False):
    out = (f'<rect x="{f(cx - 16 * s)}" y="{f(taban - 12 * s)}" width="{f(32 * s)}" height="{f(5 * s)}" rx="{f(1.2 * s)}"'
           f'{dol("#C8553D", renkli)}/>')
    out += (f'<path d="M{f(cx - 12 * s)},{f(taban - 7 * s)} L{f(cx - 12 * s)},{f(taban - 2 * s)} '
            f'M{f(cx + 10 * s)},{f(taban - 7 * s)} L{f(cx + 10 * s)},{f(taban - 2 * s)}" fill="none"/>')
    out += (f'<path d="M{f(cx - 20 * s)},{f(taban - 2 * s)} L{f(cx + 16 * s)},{f(taban - 2 * s)} '
            f'C{f(cx + 22 * s)},{f(taban - 2 * s)} {f(cx + 22 * s)},{f(taban - 9 * s)} {f(cx + 18 * s)},{f(taban - 9 * s)}" fill="none" stroke-width="1.3"/>')
    out += f'<path d="M{f(cx - 16 * s)},{f(taban - 10 * s)} C{f(cx - 26 * s)},{f(taban - 14 * s)} {f(cx - 28 * s)},{f(taban - 4 * s)} {f(cx - 34 * s)},{f(taban - 6 * s)}" fill="none" stroke-width="0.7"/>'
    return out


def kayak(cx, taban, s, renkli=False):
    """Çapraz duran iki kayak ve iki baton."""
    out = ''
    for a in (-18, 18):
        out += (f'<g transform="translate({f(cx)} {f(taban - 20 * s)}) rotate({a})">'
                f'<path d="M{f(-2 * s)},{f(20 * s)} L{f(-2 * s)},{f(-18 * s)} C{f(-2 * s)},{f(-22 * s)} {f(2 * s)},{f(-22 * s)} '
                f'{f(2 * s)},{f(-18 * s)} L{f(2 * s)},{f(20 * s)} Z"{dol("#3D7FE0" if a < 0 else "#E5484D", renkli)}/></g>')
    for dx in (-9, 9):
        out += (f'<path d="M{f(cx + dx * s)},{f(taban)} L{f(cx + dx * 0.6 * s)},{f(taban - 38 * s)}" fill="none" stroke-width="0.9"/>'
                f'<circle cx="{f(cx + dx * 0.97 * s)}" cy="{f(taban - 3 * s)}" r="{f(2 * s)}"{dol("#FFFFFF", renkli)}/>')
    return out


def bere(cx, cy, s, renkli=False):
    out = (f'<path d="M{f(cx - 12 * s)},{f(cy)} C{f(cx - 12 * s)},{f(cy - 16 * s)} {f(cx + 12 * s)},{f(cy - 16 * s)} '
           f'{f(cx + 12 * s)},{f(cy)} Z"{dol("#8E5BD0", renkli)}/>')
    out += (f'<rect x="{f(cx - 13 * s)}" y="{f(cy - 1 * s)}" width="{f(26 * s)}" height="{f(5 * s)}" rx="{f(1.5 * s)}"'
            f'{dol("#F5C518", renkli)}/>')
    out += f'<circle cx="{f(cx)}" cy="{f(cy - 13 * s)}" r="{f(3.2 * s)}"{dol("#F5C518", renkli)}/>'
    return out


def eldiven(cx, cy, s, renkli=False):
    out = (f'<path d="M{f(cx - 6 * s)},{f(cy + 8 * s)} L{f(cx - 7 * s)},{f(cy - 6 * s)} C{f(cx - 7 * s)},{f(cy - 14 * s)} '
           f'{f(cx + 6 * s)},{f(cy - 14 * s)} {f(cx + 6 * s)},{f(cy - 6 * s)} L{f(cx + 6 * s)},{f(cy + 8 * s)} Z"'
           f'{dol("#3BA55C", renkli)}/>')
    out += (f'<path d="M{f(cx - 7 * s)},{f(cy - 2 * s)} C{f(cx - 13 * s)},{f(cy - 4 * s)} {f(cx - 13 * s)},{f(cy - 10 * s)} '
            f'{f(cx - 8 * s)},{f(cy - 9 * s)}" fill="none"/>')
    out += (f'<rect x="{f(cx - 7 * s)}" y="{f(cy + 6 * s)}" width="{f(14 * s)}" height="{f(5 * s)}" rx="{f(1.2 * s)}"'
            f'{dol("#FFFFFF", renkli)}/>')
    return out


def kar_boyama():
    out = gunes(176, 62, 9) + bulut(60, 62, 34, 12)
    out += dag(14, 120, 150, 66, 82) + dag(80, 196, 150, 142, 74)
    out += '<path d="M14,150 C70,138 140,144 196,140 L196,276 L14,276 Z"/>'
    out += cam(28, 156, 1.0) + cam(44, 160, 0.8) + cam(180, 154, 1.0) + cam(166, 158, 0.75)
    out += '<path d="M24,262 C70,200 120,190 196,176" fill="none" stroke-dasharray="3 2"/>'
    out += kardan_adam(150, 248, 1.25) + kizak(70, 236, 1.2) + kayak(106, 192, 0.8)
    out += ''.join(kar_tanesi(x, y, 4) for x, y in ((100, 100), (30, 110), (190, 110), (120, 125), (60, 200), (186, 236)))
    out += '<path d="M14,262 C60,256 140,270 196,262 L196,276 L14,276 Z"/>'
    return S.cerceve() + g(out)


def kar_afis():
    kenar = g(cam(36, 250, 0.7) + kardan_adam(70, 252, 0.55) + bere(105, 244, 0.9) + kizak(142, 250, 0.7)
              + cam(176, 250, 0.7))
    ust = g(kar_tanesi(30, 52, 5) + kar_tanesi(181, 52, 5))
    return afis_kalibi(kenar, ust)


def kar_kolaj():
    out = kes_kutusu(14, 40, 60, 112) + kardan_adam(44, 146, 1.6, True)
    out += kes_kutusu(80, 40, 116, 54) + dag(84, 192, 90, 138, 48, True)
    out += kes_kutusu(80, 98, 56, 54) + kizak(110, 136, 1.15, True)
    out += kes_kutusu(140, 98, 56, 54) + kayak(168, 148, 1.1, True)
    for i, fn in enumerate((lambda x: cam(x + 21, 208, 1.35, True), lambda x: bere(x + 21, 194, 1.2, True),
                            lambda x: eldiven(x + 21, 186, 1.4, True), lambda x: cam(x + 21, 208, 1.1, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 54) + fn(x)
    for i, fn in enumerate((lambda x: gunes(x + 21, 246, 11, True), lambda x: bulut(x + 21, 246, 28, 11, renkli=True),
                            lambda x: eldiven(x + 21, 248, 1.4, True), lambda x: bere(x + 21, 254, 1.2, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 218, 42, 56) + fn(x)
    return g(out, kal=0.6)


def kar_odev():
    return odev_kalibi(g(kardan_adam(176, 80, 0.42) + cam(158, 80, 0.45), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['dunya-kar-gunu'] = {'boyama': kar_boyama, 'afis': kar_afis, 'kolaj': kar_kolaj, 'odev': kar_odev}
