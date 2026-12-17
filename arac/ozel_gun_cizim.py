"""Özel gün kâğıtları (A4, mm): boyama sayfası, afiş şablonu, renkli kolaj parçaları.

Kural (Oguz, 14 Aralık 2026): siyasi ya da dinî kişilerin portresi YOK; bayrak, anıt, çiçek ve simgeler.
Bütün çizimler bu depo için elle yazıldı. Kâğıtlar dilsizdir (yazı yok), aynı PDF her dilde kullanılır.
"""
import math

import etkinlik_sayfa as S
from etkinlik_cizim import f, yildiz

K = '#222'


# ---------------- Temel parçalar ----------------

def g(icerik, x=0, y=0, s=1.0, aci=0, kal=1.1, renk=K):
    """Çizgi grubu: beyaz dolgu, koyu çizgi (renkli parçalar dolguyu kendileri verir)."""
    t = f'translate({f(x)} {f(y)})' + (f' rotate({f(aci)})' if aci else '') + (f' scale({s:.4f})' if s != 1 else '')
    return (f'<g transform="{t}" fill="#fff" stroke="{renk}" stroke-width="{f(kal)}" stroke-linejoin="round" '
            f'stroke-linecap="round">{icerik}</g>')


def dol(renk, renkli):
    return f' fill="{renk}"' if renkli else ''


def poly(pts, renk=None, renkli=False):
    return f'<path d="M{" L".join(f"{f(x)},{f(y)}" for x, y in pts)} Z"{dol(renk, renkli)}/>'


def hilal(cx, cy, R, r2, d, aci, renk=None, renkli=False):
    """Hilal: R yarıçaplı daireden, merkezi aci yönünde d kaymış r2 daire çıkarılır."""
    x = (d * d + R * R - r2 * r2) / (2 * d)
    y = math.sqrt(max(R * R - x * x, 0.01))
    buyuk = 1 if x > d else 0
    yol = (f'M{f(x)},{f(-y)} A{f(R)},{f(R)} 0 1 0 {f(x)},{f(y)} A{f(r2)},{f(r2)} 0 {buyuk} 1 {f(x)},{f(-y)} Z')
    return f'<path transform="translate({f(cx)} {f(cy)}) rotate({f(aci)})" d="{yol}"{dol(renk, renkli)}/>'


def yildiz5(cx, cy, R, renk='#fff', renkli=False, aci=-90):
    return poly(yildiz(cx, cy, R, R * 0.42, 5, aci), renk, renkli)


def kalp(cx, cy, s, renk='#E5484D', renkli=False):
    d = 'M0,6 C-9,-1 -10,-8 -5,-10 C-2,-11 0,-9 0,-6 C0,-9 2,-11 5,-10 C10,-8 9,-1 0,6 Z'
    return f'<path transform="translate({f(cx)} {f(cy)}) scale({s:.3f})" d="{d}"{dol(renk, renkli)}/>'


