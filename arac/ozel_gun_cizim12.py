"""Özel gün kâğıtları, 12. bölüm (29 Aralık 2026, günlük kütüphane eklemesi):
- Dünyanın Dönüşü Günü (Earth's Rotation Day): 8 Ocak 1851'de Léon Foucault'nun sarkaçla Dünya'nın kendi
  çevresinde döndüğünü göstermesinin anıldığı gün. Gece ile gündüzün nasıl oluştuğunu anlatır.

Kural (Oguz, 14 Aralık 2026): kişi portresi yok; simgeler. Kâğıtlar dilsizdir (yazı ve rakam yok).
Hilal + yıldız birlikte kullanılmaz: Ay hep dolunay.
Simgeler: dönen Dünya (kıta lekeli küre ve eğik eksen), dönüş oku, Güneş, dolunay, yıldızlar, sarkaç, gece-gündüz evi.
"""
import math

import etkinlik_sayfa as S
from etkinlik_cizim import f
from ozel_gun_cizim import g, dol, kes_kutusu, afis_kalibi, gunes, bulut, yildiz5
from ozel_gun_cizim2 import odev_kalibi

KITA = ('M-14,-20 C-6,-24 4,-20 2,-12 C0,-6 -8,-6 -10,0 C-12,6 -18,4 -20,-4 C-22,-12 -20,-17 -14,-20 Z',
        'M6,-4 C14,-6 22,0 20,8 C18,16 10,22 6,16 C4,10 0,4 6,-4 Z',
        'M-6,10 C-2,10 0,16 -4,20 C-8,22 -12,18 -10,14 Z')


def dunya(cx, cy, R, renkli=False, eksen=True):
    """Kıta lekeli Dünya küresi; eğik eksen çizgisi ve kutup noktaları."""
    s = R / 26
    out = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#7EC8F5", renkli)}/>'
    out += (f'<g transform="translate({f(cx)} {f(cy)}) scale({s:.4f})">'
            + ''.join(f'<path d="{d}"{dol("#3BA55C", renkli)}/>' for d in KITA) + '</g>')
    out += (f'<path d="M{f(cx - R)},{f(cy)} C{f(cx - R * 0.5)},{f(cy + R * 0.28)} {f(cx + R * 0.5)},{f(cy + R * 0.28)} '
            f'{f(cx + R)},{f(cy)}" fill="none" stroke-width="0.6" stroke-dasharray="2 1.5"/>')
    if eksen:
        a = math.radians(23.5)
        dx, dy = math.sin(a) * (R + 9), math.cos(a) * (R + 9)
        out += f'<path d="M{f(cx - dx)},{f(cy + dy)} L{f(cx + dx)},{f(cy - dy)}" fill="none" stroke-width="1.2"/>'
        out += f'<circle cx="{f(cx + dx)}" cy="{f(cy - dy)}" r="1.6" fill="#222"/>'
    return out


def donus_oku(cx, cy, rx, ry, renkli=False):
    """Kürenin önünden geçen, ucu oklu eğri (dönüş yönü: batıdan doğuya)."""
    x0, x1 = cx - rx, cx + rx
    return (f'<path d="M{f(x0)},{f(cy)} C{f(x0)},{f(cy + ry)} {f(x1)},{f(cy + ry)} {f(x1)},{f(cy)}" fill="none" '
            f'stroke="#E5484D" stroke-width="1.6"/>'
            f'<path d="M{f(x1 - 4)},{f(cy + 3)} L{f(x1 + 0.5)},{f(cy - 5)} L{f(x1 + 4)},{f(cy + 4)} Z" '
            f'fill="#E5484D" stroke="#E5484D" stroke-width="0.6"/>')


def ay(cx, cy, R, renkli=False):
    """Dolunay ve krater lekeleri."""
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#EDEDED", renkli)}/>'
            + ''.join(f'<circle cx="{f(cx + a * R)}" cy="{f(cy + b * R)}" r="{f(c * R)}"{dol("#CFCFCF", renkli)}/>'
                      for a, b, c in ((-0.35, -0.25, 0.2), (0.3, 0.1, 0.16), (-0.1, 0.4, 0.12))))


