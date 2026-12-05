"""A4 etkinlik kâğıtlarını (SVG, mm biriminde 210×297) üretir.

Türler: boyama, mandala, noktaları birleştir, sayılarla boyama, labirent, simetri, adım adım çizim.
"""
import html
import math
import random

import re

from etkinlik_yazi import yazi as yazi_yolu
from etkinlik_cizim import CIZIMLER, svg_cizim, f, yildiz, c, e, r, p, cizgi, nokta, cokgen

KOYU = '#222'
GRI = '#9a9a9a'
YAZI = "font-family=\"'Baloo 2', sans-serif\""


def _metin_yola(m):
    nit = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
    return yazi_yolu(html.unescape(m.group(2)), float(nit['x']), float(nit['y']), float(nit.get('font-size', 5)),
                     int(nit.get('font-weight', 700)), nit.get('text-anchor', 'start'), nit.get('fill', KOYU))


def yazilari_yola_cevir(svg: str) -> str:
    return re.sub(r'<text ([^>]*)>([^<]*)</text>', _metin_yola, svg)


SON_NOKTA = [0]  # son nokta kâğıdındaki nokta sayısı (dilsiz başlıkta "1 → 2 → … N" için)


def kagit(isaret: str, icerik: str) -> str:
    """Dilsiz A4 kâğıt: başlıkta yazı yok, ne yapılacağını küçük bir resim anlatır.
    Böylece aynı PDF/PNG 11 dilin hepsinde kullanılır."""
    return yazilari_yola_cevir(_kagit(isaret, icerik))


def kalem(x, y, s=1.0, renk='#C8553D', aci=-35):
    """Sağa yatık küçük kurşun kalem (x, y: uç noktası)."""
    return (f'<g transform="translate({f(x)} {f(y)}) scale({s}) rotate({aci})" stroke="{KOYU}" stroke-width="0.6" '
            f'stroke-linejoin="round"><path d="M0,0 L4,-1.6 L22,-1.6 L22,1.6 L4,1.6 Z" fill="{renk}"/>'
            f'<path d="M0,0 L4,-1.6 L4,1.6 Z" fill="#f3d9b1"/><path d="M0,0 L1.4,-0.55 L1.4,0.55 Z" fill="{KOYU}"/>'
            f'<rect x="22" y="-1.6" width="3.2" height="3.2" fill="#f2a7b5"/></g>')