def bulut(cx, cy, w, h, renk='#DCEBFA', renkli=False, n=9):
    """Tümsekli bulut (yazı yazılacak hayal bulutu)."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        pts.append((cx + w / 2 * math.cos(a), cy + h / 2 * math.sin(a)))
    d = f'M{f(pts[0][0])},{f(pts[0][1])}'
    for i in range(n):
        x2, y2 = pts[(i + 1) % n]
        rr = math.dist(pts[i], (x2, y2)) * 0.62
        d += f' A{f(rr)},{f(rr)} 0 0 1 {f(x2)},{f(y2)}'
    return f'<path d="{d} Z"{dol(renk, renkli)}/>'


def cicek5(cx, cy, s, yaprak='#fff', orta='#F5C518', renkli=False, n=5):
    """Beş yapraklı küçük çiçek (yasemin)."""
    out = ''
    for i in range(n):
        a = i * 360 / n
        out += (f'<ellipse cx="0" cy="{f(-5.2 * s)}" rx="{f(3 * s)}" ry="{f(5 * s)}" '
                f'transform="translate({f(cx)} {f(cy)}) rotate({f(a)})"{dol(yaprak, renkli)}/>')
    return out + f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(2.2 * s)}"{dol(orta, renkli)}/>'


def nilufer(cx, cy, s, renk='#F7A1C4', renkli=False):
    """Nilüfer (lotus): ortada uzun yaprak, yanlarda ikişer yaprak, altta su çizgisi."""
    out = ''
    for aci, boy, gen in ((-62, 15, 5.5), (62, 15, 5.5), (-32, 19, 6.5), (32, 19, 6.5), (0, 22, 7)):
        out += (f'<path transform="translate({f(cx)} {f(cy)}) rotate({aci}) scale({s:.3f})" '
                f'd="M0,0 C{-gen},{-boy * .35} {-gen * .6},{-boy * .8} 0,{-boy} C{gen * .6},{-boy * .8} {gen},{-boy * .35} 0,0 Z"'
                f'{dol(renk, renkli)}/>')
    out += (f'<path d="M{f(cx - 24 * s)},{f(cy + 2 * s)} q{f(6 * s)},{f(-3 * s)} {f(12 * s)},0 t{f(12 * s)},0 '
            f't{f(12 * s)},0 t{f(12 * s)},0" fill="none" stroke="#3D7FE0" stroke-width="{f(1.1)}"/>')
    return out


def ucurtma(cx, cy, s, renk1='#E5484D', renk2='#F5C518', renkli=False, aci=0):
    """Eşkenar dörtgen uçurtma, çapraz çıtalar ve fiyonklu kuyruk."""
    a, b = 13 * s, 17 * s
    ic = (f'<path d="M0,{f(-b)} L{f(a)},0 L0,{f(b * 1.1)} L{f(-a)},0 Z"{dol(renk1, renkli)}/>'
          f'<path d="M0,{f(-b)} L{f(a)},0 L0,0 Z"{dol(renk2, renkli)}/>'
          f'<path d="M{f(-a)},0 L0,{f(b * 1.1)} L0,0 Z"{dol(renk2, renkli)}/>'
          f'<path d="M0,{f(-b)} L0,{f(b * 1.1)} M{f(-a)},0 L{f(a)},0" fill="none"/>'
          f'<path d="M0,{f(b * 1.1)} c{f(4 * s)},{f(6 * s)} {f(-4 * s)},{f(10 * s)} 0,{f(16 * s)} '
          f's{f(-4 * s)},{f(10 * s)} 0,{f(16 * s)}" fill="none"/>')
        # kuyruk fiyonkları
    for k, (fx, fy) in enumerate(((0, b * 1.1 + 8 * s), (0, b * 1.1 + 24 * s))):
        ic += (f'<path d="M{f(fx)},{f(fy)} l{f(-4 * s)},{f(-2.4 * s)} l0,{f(4.8 * s)} Z '
               f'M{f(fx)},{f(fy)} l{f(4 * s)},{f(-2.4 * s)} l0,{f(4.8 * s)} Z"'
               f'{dol(renk1 if k % 2 == 0 else renk2, renkli)}/>')
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({f(aci)})">{ic}</g>'


def guvercin(cx, cy, s, renkli=False, ayna=False):
    """Barış güvercini: gövde, kanat, kuyruk, gaga ve zeytin dalı."""
    sx = -s if ayna else s
    ic = ('<path d="M-22,4 L-34,-2 L-33,8 L-24,10 Z"/>'                       # kuyruk
          '<path d="M-24,6 C-18,-6 2,-10 14,-4 C20,-1 22,4 18,8 C8,16 -12,16 -24,6 Z"/>'  # gövde
          '<circle cx="15" cy="-3" r="6.5"/>'                                     # baş
          '<path d="M20.5,-4 L27,-2.4 L20.5,-0.6 Z"' + dol('#F5A623', renkli) + '/>'  # gaga
          '<circle cx="16.5" cy="-4.5" r="0.9" fill="#222" stroke="none"/>'
          '<path d="M-8,2 C-14,-16 -2,-30 10,-34 C8,-22 6,-8 4,2 Z"/>'          # kanat
          '<path d="M-2,-6 C0,-14 3,-22 8,-28 M-6,-4 C-6,-12 -3,-20 2,-26" fill="none"/>'
          '<path d="M26,-2 C32,0 36,4 38,9" fill="none" stroke="#3BA55C"/>'      # zeytin dalı
          + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="1.6" ry="3.2" transform="rotate({a} {x} {y})"'
                    f'{dol("#3BA55C", renkli)}/>' for x, y, a in ((31, -2.5, 50), (34, 1, -40), (36, 5, 40))))
    return f'<g transform="translate({f(cx)} {f(cy)}) scale({f(sx)} {f(s)})">{ic}</g>'


def el(cx, cy, s, renk='#E0AC69', renkli=False, aci=0):
    """Açık el (avuç içi): dört parmak + başparmak + avuç."""
    ic = ''
    for x, boy in ((-6.6, 13), (-2.2, 15.5), (2.2, 15), (6.6, 12)):
        ic += f'<rect x="{f(x - 2)}" y="{f(-boy)}" width="4" height="{f(boy + 4)}" rx="2"{dol(renk, renkli)}/>'
    ic += f'<rect x="-8.8" y="-3" width="17.6" height="16" rx="6"{dol(renk, renkli)}/>'
    ic = f'<rect x="-11.5" y="-1" width="4.4" height="13" rx="2.2" transform="rotate(-32 -8.5 10)"{dol(renk, renkli)}/>' + ic
    return f'<g transform="translate({f(cx)} {f(cy)}) rotate({f(aci)}) scale({s:.3f})">{ic}</g>'


def flama_dizisi(x0, x1, y, sarkma, renkler, renkli=False, boy=11):
    """İpe dizili üçgen flamalar."""
    n = len(renkler)
    out = f'<path d="M{f(x0)},{f(y)} Q{f((x0 + x1) / 2)},{f(y + 2 * sarkma)} {f(x1)},{f(y)}" fill="none"/>'
    for i, rk in enumerate(renkler):
        t0, t1 = (i + 0.15) / n, (i + 0.85) / n

        def nok(t):
            return ((1 - t) ** 2 * x0 + 2 * (1 - t) * t * (x0 + x1) / 2 + t * t * x1,
                    (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + 2 * sarkma) + t * t * y)
        a, b = nok(t0), nok(t1)
        uc = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + boy)
        out += poly([a, b, uc], rk, renkli)
    return out


def gunes(cx, cy, R, renkli=False):
    isin = ''.join(f'<path transform="translate({f(cx)} {f(cy)}) rotate({a})" d="M0,{f(-R - 3)} L0,{f(-R - 8)}" '
                   f'fill="none"/>' for a in range(0, 360, 30))
    return isin + f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}"{dol("#F5C518", renkli)}/>'


# ---------------- Bayraklar ----------------

def bayrak_pk(x, y, w, renkli=False):
    """Pakistan bayrağı (oran 3:2): direk tarafında beyaz şerit, yeşilde beyaz hilal ve beş köşeli yıldız."""
    h = w * 2 / 3
    yesil = '#01411C'
    gx = x + w / 4
    cx, cy = gx + (w * 3 / 4) / 2, y + h / 2
    out = (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w / 4)}" height="{f(h)}"/>'
           f'<rect x="{f(gx)}" y="{f(y)}" width="{f(w * 3 / 4)}" height="{f(h)}"{dol(yesil, renkli)}/>')
    R = h * 0.3
    out += hilal(cx, cy, R, R * 0.84, R * 0.3, -45, '#fff', renkli)
    sx, sy = cx + R * 0.55, cy - R * 0.55
    out += yildiz5(sx, sy, R * 0.32, '#fff', renkli, aci=-45 - 90 + 18)
    return out


def bayrak_in(x, y, w, renkli=False):
    """Hindistan bayrağı (3:2): turuncu, beyaz, yeşil; ortada 24 kollu lacivert çark."""
    h = w * 2 / 3
    out = ''
    for i, rk in enumerate(('#FF9933', '#fff', '#138808')):
        out += f'<rect x="{f(x)}" y="{f(y + i * h / 3)}" width="{f(w)}" height="{f(h / 3)}"{dol(rk, renkli)}/>'
    cx, cy, R = x + w / 2, y + h / 2, h / 3 * 0.42
    lac = '#000080'
    kol = ''.join(f'<path d="M{f(cx)},{f(cy)} L{f(cx + R * math.cos(math.radians(a * 15)))},'
                  f'{f(cy + R * math.sin(math.radians(a * 15)))}" fill="none" stroke-width="0.35"'
                  f'{" stroke=\"" + lac + "\"" if renkli else ""}/>' for a in range(24))
    st = f' stroke="{lac}"' if renkli else ''
    return out + f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(R)}" fill="none"{st}/>{kol}'


def direk(x, y0, y1, ust=2.2):
    return (f'<path d="M{f(x)},{f(y0)} L{f(x)},{f(y1)}" fill="none" stroke-width="1.6"/>'
            f'<circle cx="{f(x)}" cy="{f(y0 - ust)}" r="{f(ust)}"/>')


# ---------------- Anıtlar (sade) ----------------

def mezar_i_kaid(cx, taban, s):
    """Karaçi'deki anıt mezarın sade çizimi: basamaklı kaide, kemerli kübik gövde, yarım küre kubbe."""
    w = 70 * s
    out = ''
    for i, (gen, yuk) in enumerate(((1.5, 5), (1.3, 5), (1.12, 5))):
        out += f'<rect x="{f(cx - w * gen / 2)}" y="{f(taban - (i + 1) * yuk * s)}" width="{f(w * gen)}" height="{f(yuk * s)}"/>'
    ust = taban - 15 * s
    gov_h = 46 * s
    out += f'<rect x="{f(cx - w / 2)}" y="{f(ust - gov_h)}" width="{f(w)}" height="{f(gov_h)}"/>'
    # sivri kemer (ortada büyük)
    kw, kh = 26 * s, 36 * s
    out += (f'<path d="M{f(cx - kw / 2)},{f(ust)} L{f(cx - kw / 2)},{f(ust - kh * 0.6)} '
            f'Q{f(cx - kw / 2)},{f(ust - kh * 0.95)} {f(cx)},{f(ust - kh)} '
            f'Q{f(cx + kw / 2)},{f(ust - kh * 0.95)} {f(cx + kw / 2)},{f(ust - kh * 0.6)} L{f(cx + kw / 2)},{f(ust)} Z"/>')
    out += (f'<path d="M{f(cx - kw / 2 + 4 * s)},{f(ust)} L{f(cx - kw / 2 + 4 * s)},{f(ust - kh * 0.55)} '
            f'Q{f(cx - kw / 2 + 4 * s)},{f(ust - kh * 0.82)} {f(cx)},{f(ust - kh * 0.86)} '
            f'Q{f(cx + kw / 2 - 4 * s)},{f(ust - kh * 0.82)} {f(cx + kw / 2 - 4 * s)},{f(ust - kh * 0.55)} '
            f'L{f(cx + kw / 2 - 4 * s)},{f(ust)}" fill="none"/>')
    # kubbe ve kasnak
    ky = ust - gov_h
    out += f'<rect x="{f(cx - w * 0.36)}" y="{f(ky - 5 * s)}" width="{f(w * 0.72)}" height="{f(5 * s)}"/>'
    R = w * 0.33
    out += f'<path d="M{f(cx - R)},{f(ky - 5 * s)} A{f(R)},{f(R * 0.95)} 0 0 1 {f(cx + R)},{f(ky - 5 * s)} Z"/>'
    out += (f'<path d="M{f(cx)},{f(ky - 5 * s - R * 0.95)} L{f(cx)},{f(ky - 5 * s - R * 0.95 - 7 * s)}" fill="none"/>'
            f'<circle cx="{f(cx)}" cy="{f(ky - 5 * s - R * 0.95 - 8.5 * s)}" r="{f(1.6 * s)}"/>')
    return out