def sarkac(cx, ust, boy, renkli=False):
    """Tavana asılı sarkaç; altındaki kum üstünde gidip gelmenin izleri."""
    out = f'<path d="M{f(cx - 16)},{f(ust)} L{f(cx + 16)},{f(ust)}" stroke-width="2.4"/>'
    out += f'<path d="M{f(cx)},{f(ust)} L{f(cx + 6)},{f(ust + boy)}" fill="none"/>'
    out += f'<circle cx="{f(cx + 6.5)}" cy="{f(ust + boy + 6)}" r="6"{dol("#F28C28", renkli)}/>'
    y = ust + boy + 20
    out += f'<ellipse cx="{f(cx)}" cy="{f(y)}" rx="22" ry="6"{dol("#F6E2B3", renkli)}/>'
    out += ''.join(f'<path transform="translate({f(cx)} {f(y)}) rotate({a})" d="M-16,0 L16,0" fill="none" '
                   f'stroke-width="0.5"/>' for a in (-20, -8, 4, 16))
    return out


def ev(cx, taban, s, renkli=False, gece=False):
    pen = '#F5C518' if gece else '#BFE3F5'
    out = (f'<path d="M{f(cx - 14 * s)},{f(taban)} L{f(cx - 14 * s)},{f(taban - 20 * s)} L{f(cx)},{f(taban - 34 * s)} '
           f'L{f(cx + 14 * s)},{f(taban - 20 * s)} L{f(cx + 14 * s)},{f(taban)} Z"{dol("#F8D9DC", renkli)}/>')
    out += f'<rect x="{f(cx - 9 * s)}" y="{f(taban - 16 * s)}" width="{f(7 * s)}" height="{f(7 * s)}"{dol(pen, renkli)}/>'
    out += f'<rect x="{f(cx + 2 * s)}" y="{f(taban - 14 * s)}" width="{f(6 * s)}" height="{f(14 * s)}"{dol("#C9A26B", renkli)}/>'
    return out


def donus_boyama():
    # sol yarı gündüz (güneş, bulut), sağ yarı gece (dolunay, yıldızlar); ortada dönen Dünya
    out = '<path d="M105,32 L105,276" fill="none" stroke-width="0.6" stroke-dasharray="2.4 1.8"/>'
    out += gunes(40, 62, 14) + bulut(72, 96, 34, 13)
    out += ay(170, 58, 12) + ''.join(yildiz5(x, y, r) for x, y, r in ((140, 46, 4), (186, 92, 4.5), (150, 96, 3.5), (130, 72, 3)))
    out += dunya(105, 152, 46) + donus_oku(105, 150, 58, 40)
    out += '<path d="M14,250 C50,240 90,244 105,246 C120,244 160,240 196,250 L196,276 L14,276 Z"/>'
    out += ev(56, 252, 1.3) + ev(154, 252, 1.3, gece=True)
    out += ''.join(f'<path d="M{x},252 L{x},236" fill="none"/><circle cx="{x}" cy="232" r="7"/>' for x in (28, 84))
    out += ''.join(f'<path d="M{x},252 L{x},236" fill="none"/><circle cx="{x}" cy="232" r="7"/>' for x in (126, 182))
    out += ''.join(yildiz5(x, y, 3) for x, y in ((120, 212), (176, 206), (194, 226)))
    return S.cerceve() + g(out)


def donus_afis():
    kenar = g(gunes(36, 238, 8) + dunya(72, 240, 11, eksen=False) + ay(106, 240, 9) + dunya(140, 240, 11, eksen=False)
              + yildiz5(176, 240, 9))
    ust = g(yildiz5(30, 34, 6) + yildiz5(181, 34, 6))
    return afis_kalibi(kenar, ust)


def donus_kolaj():
    out = kes_kutusu(14, 40, 92, 92) + dunya(60, 86, 34, True)
    out += kes_kutusu(112, 40, 84, 92) + sarkac(150, 50, 46, True)
    out += kes_kutusu(14, 138, 60, 60) + gunes(44, 168, 16, True)
    out += kes_kutusu(80, 138, 54, 60) + ay(107, 168, 18, True)
    out += kes_kutusu(140, 138, 56, 60) + ''.join(yildiz5(x, y, r, '#F5C518', True) for x, y, r in ((158, 156, 8), (180, 170, 7), (162, 184, 6)))
    for i, fn in enumerate((lambda x: ev(x + 21, 268, 1.1, True), lambda x: ev(x + 21, 268, 1.1, True, gece=True),
                            lambda x: bulut(x + 21, 246, 30, 12, renkli=True),
                            lambda x: donus_oku(x + 21, 240, 16, 12, True))):
        x = 14 + i * 46
        out += kes_kutusu(x, 210, 42, 64) + fn(x)
    return g(out, kal=0.6)


def donus_odev():
    return odev_kalibi(g(dunya(170, 78, 11, eksen=False) + gunes(140, 74, 4), kal=0.8))


def kayit(KAGITLAR):
    KAGITLAR['dunyanin-donusu-gunu'] = {'boyama': donus_boyama, 'afis': donus_afis, 'kolaj': donus_kolaj,
                                        'odev': donus_odev}