def _ok(x, y, w=7):
    return (f'<path d="M{f(x)},{f(y)} l{w},0 m-2.2,-2 l2.2,2 l-2.2,2" fill="none" stroke="#888" stroke-width="0.8" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def isaret(islev: str) -> str:
    """Kâğıdın üstündeki dilsiz yönerge resmi (y ≈ 10–32 arası, ortada)."""
    Y = 21
    if islev in ('boyama', 'mandala'):
        renkler = ['#E5484D', '#F5C518', '#3D7FE0', '#3BA55C', '#8E5BD0']
        noktalar = ''.join(f'<circle cx="{f(84 + i * 9)}" cy="{Y}" r="3.6" fill="{r_}" stroke="{KOYU}" '
                           f'stroke-width="0.4"/>' for i, r_ in enumerate(renkler))
        return noktalar + kalem(131, Y + 4, 0.9)
    if islev.startswith('noktalar'):
        n = SON_NOKTA[0]
        out = []
        xs = [72, 88, 104, 128]
        etiket = ['1', '2', '3', str(n)]
        for i, (x, t) in enumerate(zip(xs, etiket)):
            out.append(f'<circle cx="{x}" cy="{Y + 2}" r="1.4" fill="{KOYU}"/>'
                       f'<text x="{x}" y="{Y - 2}" text-anchor="middle" {YAZI} font-weight="800" font-size="6" '
                       f'fill="{"#C8553D" if i == 0 else "#333"}">{t}</text>')
        for x0, x1 in ((72, 88), (88, 104)):
            out.append(f'<path d="M{x0 + 2},{Y + 2} L{x1 - 2},{Y + 2}" stroke="#C8553D" stroke-width="0.9" '
                       f'stroke-dasharray="1.6 1.2"/>')
        out.append(f'<text x="116" y="{Y + 3}" text-anchor="middle" {YAZI} font-weight="800" font-size="6" '
                   f'fill="#999">…</text>')
        return ''.join(out) + kalem(140, Y + 4, 0.8)
    if islev.startswith('sayili'):
        out = []
        for i, (no, renk) in enumerate(((1, '#E5484D'), (2, '#F5C518'), (3, '#3D7FE0'))):
            x = 66 + i * 30
            out.append(f'<circle cx="{x}" cy="{Y}" r="3.8" fill="#fff" stroke="{KOYU}" stroke-width="0.5"/>'
                       f'<text x="{x}" y="{Y + 1.9}" text-anchor="middle" {YAZI} font-weight="800" font-size="5.2" '
                       f'fill="#222">{no}</text>' + _ok(x + 5.5, Y) +
                       f'<rect x="{x + 13.5}" y="{Y - 3.6}" width="7.2" height="7.2" rx="1.6" fill="{renk}" '
                       f'stroke="{KOYU}" stroke-width="0.4"/>')
        return ''.join(out)
    if islev == 'labirent':
        return (f'<circle cx="80" cy="{Y}" r="3.4" fill="#3BA55C"/>'
                f'<path d="M85,{Y} q6,-7 12,0 t12,0 t12,0" fill="none" stroke="#C8553D" stroke-width="1" '
                f'stroke-dasharray="1.8 1.3" stroke-linecap="round"/>'
                + '<path d="M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in yildiz(128, Y, 5, 2.2)) +
                'Z" fill="#F5C518" stroke="#222" stroke-width="0.5" stroke-linejoin="round"/>')
    if islev == 'simetri':
        kalp = 'M0,-2 C-1.5,-6 -8,-5 -7,0 C-6,4 -2,6 0,9'
        return (f'<path d="M105,{Y - 9} L105,{Y + 11}" stroke="#C8553D" stroke-width="0.8" stroke-dasharray="2 1.4"/>'
                f'<g transform="translate(105 {Y - 1}) scale(1.05)"><path d="{kalp} Z" fill="#E5484D" stroke="{KOYU}" '
                f'stroke-width="0.6" stroke-linejoin="round"/><path d="{kalp}" transform="scale(-1 1)" fill="none" '
                f'stroke="#888" stroke-width="0.6" stroke-dasharray="1.2 1"/></g>'
                + kalem(122, Y + 4, 0.8))
    if islev == 'adim_adim':
        out = []
        for i in range(3):
            x = 70 + i * 20
            out.append(f'<rect x="{x}" y="{Y - 6}" width="12" height="12" rx="2" fill="#fff" stroke="#bbb" '
                       f'stroke-width="0.5"/><circle cx="{x + 2.8}" cy="{Y - 3.2}" r="2.2" fill="#C8553D"/>'
                       f'<text x="{x + 2.8}" y="{Y - 2.1}" text-anchor="middle" {YAZI} font-weight="800" '
                       f'font-size="3" fill="#fff">{i + 1}</text>'
                       f'<circle cx="{x + 7}" cy="{Y + 1.5}" r="{1 + i}" fill="none" stroke="{KOYU}" stroke-width="0.6"/>')
            if i < 2:
                out.append(_ok(x + 13.5, Y, 5))
        return ''.join(out) + kalem(134, Y + 4, 0.8)
    return ''


def _kagit(isaret_svg: str, icerik: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 297" width="210mm" height="297mm">'
        '<rect width="210" height="297" fill="#fff"/>'
        f'<g transform="translate(105 20) scale(1.35) translate(-105 -21)">{isaret_svg}</g>{icerik}'
        + kalem(15, 286.5, 0.55, aci=0) +
        '<path d="M32,287.5 L110,287.5" stroke="#999" stroke-width="0.5" stroke-dasharray="0.8 1.4"/>'
        f'<text x="195" y="287" text-anchor="end" {YAZI} font-weight="600" font-size="4" fill="#888">ressamim.com</text>'
        '</svg>')


def cerceve(x=12, y=36, w=186, h=240):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="#cfcfcf" stroke-width="0.6"/>'


# ---------------- Boyama ----------------

def boyama(cizim: str) -> str:
    olcek = 0.88
    boy = 200 * olcek
    return cerceve() + svg_cizim(cizim, 105 - boy / 2, 36 + (240 - boy) / 2, olcek, kalinlik=3.3)


# ---------------- Mandala ----------------

def _halka(spec, cx=105, cy=158):
    t = spec[0]
    out = []
    if t == 'c':
        return f'<circle cx="{cx}" cy="{cy}" r="{f(spec[1])}"/>'
    if t == 'yaprak':  # ('yaprak', merkez yarıçap, n, rx, ry, faz)
        _, rad, n, rx, ry, faz = spec
        for i in range(n):
            a = faz + i * 360 / n
            out.append(f'<ellipse cx="{cx}" cy="{f(cy - rad)}" rx="{f(rx)}" ry="{f(ry)}" '
                       f'transform="rotate({f(a)} {cx} {cy})"/>')
    elif t == 'damla':  # ('damla', iç yarıçap, n, uzunluk, genişlik, faz) — dışa sivri
        _, rad, n, L, w, faz = spec
        for i in range(n):
            a = faz + i * 360 / n
            y0 = cy - rad
            d = (f'M{cx},{f(y0)} C{f(cx - w)},{f(y0 - L * 0.3)} {f(cx - w * 0.5)},{f(y0 - L * 0.8)} {cx},{f(y0 - L)} '
                 f'C{f(cx + w * 0.5)},{f(y0 - L * 0.8)} {f(cx + w)},{f(y0 - L * 0.3)} {cx},{f(y0)} Z')
            out.append(f'<path d="{d}" transform="rotate({f(a)} {cx} {cy})"/>')
    elif t == 'nokta':  # ('nokta', yarıçap, n, r, faz)
        _, rad, n, rr, faz = spec
        for i in range(n):
            a = math.radians(faz + i * 360 / n - 90)
            out.append(f'<circle cx="{f(cx + rad * math.cos(a))}" cy="{f(cy + rad * math.sin(a))}" r="{f(rr)}"/>')
    elif t == 'dalga':  # ('dalga', yarıçap, n, tümsek) — dışa kıvrımlı daire
        _, rad, n, h = spec
        pts = []
        for i in range(n):
            a0 = math.radians(i * 360 / n - 90)
            a1 = math.radians((i + 1) * 360 / n - 90)
            am = (a0 + a1) / 2
            x1, y1 = cx + rad * math.cos(a1), cy + rad * math.sin(a1)
            qx, qy = cx + (rad + 2 * h) * math.cos(am), cy + (rad + 2 * h) * math.sin(am)
            if not pts:
                pts.append(f'M{f(cx + rad * math.cos(a0))},{f(cy + rad * math.sin(a0))}')
            pts.append(f'Q{f(qx)},{f(qy)} {f(x1)},{f(y1)}')
        out.append(f'<path d="{" ".join(pts)} Z"/>')
    elif t == 'yildiz':  # ('yildiz', R, r, n, faz)
        _, R, rr, n, faz = spec
        out.append(cokgen(yildiz(cx, cy, R, rr, n, -90 + faz)))
    elif t == 'kalp':  # ('kalp', yarıçap, n, boy, faz)
        _, rad, n, s, faz = spec
        for i in range(n):
            a = faz + i * 360 / n
            y0 = cy - rad
            d = (f'M{cx},{f(y0 + s * 0.45)} C{f(cx - s)},{f(y0 - s * 0.2)} {f(cx - s * 0.45)},{f(y0 - s * 0.85)} '
                 f'{cx},{f(y0 - s * 0.4)} C{f(cx + s * 0.45)},{f(y0 - s * 0.85)} {f(cx + s)},{f(y0 - s * 0.2)} '
                 f'{cx},{f(y0 + s * 0.45)} Z')
            out.append(f'<path d="{d}" transform="rotate({f(a)} {cx} {cy})"/>')
    return ''.join(out)


MANDALALAR = {
    'cicek-mandala': [('dalga', 76, 10, 6), ('yaprak', 52, 10, 11, 20, 0), ('c', 32), ('yaprak', 22, 6, 6, 10, 30),
                      ('c', 10)],
    'gunes-mandala': [('yildiz', 86, 62, 12, 0), ('c', 60), ('damla', 30, 12, 26, 8, 15), ('c', 30),
                      ('nokta', 20, 8, 4, 0), ('c', 9)],
    'kalp-mandala': [('c', 84), ('kalp', 64, 8, 22, 0), ('nokta', 80, 16, 2.6, 11.25), ('c', 42),
                     ('yaprak', 30, 8, 6, 11, 22.5), ('c', 16), ('nokta', 0, 1, 5, 0)],
    'yildiz-mandala': [('dalga', 78, 16, 4), ('damla', 46, 16, 30, 7, 11.25), ('c', 46), ('yildiz', 44, 26, 8, 0),
                       ('c', 24), ('yaprak', 15, 8, 3.5, 7, 0), ('c', 6)],
    'kar-tanesi-mandala': [('c', 86), ('damla', 56, 24, 26, 6, 7.5), ('c', 56), ('yaprak', 44, 12, 6, 11, 0),
                           ('nokta', 52, 24, 2, 7.5), ('c', 32), ('damla', 14, 12, 16, 4, 15), ('c', 14),
                           ('nokta', 8, 6, 2, 0)],
}


def mandala_uret(tohum: int, zorluk: int):
    """Tohumdan özgün bir mandala halka listesi üretir. zorluk 1 (az parça) … 3 (çok parça)."""
    rnd = random.Random(tohum * 7919 + zorluk)
    halkalar = []
    R = 86
    adet = {1: 3, 2: 4, 3: 6}[zorluk]
    n_taban = rnd.choice([6, 8, 10, 12] if zorluk < 3 else [8, 12, 16])
    dis = rnd.choice(['dalga', 'c', 'yildiz', 'damla_dis'])
    if dis == 'dalga':
        halkalar.append(('dalga', R - 8, n_taban + rnd.choice([0, 2, 4]), rnd.choice([4, 6, 8])))
        R -= 10
    elif dis == 'yildiz':
        halkalar.append(('yildiz', R, R - rnd.choice([14, 20, 26]), n_taban, 0))
        R -= 26
    elif dis == 'damla_dis':
        halkalar.append(('c', R - 28))
        halkalar.append(('damla', R - 28, n_taban * 2, 26, rnd.choice([6, 8]), 0))
        halkalar = [halkalar[1], halkalar[0]]
        R -= 30
    else:
        halkalar.append(('c', R))
    adim = R / (adet + 1)
    for k in range(adet):
        r_ = R - k * adim
        n = n_taban * rnd.choice([1, 1, 2]) if zorluk > 1 else n_taban
        tur = rnd.choice(['yaprak', 'damla', 'nokta', 'kalp', 'c', 'yaprak'])
        faz = rnd.choice([0, 180 / n])
        if tur == 'yaprak':
            ry = adim * 0.45
            rx = min(ry * 0.6, math.pi * (r_ - ry) / n * 0.8)
            halkalar.append(('yaprak', r_ - ry - 1, n, max(2.5, rx), max(4, ry), faz))
        elif tur == 'damla':
            halkalar.append(('damla', r_ - adim * 0.9, n, adim * 0.85, max(2.5, min(adim * 0.35, math.pi * r_ / n * 0.6)), faz))
        elif tur == 'nokta':
            halkalar.append(('nokta', r_ - adim * 0.5, n, max(1.8, min(adim * 0.3, math.pi * r_ / n * 0.35)), faz))
        elif tur == 'kalp':
            halkalar.append(('kalp', r_ - adim * 0.55, n, max(5, min(adim * 0.8, math.pi * r_ / n * 0.9)), faz))
        else:
            halkalar.append(('c', r_ - adim * 0.1))
    halkalar.append(('c', max(6, adim * 0.5)))
    return halkalar


def mandala(ad) -> str:
    spec = MANDALALAR[ad] if isinstance(ad, str) else mandala_uret(*ad)
    ic = ''.join(_halka(s) for s in spec)
    return (cerceve() + f'<g fill="#fff" stroke="{KOYU}" stroke-width="0.9" stroke-linejoin="round">{ic}</g>')


# ---------------- Noktaları birleştir ----------------

def _ornekle(segmentler, adet):
    """[(x0,y0),(cx1,cy1),(cx2,cy2),(x3,y3)] kübik ya da [(a),(b)] düz parçalardan nokta örnekler."""
    out = []
    for seg, n in zip(segmentler, adet):
        for i in range(n):
            t = i / n
            if len(seg) == 2:
                (x0, y0), (x1, y1) = seg
                out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t))
            elif len(seg) == 3:
                (x0, y0), (qx, qy), (x1, y1) = seg
                u = 1 - t
                out.append((u * u * x0 + 2 * u * t * qx + t * t * x1, u * u * y0 + 2 * u * t * qy + t * t * y1))
            else:
                (x0, y0), (a, b), (cc, d), (x1, y1) = seg
                u = 1 - t
                out.append((u ** 3 * x0 + 3 * u * u * t * a + 3 * u * t * t * cc + t ** 3 * x1,
                            u ** 3 * y0 + 3 * u * u * t * b + 3 * u * t * t * d + t ** 3 * y1))
    return out