def hindistan_kapisi(cx, taban, s):
    """Yeni Delhi'deki anıt kemerin sade çizimi."""
    w, h = 54 * s, 70 * s
    out = f'<rect x="{f(cx - w / 2)}" y="{f(taban - h)}" width="{f(w)}" height="{f(h)}"/>'
    out += f'<rect x="{f(cx - w / 2 - 3 * s)}" y="{f(taban - h - 4 * s)}" width="{f(w + 6 * s)}" height="{f(6 * s)}"/>'
    out += f'<rect x="{f(cx - w * 0.36)}" y="{f(taban - h - 14 * s)}" width="{f(w * 0.72)}" height="{f(10 * s)}"/>'
    out += (f'<path d="M{f(cx - 9 * s)},{f(taban - h - 14 * s)} A{f(9 * s)},{f(6 * s)} 0 0 1 {f(cx + 9 * s)},'
            f'{f(taban - h - 14 * s)} Z"/>')
    aw, ah = 22 * s, 50 * s
    out += (f'<path d="M{f(cx - aw / 2)},{f(taban)} L{f(cx - aw / 2)},{f(taban - ah + aw / 2)} '
            f'A{f(aw / 2)},{f(aw / 2)} 0 0 1 {f(cx + aw / 2)},{f(taban - ah + aw / 2)} L{f(cx + aw / 2)},{f(taban)} Z"/>')
    for yy in (0.55, 0.75):
        out += f'<path d="M{f(cx - w / 2)},{f(taban - h * yy)} L{f(cx - aw / 2)},{f(taban - h * yy)} M{f(cx + aw / 2)},{f(taban - h * yy)} L{f(cx + w / 2)},{f(taban - h * yy)}" fill="none"/>'
    out += f'<rect x="{f(cx - w / 2 - 6 * s)}" y="{f(taban)}" width="{f(w + 12 * s)}" height="{f(4 * s)}"/>'
    return out


