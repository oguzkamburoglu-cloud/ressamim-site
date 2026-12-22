"""Özel gün kâğıtları, 5. bölüm (22 Aralık 2026, günlük kütüphane eklemesi):
- Uluslararası Eğitim Günü (24 Ocak 2027, Birleşmiş Milletler).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: dünya küresi, kitaplar, kalemler, okul çantası, okula giden çocuklar.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, flama_dizisi, kes_kutusu, afis_kalibi, gunes
from ozel_gun_cizim2 import cocuk, odev_kalibi, kitap_acik, kitap_yigini, elma

RENKLER = ['#E5484D', '#3D7FE0', '#3BA55C', '#F5A524', '#8E5BD6', '#F78DA7']


def kure(cx, cy, R, renkli=False):
    """Ayaklı dünya küresi: meridyen ve enlem çizgileri, yarım halka tutucu; kıta yerine sade lekeler."""
    out = (f'<path d="M{f(cx - 6)},{f(cy + R + 14)} L{f(cx + 6)},{f(cy + R + 14)} L{f(cx + 3)},{f(cy + R + 6)} '
           f'L{f(cx - 3)},{f(cy + R + 6)} Z"{dol("#B07A3B", renkli)}/>'
           f'<path d="M{f(cx)},{f(cy + R + 6)} L{f(cx)},{f(cy + R + 2)}" fill="none" stroke-width="1.4"/>'
           f'<path d="M{f(cx - R - 5)},{f(cy)} A{f(R + 5)},{f(R + 5)} 0 0 0 {f(cx)},{f(cy + R + 5)}" fill="none" stroke-width="1.6"/>'
           f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#7CC4F2", renkli)}/>')
    out += (f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(R * 0.45)}" ry="{f(R)}" fill="none" stroke-width="0.5"/>'
            f'<path d="M{f(cx)},{f(cy - R)} L{f(cx)},{f(cy + R)} M{f(cx - R)},{f(cy)} L{f(cx + R)},{f(cy)}" fill="none" stroke-width="0.5"/>'
            f'<path d="M{f(cx - R * 0.86)},{f(cy - R * 0.5)} L{f(cx + R * 0.86)},{f(cy - R * 0.5)} '
            f'M{f(cx - R * 0.86)},{f(cy + R * 0.5)} L{f(cx + R * 0.86)},{f(cy + R * 0.5)}" fill="none" stroke-width="0.5"/>')
    yesil = '#7DBE5A'
    out += (f'<path d="M{f(cx - R * 0.6)},{f(cy - R * 0.62)} C{f(cx - R * 0.2)},{f(cy - R * 0.8)} {f(cx - R * 0.05)},{f(cy - R * 0.4)} '
            f'{f(cx - R * 0.3)},{f(cy - R * 0.15)} C{f(cx - R * 0.5)},{f(cy + R * 0.1)} {f(cx - R * 0.8)},{f(cy - R * 0.2)} '
            f'{f(cx - R * 0.6)},{f(cy - R * 0.62)} Z"{dol(yesil, renkli)}/>'
            f'<path d="M{f(cx + R * 0.15)},{f(cy - R * 0.3)} C{f(cx + R * 0.55)},{f(cy - R * 0.45)} {f(cx + R * 0.75)},{f(cy)} '
            f'{f(cx + R * 0.5)},{f(cy + R * 0.35)} C{f(cx + R * 0.35)},{f(cy + R * 0.6)} {f(cx + R * 0.1)},{f(cy + R * 0.3)} '
            f'{f(cx + R * 0.15)},{f(cy - R * 0.3)} Z"{dol(yesil, renkli)}/>'
            f'<path d="M{f(cx - R * 0.45)},{f(cy + R * 0.3)} C{f(cx - R * 0.2)},{f(cy + R * 0.25)} {f(cx - R * 0.1)},{f(cy + R * 0.6)} '
            f'{f(cx - R * 0.3)},{f(cy + R * 0.75)} C{f(cx - R * 0.5)},{f(cy + R * 0.7)} {f(cx - R * 0.6)},{f(cy + R * 0.45)} '
            f'{f(cx - R * 0.45)},{f(cy + R * 0.3)} Z"{dol(yesil, renkli)}/>')
    return out


def kalem(cx, cy, s, aci=0, renk='#F5C518', renkli=False):
    """Kurşun kalem: gövde, ahşap uç, silgi."""
    t = f' transform="rotate({f(aci)} {f(cx)} {f(cy)})"' if aci else ''
    L, w = 40 * s, 3.6 * s
    return (f'<g{t}><rect x="{f(cx - L / 2)}" y="{f(cy - w)}" width="{f(L)}" height="{f(2 * w)}"{dol(renk, renkli)}/>'
            f'<path d="M{f(cx + L / 2)},{f(cy - w)} L{f(cx + L / 2 + 9 * s)},{f(cy)} L{f(cx + L / 2)},{f(cy + w)} Z"{dol("#F1D2A0", renkli)}/>'
            f'<path d="M{f(cx + L / 2 + 6 * s)},{f(cy - w / 3)} L{f(cx + L / 2 + 9 * s)},{f(cy)} L{f(cx + L / 2 + 6 * s)},{f(cy + w / 3)} Z"{dol("#333", renkli)}/>'
            f'<rect x="{f(cx - L / 2 - 6 * s)}" y="{f(cy - w)}" width="{f(6 * s)}" height="{f(2 * w)}" rx="{f(1.4 * s)}"{dol("#F78DA7", renkli)}/>'
            f'<path d="M{f(cx - L / 2)},{f(cy - w)} L{f(cx - L / 2)},{f(cy + w)}" fill="none" stroke-width="0.8"/></g>')


def canta(cx, taban, s, renk='#3D7FE0', renkli=False):
    """Okul çantası: gövde, kapak, ön cep, sap."""
    w, h = 30 * s, 36 * s
    return (f'<path d="M{f(cx - 7 * s)},{f(taban - h)} C{f(cx - 7 * s)},{f(taban - h - 9 * s)} {f(cx + 7 * s)},{f(taban - h - 9 * s)} '
            f'{f(cx + 7 * s)},{f(taban - h)}" fill="none" stroke-width="1.6"/>'
            f'<rect x="{f(cx - w / 2)}" y="{f(taban - h)}" width="{f(w)}" height="{f(h)}" rx="{f(5 * s)}"{dol(renk, renkli)}/>'
            f'<path d="M{f(cx - w / 2)},{f(taban - h + 12 * s)} C{f(cx - w / 2)},{f(taban - h + 2 * s)} {f(cx + w / 2)},{f(taban - h + 2 * s)} '
            f'{f(cx + w / 2)},{f(taban - h + 12 * s)}"{dol("#2C5BB0", renkli)}/>'
            f'<rect x="{f(cx - 9 * s)}" y="{f(taban - 16 * s)}" width="{f(18 * s)}" height="{f(11 * s)}" rx="{f(2.5 * s)}"{dol("#F5C518", renkli)}/>'
            f'<circle cx="{f(cx)}" cy="{f(taban - h + 11 * s)}" r="{f(1.6 * s)}"{dol("#F5C518", renkli)}/>')


def kitapli_cocuk(cx, taban, s, kiz, renk, renkli=False):
    return cocuk(cx, taban, s, kiz, renk, renkli, kol=False) + (
        f'<rect x="{f(cx - 9 * s)}" y="{f(taban - 26 * s)}" width="{f(18 * s)}" height="{f(13 * s)}" rx="{f(1 * s)}"'
        f'{dol(RENKLER[(int(cx) // 7) % 6], renkli)}/>'
        f'<path d="M{f(cx)},{f(taban - 26 * s)} L{f(cx)},{f(taban - 13 * s)}" fill="none" stroke-width="0.6"/>')


def eg_boyama():
    out = kure(105, 98, 34)
    out += gunes(30, 58, 9)
    out += kitap_acik(48, 150, 0.9) + kitap_acik(162, 150, 0.9)
    out += kalem(46, 110, 0.7, -30, None) + kalem(164, 110, 0.7, 210, None)
    out += flama_dizisi(14, 196, 176, 6, [None] * 12)
    for x, kiz in ((40, False), (78, True), (132, False), (170, True)):
        out += kitapli_cocuk(x, 252, 1.25, kiz, None)
    out += canta(105, 252, 1.05)
    out += '<path d="M14,252 L196,252" fill="none"/>'
    return S.cerceve() + g(out)


def eg_afis():
    kenar = g(kalem(40, 236, 0.6, -20) + kalem(170, 236, 0.6, 200) + kitap_yigini(105, 246, 0.6))
    ust = ''
    return afis_kalibi(kenar, ust)


def eg_kolaj():
    out = kes_kutusu(14, 40, 86, 96) + kure(57, 82, 30, True)
    out += kes_kutusu(106, 40, 90, 96) + kitap_yigini(151, 100, 1.4, True) + kitap_acik(151, 120, 0.9, True)
    for i in range(3):
        x = 14 + i * 61
        out += kes_kutusu(x, 142, 57, 46) + canta(x + 28.5, 184, 0.95, RENKLER[i * 2], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 194, 42, 52) + kitapli_cocuk(x + 21, 242, 1.0, i % 2 == 1, RENKLER[(i * 2 + 1) % 6], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 252, 42, 24)
        if i < 2:
            out += kalem(x + 18, 264, 0.6, 0, RENKLER[i + 2], True)
        else:
            out += elma(x + 21, 264, 0.8, True)
    return g(out, kal=0.6)


def eg_odev():
    return odev_kalibi(g(kure(176, 58, 8) + kitap_acik(34, 60, 0.35), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['uluslararasi-egitim-gunu'] = {'boyama': eg_boyama, 'afis': eg_afis, 'kolaj': eg_kolaj, 'odev': eg_odev}