NOKTALAR = {
    'yildiz': (yildiz(100, 106, 84, 36), ''),
    'ev': ([(100, 36), (126, 58), (126, 40), (142, 40), (142, 72), (172, 98), (156, 98), (156, 140), (156, 182),
            (100, 182), (44, 182), (44, 140), (44, 98), (28, 98), (64, 67)],
           r(86, 132, 28, 50, 3) + r(58, 112, 20, 20, 2) + r(122, 112, 20, 20, 2)),
    'roket': ([(100, 18), (114, 30), (124, 52), (130, 80), (131, 110), (130, 132), (156, 170), (124, 160),
               (100, 162), (76, 160), (44, 170), (70, 132), (69, 110), (70, 80), (76, 52), (86, 30)],
              c(100, 82, 14) + p('M90,166 Q100,194 110,166 Z')),
    'balik': (_ornekle([[(26, 100), (58, 46), (128, 46), (152, 94)], [(152, 94), (188, 62)],
                        [(188, 62), (176, 100), (188, 138)], [(188, 138), (152, 106)],
                        [(152, 106), (128, 154), (58, 154), (26, 100)]], [7, 2, 3, 1, 7]),
              c(62, 92, 8) + nokta(64, 92, 3.5) + cizgi('M88,72 Q98,100 88,128') + cizgi('M32,106 Q40,112 48,106')),
    'kedi': ([(64, 26), (86, 46), (100, 44), (114, 46), (136, 26), (136, 60), (138, 82), (130, 106), (146, 128),
              (152, 156), (146, 182), (124, 190), (100, 191), (76, 190), (54, 182), (48, 156), (54, 128), (70, 106),
              (62, 82), (64, 60)],
             nokta(86, 72, 5) + nokta(114, 72, 5) + p('M95,84 L105,84 L100,90 Z', 'currentColor')
             + cizgi('M100,90 Q94,97 88,93 M100,90 Q106,97 112,93')
             + cizgi('M80,86 L67,84 M80,91 L67,93 M120,86 L133,84 M120,91 L133,93')),
}