# ---------------- Kâğıt işaretleri (dilsiz yönerge) ----------------

def isaret_afis():
    Y = 21
    return (f'<rect x="84" y="{Y - 9}" width="24" height="18" rx="1.5" fill="#fff" stroke="{K}" stroke-width="0.6"/>'
            f'<rect x="86.5" y="{Y - 7}" width="19" height="4" rx="1" fill="#F5C518" stroke="{K}" stroke-width="0.4"/>'
            f'<rect x="86.5" y="{Y - 1.5}" width="19" height="8.5" rx="1" fill="#DCEBFA" stroke="{K}" stroke-width="0.4"/>'
            f'<circle cx="92" cy="{Y + 2.5}" r="2" fill="#E5484D"/>'
            + S.kalem(122, Y + 4, 0.9))


def isaret_kolaj():
    Y = 21
    makas = (f'<g transform="translate(80 {Y})" stroke="{K}" stroke-width="0.6" fill="#fff">'
             f'<circle cx="-3" cy="3.5" r="2.4" fill="#E5484D"/><circle cx="-3" cy="-3.5" r="2.4" fill="#E5484D"/>'
             f'<path d="M-1,2.6 L9,-1.6 M-1,-2.6 L9,1.6" fill="none" stroke-width="0.9"/></g>')
    kesik = (f'<rect x="92" y="{Y - 6}" width="13" height="12" rx="1.5" fill="#3BA55C" stroke="{K}" stroke-width="0.5"/>'
             f'<rect x="90" y="{Y - 8}" width="17" height="16" rx="2" fill="none" stroke="#888" stroke-width="0.5" '
             f'stroke-dasharray="1.4 1"/>')
    yapistir = (f'<rect x="118" y="{Y - 7}" width="7" height="13" rx="1.2" fill="#F5C518" stroke="{K}" stroke-width="0.5"/>'
                f'<rect x="118" y="{Y - 10}" width="7" height="4" rx="1" fill="#E5484D" stroke="{K}" stroke-width="0.5"/>')
    return makas + kesik + S._ok(108.5, Y, 6) + yapistir


