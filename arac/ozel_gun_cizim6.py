"""Özel gün kâğıtları, 6. bölüm (23 Aralık 2026, günlük kütüphane eklemesi):
- Dünya Braille Günü (4 Ocak 2027, Birleşmiş Milletler).

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Simgeler: kabarık noktalı açık kitap, parmaklarıyla okuyan eller, altılı nokta hücreleri, kitap okuyan çocuklar.
Nokta hücreleri süs olarak dizildi; belirli bir harf ya da sözcük yazmaz.
"""
import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, flama_dizisi, kes_kutusu, afis_kalibi, gunes, el
from ozel_gun_cizim2 import cocuk, odev_kalibi, kitap_acik, kitap_yigini

RENKLER = ['#E5484D', '#3D7FE0', '#3BA55C', '#F5A524', '#8E5BD6', '#F78DA7']
# 2×3 hücrelerde dolu noktalar (süs deseni)
DESEN = [(1, 0, 1, 1, 0, 1), (1, 1, 0, 0, 1, 1), (0, 1, 1, 1, 1, 0), (1, 0, 0, 1, 1, 1), (1, 1, 1, 0, 0, 1),
         (0, 1, 0, 1, 1, 1)]


def hucre(x, y, s, desen, renk='#222', renkli=False):
    """Altı noktalı hücre: dolu noktalar büyük, boşlar küçük halka."""
    out = ''
    for i, dolu in enumerate(desen):
        cx = x + (i // 3) * 4 * s
        cy = y + (i % 3) * 4 * s
        if dolu:
            out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(1.5 * s)}"{dol(renk, renkli) if renkli else " fill=\"#fff\""}/>'
        else:
            out += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(0.5 * s)}" fill="#999" stroke="none"/>'
    return out


def noktali_kitap(cx, cy, s, renkli=False):
    out = kitap_acik(cx, cy, s, renkli, cizgili=False)
    k = 0
    for sat in range(3):
        for sut in range(3):
            for yon in (-1, 1):
                x = cx + yon * (6 * s + sut * 7 * s) - (4 * s if yon < 0 else 0) - (0 if yon > 0 else 0)
                if yon < 0:
                    x = cx - 24 * s + sut * 7 * s
                y = cy - 9 * s + sat * 7 * s
                out += hucre(x, y, s * 0.45, DESEN[k % len(DESEN)], RENKLER[k % 6], renkli)
                k += 1
    return out


def okuyan_eller(cx, cy, s, renkli=False):
    """Kitabın üstünde parmak uçlarıyla okuyan iki el."""
    return el(cx - 12 * s, cy, s * 0.75, renkli=renkli, aci=-14) + el(cx + 12 * s, cy, s * 0.75, renkli=renkli, aci=14)


def braille_boyama():
    out = gunes(30, 58, 9)
    out += flama_dizisi(50, 196, 50, 6, [None] * 10)
    out += noktali_kitap(105, 130, 2.3)
    out += okuyan_eller(105, 116, 1.6)
    # kitabın altında bir sıra büyük nokta hücresi
    out += ''.join(hucre(30 + i * 29, 170, 2.4, DESEN[i]) for i in range(6))
    for x, kiz in ((36, False), (76, True), (134, False), (174, True)):
        out += cocuk(x, 252, 1.25, kiz, None)
    out += kitap_yigini(105, 252, 0.9)
    out += '<path d="M14,252 L196,252" fill="none"/>'
    return S.cerceve() + g(out)


def braille_afis():
    kenar = g(hucre(34, 226, 3, DESEN[2]) + hucre(162, 226, 3, DESEN[3]) + noktali_kitap(105, 236, 0.75))
    return afis_kalibi(kenar, '')


def braille_kolaj():
    out = kes_kutusu(14, 40, 120, 96) + noktali_kitap(74, 88, 1.9, True)
    out += kes_kutusu(140, 40, 56, 96) + okuyan_eller(168, 92, 1.3, True)
    for i in range(6):
        x = 14 + i * 31
        out += kes_kutusu(x, 142, 27, 40) + hucre(x + 9, 152, 2.2, DESEN[i], RENKLER[i], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 188, 42, 56) + cocuk(x + 21, 238, 1.05, i % 2 == 1, RENKLER[(i * 2 + 1) % 6], True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 250, 42, 26) + kitap_yigini(x + 21, 272, 0.6, True)
    return g(out, kal=0.6)


def braille_odev():
    return odev_kalibi(g(hucre(172, 50, 1.6, DESEN[0]) + noktali_kitap(38, 60, 0.35), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['dunya-braille-gunu'] = {'boyama': braille_boyama, 'afis': braille_afis, 'kolaj': braille_kolaj,
                                     'odev': braille_odev}