UYARILAR = []  # üretim sırasında çözülemeyen sorunlar (QA raporuna girer)


def _etiket_yerlestir(pts, merkez, kutular):
    """Her nokta için çakışmayan bir sayı konumu seçer (mm). kutular: engel listesi (x0,y0,x1,y1)."""
    cx, cy = merkez
    yerler = []
    for i, (x, y) in enumerate(pts, 1):
        dx, dy = x - cx, y - cy
        L = math.hypot(dx, dy) or 1
        taban = math.atan2(dy / L, dx / L)
        w = 2.5 * len(str(i)) + 0.6
        h = 3.6
        en_iyi, en_az = None, None
        for uz in (4.4, 5.6, 7.0):
            for da in (0, 30, -30, 60, -60, 90, -90, 125, -125, 180):
                a = taban + math.radians(da)
                tx, ty = x + uz * math.cos(a), y + uz * math.sin(a)
                kutu = (tx - w / 2, ty - h / 2, tx + w / 2, ty + h / 2)
                cakisma = sum(1 for k in kutular if not (kutu[2] < k[0] or kutu[0] > k[2] or kutu[3] < k[1] or kutu[1] > k[3]))
                if cakisma == 0:
                    en_iyi, en_az = (tx, ty, kutu), 0
                    break
                if en_az is None or cakisma < en_az:
                    en_iyi, en_az = (tx, ty, kutu), cakisma
            if en_az == 0:
                break
        if en_az:
            UYARILAR.append(f'nokta {i}: sayı etiketi çakışıyor')
        kutular.append(en_iyi[2])
        yerler.append(en_iyi[:2])
    return yerler