# ---------------- Kâğıt kalıpları ----------------

def kes_kutusu(x, y, w, h):
    """Kesilecek parçanın çevresindeki kesik çizgi."""
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="2.5" fill="none" stroke="#999" '
            f'stroke-width="0.45" stroke-dasharray="1.6 1.2"/>')


def afis_kalibi(kenar_svg, alt_svg):
    """Afiş şablonu: üstte başlık şeridi, ortada büyük resim alanı, kenarlarda ve altta boyanacak simgeler,
    en altta yazı çizgileri."""
    serit = ('<path d="M20,44 L190,44 L184,52 L190,60 L20,60 L26,52 Z" fill="#fff" stroke="#222" stroke-width="1"/>'
             '<path d="M28,52 L182,52" stroke="#bbb" stroke-width="0.4" stroke-dasharray="1.5 1.5"/>')
    alan = '<rect x="22" y="68" width="166" height="150" rx="6" fill="#fff" stroke="#222" stroke-width="1.2"/>'
    cizgiler = ''.join(f'<path d="M30,{y} L180,{y}" stroke="#bbb" stroke-width="0.5"/>' for y in (254, 264, 274))
    return serit + alan + kenar_svg + alt_svg + cizgiler


# ---------------- Günler ----------------

def pk_boyama():
    out = mezar_i_kaid(105, 250, 1.25)
    out += '<path d="M14,250 L196,250" fill="none"/>'
    out += direk(40, 92, 250) + bayrak_pk(40, 92, 48)
    out += flama_dizisi(16, 194, 58, 10, [None] * 12)
    for x, y, s in ((24, 236, 1.2), (170, 236, 1.2), (186, 222, 1), (60, 240, 0.9), (150, 241, 0.9)):
        out += cicek5(x, y, s)
    out += yildiz5(168, 100, 7) + hilal(150, 110, 10, 8.4, 3, -45)
    return S.cerceve() + g(out)


