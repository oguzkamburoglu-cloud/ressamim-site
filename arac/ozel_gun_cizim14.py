"""Özel gün kâğıtları, 14. bölüm (31 Aralık 2026, günlük kütüphane eklemesi):
- Şapka Günü (National Hat Day): her yıl 15 Ocak'ta şapkaları kutlamak, en sevilen şapkayı takmak ve kendi şapkasını
  tasarlamak için kutlanan eğlenceli gün.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Dinî ya da resmî/askerî başlık, taç yok. Simgeler: ponponlu bere, hasır şapka, kovboy şapkası, kep, parti şapkası,
aşçı şapkası, silindir şapka, askı, şapka kutusu, şapkalı kedi ve kardan adam.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes
from ozel_gun_cizim2 import odev_kalibi

KIRMIZI, SARI, MAVI, YESIL, MOR, KAHVE, HASIR = '#E5484D', '#F5C518', '#3D7FE0', '#3BA55C', '#8E5BD0', '#A9744F', '#F1D08A'


def bere(cx, taban, s=1.0, renkli=False):
    """Ponponlu örgü bere: kıvrık kenar, örgü çizgileri, tepede ponpon."""
    w = 30 * s
    o = (f'<path d="M{f(cx - w / 2)},{f(taban - 8 * s)} C{f(cx - w / 2)},{f(taban - 34 * s)} {f(cx + w / 2)},{f(taban - 34 * s)} '
         f'{f(cx + w / 2)},{f(taban - 8 * s)} Z"{dol(KIRMIZI, renkli)}/>')
    o += ''.join(f'<path d="M{f(cx + k * 6 * s)},{f(taban - 9 * s)} C{f(cx + k * 6.6 * s)},{f(taban - 18 * s)} {f(cx + k * 5 * s)},{f(taban - 24 * s)} '
                 f'{f(cx + k * 3 * s)},{f(taban - 28 * s)}" fill="none"/>' for k in (-2, -1, 1, 2))
    o += f'<rect x="{f(cx - w / 2 - 2 * s)}" y="{f(taban - 9 * s)}" width="{f(w + 4 * s)}" height="{f(9 * s)}" rx="{f(3 * s)}"{dol("#fff", renkli)}/>'
    o += ''.join(f'<path d="M{f(cx - w / 2 + k * 4 * s)},{f(taban - 8 * s)} L{f(cx - w / 2 + k * 4 * s)},{f(taban - 1 * s)}" fill="none"/>' for k in range(1, 8))
    o += f'<circle cx="{f(cx)}" cy="{f(taban - 35 * s)}" r="{f(6 * s)}"{dol("#fff", renkli)}/>'
    return o


def hasir(cx, taban, s=1.0, renkli=False):
    """Geniş kenarlı hasır şapka, kurdeleli ve çiçekli."""
    o = f'<ellipse cx="{f(cx)}" cy="{f(taban - 4 * s)}" rx="{f(26 * s)}" ry="{f(6 * s)}"{dol(HASIR, renkli)}/>'
    o += (f'<path d="M{f(cx - 13 * s)},{f(taban - 5 * s)} C{f(cx - 14 * s)},{f(taban - 24 * s)} {f(cx + 14 * s)},{f(taban - 24 * s)} '
          f'{f(cx + 13 * s)},{f(taban - 5 * s)} Z"{dol(HASIR, renkli)}/>')
    o += f'<path d="M{f(cx - 13.4 * s)},{f(taban - 10 * s)} C{f(cx - 6 * s)},{f(taban - 7 * s)} {f(cx + 6 * s)},{f(taban - 7 * s)} {f(cx + 13.4 * s)},{f(taban - 10 * s)} L{f(cx + 13 * s)},{f(taban - 6 * s)} C{f(cx + 6 * s)},{f(taban - 3 * s)} {f(cx - 6 * s)},{f(taban - 3 * s)} {f(cx - 13 * s)},{f(taban - 6 * s)} Z"{dol(MAVI, renkli)}/>'
    o += ''.join(f'<ellipse cx="{f(cx + 9 * s + dx * s)}" cy="{f(taban - 11 * s + dy * s)}" rx="{f(2.2 * s)}" ry="{f(2.2 * s)}"{dol(KIRMIZI, renkli)}/>' for dx, dy in ((0, -2.4), (2.3, 0), (0, 2.4), (-2.3, 0)))
    o += f'<circle cx="{f(cx + 9 * s)}" cy="{f(taban - 11 * s)}" r="{f(1.4 * s)}"{dol(SARI, renkli)}/>'
    return o


def kovboy(cx, taban, s=1.0, renkli=False):
    o = (f'<path d="M{f(cx - 28 * s)},{f(taban - 12 * s)} C{f(cx - 22 * s)},{f(taban - 2 * s)} {f(cx + 22 * s)},{f(taban - 2 * s)} '
         f'{f(cx + 28 * s)},{f(taban - 12 * s)} C{f(cx + 20 * s)},{f(taban - 6 * s)} {f(cx - 20 * s)},{f(taban - 6 * s)} {f(cx - 28 * s)},{f(taban - 12 * s)} Z"{dol(KAHVE, renkli)}/>')
    o += (f'<path d="M{f(cx - 14 * s)},{f(taban - 7 * s)} C{f(cx - 16 * s)},{f(taban - 22 * s)} {f(cx - 10 * s)},{f(taban - 30 * s)} {f(cx - 5 * s)},{f(taban - 26 * s)} '
          f'C{f(cx - 2 * s)},{f(taban - 23 * s)} {f(cx + 2 * s)},{f(taban - 23 * s)} {f(cx + 5 * s)},{f(taban - 26 * s)} '
          f'C{f(cx + 10 * s)},{f(taban - 30 * s)} {f(cx + 16 * s)},{f(taban - 22 * s)} {f(cx + 14 * s)},{f(taban - 7 * s)} Z"{dol(KAHVE, renkli)}/>')
    o += f'<path d="M{f(cx - 14.6 * s)},{f(taban - 12 * s)} C{f(cx - 5 * s)},{f(taban - 9 * s)} {f(cx + 5 * s)},{f(taban - 9 * s)} {f(cx + 14.6 * s)},{f(taban - 12 * s)}" fill="none" stroke-width="2.2"/>'
    return o


def kep(cx, taban, s=1.0, renkli=False):
    o = (f'<path d="M{f(cx - 14 * s)},{f(taban - 4 * s)} C{f(cx - 15 * s)},{f(taban - 24 * s)} {f(cx + 13 * s)},{f(taban - 24 * s)} '
         f'{f(cx + 13 * s)},{f(taban - 4 * s)} Z"{dol(MAVI, renkli)}/>')
    o += f'<path d="M{f(cx + 11 * s)},{f(taban - 6 * s)} C{f(cx + 22 * s)},{f(taban - 7 * s)} {f(cx + 30 * s)},{f(taban - 3 * s)} {f(cx + 30 * s)},{f(taban - 1 * s)} L{f(cx + 11 * s)},{f(taban - 1 * s)} Z"{dol(MAVI, renkli)}/>'
    o += f'<path d="M{f(cx - 1 * s)},{f(taban - 19 * s)} L{f(cx - 1 * s)},{f(taban - 4 * s)}" fill="none"/>'
    o += f'<circle cx="{f(cx - 1 * s)}" cy="{f(taban - 19.5 * s)}" r="{f(1.5 * s)}"/>'
    o += f'<path d="M{f(cx - 14 * s)},{f(taban - 4 * s)} L{f(cx + 13 * s)},{f(taban - 4 * s)}" fill="none"/>'
    o += f'<path d="M{f(cx - 9 * s)},{f(taban - 13 * s)} l{f(3 * s)},{f(-3 * s)} l{f(3 * s)},{f(3 * s)}" fill="none"/>'
    return o


def parti(cx, taban, s=1.0, renkli=False):
    o = f'<path d="M{f(cx - 12 * s)},{f(taban)} L{f(cx)},{f(taban - 34 * s)} L{f(cx + 12 * s)},{f(taban)} Z"{dol(MOR, renkli)}/>'
    o += ''.join(f'<path d="M{f(cx - (12 - k * 3) * s)},{f(taban - k * 8.5 * s)} L{f(cx + (12 - k * 3) * s)},{f(taban - k * 8.5 * s - 4 * s)}" fill="none"/>' for k in (1, 2))
    o += ''.join(f'<circle cx="{f(cx + dx * s)}" cy="{f(taban - dy * s)}" r="{f(1.4 * s)}"{dol(SARI, renkli)}/>' for dx, dy in ((-5, 4), (4, 6), (-2, 14), (3, 22)))
    o += f'<circle cx="{f(cx)}" cy="{f(taban - 36 * s)}" r="{f(3.6 * s)}"{dol(SARI, renkli)}/>'
    return o


def asci(cx, taban, s=1.0, renkli=False):
    o = f'<rect x="{f(cx - 11 * s)}" y="{f(taban - 12 * s)}" width="{f(22 * s)}" height="{f(12 * s)}" rx="{f(1.5 * s)}"/>'
    o += (f'<path d="M{f(cx - 11 * s)},{f(taban - 12 * s)} C{f(cx - 24 * s)},{f(taban - 14 * s)} {f(cx - 22 * s)},{f(taban - 32 * s)} {f(cx - 10 * s)},{f(taban - 28 * s)} '
          f'C{f(cx - 8 * s)},{f(taban - 40 * s)} {f(cx + 8 * s)},{f(taban - 40 * s)} {f(cx + 10 * s)},{f(taban - 28 * s)} '
          f'C{f(cx + 22 * s)},{f(taban - 32 * s)} {f(cx + 24 * s)},{f(taban - 14 * s)} {f(cx + 11 * s)},{f(taban - 12 * s)} Z"/>')
    o += ''.join(f'<path d="M{f(cx + k * 5 * s)},{f(taban - 12 * s)} L{f(cx + k * 5 * s)},{f(taban - 1 * s)}" fill="none"/>' for k in (-1, 0, 1))
    return o


def silindir(cx, taban, s=1.0, renkli=False):
    o = f'<ellipse cx="{f(cx)}" cy="{f(taban - 3 * s)}" rx="{f(20 * s)}" ry="{f(4 * s)}"{dol("#444", renkli)}/>'
    o += f'<path d="M{f(cx - 12 * s)},{f(taban - 4 * s)} L{f(cx - 13 * s)},{f(taban - 34 * s)} L{f(cx + 13 * s)},{f(taban - 34 * s)} L{f(cx + 12 * s)},{f(taban - 4 * s)} Z"{dol("#555", renkli)}/>'
    o += f'<ellipse cx="{f(cx)}" cy="{f(taban - 34 * s)}" rx="{f(13 * s)}" ry="{f(3 * s)}"{dol("#666", renkli)}/>'
    o += f'<path d="M{f(cx - 12.4 * s)},{f(taban - 14 * s)} L{f(cx + 12.4 * s)},{f(taban - 14 * s)} L{f(cx + 12.2 * s)},{f(taban - 8 * s)} L{f(cx - 12.2 * s)},{f(taban - 8 * s)} Z"{dol(KIRMIZI, renkli)}/>'
    return o


def kutu(cx, taban, s=1.0, renkli=False):
    o = f'<path d="M{f(cx - 16 * s)},{f(taban)} L{f(cx - 16 * s)},{f(taban - 20 * s)} L{f(cx + 16 * s)},{f(taban - 20 * s)} L{f(cx + 16 * s)},{f(taban)} Z"{dol("#F7C6D9", renkli)}/>'
    o += f'<ellipse cx="{f(cx)}" cy="{f(taban - 20 * s)}" rx="{f(18 * s)}" ry="{f(4.5 * s)}"{dol("#F7C6D9", renkli)}/>'
    o += f'<path d="M{f(cx)},{f(taban - 24.5 * s)} L{f(cx)},{f(taban)}" fill="none" stroke-width="2.4"/>'
    o += f'<path d="M{f(cx)},{f(taban - 25 * s)} C{f(cx - 8 * s)},{f(taban - 34 * s)} {f(cx - 10 * s)},{f(taban - 24 * s)} {f(cx)},{f(taban - 25 * s)} C{f(cx + 10 * s)},{f(taban - 24 * s)} {f(cx + 8 * s)},{f(taban - 34 * s)} {f(cx)},{f(taban - 25 * s)} Z"{dol(KIRMIZI, renkli)}/>'
    return o


def kedi(cx, taban, s=1.0):
    """Oturan kedi (başı boş: üstüne şapka gelir)."""
    o = f'<path d="M{f(cx - 14 * s)},{f(taban)} C{f(cx - 18 * s)},{f(taban - 24 * s)} {f(cx + 18 * s)},{f(taban - 24 * s)} {f(cx + 14 * s)},{f(taban)} Z"/>'
    o += f'<path d="M{f(cx + 13 * s)},{f(taban - 2 * s)} C{f(cx + 28 * s)},{f(taban - 4 * s)} {f(cx + 28 * s)},{f(taban - 20 * s)} {f(cx + 20 * s)},{f(taban - 24 * s)}" fill="none" stroke-width="2.6"/>'
    o += f'<circle cx="{f(cx)}" cy="{f(taban - 28 * s)}" r="{f(12 * s)}"/>'
    o += f'<path d="M{f(cx - 10 * s)},{f(taban - 34 * s)} L{f(cx - 11 * s)},{f(taban - 44 * s)} L{f(cx - 4 * s)},{f(taban - 39 * s)} Z M{f(cx + 10 * s)},{f(taban - 34 * s)} L{f(cx + 11 * s)},{f(taban - 44 * s)} L{f(cx + 4 * s)},{f(taban - 39 * s)} Z"/>'
    o += f'<circle cx="{f(cx - 4.5 * s)}" cy="{f(taban - 29 * s)}" r="{f(1.3 * s)}" fill="#222"/><circle cx="{f(cx + 4.5 * s)}" cy="{f(taban - 29 * s)}" r="{f(1.3 * s)}" fill="#222"/>'
    o += f'<path d="M{f(cx - 1.4 * s)},{f(taban - 25.5 * s)} L{f(cx + 1.4 * s)},{f(taban - 25.5 * s)} L{f(cx)},{f(taban - 24 * s)} Z" fill="#222"/>'
    o += ''.join(f'<path d="M{f(cx + sx * 4 * s)},{f(taban - 24 * s + dy * s)} L{f(cx + sx * 13 * s)},{f(taban - 25 * s + dy * 1.6 * s)}" fill="none" stroke-width="0.6"/>' for sx in (-1, 1) for dy in (-1, 1))
    return o


def kardan(cx, taban, s=1.0):
    o = f'<circle cx="{f(cx)}" cy="{f(taban - 16 * s)}" r="{f(16 * s)}"/><circle cx="{f(cx)}" cy="{f(taban - 42 * s)}" r="{f(11 * s)}"/>'
    o += f'<circle cx="{f(cx - 4 * s)}" cy="{f(taban - 44 * s)}" r="{f(1.3 * s)}" fill="#222"/><circle cx="{f(cx + 4 * s)}" cy="{f(taban - 44 * s)}" r="{f(1.3 * s)}" fill="#222"/>'
    o += f'<path d="M{f(cx)},{f(taban - 41 * s)} L{f(cx + 9 * s)},{f(taban - 39 * s)} L{f(cx)},{f(taban - 38.5 * s)} Z" fill="#F28C28"/>'
    o += ''.join(f'<circle cx="{f(cx)}" cy="{f(taban - (10 + k * 7) * s)}" r="{f(1.4 * s)}" fill="#222"/>' for k in range(3))
    o += f'<path d="M{f(cx - 15 * s)},{f(taban - 22 * s)} L{f(cx - 28 * s)},{f(taban - 32 * s)} M{f(cx + 15 * s)},{f(taban - 22 * s)} L{f(cx + 28 * s)},{f(taban - 32 * s)}" fill="none" stroke-width="1.6"/>'
    o += f'<path d="M{f(cx - 11 * s)},{f(taban - 32 * s)} C{f(cx - 4 * s)},{f(taban - 29 * s)} {f(cx + 4 * s)},{f(taban - 29 * s)} {f(cx + 11 * s)},{f(taban - 32 * s)} L{f(cx + 11 * s)},{f(taban - 28 * s)} C{f(cx + 4 * s)},{f(taban - 25 * s)} {f(cx - 4 * s)},{f(taban - 25 * s)} {f(cx - 11 * s)},{f(taban - 28 * s)} Z"/>'
    return o


def sapka_boyama():
    # şapka dükkânı vitrini: duvarda askıda üç şapka, rafta iki şapka ve kutu; önde şapkalı kedi ve kardan adam
    out = '<rect x="20" y="40" width="170" height="236" rx="4"/>'
    out += '<path d="M20,40 L190,40 L190,58 L20,58 Z"/>' + ''.join(f'<path d="M{20 + k * 17},58 C{24 + k * 17},68 {33 + k * 17},68 {37 + k * 17},58" fill="#fff"/>' for k in range(10))
    for x in (50, 105, 160):
        out += f'<path d="M{x},74 L{x},82" fill="none"/><circle cx="{x}" cy="73" r="2"/>'
    out += hasir(50, 104, 1.0) + kovboy(105, 104, 1.0) + bere(160, 108, 0.9)
    out += '<path d="M26,150 L184,150 L184,156 L26,156 Z"/>'
    out += silindir(52, 150, 0.95) + asci(105, 150, 0.95) + kutu(158, 150, 1.0)
    out += '<path d="M20,240 L190,240" fill="none"/>'
    out += kedi(62, 262, 1.15) + kep(62, 222, 0.9)
    out += kardan(142, 266, 1.0) + parti(142, 218, 0.85)
    out += gunes(176, 180, 6)
    return S.cerceve() + g(out)


def sapka_afis():
    kenar = g(bere(36, 252, 0.6) + hasir(72, 250, 0.6) + kep(104, 250, 0.7) + parti(138, 252, 0.6) + silindir(172, 252, 0.6))
    ust = g(parti(30, 40, 0.3) + parti(181, 40, 0.3))
    return afis_kalibi(kenar, ust)


def sapka_kolaj():
    out = kes_kutusu(14, 40, 92, 72) + hasir(60, 104, 1.6, True)
    out += kes_kutusu(112, 40, 84, 72) + kovboy(154, 102, 1.4, True)
    out += kes_kutusu(14, 118, 60, 66) + bere(44, 178, 0.95, True)
    out += kes_kutusu(80, 118, 54, 66) + kep(103, 172, 1.05, True)
    out += kes_kutusu(140, 118, 56, 66) + silindir(168, 176, 1.05, True)
    for i, fn in enumerate((lambda x: parti(x + 21, 268, 1.0, True), lambda x: asci(x + 21, 266, 0.95, True),
                            lambda x: kutu(x + 21, 266, 1.0, True), lambda x: gunes(x + 21, 240, 9, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 190, 42, 84) + fn(x)
    return g(out, kal=0.6)


def sapka_odev():
    return odev_kalibi(g(parti(160, 90, 0.42) + bere(176, 90, 0.42), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['sapka-gunu'] = {'boyama': sapka_boyama, 'afis': sapka_afis, 'kolaj': sapka_kolaj, 'odev': sapka_odev}