def nokta_kagidi(pts, ek, olcek=0.86, y0=52):
    """pts: çizim birimindeki noktalar (sıralı); ek: önceden çizili iç ayrıntılar (svg, çizim birimi)."""
    x0 = 105 - 100 * olcek
    P = [(x0 + x * olcek, y0 + y * olcek) for x, y in pts]
    merkez = (sum(x for x, _ in P) / len(P), sum(y for _, y in P) / len(P))
    for i in range(len(P)):
        for j in range(i + 1, len(P)):
            if math.dist(P[i], P[j]) < 3.2:
                UYARILAR.append(f'nokta {i + 1} ve {j + 1} birbirine çok yakın')
    kutular = [(x - 1.6, y - 1.6, x + 1.6, y + 1.6) for x, y in P]
    SON_NOKTA[0] = len(P)
    yerler = _etiket_yerlestir(P, merkez, kutular)
    parcalar = []
    for i, ((X, Y), (TX, TY)) in enumerate(zip(P, yerler), 1):
        ilk = i == 1
        parcalar.append(f'<circle cx="{f(X)}" cy="{f(Y)}" r="{1.6 if ilk else 1.3}" fill="{KOYU}"/>')
        parcalar.append(f'<text x="{f(TX)}" y="{f(TY + 1.55)}" text-anchor="middle" {YAZI} font-weight="700" '
                        f'font-size="{5.0 if ilk else 4.4}" fill="{"#C8553D" if ilk else "#333"}">{i}</text>')
    ekler = (f'<g transform="translate({f(x0)} {f(y0)}) scale({olcek})" fill="#fff" stroke="{KOYU}" color="{KOYU}" '
             f'stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{ek}</g>') if ek else ''
    return cerceve() + ekler + ''.join(parcalar)


def noktalar(ad: str) -> str:
    pts, ek = NOKTALAR[ad]
    return nokta_kagidi(pts, ek)


def noktalar_oto(arg) -> str:
    """arg: (çizim, nokta sayısı) — dış hat otomatik çıkarılır, iç ayrıntılar kırpılarak çizilir."""
    import etkinlik_otomatik as O
    cz = arg[0]
    v = O.noktalar_cikar({cz: tuple(arg)})[cz]
    if len(arg) > 3:  # iç ayrıntılar açıkça verilmiş: olduğu gibi çiz
        ek = ''.join(CIZIMLER[cz]['parcalar'][i] for i in arg[3])
    else:
        kid = f'k-{cz}'
        kirp = ('<clipPath id="' + kid + '"><path d="M' + ' L'.join(f'{x},{y}' for x, y in v['kirp']) + ' Z"/></clipPath>'
                if v['kirp'] else '')
        ic = ''.join(CIZIMLER[cz]['parcalar'])
        ek = f'<defs>{kirp}</defs><g clip-path="url(#{kid})">{ic}</g>' if kirp else ''
    return nokta_kagidi([tuple(q) for q in v['noktalar']], ek)


# ---------------- Sayılarla boyama ----------------

RENKLER = {1: ('kırmızı', '#E5484D'), 2: ('sarı', '#F5C518'), 3: ('mavi', '#3D7FE0'), 4: ('yeşil', '#3BA55C'),
           5: ('turuncu', '#F28C28'), 6: ('mor', '#8E5BD8'), 7: ('kahverengi', '#8B5A2B'), 8: ('pembe', '#F28DB2'),
           9: ('açık mavi', '#8FD0F2')}


def _yay(cx, cy, R, rr):
    return p(f'M{cx - R},{cy} A{R},{R} 0 0 1 {cx + R},{cy} L{cx + rr},{cy} A{rr},{rr} 0 0 0 {cx - rr},{cy} Z')


def _bulut(x, y, s=1.0):
    return p(f'M{f(x - 30 * s)},{f(y + 10 * s)} C{f(x - 42 * s)},{f(y + 10 * s)} {f(x - 42 * s)},{f(y - 8 * s)} '
             f'{f(x - 28 * s)},{f(y - 8 * s)} C{f(x - 26 * s)},{f(y - 24 * s)} {f(x - 4 * s)},{f(y - 26 * s)} '
             f'{f(x + 2 * s)},{f(y - 14 * s)} C{f(x + 12 * s)},{f(y - 24 * s)} {f(x + 32 * s)},{f(y - 16 * s)} '
             f'{f(x + 30 * s)},{f(y - 4 * s)} C{f(x + 44 * s)},{f(y - 2 * s)} {f(x + 42 * s)},{f(y + 10 * s)} '
             f'{f(x + 30 * s)},{f(y + 10 * s)} Z')