def pk_afis():
    kenar = (g(bayrak_pk(30, 228, 24) + bayrak_pk(156, 228, 24) + cicek5(105, 236, 1.3) + cicek5(86, 238, 1)
               + cicek5(124, 238, 1)))
    ust = g(hilal(30, 52, 5, 4.2, 1.6, -45) + yildiz5(181, 52, 5))
    return afis_kalibi(kenar, ust)


def pk_kolaj():
    yesil = '#01411C'
    out = kes_kutusu(14, 40, 104, 74) + bayrak_pk(18, 44, 96, True)
    out += kes_kutusu(124, 40, 72, 74) + mezar_i_kaid(160, 107, 0.62).replace('<rect', '<rect fill="#F1ECE2"').replace('<path d="M', '<path fill="#F1ECE2" d="M', 3)
    # küçük bayraklar
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 120, 42, 32) + bayrak_pk(x + 3, 123, 36, True)
    # hilal ve yıldızlar
    for i in range(3):
        x = 20 + i * 30
        out += kes_kutusu(x - 6, 158, 26, 26) + hilal(x + 7, 171, 9, 7.6, 2.9, -45, '#fff', False).replace('/>', f' fill="{yesil}"/>')
    for i in range(3):
        x = 112 + i * 28
        out += kes_kutusu(x - 2, 158, 24, 26) + yildiz5(x + 10, 171, 10, '#fff').replace('/>', f' fill="{yesil}"/>')
    # yasemin çiçekleri
    for i in range(6):
        x = 22 + i * 30
        out += kes_kutusu(x - 8, 190, 28, 28) + cicek5(x + 6, 204, 1.6, '#fff', '#F5C518', True)
    # flama şeritleri
    out += kes_kutusu(14, 224, 182, 26) + flama_dizisi(18, 192, 228, 3, [yesil, '#fff'] * 6, True, 14)
    out += kes_kutusu(14, 254, 182, 20) + ''.join(
        f'<rect x="{f(18 + i * 22.6)}" y="258" width="20" height="12" rx="2" fill="{yesil if i % 2 == 0 else "#fff"}"/>'
        for i in range(8))
    return g(out, kal=0.6)


def mlk_boyama():
    out = bulut(105, 98, 150, 92)
    out += guvercin(160, 60, 0.95)
    renk = [None] * 8
    R = 46
    for i, _ in enumerate(renk):
        a = math.radians(-90 + i * 360 / 8 + 22.5)
        out += el(105 + R * math.cos(a) * 1.25, 204 + R * math.sin(a) * 0.95, 1.45,
                  aci=math.degrees(a) + 90)
    out += kalp(105, 206, 2.6)
    return S.cerceve() + g(out)


def mlk_afis():
    kenar = g(el(34, 238, 1.1, aci=-20) + el(176, 238, 1.1, aci=20) + kalp(105, 238, 1.6) + kalp(80, 240, 1)
              + kalp(130, 240, 1))
    ic = g(bulut(105, 140, 140, 108) + ''.join(f'<path d="M58,{y} L152,{y}" stroke="#bbb" stroke-width="0.5" fill="none"/>'
                                               for y in (124, 136, 148, 160)), kal=1)
    ust = g(guvercin(32, 52, 0.3) + guvercin(178, 52, 0.3, ayna=True))
    return afis_kalibi(kenar + ic, ust)


TENLER = ['#8D5524', '#C68642', '#E0AC69', '#F1C27D', '#FFDBAC', '#6B3E1F']