# Her bölge: (svg, renk numarası ya da None, [(etiket x, y), ...])
SAYILI = {
    'balonlar': [
        (cizgi('M60,108 Q66,140 96,176 M100,96 Q104,140 98,176 M144,112 Q132,146 100,176'), None, []),
        (e(60, 74, 28, 34), 1, [(60, 78)]), (p('M56,107 L64,107 L60,113 Z'), None, []),
        (e(144, 78, 28, 34), 3, [(144, 82)]), (p('M140,111 L148,111 L144,117 Z'), None, []),
        (e(102, 56, 30, 38), 2, [(102, 60)]), (p('M98,93 L106,93 L102,99 Z'), None, []),
        (c(30, 168, 12) + c(46, 172, 12), 4, [(38, 174)]),
    ],
    'ev': [
        (r(0.5, 160, 199, 38, 6), 4, [(20, 182), (180, 182)]),
        (r(126, 50, 16, 34, 2), 1, [(134, 72)]),
        (r(40, 96, 104, 72, 2), 2, [(56, 150), (130, 150)]),
        (p('M28,100 L92,46 L156,100 Z'), 1, [(92, 84)]),
        (r(78, 124, 26, 44, 3), 7, [(91, 150)]),
        (r(50, 110, 20, 20, 2) + r(114, 110, 20, 20, 2), 3, [(60, 124), (124, 124)]),
        (r(166, 120, 10, 44, 2), 7, [(171, 150)]),
        (c(171, 104, 22), 4, [(171, 108)]),
        (c(30, 32, 16), 5, [(30, 36)]),
    ],
    'gokkusagi': [
        (_yay(100, 150, 92, 80), 1, [(17, 128), (183, 128)]), (_yay(100, 150, 80, 68), 5, [(29, 128), (171, 128)]),
        (_yay(100, 150, 68, 56), 2, [(42, 128), (158, 128)]), (_yay(100, 150, 56, 44), 4, [(55, 128), (145, 128)]),
        (_yay(100, 150, 44, 32), 3, [(69, 128), (131, 128)]), (_yay(100, 150, 32, 20), 6, [(86, 128), (114, 128)]),
        (_bulut(26, 160, 0.7), None, []), (_bulut(174, 160, 0.7), None, []),
        (c(166, 34, 16), 2, [(166, 38)]),
        (r(0.5, 168, 199, 28, 6), 4, [(100, 186)]),
    ],
    'balik': [
        (r(0.5, 176, 199, 22, 6), 7, [(30, 190), (170, 190)]),
        (p('M30,176 C20,150 40,140 30,112 C46,130 34,150 44,176 Z')
         + p('M170,176 C180,150 160,140 172,116 C154,134 168,150 156,176 Z'), 4, [(34, 160), (166, 160)]),
        (p('M140,96 L176,66 Q168,96 176,126 Z'), 2, [(162, 96)]),
        (p('M78,62 Q98,34 122,62 Z') + p('M88,128 Q100,148 116,126 Z'), 2, [(100, 54), (101, 135)]),
        (p('M24,96 C52,46 120,46 146,96 C120,146 52,146 24,96 Z'), 5, [(110, 100)]),
        (p('M70,58 Q82,96 70,134 L84,138 Q96,96 84,55 Z'), 9, [(78, 100)]),
        (c(48, 88, 9), None, []), (nokta(50, 88, 4), None, []),
        (c(36, 40, 8) + c(54, 22, 6) + c(160, 30, 7), 9, [(36, 43), (160, 33)]),
    ],
    'kelebek': [
        (r(140, 120, 6, 64, 2), 4, [(143, 172)]),
        (p('M142,184 C118,180 110,164 112,150 C128,156 138,166 142,184 Z'), 4, [(124, 166)]),
        (''.join(f'<g transform="rotate({a} 143 108)">{e(143, 90, 8, 14)}</g>' for a in range(0, 360, 60)), 1,
         [(143, 85)]),
        (c(143, 108, 9), 2, [(143, 111)]),
        (p('M60,74 C46,30 8,26 8,52 C8,76 36,84 60,82 Z') + p('M60,74 C74,30 112,26 112,52 C112,76 84,84 60,82 Z'),
         6, [(26, 52), (94, 52)]),
        (p('M60,82 C34,82 18,98 22,118 C26,136 50,128 60,96 Z') + p('M60,82 C86,82 102,98 98,118 C94,136 70,128 60,96 Z'),
         8, [(36, 108), (84, 108)]),
        (c(38, 66, 7) + c(82, 66, 7), 2, [(38, 69), (82, 69)]),
        (e(60, 90, 5, 32), 7, [(60, 102)]),
        (c(60, 56, 7) + cizgi('M57,50 Q52,36 46,32 M63,50 Q68,36 74,32'), None, []),
    ],
}


def sayili(ad: str) -> str:
    yazi = []
    kullanilan = []
    for svg, no, etiketler in SAYILI[ad]:
        if no:
            kullanilan.append(no)
        for lx, ly in etiketler:
            yazi.append(f'<text x="{f(lx)}" y="{f(ly + 3)}" text-anchor="middle" {YAZI} font-weight="700" '
                        f'font-size="9" fill="#555" stroke="none">{no}</text>')
    return _sayili_kagit(SAYILI[ad], sorted(set(kullanilan)), ''.join(yazi))


def _sayili_kagit(bolgeler, nolar, yazilar, kalinlik=2.6):
    olcek = 0.8
    x0, y0 = 105 - 100 * olcek, 42
    sekil = ''.join(b[0] for b in bolgeler)
    g = (f'<g transform="translate({f(x0)} {f(y0)}) scale({olcek})" fill="#fff" stroke="{KOYU}" color="{KOYU}" '
         f'stroke-width="{kalinlik}" stroke-linejoin="round" stroke-linecap="round">{sekil}{yazilar}</g>')
    gen = 180 / max(1, len(nolar))
    anahtar = []
    for i, no in enumerate(nolar):
        ad_, renk = RENKLER[no]
        x = 15 + gen * i + gen / 2
        anahtar.append(f'<circle cx="{f(x)}" cy="226" r="7.5" fill="{renk}" stroke="{KOYU}" stroke-width="0.5"/>'
                       f'<circle cx="{f(x)}" cy="226" r="4.3" fill="#fff" stroke="none"/>'
                       f'<text x="{f(x)}" y="228.1" text-anchor="middle" {YAZI} font-weight="800" font-size="6" '
                       f'fill="#222">{no}</text>'
                       '')
    kutu = '<rect x="15" y="212" width="180" height="38" rx="6" fill="#fafafa" stroke="#cfcfcf" stroke-width="0.6"/>'
    return cerceve(12, 36, 186, 172) + g + kutu + ''.join(anahtar)


def sayili_oto(arg) -> str:
    """arg: (çizim, [parça başına renk no]) — bölgeler ve etiket yerleri otomatik bulunur."""
    import etkinlik_otomatik as O
    cz, renkler = arg
    etiketler = O.bolgeler_cikar({cz: (cz, renkler)})[cz]
    for i, no in enumerate(renkler):
        if no and not any(e_['parca'] == i for e_ in etiketler):
            UYARILAR.append(f'parça {i} (renk {no}) için sayı yazacak yer bulunamadı')
    bolgeler = [(CIZIMLER[cz]['parcalar'][i], None, []) for i in range(len(renkler))]
    yazilar = ''.join(f'<text x="{e_["x"]}" y="{f(e_["y"] + e_["boy"] * 0.36)}" text-anchor="middle" {YAZI} '
                      f'font-weight="700" font-size="{e_["boy"]}" fill="#555">{e_["no"]}</text>' for e_ in etiketler)
    return _sayili_kagit(bolgeler, sorted({e_['no'] for e_ in etiketler}), yazilar, kalinlik=3.0)


# ---------------- Labirent ----------------

def _labirent(sutun, satir, tohum):
    rnd = random.Random(tohum)
    # duvarlar: her hücre için (üst, sağ, alt, sol)
    duvar = [[[True] * 4 for _ in range(sutun)] for _ in range(satir)]
    gorulen = [[False] * sutun for _ in range(satir)]
    yigin = [(0, 0)]
    gorulen[0][0] = True
    yon = [(-1, 0, 0, 2), (0, 1, 1, 3), (1, 0, 2, 0), (0, -1, 3, 1)]
    while yigin:
        y, x = yigin[-1]
        komsu = [(y + dy, x + dx, a, b) for dy, dx, a, b in yon
                 if 0 <= y + dy < satir and 0 <= x + dx < sutun and not gorulen[y + dy][x + dx]]
        if not komsu:
            yigin.pop()
            continue
        ny, nx, a, b = rnd.choice(komsu)
        duvar[y][x][a] = False
        duvar[ny][nx][b] = False
        gorulen[ny][nx] = True
        yigin.append((ny, nx))
    duvar[0][0][0] = False
    duvar[satir - 1][sutun - 1][2] = False
    return duvar


LABIRENTLER = {
    'kedi-baliga': ('kedi', 'balik', 6, 7, 3),
    'kopek-kemige': ('kopek', 'kemik', 8, 9, 11),
    'araba-eve': ('araba', 'ev', 10, 11, 7),
    'roket-yildiza': ('roket', 'yildiz', 13, 14, 5),
    'ari-cicege': ('ari', 'papatya', 16, 17, 21),
}


def labirent_coz(duvar):
    """Girişten çıkışa yol var mı? (hücre duvarları üzerinden BFS) — yol uzunluğunu döndürür, yoksa None."""
    satir, sutun = len(duvar), len(duvar[0])
    if duvar[0][0][0] or duvar[satir - 1][sutun - 1][2]:
        return None
    from collections import deque as _dq
    q = _dq([(0, 0, 1)])
    gor = {(0, 0)}
    yon = [(-1, 0, 0), (0, 1, 1), (1, 0, 2), (0, -1, 3)]
    while q:
        y, x, d = q.popleft()
        if (y, x) == (satir - 1, sutun - 1):
            return d
        for dy, dx, k in yon:
            if not duvar[y][x][k] and 0 <= y + dy < satir and 0 <= x + dx < sutun and (y + dy, x + dx) not in gor:
                gor.add((y + dy, x + dx))
                q.append((y + dy, x + dx, d + 1))
    return None