def mlk_kolaj():
    out = kes_kutusu(14, 40, 182, 84) + bulut(105, 82, 168, 76, '#DCEBFA', True)
    for i in range(6):
        x = 20 + i * 30
        out += kes_kutusu(x - 6, 130, 28, 40) + el(x + 9, 151, 1.0, TENLER[i], True)
    for i in range(4):
        x = 16 + i * 46
        out += kes_kutusu(x, 176, 42, 36) + kalp(x + 21, 196, 1.9, ['#E5484D', '#F78DA7', '#8E5BD0', '#F5A623'][i], True)
    for i in range(2):
        x = 14 + i * 92
        out += kes_kutusu(x, 218, 90, 56) + guvercin(x + 42, 250, 0.95, True, ayna=bool(i))
    return g(out, kal=0.6)


def in_boyama():
    out = hindistan_kapisi(105, 238, 1.35)
    out += '<path d="M14,244 L196,244" fill="none"/>'
    out += direk(42, 96, 244) + bayrak_in(42, 96, 46)
    for cx, cy, s, a in ((158, 70, 1.25, 12), (182, 108, 0.9, -10), (128, 58, 0.8, -6)):
        out += ucurtma(cx, cy, s, aci=a)
    out += nilufer(36, 266, 0.9) + nilufer(174, 266, 0.9)
    out += gunes(30, 58, 9)
    return S.cerceve() + g(out)


def in_afis():
    kenar = g(bayrak_in(28, 228, 26) + bayrak_in(156, 228, 26) + nilufer(105, 246, 0.85))
    ust = g(ucurtma(32, 52, 0.35, aci=-10) + ucurtma(178, 52, 0.35, aci=10))
    return afis_kalibi(kenar, ust)


def in_kolaj():
    out = kes_kutusu(14, 40, 104, 74) + bayrak_in(18, 44, 96, True)
    out += kes_kutusu(124, 40, 72, 74) + nilufer(160, 96, 1.4, '#F7A1C4', True)
    for i in range(4):
        x = 14 + i * 46
        out += kes_kutusu(x, 120, 42, 32) + bayrak_in(x + 3, 123, 36, True)
    for i, (a, b) in enumerate((('#FF9933', '#fff'), ('#138808', '#fff'), ('#3D7FE0', '#F5C518'), ('#E5484D', '#F5C518'))):
        x = 14 + i * 46
        out += kes_kutusu(x, 158, 42, 66) + ucurtma(x + 21, 180, 0.95, a, b, True)
    for i in range(6):
        x = 14 + i * 30.5
        out += kes_kutusu(x, 230, 28, 28) + f'<circle cx="{f(x + 14)}" cy="244" r="11" fill="#fff"/>' + ''.join(
            f'<ellipse cx="{f(x + 14)}" cy="238" rx="2.2" ry="5" transform="rotate({a} {f(x + 14)} 244)" '
            f'fill="{["#FF9933", "#E5484D", "#F5C518", "#138808", "#8E5BD0", "#3D7FE0"][(i + a // 45) % 6]}"/>'
            for a in range(0, 360, 45)) + f'<circle cx="{f(x + 14)}" cy="244" r="2.6" fill="#F5C518"/>'
    out += kes_kutusu(14, 262, 182, 14) + ''.join(
        f'<rect x="{f(18 + i * 22.6)}" y="265" width="20" height="8" rx="2" fill="{["#FF9933", "#fff", "#138808"][i % 3]}"/>'
        for i in range(8))
    return g(out, kal=0.6)


def kagit(tur, icerik):
    if tur == 'odev':
        from ozel_gun_cizim2 import isaret_odev
        isaret = isaret_odev()
    else:
        isaret = {'boyama': S.isaret('boyama'), 'afis': isaret_afis(), 'kolaj': isaret_kolaj()}[tur]
    return S.kagit(isaret, icerik)


KAGITLAR = {
    'pakistan-kaid-i-azam-gunu': {'boyama': pk_boyama, 'afis': pk_afis, 'kolaj': pk_kolaj},
    'abd-martin-luther-king-gunu': {'boyama': mlk_boyama, 'afis': mlk_afis, 'kolaj': mlk_kolaj},
    'hindistan-cumhuriyet-gunu': {'boyama': in_boyama, 'afis': in_afis, 'kolaj': in_kolaj},
}