def labirent(ad) -> str:
    bas, son, sutun, satir, tohum = LABIRENTLER[ad] if isinstance(ad, str) else ad
    duvar = _labirent(sutun, satir, tohum)
    if labirent_coz(duvar) is None:
        UYARILAR.append('labirentin çıkışa giden yolu yok')
    hucre = min(170 / sutun, 176 / satir)
    W, H = hucre * sutun, hucre * satir
    x0, y0 = 105 - W / 2, 72
    d = []
    for y in range(satir):
        for x in range(sutun):
            X, Y = x0 + x * hucre, y0 + y * hucre
            u, s, a, l = duvar[y][x]
            if u:
                d.append(f'M{f(X)},{f(Y)} L{f(X + hucre)},{f(Y)}')
            if l:
                d.append(f'M{f(X)},{f(Y)} L{f(X)},{f(Y + hucre)}')
            if y == satir - 1 and a:
                d.append(f'M{f(X)},{f(Y + hucre)} L{f(X + hucre)},{f(Y + hucre)}')
            if x == sutun - 1 and s:
                d.append(f'M{f(X + hucre)},{f(Y)} L{f(X + hucre)},{f(Y + hucre)}')
    kal = 1.6 if sutun < 10 else 1.2
    yol = f'<path d="{" ".join(d)}" fill="none" stroke="{KOYU}" stroke-width="{kal}" stroke-linecap="round"/>'
    ikon = 30
    olc = ikon / 200
    bas_svg = svg_cizim(bas, x0 + hucre / 2 - ikon / 2, y0 - ikon - 4, olc, kalinlik=3.6)
    son_svg = svg_cizim(son, x0 + W - hucre / 2 - ikon / 2, y0 + H + 2, olc, kalinlik=3.6)
    ok = (f'<path d="M{f(x0 + hucre / 2)},{f(y0 - 4)} l0,5 m-2,-2.5 l2,2.5 l2,-2.5" fill="none" stroke="#C8553D" '
          f'stroke-width="0.9" stroke-linecap="round" stroke-linejoin="round"/>')
    return bas_svg + son_svg + yol + ok


# ---------------- Simetri ----------------

SIMETRILER = ['kelebek', 'ev-sim', 'robot', 'roket', 'baykus']


def simetri(cizim: str) -> str:
    kare = 8
    n = 22
    W = kare * n
    x0, y0 = 105 - W / 2, 48
    olcek = W / 200
    izgara = []
    for i in range(n + 1):
        izgara.append(f'M{f(x0 + i * kare)},{f(y0)} L{f(x0 + i * kare)},{f(y0 + W)}')
        izgara.append(f'M{f(x0)},{f(y0 + i * kare)} L{f(x0 + W)},{f(y0 + i * kare)}')
    iz = f'<path d="{" ".join(izgara)}" stroke="#c9d6e6" stroke-width="0.35" fill="none"/>'
    kirp = f'<clipPath id="sol"><rect x="{f(x0 - 2)}" y="{f(y0 - 2)}" width="{f(W / 2 + 2)}" height="{f(W + 4)}"/></clipPath>'
    resim = f'<g clip-path="url(#sol)">{svg_cizim(cizim, x0, y0, olcek, kalinlik=3)}</g>'
    eksen = (f'<path d="M105,{f(y0 - 6)} L105,{f(y0 + W + 6)}" stroke="#C8553D" stroke-width="0.9" '
             f'stroke-dasharray="3 2" fill="none"/>')
    ipucu = ''  # dilsiz kâğıt: ipucu sayfa metninde
    return f'<defs>{kirp}</defs>' + iz + resim + eksen + ipucu


# ---------------- Adım adım çizim ----------------

ADIM_CIZIMLER = {'kedi': 'kedi', 'kopek': 'kopek', 'kardan-adam': 'kardan-adam', 'balik': 'balik', 'araba': 'araba'}


def adim_adim(cizim: str) -> str:
    cz = CIZIMLER[cizim]
    adimlar = cz['adimlar']
    if len(adimlar) > 6:  # en çok 6 kutu: sondaki adımları birleştir
        adimlar = adimlar[:5] + [sum(adimlar[5:], [])]
    out = []
    w, h, ara = 56, 58, 6
    gorulen = []
    for k, adim in enumerate(adimlar):
        sx = 15 + (k % 3) * (w + ara)
        sy = 38 + (k // 3) * (h + ara)
        out.append(f'<rect x="{sx}" y="{sy}" width="{w}" height="{h}" rx="5" fill="#fff" stroke="#cfcfcf" '
                   f'stroke-width="0.6"/>')
        out.append(f'<circle cx="{sx + 6.5}" cy="{sy + 6.5}" r="4.2" fill="#C8553D"/>'
                   f'<text x="{sx + 6.5}" y="{sy + 8.3}" text-anchor="middle" {YAZI} font-weight="800" '
                   f'font-size="5" fill="#fff">{k + 1}</text>')
        gorulen += adim
        olc = 0.25
        cx, cy = sx + w / 2 - 100 * olc, sy + 6 + (h - 6) / 2 - 100 * olc
        for i in sorted(gorulen):
            renk = KOYU if i in adim else '#b5b5b5'
            out.append(svg_cizim(cizim, cx, cy, olc, kalinlik=4.2, renk=renk, parcalar=[i]))
    by = 38 + 2 * (h + ara) + 2
    out.append(f'<rect x="15" y="{by}" width="180" height="{276 - by}" rx="6" fill="#fff" stroke="#cfcfcf" '
               f'stroke-width="0.6" stroke-dasharray="2.5 2"/>' + kalem(22, by + 12, 1.1))
    return ''.join(out)
