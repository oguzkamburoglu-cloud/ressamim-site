"""Sanat Kütüphanesi kâğıtları (A4, mm, 210×297): dünya sanatları desenleri, renk ve boya alıştırmaları,
ünlü eserlerden yeniden çizilmiş boyamalar ve kâğıt sanatı kalıpları.

Bütün çizimler bu depo için elle yazıldı. Ünlü eserler telif süresi dolmuş tablolardan esinlenip sade çizgilerle
yeniden çizildi (kopya değil). Desenlerde dinî simge ve yazı yok. Kâğıtlar dilsizdir: aynı PDF her dilde kullanılır.
Yeni kâğıt: bir işlev yaz, KAGITLAR'a ekle (anahtar = sanat_veri.py'deki öğe slug'ı).
"""
import math

import etkinlik_sayfa as S
import ozel_gun_cizim as Z
from etkinlik_cizim import f

K = '#222'
KAL = 1.15  # ana çizgi kalınlığı (mm)

KIRMIZI, SARI, MAVI, YESIL, TURUNCU, MOR = '#E5484D', '#F5C518', '#3D7FE0', '#3BA55C', '#F28C28', '#8E5BD0'


def g(icerik, kal=KAL, dolgu='#fff', renk=K, ek=''):
    return (f'<g fill="{dolgu}" stroke="{renk}" stroke-width="{f(kal)}" stroke-linejoin="round" '
            f'stroke-linecap="round"{ek}>{icerik}</g>')


def daire(cx, cy, r_, ek=''):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r_)}"{ek}/>'


def yol(d, ek=''):
    return f'<path d="{d}"{ek}/>'


def poly(pts, kapali=True, ek=''):
    return f'<path d="M{" L".join(f"{f(x)},{f(y)}" for x, y in pts)}{" Z" if kapali else ""}"{ek}/>'


def kutup(cx, cy, r_, a):
    a = math.radians(a)
    return cx + r_ * math.cos(a), cy + r_ * math.sin(a)


def yaprak(cx, cy, r0, r1, aci, gen, ek=''):
    """Merkezden dışa uzanan badem yaprak (r0'dan r1'e, aci derece, gen yarı genişlik)."""
    x0, y0 = kutup(cx, cy, r0, aci)
    x1, y1 = kutup(cx, cy, r1, aci)
    orta = (r0 + r1) / 2
    ax, ay = kutup(cx, cy, orta, aci - math.degrees(gen / orta))
    bx, by = kutup(cx, cy, orta, aci + math.degrees(gen / orta))
    return yol(f'M{f(x0)},{f(y0)} Q{f(ax)},{f(ay)} {f(x1)},{f(y1)} Q{f(bx)},{f(by)} {f(x0)},{f(y0)} Z', ek)


def damla(cx, cy, r0, r1, aci, gen, ek=''):
    """Ucu dışa sivri, dibi yuvarlak damla yaprak."""
    x1, y1 = kutup(cx, cy, r1, aci)
    m = r0 + gen
    mx, my = kutup(cx, cy, m, aci)
    sx, sy = kutup(cx, cy, m, aci - 90 + 0) if False else (0, 0)
    ax, ay = mx + gen * math.cos(math.radians(aci - 90)), my + gen * math.sin(math.radians(aci - 90))
    bx, by = mx + gen * math.cos(math.radians(aci + 90)), my + gen * math.sin(math.radians(aci + 90))
    return yol(f'M{f(x1)},{f(y1)} Q{f(ax + (x1 - mx) * .35)},{f(ay + (y1 - my) * .35)} {f(ax)},{f(ay)} '
               f'A{f(gen)},{f(gen)} 0 0 1 {f(bx)},{f(by)} Q{f(bx + (x1 - mx) * .35)},{f(by + (y1 - my) * .35)} '
               f'{f(x1)},{f(y1)} Z', ek)


def boyama(icerik):
    return S.kagit(S.isaret('boyama'), S.cerceve() + icerik)


def kes_kagit(icerik):
    return S.kagit(Z.isaret_kolaj(), icerik)


def kesik(d, ek=''):
    return f'<path d="{d}" fill="none" stroke="#777" stroke-width="0.55" stroke-dasharray="1.8 1.3"{ek}/>'


def katla(d):
    return f'<path d="{d}" fill="none" stroke="#3D7FE0" stroke-width="0.6" stroke-dasharray="4 1.4 0.8 1.4"/>'


# ================= Dünya sanatları desenleri =================

def rangoli():
    """Rangoli (Hindistan): nokta ızgarasından doğan, merkezde lotus, halka halka yapraklı yuvarlak desen."""
    cx, cy = 105, 157
    o = ''
    # dış halka: 16 yuvarlak taç yaprak
    for i in range(16):
        o += yaprak(cx, cy, 72, 98, i * 22.5, 9)
    o += daire(cx, cy, 74)
    # 8 büyük damla yaprak + aralarında küçük yapraklar
    for i in range(8):
        o += damla(cx, cy, 34, 72, i * 45, 11)
        o += yaprak(cx, cy, 44, 66, i * 45 + 22.5, 5)
    o += daire(cx, cy, 36)
    # iç lotus
    for i in range(8):
        o += yaprak(cx, cy, 12, 35, i * 45 + 22.5, 8)
    for i in range(8):
        o += yaprak(cx, cy, 12, 28, i * 45, 5)
    o += daire(cx, cy, 12) + daire(cx, cy, 5)
    noktalar = ''
    for i in range(16):
        x, y = kutup(cx, cy, 104, i * 22.5 + 11.25)
        noktalar += daire(x, y, 1.6)
    for i in range(8):
        x, y = kutup(cx, cy, 55, i * 45)
        noktalar += daire(x, y, 1.3)
    # köşelerde küçük çiçekler
    for x, y in ((30, 56), (180, 56), (30, 258), (180, 258)):
        for i in range(6):
            o += yaprak(x, y, 2.5, 11, i * 60, 3.5)
        o += daire(x, y, 2.6)
    return boyama(f'<g transform="translate(105 157) scale(0.84) translate(-105 -157)">' + g(o) + g(noktalar, kal=0.5, dolgu=K) + '</g>')


def alpana():
    """Alpana (Bengal): ortada lotus, çevresinde kıvrık filizler ve kalka (damla) motifleri, akan beyaz çizgiler."""
    cx, cy = 105, 157
    o = ''
    for i in range(12):
        o += yaprak(cx, cy, 14, 40, i * 30, 9)
    for i in range(12):
        o += yaprak(cx, cy, 8, 24, i * 30 + 15, 5)
    o += daire(cx, cy, 9) + daire(cx, cy, 4)
    o += daire(cx, cy, 46, ' fill="none"')
    # kalka (damla) halkası: uçları dışa bakan 16 damla, aralarında noktalar
    for i in range(16):
        o += damla(cx, cy, 48, 70, i * 22.5, 7)
        o += damla(cx, cy, 52, 63, i * 22.5, 3.2)
        o += daire(*kutup(cx, cy, 58, i * 22.5 + 11.25), 1.8)
    o += daire(cx, cy, 74, ' fill="none"')
    # dış dalgalı (fiyonk) kenar: yarım daireler, içlerinde küçük halka
    for i in range(20):
        a0, a1 = i * 18, (i + 1) * 18
        p0, p1 = kutup(cx, cy, 74, a0), kutup(cx, cy, 74, a1)
        o += f'<path d="M{f(p0[0])},{f(p0[1])} A11.6,11.6 0 0 1 {f(p1[0])},{f(p1[1])}" fill="none"/>'
        o += daire(*kutup(cx, cy, 80, a0 + 9), 2.4)
    for i in range(40):
        o += daire(*kutup(cx, cy, 91, i * 9), 1.0, ' fill="#222"')
    return boyama(g(o))


def papel_picado():
    """Papel picado (Meksika): ipe asılı, delik desenli iki kâğıt bayrak. Desenler boyanır ya da kesilir."""
    o = '<path d="M14,54 Q105,64 196,54" fill="none" stroke-width="1"/>'
    for i, (x0, y0) in enumerate(((22, 60), (110, 60))):
        w, h = 80, 106
        # tırtıklı alt kenar
        alt = ''
        for k in range(8):
            alt += f' L{f(x0 + w - k * 10 - 5)},{f(y0 + h + 6)} L{f(x0 + w - (k + 1) * 10)},{f(y0 + h)}'
        o += f'<path d="M{x0},{y0} L{x0 + w},{y0} L{x0 + w},{y0 + h}{alt} Z"/>'
        o += f'<path d="M{x0},{y0 + 4} L{x0 + w},{y0 + 4}" fill="none" stroke-width="0.6"/>'
        cx, cy = x0 + w / 2, y0 + 52
        # ortada çiçek
        for k in range(8):
            o += yaprak(cx, cy, 6, 22, k * 45, 6)
        o += daire(cx, cy, 6)
        # köşelerde kalp ve baklava
        for dx, dy in ((-27, -34), (27, -34), (-27, 38), (27, 38)):
            o += Z.kalp(cx + dx, cy + dy, 0.9)
        for dx in (-30, 30):
            o += poly([(cx + dx, cy - 9), (cx + dx + 5, cy), (cx + dx, cy + 9), (cx + dx - 5, cy)])
        for k in range(7):
            o += daire(x0 + 10 + k * 10, y0 + 12, 2.2)
        o += f'<path d="M{x0 + 6},{y0 + 94} q6,-6 12,0 t12,0 t12,0 t12,0 t12,0 t12,0" fill="none"/>'
    # alt bölüm: kendi bayrağını tasarla (boş bayrak)
    x0, y0, w, h = 55, 184, 100, 80
    alt = ''
    for k in range(10):
        alt += f' L{f(x0 + w - k * 10 - 5)},{f(y0 + h + 6)} L{f(x0 + w - (k + 1) * 10)},{f(y0 + h)}'
    o += '<path d="M40,180 Q105,188 170,180" fill="none" stroke-width="1"/>'
    o += f'<path d="M{x0},{y0} L{x0 + w},{y0} L{x0 + w},{y0 + h}{alt} Z" stroke-dasharray="2.4 1.6"/>'
    return boyama(g(o) + S.kalem(150, 250, 0.9))


def _lale(x, y, s, aci=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(aci)}) scale({f(s)})">'
            '<path d="M0,0 C-1,-10 0,-20 0,-26" fill="none"/>'
            '<path d="M0,-6 C-8,-10 -12,-18 -10,-26 C-6,-20 -3,-14 0,-10 Z"/>'
            '<path d="M0,-24 C-8,-26 -10,-34 -7,-44 C-4,-40 -2,-38 0,-38 C2,-38 4,-40 7,-44 C10,-34 8,-26 0,-24 Z"/>'
            '<path d="M0,-25 C-3,-30 -2,-38 0,-46 C2,-38 3,-30 0,-25 Z"/></g>')


def _karanfil(x, y, s, aci=0):
    tepe = ''.join(f'<path d="M0,-30 L{f(-12 + k * 6)},-44 " fill="none"/>' for k in range(5))
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(aci)}) scale({f(s)})">'
            '<path d="M0,0 C1,-10 0,-20 0,-26" fill="none"/>'
            '<path d="M0,-24 C-5,-24 -6,-30 -5,-32 L5,-32 C6,-30 5,-24 0,-24 Z"/>'
            '<path d="M-5,-32 C-14,-34 -15,-42 -12,-46 C-9,-43 -7,-44 -6,-48 C-3,-44 -1,-45 0,-49 '
            'C1,-45 3,-44 6,-48 C7,-44 9,-43 12,-46 C15,-42 14,-34 5,-32 Z"/></g>')


def _saz_yapragi(x, y, s, aci=0):
    return (f'<g transform="translate({f(x)} {f(y)}) rotate({f(aci)}) scale({f(s)})">'
            '<path d="M0,0 C-8,-12 -8,-30 2,-46 C4,-34 10,-22 6,-10 L8,-14 C9,-8 6,-3 0,0 Z"/>'
            '<path d="M0,-3 C-2,-16 -1,-30 2,-42" fill="none"/></g>')


def cini():
    """Çini (Türkiye): kare karo; ortada vazodan çıkan lale, karanfil ve saz yaprakları, köşelerde rumi kıvrımlar."""
    o = '<rect x="25" y="50" width="160" height="214" rx="2"/>'
    o += '<rect x="33" y="58" width="144" height="198" rx="1"/>'
    # kenar şeridi: küçük yapraklar
    for k in range(9):
        o += yaprak(41 + k * 16, 54, 0, 1, 0, 0).replace('<path', '<path') if False else ''
    for k in range(10):
        x = 37 + k * 15
        o += f'<path d="M{x},54 q3.75,-3 7.5,0 t7.5,0" fill="none" stroke-width="0.8"/>'
        o += f'<path d="M{x},260 q3.75,3 7.5,0 t7.5,0" fill="none" stroke-width="0.8"/>'
    for k in range(13):
        y = 61 + k * 15
        o += f'<path d="M29,{y} q-3,3.75 0,7.5 t0,7.5" fill="none" stroke-width="0.8"/>'
        o += f'<path d="M181,{y} q3,3.75 0,7.5 t0,7.5" fill="none" stroke-width="0.8"/>'
    # vazo
    o += ('<path d="M92,244 C84,236 84,222 94,214 C90,210 92,204 98,204 L112,204 C118,204 120,210 116,214 '
          'C126,222 126,236 118,244 Z"/>')
    o += '<path d="M90,228 L120,228" fill="none" stroke-width="0.8"/>' + daire(105, 236, 3)
    o += _lale(105, 204, 1.25)
    o += '<path d="M105,204 C104,184 105,164 105,150" fill="none"/>' + _lale(105, 156, 1.2)
    o += _karanfil(105, 204, 1.0, -38) + _karanfil(105, 204, 1.0, 38)
    o += _lale(105, 204, 1.0, -62) + _lale(105, 204, 1.0, 62)
    o += _saz_yapragi(100, 206, 1.2, -100) + _saz_yapragi(110, 206, 1.2, 100).replace('scale(1.2)', 'scale(-1.2 1.2)')
    o += _saz_yapragi(104, 190, 0.9, -20) + _saz_yapragi(106, 190, 0.9, 20).replace('scale(0.9)', 'scale(-0.9 0.9)')
    # köşe rumileri
    for x, y, sx, sy in ((37, 62, 1, 1), (173, 62, -1, 1), (37, 252, 1, -1), (173, 252, -1, -1)):
        o += (f'<g transform="translate({x} {y}) scale({sx} {sy})">'
              '<path d="M0,0 C14,0 24,6 24,16 C24,22 18,24 15,20 C12,16 16,12 19,15 C17,8 10,4 0,4 Z"/>'
              '<path d="M0,0 C0,14 6,24 16,24 C22,24 24,18 20,15 C16,12 12,16 15,19 C8,17 4,10 4,0 Z"/></g>')
    # küçük çiçekler (hatayi)
    for x, y in ((55, 118), (155, 118), (55, 178), (155, 178)):
        for k in range(5):
            o += yaprak(x, y, 2.5, 9, k * 72 - 90, 3.5)
        o += daire(x, y, 2.8)
    return boyama(g(o))


def geometrik():
    """Geometrik yıldız deseni (Arap ve Türk mimarisi): sekiz köşeli yıldızlar ve aralarındaki haç biçimli
    parçalardan oluşan döşeme. Yalnız geometri, yazı ve simge yok."""
    a = 34  # ızgara adımı
    x0, y0, sut, sat = 20, 52, 5, 6
    xx0 = 105 - sut * a / 2
    o = ''
    for i in range(sut):
        for j in range(sat):
            cx, cy = xx0 + a / 2 + i * a, y0 + a / 2 + j * a
            R = a * 0.5
            # sekiz köşeli yıldız: iki kare
            kare = lambda aci: [kutup(cx, cy, R * 0.92, aci + k * 90) for k in range(4)]  # noqa: E731
            pts = []
            for k in range(8):
                pts.append(kutup(cx, cy, R * 0.92, k * 45))
                pts.append(kutup(cx, cy, R * 0.62, k * 45 + 22.5))
            o += poly(pts)
            o += poly([kutup(cx, cy, R * 0.36, k * 45 + 22.5) for k in range(8)])
            o += daire(cx, cy, R * 0.16)
            del kare
    # dış çerçeve
    o = f'<rect x="{f(xx0)}" y="{y0}" width="{sut * a}" height="{sat * a}"/>' + o
    for i in range(sut + 1):
        for j in range(sat + 1):
            x, y = xx0 + i * a, y0 + j * a
            if 0 < i < sut and 0 < j < sat:
                o += poly([(x, y - 6), (x + 6, y), (x, y + 6), (x - 6, y)])
    return boyama(g(o, kal=1.0))


def hohloma():
    """Hohloma (Rusya): yuvarlak tahta tabak; ortada kırmızı çilek ve üvez kümeleri, kıvrık 'ot' fırça izleri, yapraklar."""
    cx, cy = 105, 157
    o = daire(cx, cy, 96) + daire(cx, cy, 86)
    for k in range(36):
        o += yaprak(cx, cy, 87, 95, k * 10, 2.2)
    # merkez dal
    o += '<path d="M60,214 C80,190 100,170 104,140 C108,120 120,108 136,100" fill="none"/>'
    o += '<path d="M104,140 C92,126 80,122 66,124" fill="none"/>'
    o += '<path d="M100,170 C118,172 136,182 146,198" fill="none"/>'
    # çilekler
    for x, y, a_ in ((140, 96, 20), (62, 122, -30), (150, 202, 160), (120, 160, 0)):
        o += (f'<g transform="translate({x} {y}) rotate({a_})">'
              '<path d="M0,-12 C10,-12 12,-2 7,6 C4,11 -4,11 -7,6 C-12,-2 -10,-12 0,-12 Z"/>'
              '<path d="M-6,-12 L-3,-16 L0,-13 L3,-16 L6,-12" fill="none"/>'
              + ''.join(daire(dx, dy, 0.7, ' fill="#222"') for dx, dy in ((-4, -5), (2, -6), (5, 0), (-2, 1), (0, 6), (-5, 3), (4, 5)))
              + '</g>')
    # üvez kümeleri
    for bx, by in ((84, 150), (128, 132), (82, 190)):
        for dx, dy in ((0, 0), (6, -3), (-6, -3), (3, 5), (-3, 5), (0, -8), (8, 4), (-8, 4)):
            o += daire(bx + dx, by + dy, 3)
    # yapraklar
    for x, y, a_ in ((90, 168, -40), (112, 118, 30), (72, 202, -70), (132, 186, 60), (96, 130, -120), (118, 150, 100)):
        o += (f'<g transform="translate({x} {y}) rotate({a_})"><path d="M0,0 C6,-6 16,-6 22,0 C16,6 6,6 0,0 Z"/>'
              '<path d="M0,0 L20,0" fill="none" stroke-width="0.6"/></g>')
    # ot kıvrımları
    for x, y, a_ in ((60, 92, 0), (150, 130, 180), (58, 160, 90), (156, 168, -90), (100, 92, 20), (110, 226, 200)):
        o += (f'<g transform="translate({x} {y}) rotate({a_})" fill="none">'
              '<path d="M0,0 C6,-8 16,-8 18,0 C19,5 13,7 11,3"/><path d="M4,-4 C2,-9 -2,-11 -6,-10"/>'
              '<path d="M12,-6 C13,-11 17,-13 20,-12"/></g>')
    return boyama(g(o))


def _azulejo_ceyrek():
    """Tek karonun içi (0..50): köşesinde çeyrek çiçek; dört karo yan yana gelince ortada çiçek oluşur."""
    o = '<rect x="0" y="0" width="50" height="50"/>'
    for k in range(3):
        o += yaprak(50, 50, 4, 26, 180 + 22.5 + k * 22.5, 5)
    o += f'<path d="M50,38 A12,12 0 0 0 38,50" fill="none"/>'
    o += f'<path d="M50,44 A6,6 0 0 0 44,50" fill="none"/>'
    # kenar ortalarında yarım kıvrım
    o += '<path d="M25,0 C22,6 28,10 25,16 C22,10 28,6 25,0" />'
    o += '<path d="M0,25 C6,22 10,28 16,25 C10,22 6,28 0,25" />'
    o += '<path d="M50,25 C44,22 40,28 34,25 C40,22 44,28 50,25" />'
    o += '<path d="M25,50 C22,44 28,40 25,34 C22,40 28,44 25,50" />'
    o += daire(25, 25, 4) + ''.join(yaprak(25, 25, 4, 10, k * 90 + 45, 2.5) for k in range(4))
    return o


def azulejo():
    """Azulejo (Portekiz, Brezilya): mavi beyaz karolar. 3×4 karo; her dört karonun köşeleri birleşince çiçek olur."""
    o = ''
    x0, y0, a = 25, 77, 40
    for i in range(4):
        for j in range(4):
            sx, sy = (-1 if i % 2 else 1), (-1 if j % 2 else 1)
            tx = x0 + i * a + (a if sx < 0 else 0)
            ty = y0 + j * a + (a if sy < 0 else 0)
            o += f'<g transform="translate({tx} {ty}) scale({sx * 0.8:.2f} {sy * 0.8:.2f})">{_azulejo_ceyrek()}</g>'
    return boyama(g(o, kal=1.0) + f'<circle cx="190" cy="270" r="0" />')


def jianzhi():
    """Çin kâğıt kesme sanatı (jianzhi): yuvarlak pencere süsü; ortada iki balık, çevresinde bulut kıvrımları ve çiçekler."""
    cx, cy = 105, 157
    o = daire(cx, cy, 92) + daire(cx, cy, 84)
    for k in range(24):
        x, y = kutup(cx, cy, 88, k * 15)
        o += daire(x, y, 1.8)
    # bulut kıvrımları halkası
    for k in range(8):
        a = k * 45 + 22.5
        x, y = kutup(cx, cy, 70, a)
        o += (f'<g transform="translate({f(x)} {f(y)}) rotate({f(a + 90)})">'
              '<path d="M-12,4 C-14,-4 -6,-8 -2,-4 C0,-10 10,-10 10,-2 C16,-2 16,6 10,6 Z"/>'
              '<path d="M-6,1 C-6,-2 -3,-3 -1,-1 M3,0 C3,-4 7,-4 7,-1" fill="none" stroke-width="0.7"/></g>')
    for k in range(8):
        a = k * 45
        x, y = kutup(cx, cy, 70, a)
        for m in range(6):
            o += yaprak(x, y, 1.5, 7.5, m * 60, 2.6)
        o += daire(x, y, 1.6)
    o += daire(cx, cy, 52)
    # iki balık (yin-yang gibi değil: alt alta, karşılıklı)
    for sy, ty in ((1, -16), (-1, 16)):
        o += (f'<g transform="translate({cx} {cy + ty}) scale({sy} 1)">'
              '<path d="M-30,0 C-20,-14 10,-16 22,-2 L34,-12 C32,-4 32,4 34,12 L22,2 C10,16 -20,14 -30,0 Z"/>'
              '<circle cx="-20" cy="-2" r="2.6"/><circle cx="-20" cy="-2" r="0.9" fill="#222"/>'
              '<path d="M-10,-8 C-6,-2 -6,2 -10,8 M-2,-9 C2,-3 2,3 -2,9 M6,-8 C10,-3 10,3 6,8" fill="none" stroke-width="0.7"/>'
              '<path d="M-4,-11 C0,-18 8,-18 12,-10" /></g>')
    for x, y in ((cx - 36, cy), (cx + 36, cy)):
        o += daire(x, y, 3) + ''.join(yaprak(x, y, 3, 9, m * 72, 3) for m in range(5))
    return boyama(g(o))


# ================= Renk ve boya =================

def _renkli(renk):
    return f' fill="{renk}"'


def renk_cemberi():
    """12 dilimli renk çemberi: ana renklerin yeri renkli noktayla, ara renklerin yeri iki noktayla gösterilir."""
    cx, cy = 105, 152
    R, r_ = 82, 34
    o = ''
    renk = {0: KIRMIZI, 4: SARI, 8: MAVI}
    for k in range(12):
        a0, a1 = k * 30 - 105, k * 30 - 75
        p1, p2 = kutup(cx, cy, R, a0), kutup(cx, cy, R, a1)
        q1, q2 = kutup(cx, cy, r_, a1), kutup(cx, cy, r_, a0)
        o += (f'<path d="M{f(p1[0])},{f(p1[1])} A{R},{R} 0 0 1 {f(p2[0])},{f(p2[1])} L{f(q1[0])},{f(q1[1])} '
              f'A{r_},{r_} 0 0 0 {f(q2[0])},{f(q2[1])} Z"/>')
    o += daire(cx, cy, r_ - 8)
    ipucu = ''
    for k in range(12):
        x, y = kutup(cx, cy, R + 9, k * 30 - 90)
        if k in renk:
            ipucu += daire(x, y, 4.2, _renkli(renk[k]))
        elif k % 4 == 2:
            iki = (renk[k - 2], renk[(k + 2) % 12])
            ipucu += daire(x - 2.6, y, 2.6, _renkli(iki[0])) + daire(x + 2.6, y, 2.6, _renkli(iki[1]))
        else:
            ipucu += daire(x, y, 1.2, ' fill="#999" stroke="none"')
    # altta: siyah-beyaz ton şeridi
    alt = ''
    for k in range(7):
        alt += f'<rect x="{f(35 + k * 20)}" y="252" width="20" height="16"/>'
    alt += '<rect x="35" y="252" width="20" height="16" fill="#fff"/><rect x="155" y="252" width="20" height="16" fill="#222"/>'
    return boyama(g(o) + g(ipucu, kal=0.5) + g(alt, kal=0.9))


def renk_karistirma():
    """Renk karıştırma kartı: iki renkli daire + iki renkli daire = boş daire (çocuk karışımı boyar).
    Son satırlar: renk + beyaz (açık ton), renk + siyah (koyu ton)."""
    satirlar = [(KIRMIZI, SARI), (SARI, MAVI), (MAVI, KIRMIZI), (KIRMIZI, '#FFFFFF'), (MAVI, '#222222')]
    o = ''
    for i, (a_, b_) in enumerate(satirlar):
        y = 66 + i * 42
        o += daire(40, y, 14, _renkli(a_)) + daire(92, y, 14, _renkli(b_)) + daire(160, y, 17)
        o += f'<path d="M61,{y} h12 M67,{y - 6} v12" fill="none" stroke-width="1.6"/>'
        o += f'<path d="M115,{y - 4} h20 M115,{y + 4} h20" fill="none" stroke-width="1.6"/>'
        # fırça
        o += (f'<g transform="translate(178 {y + 14}) rotate(-40)"><rect x="-1.6" y="0" width="3.2" height="14" rx="1.4" '
              f'fill="#C8553D"/><path d="M-2,0 L2,0 L1.4,-5 L0,-7 L-1.4,-5 Z" fill="#F3D9B1"/></g>')
    return boyama(g(o, kal=1.0))


def _manzara(x, y, s):
    """Basit manzara: güneş, iki tepe, ev, ağaç, bulut (sıcak-soğuk ve ton alıştırmaları için)."""
    return (f'<g transform="translate({f(x)} {f(y)}) scale({f(s)})">'
            '<rect x="0" y="0" width="160" height="90" rx="3"/>'
            '<circle cx="128" cy="22" r="11"/>'
            '<path d="M0,62 C30,40 60,44 84,60 C104,48 136,44 160,58 L160,90 L0,90 Z"/>'
            '<path d="M30,52 L30,74 L58,74 L58,52 L44,40 Z"/><rect x="40" y="62" width="8" height="12"/>'
            '<rect x="33" y="56" width="6" height="6"/>'
            '<path d="M108,76 L108,58" fill="none"/><circle cx="108" cy="50" r="10"/>'
            '<path d="M66,22 C62,14 74,10 78,16 C82,10 94,12 92,20 C98,22 96,30 90,30 L68,30 C62,30 60,24 66,22 Z"/>'
            '</g>')


def sicak_soguk():
    """Aynı manzara iki kez: üstte sıcak renklerle (kırmızı, turuncu, sarı), altta soğuk renklerle (mavi, yeşil, mor)."""
    o = g(_manzara(25, 52, 1.0)) + g(_manzara(25, 168, 1.0))
    ip = ''
    for i, r_ in enumerate((KIRMIZI, TURUNCU, SARI)):
        ip += daire(60 + i * 12, 148, 4.2, _renkli(r_))
    for i, r_ in enumerate((MAVI, YESIL, MOR)):
        ip += daire(60 + i * 12, 264, 4.2, _renkli(r_))
    # güneş (sıcak) ve kar tanesi (soğuk) simgesi
    gunes = daire(150, 148, 4, _renkli(SARI)) + ''.join(
        f'<path d="M{f(kutup(150, 148, 6, k * 45)[0])},{f(kutup(150, 148, 6, k * 45)[1])} '
        f'L{f(kutup(150, 148, 8.5, k * 45)[0])},{f(kutup(150, 148, 8.5, k * 45)[1])}" fill="none"/>' for k in range(8))
    kar = ''.join(f'<path d="M{f(kutup(150, 264, 7.5, k * 60)[0])},{f(kutup(150, 264, 7.5, k * 60)[1])} '
                  f'L{f(kutup(150, 264, 7.5, k * 60 + 180)[0])},{f(kutup(150, 264, 7.5, k * 60 + 180)[1])}" '
                  f'fill="none" stroke="{MAVI}"/>' for k in range(3))
    return boyama(o + g(ip + gunes + kar, kal=0.6))


def ton_merdiveni():
    """Açık-koyu ton merdiveni: üç sıra altı kutu (kurşun kalem, mavi, kırmızı); ilk kutu beyaz, son kutu en koyu.
    Altta ışık alan bir top: güneş yönünden açık, karşı taraftan koyu boyanır."""
    o = ''
    renkler = ('#222', '#1F4F99', '#A52A2A')
    for i, son_ in enumerate(renkler):
        y = 56 + i * 34
        for k in range(6):
            o += f'<rect x="{f(30 + k * 26)}" y="{y}" width="24" height="24" rx="2"/>'
        o += f'<rect x="160" y="{y}" width="24" height="24" rx="2" fill="{son_}"/>'
        o += daire(22, y + 12, 3.4, _renkli(son_ if i else '#888'))
    # top ve güneş
    top = daire(98, 214, 40) + '<ellipse cx="104" cy="257" rx="40" ry="6" stroke-dasharray="2 1.6"/>'
    gunes = daire(166, 166, 8, _renkli(SARI)) + ''.join(
        f'<path d="M{f(kutup(166, 166, 11, k * 45)[0])},{f(kutup(166, 166, 11, k * 45)[1])} '
        f'L{f(kutup(166, 166, 15, k * 45)[0])},{f(kutup(166, 166, 15, k * 45)[1])}" fill="none"/>' for k in range(8))
    ok = '<path d="M154,176 L132,196 M132,196 l2,-7 M132,196 l7,-2" fill="none" stroke-width="0.9"/>'
    return boyama(g(o, kal=0.9) + g(top) + g(gunes + ok, kal=0.8))


def suluboya_alistirma():
    """Suluboya alıştırması: düz boya, koyudan açığa, ıslak üstüne ıslak ve kuru fırça kutuları; altta boyanacak balon."""
    o = ''
    kutular = [(30, 54), (112, 54), (30, 112), (112, 112)]
    for x, y in kutular:
        o += f'<rect x="{x}" y="{y}" width="70" height="46" rx="3"/>'
    ic = ''
    # simgeler: düz fırça izi
    ic += f'<rect x="34" y="94" width="14" height="3" fill="{MAVI}" stroke="none"/>'
    # koyudan açığa: üç küçük kare
    for k, op in enumerate((1, .6, .25)):
        ic += f'<rect x="{116 + k * 6}" y="93" width="5" height="5" fill="{MAVI}" fill-opacity="{op}" stroke="none"/>'
    # ıslak: damla
    ic += f'<path d="M37,142 C37,142 33,148 33,150 A4,4 0 0 0 41,150 C41,148 37,142 37,142 Z" fill="{MAVI}" stroke="none"/>'
    # kuru fırça: kırık çizgiler
    ic += ''.join(f'<path d="M116,{146 + k * 1.6} h{12 - k * 2}" stroke="{MAVI}" stroke-width="0.8" stroke-dasharray="1.4 0.8" fill="none"/>'
                  for k in range(4))
    # balon ve ip
    balon = ('<path d="M105,170 C82,170 72,190 76,206 C80,222 96,232 105,234 C114,232 130,222 134,206 '
             'C138,190 128,170 105,170 Z"/><path d="M101,234 L109,234 L105,239 Z"/>'
             '<path d="M105,239 C100,248 110,256 104,266" fill="none"/>')
    # su kabı ve fırça
    kap = ('<path d="M152,246 L156,270 L178,270 L182,246 Z"/><path d="M152,250 L182,250" fill="none" stroke="#3D7FE0"/>'
           '<g transform="translate(170 244) rotate(18)"><rect x="-1.6" y="-26" width="3.2" height="24" rx="1.4" fill="#C8553D"/>'
           '<path d="M-2,-2 L2,-2 L1.4,4 L0,6 L-1.4,4 Z" fill="#555"/></g>')
    return boyama(g(o) + g(ic, kal=0.5) + g(balon + kap))


def pastel_alistirma():
    """Pastel boya alıştırması: tarama, çapraz tarama, iki rengi parmakla karıştırma, noktalama kutuları; altta boyanacak balık."""
    o = ''
    for x, y in ((30, 54), (112, 54), (30, 112), (112, 112)):
        o += f'<rect x="{x}" y="{y}" width="70" height="46" rx="3"/>'
    ic = ''
    ic += ''.join(f'<path d="M{34 + k * 3},98 l6,-8" stroke="{KIRMIZI}" stroke-width="0.9" fill="none"/>' for k in range(4))
    ic += ''.join(f'<path d="M{116 + k * 3},98 l6,-8 M{122 + k * 3},98 l-6,-8" stroke="{MAVI}" stroke-width="0.7" fill="none"/>'
                  for k in range(3))
    ic += (f'<rect x="34" y="144" width="7" height="7" fill="{SARI}" stroke="none"/>'
           f'<rect x="41" y="144" width="7" height="7" fill="{KIRMIZI}" stroke="none"/>'
           '<path d="M50,144 C52,140 56,140 57,144 L57,152 L50,152 Z" fill="#F3D9B1" stroke="#222" stroke-width="0.5"/>')
    ic += ''.join(daire(118 + (k % 4) * 3.4, 144 + (k // 4) * 3.4, 0.9, f' fill="{YESIL}" stroke="none"') for k in range(12))
    balik = ('<path d="M44,212 C60,184 118,180 140,210 L170,188 C164,204 164,220 170,236 L140,214 '
             'C118,244 60,240 44,212 Z"/><circle cx="66" cy="206" r="5"/><circle cx="66" cy="206" r="1.8" fill="#222"/>'
             '<path d="M84,192 C92,204 92,220 84,232 M100,190 C108,204 108,220 100,234 M116,194 C122,204 122,220 116,230" fill="none"/>'
             '<path d="M90,190 C96,176 116,176 124,192" /><path d="M96,234 C100,244 112,246 118,236"/>'
             '<path d="M50,214 C54,218 58,218 62,216" fill="none"/>')
    return boyama(g(o) + g(ic, kal=0.5) + g(balik))


# ================= Ünlü eserler (yeniden çizilmiş) =================

def _spiral(cx, cy, r0, tur=2.2, yon=1, adim=60):
    pts = []
    for k in range(adim + 1):
        t = k / adim
        a = yon * t * tur * 2 * math.pi
        rr = r0 * (0.12 + 0.88 * t)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, kapali=False, ek=' fill="none"')


def yildizli_gece():
    """Van Gogh, Yıldızlı Gece (1889) esinli: kıvrılan gökyüzü, halelı yıldızlar, hilal, öne servi ağacı, tepeler ve köy."""
    o = '<rect x="18" y="44" width="174" height="226" rx="2"/>'
    # gökyüzü kıvrımları
    o += '<path d="M18,120 C50,100 70,130 100,112 C126,96 150,118 192,100" fill="none"/>'
    o += '<path d="M18,104 C44,86 70,112 96,98 C120,84 150,102 192,84" fill="none"/>'
    o += _spiral(110, 104, 18, 1.8, 1) + _spiral(110, 104, 26, 1.0, 1)
    o += _spiral(72, 82, 12, 1.6, -1)
    # yıldızlar ve haleler
    for x, y, rr in ((40, 64, 6), (78, 58, 5), (126, 62, 6), (150, 90, 5), (60, 124, 5), (92, 140, 4.5), (140, 132, 4.5)):
        o += daire(x, y, rr) + daire(x, y, rr + 5, ' fill="none"') + daire(x, y, rr * 0.45)
    # hilal + hale
    o += daire(170, 64, 15, ' fill="none"') + Z.hilal(170, 64, 10, 9, 5, 200)
    # tepeler ve köy
    o += '<path d="M18,186 C50,166 80,178 108,170 C136,162 160,170 192,158 L192,270 L18,270 Z"/>'
    o += '<path d="M18,206 C60,196 120,204 192,190" fill="none"/>'
    for i, (x, y, w, h) in enumerate(((92, 206, 14, 12), (110, 210, 16, 11), (130, 204, 13, 13), (150, 208, 15, 11),
                                       (170, 202, 14, 12), (100, 228, 16, 12), (122, 230, 14, 11), (144, 228, 16, 12),
                                       (166, 226, 14, 12))):
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/><path d="M{x - 1},{y} L{x + w / 2},{y - 6} L{x + w + 1},{y} Z"/>'
        o += f'<rect x="{x + w / 2 - 1.8}" y="{y + 4}" width="3.6" height="3.6"/>'
    # servi ağacı
    o += ('<path d="M44,270 C30,236 34,200 40,170 C44,150 42,128 52,96 C58,124 60,150 66,170 C74,200 74,236 64,270 Z"/>'
          '<path d="M52,112 C48,140 50,170 46,200 C44,224 48,248 50,268 M58,150 C60,180 60,220 58,262" fill="none"/>')
    return boyama(g(o))


def aycicekleri():
    """Van Gogh, Ayçiçekleri (1888) esinli: masa üstünde toprak vazo, içinde açmış ve solmuş ayçiçekleri."""
    o = '<path d="M18,224 L192,224 L192,270 L18,270 Z"/><path d="M18,224 L192,224" fill="none" stroke-width="1.6"/>'
    o += ('<path d="M78,196 C70,210 70,236 84,252 L126,252 C140,236 140,210 132,196 Z"/>'
          '<path d="M74,214 L136,214" fill="none"/><path d="M80,196 L130,196" fill="none" stroke-width="1.4"/>')
    cicekler = ((105, 120, 22, 0), (72, 132, 18, 1), (140, 128, 19, 0), (88, 90, 16, 0), (126, 86, 15, 1),
                (60, 172, 14, 0), (152, 170, 15, 0), (108, 160, 14, 0), (104, 64, 13, 1))
    sap = ''
    for x, y, rr, s_ in cicekler:
        sap += f'<path d="M{x},{y} C{(x + 105) / 2},{y + 30} 105,{170} 105,198" fill="none"/>'
    o += sap
    for x, y, rr, solgun in cicekler:
        n = 14 if not solgun else 10
        for k in range(n):
            if solgun:
                o += damla(x, y, rr * 0.45, rr * (1.05 + 0.15 * (k % 2)), k * 360 / n + 8, rr * 0.16)
            else:
                o += yaprak(x, y, rr * 0.5, rr * 1.05, k * 360 / n, rr * 0.16)
        o += daire(x, y, rr * 0.55)
        o += ''.join(daire(*kutup(x, y, rr * 0.3, m * 72), 0.9, ' fill="#222"') for m in range(5))
    for x, y, a_ in ((90, 186, 150), (124, 182, 30), (70, 196, 160)):
        o += (f'<g transform="translate({x} {y}) rotate({a_})"><path d="M0,0 C6,-8 18,-8 24,0 C18,8 6,8 0,0 Z"/>'
              '<path d="M0,0 L22,0" fill="none" stroke-width="0.6"/></g>')
    return boyama(g(o))


def buyuk_dalga():
    """Hokusai, Kanagawa açıklarında büyük dalga (yaklaşık 1831) esinli: pençe köpüklü dev dalga, kayıklar, uzakta karlı dağ."""
    o = '<rect x="18" y="44" width="174" height="226" rx="2"/>'
    # ufuk ve uzaktaki deniz
    o += '<path d="M100,214 L192,214" fill="none"/><path d="M120,226 q6,-4 12,0 t12,0 t12,0 t12,0 t12,0" fill="none" stroke-width="0.8"/>'
    o += '<path d="M150,60 C146,52 156,48 160,54 C164,48 174,50 172,58 C178,60 176,66 170,66 L152,66 C146,66 146,60 150,60 Z"/>'
    # uzaktaki dağ
    o += '<path d="M120,214 L142,186 L164,214 Z"/><path d="M136,194 L142,186 L148,194 L144,197 L140,194 Z"/>'
    # dev dalga
    o += ('<path d="M18,270 L18,190 C30,150 60,108 104,92 C132,82 158,94 166,116 C150,104 132,108 126,122 '
          'C140,118 150,128 146,140 C132,130 116,140 116,156 C112,186 80,220 70,270 Z"/>')
    o += ('<path d="M30,196 C44,156 70,124 104,110 M40,214 C54,176 78,146 108,132 M52,236 C64,200 88,170 112,158" fill="none"/>')
    # köpük pençeleri
    for k in range(9):
        x, y = 104 + k * 6.6, 92 + (k - 4) ** 2 * 0.9 - 2
        o += f'<path d="M{f(x)},{f(y)} c-2,-5 2,-9 5,-6 c-3,0 -3,4 0,5" fill="none"/>'
        o += daire(x + 3, y - 8, 1.6)
    for x, y in ((128, 70), (140, 66), (152, 72), (116, 76), (164, 80), (172, 94)):
        o += daire(x, y, 1.8)
    # küçük dalga
    o += '<path d="M70,270 C90,236 120,224 140,232 C126,232 120,240 124,248 C140,236 160,240 192,232 L192,270 Z"/>'
    # kayıklar
    for x, y, a_ in ((84, 200, -28), (150, 246, 8)):
        o += (f'<g transform="translate({x} {y}) rotate({a_})"><path d="M-30,0 C-20,8 20,8 30,-2 L24,4 C10,10 -16,10 -30,0 Z"/>'
              + ''.join(daire(-18 + m * 7, -1.5, 2) for m in range(6)) + '</g>')
    return boyama(g(o))


def japon_koprusu():
    """Monet, Nilüfer havuzu üzerindeki Japon köprüsü (1899) esinli: kemerli tahta köprü, nilüferler, sarkan söğüt dalları."""
    o = '<rect x="18" y="44" width="174" height="226" rx="2"/>'
    # söğüt dalları arka plan
    for k in range(10):
        x = 24 + k * 18
        o += f'<path d="M{x},44 C{x - 6},80 {x + 6},110 {x - 2},{140 + (k % 3) * 8}" fill="none" stroke-width="0.8"/>'
    # köprü
    o += ('<path d="M18,138 C60,100 150,100 192,138 L192,150 C150,114 60,114 18,150 Z"/>'
          '<path d="M18,118 C60,82 150,82 192,118 L192,124 C150,88 60,88 18,124 Z"/>')
    for k in range(13):
        x = 26 + k * 13.2
        tep = 118 - 34 * math.sin(math.pi * (x - 18) / 174) + 4
        alt = 150 - 34 * math.sin(math.pi * (x - 18) / 174) - 6
        o += f'<path d="M{f(x)},{f(tep)} L{f(x)},{f(alt)}" fill="none"/>'
    # su ve nilüferler
    o += '<path d="M18,180 C60,174 140,186 192,178" fill="none" stroke-width="0.8"/>'
    o += '<path d="M18,214 C70,206 130,220 192,210" fill="none" stroke-width="0.8"/>'
    for x, y, s in ((44, 196, 1.0), (92, 228, 1.2), (140, 200, 1.0), (150, 246, 0.9), (60, 252, 1.0), (126, 256, 0.8),
                    (110, 186, 0.7)):
        o += (f'<g transform="translate({x} {y}) scale({s})"><path d="M0,0 L14,-3 A15,6 0 1 1 13,3 Z"/>'
              '</g>')
    for x, y in ((48, 190), (96, 222), (152, 194), (64, 246)):
        o += Z.nilufer(x, y, 0.55).replace('stroke="#3D7FE0"', 'stroke="#222"')
    return boyama(g(o))


def hayat_agaci():
    """Klimt, Hayat Ağacı (1909) esinli: gövdeden çıkan, kıvrıla kıvrıla sarmal yapan dallar ve dalların üstünde göz motifleri."""
    o = ''
    o += '<path d="M96,270 C98,240 96,212 100,190 L110,190 C114,212 112,240 114,270 Z"/>'
    o += '<path d="M18,270 L192,270" fill="none"/>'
    dallar = ((100, 192, -1, 70, 120), (110, 192, 1, 140, 120), (102, 200, -1, 50, 176), (108, 200, 1, 160, 176),
              (104, 190, -1, 84, 84), (106, 190, 1, 126, 84))
    for x0, y0, yon, x1, y1 in dallar:
        o += f'<path d="M{x0},{y0} C{(x0 + x1) / 2},{y0 - 10} {x1 - yon * 10},{y1 + 20} {x1},{y1}" fill="none" stroke-width="1.6"/>'
        o += _spiral(x1, y1, 16, 1.6, -yon)
        # dal üstünde küçük sarmallar
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 4
        o += _spiral(mx, my - 8, 7, 1.4, yon)
    for x, y in ((40, 100), (170, 100), (36, 160), (174, 160), (60, 60), (150, 60), (105, 58)):
        o += _spiral(x, y, 11, 1.8, 1 if x < 105 else -1)
    # göz motifleri (Mısır sanatından gelen süs) — dallar boyunca
    for x, y in ((80, 140), (130, 140), (90, 110), (120, 110), (70, 196), (140, 196)):
        o += f'<path d="M{x - 6},{y} Q{x},{y - 5} {x + 6},{y} Q{x},{y + 5} {x - 6},{y} Z"/>' + daire(x, y, 1.6)
    # yere dökülen küçük daireler (yapraklar)
    for k in range(14):
        if not 90 < 30 + k * 11.5 < 120:
            o += daire(30 + k * 11.5, 262 - (k % 3) * 4, 2.4)
    return boyama(g(o))


def arles_oda():
    """Van Gogh, Arles'daki yatak odası (1888) esinli: perspektifli oda, tahta yatak, sandalye, masa, pencere, duvarda tablolar."""
    o = '<path d="M18,44 L192,44 L192,270 L18,270 Z"/>'
    o += '<path d="M60,70 L150,70 L150,170 L60,170 Z"/>'          # arka duvar
    o += '<path d="M18,44 L60,70 M192,44 L150,70 M18,270 L60,170 M192,270 L150,170" fill="none"/>'
    for k in range(1, 6):
        y = 170 + k * 16.6
        o += f'<path d="M{f(60 - (y - 170) * 0.42)},{f(y)} L{f(150 + (y - 170) * 0.42)},{f(y)}" fill="none" stroke-width="0.6"/>'
    # pencere ve tablolar
    o += '<path d="M116,80 L142,80 L142,116 L116,116 Z"/><path d="M129,80 L129,116 M116,98 L142,98" fill="none"/>'
    o += '<rect x="66" y="82" width="16" height="20"/><rect x="88" y="80" width="18" height="22"/>'
    o += '<path d="M158,92 L174,84 L174,108 L158,116 Z"/><path d="M161,95 L171,90 L171,105 L161,110 Z" fill="none" stroke-width="0.6"/>'
    # kapı (sol duvar)
    o += '<path d="M24,60 L42,72 L42,160 L24,176 Z"/>' + daire(38, 120, 1.4)
    # masa (arka sol) ve üstünde sürahi, şişe
    o += ('<path d="M66,150 L98,150 L102,158 L62,158 Z"/><path d="M62,158 L62,184 M102,158 L102,184 M70,158 L70,178 M94,158 L94,178" fill="none"/>'
          '<path d="M72,150 L72,138 L77,134 L82,138 L82,150 Z"/><path d="M88,150 L88,140 L90,136 L92,140 L92,150 Z"/>')
    # yatak (sağda)
    o += ('<path d="M112,152 L112,124 L148,124 L148,152 Z"/>'
          '<path d="M112,152 L148,152 L184,222 L124,222 Z"/>'
          '<path d="M124,222 L184,222 L184,236 L124,236 Z"/><path d="M112,152 L124,222 L124,236 L112,166 Z"/>'
          '<path d="M116,156 L144,156 L148,166 L120,166 Z"/>'
          '<path d="M116.2,176.5 L160.6,176.5" fill="none"/>'
          '<path d="M124,236 L124,244 M184,236 L184,244" fill="none"/>')
    # sandalye (ön sol)
    o += ('<g transform="translate(32 206)"><path d="M0,0 L30,0 L34,14 L-4,14 Z"/>'
          '<path d="M-4,14 L-4,46 M34,14 L34,46 M2,14 L4,38 M28,14 L26,38" fill="none"/>'
          '<path d="M2,0 L2,-34 M28,0 L28,-34 M2,-34 L28,-34 M2,-24 L28,-24 M2,-14 L28,-14" fill="none"/></g>')
    return boyama(g(o))


def kendi_yorumun():
    """Kendi yorumunu çiz: müze duvarında boş, süslü çerçeve ve altında boş etiket (eser adı, ressam)."""
    o = '<path d="M18,44 L192,44 L192,270 L18,270 Z" fill="none" stroke="#ccc" stroke-width="0.6"/>'
    o += '<rect x="34" y="62" width="142" height="160" rx="3"/><rect x="44" y="72" width="122" height="140"/>'
    for k in range(4):
        x = 34 + (k % 2) * 142
        y = 62 + (k // 2) * 160
        o += daire(x, y, 6)
    for k in range(12):
        o += daire(40 + k * 11.8, 67, 1.6) + daire(40 + k * 11.8, 217, 1.6)
    o += '<rect x="72" y="236" width="66" height="22" rx="2"/>'
    o += '<path d="M78,244 L132,244 M78,251 L120,251" fill="none" stroke="#bbb" stroke-width="0.6"/>'
    o += '<path d="M105,62 L105,48 M95,62 L105,48 L115,62" fill="none" stroke-width="0.8"/>' + daire(105, 48, 1.6)
    return boyama(g(o) + S.kalem(160, 200, 1.1))


# ================= Kâğıt sanatı =================

def aslan_maskesi():
    """Aslan maskesi: yeleli yüz; gözler kesilir, yanlardaki deliklerden lastik geçirilir."""
    cx, cy = 105, 150
    o = ''
    for k in range(18):
        o += yaprak(cx, cy, 52, 88, k * 20, 13)
    o += daire(cx, cy, 58)
    # kulaklar
    for sx in (-1, 1):
        o += daire(cx + sx * 42, cy - 44, 12) + daire(cx + sx * 42, cy - 44, 6)
    o += daire(cx, cy, 58)
    # burun, ağız, bıyık
    o += '<path d="M93,160 L117,160 L105,174 Z"/>'
    o += '<path d="M105,174 L105,182 M105,182 C98,192 88,188 86,182 M105,182 C112,192 122,188 124,182" fill="none"/>'
    for sy in (-4, 2, 8):
        o += f'<path d="M84,{176 + sy} L60,{172 + sy * 1.6}" fill="none"/><path d="M126,{176 + sy} L150,{172 + sy * 1.6}" fill="none"/>'
    o += ''.join(daire(x, y, 1, ' fill="#222"') for x, y in ((90, 180), (94, 186), (120, 180), (116, 186)))
    gozler = ''.join(kesik(f'M{x - 11},{cy - 12} Q{x},{cy - 24} {x + 11},{cy - 12} Q{x},{cy} {x - 11},{cy - 12} Z')
                     for x in (84, 126))
    delik = ''.join(daire(x, cy, 2.4, ' fill="#fff" stroke="#777" stroke-dasharray="1 0.8" stroke-width="0.5"') for x in (40, 170))
    dis = kesik('M' + ' L'.join(f'{f(kutup(cx, cy, 92, k * 5)[0])},{f(kutup(cx, cy, 92, k * 5)[1])}' for k in range(72)) + ' Z')
    return kes_kagit(g(o) + gozler + delik + dis)


def _kukla(x, y, yuz):
    """Parmak kuklası: üstte yüz, altta parmağa sarılan şerit, sağda yapıştırma payı."""
    o = f'<rect x="{x}" y="{y + 40}" width="70" height="24" rx="2"/>'
    o += f'<path d="M{x + 70},{y + 40} L{x + 80},{y + 43} L{x + 80},{y + 61} L{x + 70},{y + 64}" stroke-dasharray="1.4 1" fill="#eee"/>'
    o += f'<g transform="translate({x + 35} {y + 22})">{yuz}</g>'
    return o


def parmak_kuklalari():
    """Dört parmak kuklası (kedi, tavşan, ayı, kurbağa): kes, şeridi parmağına sar, yapıştırma payından yapıştır."""
    goz = '<circle cx="-6" cy="-2" r="2.2"/><circle cx="6" cy="-2" r="2.2"/><circle cx="-6" cy="-2" r="0.8" fill="#222"/><circle cx="6" cy="-2" r="0.8" fill="#222"/>'
    kedi = ('<path d="M-18,-6 L-16,-24 L-6,-16 L6,-16 L16,-24 L18,-6 C20,10 10,18 0,18 C-10,18 -20,10 -18,-6 Z"/>' + goz +
            '<path d="M-2,4 L2,4 L0,7 Z M0,7 C-2,10 -5,10 -6,8 M0,7 C2,10 5,10 6,8 M-8,6 L-20,4 M8,6 L20,4" fill="none"/>')
    tavsan = ('<path d="M-10,-12 C-14,-40 -4,-44 -4,-14 Z"/><path d="M10,-12 C14,-40 4,-44 4,-14 Z"/>'
              '<circle cx="0" cy="2" r="16"/>' + goz + '<path d="M-2,6 L2,6 L0,8 Z M0,8 L0,11 M-3,12 L3,12" fill="none"/>')
    ayi = ('<circle cx="-13" cy="-13" r="6"/><circle cx="13" cy="-13" r="6"/><circle cx="0" cy="2" r="17"/>' + goz +
           '<ellipse cx="0" cy="8" rx="7" ry="5"/><path d="M-2,6 L2,6 L0,8 Z" fill="#222"/>')
    kurbaga = ('<circle cx="-9" cy="-12" r="6"/><circle cx="9" cy="-12" r="6"/>'
               '<path d="M-19,-4 C-19,-14 19,-14 19,-4 C19,12 -19,12 -19,-4 Z"/>'
               '<circle cx="-9" cy="-12" r="2.4" fill="#222"/><circle cx="9" cy="-12" r="2.4" fill="#222"/>'
               '<path d="M-10,2 C-4,8 4,8 10,2" fill="none"/>')
    o = ''
    for (x, y), yuz in zip(((22, 52), (112, 52), (22, 162), (112, 162)), (kedi, tavsan, ayi, kurbaga)):
        o += _kukla(x, y, yuz)
        o += kesik(f'M{x - 4},{y + 68} L{x - 4},{y + 36} L{x + 12},{y + 36} L{x + 14},{y - 4} L{x + 56},{y - 4} '
                   f'L{x + 58},{y + 36} L{x + 84},{y + 36} L{x + 84},{y + 68} Z')
    return kes_kagit(g(o))


def pop_up_kart():
    """Açılır (pop-up) kart: ortadaki iki kısa çizgi kesilir, kart ortadan katlanır, aradaki basamak öne itilir;
    alttaki pasta kesilip basamağa yapıştırılır."""
    o = '<rect x="22" y="46" width="166" height="118" rx="2"/>'
    o += katla('M22,105 L188,105')
    o += kesik('M92,105 L92,84 M118,105 L118,84') if False else ''
    kesim = ('<path d="M92,93 L92,117 M118,93 L118,117" fill="none" stroke="#222" stroke-width="1"/>')
    o += kesim + katla('M92,93 L118,93') + katla('M92,117 L118,117')
    # kenarda süs
    for k in range(12):
        o += daire(30 + k * 13.6, 52, 1.6) + daire(30 + k * 13.6, 158, 1.6)
    # pasta parçası
    pasta = ('<path d="M76,212 L134,212 L134,246 L76,246 Z"/><path d="M76,222 C86,230 96,214 106,222 C116,230 126,214 134,222" fill="none"/>'
             '<path d="M70,246 L140,246 L140,252 L70,252 Z"/>'
             + ''.join(f'<rect x="{x}" y="196" width="4" height="16"/><path d="M{x + 2},190 C{x},193 {x},195 {x + 2},196 C{x + 4},195 {x + 4},193 {x + 2},190 Z"/>'
                       for x in (88, 103, 118)))
    pasta_kes = kesik('M64,186 L146,186 L146,258 L64,258 Z')
    # balonlar
    bal = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="11"/><path d="M{x},{y + 11} C{x - 3},{y + 18} {x + 3},{y + 22} {x},{y + 28}" fill="none"/>'
                  for x, y in ((36, 200), (172, 196)))
    bal_kes = kesik('M24,184 L50,184 L50,232 L24,232 Z') + kesik('M160,180 L186,180 L186,228 L160,228 Z')
    # ipucu resmi: açık kart yandan
    ip = ('<g transform="translate(173 246)" fill="none" stroke="#3D7FE0" stroke-width="0.8">'
          '<path d="M-20,8 L0,0 L20,8"/><path d="M-6,5.6 L-6,-2 L6,-2 L6,5.6" /></g>')
    return kes_kagit(g(o) + g(pasta + bal) + pasta_kes + bal_kes + ip)


def origami_kopek():
    """Origami köpek yüzü: kareden beş adımda (resimli şema). Katlama çizgileri kesik, yönler okla."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    adimlar = []
    # 1: elmas kare, yatay katlama çizgisi
    adimlar.append('<path d="M50,74 L74,98 L50,122 L26,98 Z"/>' + katla('M26,98 L74,98') +
                   '<path d="M50,78 C40,86 40,106 50,116" fill="none" stroke="#3D7FE0"/><path d="M50,116 l-3,-3 m3,3 l1,-4" fill="none" stroke="#3D7FE0"/>')
    # 2: üçgen (tepe aşağı)
    adimlar.append('<path d="M88,84 L136,84 L112,108 Z" transform="translate(0 0)"/>')
    # 3: kulaklar aşağı katlanır (kesik çizgiler)
    adimlar.append('<path d="M150,84 L198,84 L174,108 Z" transform="translate(0 0)"/>' + katla('M158,84 L166,104') + katla('M190,84 L182,104') +
                   '<path d="M152,82 C150,90 152,96 158,100" fill="none" stroke="#3D7FE0"/><path d="M196,82 C198,90 196,96 190,100" fill="none" stroke="#3D7FE0"/>')
    # 4: kulaklar inmiş
    adimlar.append('<path d="M34,186 L66,186 L50,210 Z"/><path d="M34,186 L26,188 L32,206 L40,196 Z"/><path d="M66,186 L74,188 L68,206 L60,196 Z"/>'
                   + katla('M44,201 L56,201') + '<path d="M50,212 C46,208 46,204 50,200" fill="none" stroke="#3D7FE0"/>')
    # 5: uç yukarı katlanır
    adimlar.append('<path d="M96,186 L128,186 L120,200 L104,200 Z"/><path d="M96,186 L88,188 L94,206 L102,196 Z"/><path d="M128,186 L136,188 L130,206 L122,196 Z"/>')
    # 6: yüz çizilir
    adimlar.append('<path d="M158,186 L190,186 L182,200 L166,200 Z"/><path d="M158,186 L150,188 L156,206 L164,196 Z"/><path d="M190,186 L198,188 L192,206 L184,196 Z"/>'
                   '<circle cx="168" cy="191" r="1.4" fill="#222"/><circle cx="180" cy="191" r="1.4" fill="#222"/><ellipse cx="174" cy="197" rx="2.6" ry="1.8" fill="#222"/>')
    # 2. adıma katlama yönü
    adimlar[1] += '<path d="M112,74 L112,86" fill="none" stroke="#3D7FE0"/>'
    for k, a in enumerate(adimlar):
        x, y = kutular[k]
        o += f'<g transform="translate({0 if k in (0, 3) else 0} {12 if k > 2 else 12})">{a}</g>' if False else a
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    # altta: kare kesme şablonu
    alt = kesik('M70,250 L140,250 L140,250') if False else ''
    alt += '<rect x="60" y="250" width="22" height="22" fill="#F6E2B3" stroke="#222" stroke-width="0.6"/>'
    alt += '<g transform="translate(96 261)">' + S._ok(-6, 0, 6) + '</g>'
    alt += '<g transform="translate(116 250)" stroke="#222" stroke-width="0.6"><path d="M0,0 L22,0 L11,11 Z" fill="#F6E2B3"/></g>'
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(adimlar), kal=0.9) + oklar + alt)


def kolaj_sekiller():
    """Kolaj: renkli geometrik parçalar (kesilir) ve onlarla tamamlanacak ev-ağaç-güneş taslağı."""
    parcalar = ''
    renk = (KIRMIZI, SARI, MAVI, YESIL, TURUNCU, MOR)
    # üst bölüm: parçalar
    k = 0
    for i in range(6):
        x = 30 + i * 26
        r_ = renk[i]
        parcalar += daire(x, 64, 9, _renkli(r_))
        parcalar += f'<rect x="{x - 9}" y="82" width="18" height="18"{_renkli(renk[(i + 2) % 6])}/>'
        parcalar += poly([(x, 106), (x + 10, 124), (x - 10, 124)], ek=_renkli(renk[(i + 4) % 6]))
        parcalar += f'<path d="M{x - 10},140 A10,10 0 0 1 {x + 10},140 Z"{_renkli(renk[(i + 1) % 6])}/>'
        k += 1
    parcalar += f'<rect x="20" y="146" width="80" height="10"{_renkli(YESIL)}/><rect x="110" y="146" width="80" height="10"{_renkli("#8B5A2B")}/>'
    kes = ''.join(kesik(f'M{30 + i * 26 - 12},52 L{30 + i * 26 + 12},52 L{30 + i * 26 + 12},144 L{30 + i * 26 - 12},144 Z')
                  for i in range(6))
    # alt bölüm: taslak (yapıştırma yerleri kesik çizgi)
    taslak = ('<rect x="20" y="164" width="170" height="104" rx="3" fill="#fff" stroke="#bbb" stroke-width="0.6"/>'
              + kesik('M44,214 L74,214 L74,250 L44,250 Z') + kesik('M40,214 L59,192 L78,214 Z')
              + kesik('M54,250 L54,234 L64,234 L64,250') + kesik('M140,250 L140,224') +
              '<circle cx="140" cy="212" r="14" fill="none" stroke="#777" stroke-width="0.55" stroke-dasharray="1.8 1.3"/>'
              '<circle cx="168" cy="184" r="10" fill="none" stroke="#777" stroke-width="0.55" stroke-dasharray="1.8 1.3"/>'
              + kesik('M20,252 L190,252'))
    return kes_kagit(g(parcalar, kal=0.6) + kes + taslak)


def kagit_tac():
    """Kâğıt taç: iki parça zigzag şerit; uçlardaki paydan birleştirilir, taşlar boyanır."""
    o = ''
    for y0 in (60, 160):
        pts = [(20, y0 + 70), (20, y0 + 30)]
        for k in range(5):
            x = 20 + k * 34
            pts += [(x + 17, y0), (x + 34, y0 + 30)]
        pts += [(190, y0 + 70)]
        o += poly(pts)
        o += f'<path d="M20,{y0 + 40} L190,{y0 + 40}" fill="none" stroke-width="0.8"/>'
        o += f'<path d="M20,{y0 + 62} L190,{y0 + 62}" fill="none" stroke-width="0.8"/>'
        for k in range(5):
            x = 37 + k * 34
            o += daire(x, y0 + 4, 3.5)
            o += poly([(x, y0 + 16), (x + 5, y0 + 23), (x, y0 + 30), (x - 5, y0 + 23)])
        for k in range(10):
            o += daire(28 + k * 17, y0 + 51, 3 if k % 2 else 2)
    pay = ''.join(f'<path d="M190,{y0 + 40} L200,{y0 + 43} L200,{y0 + 67} L190,{y0 + 70}" fill="#eee" stroke="#777" '
                  f'stroke-width="0.5" stroke-dasharray="1.4 1"/>' for y0 in (60, 160))
    kes = ''.join(kesik(f'M16,{y0 + 74} L16,{y0 + 28} ' + ' '.join(f'L{20 + k * 34 + 17},{y0 - 5} L{20 + k * 34 + 34},{y0 + 26}' for k in range(5)) + f' L202,{y0 + 40} L202,{y0 + 74} Z')
                  for y0 in (60, 160))
    return kes_kagit(g(o) + pay + kes)


# ================= Parti 2 (20 Aralık 2026) =================

def kente():
    """Kente (Gana): yan yana dikilmiş dar dokuma şeritler; her şeritte sırayla çizgili, zikzaklı, damalı ve
    baklavalı bloklar. Komşu şeritlerde bloklar kaydırılmış (dokumadaki dama etkisi)."""
    o = ''
    x0, y0, w, h, n = 24, 50, 27, 36, 6
    for s in range(6):
        x = x0 + s * w
        for b in range(n):
            y = y0 + b * h
            tip = (b + s) % 4
            o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}"/>'
            if tip == 0:  # yatay çizgiler
                for k in range(1, 6):
                    o += f'<path d="M{x},{y + k * h / 6} L{x + w},{y + k * h / 6}" fill="none"/>'
            elif tip == 1:  # zikzak bant
                pts = [(x, y + 12)] + [(x + (k + 1) * w / 6, y + (6 if k % 2 == 0 else 12)) for k in range(6)]
                pts2 = [(x, y + 24)] + [(x + (k + 1) * w / 6, y + (30 if k % 2 == 0 else 24)) for k in range(6)]
                o += poly(pts + pts2[::-1])
            elif tip == 2:  # dama
                for i in range(3):
                    for j in range(4):
                        if (i + j) % 2 == 0:
                            o += f'<rect x="{f(x + i * w / 3)}" y="{y + j * h / 4}" width="{f(w / 3)}" height="{h / 4}"/>'
            else:  # baklava
                cx, cy = x + w / 2, y + h / 2
                o += poly([(cx, y + 4), (x + w - 4, cy), (cx, y + h - 4), (x + 4, cy)])
                o += poly([(cx, y + 11), (x + w - 10, cy), (cx, y + h - 11), (x + 10, cy)])
        # dikiş yeri
        o += f'<path d="M{x},{y0} L{x},{y0 + n * h}" fill="none" stroke-width="1.6"/>'
    o += f'<rect x="{x0}" y="{y0}" width="{6 * w}" height="{n * h}" fill="none" stroke-width="1.6"/>'
    # alt kenarda saçak
    sacak = ''.join(f'<path d="M{x0 + 3 + k * 4},{y0 + n * h} L{x0 + 3 + k * 4},{y0 + n * h + 8}" fill="none"/>'
                    for k in range(41))
    return boyama(g(o, kal=0.8) + g(sacak, kal=0.6))


def seigaiha():
    """Seigaiha (Japonya): üst üste binen iç içe yarım dairelerden dalga deseni; her sıra yarım çap kaydırılır."""
    R = 17
    x0, y0, x1, y1 = 22, 48, 188, 268
    o = ''
    sira = 0
    y = y0 + R * 0.25
    while y < y1 + R:
        kay = 0 if sira % 2 == 0 else R
        x = x0 - R + kay
        while x < x1 + R:
            for k, oran in enumerate((1, 0.78, 0.56, 0.34)):
                o += daire(x, y, R * oran)
            x += 2 * R
        y += R / 2
        sira += 1
    kesme = f'<clipPath id="seigaiha"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>'
    return boyama(kesme + f'<g clip-path="url(#seigaiha)">' + g(o, kal=0.75) + '</g>' +
                  g(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none"/>', kal=1.4))


def tamamlayici():
    """Tamamlayıcı (karşıt) renkler: her satırda renkli bir daire, çift ok ve boş daire (karşıt renk boyanır);
    yanında iki renkle boyanacak resim: elma ve yaprak, denizde balık, çiçek."""
    o = ''
    cift = ((KIRMIZI, '#3BA55C'), (MAVI, TURUNCU), (SARI, MOR))
    for i, (a_, b_) in enumerate(cift):
        y = 78 + i * 72
        o += daire(34, y, 13, _renkli(a_)) + daire(86, y, 13)
        o += f'<path d="M51,{y} L69,{y} M51,{y} l5,-4 M51,{y} l5,4 M69,{y} l-5,-4 M69,{y} l-5,4" fill="none" stroke-width="1.4"/>'
        o += f'<rect x="108" y="{y - 30}" width="80" height="60" rx="4"/>'
    # elma + yaprak
    y = 78
    o += (f'<path d="M148,{y - 12} C132,{y - 22} 118,{y - 6} 124,{y + 10} C128,{y + 22} 140,{y + 24} 148,{y + 20} '
          f'C156,{y + 24} 168,{y + 22} 172,{y + 10} C178,{y - 6} 164,{y - 22} 148,{y - 12} Z"/>'
          f'<path d="M148,{y - 12} C148,{y - 18} 150,{y - 22} 152,{y - 25}" fill="none"/>'
          f'<path d="M151,{y - 21} C158,{y - 30} 170,{y - 26} 170,{y - 22} C162,{y - 18} 156,{y - 18} 151,{y - 21} Z"/>')
    # deniz + balık
    y = 150
    o += f'<path d="M110,{y - 6} C120,{y - 10} 130,{y - 2} 140,{y - 6} C150,{y - 10} 160,{y - 2} 170,{y - 6} C176,{y - 8} 182,{y - 6} 186,{y - 7}" fill="none"/>'
    o += (f'<path d="M132,{y + 8} C138,{y - 4} 158,{y - 4} 164,{y + 8} C158,{y + 20} 138,{y + 20} 132,{y + 8} Z"/>'
          f'<path d="M164,{y + 8} L176,{y - 1} L176,{y + 17} Z"/>' + daire(141, y + 5, 2))
    o += f'<path d="M120,{y + 20} C124,{y + 14} 120,{y + 10} 124,{y + 4}" fill="none"/>'
    # çiçek
    y = 222
    for k in range(6):
        o += yaprak(148, y - 2, 5, 22, k * 60 - 90, 7)
    o += daire(148, y - 2, 6)
    return boyama(g(o))


def noktacilik():
    """Noktacılık (Seurat'nın yöntemi) alıştırması: üstte örnek kutular (tek renk nokta, iki renk nokta, boş);
    altta yalnız noktalarla doldurulacak manzara: güneş, tepe, ağaç."""
    import random
    rnd = random.Random(7)
    o = ''
    for i in range(3):
        o += f'<rect x="{26 + i * 56}" y="50" width="46" height="46" rx="3"/>'
    nok = ''
    for _ in range(70):
        x, y = 30 + rnd.random() * 38, 54 + rnd.random() * 38
        nok += daire(x, y, 1.7, _renkli(KIRMIZI))
    for k in range(80):
        x, y = 86 + rnd.random() * 38, 54 + rnd.random() * 38
        nok += daire(x, y, 1.7, _renkli(KIRMIZI if k % 2 else SARI))
    ok = '<path d="M73,73 L80,73 M77,70 L80,73 L77,76 M129,73 L136,73 M133,70 L136,73 L133,76" fill="none" stroke-width="1"/>'
    # manzara
    m = '<rect x="22" y="110" width="166" height="160" rx="3"/>'
    m += daire(152, 142, 16)
    m += '<path d="M22,210 C60,176 100,184 130,204 C150,192 172,190 188,198 L188,270 L22,270 Z"/>'
    m += '<path d="M64,240 L64,206 L74,206 L74,240 Z"/><path d="M69,214 C44,214 40,180 58,172 C56,154 82,150 86,168 C104,170 100,212 69,214 Z"/>'
    m += '<path d="M90,140 C86,132 98,128 102,134 C106,128 118,130 116,138 C122,140 120,148 114,148 L94,148 C88,148 86,142 90,140 Z"/>'
    # fırça ucu yerine kalem ucu ile nokta örneği
    kalem = ('<g transform="translate(176 104) rotate(35)"><rect x="-2" y="0" width="4" height="18" rx="1" fill="#F5C518" '
             'stroke="#222" stroke-width="0.5"/><path d="M-2,0 L2,0 L0,-5 Z" fill="#F3D9B1" stroke="#222" stroke-width="0.5"/></g>')
    return boyama(g(o, kal=0.9) + nok.replace('/>', ' stroke="none"/>') + g(ok, kal=1) + g(m) + kalem)


def rousseau_kaplan():
    """Henri Rousseau, Şaşırdın! (Tropik Fırtınada Kaplan, 1891) esinli: yağmurlu ormanda büyük yapraklar
    arasından sinsice ilerleyen kaplan, gökte şimşek."""
    o = '<rect x="18" y="44" width="174" height="226" rx="2"/>'
    yagmur = ''.join(f'<path d="M{x},{y} L{x - 9},{y + 18}" fill="none"/>'
                     for x in range(36, 196, 14) for y in range(52, 140, 30))
    simsek = '<path d="M150,48 L138,74 L148,74 L134,104 L156,68 L146,68 L158,48 Z"/>'
    # arka yapraklar
    yap = ''
    for cx, cy, r0, r1, a, gen in ((40, 150, 0, 60, -70, 12), (60, 160, 0, 70, -40, 14), (175, 150, 0, 62, -115, 12),
                                   (160, 165, 0, 64, -140, 14), (105, 140, 0, 46, -95, 10), (30, 220, 0, 50, -20, 10)):
        yap += yaprak(cx, cy, r0, r1, a, gen)
        x1, y1 = kutup(cx, cy, r1 * 0.95, a)
        yap += f'<path d="M{f(cx)},{f(cy)} L{f(x1)},{f(y1)}" fill="none"/>'
    # kaplan (sağa bakan, çömelmiş)
    bacak = ('<path d="M70,220 C68,232 66,240 64,246 C70,250 80,250 82,246 L84,222 Z"/>'
             '<path d="M122,222 C120,234 118,242 116,248 C122,252 132,252 134,248 L136,220 Z"/>')
    t = ('<path d="M56,214 C60,196 82,186 108,188 C130,190 144,196 150,206 L152,222 C140,230 90,232 64,228 C56,226 54,220 56,214 Z"/>'
         '<path d="M60,222 C44,220 36,206 32,190 C30,184 36,182 38,188 C42,202 50,212 62,214" />'
         '<path d="M140,204 C142,190 156,182 170,186 C182,190 186,204 180,214 C176,222 164,226 154,222 C146,218 140,212 140,204 Z"/>'
         '<path d="M150,190 L148,180 L158,186 Z"/><path d="M170,186 L176,178 L178,190 Z"/>'
         '<path d="M168,214 C172,220 180,220 182,212" />'
         '<path d="M174,206 L180,208 L176,212 Z"/>')
    gozler = daire(162, 198, 3) + daire(174, 198, 3) + daire(163, 198, 1.2, ' fill="#222"') + daire(175, 198, 1.2, ' fill="#222"')
    cizgi = ''.join(f'<path d="M{x},{y0} C{x + 4},{y0 + 8} {x - 2},{y0 + 16} {x + 3},{y0 + 22}" fill="none" stroke-width="1.8"/>'
                    for x, y0 in ((76, 194), (90, 190), (104, 189), (118, 190), (132, 194)))
    cizgi += ''.join(f'<path d="M{x},{y} l6,-3" fill="none" stroke-width="1.6"/>' for x, y in ((150, 192), (152, 210), (172, 220)))
    # ön çimen ve yapraklar
    on = ''
    for x in range(22, 190, 12):
        on += f'<path d="M{x},270 C{x + 2},258 {x + 6},252 {x + 4},244 C{x + 8},252 {x + 10},262 {x + 10},270 Z"/>'
    on += yaprak(186, 268, 0, 54, -120, 11) + yaprak(22, 268, 0, 48, -60, 10)
    kes = '<clipPath id="kaplan"><rect x="18" y="44" width="174" height="226"/></clipPath>'
    return boyama(kes + g(o) + '<g clip-path="url(#kaplan)">' + g(yagmur, kal=0.5) + '</g>' + g(simsek + yap) + g(bacak + t + gozler) + g(cizgi, dolgu='none') + g(on))


def kandinsky_halkalar():
    """Kandinsky, Renk Çalışması: Kareler ve İç İçe Halkalar (1913) esinli: 3 sıra 4 kare, her karede merkezi
    biraz kaymış iç içe halkalar. Her kare ayrı renklerle boyanır."""
    import random
    rnd = random.Random(1913)
    o = ''
    s = 44
    x0, y0 = 17, 91
    for i in range(3):
        for j in range(4):
            x, y = x0 + j * s, y0 + i * s
            o += f'<rect x="{x}" y="{y}" width="{s}" height="{s}"/>'
            cx, cy = x + s / 2 + rnd.uniform(-2, 2), y + s / 2 + rnd.uniform(-2, 2)
            n = rnd.choice((3, 4, 4))
            r = 17
            for k in range(n):
                o += f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(r)}" ry="{f(r * rnd.uniform(0.9, 1.05))}"/>'
                cx += rnd.uniform(-1.5, 1.5)
                cy += rnd.uniform(-1.5, 1.5)
                r *= rnd.uniform(0.62, 0.72)
    o += f'<rect x="{x0}" y="{y0}" width="{4 * s}" height="{3 * s}" fill="none" stroke-width="1.8"/>'
    return boyama(g(o, kal=1.0))


def firildak():
    """Kâğıt fırıldak: kare kesilir, köşelerden merkeze doğru kesik çizgiler kesilir, noktalı uçlar ortaya katlanıp
    raptiyeyle çubuğa tutturulur. Dört üçgen bölge boyanır; altta bitmiş fırıldak resmi."""
    x0, y0, a = 35, 46, 140
    cx, cy = x0 + a / 2, y0 + a / 2
    o = f'<rect x="{x0}" y="{y0}" width="{a}" height="{a}"/>'
    o += f'<path d="M{x0},{y0} L{x0 + a},{y0 + a} M{x0 + a},{y0} L{x0},{y0 + a}" fill="none" stroke="#ccc" stroke-width="0.5"/>'
    sus = ''
    for k, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        mx, my = cx + dx * a * 0.3, cy + dy * a * 0.3
        if k % 2 == 0:
            sus += daire(mx, my, 9) + daire(mx, my, 4)
        else:
            sus += poly([kutup(mx, my, 10 if m % 2 == 0 else 4.2, -90 + m * 36) for m in range(10)])
        sus += daire(cx + dx * a * 0.43 - dy * 18, cy + dy * a * 0.43 + dx * 18, 2.5)
        sus += daire(cx + dx * a * 0.43 + dy * 18, cy + dy * a * 0.43 - dx * 18, 2.5)
    kes = ''.join(kesik(f'M{f(x)},{f(y)} L{f(x + (cx - x) * 0.72)},{f(y + (cy - y) * 0.72)}')
                  for x, y in ((x0, y0), (x0 + a, y0), (x0 + a, y0 + a), (x0, y0 + a)))
    kes += kesik(f'M{x0 - 3},{y0 - 3} L{x0 + a + 3},{y0 - 3} L{x0 + a + 3},{y0 + a + 3} L{x0 - 3},{y0 + a + 3} Z')
    # her kanadın katlanan ucu (saat yönünde: sağ üst köşenin sağı vb.)
    uc = ''.join(daire(x, y, 2.2, ' fill="#E5484D" stroke="none"') for x, y in
                 ((x0 + 4, y0 + 1.5 + 2), (x0 + a - 2, y0 + 4), (x0 + a - 4, y0 + a - 3.5), (x0 + 2, y0 + a - 4)))
    uc += daire(cx, cy, 2.4, ' fill="#E5484D" stroke="none"')
    # bitmiş fırıldak
    bx, by = 105, 230
    bit = f'<path d="M{bx},{by} L{bx},{by + 40}" fill="none" stroke-width="2.4"/>'
    for k in range(4):
        aci = k * 90 - 45
        p1 = kutup(bx, by, 22, aci)
        p2 = kutup(bx, by, 22, aci + 50)
        bit += poly([(bx, by), p1, p2])
        bit += f'<path d="M{f(p1[0])},{f(p1[1])} C{f((p1[0] + bx) / 2 + 6)},{f((p1[1] + by) / 2)} {f(bx)},{f(by)} {f(bx)},{f(by)}" fill="none" stroke-width="0.6"/>'
    bit += daire(bx, by, 2.4)
    hareket = (f'<path d="M{bx + 30},{by - 12} A32,32 0 0 1 {bx + 30},{by + 12}" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>'
               f'<path d="M{bx + 30},{by + 12} l-1,-5 M{bx + 30},{by + 12} l-5,-1" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>')
    return kes_kagit(g(o) + g(sus, kal=0.8) + kes + uc + g(bit, kal=0.9) + hareket)


def kagit_fener():
    """Kâğıt fener: dikdörtgen ortadan uzunlamasına katlanır, katlı kenardan dikey çizgiler kesilir, açılıp boru
    yapılır; tutamak şeridi üste yapıştırılır. Kenar şeritleri boyanır."""
    x0, y0, w, h = 20, 48, 170, 112
    o = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    o += f'<path d="M{x0},{y0 + 14} L{x0 + w},{y0 + 14} M{x0},{y0 + h - 14} L{x0 + w},{y0 + h - 14}" fill="none" stroke-width="0.8"/>'
    for k in range(17):
        o += daire(x0 + 5 + k * 10, y0 + 7, 2.6) + daire(x0 + 5 + k * 10, y0 + h - 7, 2.6)
    o += f'<rect x="{x0 + w}" y="{y0}" width="10" height="{h}" fill="#eee" stroke="#777" stroke-width="0.5" stroke-dasharray="1.4 1"/>'
    kes = katla(f'M{x0},{y0 + h / 2} L{x0 + w},{y0 + h / 2}')
    kes += ''.join(f'<path d="M{x0 + 10 + k * 10},{y0 + 18} L{x0 + 10 + k * 10},{y0 + h - 18}" fill="none" stroke="#222" '
                   f'stroke-width="0.9"/>' for k in range(16))
    kes += kesik(f'M{x0 - 3},{y0 - 3} L{x0 + w + 13},{y0 - 3} L{x0 + w + 13},{y0 + h + 3} L{x0 - 3},{y0 + h + 3} Z')
    # tutamak şeridi
    t = f'<rect x="{x0}" y="{y0 + h + 14}" width="{w}" height="12"/>'
    t += ''.join(daire(x0 + 8 + k * 11, y0 + h + 20, 2) for k in range(15))
    kes += kesik(f'M{x0 - 3},{y0 + h + 11} L{x0 + w + 3},{y0 + h + 11} L{x0 + w + 3},{y0 + h + 29} L{x0 - 3},{y0 + h + 29} Z')
    # bitmiş fener
    fx, fy = 105, 232
    f_ = f'<path d="M{fx - 22},{fy - 22} C{fx - 34},{fy - 6} {fx - 34},{fy + 10} {fx - 22},{fy + 26} L{fx + 22},{fy + 26} C{fx + 34},{fy + 10} {fx + 34},{fy - 6} {fx + 22},{fy - 22} Z"/>'
    f_ += f'<rect x="{fx - 22}" y="{fy - 27}" width="44" height="5"/><rect x="{fx - 22}" y="{fy + 26}" width="44" height="5"/>'
    for k in range(1, 6):
        xx = fx - 22 + k * 44 / 6
        bu = (xx - fx) * 0.5
        f_ += f'<path d="M{f(xx)},{fy - 22} C{f(xx + bu)},{fy - 6} {f(xx + bu)},{fy + 10} {f(xx)},{fy + 26}" fill="none" stroke-width="0.7"/>'
    f_ += f'<path d="M{fx - 20},{fy - 27} C{fx - 20},{fy - 48} {fx + 20},{fy - 48} {fx + 20},{fy - 27}" fill="none" stroke-width="2"/>'
    return kes_kagit(g(o, kal=0.9) + kes + g(t, kal=0.8) + g(f_, kal=0.9))


# ================= Parti 3 (21 Aralık 2026) =================

def kilim():
    """Kilim (Anadolu): düz dokuma halı. Ortada iç içe baklava (göz) madalyonlar, yanlarda koçboynuzu motifli
    kenar şeritleri, uçlarda basamaklı zikzak (su yolu) ve saçak. Motifler dokuma tekniği yüzünden köşelidir."""
    x0, y0, x1, y1 = 30, 52, 180, 262
    o = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/>'
    o += f'<rect x="{x0 + 18}" y="{y0 + 22}" width="{x1 - x0 - 36}" height="{y1 - y0 - 44}"/>'
    # üst ve alt su yolu (basamaklı zikzak)
    for yy in (y0 + 4, y1 - 18):
        pts = []
        for k in range(16):
            x = x0 + k * 9.375
            pts += [(x, yy + 14), (x, yy + 7), (x + 4.7, yy + 7), (x + 4.7, yy)] if k % 2 == 0 else [(x, yy), (x, yy + 7), (x + 4.7, yy + 7), (x + 4.7, yy + 14)]
        o += poly(pts, kapali=False, ek=' fill="none"')
    # yan şeritler: koçboynuzu
    for xx in (x0 + 9, x1 - 9):
        for k in range(7):
            cy = y0 + 36 + k * 25
            o += (f'<path d="M{xx - 6},{cy + 8} L{xx - 6},{cy} L{xx - 2},{cy - 4} L{xx - 2},{cy + 2} L{xx},{cy + 4} '
                  f'L{xx + 2},{cy + 2} L{xx + 2},{cy - 4} L{xx + 6},{cy} L{xx + 6},{cy + 8} Z"/>')
    # orta: üç iç içe baklava (göz) madalyon
    cx = (x0 + x1) / 2
    for k, cy in enumerate((105, 157, 209)):
        for w, h in ((40, 24), (28, 17), (16, 10)):
            o += poly([(cx, cy - h), (cx + w, cy), (cx, cy + h), (cx - w, cy)])
        o += poly([(cx, cy - 4), (cx + 6, cy), (cx, cy + 4), (cx - 6, cy)])
        # yan kancalar
        for sx in (-1, 1):
            o += poly([(cx + sx * 40, cy), (cx + sx * 48, cy - 6), (cx + sx * 48, cy + 6)])
    # aralarda küçük baklavalar
    for cy in (131, 183):
        for xx in (cx - 30, cx, cx + 30):
            o += poly([(xx, cy - 5), (xx + 5, cy), (xx, cy + 5), (xx - 5, cy)])
    sacak = ''.join(f'<path d="M{x0 + 3 + k * 4},{y1} L{x0 + 3 + k * 4},{y1 + 8} M{x0 + 3 + k * 4},{y0} L{x0 + 3 + k * 4},{y0 - 8}" fill="none"/>'
                    for k in range(37))
    return boyama(g(o, kal=0.85) + g(sacak, kal=0.6))


def mola():
    """Mola (Panama, Guna halkı): kat kat kumaşın kesilip içe kıvrılarak dikilmesiyle yapılan panel. Ortada kuş;
    her parça iç içe çizgilerle (alttaki katların görünmesi) çevrili, boşluklarda kısa yarık dolgular."""
    o = '<rect x="24" y="52" width="162" height="210" rx="6"/>'
    o += '<rect x="31" y="59" width="148" height="196" rx="5"/><rect x="38" y="66" width="134" height="182" rx="4"/>'
    def katli(sekil, n=3, ad=0.0):
        return ''.join(f'<g transform="translate(105 160) scale({f(1 - k * 0.14)}) translate(-105 -160)">{sekil}</g>' for k in range(n))
    govde = '<path d="M64,170 C64,128 112,112 140,134 C156,146 154,176 136,190 C116,206 72,204 64,170 Z"/>'
    o += katli(govde)
    o += daire(146, 112, 18) + daire(146, 112, 12) + daire(147, 109, 3.2, ' fill="#222"')
    o += poly([(162, 112), (182, 118), (162, 122)])
    o += poly([(66, 168), (40, 150), (44, 176), (40, 200)]) + poly([(60, 170), (48, 160), (50, 178), (48, 192)])
    o += yol('M98,200 L94,222 M112,200 L116,222 M88,222 L100,222 M108,222 L122,222', ' fill="none"')
    o += yol('M90,150 C104,140 124,142 132,156 C116,160 100,160 90,150 Z')
    # yarık dolgular
    dolgu = ''
    for x, y in [(52, 80), (76, 84), (100, 78), (124, 84), (60, 228), (140, 228), (160, 150), (160, 200), (52, 110), (160, 76)]:
        dolgu += f'<rect x="{x}" y="{y}" width="12" height="4" rx="2"/>'
    return boyama(g(o, kal=0.9) + g(dolgu, kal=0.7))


def gokkusagi_sirasi():
    """Gökkuşağı sırası: üstte yedi renkli nokta (kırmızı, turuncu, sarı, yeşil, mavi, çivit, mor) ve boş yedi bantlı
    gökkuşağı; altta aynı sırayla boyanacak yedi şerit."""
    renkler = [KIRMIZI, TURUNCU, SARI, YESIL, MAVI, '#4B3FA8', MOR]
    o = ''
    cx, cy = 105, 176
    for k in range(7):
        R1, R2 = 92 - k * 10, 82 - k * 10
        o += (f'<path d="M{cx - R1},{cy} A{R1},{R1} 0 0 1 {cx + R1},{cy} L{cx + R2},{cy} A{R2},{R2} 0 0 0 {cx - R2},{cy} Z"/>')
    bulut = ''
    for bx in (28, 182):
        bulut += (f'<path d="M{bx - 20},{cy + 8} C{bx - 26},{cy - 4} {bx - 12},{cy - 12} {bx - 4},{cy - 6} C{bx},{cy - 16} {bx + 16},{cy - 14} '
                  f'{bx + 16},{cy - 2} C{bx + 26},{cy - 2} {bx + 24},{cy + 12} {bx + 14},{cy + 12} L{bx - 16},{cy + 12} C{bx - 24},{cy + 12} {bx - 24},{cy + 8} {bx - 20},{cy + 8} Z"/>')
    nok = ''.join(daire(42 + k * 21, 58, 5, _renkli(r_)) for k, r_ in enumerate(renkler))
    ok = ''.join(f'<path d="M{50 + k * 21},58 L{55 + k * 21},58 M{53 + k * 21},56 L{55 + k * 21},58 L{53 + k * 21},60" fill="none"/>' for k in range(6))
    serit = ''.join(f'<rect x="{30 + k * 22}" y="210" width="20" height="56" rx="3"/>' + daire(40 + k * 22, 204, 2.6, _renkli(r_))
                    for k, r_ in enumerate(renkler))
    return boyama(g(o) + g(bulut) + g(nok + ok, kal=0.6) + g(serit, kal=0.9))


def komsu_renkler():
    """Komşu (benzeşen) renkler: renk çemberinde yan yana duran üç renk. Her satırda üç renkli örnek nokta ve
    yalnız o üç renkle boyanacak bir resim: güneş, deniz dalgası, çiçek."""
    takim = [(SARI, '#F7A823', TURUNCU), (MAVI, '#2FA7A0', YESIL), (KIRMIZI, '#C2448F', MOR)]
    o = ''
    for i, uc in enumerate(takim):
        y = 82 + i * 74
        for k, r_ in enumerate(uc):
            o += daire(30, y - 22 + k * 22, 8, _renkli(r_))
        o += f'<rect x="52" y="{y - 32}" width="136" height="64" rx="4"/>'
    # güneş
    y = 82
    o += daire(120, y, 16) + daire(120, y, 9)
    for k in range(12):
        o += yaprak(120, y, 19, 29, k * 30, 3.5)
    # dalgalar
    y = 156
    for k in range(3):
        yy = y - 16 + k * 14
        o += (f'<path d="M60,{yy + 6} C74,{yy - 6} 88,{yy - 6} 100,{yy + 4} C112,{yy - 6} 126,{yy - 6} 138,{yy + 4} '
              f'C150,{yy - 6} 166,{yy - 6} 180,{yy + 6} L180,{yy + 14} L60,{yy + 14} Z"/>')
    # çiçek
    y = 230
    for k in range(8):
        o += yaprak(120, y, 6, 26, k * 45, 7)
    for k in range(8):
        o += yaprak(120, y, 5, 15, k * 45 + 22.5, 5)
    o += daire(120, y, 6)
    return boyama(g(o))


def klee_kale():
    """Kale ve Güneş (Paul Klee, 1928) esinli yeniden çizim: kare, dikdörtgen ve üçgenlerden kurulmuş kuleler,
    kemerli kapı ve tepede yuvarlak güneş."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    sat = [(0, 230, 40), (0, 190, 40), (0, 150, 40)]
    bloklar = []
    for j, (yy, h) in enumerate([(226, 40), (186, 40), (146, 40), (106, 40)]):
        bas, son = [(24, 186), (34, 176), (52, 158), (74, 136)][j]
        x = bas
        k = 0
        while x < son - 1:
            w = [22, 18, 26, 14, 20][(j + k) % 5]
            w = min(w, son - x)
            bloklar.append(f'<rect x="{x}" y="{yy}" width="{w}" height="{h}"/>')
            if (j + k) % 3 == 0 and h > 20:
                bloklar.append(f'<rect x="{x + w / 2 - 3}" y="{yy + 10}" width="6" height="10"/>')
            x += w
            k += 1
    o += ''.join(bloklar)
    # kulelerin üçgen çatıları
    for xx, ww, yy in ((74, 20, 106), (100, 18, 106), (122, 14, 106), (34, 18, 146), (158, 18, 146)):
        o += poly([(xx, yy), (xx + ww / 2, yy - 24), (xx + ww, yy)])
    # kemerli kapı
    o += '<path d="M94,266 L94,246 C94,234 116,234 116,246 L116,266 Z"/>'
    # güneş
    o += daire(62, 80, 14)
    return boyama(g(o, kal=0.85))


def mondrian():
    """Kırmızı, Mavi ve Sarılı Kompozisyon (Piet Mondrian, 1930) esinli: kalın siyah çizgilerle bölünmüş dikdörtgenler;
    büyük kare sağ üstte, küçük kare sol altta, küçük dikdörtgen sağ altta."""
    x0, y0, w, h = 30, 62, 150, 200
    o = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff"/>'
    cizgiler = [(x0 + 42, y0, x0 + 42, y0 + h), (x0, y0 + 60, x0 + 42, y0 + 60), (x0, y0 + 150, x0 + w, y0 + 150),
                (x0 + 132, y0 + 150, x0 + 132, y0 + h), (x0 + 132, y0 + 176, x0 + w, y0 + 176)]
    cz = ''.join(f'<path d="M{a},{b} L{c},{d}" fill="none"/>' for a, b, c, d in cizgiler)
    ipucu = (daire(x0 + 96, y0 + 80, 3.4, _renkli(KIRMIZI)) + daire(x0 + 20, y0 + 176, 3.4, _renkli(MAVI)) +
             daire(x0 + 141, y0 + 188, 3, _renkli(SARI)))
    return boyama(g(o, kal=4) + g(cz, kal=4.5) + g(ipucu, kal=0.5))


def kagit_bebek_zinciri():
    """Kâğıt bebek zinciri: uzun şerit akordeon gibi dört kez katlanır; katın üstüne yarım çocuk şekli kesilir,
    eller ve ayaklar katlı kenara değmelidir. Altta açılmış zincir."""
    x0, y0, pw, ph = 20, 52, 42.5, 100
    o = f'<rect x="{x0}" y="{y0}" width="{pw * 4}" height="{ph}"/>'
    kes = ''.join(katla(f'M{x0 + pw * k},{y0} L{x0 + pw * k},{y0 + ph}') for k in (1, 2, 3))
    # ilk panelde yarım çocuk (kat çizgisi sağda: x0+pw)
    X = x0 + pw
    d = (f'M{X},{y0 + 12} C{X - 14},{y0 + 12} {X - 16},{y0 + 34} {X - 4},{y0 + 36} L{X - 6},{y0 + 40} L{X - 18},{y0 + 42} '
         f'L{X - 26},{y0 + 50} L{X - 30},{y0 + 52} L{X - 30},{y0 + 58} L{X - 20},{y0 + 54} L{X - 16},{y0 + 52} L{X - 16},{y0 + 72} '
         f'L{X - 20},{y0 + 92} L{X - 8},{y0 + 92} L{X - 4},{y0 + 74} L{X},{y0 + 74}')
    kes += f'<path d="{d}" fill="none" stroke="#222" stroke-width="1.1" stroke-dasharray="2 1.2"/>'
    kes += f'<path d="M{x0},{y0 + 50} L{x0 + 12},{y0 + 50} L{x0 + 12},{y0 + 58} L{x0},{y0 + 58}" fill="none" stroke="#222" stroke-width="1.1" stroke-dasharray="2 1.2"/>'
    # katlama sırası okları
    ok = ''.join(f'<path d="M{x0 + pw * k - 6},{y0 - 6} C{x0 + pw * k},{y0 - 12} {x0 + pw * k + 6},{y0 - 12} {x0 + pw * k + 10},{y0 - 6}" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>' for k in (1, 2, 3))
    # açılmış zincir
    zincir = ''
    for k in range(4):
        cx = 38 + k * 44
        cy = 220
        zincir += daire(cx, cy - 34, 10)
        zincir += f'<path d="M{cx - 12},{cy - 22} L{cx + 12},{cy - 22} L{cx + 16},{cy + 14} L{cx - 16},{cy + 14} Z"/>'
        zincir += f'<rect x="{cx - 10}" y="{cy + 14}" width="7" height="26"/><rect x="{cx + 3}" y="{cy + 14}" width="7" height="26"/>'
        zincir += daire(cx - 4, cy - 36, 1.4, ' fill="#222"') + daire(cx + 4, cy - 36, 1.4, ' fill="#222"')
        if k < 3:
            zincir += f'<rect x="{cx + 12}" y="{cy - 18}" width="20" height="7" rx="3"/>'
    return kes_kagit(g(o, kal=0.9) + kes + ok + g(zincir, kal=0.9))


def kagit_yilan():
    """Spiral kâğıt yılan: daire spiral çizgi boyunca kesilir; ortadaki baş, uçtaki kuyruk. Pul desenleri boyanır.
    Asılınca yaylanarak açılır."""
    cx, cy = 105, 140
    o = daire(cx, cy, 82)
    # spiral kesik çizgi
    pts = []
    for i in range(0, 1081, 6):
        a = math.radians(i)
        r_ = 14 + 68 * i / 1080
        pts.append((cx + r_ * math.cos(a), cy + r_ * math.sin(a)))
    sp = 'M' + ' L'.join(f'{f(x)},{f(y)}' for x, y in pts)
    kes = f'<path d="{sp}" fill="none" stroke="#222" stroke-width="1" stroke-dasharray="2.2 1.4"/>'
    kes += f'<circle cx="{cx}" cy="{cy}" r="85" fill="none" stroke="#777" stroke-width="0.55" stroke-dasharray="1.8 1.3"/>'
    # baş (ortada)
    bas = f'<path d="M{cx - 12},{cy} C{cx - 12},{cy - 12} {cx + 12},{cy - 12} {cx + 12},{cy} C{cx + 12},{cy + 10} {cx - 12},{cy + 10} {cx - 12},{cy} Z"/>'
    bas += daire(cx - 5, cy - 3, 1.8, ' fill="#222"') + daire(cx + 5, cy - 3, 1.8, ' fill="#222"')
    bas += f'<path d="M{cx},{cy + 6} L{cx},{cy + 12} M{cx},{cy + 12} l-3,3 M{cx},{cy + 12} l3,3" fill="none" stroke="#E5484D"/>'
    # pullar: spiral bantlarda küçük daireler
    pul = ''
    for i in range(200, 1081, 40):
        a = math.radians(i + 180)
        r_ = 14 + 68 * (i + 180) / 1080 - 11.3
        if r_ > 18:
            pul += daire(cx + r_ * math.cos(a), cy + r_ * math.sin(a), 3.2)
    # asılı yılan önizleme
    asili = '<path d="M105,236 L105,244" fill="none"/>'
    for k in range(6):
        y = 246 + k * 5
        w = 6 + k * 3.6
        asili += f'<ellipse cx="105" cy="{y}" rx="{f(w)}" ry="2.2" fill="none"/>'
    return kes_kagit(g(o, kal=0.9) + kes + g(bas + pul, kal=0.8) + g(asili, kal=0.8))



def talavera():
    """Talavera (Meksika, Puebla): sırlı seramik karolar. Her karede sekiz yapraklı çiçek; köşelerdeki çeyrek daireler
    komşu karolarla birleşip yeni çiçekler oluşturur. Geleneksel renkler kobalt mavisi, sarı, yeşil, turuncu."""
    a = 72
    x0, y0 = 33, 52
    o = ''
    for i in range(2):
        for j in range(3):
            x, y = x0 + i * a, y0 + j * a
            cx, cy = x + a / 2, y + a / 2
            o += f'<rect x="{x}" y="{y}" width="{a}" height="{a}"/>'
            o += daire(cx, cy, 25)
            for k in range(8):
                o += yaprak(cx, cy, 5, 23, k * 45, 6)
            o += daire(cx, cy, 5)
            for k in range(4):
                o += yaprak(cx, cy, 27, 36, k * 90 + 45, 4.5)
    # köşe çeyrek daireler (karo birleşimlerinde tam daire olur)
    kose = ''
    for i in range(3):
        for j in range(4):
            x, y = x0 + i * a, y0 + j * a
            kose += daire(x, y, 9) + daire(x, y, 4)
    return boyama(g(o) + f'<clipPath id="tal"><rect x="{x0}" y="{y0}" width="{2 * a}" height="{3 * a}"/></clipPath>'
                  f'<g clip-path="url(#tal)">' + g(kose) + '</g>' + g(f'<rect x="{x0}" y="{y0}" width="{2 * a}" height="{3 * a}" fill="none"/>', kal=1.6))


def batik():
    """Batik kawung (Endonezya, Cava): dört oval yaprağın bir noktada buluştuğu çok eski bir motif. Batikte desen
    kumaşa sıcak balmumuyla çizilir; mumlu yerler boyayı almaz ve açık renkte kalır."""
    x0, y0, w, h = 25, 52, 160, 216
    s = 32
    o = ''
    nok = ''
    for j in range(8):
        for i in range(6):
            cx, cy = x0 + i * s, y0 + j * s
            for k in range(4):
                aci = 45 + k * 90
                o += yaprak(cx, cy, 2.5, s * 0.68, aci, 7.5)
                mx, my = kutup(cx, cy, s * 0.36, aci)
                nok += daire(mx, my, 1.8)
            o += daire(cx, cy, 3)
            # yapraklar arası boşlukta küçük dört yapraklı çiçek
            ox, oy = cx + s / 2, cy
            o += ''.join(yaprak(ox, oy, 1, 5, m * 90, 1.8) for m in range(4))
    return boyama(f'<clipPath id="kaw"><rect x="{x0}" y="{y0}" width="{w}" height="{h}"/></clipPath>'
                  f'<g clip-path="url(#kaw)">' + g(o, kal=0.85) + g(nok, kal=0.4, dolgu=K) + '</g>' +
                  g(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="none"/>', kal=1.6))


def _yuz(cx, cy, tur):
    o = daire(cx, cy, 20)
    g_ = ''
    if tur == 'mutlu':
        g_ += daire(cx - 7, cy - 5, 2.2, ' fill="#222"') + daire(cx + 7, cy - 5, 2.2, ' fill="#222"')
        g_ += f'<path d="M{cx - 9},{cy + 5} Q{cx},{cy + 15} {cx + 9},{cy + 5}" fill="none"/>'
    elif tur == 'sakin':
        g_ += f'<path d="M{cx - 10},{cy - 4} Q{cx - 7},{cy - 1} {cx - 4},{cy - 4} M{cx + 4},{cy - 4} Q{cx + 7},{cy - 1} {cx + 10},{cy - 4}" fill="none"/>'
        g_ += f'<path d="M{cx - 6},{cy + 7} Q{cx},{cy + 10} {cx + 6},{cy + 7}" fill="none"/>'
    elif tur == 'kizgin':
        g_ += f'<path d="M{cx - 11},{cy - 10} L{cx - 3},{cy - 6} M{cx + 11},{cy - 10} L{cx + 3},{cy - 6}" fill="none"/>'
        g_ += daire(cx - 7, cy - 3, 2.2, ' fill="#222"') + daire(cx + 7, cy - 3, 2.2, ' fill="#222"')
        g_ += f'<path d="M{cx - 8},{cy + 11} Q{cx},{cy + 4} {cx + 8},{cy + 11}" fill="none"/>'
    else:  # uykulu
        g_ += f'<path d="M{cx - 10},{cy - 3} L{cx - 4},{cy - 3} M{cx + 4},{cy - 3} L{cx + 10},{cy - 3}" fill="none"/>'
        g_ += f'<ellipse cx="{cx}" cy="{cy + 8}" rx="3" ry="4"/>'
    return o, g_


def duygu_renkleri():
    """Renkler ve duygular: dört kutuda dört yüz (mutlu, sakin, kızgın, uykulu). Arka plan desenleri (güneş ışınları,
    dalgalar, zikzak, yıldızlar) çocuğun o duyguya uygun bulduğu renklerle boyanır."""
    o = ''
    yuz = ''
    kutular = [(26, 52, 'mutlu'), (110, 52, 'sakin'), (26, 162, 'kizgin'), (110, 162, 'uykulu')]
    for x, y, tur in kutular:
        o += f'<rect x="{x}" y="{y}" width="76" height="102" rx="5"/>'
        cx, cy = x + 38, y + 51
        if tur == 'mutlu':
            for k in range(12):
                p1, p2 = kutup(cx, cy, 24, k * 30 - 8), kutup(cx, cy, 24, k * 30 + 8)
                p3 = kutup(cx, cy, 46, k * 30)
                o += poly([p1, p3, p2])
        elif tur == 'sakin':
            for k in range(6):
                yy = y + 10 + k * 17
                o += (f'<path d="M{x + 4},{yy} C{x + 16},{yy - 6} {x + 26},{yy + 6} {x + 38},{yy} C{x + 50},{yy - 6} {x + 60},{yy + 6} {x + 72},{yy}" fill="none"/>')
        elif tur == 'kizgin':
            for k in range(5):
                yy = y + 12 + k * 20
                pts = [(x + 4 + m * 8.5, yy + (6 if m % 2 else -6)) for m in range(9)]
                o += poly(pts, kapali=False, ek=' fill="none"')
        else:
            for sx, sy, r_ in ((x + 14, y + 16, 6), (x + 60, y + 14, 5), (x + 64, y + 86, 6), (x + 12, y + 88, 5), (x + 40, y + 12, 3.5)):
                o += poly([kutup(sx, sy, r_ if m % 2 == 0 else r_ * 0.45, -90 + m * 36) for m in range(10)])
            o += f'<path d="M{x + 56},{y + 30} A12,12 0 1 0 {x + 66},{y + 48} A9,9 0 1 1 {x + 56},{y + 30} Z"/>'
        a, b = _yuz(cx, cy, tur)
        yuz += a + b
    return boyama(g(o, kal=0.9) + g(yuz))


def notr_renkler():
    """Doğal (nötr) renkler: kahverengi, gri, bej ve koyu toprak tonları. Üstte örnek noktalar; altta yalnız bu
    renklerle boyanacak taş duvar, kaya, ağaç gövdesi ve tahta çit olan bir kır manzarası."""
    tonlar = ['#8B5A2B', '#A0A0A0', '#E3D3B0', '#5B4636', '#C9A27A']
    nok = ''.join(daire(53 + k * 26, 58, 7, _renkli(t)) for k, t in enumerate(tonlar))
    o = '<rect x="24" y="74" width="162" height="194" rx="4"/>'
    o += '<path d="M24,150 L60,104 L86,132 L118,92 L152,128 L186,112 L186,150 Z"/>'
    o += '<path d="M24,176 C60,164 110,170 186,160 L186,268 L24,268 Z"/>'
    # taş duvar
    duvar = ''
    for r in range(4):
        y = 190 + r * 10
        off = 0 if r % 2 == 0 else 9
        x = 28 - off
        while x < 112:
            w = 18
            xa, xb = max(x, 28), min(x + w, 112)
            if xb - xa > 4:
                duvar += f'<rect x="{xa}" y="{y}" width="{xb - xa}" height="10" rx="2"/>'
            x += w
    # ağaç gövdesi ve dallar
    agac = '<path d="M146,236 L150,176 C142,168 136,160 132,150 M150,176 C156,166 164,158 172,152 M149,190 L141,184 L152,182 L156,236 Z"/>'
    agac = ('<path d="M164,240 C168,214 168,196 166,178 C158,170 150,166 142,158 L146,154 C154,160 160,164 166,168 '
            'C166,158 162,148 158,140 L163,138 C168,148 172,158 172,168 C178,160 184,156 186,152 L186,162 '
            'C180,166 176,172 174,180 C174,200 176,218 180,240 Z"/>')
    agac += '<path d="M168,206 C171,202 174,204 174,208" fill="none"/>'
    # kayalar
    kaya = ('<path d="M120,256 C118,244 130,236 140,240 C150,236 158,246 154,256 Z"/>'
            '<path d="M36,262 C34,254 42,248 50,252 C58,250 62,258 58,262 Z"/>')
    # tahta çit
    cit = ''
    for k in range(3):
        x = 116 + k * 14
        cit += f'<path d="M{x},{224} L{x},{196} L{x + 4},{191} L{x + 8},{196} L{x + 8},{224} Z"/>'
    cit += '<rect x="112" y="202" width="44" height="5"/><rect x="112" y="214" width="44" height="5"/>'
    return boyama(g(nok, kal=0.6) + g(o + duvar) + g(cit + agac + kaya))


def marc_mavi_at():
    """Mavi At I (Franz Marc, 1911) esinli yeniden çizim: başını eğmiş mavi bir at, arkasında yuvarlak tepeler.
    Marc hayvanları duygularına göre renklendirdi; mavi onun için huzuru anlatırdı."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    o += '<path d="M24,150 C60,110 96,130 120,112 C146,94 170,104 186,120 L186,190 L24,190 Z"/>'
    o += '<path d="M24,200 C70,176 130,186 186,170 L186,270 L24,270 Z"/>'
    # gövde, eğik boyun ve aşağı bakan baş (sağa)
    at = ('<path d="M62,160 C60,140 80,128 104,130 C118,131 128,128 136,124 C150,118 160,124 166,138 '
          'C172,152 176,166 178,180 C180,190 172,196 166,190 C160,182 156,170 148,162 '
          'C144,170 136,178 124,182 C108,188 84,188 70,182 C64,178 62,170 62,160 Z"/>')
    # bacaklar
    for x in (72, 88, 118, 132):
        at += f'<path d="M{x - 5},178 L{x - 5},236 L{x - 7},248 L{x + 6},248 L{x + 5},236 L{x + 5},180 Z"/>'
    # yele, kulak, kuyruk
    at += '<path d="M134,124 C140,112 152,112 158,122 C150,120 146,124 148,130 C142,126 138,126 134,124 Z"/>'
    at += '<path d="M160,124 L162,110 L168,124 Z"/>'
    at += '<path d="M64,152 C50,160 46,184 50,206 C56,194 60,186 66,180 C62,192 64,202 68,210 C72,192 70,176 68,166 Z"/>'
    at += daire(166, 160, 2, ' fill="#222"')
    at += '<path d="M172,186 C174,188 176,188 177,186" fill="none"/>'
    ipucu = daire(36, 60, 4.5, _renkli(MAVI))
    return boyama(g(o, kal=0.9) + g(at) + g(ipucu, kal=0.5))


def hiroshige_yagmur():
    """Ōhashi Köprüsünde Ani Sağanak (Utagawa Hiroshige, 1857) esinli yeniden çizim: çapraz uzanan ahşap köprü,
    şemsiyeli ve hasır şapkalı yolcular, ince yağmur çizgileri, uzakta karşı kıyı. Van Gogh bu baskıyı kopyalamıştı."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    o += '<path d="M24,128 C60,122 100,124 140,118 C160,116 176,118 186,116 L186,136 C150,138 80,142 24,144 Z"/>'
    # köprü güvertesi (çapraz)
    o += '<path d="M24,196 L186,168 L186,180 L24,210 Z"/>'
    o += '<path d="M24,184 L186,156 L186,160 L24,188 Z"/>'
    # korkuluk dikmeleri ve ayaklar
    for k in range(9):
        x = 30 + k * 19
        yt = 187 - k * 3.4
        o += f'<path d="M{x},{yt} L{x},{yt + 12}" fill="none"/>'
        o += f'<rect x="{x - 2}" y="{yt + 22}" width="4" height="{f(268 - yt - 22)}"/>'
    # yolcular
    kisi = ''
    for x, ust in ((70, 'sem'), (88, 'sap'), (120, 'sem'), (142, 'sap')):
        yb = 200 - (x - 24) * 0.17
        kisi += f'<path d="M{x - 5},{f(yb)} L{x - 3},{f(yb - 16)} L{x + 3},{f(yb - 16)} L{x + 5},{f(yb)} Z"/>'
        if ust == 'sem':
            kisi += f'<path d="M{x - 11},{f(yb - 18)} Q{x},{f(yb - 32)} {x + 11},{f(yb - 18)} Z"/>'
            kisi += f'<path d="M{x},{f(yb - 18)} L{x},{f(yb - 10)}" fill="none"/>'
        else:
            kisi += f'<path d="M{x - 9},{f(yb - 17)} L{x},{f(yb - 25)} L{x + 9},{f(yb - 17)} Z"/>'
    # su dalgaları
    su = ''.join(f'<path d="M{x},{y} q4,-3 8,0 q4,3 8,0" fill="none"/>' for x, y in
                 ((34, 236), (70, 250), (110, 230), (146, 246), (60, 222), (160, 214), (40, 260), (126, 262)))
    # yağmur
    yag = ''.join(f'<path d="M{x},{52} L{x - 18},{124}" fill="none"/>' for x in range(40, 200, 9))
    return boyama(g(o, kal=0.9) + g(kisi) + g(su, kal=0.6) + g(yag, kal=0.35, renk='#555'))


def kagit_kar_tanesi():
    """Kâğıt kar tanesi: kare kâğıt üç kez katlanır (üçgen, küçük üçgen, üçe katlanmış dilim); dilimin kenarlarından
    kesik çizgilerdeki küçük şekiller kesilir ve açılınca altı kollu kar tanesi çıkar."""
    # katlama adımları (üstte küçük)
    adim = ''
    adim += '<rect x="26" y="52" width="26" height="26"/>'
    adim += poly([(66, 78), (92, 78), (66, 52)]) + katla('M66,78 L92,52')
    adim += poly([(106, 78), (132, 78), (119, 60)])
    adim += poly([(146, 78), (156, 78), (151, 54)]) + poly([(156, 78), (166, 76), (151, 54)], ek=' fill="#eee"')
    oklar = ''.join(f'<path d="M{x},65 L{x + 8},65 M{x + 5},62 L{x + 8},65 L{x + 5},68" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>'
                    for x in (55, 95, 135))
    # büyük dilim (30° kama), tepe altta
    tx, ty = 70, 262
    L = 160
    p1 = kutup(tx, ty, L, -90 - 15)
    p2 = kutup(tx, ty, L, -90 + 15)
    dilim = poly([(tx, ty), p1, p2])
    kes = ''
    # sol kenar kesikleri (üçgen çentikler)
    for t, d in ((0.3, 8), (0.5, 10), (0.7, 9)):
        ax, ay = tx + (p1[0] - tx) * t, ty + (p1[1] - ty) * t
        bx, by = tx + (p1[0] - tx) * (t + 0.08), ty + (p1[1] - ty) * (t + 0.08)
        kes += kesik(f'M{f(ax)},{f(ay)} L{f((ax + bx) / 2 + d)},{f((ay + by) / 2)} L{f(bx)},{f(by)}', ' stroke="#222" stroke-width="1"')
    for t, d in ((0.4, 8), (0.62, 10)):
        ax, ay = tx + (p2[0] - tx) * t, ty + (p2[1] - ty) * t
        bx, by = tx + (p2[0] - tx) * (t + 0.08), ty + (p2[1] - ty) * (t + 0.08)
        kes += kesik(f'M{f(ax)},{f(ay)} Q{f((ax + bx) / 2 - d)},{f((ay + by) / 2)} {f(bx)},{f(by)}', ' stroke="#222" stroke-width="1"')
    # üst kenar: kavisli kesim
    kes += kesik(f'M{f(p1[0])},{f(p1[1] + 12)} Q{f(tx)},{f(p1[1] - 6)} {f(p2[0])},{f(p2[1] + 12)}', ' stroke="#222" stroke-width="1"')
    kes += kesik(f'M{f(tx - 3)},{ty - 30} L{tx},{ty - 38} L{f(tx + 3)},{ty - 30}', ' stroke="#222" stroke-width="1"')
    # açılmış kar tanesi
    kx, ky, R = 150, 210, 34
    kar = ''
    for k in range(6):
        aci = k * 60 - 90
        x2, y2 = kutup(kx, ky, R, aci)
        kar += f'<path d="M{kx},{ky} L{f(x2)},{f(y2)}" fill="none" stroke-width="3"/>'
        for r_, l in ((14, 8), (24, 7)):
            mx, my = kutup(kx, ky, r_, aci)
            for s in (-1, 1):
                ex, ey = kutup(mx, my, l, aci + s * 45)
                kar += f'<path d="M{f(mx)},{f(my)} L{f(ex)},{f(ey)}" fill="none" stroke-width="2"/>'
    kar += daire(kx, ky, 5)
    return kes_kagit(g(adim, kal=0.8) + oklar + g(dilim, kal=1) + kes + g(kar, kal=1, renk='#3D7FE0'))


def kagit_kelebek():
    """Katla-kes kelebek: kâğıt ortadan ikiye katlanır, katlı kenara yapışık yarım kelebek kesilir; açılınca iki kanat
    aynı olur (simetri). Kanatlardaki halkalar boyanır, altta açılmış kelebek."""
    fx = 105
    o = '<rect x="40" y="50" width="130" height="118"/>'
    kat = katla(f'M{fx},46 L{fx},172')
    # yarım kelebek (sol tarafta, katlı kenara bitişik)
    yarim = (f'M{fx},70 C{fx - 6},62 {fx - 6},58 {fx - 10},54 M{fx},70 C{fx - 30},52 {fx - 60},56 {fx - 56},86 '
             f'C{fx - 54},100 {fx - 30},108 {fx - 6},106 C{fx - 40},112 {fx - 52},134 {fx - 40},152 '
             f'C{fx - 30},164 {fx - 10},150 {fx},136')
    kes = f'<path d="{yarim}" fill="none" stroke="#222" stroke-width="1.1" stroke-dasharray="2 1.2"/>'
    sus = daire(fx - 34, 82, 9) + daire(fx - 34, 82, 4) + daire(fx - 26, 132, 7) + daire(fx - 16, 92, 3.5)
    # açılmış kelebek
    bx, by = 105, 226
    acik = ''
    for s in (-1, 1):
        acik += (f'<path d="M{bx},{by - 20} C{bx + s * 30},{by - 38} {bx + s * 60},{by - 34} {bx + s * 56},{by - 4} '
                 f'C{bx + s * 54},{by + 10} {bx + s * 30},{by + 18} {bx + s * 6},{by + 16} C{bx + s * 40},{by + 22} '
                 f'{bx + s * 52},{by + 44} {bx + s * 40},{by + 58} C{bx + s * 30},{by + 68} {bx + s * 10},{by + 56} {bx},{by + 46} Z"/>')
        acik += daire(bx + s * 34, by - 8, 9) + daire(bx + s * 34, by - 8, 4) + daire(bx + s * 26, by + 42, 7)
        acik += f'<path d="M{bx},{by - 24} C{bx + s * 4},{by - 34} {bx + s * 8},{by - 38} {bx + s * 12},{by - 40}" fill="none"/>'
    acik += f'<ellipse cx="{bx}" cy="{by + 14}" rx="4.5" ry="34"/>'
    return kes_kagit(g(o, kal=0.9) + kat + kes + g(sus, kal=0.8) + g(acik))



def rosemaling():
    """Rosemaling (Norveç): kırsal Norveç'te 18. yüzyıl ortasından beri tahta kâse, sandık ve duvarlara yapılan süs
    boyaması. Ortada iri bir gül, çevresinde C ve S biçimli kıvrık yapraklar, kenarda tırtıklı bordür."""
    cx, cy = 105, 162
    o = daire(cx, cy, 82) + daire(cx, cy, 72)
    # kenar bordürü: küçük yarım daireler
    bord = ''
    for k in range(36):
        x, y = kutup(cx, cy, 77, k * 10)
        bord += daire(x, y, 2.4)
    # ortadaki gül: üç sıra yaprak
    gul = daire(cx, cy, 24)
    for k in range(10):
        gul += yaprak(cx, cy, 8, 24, k * 36 + 18, 7)
    for k in range(6):
        gul += yaprak(cx, cy, 3, 14, k * 60, 6)
    gul += daire(cx, cy, 5)
    # C ve S kıvrımlı yapraklar (dört yönde, aynalı)
    kiv = ''
    for k in range(4):
        a = k * 90 + 45
        x1, y1 = kutup(cx, cy, 28, a)
        x2, y2 = kutup(cx, cy, 64, a)
        nx, ny = kutup(0, 0, 14, a + 90)
        kiv += (f'<path d="M{f(x1)},{f(y1)} C{f(x1 + nx)},{f(y1 + ny)} {f(x2 + nx)},{f(y2 + ny)} {f(x2)},{f(y2)} '
                f'C{f(x2 - nx * .3)},{f(y2 - ny * .3)} {f(x1 - nx * .2)},{f(y1 - ny * .2)} {f(x1)},{f(y1)} Z"/>')
        # kıvrım ucu sarmal
        ex, ey = kutup(cx, cy, 58, a - 14)
        kiv += f'<path d="M{f(x2)},{f(y2)} Q{f(ex)},{f(ey)} {f((ex + x2) / 2)},{f((ey + y2) / 2 + 2)}" fill="none"/>'
        # küçük tomurcuk çiçekler aralarda
        bx, by = kutup(cx, cy, 50, a + 45)
        for m in range(5):
            kiv += yaprak(bx, by, 2, 9, m * 72 - 90, 3.4)
        kiv += daire(bx, by, 2.2)
        # yan yapraklar
        for s in (-1, 1):
            lx, ly = kutup(cx, cy, 40, a + 45 + s * 16)
            kiv += yaprak(lx, ly, 0, 11, a + 45 + s * 70, 3.5)
    return boyama(g(o) + g(bord, kal=0.6) + g(kiv, kal=0.9) + g(gul))


def matyo():
    """Matyó nakışı (Macaristan, Mezőkövesd): rengârenk iri güller, laleler ve yapraklarla dolu çiçek demeti.
    UNESCO 2012'de Matyó topluluğunun halk sanatını somut olmayan kültürel miras listesine aldı."""
    o = '<rect x="24" y="50" width="162" height="220" rx="6"/>'
    cic = ''

    def gul(x, y, r_):
        s = daire(x, y, r_)
        for k in range(12):
            px, py = kutup(x, y, r_ * 0.78, k * 30)
            s += daire(px, py, r_ * 0.22)
        s += daire(x, y, r_ * 0.52)
        for k in range(6):
            s += yaprak(x, y, r_ * 0.12, r_ * 0.5, k * 60, r_ * 0.15)
        s += daire(x, y, r_ * 0.14)
        return s

    def lale(x, y, s, aci):
        return (f'<g transform="translate({x} {y}) rotate({aci}) scale({s})">'
                '<path d="M0,0 C-10,-4 -12,-18 -8,-26 L-4,-18 L0,-28 L4,-18 L8,-26 C12,-18 10,-4 0,0 Z"/>'
                '<path d="M0,0 L0,14" fill="none"/></g>')

    def ypr(x, y, l, aci, gen=5):
        return yaprak(x, y, 0, l, aci, gen)

    # ortada büyük gül, üstte ve yanlarda küçük güller
    cic += gul(105, 150, 26)
    for x, y, r_ in ((60, 112, 15), (150, 112, 15), (68, 196, 13), (142, 196, 13), (105, 84, 12)):
        cic += gul(x, y, r_)
    yap = ''
    for x, y, l, a in ((105, 150, 58, 200), (105, 150, 58, -20), (105, 150, 52, 140), (105, 150, 52, 40),
                       (60, 112, 30, 230), (150, 112, 30, -50), (105, 84, 26, 210), (105, 84, 26, -30)):
        yap += ypr(x, y, l, a, 6)
    lal = lale(52, 160, 0.9, -55) + lale(158, 160, 0.9, 55) + lale(105, 230, 1.0, 180) + lale(80, 238, 0.85, 200) + lale(130, 238, 0.85, 160)
    # küçük tomurcuk ve noktalar
    nok = ''.join(daire(x, y, 3.2) for x, y in ((36, 70), (174, 70), (36, 256), (174, 256), (84, 64), (126, 64), (50, 226), (160, 226)))
    return boyama(g(o, kal=1.4) + g(yap, kal=0.9) + g(lal, kal=0.9) + g(cic) + g(nok, kal=0.7))


def tek_renk():
    """Tek renkli resim: tek bir rengin açık, orta ve koyu tonlarıyla boyanan katmanlı dağ manzarası. Uzaktaki dağ en
    açık, öndeki tepe en koyu; üstte üç ton örneği."""
    tonlar = ('#CFE0FA', '#7AA7EC', '#2A5DB0')
    nok = ''.join(daire(80 + k * 25, 60, 7, _renkli(t)) for k, t in enumerate(tonlar))
    o = '<rect x="24" y="76" width="162" height="194" rx="4"/>'
    o += daire(150, 104, 12)
    o += '<path d="M24,170 L58,118 L84,146 L118,104 L156,150 L186,128 L186,270 L24,270 Z"/>'
    o += '<path d="M24,204 C50,176 80,170 106,188 C130,172 160,170 186,186 L186,270 L24,270 Z"/>'
    o += '<path d="M24,236 C60,214 110,220 140,232 C160,226 176,226 186,232 L186,270 L24,270 Z"/>'
    # öndeki çam ağaçları
    agac = ''
    for x, h in ((48, 34), (64, 26), (160, 30)):
        y = 246
        agac += f'<path d="M{x},{y - h} L{x + 10},{y - h * 0.45} L{x + 5},{y - h * 0.45} L{x + 13},{y} L{x - 13},{y} L{x - 5},{y - h * 0.45} L{x - 10},{y - h * 0.45} Z"/>'
        agac += f'<rect x="{x - 2}" y="{y}" width="4" height="7"/>'
    # uzak kuşlar
    kus = ''.join(f'<path d="M{x},{y} q3,-3 6,0 q3,-3 6,0" fill="none"/>' for x, y in ((60, 96), (76, 90), (96, 98)))
    return boyama(g(nok, kal=0.6) + g(o) + g(agac, kal=0.9) + g(kus, kal=0.7))


def gokyuzu_renkleri():
    """Gökyüzü renkleri: aynı küçük manzara (tepe, ev, ağaç) dört kutuda; gün doğumu, öğle, gün batımı ve gece. Her
    kutunun yanındaki renk noktası o saatin gökyüzü rengini önerir."""
    ipucu = (('#F7A6B4', '#F5C518'), ('#7EC8F5', '#3D7FE0'), (TURUNCU, MOR), ('#26306B', '#F5C518'))
    kutular = [(26, 52), (110, 52), (26, 162), (110, 162)]
    o = ''
    nok = ''
    for i, (x, y) in enumerate(kutular):
        w, h = 74, 102
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
        # gökyüzü öğesi
        if i == 0:
            o += f'<path d="M{x + 8},{y + 62} A16,16 0 0 1 {x + 40},{y + 62} Z"/>'
            for k in range(5):
                a = 180 + 22 + k * 34
                x1, y1 = kutup(x + 24, y + 62, 20, a)
                x2, y2 = kutup(x + 24, y + 62, 27, a)
                o += f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" fill="none"/>'
        elif i == 1:
            o += daire(x + 37, y + 22, 11)
            for k in range(8):
                x1, y1 = kutup(x + 37, y + 22, 14, k * 45)
                x2, y2 = kutup(x + 37, y + 22, 19, k * 45)
                o += f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}" fill="none"/>'
        elif i == 2:
            o += f'<path d="M{x + 34},{y + 62} A16,16 0 0 1 {x + 66},{y + 62} Z"/>'
            for k in range(3):
                yy = y + 30 + k * 9
                o += f'<path d="M{x + 6},{yy} C{x + 24},{yy - 4} {x + 50},{yy + 4} {x + 68},{yy}" fill="none"/>'
        else:
            o += daire(x + 54, y + 22, 10)
            for sx, sy in ((14, 14), (30, 26), (20, 40), (46, 44), (62, 50), (10, 54)):
                o += daire(x + sx, y + sy, 1.6)
        # ortak manzara: tepe, ev, ağaç
        o += f'<path d="M{x},{y + 72} C{x + 20},{y + 60} {x + 50},{y + 60} {x + w},{y + 70} L{x + w},{y + h} L{x},{y + h} Z"/>'
        o += f'<rect x="{x + 40}" y="{y + 72}" width="18" height="16"/><path d="M{x + 37},{y + 73} L{x + 49},{y + 62} L{x + 61},{y + 73} Z"/>'
        o += f'<rect x="{x + 46}" y="{y + 79}" width="6" height="9"/>'
        o += daire(x + 18, y + 72, 9) + f'<rect x="{x + 16}" y="{y + 80}" width="4" height="10"/>'
        a, b = ipucu[i]
        nok += daire(x + w + 6 if x > 100 else x + w + 3, y + 8, 3.2, _renkli(a)) if False else ''
        nok += daire(x + 7, y - 0.5 + 6, 3.4, _renkli(a)) + daire(x + 16, y + 5.5, 3.4, _renkli(b))
    return boyama(g(o) + g(nok, kal=0.5))


def arcimboldo_yaz():
    """Yaz (Giuseppe Arcimboldo, 1563) esinli yeniden çizim: meyve ve sebzelerden kurulmuş bir yüz. Burada önden
    bakan sade bir yüz: elma yanaklar, armut burun, kiraz dudaklar, üzüm saçlar, mısır kulak ve hasır yaka."""
    o = ''
    # hasır yaka (örgü çizgileri)
    o += '<path d="M44,262 C56,226 80,214 105,214 C130,214 154,226 166,262 Z"/>'
    yaka = ''.join(f'<path d="M{x},262 L{x + 10},218" fill="none"/>' for x in range(54, 160, 10))
    yaka += '<path d="M60,240 C90,232 120,232 150,240" fill="none"/>'
    # baş: limon çene + geniş yüz
    yuz = '<path d="M60,150 C58,108 80,86 105,86 C130,86 152,108 150,150 C150,186 132,212 105,214 C78,212 60,186 60,150 Z"/>'
    # üzüm saçlar ve yapraklar
    sac = ''
    for i, (x, y) in enumerate(((66, 92), (78, 80), (92, 72), (106, 70), (120, 72), (134, 80), (146, 92),
                                (72, 104), (140, 104), (86, 66), (126, 66), (100, 60), (112, 60))):
        sac += daire(x, y, 7.5)
    sac += yaprak(64, 74, 0, 24, 220, 8) + yaprak(148, 74, 0, 24, -40, 8) + yaprak(106, 56, 0, 18, -90, 6)
    # elma yanaklar
    yan = ''
    for x in (78, 132):
        yan += daire(x, 160, 13) + f'<path d="M{x},147 L{x + 2},141" fill="none"/>' + yaprak(x + 2, 142, 0, 7, -30, 2.4)
    # armut burun
    burun = '<path d="M105,118 C99,124 100,134 96,144 C92,152 96,162 105,162 C114,162 118,152 114,144 C110,134 111,124 105,118 Z"/>'
    burun += '<path d="M105,118 L106,112" fill="none"/>'
    # gözler: iki zeytin/fındık + kaşlar (bezelye kabuğu)
    goz = ''
    for x in (86, 124):
        goz += f'<ellipse cx="{x}" cy="130" rx="8" ry="5"/>' + daire(x, 130, 2.6, ' fill="#222"')
        goz += f'<path d="M{x - 11},119 C{x - 4},112 {x + 4},112 {x + 11},119 C{x + 4},116 {x - 4},116 {x - 11},119 Z"/>'
    # kiraz dudaklar
    dudak = daire(98, 182, 6.5) + daire(112, 182, 6.5) + '<path d="M98,175 C100,168 104,166 106,164 M112,175 C110,168 108,166 106,164" fill="none"/>'
    # mısır kulaklar
    kulak = ''
    for x, s in ((56, -1), (154, 1)):
        kulak += f'<ellipse cx="{x}" cy="152" rx="7" ry="16"/>'
        kulak += ''.join(f'<path d="M{x - 5},{y} L{x + 5},{y}" fill="none"/>' for y in range(142, 166, 5))
        kulak += f'<path d="M{x},168 C{x + s * 10},172 {x + s * 12},182 {x + s * 6},188 C{x + s * 4},180 {x},174 {x},168 Z"/>'
    return boyama(g(o) + g(yaka, kal=0.6) + g(yuz) + g(kulak, kal=0.9) + g(sac, kal=0.9) + g(yan) + g(burun) + g(goz, kal=0.9) + g(dudak, kal=0.9))


def hokusai_kirmizi_fuji():
    """Güzel Rüzgâr, Açık Sabah (Katsushika Hokusai, yaklaşık 1830–1832) esinli yeniden çizim: sabah güneşiyle
    kızaran büyük dağ, tepesinde kar çizgileri, eteklerinde orman ve gökyüzünde sıra sıra küçük bulutlar."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    dag = '<path d="M24,262 C60,230 82,178 96,128 C99,118 102,112 106,112 C110,112 114,118 118,130 C134,178 156,224 186,248 L186,270 L24,270 Z"/>'
    kar = ('<path d="M96,128 C99,118 102,112 106,112 C110,112 114,118 118,130 L114,138 L110,132 L106,142 L102,132 L99,140 Z"/>'
           '<path d="M93,140 L97,156 L99,146 Z"/><path d="M119,140 L116,158 L114,148 Z"/><path d="M106,146 L104,164 L108,164 Z"/>')
    # etek ormanı: küçük yuvarlak ağaç tepeleri
    orman = ''
    for i in range(16):
        x = 30 + i * 10
        y = 254 - abs(x - 104) * 0.08
        orman += daire(x, y, 5)
    # bulut sıraları (küçük yarım halkalar)
    bulut = ''
    for j, y in enumerate((70, 84, 98)):
        for i in range(9):
            x = 32 + i * 17 + (j % 2) * 8
            if 80 < x < 130 and y > 92:
                continue
            bulut += f'<path d="M{x},{y} q4,-6 8,0 q4,-6 8,0" fill="none"/>'
    return boyama(g(o, kal=0.9) + g(dag) + g(kar, kal=0.9) + g(orman, kal=0.8) + g(bulut, kal=0.7))


def akordeon_tirtil():
    """Akordeon tırtıl: iki uzun kâğıt şerit dik açıyla yapıştırılıp sırayla birbirinin üstüne katlanır; yay gibi
    bir gövde çıkar. Uca kesilen yüz yapıştırılır. Üstte kesilecek parçalar, altta katlama adımları."""
    o = ''
    # iki şerit (kesik çizgiyle)
    for y in (56, 74):
        o += kesik(f'M24,{y} L186,{y} L186,{y + 12} L24,{y + 12} Z', ' stroke="#222" stroke-width="1"')
    # şerit üstüne boyanacak benekler
    ben = ''.join(daire(34 + k * 16, 62, 3) for k in range(10)) + ''.join(daire(42 + k * 16, 80, 3) for k in range(9))
    # baş (kesilecek daire) ve antenler
    bas = kesik('M60,130 m-24,0 a24,24 0 1,0 48,0 a24,24 0 1,0 -48,0', ' stroke="#222" stroke-width="1"')
    yuz = (daire(51, 126, 3, ' fill="#222"') + daire(69, 126, 3, ' fill="#222"') +
           '<path d="M50,138 Q60,146 70,138" fill="none"/>' + daire(44, 136, 3) + daire(76, 136, 3))
    anten = (kesik('M120,106 L124,132 L128,132 L124,106 Z', ' stroke="#222" stroke-width="1"') +
             kesik('M140,106 L144,132 L148,132 L144,106 Z', ' stroke="#222" stroke-width="1"') +
             kesik('M124,100 m-6,0 a6,6 0 1,0 12,0 a6,6 0 1,0 -12,0', ' stroke="#222" stroke-width="1"') +
             kesik('M144,100 m-6,0 a6,6 0 1,0 12,0 a6,6 0 1,0 -12,0', ' stroke="#222" stroke-width="1"'))
    # adımlar
    ad = ''
    # 1: şeritler L şeklinde
    ad += '<rect x="26" y="182" width="30" height="8" fill="#F6E2B3"/><rect x="26" y="182" width="8" height="30" fill="#CFE0FA"/>'
    # 2: biri üstüne katlanır
    ad += '<rect x="76" y="182" width="12" height="8" fill="#F6E2B3"/><rect x="76" y="182" width="8" height="30" fill="#CFE0FA"/>'
    ad += '<path d="M90,186 C100,178 104,190 96,196" fill="none" stroke="#3D7FE0"/>'
    # 3: yay gövde
    for k in range(5):
        ad += f'<rect x="{122 + k * 9}" y="{186 + (k % 2) * 2}" width="9" height="12" fill="{"#F6E2B3" if k % 2 else "#CFE0FA"}"/>'
    # 4: bitmiş tırtıl
    tir = ''
    for k in range(7):
        tir += daire(46 + k * 16, 250 - (k % 2) * 6, 10)
    tir += daire(162, 240, 14) + daire(157, 237, 2, ' fill="#222"') + daire(167, 237, 2, ' fill="#222"')
    tir += '<path d="M156,246 Q162,251 168,246" fill="none"/><path d="M156,227 L150,212 M168,227 L174,212" fill="none"/>'
    tir += daire(150, 211, 3) + daire(174, 211, 3)
    oklar = ''.join(S._ok(x, 196, 5) for x in (64, 108))
    return kes_kagit(o + g(ben, kal=0.6) + bas + g(yuz, kal=0.8) + anten + g(ad, kal=0.7) + oklar + g(tir, kal=0.9))


def origami_tilki():
    """Origami tilki yüzü: kareden altı adımda (resimli şema). Kare üçgene katlanır, yan köşeler yukarı kalkıp kulak
    olur, ters çevrilir ve yüz çizilir. Katlama çizgileri kesik, yönler okla."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    a = []
    # 1: kare, köşegen katlama
    a.append('<rect x="32" y="76" width="36" height="36" fill="#F6C08A"/>' + katla('M32,76 L68,112'))
    # 2: üçgen, uç aşağı
    a.append('<path d="M88,84 L136,84 L112,112 Z" fill="#F6C08A"/>' + katla('M112,84 L112,112'))
    # 3: ortadan ikiye katlanıp açılır, yan köşeler yukarı katlanacak
    a.append('<path d="M150,84 L198,84 L174,112 Z" fill="#F6C08A"/>' + katla('M162,98 L170,84') + katla('M186,98 L178,84') +
             '<path d="M152,82 C152,72 158,68 164,70" fill="none" stroke="#3D7FE0"/><path d="M196,82 C196,72 190,68 184,70" fill="none" stroke="#3D7FE0"/>')
    # 4: kulaklar yukarıda
    a.append('<path d="M34,190 L66,190 L50,214 Z" fill="#F6C08A"/><path d="M38,192 L34,170 L46,190 Z" fill="#F6C08A"/><path d="M62,192 L66,170 L54,190 Z" fill="#F6C08A"/>')
    # 5: ters çevir
    a.append('<path d="M96,190 L128,190 L112,214 Z" fill="#F6C08A"/><path d="M100,192 L96,170 L108,190 Z" fill="#F6C08A"/><path d="M124,192 L128,170 L116,190 Z" fill="#F6C08A"/>'
             '<path d="M102,220 C108,226 118,226 124,218" fill="none" stroke="#3D7FE0"/><path d="M124,218 l-4,0 m4,0 l0,4" fill="none" stroke="#3D7FE0"/>')
    # 6: yüz
    a.append('<path d="M158,190 L190,190 L174,214 Z" fill="#F6C08A"/><path d="M162,192 L158,170 L170,190 Z" fill="#F6C08A"/><path d="M186,192 L190,170 L178,190 Z" fill="#F6C08A"/>'
             '<path d="M166,196 L174,214 L182,196 C178,200 170,200 166,196 Z" fill="#fff"/>'
             '<circle cx="167" cy="196" r="1.5" fill="#222"/><circle cx="181" cy="196" r="1.5" fill="#222"/><circle cx="174" cy="212" r="2" fill="#222"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    alt = '<rect x="78" y="252" width="22" height="22" fill="#F6C08A" stroke="#222" stroke-width="0.6"/>'
    alt += '<g transform="translate(112 263)">' + S._ok(-6, 0, 6) + '</g>'
    alt += '<g transform="translate(120 252)" stroke="#222" stroke-width="0.6"><path d="M0,0 L22,0 L11,13 Z" fill="#F6C08A"/></g>'
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + alt)



# ================= Parti 21 (24 Aralık 2026) =================

def tenango():
    """Tenango nakışı (Meksika, Hidalgo, Tenango de Doria): Otomi kadınlarının kumaşa işlediği iri hayvan ve bitki
    figürleri. Ortada kuyruğunu açmış büyük bir kuş, çevresinde tavşan, geyik, küçük kuşlar ve çiçekler."""
    o = '<rect x="24" y="50" width="162" height="220" rx="6"/>'
    o += '<rect x="30" y="56" width="150" height="208" rx="4" fill="none"/>'
    # büyük kuş: gövde, açık kuyruk, baş, gaga, kanat, bacaklar
    kus = ''
    for k in range(7):
        kus += yaprak(92, 160, 14, 52, 180 + 20 + k * 20, 9)
    kus += '<ellipse cx="108" cy="160" rx="30" ry="22"/>'
    kus += '<path d="M100,152 C110,140 128,144 132,158 C120,156 110,160 100,152 Z"/>'
    kus += daire(138, 136, 11) + '<path d="M148,133 L158,137 L148,141 Z"/>' + daire(141, 133, 2.2, ' fill="#222"')
    kus += '<path d="M132,126 C134,116 140,114 142,122 C144,114 150,116 146,126 Z"/>'
    kus += '<path d="M100,181 L96,198 M116,181 L120,198 M90,198 L102,198 M114,198 L126,198" fill="none"/>'
    # gövdede nakış benekleri
    ben = ''.join(daire(96 + (k % 3) * 10, 156 + (k // 3) * 8, 2.4) for k in range(6))
    # tavşan (sol alt)
    tav = ('<ellipse cx="58" cy="236" rx="16" ry="11"/>' + daire(74, 226, 7) +
           '<path d="M72,220 C68,206 72,202 75,218 M78,220 C80,206 84,206 79,220"/>' + daire(42, 234, 4) +
           daire(76, 225, 1.3, ' fill="#222"'))
    # geyik (sağ alt)
    gey = ('<ellipse cx="152" cy="232" rx="18" ry="10"/>' + daire(170, 216, 7) +
           '<path d="M166,222 L162,228 L170,228 Z" fill="none"/>' +
           '<path d="M140,240 L138,256 M146,241 L146,256 M158,241 L158,256 M164,240 L166,256" fill="none"/>' +
           '<path d="M168,210 L162,198 M164,203 L158,202 M172,210 L178,198 M176,203 L182,202" fill="none"/>' +
           daire(172, 215, 1.3, ' fill="#222"'))
    # küçük kuşlar (üst köşeler)
    kk = ''
    for x, s in ((54, 1), (156, -1)):
        kk += f'<ellipse cx="{x}" cy="84" rx="12" ry="8"/>' + daire(x + s * 13, 78, 5)
        kk += f'<path d="M{x + s * 18},77 L{x + s * 23},79 L{x + s * 18},81 Z"/>'
        kk += f'<path d="M{x - s * 11},84 L{x - s * 22},78 L{x - s * 20},90 Z"/>'
    # çiçekler
    cic = ''
    for x, y, r_ in ((105, 74, 11), (44, 140, 9), (166, 150, 9), (104, 240, 9), (40, 190, 7), (172, 182, 7)):
        for m in range(6):
            cic += yaprak(x, y, r_ * 0.3, r_, m * 60, r_ * 0.38)
        cic += daire(x, y, r_ * 0.3)
    # kıvrık saplar ve yapraklar
    sap = ('<path d="M44,149 C48,168 40,176 40,183" fill="none"/><path d="M166,159 C162,170 170,174 172,175" fill="none"/>'
           + yaprak(44, 166, 0, 12, 200, 3.5) + yaprak(166, 166, 0, 12, -20, 3.5))
    return boyama(g(o) + g(sap, kal=0.8) + g(kus) + g(ben, kal=0.6) + g(tav + gey, kal=1.0) + g(kk, kal=0.9) + g(cic, kal=0.8))


def sashiko():
    """Sashiko (Japonya): Edo döneminde kırsal bölgelerde çivit mavisi kumaşı beyaz iplikle teyelleyip sağlamlaştırma
    ve süsleme. Üç bölmeli bir kumaş: yıldızlı üçgen ağ, iç içe halkalar (shippo) ve baklava dilimleri."""
    x0, y0, x1, y1 = 28, 54, 182, 266
    o = f'<rect x="{x0 - 4}" y="{y0 - 4}" width="{x1 - x0 + 8}" height="{y1 - y0 + 8}" rx="5"/>'
    # bölmeler
    ust = (x0, y0, x1, 150)
    sol = (x0, 156, 102, y1)
    sag = (108, 156, x1, y1)
    clip = ''
    for i, (a, b, c, d) in enumerate((ust, sol, sag)):
        clip += f'<clipPath id="sk{i}"><rect x="{a}" y="{b}" width="{c - a}" height="{d - b}"/></clipPath>'
    # 1: üçgen ağ + merkezlere uzanan çizgiler (yıldızlı desen)
    s = 22.0
    h = s * math.sqrt(3) / 2
    ag = ''
    j = 0
    y = y0 - h
    while y < 150 + h:
        kay = (s / 2) if j % 2 else 0
        x = x0 - s + kay
        while x < x1 + s:
            # yukarı üçgen
            A, B, C = (x, y + h), (x + s, y + h), (x + s / 2, y)
            gx, gy = (A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3
            ag += poly([A, B, C])
            for P in (A, B, C):
                ag += f'<path d="M{f(P[0])},{f(P[1])} L{f(gx)},{f(gy)}" fill="none"/>'
            # aşağı üçgen
            A2, B2, C2 = (x + s / 2, y), (x + s * 1.5, y), (x + s, y + h)
            gx, gy = (A2[0] + B2[0] + C2[0]) / 3, (A2[1] + B2[1] + C2[1]) / 3
            for P in (A2, B2, C2):
                ag += f'<path d="M{f(P[0])},{f(P[1])} L{f(gx)},{f(gy)}" fill="none"/>'
            x += s
        y += h
        j += 1
    # 2: iç içe geçen halkalar
    R = 12
    hal = ''
    for yy in range(156, y1 + R, R):
        for xx in range(x0, 102 + R, R):
            hal += daire(xx, yy, R)
    # 3: baklava dilimleri
    bak = ''
    w, hh = 16, 22
    for k, yy in enumerate(range(156 - hh, y1 + hh, hh // 2)):
        for xx in range(108 - w + (w // 2 if k % 2 else 0), x1 + w, w):
            bak += poly([(xx, yy), (xx + w / 2, yy + hh / 2), (xx, yy + hh), (xx - w / 2, yy + hh / 2)])
    cer = ''.join(f'<rect x="{a}" y="{b}" width="{c - a}" height="{d - b}" fill="none"/>' for a, b, c, d in (ust, sol, sag))
    # kenarda teyel izi (kesik çizgi)
    teyel = (f'<rect x="{x0 - 1}" y="{y0 - 1}" width="{x1 - x0 + 2}" height="{y1 - y0 + 2}" fill="none" '
             f'stroke="#222" stroke-width="0.6" stroke-dasharray="2.2 1.6"/>')
    return boyama(clip + g(o) + f'<g clip-path="url(#sk0)">' + g(ag, kal=0.6) + '</g>' +
                  f'<g clip-path="url(#sk1)">' + g(hal, kal=0.6, dolgu='none') + '</g>' +
                  f'<g clip-path="url(#sk2)">' + g(bak, kal=0.6) + '</g>' + g(cer, kal=1.2) + teyel)


def isik_ve_golge():
    """Işık ve gölge: sol üstteki güneşten gelen ışıkla aydınlanan top, kutu ve silindir. Her şeklin ışık alan ve
    gölgede kalan yüzü ayrı; yerde gölgeleri var. Üstte açık, orta ve koyu ton noktaları."""
    tonlar = ('#FCE7B0', '#F2B33D', '#A8661A')
    nok = ''.join(daire(150 + k * 11, 58, 4, _renkli(t)) for k, t in enumerate(tonlar))
    o = '<rect x="24" y="68" width="162" height="202" rx="4"/>'
    o += '<path d="M24,196 L186,180 L186,270 L24,270 Z"/>'
    gunes = daire(44, 88, 10)
    for k in range(8):
        x1_, y1_ = kutup(44, 88, 13, k * 45)
        x2_, y2_ = kutup(44, 88, 18, k * 45)
        gunes += f'<path d="M{f(x1_)},{f(y1_)} L{f(x2_)},{f(y2_)}" fill="none"/>'
    isin = ''.join(f'<path d="M{x},{y} L{x + 16},{y + 10}" fill="none" stroke-dasharray="2 2"/>'
                   for x, y in ((60, 96), (62, 108), (52, 112)))
    # top: aydınlık yüz + gölgeli hilal + yerde gölge
    top = '<ellipse cx="78" cy="214" rx="26" ry="7"/>' if False else ''
    top += '<path d="M60,206 C76,200 100,204 104,210 C96,216 70,216 60,206 Z"/>'
    top += daire(60, 182, 22)
    top += '<path d="M66,161 C86,166 90,196 72,203 C80,190 80,172 66,161 Z"/>'
    top += daire(52, 174, 4)
    # kutu
    kutu = '<path d="M112,224 L150,220 L182,232 L148,240 Z"/>'
    kutu += '<path d="M100,176 L128,166 L156,176 L128,186 Z"/>'
    kutu += '<path d="M100,176 L128,186 L128,226 L100,216 Z"/>'
    kutu += '<path d="M128,186 L156,176 L156,216 L128,226 Z"/>'
    # silindir (arkada, yerde)
    sil = '<path d="M170,186 L186,190 L186,198 L174,193 Z"/>'
    sil += '<path d="M158,144 L158,182 C158,188 180,188 180,182 L180,144 Z"/>'
    sil += '<path d="M172,146 L172,187 C176,186 180,184 180,182 L180,144 Z"/>'
    sil += '<ellipse cx="169" cy="144" rx="11" ry="4"/>'
    return boyama(g(nok, kal=0.6) + g(o) + g(gunes, kal=0.9) + g(isin, kal=0.6) + g(sil) + g(top) + g(kutu))


def doku_alistirmasi():
    """Doku alıştırması: üstte altı örnek doku (nokta, çizgi, tarama, zikzak, halka, dalga); altta pullu büyük balık.
    Her pul bandı bir dokuyla doldurulur, sonra istenirse boyanır."""
    ornek = ''
    for i in range(6):
        x, y = 30 + i * 26, 54
        ornek += f'<rect x="{x}" y="{y}" width="20" height="20" rx="2"/>'
    d = ''
    # 1 noktalar
    for k in range(9):
        d += daire(34 + (k % 3) * 6, 58 + (k // 3) * 6, 1.1, ' fill="#222"')
    # 2 çizgiler
    d += ''.join(f'<path d="M{56 + k * 4},56 L{56 + k * 4},72" fill="none"/>' for k in range(5))
    # 3 tarama
    d += ''.join(f'<path d="M{82 + k * 4},56 L{82 + k * 4 - 6},72 M{82 + k * 4 - 6},56 L{82 + k * 4},72" fill="none"/>'
                 for k in range(1, 5))
    # 4 zikzak
    for k in range(3):
        yy = 59 + k * 5
        d += f'<path d="M110,{yy} l3,3 l3,-3 l3,3 l3,-3 l3,3 l3,-3" fill="none"/>'
    # 5 halkalar
    for k in range(4):
        d += daire(140 + (k % 2) * 8, 60 + (k // 2) * 8, 2.6)
    # 6 dalga
    for k in range(3):
        yy = 60 + k * 5
        d += f'<path d="M160,{yy} q3,-3 6,0 q3,3 6,0 q3,-3 6,0" fill="none"/>'
    # balık gövdesi
    balik = '<path d="M40,170 C60,112 140,108 160,170 C140,232 60,228 40,170 Z"/>'
    balik += '<path d="M156,170 L186,138 L182,170 L186,202 Z"/>'
    balik += daire(66, 160, 7) + daire(66, 160, 2.6, ' fill="#222"')
    balik += '<path d="M90,124 C102,100 126,100 132,122 C118,118 104,118 90,124 Z"/>'
    balik += '<path d="M96,216 C104,234 120,234 126,218 C116,222 106,222 96,216 Z"/>'
    bant = ''
    for x in (82, 102, 122, 142):
        bant += f'<path d="M{x},{120 + (x - 82) * 0.12} C{x + 8},150 {x + 8},190 {x},{220 - (x - 82) * 0.12}" fill="none"/>'
    bant += '<path d="M82,122 C76,150 76,190 82,218" fill="none"/>'
    # baloncuklar
    bal = daire(30, 120, 4) + daire(36, 106, 3) + daire(28, 94, 2)
    # deniz yosunu
    yos = '<path d="M40,268 C34,252 48,244 40,228 M56,268 C62,252 50,246 58,232 M168,268 C160,250 174,244 166,226" fill="none"/>'
    kes = '<clipPath id="dokubalik"><path d="M40,170 C60,112 140,108 160,170 C140,232 60,228 40,170 Z"/></clipPath>'
    return boyama(kes + g(ornek) + g(d, kal=0.55) + g(balik) + '<g clip-path="url(#dokubalik)">' + g(bant, kal=0.9) +
                  '</g>' + g(bal, kal=0.8) + g(yos, kal=1.1))


def van_gogh_badem():
    """Badem Çiçekleri (Vincent van Gogh, 1890) esinli yeniden çizim: mavi gökyüzüne uzanan dallar, beş yapraklı
    beyaz çiçekler ve tomurcuklar. Van Gogh resmi yeğeninin doğumu için yaptı."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    dal = ('<path d="M24,236 C52,224 74,206 96,178 C112,158 132,140 166,120 L168,124 C136,144 116,162 100,182 '
           'C78,210 56,228 24,242 Z"/>'
           '<path d="M98,178 C92,150 96,120 86,92 L90,90 C100,118 98,150 102,176 Z"/>'
           '<path d="M126,148 C146,150 166,160 186,176 L186,182 C166,166 146,156 126,152 Z"/>'
           '<path d="M60,218 C54,196 40,180 24,170 L24,164 C44,176 58,194 64,214 Z"/>'
           '<path d="M140,132 C144,112 156,96 172,84 L174,88 C160,100 148,116 144,134 Z"/>')

    def cicek(x, y, r_):
        s = ''
        for m in range(5):
            px, py = kutup(x, y, r_ * 0.62, m * 72 - 90)
            s += daire(px, py, r_ * 0.48)
        s += daire(x, y, r_ * 0.3)
        return s
    cic = ''
    for x, y, r_ in ((70, 206, 9), (88, 186, 8), (112, 164, 10), (150, 130, 9), (168, 118, 7), (92, 120, 8),
                     (86, 94, 7), (150, 160, 8), (176, 172, 7), (40, 178, 8), (160, 94, 8), (132, 102, 6)):
        cic += cicek(x, y, r_)
    tom = ''
    for x, y, a in ((58, 222, -60), (104, 140, 200), (172, 86, -30), (180, 120, 10), (34, 168, 220), (124, 150, -100)):
        tom += yaprak(x, y, 0, 8, a, 3)
    return boyama(g(o, kal=0.9) + g(dal) + g(tom, kal=0.8) + g(cic, kal=0.8))


def bruegel_avcilar():
    """Karda Avcılar (Pieter Bruegel, 1565) esinli yeniden çizim: tepeden inen avcılar ve köpekleri, çıplak ağaçlar,
    aşağıda donmuş göllerde kayan küçük insanlar, uzakta sivri dağlar ve uçan bir kuş."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    dag = '<path d="M24,128 L44,112 L58,122 L82,96 L100,118 L120,104 L140,122 L160,100 L186,124 L186,150 L24,150 Z"/>'
    vadi = '<path d="M24,150 L186,150 L186,270 L24,270 Z"/>'
    gol = '<ellipse cx="146" cy="194" rx="34" ry="10"/><ellipse cx="156" cy="166" rx="20" ry="6"/>'
    tepe = '<path d="M24,170 C60,176 92,202 112,226 C130,246 150,260 186,264 L186,270 L24,270 Z"/>'
    # çıplak ağaçlar (gövde + dallar), tepenin sol yanında
    agac = ''
    for x, y, h in ((34, 176, 74), (56, 186, 84)):
        agac += f'<path d="M{x - 2},{y} L{x - 1},{y - h} L{x + 1},{y - h} L{x + 2},{y} Z"/>'
        for k in range(4):
            yy = y - h * (0.35 + k * 0.16)
            s = 1 if k % 2 else -1
            agac += f'<path d="M{x},{f(yy)} L{x + s * 11},{f(yy - 10)}" fill="none"/>'
    # avcılar: baş, palto, bacaklar, omuzda mızrak (tepeden iniyorlar)
    avc = ''
    for x, y in ((78, 194), (95, 209), (112, 225)):
        avc += daire(x, y - 25, 3.6)
        avc += f'<path d="M{x - 6},{y - 6} L{x - 4},{y - 21} L{x + 4},{y - 21} L{x + 6},{y - 6} Z"/>'
        avc += f'<path d="M{x - 2},{y - 6} L{x - 4},{y} M{x + 2},{y - 6} L{x + 4},{y}" fill="none"/>'
        avc += f'<path d="M{x - 9},{y - 34} L{x + 7},{y - 4}" fill="none"/>'
    avc += '<path d="M100,192 C104,186 112,186 114,192 C110,196 104,196 100,192 Z"/>'  # sırttaki av
    # köpekler
    kop = ''
    for x, y in ((128, 238), (146, 250), (66, 186)):
        kop += f'<ellipse cx="{x}" cy="{y}" rx="7" ry="3.4"/>' + daire(x + 8, y - 3, 2.6)
        kop += f'<path d="M{x - 5},{y + 3} L{x - 6},{y + 6} M{x + 4},{y + 3} L{x + 5},{y + 6} M{x - 7},{y - 1} L{x - 11},{y - 4}" fill="none"/>'
    # gölde kayan küçük insanlar (eğik gövde, açık bacaklar)
    kay = ''
    for x, y in ((128, 196), (144, 190), (160, 197), (154, 167)):
        kay += daire(x + 1.5, y - 8, 1.7) + f'<ellipse cx="{x}" cy="{y - 4}" rx="1.8" ry="3.2" transform="rotate(15 {x} {y - 4})"/>'
        kay += f'<path d="M{x - 1},{y - 1} L{x - 3},{y + 2} M{x + 1},{y - 1} L{x + 3},{y + 2}" fill="none"/>'
    # uzak evler
    ev = ''
    for x, y in ((92, 158), (108, 162), (172, 182)):
        ev += f'<rect x="{x}" y="{y}" width="10" height="8"/><path d="M{x - 1},{y} L{x + 5},{y - 6} L{x + 11},{y} Z"/>'
    kus = '<path d="M140,72 C146,66 150,68 154,74 C158,68 164,66 168,72" fill="none"/>'
    return boyama(g(o, kal=0.9) + g(vadi) + g(dag) + g(gol) + g(ev, kal=0.8) + g(kay, kal=0.6) + g(tepe) +
                  g(agac, kal=0.8) + g(kop, kal=0.8) + g(avc, kal=0.8) + g(kus, kal=0.8))


def kagit_ucak():
    """Kâğıt uçak: dikdörtgen kâğıttan altı adımda (resimli şema). Ortadan katla-aç, üst köşeleri ortaya, kenarları
    yine ortaya, ikiye katla, kanatları indir, uçur. Katlama çizgileri kesik, yönler okla. Altta süslenecek uçak."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    K_ = '#CFE0FA'
    a = []
    # 1: dikdörtgen, ortadan dikey katla
    a.append(f'<rect x="36" y="66" width="28" height="64" fill="{K_}"/>' + katla('M50,66 L50,130'))
    # 2: üst köşeler ortaya
    a.append(f'<path d="M98,80 L112,66 L126,80 L126,130 L98,130 Z" fill="{K_}"/>' +
             '<path d="M98,80 L112,80 L112,66 Z M126,80 L112,80 L112,66 Z" fill="#fff"/>' + katla('M112,66 L112,130'))
    # 3: eğik kenarlar yine ortaya
    a.append(f'<path d="M160,96 L174,66 L188,96 L188,130 L160,130 Z" fill="{K_}"/>' +
             katla('M174,66 L174,130') + katla('M174,66 L166,98') + katla('M174,66 L182,98'))
    # 4: ikiye katlanmış (yandan)
    a.append(f'<path d="M30,200 L70,186 L70,210 L36,210 Z" fill="{K_}"/>' + katla('M34,204 L70,194'))
    # 5: kanatlar aşağı katlanır
    a.append(f'<path d="M92,200 L132,186 L132,196 Z" fill="{K_}"/><path d="M92,200 L132,196 L132,210 L98,206 Z" fill="#fff"/>' +
             '<path d="M112,214 C108,220 100,220 98,212" fill="none" stroke="#3D7FE0"/>')
    # 6: uçan uçak
    a.append(f'<path d="M154,212 L196,180 L176,206 Z" fill="{K_}"/><path d="M154,212 L196,180 L182,212 Z" fill="#fff"/>' +
             '<path d="M150,224 C158,222 162,226 170,222" fill="none" stroke="#3D7FE0" stroke-dasharray="2 1.5"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    # altta boyanacak büyük uçak
    buyuk = ('<path d="M40,264 L176,248 L112,262 Z"/><path d="M40,264 L176,248 L120,274 Z"/>'
             + ''.join(daire(80 + k * 16, 262 - k * 1.6, 2.4) for k in range(4)))
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + g(buyuk, kal=0.9))


def kup_kalibi():
    """Küp kalıbı: altı kareden oluşan haç biçimli açınım; her yüzde boyanacak bir resim (güneş, balık, çiçek, yıldız,
    gülen yüz, ağaç). Dış çizgi kesik, iç çizgiler katlama, kenarlarda yapıştırma dilleri."""
    a = 34
    x0, y0 = 88, 52
    kareler = [(x0, y0), (x0 - a, y0 + a), (x0, y0 + a), (x0 + a, y0 + a), (x0 + 2 * a, y0 + a), (x0, y0 + 2 * a)]
    kareler = [(x0, y0), (x0 - a, y0 + a), (x0, y0 + a), (x0 + a, y0 + a), (x0, y0 + 2 * a), (x0, y0 + 3 * a)]
    sinir = ''
    # dış çevre (kesik)
    d = (f'M{x0},{y0} L{x0 + a},{y0} L{x0 + a},{y0 + a} L{x0 + 2 * a},{y0 + a} L{x0 + 2 * a},{y0 + 2 * a} '
         f'L{x0 + a},{y0 + 2 * a} L{x0 + a},{y0 + 4 * a} L{x0},{y0 + 4 * a} L{x0},{y0 + 2 * a} L{x0 - a},{y0 + 2 * a} '
         f'L{x0 - a},{y0 + a} L{x0},{y0 + a} Z')
    sinir += '<path d="' + d + '" fill="#fff" stroke="none"/>'
    kes = kesik(d, ' stroke="#222" stroke-width="1"')
    # yapıştırma dilleri
    dil = ''
    t = 7

    def tab(px, py, qx, qy, nx, ny):
        return (f'M{px},{py} L{px + nx * t + (qx - px) * 0.2},{py + ny * t + (qy - py) * 0.2} '
                f'L{qx + nx * t - (qx - px) * 0.2},{qy + ny * t - (qy - py) * 0.2} L{qx},{qy}')
    for p in ((x0, y0, x0, y0 + a, -1, 0), (x0 + a, y0, x0 + a, y0 + a, 1, 0),
              (x0 - a, y0 + a, x0, y0 + a, 0, -1), (x0 - a, y0 + 2 * a, x0, y0 + 2 * a, 0, 1),
              (x0 + a, y0 + a, x0 + 2 * a, y0 + a, 0, -1), (x0 + a, y0 + 2 * a, x0 + 2 * a, y0 + 2 * a, 0, 1),
              (x0, y0 + 3 * a, x0, y0 + 4 * a, -1, 0)):
        dil += kesik(tab(*p), ' stroke="#222" stroke-width="0.8"')
    kat = ''.join(katla(s) for s in (f'M{x0},{y0 + a} L{x0 + a},{y0 + a}', f'M{x0},{y0 + a} L{x0},{y0 + 2 * a}',
                                     f'M{x0 + a},{y0 + a} L{x0 + a},{y0 + 2 * a}', f'M{x0},{y0 + 2 * a} L{x0 + a},{y0 + 2 * a}',
                                     f'M{x0},{y0 + 3 * a} L{x0 + a},{y0 + 3 * a}'))
    # yüz resimleri
    r = ''
    cx, cy = x0 + a / 2, y0 + a / 2
    r += daire(cx, cy, 7) + ''.join(f'<path d="M{f(kutup(cx, cy, 9, k * 45)[0])},{f(kutup(cx, cy, 9, k * 45)[1])} '
                                    f'L{f(kutup(cx, cy, 13, k * 45)[0])},{f(kutup(cx, cy, 13, k * 45)[1])}" fill="none"/>'
                                    for k in range(8))
    cx, cy = x0 - a / 2, y0 + 1.5 * a
    r += f'<path d="M{cx - 11},{cy} C{cx - 4},{cy - 9} {cx + 6},{cy - 9} {cx + 9},{cy} C{cx + 6},{cy + 9} {cx - 4},{cy + 9} {cx - 11},{cy} Z"/>'
    r += f'<path d="M{cx + 9},{cy} L{cx + 14},{cy - 6} L{cx + 14},{cy + 6} Z"/>' + daire(cx - 5, cy - 2, 1.2, ' fill="#222"')
    cx, cy = x0 + a / 2, y0 + 1.5 * a
    r += ''.join(yaprak(cx, cy, 3, 12, k * 60, 4) for k in range(6)) + daire(cx, cy, 3.2)
    cx, cy = x0 + 1.5 * a, y0 + 1.5 * a
    r += poly([kutup(cx, cy, 12 if k % 2 == 0 else 5, -90 + k * 36) for k in range(10)])
    cx, cy = x0 + a / 2, y0 + 2.5 * a
    r += daire(cx, cy, 11) + daire(cx - 4, cy - 3, 1.4, ' fill="#222"') + daire(cx + 4, cy - 3, 1.4, ' fill="#222"')
    r += f'<path d="M{cx - 5},{cy + 3} Q{cx},{cy + 8} {cx + 5},{cy + 3}" fill="none"/>'
    cx, cy = x0 + a / 2, y0 + 3.5 * a
    r += daire(cx, cy - 4, 9) + f'<rect x="{cx - 2}" y="{cy + 4}" width="4" height="8"/>'
    # küçük örnek: bitmiş küp
    kup = ('<path d="M40,232 L60,222 L80,232 L60,242 Z"/><path d="M40,232 L60,242 L60,266 L40,256 Z"/>'
           '<path d="M60,242 L80,232 L80,256 L60,266 Z"/>')
    return kes_kagit(sinir + kat + kes + dil + g(r, kal=0.8) + g(kup, kal=0.8))


# ================= Parti 22 (25 Aralık 2026) =================

def _ayna_x(icerik, cx=105):
    return f'<g transform="translate({2 * cx} 0) scale(-1 1)">{icerik}</g>'


def wycinanki():
    """Wycinanki (Polonya, Łowicz): renkli kâğıtlardan katlanıp kesilen, iki yanı aynı halk süsleri. Ortada çiçekli
    bir hayat dalı, iki yanda karşılıklı horozlar, tepede yuvarlak bir çiçek, altta yapraklı toprak."""
    o = '<rect x="24" y="50" width="162" height="220" rx="6"/>'
    # orta dal
    sap = '<path d="M103,262 C101,220 101,170 103,96 L107,96 C109,170 109,220 107,262 Z"/>'
    # tepe çiçeği: katmanlı daireler + yaprak taç
    tepe = ''
    for k in range(12):
        tepe += yaprak(105, 82, 14, 30, k * 30, 6)
    tepe += daire(105, 82, 16) + daire(105, 82, 10) + daire(105, 82, 4.5)
    # bir yarı (sol): yapraklar, lale, horoz
    yari = ''
    for y, b in ((118, 30), (150, 36), (186, 34), (222, 28)):
        yari += yaprak(104, y, 2, b, 200, 7)
    for x, y in ((62, 120), (54, 160)):
        yari += (f'<path d="M{x},{y + 10} C{x - 10},{y} {x - 8},{y - 12} {x - 4},{y - 16} L{x},{y - 6} '
                 f'L{x + 4},{y - 16} C{x + 8},{y - 12} {x + 10},{y} {x},{y + 10} Z"/>')
        yari += f'<path d="M{x},{y + 10} C{x + 6},{y + 22} {x + 20},{y + 26} 102,{y + 30}" fill="none"/>'
        yari += daire(x, y - 2, 2.6)
    # horoz
    yari_h = ('<path d="M48,232 C46,214 56,204 70,204 C80,204 86,198 88,190 C92,198 92,210 84,220 C80,232 66,240 48,232 Z"/>'
             '<path d="M48,232 C36,226 30,212 34,198 C40,206 44,206 48,214 C46,204 48,196 54,190 C56,202 56,210 58,214 Z"/>'
             + daire(88, 186, 6) + '<path d="M94,185 L100,187 L94,190 Z"/>'
             '<path d="M84,180 C84,174 88,174 89,178 C90,172 94,172 94,178 Z"/>'
             '<path d="M88,192 C87,198 92,198 91,192 Z"/>'
             '<path d="M62,236 L60,250 M72,234 L74,250 M54,250 L66,250 M68,250 L80,250" fill="none"/>'
             + ''.join(daire(58 + k * 8, 220 - k * 2, 2.2) for k in range(3)) + daire(89, 185, 1.2, ' fill="#222"'))
    yari += f'<g transform="translate(-10 0)">{yari_h}</g>'
    # alt kenar: yapraklı toprak bandı
    alt = '<path d="M30,262 C60,252 80,258 105,252 C130,258 150,252 180,262 L180,266 L30,266 Z"/>'
    kose = ''.join(daire(x, y, 5) + daire(x, y, 2) for x, y in ((38, 62), (172, 62), (38, 252), (172, 252)))
    return boyama(g(o, kal=0.9) + g(alt + sap) + g(yari + _ayna_x(yari), kal=0.95) + g(tepe, kal=0.9) + g(kose, kal=0.8))


def _buta(x, y, s, yon=1):
    """Buta (damla biçimli kıvrık motif). yon=-1 aynalı."""
    d = ('M0,24 C-20,24 -26,4 -18,-10 C-10,-24 8,-30 14,-40 C18,-28 18,-10 12,4 C8,16 6,24 0,24 Z')
    ic = 'M0,16 C-12,16 -16,4 -11,-5 C-6,-14 4,-18 8,-24 C10,-16 10,-6 7,2 C4,10 4,16 0,16 Z'
    tr = f'translate({x} {y}) scale({s * yon} {s})'
    o = f'<g transform="{tr}">' + yol(d) + yol(ic)
    o += daire(-4, 4, 4.5) + daire(-4, 4, 1.8)
    o += ''.join(daire(-20 + k * 0.5, 8 - k * 7, 1.6) for k in range(4))
    for k in range(5):
        a = -120 + k * 30
        px, py = kutup(-4, 4, 9, a)
        o += daire(px, py, 1.4)
    o += '</g>'
    return o


def buta():
    """Buta / paisley (İran ve Hindistan): kıvrık damla biçimli motif. Kaşmir şallarında, İran el dokumalarında ve
    Azerbaycan halılarında görülür. Altı büyük buta, aralarda küçük çiçekler ve noktalı bir kenar."""
    o = '<rect x="24" y="50" width="162" height="220" rx="6"/><rect x="31" y="57" width="148" height="206" rx="4"/>'
    kenar = ''.join(daire(27.5, 60 + k * 10, 1.4) + daire(182.5, 60 + k * 10, 1.4) for k in range(21))
    kenar += ''.join(daire(34 + k * 10, 53.5, 1.4) + daire(34 + k * 10, 266.5, 1.4) for k in range(15))
    b = ''
    for i, (x, y) in enumerate(((70, 104), (140, 104), (70, 170), (140, 170), (70, 236), (140, 236))):
        b += _buta(x, y - 4, 1.25, 1 if (i % 2 == 0) ^ (i // 2 == 1) else -1)
    c = ''
    for x, y in ((105, 72), (105, 137), (105, 203), (42, 137), (168, 203), (42, 203), (168, 137)):
        for k in range(6):
            c += yaprak(x, y, 2, 8, k * 60, 3)
        c += daire(x, y, 2.2)
    return boyama(g(o, kal=0.9) + g(kenar, kal=0.5) + g(b, kal=0.85) + g(c, kal=0.7))


def uclu_uyum():
    """Üçlü renk uyumu: renk çemberinde eşit aralıklı üç renk (üçgenle gösterilir). Üstte 12 dilimli çember ve bir
    üçgen; altta iki çerçeve: biri ana renklerle (kırmızı, sarı, mavi) sıcak hava balonu, öbürü ara renklerle
    (turuncu, yeşil, mor) kelebek."""
    renkler = [SARI, '#F7A823', TURUNCU, '#EE6A33', KIRMIZI, '#C2448F', MOR, '#5B5FD6', MAVI, '#2FA7A0', YESIL, '#9BC53D']
    cx, cy, R = 105, 104, 40
    o = ''
    for i, rk in enumerate(renkler):
        a0, a1 = i * 30 - 105, i * 30 - 75
        x0, y0 = kutup(cx, cy, R, a0)
        x1, y1 = kutup(cx, cy, R, a1)
        xi, yi = kutup(cx, cy, 20, a1)
        xj, yj = kutup(cx, cy, 20, a0)
        o += (f'<path d="M{f(x0)},{f(y0)} A{R},{R} 0 0 1 {f(x1)},{f(y1)} L{f(xi)},{f(yi)} A20,20 0 0 0 {f(xj)},{f(yj)} Z"'
              f' fill="{rk}"/>')
    ucgen = ''
    pts = [kutup(cx, cy, 30, k * 120 - 90) for k in range(3)]
    ucgen += poly(pts, ek=' fill="none" stroke-width="1.3"')
    ucgen += ''.join(daire(x, y, 2.6, ' fill="#222"') for x, y in pts)
    # alt çerçeveler ve örnek noktalar
    alt = '<rect x="24" y="156" width="78" height="112" rx="4"/><rect x="108" y="156" width="78" height="112" rx="4"/>'
    nok = ''.join(daire(38 + k * 12, 166, 4.2, _renkli(r_)) for k, r_ in enumerate((KIRMIZI, SARI, MAVI)))
    nok += ''.join(daire(122 + k * 12, 166, 4.2, _renkli(r_)) for k, r_ in enumerate((TURUNCU, YESIL, MOR)))
    # balon
    bal = ('<path d="M63,180 C40,180 36,206 46,222 C52,232 58,236 59,242 L67,242 C68,236 74,232 80,222 C90,206 86,180 63,180 Z"/>'
           '<path d="M63,180 C54,190 52,216 59,242 M63,180 C72,190 74,216 67,242" fill="none"/>'
           '<path d="M59,242 L56,252 M67,242 L70,252" fill="none"/><rect x="54" y="252" width="18" height="10" rx="1.5"/>')
    # kelebek
    kel = ('<path d="M147,214 C134,190 112,190 116,208 C118,220 132,222 147,218 Z"/>'
           '<path d="M147,214 C160,190 182,190 178,208 C176,220 162,222 147,218 Z"/>'
           '<path d="M147,220 C134,224 120,238 128,248 C136,254 144,240 147,226 Z"/>'
           '<path d="M147,220 C160,224 174,238 166,248 C158,254 150,240 147,226 Z"/>'
           '<ellipse cx="147" cy="222" rx="3" ry="16"/>'
           '<path d="M145,206 C142,198 138,196 136,194 M149,206 C152,198 156,196 158,194" fill="none"/>'
           + daire(130, 205, 4) + daire(164, 205, 4) + daire(137, 241, 3) + daire(157, 241, 3))
    return boyama(g(o, kal=0.8) + g(ucgen, kal=1.3) + g(alt, kal=0.9) + nok + g(bal + kel))


def renk_yanilsamasi():
    """Renk yanılsaması (Josef Albers’in renk deneylerinden esinli): aynı renk farklı zeminlerde farklı görünür.
    Üç satır; her satırda biri açık, biri koyu renkli iki büyük kare ve ortalarında boş küçük kareler. Soldaki boş
    daire ‘aynı kalem’ demektir: iki küçük kareyi de o renkle boya."""
    zemin = (('#F9E79F', '#5B3A8C'), ('#F6B8B8', '#1F6B4A'), ('#FFFFFF', '#2B2B2B'))
    o = ''
    for i, (ac, ko) in enumerate(zemin):
        y = 58 + i * 72
        o += f'<rect x="56" y="{y}" width="62" height="62" fill="{ac}"/>'
        o += f'<rect x="124" y="{y}" width="62" height="62" fill="{ko}"/>'
        o += f'<rect x="73" y="{y + 17}" width="28" height="28"/><rect x="141" y="{y + 17}" width="28" height="28"/>'
        o += daire(34, y + 31, 10)
        o += (f'<path d="M44,{y + 31} C56,{y + 31} 64,{y + 31} 73,{y + 31}" fill="none" stroke-dasharray="2 1.6" stroke-width="0.8"/>'
              f'<path d="M34,{y + 41} C34,{y + 70} 150,{y + 66} 155,{y + 45}" fill="none" stroke-dasharray="2 1.6" stroke-width="0.8"/>')
    o += '<rect x="56" y="274" width="130" height="0.1" fill="none" stroke="none"/>'
    return boyama(g(o, kal=0.9))


def durer_tavsan():
    """Genç Tavşan (Albrecht Dürer, 1502) esinli yeniden çizim: yere oturmuş, kulakları dik bir yaban tavşanı;
    tüyleri ince çizgilerle. Dürer bu suluboya resmi çok ince fırça darbeleriyle yaptı."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    yer = '<path d="M24,250 C60,244 140,244 186,250 L186,270 L24,270 Z"/>'
    govde = ('<path d="M58,246 C40,236 40,200 56,178 C70,160 96,150 118,152 C146,154 166,176 168,206 C170,232 156,248 132,250 '
             'C110,252 76,254 58,246 Z"/>')
    arka_ayak = '<path d="M128,248 C140,240 160,240 170,248 C166,254 140,256 128,252 Z"/>'
    on_ayak = ('<path d="M70,246 C66,232 70,216 78,206 L86,210 C82,222 82,236 88,248 Z"/>'
               '<path d="M92,250 C90,236 94,222 100,212 L108,216 C104,228 104,240 110,252 Z"/>')
    bas = ('<path d="M66,186 C52,178 46,156 56,138 C66,122 90,118 104,128 C116,138 116,160 106,176 C96,188 80,192 66,186 Z"/>')
    kulak = ('<path d="M84,124 C78,96 82,66 96,56 C104,72 102,104 96,128 Z"/>'
             '<path d="M98,128 C104,100 118,74 134,68 C136,88 124,114 108,134 Z"/>'
             '<path d="M90,118 C88,98 90,80 95,68 M106,124 C112,104 120,88 128,78" fill="none"/>')
    yuz = (daire(76, 150, 6) + daire(77, 149, 2.6, ' fill="#222"') + daire(78.5, 147.5, 0.9, ' fill="#fff" stroke="none"')
           + '<path d="M56,166 C58,162 62,162 62,166 C60,170 58,170 56,166 Z"/>'
           '<path d="M58,170 C58,176 64,178 68,176" fill="none"/>'
           '<path d="M58,166 L30,158 M58,168 L28,170 M60,170 L34,182 M62,164 L40,148" fill="none" stroke-width="0.6"/>')
    tuy = ''
    for k in range(26):
        x = 64 + (k * 37) % 98
        y = 172 + (k * 23) % 70
        tuy += f'<path d="M{x},{y} l{3 + k % 3},{4 + k % 4}" fill="none"/>'
    for k in range(8):
        tuy += f'<path d="M{66 + k * 5},{136 + (k % 3) * 8} l3,4" fill="none"/>'
    return boyama(g(o, kal=0.9) + g(yer, kal=0.8) + g(arka_ayak + govde) + g(on_ayak) + g(kulak) + g(bas) + g(yuz, kal=0.8)
                  + g(tuy, kal=0.55))


def jakuchu_horoz():
    """Horoz ve Ortanca (Itō Jakuchū, yak. 1759, ‘Renkli Canlılar Dünyası’ dizisi) esinli yeniden çizim: kuyruğu
    yay gibi kıvrılan gururlu bir horoz, yanında top top ortanca çiçekleri ve yaprakları."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    # ortanca dalı ve çiçek topları
    dal = ('<path d="M150,266 C150,230 158,200 170,170 L174,172 C162,202 156,232 156,266 Z"/>'
           '<path d="M154,222 C140,206 132,196 126,180 L130,178 C136,194 144,204 158,218 Z"/>')
    yap = (yaprak(146, 238, 0, 26, 200, 9) + yaprak(160, 230, 0, 24, -20, 8) + yaprak(170, 196, 0, 22, -40, 7)
           + yaprak(136, 196, 0, 22, 220, 7))
    top = ''
    for cx, cy, R in ((168, 152, 17), (126, 166, 15), (166, 106, 14)):
        top += daire(cx, cy, R)
        for k in range(9):
            px, py = kutup(cx, cy, R * (0.35 if k == 0 else 0.68), k * 45 + (cx % 30))
            for m in range(4):
                top += yaprak(px, py, 0.5, R * 0.3, m * 90 + 45, R * 0.12)
    # horoz
    kuyruk = ''
    for k, (a, b) in enumerate(((60, 74), (52, 96), (48, 118), (52, 140), (62, 160))):
        kuyruk += (f'<path d="M92,{190 - k * 2} C{a - 20},{b - 30} {a - 30},{b + 10} {a - 4},{b + 40} '
                   f'C{a - 14},{b + 8} {a - 2},{b - 14} {96},{196 - k * 2} Z"/>')
    govde = ('<path d="M80,206 C76,180 96,164 118,170 C132,174 140,188 138,204 C136,222 118,232 100,230 C90,228 82,220 80,206 Z"/>'
             '<path d="M118,172 C118,158 124,146 132,138 L144,142 C140,152 138,164 136,180 Z"/>')
    kanat = '<path d="M92,198 C100,186 120,186 128,200 C120,214 102,216 92,198 Z"/><path d="M98,200 C106,194 116,194 122,202" fill="none"/>'
    bas = (daire(140, 132, 11) + '<path d="M150,130 L160,134 L150,138 Z"/>'
           '<path d="M132,122 C130,114 134,110 137,118 C138,108 143,108 143,118 C145,110 150,112 148,122 Z"/>'
           '<path d="M146,140 C144,150 152,152 150,140 Z"/>' + daire(143, 130, 1.6, ' fill="#222"'))
    ayak = ('<path d="M104,230 L102,252 M120,228 L124,252 M94,252 L108,252 M116,254 L132,252 M102,252 L98,258 M124,252 L130,258" '
            'fill="none" stroke-width="1.4"/>')
    yer = '<path d="M24,258 C60,252 120,254 186,260 L186,270 L24,270 Z"/>'
    tuy = ''.join(f'<path d="M{122 + k * 3},{152 + k * 5} l6,3" fill="none"/>' for k in range(5))
    return boyama(g(o, kal=0.9) + g(yer, kal=0.8) + g(dal + yap, kal=0.9) + g(top, kal=0.6) + g(kuyruk, kal=0.9)
                  + g(govde + kanat + bas, kal=1.0) + g(tuy, kal=0.6) + g(ayak))


def origami_kurbaga():
    """Zıplayan origami kurbağa: dikdörtgen kâğıttan (kartvizit ya da yarım kâğıt) altı adım. Üstte çapraz katla-aç,
    üçgen olarak içe bastır, üçgenin uçlarını yukarı katla (ön ayaklar), kenarları ortaya katla, alt kısmı z gibi
    katla (yay), ters çevir. Arkasına bastırınca zıplar. Altta süslenecek kurbağa."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    K_ = '#CDEBC8'
    a = []
    # 1: dikdörtgen, üst karede çapraz katlar
    a.append(f'<rect x="36" y="66" width="28" height="60" fill="{K_}"/>' + katla('M36,66 L64,94') + katla('M64,66 L36,94')
             + katla('M36,80 L64,80'))
    # 2: üst kısım üçgene bastırılmış
    a.append(f'<path d="M98,80 L112,66 L126,80 Z" fill="{K_}"/><rect x="98" y="80" width="28" height="46" fill="{K_}"/>'
             + katla('M112,66 L112,80'))
    # 3: üçgen uçları yukarı (ön ayaklar)
    a.append(f'<path d="M160,80 L174,66 L188,80 Z" fill="{K_}"/><rect x="160" y="80" width="28" height="46" fill="{K_}"/>'
             f'<path d="M166,80 L162,66 L172,76 Z M182,80 L186,66 L176,76 Z" fill="#fff"/>')
    # 4: kenarlar ortaya
    a.append(f'<path d="M38,182 L50,168 L62,182 Z" fill="{K_}"/><rect x="42" y="182" width="16" height="44" fill="{K_}"/>'
             + katla('M50,182 L50,226'))
    # 5: alt kısım z katlama (yay)
    a.append(f'<path d="M100,182 L112,168 L124,182 Z" fill="{K_}"/><rect x="104" y="182" width="16" height="22" fill="{K_}"/>'
             f'<rect x="104" y="204" width="16" height="10" fill="#fff"/><rect x="104" y="214" width="16" height="8" fill="{K_}"/>'
             + katla('M104,204 L120,204') + katla('M104,214 L120,214'))
    # 6: ters çevrilmiş kurbağa ve zıplama oku
    a.append(f'<path d="M160,212 L174,190 L188,212 Z" fill="{K_}"/>' + daire(168, 200, 2) + daire(180, 200, 2)
             + '<path d="M156,230 C164,214 176,212 190,220" fill="none" stroke="#3D7FE0" stroke-dasharray="2 1.5"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    buyuk = ('<g transform="translate(105 262) scale(0.8) translate(-105 -258)">'
             '<path d="M70,270 C70,252 84,244 105,244 C126,244 140,252 140,270 Z"/>'
             + daire(90, 246, 7) + daire(120, 246, 7) + daire(90, 246, 3) + daire(120, 246, 3)
             + '<path d="M96,258 C102,262 108,262 114,258" fill="none"/>'
             + '<path d="M70,268 C60,262 56,266 52,270 M140,268 C150,262 154,266 158,270" fill="none"/></g>')
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + g(buyuk, kal=0.9))


def kese_kagidi_kukla():
    """Kese kâğıdı kukla (ayı): boya, kes, kese kâğıdına yapıştır. Kafa kesenin katlı tabanına, karın ve kollar
    gövdeye gelir; elini keseye sokup tabanı oynatınca ayı konuşur. Solda küçük kese şeması."""
    # kese şeması
    sema = ('<rect x="26" y="58" width="44" height="76" rx="2" fill="#E9D7B9"/>'
            '<rect x="26" y="58" width="44" height="22" rx="2" fill="#D8C29C"/>'
            '<path d="M30,80 L66,80" fill="none" stroke-dasharray="2 1.4"/>'
            '<path d="M48,140 L48,150 M44,146 L48,150 L52,146" fill="none"/>')
    # kafa (kesenin tabanına)
    kafa = (daire(66, 172, 11) + daire(66, 172, 5) + daire(134, 172, 11) + daire(134, 172, 5)
            + '<path d="M100,160 C130,160 146,178 146,200 C146,222 124,232 100,232 C76,232 54,222 54,200 C54,178 70,160 100,160 Z"/>'
            + '<ellipse cx="100" cy="212" rx="20" ry="14"/>'
            + '<path d="M93,204 C93,200 107,200 107,204 C107,208 100,212 100,212 C100,212 93,208 93,204 Z"/>'
            + daire(84, 192, 4) + daire(116, 192, 4) + daire(85, 191, 1.6, ' fill="#222"') + daire(117, 191, 1.6, ' fill="#222"')
            + '<path d="M100,212 L100,218 M100,218 C96,222 92,222 90,218 M100,218 C104,222 108,222 110,218" fill="none"/>')
    kafa_kes = kesik('M100,156 C134,156 160,164 160,184 C160,194 152,196 150,198 C152,226 128,238 100,238 '
                     'C72,238 48,226 50,198 C48,196 40,194 40,184 C40,164 66,156 100,156 Z')
    # karın
    karin = ('<path d="M150,62 C170,62 182,78 182,100 C182,124 168,136 150,136 C132,136 118,124 118,100 C118,78 130,62 150,62 Z"/>'
             '<path d="M150,76 C160,76 168,86 168,100 C168,114 160,122 150,122 C140,122 132,114 132,100 C132,86 140,76 150,76 Z"/>'
             + daire(150, 96, 3) + daire(150, 108, 3))
    karin_kes = kesik('M150,58 C174,58 186,78 186,100 C186,126 170,140 150,140 C130,140 114,126 114,100 C114,78 126,58 150,58 Z')
    # kollar
    kol = ''
    kol_kes = ''
    for x in (36, 154):
        kol += (f'<path d="M{x},248 C{x},240 {x + 8},236 {x + 14},236 C{x + 20},236 {x + 24},242 {x + 24},250 '
                f'L{x + 24},266 C{x + 24},272 {x},272 {x},266 Z"/>' + daire(x + 12, 262, 4))
        kol_kes += kesik(f'M{x - 3},248 C{x - 3},236 {x + 6},232 {x + 14},232 C{x + 22},232 {x + 27},240 {x + 27},250 '
                         f'L{x + 27},268 C{x + 27},276 {x - 3},276 {x - 3},268 Z')
    return kes_kagit(g(sema, kal=0.7) + g(kafa + karin + kol, kal=0.95) + kafa_kes + karin_kes + kol_kes)



# ================= Parti 23 (26 Ara 2026) =================

def ndebele():
    """Ndebele ev boyaması (Güney Afrika): evlerin ön duvarına kalın siyah çizgilerle çizilen, iki yanı aynı, parlak
    renkli geometrik desenler. Ortada kapı, iki yanda basamaklı ve üçgenli paneller, üstte üçgen saçak bandı."""
    o = '<rect x="24" y="56" width="162" height="212"/>'
    # üst bant: üçgenler
    bant = '<rect x="24" y="56" width="162" height="22"/>'
    for k in range(9):
        x = 24 + k * 18
        bant += f'<path d="M{x},78 L{x + 9},60 L{x + 18},78 Z"/>'
    # kapı (ortada) ve kapı çerçevesi basamakları
    kapi = ('<path d="M82,268 L82,138 L90,138 L90,128 L98,128 L98,120 L112,120 L112,128 L120,128 L120,138 L128,138 L128,268 Z"/>'
            '<rect x="92" y="146" width="26" height="122"/>' + daire(113, 210, 2.2))
    # sol panel (aynalanır): büyük çerçeve, içinde basamaklı biçim ve baklava sırası
    yari = '<rect x="30" y="86" width="46" height="176"/>'
    yari += '<path d="M36,92 L70,92 L70,104 L62,104 L62,112 L44,112 L44,104 L36,104 Z"/>'
    yari += '<rect x="36" y="118" width="34" height="56"/><path d="M36,118 L53,146 L70,118 M36,174 L53,146 L70,174" fill="none"/>'
    yari += '<path d="M53,124 L60,146 L53,168 L46,146 Z"/>'
    for k in range(4):
        y = 182 + k * 20
        yari += f'<path d="M36,{y} L70,{y} L70,{y + 14} L36,{y + 14} Z"/><path d="M44,{y} L53,{y + 14} L62,{y}" fill="none"/>'
    yari += '<rect x="80" y="86" width="12" height="30"/><path d="M80,101 L92,101" fill="none"/>'
    return boyama(g(o, kal=1.3) + g(bant, kal=1.1) + g(yari + _ayna_x(yari), kal=1.2) + g(kapi, kal=1.3))


def ebru_lale():
    """Ebru lalesi (Türk kâğıt sanatı): su üstüne damlatılan boyalar biz (ince çubuk) ile çekilerek çiçeğe dönüştürülür.
    Ortada katmanlı bir lale ve yaprakları, iki yanda küçük papatyalar, zeminde dalgalı battal (taraklı) ebru çizgileri."""
    o = '<rect x="24" y="50" width="162" height="220" rx="4"/>'
    zemin = ''
    for k in range(9):
        y = 62 + k * 24
        zemin += (f'<path d="M24,{y} C44,{y - 8} 64,{y + 8} 84,{y} C104,{y - 8} 124,{y + 8} 144,{y} '
                  f'C160,{y - 6} 174,{y + 6} 186,{y}" fill="none"/>')
    # lale: üç katman
    lale = ''
    for s in (1.0, 0.72, 0.44):
        lale += (f'<g transform="translate(105 140) scale({s}) translate(-105 -140)">'
                 '<path d="M105,184 C80,184 68,160 72,128 C76,110 82,96 86,88 C92,104 98,110 105,110 C112,110 118,104 124,88 '
                 'C128,96 134,110 138,128 C142,160 130,184 105,184 Z"/>'
                 '<path d="M105,110 C100,96 100,84 105,72 C110,84 110,96 105,110 Z"/></g>')
    sap = '<path d="M103,184 C101,210 102,236 104,262 L108,262 C110,236 109,210 107,184 Z"/>'
    yap = ('<path d="M104,250 C86,240 70,214 72,192 C84,204 98,222 104,240 Z"/>'
           '<path d="M108,244 C124,232 138,210 138,188 C126,200 114,218 108,236 Z"/>')
    pap = ''
    for x, y in ((50, 222), (160, 222), (50, 88), (160, 88)):
        for k in range(8):
            pap += yaprak(x, y, 3, 13, k * 45, 3.6)
        pap += daire(x, y, 3.5)
    return boyama(g(o, kal=0.9) + g(zemin, kal=0.5) + g(sap + yap, kal=1.0) + g(lale, kal=1.0) + g(pap, kal=0.8))


def mevsim_renkleri():
    """Mevsim renkleri: aynı ağaç dört kutuda; ilkbahar (çiçekli), yaz (elmalı), sonbahar (dökülen yapraklar), kış
    (çıplak dallar, kar). Kutunun köşesindeki iki renk noktası o mevsimin renklerini önerir."""
    ipucu = (('#F7A6B4', '#9BC53D'), (YESIL, KIRMIZI), (TURUNCU, '#8B5A2B'), ('#CFE3F5', '#9AA3AD'))
    kutular = [(26, 52), (110, 52), (26, 162), (110, 162)]
    o = ''
    nok = ''
    for i, (x, y) in enumerate(kutular):
        w, h = 74, 102
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
        cx = x + 37
        yer = y + 90
        o += f'<path d="M{x + 4},{yer} C{x + 24},{yer - 4} {x + 50},{yer - 4} {x + w - 4},{yer}" fill="none"/>'
        o += f'<path d="M{cx - 4},{yer} L{cx - 3},{y + 52} L{cx + 3},{y + 52} L{cx + 4},{yer} Z"/>'
        if i < 3:
            o += (f'<path d="M{cx},{y + 56} C{cx - 30},{y + 60} {cx - 32},{y + 30} {cx - 16},{y + 22} '
                  f'C{cx - 12},{y + 8} {cx + 12},{y + 8} {cx + 16},{y + 22} C{cx + 32},{y + 30} {cx + 30},{y + 60} {cx},{y + 56} Z"/>')
        if i == 0:
            for k, (dx, dy) in enumerate(((-14, 30), (0, 22), (14, 32), (-8, 44), (10, 46), (-20, 40), (20, 42))):
                for m in range(5):
                    o += yaprak(cx + dx, y + dy, 0.6, 3.4, m * 72, 1.4)
        elif i == 1:
            o += ''.join(daire(cx + dx, y + dy, 3.4) for dx, dy in ((-14, 32), (2, 24), (14, 36), (-6, 46), (12, 48)))
        elif i == 2:
            for dx, dy in ((-30, 70), (-18, 80), (24, 74), (30, 62), (10, 84)):
                o += yaprak(cx + dx, y + dy, 0, 6, 30 + dx * 3, 2.2)
        else:
            o += (f'<path d="M{cx},{y + 54} L{cx - 18},{y + 26} M{cx - 9},{y + 40} L{cx - 22},{y + 40} '
                  f'M{cx},{y + 52} L{cx + 20},{y + 24} M{cx + 10},{y + 38} L{cx + 24},{y + 42} M{cx},{y + 52} L{cx + 2},{y + 18}" fill="none" stroke-width="1.6"/>')
            o += ''.join(daire(x + 8 + (k * 13) % 60, y + 12 + (k * 17) % 60, 1.6) for k in range(10))
        for j, r_ in enumerate(ipucu[i]):
            nok += daire(x + w - 8 - j * 9, y + 8, 3.4, _renkli(r_))
    return boyama(g(o, kal=1.0) + g(nok, kal=0.5))


def uzak_yakin():
    """Uzaklık ve renk (hava perspektifi): uzaktaki dağlar daha açık ve mavimsi, yakındakiler daha koyu ve canlı
    görünür. Dört sıra tepe; her sıranın solundaki renk noktası açık maviden koyu yeşile doğru önerilen rengi gösterir.
    Önde bir ağaç ve ev."""
    renk = ('#DCE8F5', '#AFC9E6', '#7FA8C9', '#4E8A5A')
    o = '<rect x="24" y="56" width="162" height="212" rx="5"/>'
    sira = [
        'M24,140 L50,104 L72,124 L98,92 L124,122 L148,100 L186,136 L186,268 L24,268 Z',
        'M24,170 C50,140 70,150 92,138 C120,126 140,150 160,142 C172,138 180,146 186,152 L186,268 L24,268 Z',
        'M24,204 C46,184 70,190 96,180 C124,170 150,192 186,184 L186,268 L24,268 Z',
        'M24,236 C60,222 100,230 130,222 C156,216 172,222 186,226 L186,268 L24,268 Z',
    ]
    t = ''.join(yol(d) for d in sira)
    nok = ''.join(daire(34, y, 4, _renkli(r_)) for y, r_ in zip((126, 160, 198, 246), renk))
    agac = ('<path d="M150,250 L152,206 L158,206 L160,250 Z"/>'
            '<path d="M155,210 C134,212 130,186 142,176 C142,160 168,160 168,176 C180,186 176,212 155,210 Z"/>')
    ev = '<rect x="70" y="232" width="28" height="22"/><path d="M66,234 L84,218 L102,234 Z"/><rect x="80" y="240" width="8" height="14"/>'
    gunes = daire(160, 76, 9)
    return boyama(g(o + t, kal=0.9) + g(gunes + ev + agac, kal=1.0) + g(nok, kal=0.5))


def monet_gelincik():
    """Gelincikler (Claude Monet, 1873) esinli yeniden çizim: rüzgârlı bir yaz gününde tepeden inen gelincik tarlası;
    önde şemsiyeli bir kadın ile çocuk, yamaçta ikinci bir çift, ufukta ağaç sırası ve bulutlu gökyüzü."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    ufuk = '<path d="M24,140 C60,128 120,120 186,104 L186,270 L24,270 Z"/>'
    agac = ''.join(f'<path d="M{x},{y} C{x - 10},{y} {x - 12},{y - 14} {x - 4},{y - 20} C{x - 2},{y - 30} {x + 12},{y - 30} {x + 12},{y - 18} C{x + 18},{y - 12} {x + 12},{y} {x},{y} Z"/>'
                   for x, y in ((40, 138), (62, 133), (90, 128), (118, 122), (150, 114), (172, 108)))
    bulut = ('<path d="M40,84 C34,74 46,66 54,72 C58,62 74,62 78,72 C88,68 96,78 88,86 Z"/>'
             '<path d="M120,74 C116,66 126,60 132,66 C136,58 150,58 152,66 C160,64 166,72 160,78 Z"/>')
    # gelincik lekeleri, yamaçtan aşağı
    gel = ''
    rs = __import__('random').Random(1873)
    yerler = []
    while len(yerler) < 30:
        x, y = rs.uniform(32, 180), rs.uniform(150, 262)
        if y < 160 + (x - 30) * -0.15 + 40 * (x > 120) or (38 < x < 102 and y > 188):
            continue
        r_ = 1.6 + (y - 150) / 40
        if all((x - u) ** 2 + (y - v) ** 2 > (r_ * 3.4) ** 2 for u, v, _ in yerler):
            yerler.append((x, y, r_))
    for x, y, r_ in yerler:
        gel += ''.join(daire(*kutup(x, y, r_, m * 72 + x * 7), r_) for m in range(5)) + daire(x, y, r_ * 0.55)
    def kisi(x, y, s, semsiye):
        c = (f'<g transform="translate({x} {y}) scale({s})">'
             '<path d="M-6,0 C-8,-14 -6,-26 0,-30 C6,-26 8,-14 6,0 Z"/>' + daire(0, -34, 4)
             + ('<path d="M-12,-40 C-10,-50 10,-50 12,-40 Z"/><path d="M0,-40 L2,-28" fill="none"/>' if semsiye else '')
             + '</g>')
        return c
    insan = kisi(64, 252, 1.4, True) + kisi(84, 256, 0.9, False) + kisi(140, 160, 0.7, True) + kisi(150, 162, 0.5, False)
    return boyama(g(o, kal=0.9) + g(bulut, kal=0.8) + g(ufuk, kal=0.9) + g(agac, kal=0.8) + g(gel, kal=0.7) + g(insan, kal=1.0))


def vallotton_balon():
    """Balon (Félix Vallotton, 1899) esinli yeniden çizim: yukarıdan bakılan bir parkta hasır şapkalı bir çocuk, güneşli
    kumda kırmızı topuna doğru koşuyor; parkın öbür yarısı ağaçların koyu gölgesinde, uzakta iki küçük insan."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    golge = ('<path d="M24,50 L186,50 L186,270 L176,270 C170,230 150,200 122,182 C96,166 70,140 58,110 C50,90 40,70 24,62 Z"/>'
             '<path d="M120,60 C140,56 168,70 172,94 C176,120 160,140 140,136 C120,132 104,112 106,92 C108,74 112,64 120,60 Z"/>'
             '<path d="M150,160 C166,154 182,168 178,188 C174,204 156,206 146,194 C138,184 140,166 150,160 Z"/>')
    top = daire(76, 212, 11) + '<path d="M69,205 C74,202 80,202 84,206" fill="none"/>'
    cocuk = ('<path d="M120,236 C116,224 120,212 128,208 C136,212 140,224 136,236 Z"/>'
             '<path d="M124,236 L118,252 M132,236 L140,250" fill="none" stroke-width="1.6"/>'
             '<path d="M122,220 L110,214 M134,220 L144,228" fill="none" stroke-width="1.4"/>'
             + daire(128, 202, 5) + '<ellipse cx="128" cy="199" rx="10" ry="4"/>'
             + '<ellipse cx="132" cy="244" rx="14" ry="4" fill="none" stroke-dasharray="1.5 1.2"/>')
    uzak = ''.join(f'<path d="M{x - 2},{y} L{x - 2},{y - 8} C{x - 2},{y - 10} {x + 2},{y - 10} {x + 2},{y - 8} L{x + 2},{y} Z"/>'
                   + daire(x, y - 12, 2) for x, y in ((160, 112), (168, 114)))
    return boyama(g(o, kal=0.9) + g(golge, kal=1.0) + g(uzak, kal=0.8) + g(top, kal=1.0) + g(cocuk, kal=1.0))


def kagit_dokuma():
    """Kâğıt dokuma: üstteki büyük kareyi boya ve kesik çizgilerden kes (kenarlar kesilmez); alttaki şeritleri boya ve
    kes, sonra şeritleri kesiklerin bir altından bir üstünden geçirerek dokuma yap. Küçük üç resim yöntemi gösterir."""
    # küçük şema (sol üst)
    sema = ''
    for k, x in enumerate((28, 52, 76)):
        sema += f'<rect x="{x}" y="58" width="20" height="20" fill="#F7D9A8"/>'
        if k >= 1:
            sema += ''.join(f'<path d="M{x + 4 + j * 4},61 L{x + 4 + j * 4},75" fill="none"/>' for j in range(4))
        if k == 2:
            sema += f'<rect x="{x}" y="66" width="20" height="4" fill="#3D7FE0"/>'
            sema += ''.join(f'<rect x="{x + 2 + j * 8}" y="66" width="4" height="4" fill="#F7D9A8"/>' for j in range(2))
    oklar = S._ok(49, 68, 2.6) + S._ok(73, 68, 2.6)
    # dokuma tezgâhı (boyanacak, kesilecek)
    mat = '<rect x="108" y="56" width="76" height="76" rx="2"/>'
    for k in range(9):
        x = 118 + k * 7
        mat += daire(x, 66, 1.6) + daire(x + 3.5, 122, 1.6)
    mat_kes = ''.join(kesik(f'M{118 + k * 7.5},72 L{118 + k * 7.5},116') for k in range(8))
    # büyük tezgâh
    buyuk = '<rect x="30" y="94" width="72" height="72" rx="2"/>'
    buyuk += ''.join(f'<path d="M{36 + k * 10},100 l4,4 l-4,4 l-4,-4 Z"/>' for k in range(7))
    buyuk += ''.join(f'<path d="M{36 + k * 10},160 l4,-4 l-4,-4 l-4,4 Z"/>' for k in range(7))
    buyuk_kes = ''.join(kesik(f'M{38 + k * 8},112 L{38 + k * 8},148') for k in range(8))
    # şeritler
    serit = ''
    serit_kes = ''
    for k in range(6):
        y = 178 + k * 15
        serit += f'<rect x="30" y="{y}" width="150" height="10" rx="1"/>'
        if k % 3 == 0:
            serit += ''.join(daire(38 + j * 12, y + 5, 2.4) for j in range(12))
        elif k % 3 == 1:
            serit += f'<path d="M30,{y + 10} ' + ' '.join(f'L{36 + j * 6},{y if j % 2 == 0 else y + 10}' for j in range(25)) + '" fill="none"/>'
        else:
            serit += ''.join(f'<rect x="{34 + j * 12}" y="{y + 2}" width="6" height="6"/>' for j in range(12))
        serit_kes += kesik(f'M28,{y - 2} L182,{y - 2} L182,{y + 12} L28,{y + 12} Z')
    return kes_kagit(g(sema, kal=0.6) + oklar + g(mat + buyuk + serit, kal=0.9) + mat_kes + buyuk_kes + serit_kes)


def origami_bardak():
    """Origami bardak: kare kâğıttan altı adım. Üçgen olacak şekilde çapraz katla; sağ köşeyi karşı kenara, sol köşeyi
    öbür kenara katla; üstteki iki kanadı ön ve arkaya indir; bardağı aç. Su tutar. Altta süslenecek bardak."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    K_ = '#FCD9C4'
    a = []
    # 1: kare, çapraz katla
    a.append(f'<rect x="34" y="72" width="32" height="32" fill="{K_}"/>' + katla('M34,72 L66,104'))
    # 2: üçgen (tepe aşağı)
    a.append(f'<path d="M94,80 L130,80 L112,112 Z" fill="{K_}"/>' + katla('M101,93 L130,93'))
    # 3: sağ köşe karşı kenara
    a.append(f'<path d="M156,80 L192,80 L174,112 Z" fill="{K_}"/><path d="M174,112 L163,92 L192,92 Z" fill="#fff"/>'
             + katla('M163,92 L192,92'))
    # 4: sol köşe öbür kenara
    a.append(f'<path d="M32,180 L68,180 L50,212 Z" fill="{K_}"/><path d="M50,212 L40,194 L68,194 Z" fill="#fff"/>'
             f'<path d="M50,212 L60,194 L32,194 Z" fill="{K_}"/>')
    # 5: üst kanatlar indirilir
    a.append(f'<path d="M96,194 L128,194 L112,222 Z" fill="{K_}"/><path d="M96,194 L128,194 L128,184 L96,184 Z" fill="#fff"/>'
             + katla('M96,194 L128,194'))
    # 6: açılmış bardak
    a.append(f'<path d="M158,186 L190,186 L182,220 L166,220 Z" fill="{K_}"/><ellipse cx="174" cy="186" rx="16" ry="3" fill="#fff"/>'
             '<path d="M170,176 C168,170 172,166 174,170 C176,166 180,170 178,176" fill="none" stroke="#3D7FE0"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    buyuk = ('<path d="M84,250 L126,250 L120,274 L90,274 Z"/><ellipse cx="105" cy="250" rx="21" ry="3.5"/>'
             + ''.join(daire(95 + k * 10, 263, 2.4) for k in range(3)))
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + g(buyuk, kal=0.9))


# ================= Parti 24 (27 Ara 2026) =================

def _koru(x, y, r_, aci, uzun, yon=1):
    """Maori koru: sarmal uçlu, açılan eğrelti filizi. (x, y) sarmal merkezi; sap aci yönünde uzanır."""
    pts = []
    for k in range(40):
        t = k / 39
        a = math.radians(aci + yon * (90 + t * 600))
        rr_ = r_ * (1 - t * 0.85)
        pts.append((x + rr_ * math.cos(a), y + rr_ * math.sin(a)))
    a0 = math.radians(aci)
    sx, sy = x + r_ * math.cos(math.radians(aci + yon * 90)), y + r_ * math.sin(math.radians(aci + yon * 90))
    ex, ey = sx + uzun * math.cos(a0), sy + uzun * math.sin(a0)
    ic = 'M' + ' L'.join(f'{f(px)},{f(py)}' for px, py in pts)
    return (f'<path d="M{f(ex)},{f(ey)} L{f(sx)},{f(sy)}" fill="none" stroke-width="5.2"/>'
            f'<path d="M{f(ex)},{f(ey)} L{f(sx)},{f(sy)}" fill="none" stroke="#fff" stroke-width="2.6"/>'
            f'<path d="{ic}" fill="none" stroke-width="5.2"/><path d="{ic}" fill="none" stroke="#fff" stroke-width="2.6"/>'
            + daire(*pts[-1], 2.2))


def maori_koru():
    """Maori koru deseni (Yeni Zelanda): açılan eğrelti filizinden doğan sarmallar yeni başlangıcı ve büyümeyi anlatır.
    Ortada büyük iki koru, köşelerde küçükleri; üstte ve altta köpekbalığı dişi (niho) üçgen bandı."""
    o = '<rect x="24" y="52" width="162" height="218" rx="4"/>'
    bant = ''
    for y0, yon in ((52, 1), (258, -1)):
        bant += f'<rect x="24" y="{y0}" width="162" height="12"/>'
        for k in range(18):
            x = 24 + k * 9
            yy = y0 + (12 if yon > 0 else 0)
            bant += f'<path d="M{x},{yy} L{x + 4.5},{yy - 12 * yon} L{x + 9},{yy} Z"/>'
    ic = '<rect x="32" y="72" width="146" height="178" rx="6"/>'
    k = (_koru(88, 128, 26, 90, 70, 1) + _koru(124, 192, 24, -90, 66, -1)
         + _koru(52, 92, 10, 45, 18, 1) + _koru(158, 92, 10, 135, 18, -1)
         + _koru(52, 230, 10, -45, 18, -1) + _koru(158, 230, 10, -135, 18, 1))
    return boyama(g(o + ic, kal=1.0) + g(bant, kal=0.8) + g(k, kal=1.0, dolgu='none'))


def bogolan():
    """Bogolan (Mali çamur kumaşı): pamuklu kumaş çamur ve yaprak boyalarıyla boyanır; desenler kare panellere ayrılır.
    3×4 panel: noktalar, zikzak, artılar, iç içe baklava, çizgiler, dama, küçük daireler ve kıvrımlar."""
    o = '<rect x="24" y="52" width="162" height="218"/>'
    p_ = ''
    w, h = 54, 54.5
    for i in range(3):
        for j in range(4):
            x, y = 24 + i * w, 52 + j * h
            p_ += f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"/>'
            m = (i + j * 3) % 6
            cx, cy = x + w / 2, y + h / 2
            if m == 0:
                p_ += ''.join(daire(x + 9 + a * 12, y + 9 + b * 12, 2.2) for a in range(4) for b in range(4))
            elif m == 1:
                for b in range(4):
                    yy = y + 10 + b * 12
                    p_ += f'<path d="M{f(x + 5)},{f(yy)} ' + ' '.join(f'L{f(x + 5 + a * 7.4)},{f(yy + (5 if a % 2 else -3))}' for a in range(1, 7)) + '" fill="none"/>'
            elif m == 2:
                p_ += ''.join(f'<path d="M{f(x + 10 + a * 17)},{f(y + 12 + b * 15)} l0,10 M{f(x + 5 + a * 17)},{f(y + 17 + b * 15)} l10,0" fill="none"/>' for a in range(3) for b in range(3))
            elif m == 3:
                for s in (22, 15, 8):
                    p_ += f'<path d="M{f(cx)},{f(cy - s)} L{f(cx + s)},{f(cy)} L{f(cx)},{f(cy + s)} L{f(cx - s)},{f(cy)} Z"/>'
            elif m == 4:
                p_ += ''.join(f'<rect x="{f(x + 6 + a * 11)}" y="{f(y + 6)}" width="5" height="{f(h - 12)}"/>' for a in range(4))
            else:
                p_ += ''.join(f'<path d="M{f(x + 6)},{f(y + 12 + b * 10)} C{f(x + 18)},{f(y + 4 + b * 10)} {f(x + 30)},{f(y + 20 + b * 10)} {f(x + 48)},{f(y + 12 + b * 10)}" fill="none"/>' for b in range(4))
    return boyama(g(o + p_, kal=0.9))


def renk_ritmi():
    """Renk ritmi: renkleri sırayla tekrarlayınca desen oluşur. Her sırada ilk birkaç şekil örnek olarak boyalı;
    çocuk kalıbı (AB, AAB, ABC) devam ettirir. Daireler, kareler, üçgenler, tırtıl ve boncuklu kolye."""
    o = ''
    nok = ''
    sira = [((KIRMIZI, SARI), 'daire', 80), ((MAVI, MAVI, YESIL), 'kare', 116), ((TURUNCU, MOR, YESIL), 'ucgen', 152)]
    for renkler, sekil, y in sira:
        for k in range(8):
            x = 36 + k * 20
            r_ = renkler[k % len(renkler)] if k < len(renkler) * 2 else None
            ek = _renkli(r_) if r_ else ''
            if sekil == 'daire':
                o += daire(x, y, 8, ek)
            elif sekil == 'kare':
                o += f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" rx="2"{ek}/>'
            else:
                o += f'<path d="M{x},{y - 9} L{x + 9},{y + 7} L{x - 9},{y + 7} Z"{ek}/>'
    # tırtıl
    tir = ''
    for k in range(9):
        x = 160 - k * 15
        ek = _renkli((YESIL, SARI)[k % 2]) if 1 <= k <= 4 else ''
        tir += daire(x, 200, 9, ek)
    tir += daire(176, 194, 11) + daire(172, 191, 1.6, ' fill="#222"') + daire(180, 191, 1.6, ' fill="#222"')
    tir += '<path d="M170,184 l-4,-8 M182,184 l4,-8" fill="none"/>'
    tir += ''.join(f'<path d="M{160 - k * 15},209 l0,5" fill="none"/>' for k in range(9))
    # kolye
    kol = '<path d="M40,226 C60,270 150,270 170,226" fill="none"/>'
    for k in range(11):
        t = k / 10
        x = (1 - t) ** 3 * 40 + 3 * (1 - t) ** 2 * t * 60 + 3 * (1 - t) * t ** 2 * 150 + t ** 3 * 170
        y = (1 - t) ** 3 * 226 + 3 * (1 - t) ** 2 * t * 270 + 3 * (1 - t) * t ** 2 * 270 + t ** 3 * 226
        ek = _renkli((KIRMIZI, MAVI, SARI)[k % 3]) if k < 3 else ''
        kol += daire(x, y - 2, 5.2, ek)
    cer = '<rect x="24" y="60" width="162" height="208" rx="5" fill="none"/>'
    return boyama(g(cer, kal=0.9) + g(o + tir + kol, kal=0.9) + g(nok, kal=0.5))


def ten_renkleri():
    """Ten renkleri: her insanın teni farklı renktedir. Üstte karıştırma örnekleri (sarı + kahverengi + kırmızı + beyaz),
    altta boyanacak altı farklı yüz; her yüzün yanında karıştırılan rengi denemek için boş daire."""
    o = ''
    orn = ('#F3D3B5', '#E2B48C', '#C68E5E', '#A26B3F', '#7A4A27', '#4E2E17')
    kat = ((SARI, '#fff'), (TURUNCU, '#fff'), (TURUNCU, '#8B5A2B'), ('#8B5A2B', KIRMIZI), ('#8B5A2B', '#5A3A1E'), ('#5A3A1E', '#222'))
    for k, r_ in enumerate(orn):
        x = 34 + k * 26
        a, b = kat[k]
        o += daire(x + 4, 64, 4, _renkli(a)) + daire(x + 14, 64, 4, _renkli(b))
        o += f'<path d="M{x + 9},70 l0,6" fill="none"/>' + daire(x + 9, 84, 7, _renkli(r_))
    yuz = ''
    for k in range(6):
        cx = 54 + (k % 3) * 52
        cy = 132 + (k // 3) * 84
        yuz += f'<path d="M{cx - 22},{cy + 52} C{cx - 22},{cy + 26} {cx + 22},{cy + 26} {cx + 22},{cy + 52} Z"/>'
        yuz += f'<rect x="{cx - 5}" y="{cy + 16}" width="10" height="18"/>'
        yuz += f'<ellipse cx="{cx}" cy="{cy}" rx="17" ry="20"/>'
        sac = (f'<path d="M{cx - 17},{cy - 2} C{cx - 18},{cy - 26} {cx + 18},{cy - 26} {cx + 17},{cy - 2} C{cx + 10},{cy - 12} {cx - 10},{cy - 12} {cx - 17},{cy - 2} Z"/>',
               ''.join(daire(cx + dx, cy - 18 + dy, 5) for dx, dy in ((-12, 6), (-6, -1), (2, -3), (9, 0), (14, 7))),
               f'<path d="M{cx - 18},{cy} C{cx - 22},{cy - 30} {cx + 22},{cy - 30} {cx + 18},{cy} L{cx + 20},{cy + 24} L{cx + 14},{cy + 6} C{cx + 8},{cy - 10} {cx - 8},{cy - 10} {cx - 14},{cy + 6} L{cx - 20},{cy + 24} Z"/>')[k % 3]
        yuz += sac
        yuz += daire(cx - 6, cy, 1.8, ' fill="#222"') + daire(cx + 6, cy, 1.8, ' fill="#222"')
        yuz += f'<path d="M{cx - 6},{cy + 9} C{cx - 2},{cy + 13} {cx + 2},{cy + 13} {cx + 6},{cy + 9}" fill="none"/>'
        yuz += daire(cx + 24, cy - 16, 5)
    return boyama(g(o, kal=0.6) + g(yuz, kal=1.0))


def cezanne_elmalar():
    """Elmalar ve Portakallar (Paul Cézanne, yaklaşık 1899) esinli yeniden çizim: kıvrımlı beyaz örtü üzerinde ayaklı
    meyve tabağı, çiçek desenli sürahi, tabakta ve örtüde elmalar ile portakallar; arkada desenli perde."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    perde = ('<path d="M24,50 L96,50 C90,90 100,120 86,160 L24,170 Z"/>'
             + ''.join(f'<path d="M{x},{y} c3,-6 9,-6 10,0 c-2,5 -8,6 -10,0 Z"/>' for x, y in ((36, 72), (60, 92), (40, 120), (70, 136), (48, 150))))
    masa = '<path d="M24,176 L186,160 L186,270 L24,270 Z"/>'
    ortu = ('<path d="M30,196 C60,180 90,186 120,176 C150,168 170,176 186,172 L186,270 L60,270 C50,240 40,220 30,196 Z"/>'
            '<path d="M70,200 C80,220 76,246 84,268 M120,184 C126,210 118,236 130,266 M160,180 C156,206 166,232 160,262" fill="none"/>')
    tabak = ('<path d="M120,156 L114,182 L142,182 L136,156 Z"/>'
             '<ellipse cx="128" cy="150" rx="34" ry="8"/>')
    surahi = ('<path d="M54,182 C44,170 46,140 56,128 L54,112 L76,112 L74,128 C84,140 86,170 76,182 Z"/>'
              '<path d="M76,124 C88,124 90,150 78,156" fill="none"/>'
              + ''.join(f'<path d="M{x},{y} c2,-4 6,-4 7,0 c-1,4 -5,4 -7,0 Z"/>' for x, y in ((58, 146), (66, 160), (60, 170))))
    meyve = (''.join(daire(x, y, r_) for x, y, r_ in ((112, 140, 9), (128, 136, 10), (144, 140, 9), (120, 128, 8), (138, 126, 8)))
             + ''.join(daire(x, y, r_) for x, y, r_ in ((96, 214, 10), (116, 222, 9), (150, 206, 10), (170, 230, 9), (76, 238, 9), (140, 248, 10))))
    saplar = ''.join(f'<path d="M{x},{y - r_} l1,-4" fill="none"/>' for x, y, r_ in ((128, 136, 10), (96, 214, 10), (150, 206, 10)))
    return boyama(g(o, kal=0.9) + g(perde, kal=0.8) + g(masa, kal=0.9) + g(ortu, kal=0.9)
                  + g(surahi + tabak, kal=1.0) + g(meyve + saplar, kal=1.0))


def cassatt_koltuk():
    """Mavi Koltukta Küçük Kız (Mary Cassatt, 1878) esinli yeniden çizim: geniş bir odada iri desenli koltuğa yayılmış
    sıkılmış bir kız çocuğu, yandaki koltukta uyuyan küçük köpek, arkada pencereler ve kanepeler."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    oda = ('<path d="M24,150 L186,128" fill="none"/>'
           '<rect x="104" y="62" width="30" height="50"/><rect x="146" y="58" width="30" height="48"/>'
           '<path d="M119,62 L119,112 M161,58 L161,106" fill="none"/>')
    arka = ('<path d="M112,150 C112,132 150,128 160,134 C176,128 186,134 186,140 L186,176 L114,180 Z"/>'
            '<path d="M120,180 L118,192 M180,176 L182,188" fill="none"/>')
    koltuk = ('<path d="M30,262 L28,200 C26,172 40,160 60,164 C76,152 100,156 104,176 L106,262 Z"/>'
              '<path d="M24,212 C20,196 36,190 42,204 L44,262 L28,262 Z"/>'
              '<path d="M104,206 C112,194 124,200 120,214 L116,262 L102,262 Z"/>'
              + ''.join(f'<path d="M{x},{y} c3,-5 8,-5 9,0 c-1,5 -7,5 -9,0 Z"/>' for x, y in ((46, 182), (72, 176), (92, 190), (54, 214), (84, 228), (64, 246))))
    kiz = ('<path d="M50,212 C52,196 66,188 80,194 C92,200 96,216 90,228 L56,230 Z"/>'
           '<path d="M62,228 L56,262 M84,226 L98,258" fill="none" stroke-width="3"/>'
           + daire(60, 188, 9) + '<path d="M50,184 C52,174 68,172 70,182" fill="none"/>'
           '<path d="M52,206 C40,200 36,190 40,184 M84,204 C96,196 104,198 108,204" fill="none" stroke-width="2.4"/>')
    kopek = ('<path d="M132,176 C130,166 146,162 152,168 C160,164 168,168 166,176 Z"/>'
             + daire(140, 166, 5) + '<path d="M136,162 l-2,-4 M144,162 l2,-4" fill="none"/>')
    return boyama(g(o, kal=0.9) + g(oda, kal=0.8) + g(arka, kal=0.9) + g(koltuk, kal=1.0) + g(kopek, kal=0.9) + g(kiz, kal=1.0))


def origami_tekne():
    """Origami tekne (kâğıttan gemi): dikdörtgen kâğıttan altı adım. İkiye katla; üst köşeleri ortaya indir; alt
    kenarları yukarı kıvır; şapkayı aç ve kare yap; alt köşeleri kaldır; iki yandan çekip tekneyi aç. Altta suda tekne."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    K_ = '#CFE3F5'
    a = []
    a.append(f'<rect x="32" y="74" width="36" height="28" fill="{K_}"/>' + katla('M32,88 L68,88'))
    a.append(f'<rect x="94" y="80" width="36" height="20" fill="{K_}"/>' + katla('M112,80 L94,94 M112,80 L130,94'))
    a.append(f'<path d="M156,100 L156,94 L174,78 L192,94 L192,100 Z" fill="{K_}"/>' + katla('M156,94 L192,94'))
    a.append(f'<path d="M32,198 L50,180 L68,198 L50,216 Z" fill="{K_}"/>' + katla('M32,198 L68,198'))
    a.append(f'<path d="M98,192 L112,178 L126,192 Z" fill="{K_}"/><path d="M98,192 L112,206 L126,192 Z" fill="#fff"/>')
    a.append(f'<path d="M152,196 L196,196 L186,208 L162,208 Z" fill="{K_}"/><path d="M174,196 L174,178 L184,196 Z" fill="{K_}"/>'
             '<path d="M154,214 c6,-4 12,-4 18,0 c6,4 12,4 18,0" fill="none" stroke="#3D7FE0"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    buyuk = ('<path d="M78,260 L132,260 L124,270 L86,270 Z"/><path d="M105,260 L105,248 L118,260 Z"/><path d="M105,260 L105,250 L94,260 Z"/>'
             '<path d="M64,273 c8,-3 16,-3 24,0 c8,3 16,3 24,0 c8,-3 16,-3 24,0 c8,3 16,3 16,0" fill="none"/>')
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + g(buyuk, kal=0.9))


def rulo_baykus():
    """Rulo baykuş: kâğıt havlu rulosuna sarılacak gövde şeridi (tüy deseni, göz yerleri) ile ayrı kesilecek iki kanat,
    iki göz ve gaga. Boya, kes, gövdeyi ruloya sar, parçaları yapıştır. Sağ altta bitmiş baykuş."""
    serit = '<rect x="26" y="56" width="158" height="64" rx="2"/>'
    for j in range(4):
        for k in range(10):
            x = 34 + k * 15 + (j % 2) * 7
            y = 72 + j * 12
            if x < 180:
                serit += f'<path d="M{x - 6},{y} C{x - 6},{y + 8} {x + 6},{y + 8} {x + 6},{y}" fill="none"/>'
    serit_kes = kesik('M24,54 L186,54 L186,122 L24,122 Z')
    parca = (''.join(daire(x, 150, 16) + daire(x, 150, 7) for x in (48, 90))
             + '<path d="M120,138 L136,138 L128,158 Z"/>'
             + '<path d="M150,136 C172,140 182,170 170,200 C160,190 150,166 150,136 Z"/>'
             + '<path d="M60,180 C38,184 28,214 40,244 C50,234 60,210 60,180 Z"/>'
             + '<path d="M90,190 L96,176 L102,190 Z M114,190 L120,176 L126,190 Z"/>')
    parca += ''.join(f'<path d="M{158 + k * 3},{152 + k * 12} c4,2 6,6 4,10" fill="none"/>' for k in range(3))
    parca_kes = (''.join(kesik(f'M{x - 19},150 A19,19 0 1 0 {x + 19},150 A19,19 0 1 0 {x - 19},150') for x in (48, 90))
                 + kesik('M116,135 L140,135 L128,162 Z')
                 + kesik('M147,132 C176,136 188,172 172,206 C156,194 146,166 147,132 Z')
                 + kesik('M63,176 C34,180 22,216 38,250 C54,238 64,210 63,176 Z')
                 + kesik('M86,193 L96,170 L106,193 Z M110,193 L120,170 L130,193 Z'))
    bitmis = ('<rect x="130" y="216" width="36" height="52" rx="4"/>'
              + daire(141, 230, 7) + daire(155, 230, 7) + daire(141, 230, 2.6, ' fill="#222"') + daire(155, 230, 2.6, ' fill="#222"')
              + '<path d="M145,238 L151,238 L148,244 Z"/><path d="M130,224 L134,212 L138,218 M166,224 L162,212 L158,218" fill="none"/>'
              + '<path d="M130,236 C122,244 124,256 130,260 M166,236 C174,244 172,256 166,260" fill="none"/>')
    return kes_kagit(g(serit + parca, kal=0.9) + serit_kes + parca_kes + S._ok(112, 240, 6) + g(bitmis, kal=0.9))



# ================= Parti 25 (28 Ara 2026) =================

def shippo():
    """Shippo deseni (Japonya): üst üste binen eşit daireler dört yapraklı çiçeklere benzeyen bir ağ oluşturur.
    Adı "yedi hazine" demektir; uyum ve bolluğu anlatır. Daire merkezlerinde küçük çiçek düğmeleri."""
    o = '<rect x="24" y="52" width="162" height="218"/>'
    R = 27
    xs = [24 + i * R for i in range(7)]
    ys = [52 + j * 27.25 for j in range(9)]
    ag = ''.join(daire(x, y, R) for x in xs for y in ys)
    ag = f'<clipPath id="shippo-kirp"><rect x="24" y="52" width="162" height="218"/></clipPath><g clip-path="url(#shippo-kirp)">{ag}</g>'
    dugme = ''
    for i, x in enumerate(xs[1:-1]):
        for j, y in enumerate(ys[1:-1]):
            if (i + j) % 2 == 0:
                dugme += daire(x, y, 5) + ''.join(daire(x + 7 * math.cos(math.radians(a)), y + 7 * math.sin(math.radians(a)), 2.4) for a in (45, 135, 225, 315))
            else:
                dugme += daire(x, y, 3)
    return boyama(g(o, kal=1.0) + g(ag, kal=0.9, dolgu='none') + g(dugme, kal=0.8))


def _burgu(x0, x1, cy, A, per, gen=7.0):
    """İki iplikli Kelt örgüsü bandı: iki şerit sinüs gibi dolaşır, kesişmelerde sırayla biri üstten biri alttan geçer."""
    n = 120
    def yol_(isaret, a, b):
        pts = []
        for k in range(n + 1):
            x = a + (b - a) * k / n
            pts.append((x, cy + isaret * A * math.sin((x - x0) * math.pi / per)))
        return 'M' + ' L'.join(f'{f(px)},{f(py)}' for px, py in pts)
    def serit(d):
        return (f'<path d="{d}" fill="none" stroke-width="{gen}" stroke-linecap="butt"/>'
                f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{f(gen - 2.4)}" stroke-linecap="butt"/>')
    s = serit(yol_(1, x0, x1)) + serit(yol_(-1, x0, x1))
    k = 1
    while x0 + k * per < x1 - 1:
        xc = x0 + k * per
        s += serit(yol_(1 if k % 2 else -1, xc - per * 0.3, xc + per * 0.3))
        k += 1
    goz = ''.join(daire(x0 + (k + 0.5) * per, cy, 2.6) for k in range(int((x1 - x0) / per)))
    return s + goz


def kelt_dugumu():
    """Kelt düğüm işi (İrlanda, İskoçya, Galler): birbirinin bir üstünden bir altından geçen şeritler sonsuz bir örgü
    oluşturur. Eski el yazması kitaplarda, taş oymalarda ve takılarda görülür. Beş örgü bandı, aralarında düz şeritler."""
    o = '<rect x="24" y="52" width="162" height="218" rx="4"/>'
    ara = ''.join(f'<rect x="24" y="{y}" width="162" height="6"/>' for y in (92, 136, 180, 224))
    b = (_burgu(30, 180, 72, 12, 25) + _burgu(30, 180, 114, 15, 30, 8) + _burgu(30, 180, 158, 12, 18.75)
         + _burgu(30, 180, 202, 15, 30, 8) + _burgu(30, 180, 247, 12, 25))
    return boyama(g(o + ara, kal=1.0) + g(b, kal=1.0))


def tarama_ile_renk():
    """Tarama ile renk: renkli kalemle sık çizgiler çekerek boyamak. Üstte örnekler: tek yönlü tarama, çapraz tarama,
    iki rengi üst üste tarayarak yeni renk (mavi + sarı = yeşil). Altta taranacak üç kare ve üç büyük şekil."""
    def tara(x, y, w, h, renk, aci, ara=3.2):
        s = ''
        if aci == 0:
            s += ''.join(f'<path d="M{f(x + 1)},{f(y + k)} L{f(x + w - 1)},{f(y + k)}"/>' for k in _sira(2, h - 1, ara))
        elif aci == 90:
            s += ''.join(f'<path d="M{f(x + k)},{f(y + 1)} L{f(x + k)},{f(y + h - 1)}"/>' for k in _sira(2, w - 1, ara))
        else:
            for k in _sira(-h, w, ara):
                x1, y1, x2, y2 = x + k, y + h, x + k + h, y
                if x1 < x:
                    y1 -= (x - x1); x1 = x
                if x2 > x + w:
                    y2 += (x2 - x - w); x2 = x + w
                if y1 > y and y2 < y + h and x1 < x2:
                    s += f'<path d="M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}"/>'
        return f'<g stroke="{renk}" stroke-width="0.7" fill="none">{s}</g>'
    orn = ''
    for i, (r1, a1, r2, a2) in enumerate(((KIRMIZI, 45, None, 0), (MAVI, 0, MAVI, 90), (MAVI, 0, SARI, 90), (KIRMIZI, 45, SARI, 0))):
        x = 30 + i * 40
        orn += tara(x, 58, 32, 32, r1, a1)
        if r2:
            orn += tara(x, 58, 32, 32, r2, a2)
        orn += f'<rect x="{x}" y="58" width="32" height="32" fill="none"/>'
    kare = ''.join(f'<rect x="{30 + i * 54}" y="104" width="42" height="42" rx="2"/>' for i in range(3))
    sekil = ('<path d="M30,210 C46,176 92,176 108,210 C92,244 46,244 30,210 Z M108,210 L128,188 L128,232 Z"/>'
             + daire(52, 204, 4)
             + '<path d="M150,164 C176,176 184,212 170,252 C142,238 132,196 150,164 Z"/>'
             + '<path d="M150,164 C156,200 162,226 170,252" fill="none"/>')
    return boyama(g(orn, kal=0.6) + g(kare + sekil, kal=1.0))


def _sira(a, b, adim):
    out = []
    x = a
    while x <= b:
        out.append(x)
        x += adim
    return out


def zemin_ve_figur():
    """Açık ve koyu zıtlığı: açık bir şekil koyu zeminde, koyu bir şekil açık zeminde daha iyi görünür.
    Üstte iki renkli örnek (yıldız); altta dört çerçeve: her birinde bir şekil (balık, ağaç, ev, ay) var,
    çocuk birinde şekli koyu zemini açık, ötekinde tersini boyar."""
    yildiz = lambda cx, cy, R, r_: 'M' + ' L'.join(f'{f(cx + (R if k % 2 == 0 else r_) * math.sin(math.pi * k / 5))},{f(cy - (R if k % 2 == 0 else r_) * math.cos(math.pi * k / 5))}' for k in range(10)) + ' Z'
    orn = (f'<rect x="34" y="58" width="66" height="50" fill="#1E3A6E"/><path d="{yildiz(67, 84, 20, 8)}" fill="{SARI}"/>'
           f'<rect x="110" y="58" width="66" height="50" fill="#FFF3C4"/><path d="{yildiz(143, 84, 20, 8)}" fill="#1E3A6E"/>')
    cer = ''
    sek = ''
    for i, (x, y) in enumerate(((30, 122), (110, 122), (30, 198), (110, 198))):
        cer += f'<rect x="{x}" y="{y}" width="70" height="66" rx="3"/>'
        cx, cy = x + 35, y + 33
        if i == 0:
            sek += f'<path d="M{cx - 24},{cy} C{cx - 10},{cy - 18} {cx + 10},{cy - 18} {cx + 18},{cy} C{cx + 10},{cy + 18} {cx - 10},{cy + 18} {cx - 24},{cy} Z M{cx + 18},{cy} L{cx + 28},{cy - 12} L{cx + 28},{cy + 12} Z"/>' + daire(cx - 12, cy - 3, 2.5, ' fill="#222"')
        elif i == 1:
            sek += f'<rect x="{cx - 4}" y="{cy + 6}" width="8" height="22"/>' + daire(cx, cy - 6, 18)
        elif i == 2:
            sek += f'<path d="M{cx - 20},{cy + 26} L{cx - 20},{cy - 2} L{cx},{cy - 22} L{cx + 20},{cy - 2} L{cx + 20},{cy + 26} Z"/><rect x="{cx - 6}" y="{cy + 8}" width="12" height="18"/>'
        else:
            sek += f'<path d="M{cx + 6},{cy - 24} C{cx - 20},{cy - 18} {cx - 20},{cy + 18} {cx + 6},{cy + 24} C{cx - 6},{cy + 12} {cx - 6},{cy - 12} {cx + 6},{cy - 24} Z"/>'
    return boyama(g(orn, kal=0.7) + g(cer, kal=1.0) + g(sek, kal=1.0))


def van_gogh_susen():
    """Süsenler (Vincent van Gogh, 1889) esinli yeniden çizim: kılıç gibi uzun yapraklar arasında mavi-mor süsen
    çiçekleri, aralarında tek beyaz süsen; arkada turuncu çiçekler, önde kırmızı toprak."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    toprak = '<path d="M24,234 C60,226 100,240 140,230 C160,226 176,232 186,228 L186,270 L24,270 Z"/>'
    arka = ''.join(daire(x, y, 7) + daire(x, y, 2.5) for x, y in ((150, 66), (170, 78), (136, 84), (176, 102), (156, 96)))
    yap = ''
    for x, aci, boy in ((34, -18, 120), (46, -6, 140), (58, 10, 110), (74, -12, 150), (88, 8, 130), (102, -4, 120),
                        (116, 14, 140), (128, -10, 110), (142, 6, 130), (158, 18, 100), (170, -8, 90)):
        a = math.radians(aci)
        tx, ty = x + boy * math.sin(a), 250 - boy * math.cos(a)
        yap += f'<path d="M{x - 4},252 Q{f((x + tx) / 2 - 6)},{f((250 + ty) / 2)} {f(tx)},{f(ty)} Q{f((x + tx) / 2 + 6)},{f((250 + ty) / 2)} {x + 4},252 Z"/>'
    def susen(cx, cy, s=1.0):
        return g_(cx, cy, s, '<path d="M0,0 C-14,2 -20,14 -12,22 C-6,16 -2,8 0,0 Z"/>'
                  '<path d="M0,0 C14,2 20,14 12,22 C6,16 2,8 0,0 Z"/>'
                  '<path d="M0,0 C-4,10 -2,22 0,26 C2,22 4,10 0,0 Z"/>'
                  '<path d="M0,0 C-8,-6 -8,-18 0,-22 C8,-18 8,-6 0,0 Z"/>'
                  '<path d="M0,0 C-10,-4 -16,-12 -12,-18 C-6,-14 -2,-8 0,0 Z"/>'
                  '<path d="M0,0 C10,-4 16,-12 12,-18 C6,-14 2,-8 0,0 Z"/>')
    cic = ''.join(susen(x, y, s) for x, y, s in ((50, 128, 1.0), (80, 104, 1.1), (110, 140, 1.0), (140, 116, 1.05),
                                                  (66, 172, 0.95), (124, 182, 0.9), (166, 150, 0.9)))
    kirp = '<clipPath id="susen-kirp"><rect x="24" y="50" width="162" height="220"/></clipPath>'
    return boyama(g(o, kal=0.9) + g(arka, kal=0.8) + g(toprak, kal=0.9) + kirp
                  + f'<g clip-path="url(#susen-kirp)">' + g(yap, kal=0.9) + '</g>' + g(cic, kal=1.0))


def g_(x, y, s, ic):
    return f'<g transform="translate({f(x)} {f(y)}) scale({s})">{ic}</g>'


def degas_dansci():
    """Mavi Dansçılar (Edgar Degas, yaklaşık 1897) esinli yeniden çizim: sahne arkasında kostümlerini düzelten üç
    balerin; kabarık tütüler, kaldırılmış kollar, saçlarda çiçekler; arkada boyalı sahne dekoru."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    dekor = ('<path d="M24,50 C50,90 40,130 24,150 Z"/><path d="M186,50 C160,80 170,120 186,140 Z"/>'
             '<path d="M70,50 C80,70 110,72 130,50 Z"/>')
    dans = ''
    for cx, cy, s, el in ((62, 150, 1.0, 1), (110, 136, 1.1, -1), (156, 156, 0.95, 1)):
        ic = ('<path d="M-9,40 L-11,80 L-17,84 L-7,84 L-5,40 Z M9,40 L11,80 L17,84 L7,84 L5,40 Z"/>'
              '<path d="M-11,28 L-10,6 C-10,-2 10,-2 10,6 L11,28 Z"/>'
              '<path d="M-32,40 C-30,20 30,20 32,40 C22,48 -22,48 -32,40 Z"/>'
              '<path d="M-24,36 C-12,30 12,30 24,36" fill="none"/>'
              '<rect x="-4" y="-14" width="8" height="10"/>'
              '<ellipse cx="0" cy="-24" rx="10" ry="12"/>'
              '<path d="M-10,-30 C-8,-40 8,-40 10,-30 C6,-34 -6,-34 -10,-30 Z"/>'
              + daire(-9, -32, 3) + daire(-4, -36, 2.4)
              + f'<path d="M-12,4 C-24,-6 -26,-24 {-14 * el},-38" fill="none" stroke-width="5"/>'
              + f'<path d="M-12,4 C-24,-6 -26,-24 {-14 * el},-38" fill="none" stroke="#fff" stroke-width="2.6"/>'
              + '<path d="M12,4 C24,10 26,22 16,30" fill="none" stroke-width="5"/>'
              + '<path d="M12,4 C24,10 26,22 16,30" fill="none" stroke="#fff" stroke-width="2.6"/>')
        dans += g_(cx, cy, s, ic)
    zemin = '<path d="M24,236 L186,226 L186,270 L24,270 Z"/>'
    return boyama(g(o, kal=0.9) + g(dekor, kal=0.8) + g(zemin, kal=0.9) + g(dans, kal=1.0))


def kagit_yelpaze():
    """Kâğıt yelpaze: üstteki uzun şeridi boya, kes ve mavi çizgilerden bir öne bir arkaya katla (akordeon). Altını
    sıkıştırıp bantla, üstü yelpaze gibi açılır. Küçük resimler adımları, sağ altta açılmış yelpaze."""
    serit = '<rect x="26" y="58" width="158" height="96" rx="1"/>'
    for k in range(16):
        x = 26 + k * 9.875
        m = k % 4
        if m == 0:
            serit += ''.join(daire(x + 4.9, 70 + j * 14, 2.6) for j in range(6))
        elif m == 1:
            serit += f'<path d="M{f(x + 1)},{64} ' + ' '.join(f'L{f(x + (8.8 if j % 2 else 1))},{64 + j * 8}' for j in range(1, 12)) + '" fill="none"/>'
        elif m == 2:
            serit += ''.join(f'<path d="M{f(x + 4.9)},{66 + j * 15} l4,5 l-4,5 l-4,-5 Z"/>' for j in range(6))
        else:
            serit += ''.join(f'<rect x="{f(x + 2)}" y="{70 + j * 14}" width="6" height="6"/>' for j in range(6))
    kat = ''.join(katla(f'M{f(26 + k * 9.875)},58 L{f(26 + k * 9.875)},154') for k in range(1, 16))
    kes = kesik('M24,56 L186,56 L186,156 L24,156 Z')
    sema = ('<rect x="30" y="176" width="34" height="22" fill="#F7D9A8"/>'
            + ''.join(f'<path d="M{34 + k * 4},176 L{34 + k * 4},198" fill="none" stroke="#3D7FE0" stroke-width="0.5"/>' for k in range(8))
            + '<path d="M84,176 L90,198 L96,176 L102,198 L108,176" fill="#F7D9A8"/>'
            + '<path d="M126,198 L130,176 L134,198 L138,176 L142,198 Z" fill="#F7D9A8"/><rect x="127" y="192" width="14" height="5" fill="#ccc"/>')
    oklar = S._ok(72, 187, 5) + S._ok(116, 187, 5)
    bitmis = ('<path d="M120,262 L70,222 C90,200 150,200 170,222 Z"/>'
              + ''.join(f'<path d="M120,262 L{f(120 + 52 * math.cos(math.radians(a)))},{f(262 - 52 * math.sin(math.radians(a)))}" fill="none"/>' for a in range(45, 140, 9))
              + '<rect x="114" y="254" width="12" height="16" rx="2"/>')
    return kes_kagit(g(serit, kal=0.9) + kat + kes + g(sema, kal=0.6) + oklar + S._ok(66, 244, 6) + g(bitmis, kal=0.9))


def kagit_halka_zincir():
    """Kâğıt halka zincir: on iki şeridi farklı desenlerle boya, kesik çizgilerden kes. İlk şeridi halka yapıp
    yapıştır, sonrakini içinden geçirip kapat; böyle devam edince renkli bir süs zinciri olur."""
    s = ''
    kes = ''
    for k in range(12):
        sut, sat = k % 2, k // 2
        x, y = 26 + sut * 82, 56 + sat * 22
        s += f'<rect x="{x}" y="{y}" width="76" height="14" rx="1"/>'
        m = k % 4
        if m == 0:
            s += ''.join(daire(x + 7 + j * 9, y + 7, 2.4) for j in range(8))
        elif m == 1:
            s += f'<path d="M{x},{y + 7} ' + ' '.join(f'C{x + j * 12 + 3},{y + (1 if j % 2 else 13)} {x + j * 12 + 9},{y + (1 if j % 2 else 13)} {x + (j + 1) * 12},{y + 7}' for j in range(6)) + '" fill="none"/>'
        elif m == 2:
            s += ''.join(f'<path d="M{x + 4 + j * 9},{y + 11} L{x + 8.5 + j * 9},{y + 3} L{x + 13 + j * 9},{y + 11} Z"/>' for j in range(8))
        else:
            s += ''.join(f'<rect x="{x + 3 + j * 9.5}" y="{y + 3}" width="5" height="8"/>' for j in range(8))
        kes += kesik(f'M{x - 2},{y - 2} L{x + 78},{y - 2} L{x + 78},{y + 16} L{x - 2},{y + 16} Z')
    sema = ('<ellipse cx="44" cy="208" rx="12" ry="16" fill="none" stroke="#E5484D" stroke-width="3.4"/>'
            '<ellipse cx="80" cy="208" rx="12" ry="16" fill="none" stroke="#3D7FE0" stroke-width="3.4"/>'
            '<path d="M70,196 C66,208 66,212 70,220" fill="none" stroke="#E5484D" stroke-width="3.4"/>')
    zincir = ''
    for k in range(6):
        cx = 108 + k * 14
        cy = 236 + (6 if k % 2 else -6)
        if k % 2 == 0:
            zincir += f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="13" fill="none" stroke-width="4.4"/><ellipse cx="{cx}" cy="{cy}" rx="9" ry="13" fill="none" stroke="#fff" stroke-width="2"/>'
        else:
            zincir += f'<ellipse cx="{cx}" cy="{cy}" rx="13" ry="9" fill="none" stroke-width="4.4"/><ellipse cx="{cx}" cy="{cy}" rx="13" ry="9" fill="none" stroke="#fff" stroke-width="2"/>'
    return kes_kagit(g(s, kal=0.9) + kes + g(sema, kal=0.6) + S._ok(100, 208, 6) + g(zincir, kal=0.9))



# ================= Parti 26 (29 Ara 2026) =================

def _basamakli_baklava(cx, cy, w, h, adim=4.0):
    """Kenarları basamak basamak (ikat iplik izi gibi) bir baklava."""
    pts = []
    n = max(3, int(h / adim))
    for k in range(n + 1):  # üst sağ kenar
        t = k / n
        pts.append((cx + w * t, cy - h + h * t))
        if k < n:
            pts.append((cx + w * (t + 0.5 / n) + 1.4, cy - h + h * t))
    for k in range(n + 1):  # alt sağ
        t = k / n
        pts.append((cx + w - w * t, cy + h * t))
        if k < n:
            pts.append((cx + w - w * (t + 0.5 / n) + 1.4, cy + h * (t + 1 / n)))
    for k in range(n + 1):  # alt sol
        t = k / n
        pts.append((cx - w * t, cy + h - h * t))
        if k < n:
            pts.append((cx - w * (t + 0.5 / n) - 1.4, cy + h - h * t))
    for k in range(n + 1):  # üst sol
        t = k / n
        pts.append((cx - w + w * t, cy - h * t))
        if k < n:
            pts.append((cx - w + w * (t + 0.5 / n) - 1.4, cy - h * (t + 1 / n)))
    return poly(pts)


def ikat():
    """İkat (Orta Asya, Endonezya, Hindistan): iplikler dokunmadan önce bağlanıp boyandığı için motiflerin kenarı
    basamaklı ve hafif dağınık görünür. Üç sütun büyük baklava, içlerinde iç içe baklava ve nokta; aralarda
    ok biçimli küçük motiflerle şeritler."""
    o = '<rect x="24" y="52" width="162" height="218"/>'
    ara = ''.join(f'<rect x="{x}" y="52" width="10" height="218"/>' for x in (71, 129))
    ok = ''.join(f'<path d="M{x + 5},{y} l4,5 l-4,-2 l-4,2 Z"/>' for x in (71, 129) for y in range(58, 266, 12))
    mot = ''
    for cx in (47.5, 105, 162.5):
        for j in range(4):
            cy = 79 + j * 54.5
            mot += _basamakli_baklava(cx, cy, 21, 25)
            mot += _basamakli_baklava(cx, cy, 12, 15, 3.5)
            mot += daire(cx, cy, 4)
    return boyama(g(o, kal=1.0) + g(ara, kal=0.9) + g(ok, kal=0.7) + g(mot, kal=0.9))


def suzani():
    """Suzani (Özbekistan, Tacikistan): pamuklu kumaşa ipek iplikle işlenen büyük yuvarlak çiçek madalyonları ve
    kıvrık dallar. Ortada güneş gibi büyük madalyon, köşelerde dört küçük madalyon, aralarda yapraklı dallar,
    çevrede küçük çiçekli kenar."""
    o = '<rect x="24" y="52" width="162" height="218"/><rect x="32" y="60" width="146" height="202"/>'
    kenar = ''.join(daire(x, 56, 2.4) for x in range(30, 184, 8)) + ''.join(daire(x, 266, 2.4) for x in range(30, 184, 8))
    kenar += ''.join(daire(28, y, 2.4) for y in range(64, 262, 8)) + ''.join(daire(182, y, 2.4) for y in range(64, 262, 8))

    def madalyon(cx, cy, R):
        s = ''.join(yaprak(cx, cy, R * 0.62, R * 1.12, a, R * 0.16) for a in range(0, 360, 30))
        s += daire(cx, cy, R * 0.62) + daire(cx, cy, R * 0.42)
        s += ''.join(daire(*kutup(cx, cy, R * 0.52, a), R * 0.07) for a in range(15, 360, 30))
        s += daire(cx, cy, R * 0.18)
        return s
    dal = ''
    for (x1, y1), (x2, y2) in (((105, 161), (60, 92)), ((105, 161), (150, 92)), ((105, 161), (60, 230)), ((105, 161), (150, 230))):
        mx, my = (x1 + x2) / 2 + (12 if x2 < x1 else -12), (y1 + y2) / 2
        dal += f'<path d="M{x1},{y1} Q{f(mx)},{f(my)} {x2},{y2}" fill="none"/>'
        for t in (0.35, 0.6):
            px, py = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2
            dal += yaprak(px, py, 0, 11, -60 if x2 > x1 else -120, 3.2) + yaprak(px, py, 0, 11, 60 if x2 > x1 else 120, 3.2)
    mad = madalyon(105, 161, 34) + ''.join(madalyon(x, y, 15) for x, y in ((56, 88), (154, 88), (56, 234), (154, 234)))
    cic = ''.join(daire(x, y, 5) + daire(x, y, 1.8) for x, y in ((105, 82), (105, 240), (44, 161), (166, 161)))
    return boyama(g(o, kal=1.0) + g(kenar, kal=0.7) + g(dal, kal=0.9) + g(mad, kal=0.9) + g(cic, kal=0.8))


def mozaik_renkler():
    """Mozaik renkler: resim küçük karelerle (taşlarla) yapılır. Üstte örnek: balığın içindeki kareler sıcak
    renklerle, dışındaki kareler mavi tonlarıyla. Altta karelere bölünmüş alanda büyük bir balık çizgisi:
    çocuk balığın içini ve dışını farklı renk gruplarıyla boyar."""
    orn = ''
    renkler = (TURUNCU, SARI, KIRMIZI, SARI, TURUNCU, '#9CC9F5', MAVI, '#9CC9F5', '#5FB3B3', MAVI)
    for i, rk in enumerate(renkler):
        orn += f'<rect x="{30 + i * 15.4}" y="58" width="13" height="13" rx="1" fill="{rk}"/>'
    orn += '<path d="M101,54 L101,75" fill="none" stroke="#999" stroke-dasharray="1.5 1.2"/>'
    kare = ''
    a = 8.0
    for i in range(20):
        for j in range(20):
            x, y = 25 + i * a, 90 + j * a
            if y + a <= 271:
                kare += f'<rect x="{f(x)}" y="{f(y)}" width="{f(a - 1.2)}" height="{f(a - 1.2)}" rx="0.6"/>'
    balik = ('<path d="M40,180 C64,128 124,122 150,176 C124,232 64,226 40,180 Z" fill="none" stroke-width="2.4"/>'
             '<path d="M150,176 L182,148 L178,176 L182,206 Z" fill="none" stroke-width="2.4"/>'
             '<circle cx="66" cy="172" r="6" fill="none" stroke-width="2.4"/>')
    return boyama(g(orn, kal=0.5) + g(kare, kal=0.45) + g(balik, kal=2.4, dolgu='none'))


def renk_gecisi():
    """İki renk geçişi: bir renkten öbürüne yavaş yavaş geçmek. Üstte örnek şerit (sarıdan kırmızıya sekiz adım).
    Ortada uçlarında renk noktaları olan üç boş şerit; altta damarlarıyla şeritlere bölünmüş büyük bir sonbahar
    yaprağı: sapı yeşil, ucu kırmızı, aradaki dilimler ara renkler."""
    def kar(c1, c2, t):
        a = [int(c1[k:k + 2], 16) for k in (1, 3, 5)]
        b = [int(c2[k:k + 2], 16) for k in (1, 3, 5)]
        return '#' + ''.join(f'{int(a[k] + (b[k] - a[k]) * t):02X}' for k in range(3))
    orn = ''.join(f'<rect x="{30 + i * 18.75}" y="58" width="18.75" height="16" fill="{kar(SARI, KIRMIZI, i / 7)}" stroke="none"/>' for i in range(8))
    orn += '<rect x="30" y="58" width="150" height="16" fill="none"/>'
    serit = ''
    nokta = ''
    for j, (c1, c2) in enumerate(((MAVI, YESIL), (SARI, KIRMIZI), (KIRMIZI, MAVI))):
        y = 86 + j * 21
        serit += f'<rect x="46" y="{y}" width="118" height="14" rx="2"/>' + ''.join(f'<path d="M{46 + k * 14.75},{y} L{46 + k * 14.75},{y + 14}" fill="none"/>' for k in range(1, 8))
        nokta += daire(36, y + 7, 5, f' fill="{c1}"') + daire(174, y + 7, 5, f' fill="{c2}"')
    yap = '<path d="M105,152 C140,170 160,206 148,236 C138,256 118,262 105,262 C92,262 72,256 62,236 C50,206 70,170 105,152 Z"/>'
    damar = ('<path d="M105,272 L105,154" fill="none"/>'
             + ''.join(f'<path d="M105,{y} C{105 - w * 0.5},{y - 6} {105 - w * 0.8},{y - 14} {105 - w},{y - 22} M105,{y} C{105 + w * 0.5},{y - 6} {105 + w * 0.8},{y - 14} {105 + w},{y - 22}" fill="none"/>'
                       for y, w in ((252, 30), (230, 30), (208, 24), (188, 14))))
    nokta += daire(114, 270, 4.5, f' fill="{YESIL}"') + daire(105, 150, 3.5, f' fill="{KIRMIZI}"')
    return boyama(g(orn, kal=0.6) + g(serit + yap, kal=1.0) + g(damar, kal=0.8) + g(nokta, kal=0.6))


def monet_saman():
    """Saman Yığınları (Claude Monet, 1890–91) esinli yeniden çizim: alçak güneşli bir tarlada iki büyük konik
    saman yığını ve uzun gölgeleri; arkada ağaç sırası, evler ve tepeler."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    tepe = '<path d="M24,140 C60,120 100,132 130,122 C156,114 176,124 186,120 L186,160 L24,160 Z"/>'
    agac = ''.join(f'<ellipse cx="{x}" cy="{150 - (x % 3) * 2}" rx="9" ry="12"/>' for x in range(36, 180, 14))
    ev = ('<path d="M120,160 L120,146 L130,138 L140,146 L140,160 Z"/><path d="M146,160 L146,148 L154,142 L162,148 L162,160 Z"/>')
    tarla = '<path d="M24,160 L186,160 L186,270 L24,270 Z"/>' + ''.join(f'<path d="M24,{y} C80,{y - 4} 130,{y + 4} 186,{y - 2}" fill="none"/>' for y in (184, 214, 248))
    gunes = daire(160, 82, 12)
    golge = '<path d="M92,236 L170,246 L160,256 L84,248 Z"/><path d="M44,212 L82,216 L78,222 L42,220 Z"/>'

    def yigin(x, y, w, h):
        return (f'<path d="M{x - w},{y} L{x - w},{y - h * 0.5} C{x - w},{y - h * 0.62} {x - w * 0.4},{y - h} {x},{y - h} '
                f'C{x + w * 0.4},{y - h} {x + w},{y - h * 0.62} {x + w},{y - h * 0.5} L{x + w},{y} '
                f'C{x + w * 0.5},{y + 6} {x - w * 0.5},{y + 6} {x - w},{y} Z"/>'
                f'<path d="M{x - w},{y - h * 0.5} C{x - w * 0.5},{y - h * 0.42} {x + w * 0.5},{y - h * 0.42} {x + w},{y - h * 0.5}" fill="none"/>'
                f'<path d="M{x - 2},{y - h} C{x},{y - h - 6} {x + 2},{y - h - 6} {x + 4},{y - h}" fill="none"/>')
    return boyama(g(o, kal=0.9) + g(gunes + tepe, kal=0.8) + g(agac + ev, kal=0.8) + g(tarla, kal=0.8)
                  + g(golge, kal=0.7) + g(yigin(92, 232, 30, 76) + yigin(52, 212, 18, 44), kal=1.0))


def homer_ruzgar():
    """Rüzgârı Arkaya Almak (Winslow Homer, 1873–76) esinli yeniden çizim: dalgalı denizde yana yatmış küçük bir
    yelkenli; içinde dümende bir adam ve üç çocuk; büyük yelken, uzakta bir yelkenli gemi ve bulutlar."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    bulut = '<path d="M30,96 C34,80 54,78 62,88 C70,76 92,80 92,94 C100,96 98,108 88,108 L36,108 C26,108 24,98 30,96 Z"/>'
    uzak = '<path d="M150,176 L176,176 L172,182 L154,182 Z"/><path d="M163,176 L163,140 L176,172 Z"/><path d="M161,176 L161,146 L150,172 Z"/>'
    deniz = ('<path d="M24,184 C40,178 56,190 72,184 C88,178 104,190 120,184 C136,178 152,190 168,184 C176,181 182,184 186,184 L186,270 L24,270 Z"/>'
             + ''.join(f'<path d="M{x},{y} q6,-5 12,0 q6,5 12,0" fill="none"/>' for x, y in ((34, 238), (130, 250), (150, 214), (40, 262), (96, 262))))
    yelken = ('<path d="M96,206 L104,66 L170,150 C150,176 124,196 96,206 Z"/>'
              '<path d="M104,66 L96,212 M96,206 L170,150" fill="none" stroke-width="2"/>')
    tekne = '<path d="M30,210 C60,224 130,224 168,196 L160,224 C120,246 66,246 40,232 Z"/><path d="M40,224 C80,234 130,230 162,212" fill="none"/>'
    kisi = ''
    for x, y, s in ((52, 206, 1.0), (72, 210, 0.9), (124, 208, 0.9), (142, 200, 0.85)):
        kisi += g_(x, y, s, '<path d="M-8,10 L-6,-8 C-4,-14 4,-14 6,-8 L8,10 Z"/><circle cx="0" cy="-18" r="6"/>'
                   '<path d="M-9,-21 L9,-21 L6,-26 L-6,-26 Z"/>')
    return boyama(g(o, kal=0.9) + g(bulut + uzak, kal=0.8) + g(deniz, kal=0.9) + g(yelken, kal=1.0) + g(kisi, kal=0.9) + g(tekne, kal=1.0))


def kagit_helikopter():
    """Kâğıt helikopter: uzun şeridi boya, kesik çizgilerden kes. Üstteki iki kanadı birini öne birini arkaya
    katla, yanları içe katla, altını yukarı katlayıp ataşla tuttur. Yüksekten bırakınca döne döne iner."""
    serit = '<rect x="66" y="56" width="76" height="196" rx="1"/>'
    desen = ''.join(daire(x, y, 3) for x in (76, 92) for y in range(66, 136, 12))
    desen += ''.join(f'<path d="M{108 + k * 4},62 L{108 + k * 4},136" fill="none"/>' for k in range(8))
    desen += ''.join(f'<path d="M{x},{y} l3,6 l-6,0 Z"/>' for x in (104,) for y in range(176, 232, 12))
    kes = kesik('M64,54 L144,54 L144,254 L64,254 Z') + kesik('M104,56 L104,140') + kesik('M66,160 L84,160') + kesik('M142,160 L124,160')
    kat = katla('M66,140 L142,140') + katla('M84,160 L84,252') + katla('M124,160 L124,252') + katla('M84,230 L124,230')
    ornek = ('<path d="M162,92 L162,132 L174,132 L174,92 Z" fill="#F7D9A8"/>'
             '<path d="M162,92 L142,80 L142,86 L162,98 Z" fill="#CFE0FA"/><path d="M174,92 L194,80 L194,86 L174,98 Z" fill="#CFE0FA"/>'
             '<rect x="164" y="126" width="8" height="10" rx="2" fill="#ccc"/>'
             '<path d="M140,70 C150,62 170,62 180,68" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>'
             '<path d="M196,74 C190,66 182,64 176,66" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>')
    ata = '<path d="M98,248 L98,268 C98,274 110,274 110,268 L110,252 C110,248 104,248 104,252 L104,264" fill="none" stroke="#777" stroke-width="1"/>'
    return kes_kagit(g(serit, kal=0.9) + g(desen, kal=0.7) + kes + kat + g(ornek, kal=0.6) + S._ok(152, 112, 5) + ata)


def taumatrop():
    """Dönen resim diski (taumatrop): iki daireyi boya ve kes. Birinde balık, öbüründe boş fanus var. Sırt sırta
    yapıştır, iki yandaki deliklerden ip geçir. İpleri çevirip çekince disk hızla döner ve balık fanusun içinde
    görünür."""
    s = ''
    kes = ''
    for cx in (60, 150):
        s += daire(cx, 112, 38)
        kes += kesik(f'M{cx - 40},112 A40,40 0 1,1 {cx + 40},112 A40,40 0 1,1 {cx - 40},112 Z')
        s += daire(cx - 32, 112, 2.2) + daire(cx + 32, 112, 2.2)
    balik = ('<path d="M38,112 C46,98 66,96 76,110 C66,126 46,126 38,112 Z"/><path d="M76,110 L88,100 L86,112 L88,124 Z"/>'
             + daire(50, 108, 2.5, ' fill="#222"') + '<path d="M58,104 C60,108 60,114 58,118" fill="none"/>')
    fanus = ('<path d="M132,92 L168,92 L164,98 C178,108 178,128 164,138 L136,138 C122,128 122,108 136,98 Z"/>'
             '<path d="M128,120 C140,116 160,124 172,120" fill="none"/>'
             '<path d="M140,138 C140,132 146,130 146,138 M154,138 C154,128 160,126 160,138" fill="none"/>')
    sema = ('<circle cx="62" cy="200" r="18" fill="#F7D9A8"/><path d="M44,200 L20,186 M44,200 L20,214 M80,200 L104,186 M80,200 L104,214" '
            'fill="none" stroke="#777" stroke-width="0.9"/>'
            '<path d="M56,176 C62,170 70,172 74,178" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>'
            '<path d="M70,224 C64,230 56,228 52,222" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>')
    sonuc = (daire(150, 214, 34)
             + '<path d="M132,196 L168,196 L164,202 C178,212 178,232 164,242 L136,242 C122,232 122,212 136,202 Z"/>'
             + '<path d="M136,220 C142,212 156,212 162,220 C156,230 142,230 136,220 Z"/><path d="M162,220 L170,214 L170,226 Z"/>')
    return kes_kagit(g(s, kal=1.0) + kes + g(balik + fanus, kal=1.0) + g(sema, kal=0.6) + S._ok(116, 206, 6) + g(sonuc, kal=0.9))


def kuba_kumasi():
    """Kuba kumaşı (Kongo): rafya liflerinden dokunup işlenen kumaş. Farklı geometrik desenli kareler yan yana
    gelir: zikzaklar, iç içe kareler, çapraz şeritler, baklavalar ve kıvrık kutular. Desenler bilerek biraz
    düzensizdir; bir kare öbürüne hiç benzemez."""
    o = '<rect x="24" y="52" width="162" height="218"/>'
    a, b = 40.5, 43.6
    ic = ''
    for j in range(5):
        for i in range(4):
            x, y = 24 + i * a, 52 + j * b
            ic += f'<rect x="{f(x)}" y="{f(y)}" width="{f(a)}" height="{f(b)}"/>'
            t = (i + j * 2) % 5
            cx, cy = x + a / 2, y + b / 2
            if t == 0:  # zikzak
                for k in range(3):
                    yy = y + 9 + k * 12
                    ic += '<path d="M' + ' L'.join(f'{f(x + 3 + m * 5.6)},{f(yy + (5 if m % 2 else 0))}' for m in range(7)) + '" fill="none"/>'
            elif t == 1:  # iç içe kareler
                for k in (16, 11, 6, 2):
                    ic += f'<rect x="{f(cx - k)}" y="{f(cy - k)}" width="{f(2 * k)}" height="{f(2 * k)}"/>'
            elif t == 2:  # çapraz şeritler
                for k in range(-3, 4):
                    x1 = cx + k * 9 - 14
                    ic += f'<path d="M{f(max(x, x1))},{f(y + 3 + max(0, x - x1))} L{f(min(x + a, x1 + 28))},{f(y + 31 - max(0, x1 + 28 - x - a) + 8)}" fill="none"/>' if False else ''
                for k in range(5):
                    ic += f'<path d="M{f(x + 2)},{f(y + 6 + k * 8)} L{f(x + a - 2)},{f(y + 2 + k * 8)} L{f(x + a - 2)},{f(y + 6 + k * 8)} L{f(x + 2)},{f(y + 10 + k * 8)} Z"/>'
            elif t == 3:  # baklava
                ic += f'<path d="M{f(cx)},{f(y + 4)} L{f(x + a - 4)},{f(cy)} L{f(cx)},{f(y + b - 4)} L{f(x + 4)},{f(cy)} Z"/>'
                ic += f'<path d="M{f(cx)},{f(y + 12)} L{f(x + a - 12)},{f(cy)} L{f(cx)},{f(y + b - 12)} L{f(x + 12)},{f(cy)} Z"/>'
                ic += daire(cx, cy, 2.6)
            else:  # kıvrık kutu (köşeli kıvrım)
                ic += (f'<path d="M{f(x + 5)},{f(y + b - 5)} L{f(x + 5)},{f(y + 5)} L{f(x + a - 5)},{f(y + 5)} L{f(x + a - 5)},{f(y + b - 10)} '
                       f'L{f(x + 12)},{f(y + b - 10)} L{f(x + 12)},{f(y + 12)} L{f(x + a - 12)},{f(y + 12)} L{f(x + a - 12)},{f(y + b - 17)} '
                       f'L{f(x + 19)},{f(y + b - 17)} L{f(x + 19)},{f(y + 19)}" fill="none" stroke-width="2.2"/>')
    return boyama(g(o, kal=1.1) + g(ic, kal=0.8))


def hmong_nakisi():
    """Hmong nakışı (paj ntaub, Güneydoğu Asya dağları): kumaş katları kesilip kenarları içe kıvrılarak dikilir.
    Ortada dört kıvrık 'salyangoz' sarmalı olan büyük kare, çevresinde basamaklı kenar ve testere dişi üçgenli
    çerçeveler; köşelerde küçük sarmallı kareler."""
    o = '<rect x="24" y="52" width="162" height="218"/><rect x="34" y="62" width="142" height="198"/>'
    dis = ''
    for x in range(24, 186, 9):
        dis += f'<path d="M{x},52 L{x + 4.5},61 L{x + 9},52 Z"/><path d="M{x},270 L{x + 4.5},261 L{x + 9},270 Z"/>'
    for y in range(52, 270, 9.1 if False else 9):
        if y + 9 <= 270:
            dis += f'<path d="M24,{y} L33,{y + 4.5} L24,{y + 9} Z"/><path d="M186,{y} L177,{y + 4.5} L186,{y + 9} Z"/>'

    def sarmal(cx, cy, R, yon):
        pts = []
        for k in range(0, 160):
            t = k / 159 * 3.2 * math.pi
            r_ = R * (1 - k / 175)
            pts.append((cx + yon * r_ * math.cos(t), cy + r_ * math.sin(t)))
        return '<path d="M' + ' L'.join(f'{f(px)},{f(py)}' for px, py in pts) + '" fill="none" stroke-width="2.4"/>'
    orta = '<rect x="55" y="111" width="100" height="100"/><rect x="63" y="119" width="84" height="84"/>'
    orta += ''.join(sarmal(cx, cy, 16, yon) for cx, cy, yon in ((86, 141, 1), (124, 141, -1), (86, 181, -1), (124, 181, 1)))
    # basamaklı kenar
    bas = ''
    for k in range(10):
        x = 55 + k * 10
        bas += f'<path d="M{x},111 L{x},105 L{x + 5},105 L{x + 5},99 L{x + 10},99 L{x + 10},111" fill="none"/>'
        bas += f'<path d="M{x},211 L{x},217 L{x + 5},217 L{x + 5},223 L{x + 10},223 L{x + 10},211" fill="none"/>'
    kose = ''
    for cx, cy in ((56, 82), (154, 82), (56, 240), (154, 240)):
        kose += f'<rect x="{cx - 14}" y="{cy - 14}" width="28" height="28"/>' + sarmal(cx, cy, 10, 1 if cx < 100 else -1)
    yan = ''.join(f'<path d="M{x},{y} L{x + 7},{y + 7} L{x},{y + 14} L{x - 7},{y + 7} Z"/>' for x in (44, 166) for y in range(110, 206, 16))
    yan += ''.join(f'<path d="M{x},{y} L{x + 7},{y + 7} L{x},{y + 14} L{x - 7},{y + 7} Z"/>' for x in (91, 119) for y in (68, 238))
    return boyama(g(o + dis, kal=0.8) + g(orta + bas, kal=0.9) + g(kose + yan, kal=0.9))


def mum_boya_direnci():
    """Mum boya direnci: önce çizgileri mum boyayla (beyaz ya da renkli) kalın kalın çiz, sonra üstünü suluboyayla
    boya. Mum suyu itar, çizgiler boyanın içinden parlar. Üstte örnek: mavi boyanın altından görünen beyaz sarmal ve
    dalgalar. Altta kalın çizgili deniz altı resmi: balık, denizanası, yosun, kabarcıklar."""
    orn = '<rect x="30" y="56" width="70" height="26" rx="3" fill="#3D7FE0" stroke="none"/>'
    pts = []
    for k in range(80):
        t = k / 79 * 4 * math.pi
        r_ = 1 + k * 0.13
        pts.append((48 + r_ * math.cos(t), 69 + r_ * math.sin(t)))
    orn += '<path d="M' + ' L'.join(f'{f(px)},{f(py)}' for px, py in pts) + '" fill="none" stroke="#fff" stroke-width="1.8"/>'
    orn += '<path d="M64,64 q4,-4 8,0 q4,4 8,0 q4,-4 8,0 M64,74 q4,-4 8,0 q4,4 8,0 q4,-4 8,0" fill="none" stroke="#fff" stroke-width="1.8"/>'
    kalem = ('<path d="M118,74 L150,60 L156,66 L124,80 Z" fill="#fff"/><path d="M118,74 L124,80 L114,82 Z" fill="#fff"/>'
             '<path d="M160,58 C166,56 172,60 176,64" fill="none" stroke="#3D7FE0" stroke-width="2.4"/>'
             '<path d="M164,70 C170,68 176,72 180,76" fill="none" stroke="#3D7FE0" stroke-width="2.4"/>')
    cer = '<rect x="24" y="92" width="162" height="178" rx="4"/>'
    kal = ''
    kal += '<path d="M48,180 C66,154 104,154 120,178 C104,204 66,204 48,180 Z"/><path d="M120,178 L142,160 L138,180 L142,200 Z"/>'
    kal += daire(70, 174, 5) + '<path d="M84,166 C88,174 88,184 84,192 M96,168 C100,176 100,184 96,190" fill="none"/>'
    kal += '<path d="M138,118 C138,104 170,104 170,118 Z"/>' + ''.join(f'<path d="M{x},118 c-3,8 3,14 0,24" fill="none"/>' for x in (142, 150, 158, 166))
    kal += ''.join(f'<path d="M{x},270 C{x - 8},250 {x + 8},236 {x},212 C{x - 6},200 {x + 4},192 {x},184" fill="none"/>' for x in (36, 172, 182))
    kal += ''.join(daire(x, y, r_) for x, y, r_ in ((44, 140, 5), (52, 124, 3.5), (40, 110, 2.5), (128, 140, 3), (110, 120, 4)))
    kal += '<path d="M70,262 C76,246 96,246 100,262 Z"/><path d="M110,268 L118,246 L126,268 Z"/>'
    return boyama(g(orn, kal=0.6) + g(kalem, kal=0.6) + g(cer, kal=1.0) + g(kal, kal=2.4))


def renkli_golgeler():
    """Renkli gölgeler: gölge yalnız gri ya da siyah değildir. Karda gölgeler mavi ve mora, güneşli çimende koyu
    yeşile döner. Üstte örnek noktalar (mavi, mor, lila). Altta güneşli kış sabahı: küçük ev, çam ve kardan adam;
    güneş sağ üstte, hepsinin gölgesi karda sola uzanıyor."""
    tonlar = ('#7FA8E8', '#8E5BD0', '#C9B6EE')
    nok = ''.join(daire(150 + k * 11, 58, 4, _renkli(t)) for k, t in enumerate(tonlar))
    o = '<rect x="24" y="68" width="162" height="202" rx="4"/>'
    tepe = '<path d="M24,150 C54,132 80,140 100,150 C124,136 156,138 186,148 L186,166 C130,170 70,168 24,172 Z"/>'
    yer = '<path d="M24,172 C70,168 130,170 186,166 L186,270 L24,270 Z"/>'
    gunes = daire(168, 88, 10)
    golge = ('<path d="M36,168 L76,166 L66,176 L28,178 Z"/>'
             '<path d="M86,171 L134,171 L100,184 L60,188 Z"/>'
             '<path d="M136,262 C110,262 70,262 34,266 C46,254 92,248 136,248 Z"/>')
    ev = ('<path d="M36,168 L36,140 L56,124 L76,140 L76,166 Z"/><path d="M32,142 L56,120 L80,142 L76,146 L56,128 L36,146 Z"/>'
          '<rect x="50" y="148" width="11" height="18"/><rect x="64" y="140" width="8" height="8"/>')
    cam = ('<path d="M106,162 L106,172 L114,172 L114,162 Z"/>'
           '<path d="M110,92 L128,124 L118,124 L132,146 L120,146 L136,164 L84,164 L100,146 L88,146 L102,124 L92,124 Z"/>')
    ka = daire(150, 244, 22) + daire(150, 210, 15) + daire(150, 186, 10)
    ka += daire(146, 184, 1.4) + daire(154, 184, 1.4) + '<path d="M150,187 L158,189 L150,190 Z"/>'
    ka += '<path d="M140,178 L160,178 L158,166 L142,166 Z"/><path d="M138,178 L162,178 L162,181 L138,181 Z"/>'
    ka += '<path d="M136,204 L120,194 M164,204 L178,194" fill="none"/>' + daire(150, 204, 1.8) + daire(150, 214, 1.8)
    return boyama(g(nok, kal=0.6) + g(o) + g(gunes + tepe, kal=0.9) + g(yer, kal=0.9) + g(golge, kal=0.8)
                  + g(ev + cam, kal=1.0) + g(ka, kal=1.0))


def klimt_elma():
    """Elma Ağacı I (Gustav Klimt, yaklaşık 1912) esinli yeniden çizim: yuvarlak, yemyeşil bir elma ağacının tacı
    kâğıdın yarısını doldurur; içinde yuvarlak elmalar ve küçük yapraklar. Kısa gövde, arkada ince gövdeli ağaçlar,
    önde küçük çiçeklerle dolu çayır."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    arka = ''.join(f'<path d="M{x},176 L{x},120 M{x},140 L{x - 6},128 M{x},132 L{x + 6},122" fill="none"/>' + f'<ellipse cx="{x}" cy="112" rx="12" ry="16"/>'
                   for x in (34, 176))
    tac = '<path d="M105,58 C150,58 178,84 176,118 C174,152 150,172 105,172 C60,172 36,152 34,118 C32,84 60,58 105,58 Z"/>'
    ic = ''
    import random
    rnd = random.Random(27)
    yer_ = []
    while len(yer_) < 26:
        x, y = rnd.uniform(48, 162), rnd.uniform(70, 160)
        if ((x - 105) / 66) ** 2 + ((y - 115) / 52) ** 2 < 0.8 and all((x - a) ** 2 + (y - b) ** 2 > 150 for a, b in yer_):
            yer_.append((x, y))
    for x, y in yer_:
        ic += daire(x, y, 4.2) + f'<path d="M{f(x)},{f(y - 4)} l1.6,-3" fill="none"/>'
    for k in range(40):
        x, y = rnd.uniform(46, 164), rnd.uniform(68, 162)
        if ((x - 105) / 66) ** 2 + ((y - 115) / 52) ** 2 < 0.85 and all((x - a) ** 2 + (y - b) ** 2 > 50 for a, b in yer_):
            ic += yaprak(x, y, 0, 6, rnd.uniform(0, 360), 1.8)
    govde = '<path d="M98,172 L96,214 C96,218 114,218 114,214 L112,172 Z"/><path d="M98,184 C92,178 86,176 82,176 M112,190 C118,184 124,182 128,182" fill="none"/>'
    cayir = '<path d="M24,206 C70,200 140,204 186,198 L186,270 L24,270 Z"/>'
    cic = ''
    for k in range(34):
        x, y = rnd.uniform(30, 180), rnd.uniform(214, 264)
        if abs(x - 105) < 14 and y < 222:
            continue
        r_ = rnd.uniform(2.2, 3.4)
        cic += ''.join(daire(*kutup(x, y, r_, a), r_ * 0.6) for a in range(0, 360, 72)) + daire(x, y, r_ * 0.45)
    return boyama(g(o, kal=0.9) + g(arka, kal=0.8) + g(cayir, kal=0.8) + g(govde, kal=1.0) + g(tac, kal=1.1)
                  + g(ic, kal=0.7) + g(cic, kal=0.55))


def hiroshige_erik():
    """Kameido'da Erik Bahçesi (Utagawa Hiroshige, 1857) esinli yeniden çizim: önde kâğıdı çaprazlama geçen kalın,
    eğri büğrü bir erik dalı ve beyaz çiçekleri; arkada küçük erik ağaçları, alçak bir çit ve gezinen insanlar."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    gok = '<path d="M24,50 L186,50 L186,96 L24,96 Z"/>'
    yer = '<path d="M24,196 C80,190 140,194 186,188" fill="none"/>'
    cit = '<path d="M24,206 L186,200" fill="none"/>' + ''.join(f'<path d="M{x},{206 - (x - 24) * 6 / 162} l0,-12" fill="none"/>' for x in range(28, 186, 10))
    agac = ''
    for x, y, s in ((130, 188, 1.0), (160, 184, 0.8), (110, 192, 0.7), (176, 192, 0.6)):
        agac += f'<path d="M{x},{y} C{x - 2 * s},{y - 14 * s} {x + 4 * s},{y - 22 * s} {x - 6 * s},{y - 34 * s} M{x},{y - 18 * s} C{x + 8 * s},{y - 24 * s} {x + 10 * s},{y - 30 * s} {x + 14 * s},{y - 32 * s}" fill="none"/>'
        agac += ''.join(daire(x + dx * s, y + dy * s, 2.2) for dx, dy in ((-6, -34), (14, -32), (-2, -26), (8, -28), (-10, -24)))
    kisi = ''
    for x, y in ((150, 200), (158, 198), (118, 204)):
        kisi += f'<path d="M{x - 3},{y} L{x - 2},{y - 10} L{x + 2},{y - 10} L{x + 3},{y} Z"/>' + daire(x, y - 13, 2.4)
    def kol(pts, w0, w1):
        n = len(pts)
        sol, sag = [], []
        for k, (x, y) in enumerate(pts):
            x0, y0 = pts[max(k - 1, 0)]
            x1, y1 = pts[min(k + 1, n - 1)]
            dx, dy = x1 - x0, y1 - y0
            L = math.hypot(dx, dy) or 1
            w = w0 + (w1 - w0) * k / (n - 1)
            sol.append((x - dy / L * w, y + dx / L * w))
            sag.append((x + dy / L * w, y - dx / L * w))
        return poly(sol + sag[::-1])
    dal = kol([(70, 172), (56, 160), (48, 142), (36, 132)], 3.5, 1.0)
    dal += kol([(114, 137), (132, 138), (150, 132), (166, 138)], 3.5, 1.0)
    dal += kol([(128, 112), (116, 100), (110, 84)], 3, 1.0)
    dal += kol([(60, 214), (78, 222), (92, 218)], 3, 1.0)
    dal += kol([(36, 280), (50, 246), (62, 222), (58, 196), (70, 170), (92, 150), (116, 136), (126, 116), (138, 94),
                (146, 74), (158, 56)], 10, 1.6)
    kirp = '<clipPath id="erik-kirp"><rect x="24" y="50" width="162" height="220"/></clipPath>'
    cic = ''
    for x, y in ((158, 52), (150, 70), (132, 88), (120, 104), (110, 82), (166, 136), (150, 128), (134, 144), (98, 144),
                 (92, 216), (78, 228), (52, 160), (36, 128), (46, 140), (66, 196), (76, 158), (56, 236), (142, 104)):
        cic += ''.join(daire(*kutup(x, y, 3.2, a), 2.3) for a in range(-90, 270, 72)) + daire(x, y, 1.2)
    return boyama(g(o + gok, kal=0.9) + g(yer + cit, kal=0.7) + g(agac + kisi, kal=0.7) + kirp
                  + '<g clip-path="url(#erik-kirp)">' + g(dal, kal=1.1) + '</g>' + g(cic, kal=0.7))


def kose_ayraci():
    """Köşe kitap ayracı (canavar): kareyi boya ve kes. Kareyi çapraz katlayıp üçgen yap; üst iki katmandan birini
    aşağı katla, yan köşeleri arkaya katlayıp cebe sok. Cep kitabın köşesine takılır. Kalıpta göz, diş ve boynuz
    yerleri hazır; sağda bitmiş ayraç bir kitabın köşesinde."""
    kare = '<rect x="30" y="60" width="110" height="110"/>'
    kes = kesik('M28,58 L142,58 L142,172 L28,172 Z')
    kat = katla('M30,60 L140,170') + katla('M85,115 L140,60') + katla('M30,115 L85,115') + katla('M85,170 L85,115')
    yuz = (daire(102, 92, 9) + daire(102, 92, 3.5, ' fill="#222"') + daire(122, 88, 6) + daire(122, 88, 2.4, ' fill="#222"')
           + '<path d="M96,108 C106,116 120,114 130,104" fill="none"/>'
           + '<path d="M100,110 L103,118 L106,112 Z M112,112 L115,120 L118,112 Z M122,110 L125,117 L127,108 Z"/>'
           + '<path d="M96,74 L92,62 L102,70 Z M126,70 L134,60 L132,74 Z"/>')
    benek = ''.join(daire(x, y, 3) for x, y in ((42, 120), (50, 150), (66, 138), (70, 160), (38, 98)))
    ornek_kitap = ('<path d="M150,128 L190,128 L190,182 L150,182 Z" fill="#F1E6D2"/><path d="M150,128 L150,182" fill="none" stroke="#999"/>'
                   '<path d="M190,128 L190,160 L158,128 Z" fill="#7ED3A0"/>'
                   + daire(178, 138, 3.6, ' fill="#fff"') + daire(178, 138, 1.4, ' fill="#222"')
                   + '<path d="M170,146 L184,152" fill="none"/>')
    adim = ''
    kut = [(24, 196), (70, 196), (116, 196), (162, 196)]
    for i, (x, y) in enumerate(kut):
        adim += f'<rect x="{x}" y="{y}" width="40" height="66" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        adim += f'<circle cx="{x + 6}" cy="{y + 6}" r="3.8" fill="#C8553D" stroke="none"/>'
        adim += f'<text x="{x + 6}" y="{y + 8}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="5.5" fill="#fff">{i + 1}</text>'
    C_ = '#CFE3F5'
    adim += f'<path d="M32,218 L56,218 L56,242 L32,242 Z" fill="{C_}"/>' + katla('M32,218 L56,242')
    adim += f'<path d="M78,220 L102,244 L78,244 Z" fill="{C_}"/>' + katla('M78,232 L90,232')
    adim += f'<path d="M124,220 L148,244 L124,244 Z" fill="{C_}"/><path d="M124,232 L136,232 L136,244 Z" fill="#fff"/>' + katla('M136,232 L136,244')
    adim += f'<path d="M172,226 L192,246 L172,246 Z" fill="{C_}"/>' + f'<path d="M172,236 L182,246 L172,246 Z" fill="#fff"/>'
    oklar = ''.join(S._ok(x, 229, 4) for x in (64.5, 110.5, 156.5))
    return kes_kagit(g(kare, kal=1.0) + kes + kat + g(yuz + benek, kal=0.9) + g(ornek_kitap, kal=0.6) + g(adim, kal=0.6) + oklar)


def origami_lale():
    """Origami lale: iki kare kâğıttan. Çiçek: kareyi çapraz katlayıp üçgen yap; iki yan köşeyi yukarı, tepeyi aşan
    biçimde katla; alttaki köşeleri arkaya kıvır. Sap: ikinci kareyi uçurtma gibi katla, sonra ikiye katla ve
    yaprağı aç. Çiçeği sapın ucuna yapıştır; 6. kutuda bitmiş lale."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    P_, Y_ = '#F7C6D9', '#BFE5C8'
    a = []
    a.append(f'<path d="M32,80 L68,80 L68,116 L32,116 Z" fill="{P_}"/>' + katla('M32,80 L68,116'))
    a.append(f'<path d="M94,84 L130,84 L112,104 Z" fill="{P_}"/>' + katla('M103,94 L112,80 M121,94 L112,80'))
    a.append(f'<path d="M156,84 L192,84 L174,104 Z" fill="{P_}"/><path d="M165,94 L164,74 L174,90 Z M183,94 L184,74 L174,90 Z" fill="{P_}"/>')
    a.append(f'<path d="M50,168 L66,196 L50,240 L34,196 Z" fill="{Y_}"/>' + katla('M50,168 L50,240'))
    a.append(f'<path d="M112,168 L120,196 L112,240 Z" fill="{Y_}"/>' + katla('M104,200 L120,200'))
    a.append(f'<path d="M174,240 L174,186" fill="none" stroke="#3BA55C" stroke-width="3"/><path d="M174,226 L192,196 L176,214 Z" fill="{Y_}"/>'
             f'<path d="M164,186 L184,186 L174,200 Z M166,186 L164,170 L172,184 Z M182,186 L184,170 L176,184 Z" fill="{P_}"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar)


def yunan_meandiri():
    """Yunan meandırı (Antik Yunan): tek bir çizginin dik açılarla kıvrılarak tekrar ettiği 'anahtar' deseni.
    Üstte ve altta meandır şeritleri; ortada boynunda ve karnında meandır bandı olan iki kulplu bir amfora,
    yanlarında zeytin dalları."""
    o = '<rect x="24" y="50" width="162" height="220"/>'

    def serit(y, h=16, x0=24, x1=186):
        s_ = f'<rect x="{f(x0)}" y="{f(y)}" width="{f(x1 - x0)}" height="{f(h)}"/>'
        u = h - 4
        n = int((x1 - x0 - 4) // u)
        d = ''
        for k in range(n):
            x = x0 + 2 + k * u
            a = u * 0.25
            d += (f'M{f(x)},{f(y + h - 2)} L{f(x)},{f(y + 2)} L{f(x + u - a)},{f(y + 2)} L{f(x + u - a)},{f(y + h - 2 - a)} '
                  f'L{f(x + a * 2)},{f(y + h - 2 - a)} L{f(x + a * 2)},{f(y + 2 + a)} L{f(x + u - a * 2)},{f(y + 2 + a)} ')
        return s_ + f'<path d="{d}" fill="none"/>'
    ust = serit(50) + serit(254)
    amf = ('<path d="M88,92 L122,92 L118,104 C146,118 150,170 132,206 C126,218 118,224 116,228 L94,228 C92,224 84,218 78,206 '
           'C60,170 64,118 92,104 Z"/>'
           '<path d="M86,228 L124,228 L128,238 L82,238 Z"/><path d="M84,88 L126,88 L126,94 L84,94 Z"/>'
           '<path d="M92,108 C78,108 70,118 76,132 C78,124 84,118 94,116 Z"/><path d="M118,108 C132,108 140,118 134,132 C132,124 126,118 116,116 Z"/>')
    band = serit(150, 14, 66, 144)
    band2 = '<path d="M80,128 L130,128 M76,186 L134,186" fill="none"/>'
    nok = ''.join(daire(x, 140, 2.6) for x in range(80, 132, 8)) + ''.join(daire(x, 196, 2.6) for x in range(84, 130, 8))
    dal = ''
    for sx in (1, -1):
        bx = 105 + sx * 62
        dal += f'<path d="M{bx},236 C{bx - sx * 4},200 {bx + sx * 2},150 {bx - sx * 6},104" fill="none"/>'
        for k in range(7):
            y = 228 - k * 18
            x = bx - sx * (k * 0.8)
            dal += yaprak(x, y, 2, 14, 180 + sx * 40 if sx > 0 else -sx * 40, 3.4) + yaprak(x, y, 2, 14, -40 if sx > 0 else 220, 3.4)
            if k % 2:
                dal += daire(x + sx * 6, y + 8, 2.6)
    return boyama(g(o, kal=0.9) + g(ust, kal=0.8) + g(dal, kal=0.8) + g(amf, kal=1.1) + g(band + band2, kal=0.75) + g(nok, kal=0.6))


def tapa_kumasi():
    """Tapa kumaşı (Pasifik adaları: Samoa, Tonga, Fiji): ağaç kabuğu dövülerek yapılan kumaş. Üstüne kalın, siyah
    geometrik desenler basılır: üçgen sıraları, baklavalar, paralel çizgiler, yaprak ve kaplumbağa motifleri.
    Burada 3×3 kareli bir tapa: her kare başka desende, ortada kaplumbağa."""
    o = '<rect x="24" y="56" width="162" height="210"/>'
    a, b = 54, 70
    ic = ''
    for j in range(3):
        for i in range(3):
            x, y = 24 + i * a, 56 + j * b
            ic += f'<rect x="{x}" y="{y}" width="{a}" height="{b}"/>'
            t = (i + j * 3)
            cx, cy = x + a / 2, y + b / 2
            if t == 4:  # kaplumbağa
                ic += '<ellipse cx="%s" cy="%s" rx="17" ry="21"/>' % (f(cx), f(cy))
                ic += daire(cx, cy - 27, 6)
                for sx in (-1, 1):
                    ic += f'<ellipse cx="{f(cx + sx * 18)}" cy="{f(cy - 12)}" rx="7" ry="4" transform="rotate({-30 * sx} {f(cx + sx * 18)} {f(cy - 12)})"/>'
                    ic += f'<ellipse cx="{f(cx + sx * 16)}" cy="{f(cy + 16)}" rx="6" ry="4" transform="rotate({30 * sx} {f(cx + sx * 16)} {f(cy + 16)})"/>'
                ic += poly([(cx, cy - 12), (cx + 9, cy - 4), (cx + 9, cy + 6), (cx, cy + 13), (cx - 9, cy + 6), (cx - 9, cy - 4)])
                ic += '<path d="M%s,%s L%s,%s" fill="none"/>' % (f(cx), f(cy + 21), f(cx), f(cy + 28))
            elif t in (0, 8):  # üçgen sıraları
                for r in range(4):
                    yy = y + 6 + r * 16
                    for k in range(5):
                        xx = x + 3 + k * 10
                        ic += poly([(xx, yy + 12), (xx + 5, yy), (xx + 10, yy + 12)])
            elif t in (2, 6):  # baklavalar
                for r in range(3):
                    for k in range(2):
                        px, py = x + 14 + k * 26, y + 12 + r * 23
                        ic += poly([(px, py - 10), (px + 11, py), (px, py + 10), (px - 11, py)])
                        ic += poly([(px, py - 4), (px + 4.5, py), (px, py + 4), (px - 4.5, py)])
            elif t in (1, 7):  # yaprak (eğrelti) motifi
                ic += f'<path d="M{f(cx)},{f(y + 6)} L{f(cx)},{f(y + b - 6)}" fill="none"/>'
                for k in range(6):
                    yy = y + 12 + k * 10
                    ic += yaprak(cx, yy, 1, 20, -150, 3.4) + yaprak(cx, yy, 1, 20, -30, 3.4)
            else:  # paralel çizgiler ve noktalar
                for k in range(6):
                    ic += f'<path d="M{x + 4},{y + 8 + k * 11} L{x + a - 4},{y + 8 + k * 11}" fill="none"/>'
                for k in range(5):
                    ic += daire(x + 7 + k * 10, y + 13.5 + (k % 2) * 33, 2.4)
    return boyama(g(o, kal=1.1) + g(ic, kal=0.8))


def parmak_boyasi():
    """Parmak boyası: parmak ucunu boyaya bastırıp kâğıda basınca yuvarlak bir iz çıkar. İzler yan yana gelince
    tırtıl, salkım üzüm ya da ağaç yaprakları olur. Üstte renkli parmak izi örnekleri; altta gövdesi çizilmiş bir
    ağaç (yaprak yerleri kesik daireler), yerde parmak izinden tırtıl ve iki uğur böceği taslağı."""
    tonlar = (KIRMIZI, TURUNCU, SARI, YESIL)
    orn = ''.join(f'<ellipse cx="{30 + k * 15}" cy="62" rx="5" ry="6.4"{_renkli(t)} stroke="none"/>'
                  f'<path d="M{27 + k * 15},60 q3,-3 6,0 M{27.5 + k * 15},63 q2.5,-2 5,0" fill="none" stroke="#fff" stroke-width="0.5"/>'
                  for k, t in enumerate(tonlar))
    el = ''.join(f'<ellipse cx="{110 + k * 15}" cy="62" rx="5" ry="6.4"{_renkli(t)} stroke="none"/>' for k, t in enumerate((MAVI, MOR, KIRMIZI, SARI, YESIL)))
    cer = '<rect x="24" y="84" width="162" height="186" rx="4"/>'
    govde = ('<path d="M98,262 C100,230 96,200 92,176 L110,176 C108,200 106,230 112,262 Z"/>'
             '<path d="M96,190 C80,170 66,160 52,156 M104,184 C120,166 138,156 156,152 M100,176 C98,150 104,130 100,110" fill="none"/>')
    iz = ''
    for x, y in ((52, 150), (64, 136), (78, 124), (92, 112), (108, 104), (124, 112), (140, 124), (154, 138), (160, 152),
                 (70, 156), (86, 142), (102, 130), (118, 132), (134, 144), (100, 116), (112, 88), (92, 96), (126, 98),
                 (60, 120), (146, 112), (78, 104), (138, 160), (66, 172)):
        iz += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="7.5" fill="none" stroke-dasharray="1.6 1.2"/>'
    tirtil = ''.join(f'<ellipse cx="{x}" cy="254" rx="5.5" ry="6.5" fill="none" stroke-dasharray="1.6 1.2"/>' for x in (130, 141, 152, 163))
    tirtil += '<ellipse cx="175" cy="250" rx="6" ry="7"/>' + daire(173, 248, 1.2) + daire(178, 248, 1.2) + '<path d="M173,243 l-2,-6 M178,243 l2,-6" fill="none"/>'
    ugur = ''
    for x, y in ((40, 252), (64, 246)):
        ugur += f'<ellipse cx="{x}" cy="{y}" rx="6" ry="7" fill="none" stroke-dasharray="1.6 1.2"/>' + f'<path d="M{x},{y - 7} L{x},{y + 7}" fill="none"/>' + daire(x, y - 9, 2.4)
    yer = '<path d="M24,262 C70,258 140,258 186,262" fill="none"/>'
    return boyama(g(orn, kal=0.5) + g(el, kal=0.6) + g(cer, kal=1.0) + g(yer, kal=0.8) + g(govde, kal=1.1)
                  + g(iz + tirtil + ugur, kal=0.8))


def renkli_kalem_katmani():
    """Renkli kalemle katmanlama: iki renkli kalemi üst üste hafifçe sürünce yeni bir renk çıkar (sarı + mavi =
    yeşil, sarı + kırmızı = turuncu, kırmızı + mavi = mor). Üstte üç örnek: iki çapraz tarama şeridi, kesiştikleri
    yerde yeni renk. Altta katmanlamaya uygun büyük şekiller: yaprak, armut, balık ve gün batımı."""
    def ornek(x, a, b, c):
        s_ = f'<rect x="{x}" y="54" width="44" height="12" rx="2"{_renkli(a)} stroke="none" opacity="0.85"/>'
        s_ += f'<rect x="{x + 16}" y="58" width="12" height="20" rx="2"{_renkli(b)} stroke="none" opacity="0.85"/>'
        s_ += f'<rect x="{x + 16}" y="58" width="12" height="8"{_renkli(c)} stroke="none"/>'
        return s_
    orn = ornek(30, SARI, MAVI, YESIL) + ornek(84, SARI, KIRMIZI, TURUNCU) + ornek(138, KIRMIZI, MAVI, MOR)
    cer = '<rect x="24" y="88" width="162" height="182" rx="4"/>'
    yap = '<path d="M38,170 C40,130 70,104 100,100 C100,132 82,166 38,170 Z"/><path d="M38,170 C58,148 76,126 100,100" fill="none"/>'
    yap += ''.join(f'<path d="M{x},{y} l{dx},{dy}" fill="none"/>' for x, y, dx, dy in ((52, 154, 4, -14), (64, 140, 6, -12), (78, 126, 6, -10)))
    armut = ('<path d="M146,104 C138,104 136,118 138,128 C126,136 120,152 124,164 C130,180 162,180 168,164 C172,152 166,136 154,128 '
             'C156,118 154,104 146,104 Z"/><path d="M146,104 C146,98 148,94 152,90" fill="none"/>' + yaprak(152, 92, 0, 14, -20, 4))
    balik = ('<path d="M40,226 C56,204 96,204 112,224 C96,246 56,246 40,226 Z"/><path d="M112,224 L134,208 L130,226 L134,244 Z"/>'
             + daire(56, 220, 3.4) + '<path d="M72,212 C76,220 76,230 72,238 M86,212 C90,220 90,230 86,238" fill="none"/>')
    gun = ('<path d="M140,258 L182,258 L182,200 L140,200 Z"/>' + '<path d="M140,240 C152,234 168,234 182,240" fill="none"/>'
           + '<path d="M148,240 A13,13 0 0 1 174,240 Z"/>' + '<path d="M140,218 L182,218 M140,228 L182,228" fill="none" stroke-dasharray="2 1.4"/>')
    return boyama(g(orn, kal=0.4) + g(cer, kal=1.0) + g(yap + armut, kal=1.1) + g(balik + gun, kal=1.0))


def durer_gergedan():
    """Dürer'in Gergedanı (Albrecht Dürer, 1515, gravür) esinli yeniden çizim: sola bakan, zırh plakalarıyla
    kaplı gibi görünen iri bir gergedan. Burnunda büyük boynuz, sırtında küçük bükük boynuz, bacakları pullu.
    Dürer gergedanı hiç görmeden, bir mektup ve küçük bir çizime bakarak çizmişti."""
    o = '<rect x="24" y="60" width="162" height="200"/>'
    yer = '<path d="M24,232 C70,226 140,230 186,226" fill="none"/>'
    bacak = ''
    for x, y in ((62, 196), (82, 200), (136, 196), (156, 198)):
        bacak += f'<path d="M{x - 9},{y - 20} L{x - 10},{y + 30} L{x + 10},{y + 30} L{x + 9},{y - 20} Z"/>'
        bacak += ''.join(f'<path d="M{x - 8},{y + k * 8} q8,4 16,0" fill="none"/>' for k in range(1, 4))
        bacak += f'<path d="M{x - 10},{y + 30} l4,-4 M{x},{y + 30} l0,-4 M{x + 10},{y + 30} l-4,-4" fill="none"/>'
    govde = ('<path d="M60,150 C60,118 92,104 126,104 C158,104 180,120 180,150 C180,180 160,196 126,196 L80,196 C64,196 60,176 60,150 Z"/>')
    plaka = ('<path d="M92,108 C88,130 88,170 94,196 M150,108 C156,130 156,170 150,196" fill="none"/>'
             '<path d="M94,150 C112,144 132,144 150,150" fill="none"/>'
             + ''.join(daire(x, y, 2.2) for x in range(104, 146, 10) for y in (124, 172))
             + ''.join(f'<path d="M{x},196 l4,8 l4,-8" fill="none"/>' for x in range(96, 150, 10)))
    bas = ('<path d="M66,136 C52,128 40,132 34,146 C30,156 34,168 44,172 C54,176 62,172 70,166 Z"/>'
           '<path d="M38,146 C34,130 32,118 40,104 C42,118 46,130 48,140 Z"/>'
           + daire(56, 146, 2.4) + '<path d="M60,128 L64,116 L70,128 Z"/>'
           + '<path d="M40,162 C44,164 48,164 52,162 M70,140 C72,150 72,160 70,166" fill="none"/>')
    sirt = '<path d="M98,108 C100,96 108,90 114,92 C108,96 106,102 106,108 Z"/>'
    kuyruk = '<path d="M180,146 C188,150 190,160 186,168" fill="none"/>'
    pul = ''.join(f'<path d="M{x},{y} q3,-3 6,0" fill="none"/>' for x in range(160, 176, 6) for y in (126, 136, 162, 172))
    return boyama(g(o, kal=0.9) + g(yer, kal=0.7) + g(bacak, kal=0.9) + g(govde, kal=1.1) + g(plaka + pul, kal=0.7)
                  + g(sirt + kuyruk, kal=0.9) + g(bas, kal=1.0))


def marc_sari_inek():
    """Sarı İnek (Franz Marc, 1911) esinli yeniden çizim: mavi benekli sarı bir inek neşeyle havaya sıçrıyor;
    arkada yuvarlak tepeler, sivri dağlar ve iri bitkiler. Marc renklere duygu verirdi: sarı neşe ve sıcaklıktır."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    dag = '<path d="M24,140 L56,92 L80,130 L112,82 L146,128 L170,96 L186,118 L186,160 L24,160 Z"/>'
    tepe = ('<path d="M24,168 C60,140 110,150 140,170 C160,160 176,156 186,160 L186,206 L24,206 Z"/>'
            '<path d="M24,206 C70,192 130,196 186,210 L186,270 L24,270 Z"/>')
    bitki = ''
    for x, y, s_ in ((40, 262, 1.0), (172, 262, 0.9), (152, 196, 0.7)):
        bitki += f'<path d="M{x},{y} L{x},{y - 40 * s_}" fill="none"/>'
        bitki += yaprak(x, y - 10 * s_, 0, 22 * s_, -130, 7 * s_) + yaprak(x, y - 22 * s_, 0, 22 * s_, -50, 7 * s_) + yaprak(x, y - 34 * s_, 0, 18 * s_, -100, 6 * s_)
    inek = ('<path d="M66,186 L44,214 L50,220 L56,216 L80,190 Z M84,190 L70,226 L77,229 L82,226 L96,192 Z"/>'
            '<path d="M128,180 L156,204 L160,198 L162,194 L138,174 Z M138,170 L172,180 L174,172 L172,168 L144,162 Z"/>'
            '<ellipse cx="104" cy="160" rx="46" ry="26" transform="rotate(-14 104 160)"/>'
            '<path d="M62,170 C46,166 38,152 40,136" fill="none"/>' + yaprak(40, 136, 0, 12, -100, 4)
            + '<path d="M134,142 C146,134 154,126 160,120 L176,140 C164,148 154,156 144,164 Z"/>'
            + '<path d="M162,116 C150,94 168,94 172,110 Z M182,120 C196,106 202,118 186,128 Z"/>'
            + '<ellipse cx="170" cy="128" rx="15" ry="19" transform="rotate(30 170 128)"/>'
            + '<ellipse cx="180" cy="144" rx="11" ry="8" transform="rotate(30 180 144)"/>'
            + '<path d="M160,112 C156,104 158,98 164,96 M178,114 C184,108 190,108 194,112" fill="none"/>')
    benek = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x, y, rx, ry in ((84, 152, 9, 7), (110, 146, 7, 6), (128, 162, 8, 6), (98, 170, 6, 5)))
    yuz = daire(168, 124, 2.2) + daire(178, 144, 1.4) + daire(184, 140, 1.4)
    return boyama(g(o, kal=0.9) + g(dag, kal=0.9) + g(tepe, kal=0.9) + g(bitki, kal=0.8) + g(inek, kal=1.1, ek=' transform="translate(-16,10)"') + g(benek + yuz, kal=0.8, ek=' transform="translate(-16,10)"'))


def origami_balina():
    """Origami balina: bir kare kâğıttan. Kareyi çapraz katla, aç; iki kenarı orta çizgiye katlayıp uçurtma yap;
    sivri ucu geri katla; ikiye katla; kuyruk ucunu yukarı kıvır; göz ve su fışkırması çiz. 6. kutuda bitmiş balina."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    M_ = '#BFD8F2'
    a = []
    a.append(f'<path d="M32,78 L68,78 L68,114 L32,114 Z" fill="{M_}"/>' + katla('M32,78 L68,114'))
    a.append(f'<path d="M112,72 L126,104 L112,122 L98,104 Z" fill="{M_}"/>' + katla('M112,72 L112,122'))
    a.append(f'<path d="M174,80 L188,104 L174,118 L160,104 Z" fill="{M_}"/>' + katla('M162,104 L186,104'))
    a.append(f'<path d="M28,200 L72,200 L50,176 Z" fill="{M_}"/>' + katla('M28,200 L72,200'))
    a.append(f'<path d="M92,206 L128,206 L136,182 L120,196 L98,190 Z" fill="{M_}"/>' + katla('M120,196 L128,206'))
    a.append(f'<path d="M150,214 C150,196 168,188 182,196 L196,180 L192,204 C190,214 176,220 162,220 C154,220 150,218 150,214 Z" fill="{M_}"/>'
             + daire(160, 204, 1.6, ' fill="#222"') + '<path d="M160,184 C156,176 160,170 164,172 M160,184 C164,176 170,176 170,180" fill="none" stroke="#3D7FE0" stroke-width="0.8"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar)


def sallanan_kus():
    """Sallanan kâğıt kuş: kalıptaki daireyi kes ve ortadaki çizgiden ikiye katla. Yarım daire yere oturur; kuşun
    başı ve kuyruğu iki yüzde aynı yere gelir. Kanadı kesip katın üstüne yapıştır. Hafifçe dokununca kuş sallanır.
    Sağda bitmiş kuş; altta üç küçük adım kutusu."""
    kal = daire(76, 120, 50) + '<path d="M26,120 L126,120" fill="none"/>'
    kes = kesik('M24,120 A52,52 0 1 1 128,120 A52,52 0 1 1 24,120 Z')
    kat = katla('M22,120 L130,120')
    kus = ('<path d="M44,112 C40,96 50,84 62,84 C70,84 74,90 74,98 C86,90 104,92 112,104 L122,96 L118,112 Z" fill="#fff"/>'
           + daire(58, 94, 2, ' fill="#222"') + '<path d="M46,96 L36,100 L46,102 Z"/>'
           '<path d="M62,112 C66,104 78,100 88,104" fill="none"/>')
    kus_alt = '<path d="M44,128 C40,144 50,156 62,156 C70,156 74,150 74,142 C86,150 104,148 112,136 L122,144 L118,128 Z" fill="#fff" stroke="#bbb"/>'
    kanat = '<path d="M150,90 C150,70 176,66 186,80 C178,84 170,92 168,104 C160,104 150,100 150,90 Z"/>' + kesik('M148,90 C148,66 180,62 190,80 C180,86 172,94 170,108 C158,108 148,102 148,90 Z')
    ornek = ('<path d="M144,170 A26,26 0 0 0 196,170 Z" fill="#F7E3B0"/>'
             '<path d="M150,164 C148,152 156,144 164,144 C170,144 172,150 172,154 C180,148 190,150 194,160 L198,154 L196,166 Z" fill="#F28C28" stroke="#222"/>'
             '<path d="M164,160 C170,150 180,148 186,154 C182,160 176,166 168,166 Z" fill="#F5C518"/>'
             + daire(160, 152, 1.4, ' fill="#222"') + '<path d="M152,154 L146,156 L152,158 Z"/>'
             '<path d="M140,184 C148,180 156,180 160,184 M182,184 C190,180 196,180 200,184" fill="none" stroke="#999"/>')
    adim = ''
    kut = [(24, 200), (78, 200), (132, 200)]
    for i, (x, y) in enumerate(kut):
        adim += f'<rect x="{x}" y="{y}" width="48" height="62" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        adim += f'<circle cx="{x + 6}" cy="{y + 6}" r="3.8" fill="#C8553D" stroke="none"/>'
        adim += f'<text x="{x + 6}" y="{y + 8}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="5.5" fill="#fff">{i + 1}</text>'
    adim += daire(48, 234, 16, ' fill="#F7E3B0"') + '<path d="M30,234 L66,234" fill="none" stroke="#C8553D" stroke-width="0.6" stroke-dasharray="1.6 1"/>'
    adim += '<path d="M86,232 A16,16 0 0 0 118,232 Z" fill="#F7E3B0"/>' + katla('M84,232 L120,232')
    adim += ('<path d="M140,246 A16,16 0 0 0 172,246 Z" fill="#F7E3B0"/>'
             '<path d="M150,238 C158,228 168,228 172,236 C166,240 160,244 154,244 Z" fill="#F5C518"/>'
             '<path d="M136,226 C140,222 144,222 148,226 M164,222 C168,218 172,218 176,222" fill="none" stroke="#999"/>')
    oklar = ''.join(S._ok(x, 231, 4) for x in (74.5, 128.5))
    return kes_kagit(g(kal, kal=1.0) + kes + kat + g(kus, kal=0.9) + g(kus_alt, kal=0.6) + g(kanat, kal=0.9)
                     + g(ornek, kal=0.7) + g(adim, kal=0.6) + oklar)


def sadu_dokuma():
    """Sadu dokuması (Arap yarımadası çöl göçebeleri): yün iplerle dokunan uzun şeritler. Yatay bantlarda üçgen
    sıraları, zincir baklavalar, zikzaklar ve 'diş' denen küçük basamaklar. Ortadaki geniş bantta içi noktalı
    baklavalar ve küçük üçgen ağaç motifleri; altta püsküller."""
    o = '<rect x="24" y="54" width="162" height="200"/>'
    bant = ''
    for y in (54, 82, 100, 170, 188, 216, 234):
        bant += f'<path d="M24,{y} L186,{y}" fill="none"/>'
    uc = ''
    for k in range(9):
        x = 24 + k * 18
        uc += poly([(x + 1, 80), (x + 9, 58), (x + 17, 80)])
        uc += poly([(x + 5, 80), (x + 9, 68), (x + 13, 80)])
    zin = ''
    for k in range(9):
        x = 24 + k * 18 + 9
        zin += poly([(x, 84), (x + 8, 91), (x, 98), (x - 8, 91)])
    orta = ''
    for k in range(4):
        cx = 44 + k * 41
        orta += poly([(cx, 104), (cx + 18, 135), (cx, 166), (cx - 18, 135)])
        orta += poly([(cx, 116), (cx + 11, 135), (cx, 154), (cx - 11, 135)])
        orta += daire(cx, 135, 3)
        for dy in (-24, 24):
            orta += daire(cx, 135 + dy, 1.8)
    for k in range(3):
        cx = 64.5 + k * 41
        orta += poly([(cx - 7, 162), (cx, 146), (cx + 7, 162)]) + f'<path d="M{f(cx)},{162} L{f(cx)},{166}" fill="none"/>'
        orta += poly([(cx - 7, 108), (cx, 124), (cx + 7, 108)])
    zz = ''
    d = 'M24,186'
    for k in range(18):
        d += f' L{24 + k * 9 + 4.5},{172} L{24 + (k + 1) * 9},{186}'
    zz += f'<path d="{d}" fill="none"/>'
    dis = ''
    for k in range(27):
        x = 24 + k * 6
        dis += f'<rect x="{x + 1}" y="{192 + (k % 2) * 10}" width="4" height="10"/>'
    uc2 = ''
    for k in range(9):
        x = 24 + k * 18
        uc2 += poly([(x + 1, 218), (x + 9, 232), (x + 17, 218)])
    uc3 = ''.join(poly([(24 + k * 9, 254), (24 + k * 9 + 4.5, 236), (24 + (k + 1) * 9, 254)]) for k in range(18))
    pus = ''.join(f'<path d="M{x},254 L{x},266 M{x},266 l-2,6 M{x},266 l2,6 M{x},266 l0,7" fill="none"/>' for x in range(32, 186, 14))
    return boyama(g(o, kal=1.1) + g(bant, kal=0.9) + g(uc + zin, kal=0.8) + g(orta, kal=0.85) + g(zz + dis, kal=0.75)
                  + g(uc2 + uc3, kal=0.8) + g(pus, kal=0.7))


def kantha_nakisi():
    """Kantha nakışı (Bengal): eski sarilerden katlanmış kumaşın üstüne baştan sona ince 'koşturma' teyel
    dikişiyle işlenir. Ortada büyük bir çiçek madalyonu; köşelerde balık, kuş, yaprak ve küçük çiçekler;
    kenarda dalga bordür. Dikiş çizgileri kesik kesik çizildi."""
    dik = ' stroke-dasharray="2.2 1.4"'
    o = '<rect x="24" y="52" width="162" height="216" rx="3"/>' + '<rect x="32" y="60" width="146" height="200" rx="2" fill="none"/>'
    bord = ''
    d = 'M34,56'
    for k in range(24):
        d += f' q3,{-3 if k % 2 else 3} 6,0'
    bord += f'<path d="{d}" fill="none"{dik}/>'
    d = 'M34,264'
    for k in range(24):
        d += f' q3,{-3 if k % 2 else 3} 6,0'
    bord += f'<path d="{d}" fill="none"{dik}/>'
    cx, cy = 105, 160
    mad = daire(cx, cy, 10)
    for k in range(8):
        mad += yaprak(cx, cy, 11, 34, k * 45, 8)
        mad += yaprak(cx, cy, 14, 30, k * 45, 3.6, ' fill="none"' + dik)
    for k in range(16):
        x, y = kutup(cx, cy, 42, k * 22.5 + 11.25)
        mad += daire(x, y, 2.4)
    mad += daire(cx, cy, 48, ' fill="none"' + dik) + daire(cx, cy, 5, ' fill="none"' + dik)

    def balik(x, y, s_, yon=1):
        b = (f'<path d="M{f(x - 16 * s_ * yon)},{f(y)} C{f(x - 6 * s_ * yon)},{f(y - 10 * s_)} {f(x + 10 * s_ * yon)},{f(y - 10 * s_)} '
             f'{f(x + 16 * s_ * yon)},{f(y)} C{f(x + 10 * s_ * yon)},{f(y + 10 * s_)} {f(x - 6 * s_ * yon)},{f(y + 10 * s_)} {f(x - 16 * s_ * yon)},{f(y)} Z"/>')
        b += poly([(x - 16 * s_ * yon, y), (x - 26 * s_ * yon, y - 8 * s_), (x - 24 * s_ * yon, y), (x - 26 * s_ * yon, y + 8 * s_)])
        b += daire(x + 9 * s_ * yon, y - 2 * s_, 1.6)
        b += f'<path d="M{f(x - 10 * s_ * yon)},{f(y)} L{f(x + 4 * s_ * yon)},{f(y)}" fill="none"{dik}/>'
        return b

    def kus(x, y, yon=1):
        k_ = (f'<path d="M{x - 12 * yon},{y + 4} C{x - 10 * yon},{y - 8} {x + 4 * yon},{y - 10} {x + 8 * yon},{y - 4} '
              f'L{x + 14 * yon},{y - 6} L{x + 10 * yon},{y} C{x + 8 * yon},{y + 8} {x - 4 * yon},{y + 10} {x - 12 * yon},{y + 4} Z"/>')
        k_ += poly([(x - 12 * yon, y + 4), (x - 22 * yon, y - 2), (x - 20 * yon, y + 8)])
        k_ += daire(x + 7 * yon, y - 4, 1.3) + f'<path d="M{x - 6 * yon},{y} C{x - 2 * yon},{y - 4} {x + 2 * yon},{y - 2} {x + 4 * yon},{y + 2}" fill="none"{dik}/>'
        k_ += f'<path d="M{x},{y + 9} L{x - 2 * yon},{y + 15} M{x + 4 * yon},{y + 8} L{x + 4 * yon},{y + 15}" fill="none"/>'
        return k_
    kose = balik(58, 84, 0.9) + balik(152, 236, 0.9, -1) + kus(154, 84, -1) + kus(58, 232)
    cic = ''
    for x, y in ((46, 158), (164, 158), (105, 76), (105, 246)):
        cic += daire(x, y, 3) + ''.join(yaprak(x, y, 3.5, 11, a, 3.4) for a in range(0, 360, 60))
    dal = ''
    for x0, y0, sx, sy in ((36, 112, 1, 1), (174, 112, -1, 1), (36, 206, 1, -1), (174, 206, -1, -1)):
        dal += f'<path d="M{x0},{y0} C{x0 + sx * 10},{y0 + sy * 8} {x0 + sx * 14},{y0 + sy * 18} {x0 + sx * 12},{y0 + sy * 28}" fill="none"{dik}/>'
        for k in range(3):
            dal += yaprak(x0 + sx * (6 + k * 3), y0 + sy * (6 + k * 8), 0, 9, (0 if sx > 0 else 180) + sy * sx * 30, 2.6)
    return boyama(g(o, kal=1.0) + g(bord, kal=0.7) + g(mad, kal=0.9) + g(kose, kal=0.9) + g(cic + dal, kal=0.75))


def tuzlu_suluboya():
    """Tuzlu suluboya: ıslak suluboyanın üstüne iri tuz serpilir; tuz suyu emdiği yerde açık renkli yıldızcıklar
    bırakır. Kuruyunca tuz silkelenir. Üstte renkli bir örnek şerit (beyaz benekler tuz izi) ve tuzluk. Altta
    tuz dokusuna çok uyan büyük deniz şekilleri: denizanası, balık, yosunlar ve kabarcıklar."""
    import random
    rnd = random.Random(29)
    orn = ''
    for i, r in enumerate((MAVI, MOR, YESIL)):
        x = 28 + i * 40
        orn += f'<rect x="{x}" y="54" width="36" height="22" rx="4"{_renkli(r)} stroke="none" opacity="0.85"/>'
        for _ in range(10):
            px, py = x + 3 + rnd.random() * 30, 57 + rnd.random() * 16
            orn += f'<circle cx="{f(px)}" cy="{f(py)}" r="{f(0.8 + rnd.random() * 1.2)}" fill="#fff" stroke="none" opacity="0.9"/>'
    tuz = ('<path d="M156,76 L178,76 L176,58 C176,52 158,52 158,58 Z" fill="#fff"/>'
           '<path d="M158,58 C158,50 176,50 176,58" fill="#fff"/>'
           + ''.join(daire(161 + k * 4, 54, 0.8, ' fill="#222"') for k in range(4))
           + ''.join(f'<rect x="{f(150 - k * 3)}" y="{f(58 + k * 5)}" width="1.6" height="1.6" fill="#999" stroke="none"/>' for k in range(4)))
    cer = '<rect x="24" y="84" width="162" height="184" rx="4"/>'
    dena = ('<path d="M64,140 C64,108 118,108 118,140 C110,146 100,142 91,146 C82,142 72,146 64,140 Z"/>'
            + ''.join(f'<path d="M{x},{144} C{x - 6},{164} {x + 6},{178} {x - 2},{200}" fill="none"/>' for x in (72, 84, 96, 108))
            + '<path d="M76,128 C84,120 98,120 106,128" fill="none"/>')
    balik = ('<path d="M124,200 C136,184 166,184 176,200 C166,216 136,216 124,200 Z"/><path d="M124,200 L110,188 L114,200 L110,212 Z"/>'
             + daire(164, 197, 2.4) + '<path d="M144,190 C148,196 148,204 144,210" fill="none"/>')
    yos = ''
    for x, h in ((38, 80), (52, 60), (172, 56)):
        d = f'M{x},266'
        for k in range(5):
            d += f' q{8 if k % 2 else -8},{-h / 10} 0,{-h / 5}'
        yos += f'<path d="{d}" fill="none"/>'
        yos += ''.join(yaprak(x, 266 - h * (k + 1) / 5, 0, 10, -60 if k % 2 else -120, 3.4) for k in range(4))
    kab = ''.join(daire(x, y, r) for x, y, r in ((140, 120, 6), (150, 104, 4), (158, 92, 3), (46, 110, 5), (40, 96, 3)))
    kum = '<path d="M24,252 C70,244 120,256 186,246 L186,268 L24,268 Z"/>'
    tas = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="4"/>' for x, y in ((96, 258), (130, 256)))
    return boyama(g(orn, kal=0.4) + g(tuz, kal=0.6) + g(cer, kal=1.0) + g(kum, kal=0.9) + g(tas + yos, kal=0.8)
                  + g(dena + balik, kal=1.1) + g(kab, kal=0.8))


def sunger_boyama():
    """Süngerle boyama: küçük bir süngeri boyaya batırıp kâğıda hafifçe bastırınca minik delikli, yumuşak bir
    doku çıkar. Üstte kare, daire ve üçgen kesilmiş süngerler ve bıraktıkları renkli izler. Altta süngerle
    doldurmaya uygun büyük şekiller: kabarık yünlü koyun, bulutlar, çalılar ve tepe."""
    import random
    rnd = random.Random(7)

    def doku(x, y, w, h, renk):
        s_ = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3"{_renkli(renk)} stroke="none" opacity="0.75"/>'
        for _ in range(14):
            s_ += f'<circle cx="{f(x + 2 + rnd.random() * (w - 4))}" cy="{f(y + 2 + rnd.random() * (h - 4))}" r="{f(0.6 + rnd.random())}" fill="#fff" stroke="none"/>'
        return s_
    orn = doku(28, 54, 22, 20, MAVI) + doku(86, 54, 22, 20, YESIL) + doku(144, 54, 22, 20, TURUNCU)
    sun = ('<rect x="54" y="56" width="16" height="16" rx="2" fill="#F7E3B0"/>' + daire(124, 64, 8.5, ' fill="#F7E3B0"')
           + poly([(174, 74), (182, 54), (190, 74)], ek=' fill="#F7E3B0"'))
    sun += ''.join(daire(x, y, 0.9, ' fill="#C9A86A" stroke="none"') for x, y in ((58, 60), (64, 66), (60, 69), (66, 59), (121, 61), (127, 66), (124, 69), (178, 70), (182, 64), (185, 71)))
    cer = '<rect x="24" y="84" width="162" height="184" rx="4"/>'
    tepe = '<path d="M24,226 C60,204 120,206 186,222 L186,268 L24,268 Z"/>'
    bulut = ''
    for cx, cy, s_ in ((60, 110, 1.0), (150, 104, 0.8)):
        d = f'M{cx - 24 * s_},{cy + 8 * s_}'
        for dx, dy in ((-18, -8), (-6, -16), (8, -14), (20, -4)):
            d += f' A{10 * s_},{10 * s_} 0 0 1 {cx + (dx + 10) * s_},{cy + (dy + 4) * s_}'
        d += f' A8,8 0 0 1 {cx + 24 * s_},{cy + 8 * s_} Z'
        bulut += f'<path d="{d}"/>'
    koyun = ''
    cx, cy = 100, 178
    d = f'M{cx - 34},{cy}'
    pts = [(-30, -16), (-16, -26), (0, -28), (16, -26), (30, -16), (36, 0), (30, 16), (14, 22), (-4, 22), (-20, 20), (-34, 0)]
    for px, py in pts:
        d += f' A9,9 0 0 1 {cx + px},{cy + py}'
    koyun += f'<path d="{d} Z"/>'
    for x in (80, 92, 110, 122):
        koyun += f'<rect x="{x - 3}" y="{cy + 18}" width="6" height="18" rx="2"/>'
    koyun += ('<ellipse cx="140" cy="166" rx="12" ry="15"/>' + '<ellipse cx="131" cy="156" rx="6" ry="3" transform="rotate(-30 131 156)"/>'
              + daire(144, 162, 1.6, ' fill="#222"') + '<path d="M142,174 q4,3 8,0" fill="none"/>')
    cali = ''
    for cx2, s_ in ((40, 1.0), (172, 0.9)):
        d = f'M{cx2 - 14 * s_},238'
        for dx, dy in ((-10, -10), (0, -18), (10, -10)):
            d += f' A{8 * s_},{8 * s_} 0 0 1 {cx2 + (dx + 4) * s_},{238 + dy * s_}'
        d += f' A{7 * s_},{7 * s_} 0 0 1 {cx2 + 14 * s_},238 Z'
        cali += f'<path d="{d}"/>'
    return boyama(g(orn, kal=0.4) + g(sun, kal=0.6) + g(cer, kal=1.0) + g(tepe, kal=0.9) + g(bulut + cali, kal=1.0)
                  + g(koyun, kal=1.1))


def van_gogh_kafe():
    """Gece Kafe Terası (Vincent van Gogh, 1888) esinli yeniden çizim: dar bir taş sokakta, büyük sarı tentenin
    altında masalar ve sandalyeler; sağda ve solda pencereli evler, ortada derinleşen sokak, üstte koyu mavi
    gökyüzünde iri yıldızlar. Van Gogh bu resmi gece, sokakta oturarak yaptı."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    gok = '<path d="M78,50 L150,50 L150,150 L120,160 L78,150 Z"/>'
    yildiz = ''
    for x, y, r in ((92, 66, 5), (118, 74, 4), (138, 60, 4.5), (104, 96, 3.6), (134, 104, 3.4), (90, 120, 3)):
        yildiz += daire(x, y, r) + daire(x, y, r + 3, ' fill="none" stroke-dasharray="1.4 1.4"')
    sol = ('<path d="M24,50 L78,50 L78,210 L24,232 Z"/>'
           '<path d="M24,50 L78,70 L78,120 L24,112 Z"/>'
           '<path d="M24,112 L78,120 L80,132 L24,130 Z"/>')
    sol += ''.join(f'<rect x="{x}" y="{y}" width="8" height="10"/>' for x, y in ((30, 58), (46, 62), (62, 66)))
    sag = '<path d="M150,50 L186,50 L186,232 L150,174 Z"/>'
    sag += ''.join(f'<path d="M{x},{y} L{x + 10},{y + 4} L{x + 10},{y + 18} L{x},{y + 14} Z"/>' for x, y in ((156, 66), (170, 72), (156, 100), (170, 106), (156, 134)))
    uzak = '<path d="M120,160 L120,118 L128,116 L128,158 Z M108,158 L108,128 L116,128 L116,160 Z"/>'
    yol_ = '<path d="M24,232 L78,210 L120,160 L150,174 L186,232 L186,270 L24,270 Z"/>'
    tas = ''
    for k in range(5):
        y = 238 + k * 7
        tas += ''.join(f'<ellipse cx="{x + (k % 2) * 7}" cy="{y}" rx="5.4" ry="2.6" fill="none"/>' for x in range(132, 184, 14))
    teras = '<path d="M24,232 L78,210 L108,182 L112,196 L80,228 L24,252 Z"/>'
    masa = ''
    for x, y, s_ in ((48, 228, 1.0), (76, 210, 0.8), (98, 194, 0.6)):
        masa += f'<ellipse cx="{x}" cy="{y}" rx="{11 * s_}" ry="{4 * s_}"/><path d="M{x},{y + 4 * s_} L{x},{y + 18 * s_}" fill="none"/>'
        masa += f'<path d="M{x - 18 * s_},{y + 18 * s_} L{x - 18 * s_},{y - 6 * s_} M{x - 18 * s_},{y + 6 * s_} L{x - 10 * s_},{y + 6 * s_} L{x - 10 * s_},{y + 18 * s_}" fill="none"/>'
        masa += f'<path d="M{x + 18 * s_},{y + 18 * s_} L{x + 18 * s_},{y - 6 * s_} M{x + 18 * s_},{y + 6 * s_} L{x + 10 * s_},{y + 6 * s_} L{x + 10 * s_},{y + 18 * s_}" fill="none"/>'
    tente = '<path d="M24,130 L80,132 L104,146 L100,160 L24,176 Z"/>'
    tente += '<path d="M24,176 q6,6 12,0 q6,6 12,0 q6,6 12,0 q6,6 12,0 q6,6 12,0 q6,6 12,0 L100,160" fill="none"/>'
    fener = '<path d="M84,170 L92,170 L94,180 L82,180 Z"/><path d="M88,162 L88,170" fill="none"/>'
    insan = daire(134, 196, 3) + '<path d="M131,199 L137,199 L138,214 L130,214 Z"/>' + daire(144, 200, 2.6) + '<path d="M141.5,203 L146.5,203 L147,216 L141,216 Z"/>'
    return boyama(g(o, kal=0.9) + g(gok, kal=0.9) + g(sol + sag + uzak, kal=0.9) + g(yol_, kal=0.9) + g(tas, kal=0.6)
                  + g(teras, kal=0.8) + g(tente + fener, kal=1.0) + g(masa, kal=0.8) + g(insan, kal=0.7) + g(yildiz, kal=0.8))


def klee_kedi_kus():
    """Kedi ve Kuş (Paul Klee, 1928) esinli yeniden çizim: sayfayı dolduran iri bir kedi yüzü; kocaman badem
    gözler, kalp biçiminde burun, uzun bıyıklar. Kedinin alnında küçük bir kuş var: kedinin aklındaki kuş.
    Klee çizgileri bir çocuğun çizgisi kadar sade ve cesurdu."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    bas = ('<path d="M40,150 C40,104 66,80 105,80 C144,80 170,104 170,150 C170,204 140,240 105,240 C70,240 40,204 40,150 Z"/>'
           '<path d="M50,110 L44,64 L80,88 Z M160,110 L166,64 L130,88 Z"/>')
    kulak_ic = '<path d="M52,100 L50,76 L70,90 Z M158,100 L160,76 L140,90 Z"/>'
    goz = ''
    for cx in (78, 132):
        goz += f'<path d="M{cx - 22},150 C{cx - 12},132 {cx + 12},132 {cx + 22},150 C{cx + 12},168 {cx - 12},168 {cx - 22},150 Z"/>'
        goz += f'<ellipse cx="{cx}" cy="150" rx="6" ry="13"/>'
        goz += daire(cx - 2, 144, 2, ' fill="#fff"')
    burun = '<path d="M105,196 C97,186 90,178 98,174 C102,172 105,176 105,178 C105,176 108,172 112,174 C120,178 113,186 105,196 Z"/>'
    agiz = '<path d="M105,196 L105,204 M105,204 C99,210 92,208 90,204 M105,204 C111,210 118,208 120,204" fill="none"/>'
    biyik = ''.join(f'<path d="M{x0},{y0} L{x1},{y1}" fill="none"/>' for x0, y0, x1, y1 in
                    ((88, 190, 30, 180), (88, 196, 28, 198), (88, 202, 32, 216), (122, 190, 180, 180), (122, 196, 182, 198), (122, 202, 178, 216)))
    kus = ('<path d="M92,112 C94,102 106,98 114,104 L122,100 L118,108 C116,116 104,120 96,118 Z"/>'
           '<path d="M96,118 L86,122 L92,112 Z"/>' + daire(112, 105, 1.4, ' fill="#222"')
           + '<path d="M100,110 C104,106 108,108 110,112" fill="none"/>')
    cizgi = '<path d="M40,244 L170,244" fill="none"/>'
    return boyama(g(o, kal=0.9) + g(bas, kal=1.2) + g(kulak_ic, kal=0.8) + g(goz, kal=1.0) + g(burun + agiz + biyik, kal=0.9)
                  + g(kus, kal=0.9) + g(cizgi, kal=0.6))


def origami_kedi():
    """Origami kedi yüzü: bir kare kâğıttan altı adımda. Kareyi köşegenden üçgen yap; üçgeni ikiye katlayıp aç;
    iki yan köşeyi yukarı katlayıp kulak yap; tepe ucunu aşağı katla; çevir; göz, burun ve bıyık çiz."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    T_ = '#F2C38B'
    a = []
    a.append(f'<path d="M32,78 L68,78 L68,114 L32,114 Z" fill="{T_}"/>' + katla('M32,78 L68,114')
             + '<path d="M62,82 C70,90 70,100 64,108" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M90,84 L134,84 L112,112 Z" fill="{T_}"/>' + katla('M112,84 L112,112'))
    a.append(f'<path d="M152,84 L196,84 L174,112 Z" fill="{T_}"/>' + katla('M160,94 L168,84') + katla('M188,94 L180,84')
             + '<path d="M154,88 C152,78 156,72 162,72" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>'
             + '<path d="M194,88 C196,78 192,72 186,72" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M30,188 L70,188 L50,214 Z" fill="{T_}"/><path d="M34,188 L30,172 L44,188 Z M66,188 L70,172 L56,188 Z" fill="{T_}"/>'
             + katla('M42,204 L58,204') + '<path d="M50,216 C46,212 46,208 50,204" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M92,188 L132,188 L124,202 L100,202 Z" fill="{T_}"/><path d="M96,188 L92,172 L106,188 Z M128,188 L132,172 L118,188 Z" fill="{T_}"/>'
             + '<path d="M112,206 C118,200 118,194 112,190" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M154,188 L194,188 L186,202 L162,202 Z" fill="{T_}"/><path d="M158,188 L154,172 L168,188 Z M190,188 L194,172 L180,188 Z" fill="{T_}"/>'
             + daire(167, 193, 1.5, ' fill="#222"') + daire(181, 193, 1.5, ' fill="#222"')
             + '<path d="M172,197 L176,197 L174,199.5 Z" fill="#E5484D"/>'
             + '<path d="M168,198 L156,196 M168,200 L157,202 M180,198 L192,196 M180,200 L191,202" fill="none" stroke="#222" stroke-width="0.5"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    alt = '<rect x="60" y="250" width="22" height="22" fill="#F2C38B" stroke="#222" stroke-width="0.6"/>'
    alt += '<g transform="translate(96 261)">' + S._ok(-6, 0, 6) + '</g>'
    alt += '<g transform="translate(116 250)" stroke="#222" stroke-width="0.6"><path d="M0,0 L22,0 L11,11 Z" fill="#F2C38B"/></g>'
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + alt)


def kagit_tabak_balik():
    """Kâğıt tabaktan balık: karton tabakta kalıptaki üçgen dilimi kes; açılan boşluk balığın ağzı olur. Kesilen
    üçgeni karşı tarafa ters yapıştır: kuyruk olur. Göz, pul ve yüzgeç çiz, boya. Solda kalıp, sağda bitmiş
    balık, altta üç adım kutusu."""
    kal = daire(64, 118, 42) + daire(64, 118, 33, ' fill="none" stroke="#bbb"')
    kes = kesik('M64,118 L106,99 M64,118 L106,137')
    kes += '<path d="M96,104 C100,112 100,124 96,132" fill="none" stroke="#C8553D" stroke-width="0.7"/>'
    mak = ('<g transform="translate(104 146) rotate(-20)"><path d="M0,-3 L14,-3 L14,3 L0,3 Z M14,-3 L20,-6 M14,3 L20,6" fill="#fff" stroke="#222" stroke-width="0.6"/>'
           '<circle cx="-4" cy="-5" r="3.4" fill="none" stroke="#222" stroke-width="0.6"/><circle cx="-4" cy="5" r="3.4" fill="none" stroke="#222" stroke-width="0.6"/></g>')
    ornek = ('<path d="M196,166 L150,166 A30,30 0 1 1 196,166 Z" fill="#8FC7F0" stroke="#222"/>'
             '<path d="M196,166 A30,30 0 0 1 150,166 Z" fill="#8FC7F0"/>')
    ornek = ('<path d="M168,152 L196,139 A30,30 0 1 0 196,165 Z" fill="#8FC7F0" stroke="#222"/>'
             '<path d="M140,152 L126,138 L130,152 L126,166 Z" fill="#F28C28" stroke="#222"/>'
             + daire(178, 140, 2.6, ' fill="#fff" stroke="#222"') + daire(178, 140, 1.2, ' fill="#222"')
             + ''.join(f'<path d="M{x},{y} q4,-4 8,0" fill="none" stroke="#2C6FB0" stroke-width="0.6"/>' for x in (148, 158) for y in (144, 154, 164))
             + '<path d="M160,128 C164,120 172,120 176,124 L168,130 Z" fill="#F28C28" stroke="#222"/>'
             + ''.join(daire(x, y, r, ' fill="none" stroke="#3D7FE0" stroke-width="0.6"') for x, y, r in ((190, 116, 2.4), (193, 108, 1.6))))
    adim = ''
    kut = [(24, 200), (78, 200), (132, 200)]
    for i, (x, y) in enumerate(kut):
        adim += f'<rect x="{x}" y="{y}" width="48" height="62" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        adim += f'<circle cx="{x + 6}" cy="{y + 6}" r="3.8" fill="#C8553D" stroke="none"/>'
        adim += f'<text x="{x + 6}" y="{y + 8}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="5.5" fill="#fff">{i + 1}</text>'
    adim += daire(48, 234, 16, ' fill="#fff" stroke="#222" stroke-width="0.6"') + '<path d="M48,234 L64,226 M48,234 L64,242" fill="none" stroke="#C8553D" stroke-width="0.6" stroke-dasharray="1.6 1"/>'
    adim += ('<path d="M102,234 L118,226 A16,16 0 1 0 118,242 Z" fill="#fff" stroke="#222" stroke-width="0.6"/>'
             '<path d="M112,250 L122,246 L122,254 Z" fill="#fff" stroke="#222" stroke-width="0.6"/>')
    adim += ('<path d="M160,234 L176,226 A16,16 0 1 0 176,242 Z" fill="#8FC7F0" stroke="#222" stroke-width="0.6"/>'
             '<path d="M144,234 L136,226 L138,234 L136,242 Z" fill="#F28C28" stroke="#222" stroke-width="0.6"/>'
             + daire(166, 228, 1.4, ' fill="#222"'))
    oklar = ''.join(S._ok(x, 231, 4) for x in (74.5, 128.5))
    return kes_kagit(g(kal, kal=1.0) + kes + mak + g(ornek, kal=0.7) + g(adim, kal=0.6) + oklar)


def ekose():
    """Ekose (tartan, İskoçya): yünlü kumaşta dikey ve yatay renkli şeritler birbirini keser; kesiştikleri yerde
    karışık renkli kareler çıkar. Aynı şerit sırası hem enine hem boyuna tekrar eder. Burada geniş, orta ve ince
    şeritlerle bir atkı; altta saçaklar."""
    o = '<rect x="24" y="50" width="162" height="200"/>'
    band = ''
    # tekrar eden şerit düzeni (başlangıç, genişlik), 54 mm'de bir
    dz = [(0, 16), (24, 7), (38, 4)]
    for t in range(3):
        for b, w in dz:
            x = 24 + t * 54 + b
            if x + w <= 186:
                band += f'<rect x="{x}" y="50" width="{w}" height="200" fill="none"/>'
    for t in range(4):
        for b, w in dz:
            y = 50 + t * 54 + b
            if y + w <= 250:
                band += f'<rect x="24" y="{y}" width="162" height="{w}" fill="none"/>'
    ince = ''
    for t in range(3):
        x = 24 + t * 54 + 50
        if x < 186:
            ince += f'<path d="M{x},50 L{x},250" fill="none" stroke-dasharray="2 1.2"/>'
    for t in range(4):
        y = 50 + t * 54 + 50
        if y < 250:
            ince += f'<path d="M24,{y} L186,{y}" fill="none" stroke-dasharray="2 1.2"/>'
    sac = ''.join(f'<path d="M{x},250 L{x - 1},266 M{x + 3},250 L{x + 4},266" fill="none"/>' for x in range(28, 184, 8))
    return boyama(g(o, kal=1.1) + g(band, kal=0.8) + g(ince, kal=0.5) + g(sac, kal=0.6))


def hawaii_yorgani():
    """Hawaii yorganı (kapa kuiki): tek renk kumaştan kâğıt keser gibi katlanıp kesilen büyük bir desen, beyaz
    zeminin üstüne dikilir. En sevilen motif ekmek ağacı (ulu) yaprağıdır. Ortada sekiz yapraklı madalyon,
    kenarda yapraklı bir sarmaşık bordür; desenin çevresinde dalga dalga 'yankı' dikişleri."""
    o = '<rect x="24" y="52" width="162" height="216" rx="3"/>' + '<rect x="32" y="60" width="146" height="200" rx="2" fill="none"/>'
    cx, cy = 105, 160
    sag = [(5, -12), (12, -20), (20, -18), (14, -30), (24, -38), (17, -46), (24, -56), (12, -60), (8, -70), (2, -74)]
    pts = [(0, -8)] + sag + [(0, -78)] + [(-x, y) for x, y in reversed(sag)]
    yap = ''
    for k in range(8):
        a = k * 45
        yap += f'<g transform="translate({cx} {cy}) rotate({a}) scale(0.6 0.82)">' + poly(pts) + '</g>'
        yap += f'<g transform="translate({cx} {cy}) rotate({a}) scale(0.6 0.82)"><path d="M0,-10 L0,-66" fill="none"/></g>'
    orta = daire(cx, cy, 12) + daire(cx, cy, 5)
    yanki = ''.join(daire(cx, cy, r, ' fill="none" stroke-dasharray="1.6 1.6"') for r in (68, 72))
    bord = ''
    for x0, y0, x1, y1 in ((40, 66, 170, 66), (40, 254, 170, 254)):
        d = f'M{x0},{y0}'
        for k in range(13):
            d += f' q5,{-4 if k % 2 else 4} 10,0'
        bord += f'<path d="{d}" fill="none"/>'
        for k in range(13):
            x = x0 + 5 + k * 10
            bord += yaprak(x, y0, 0, 6, -60 if k % 2 else 60, 2.2) if y0 < 100 else yaprak(x, y0, 0, 6, 60 if k % 2 else -60, 2.2)
    for x0 in (38, 172):
        d = f'M{x0},74'
        for k in range(17):
            d += f' q{-4 if k % 2 else 4},5 0,10.4'
        bord += f'<path d="{d}" fill="none"/>'
    kose = ''.join(daire(x, y, 4) + ''.join(yaprak(x, y, 4, 9, a, 2.4) for a in range(0, 360, 90)) for x, y in ((40, 66), (170, 66), (40, 254), (170, 254)))
    return boyama(g(o, kal=1.0) + g(bord, kal=0.7) + g(kose, kal=0.7) + g(yanki, kal=0.5) + g(yap, kal=1.0) + g(orta, kal=0.9))


def pipetle_ufleme():
    """Pipetle boya üfleme: kâğıda sulu boyadan bir damla koy, pipetle üfle; boya ince kollara ayrılarak dallanır.
    Üstte pipet, damla ve üflenmiş renkli örnekler. Altta üflenen boyanın saç ve dal olacağı sahne: iki ağaç
    gövdesi ve saçı olmayan iki gülen yüz. Üflenmiş dallar önce kesik çizgiyle gösterildi."""
    def dal(x, y, a, L, n, renk=None):
        if n == 0 or L < 3:
            return ''
        import math as _m
        x2, y2 = x + L * _m.cos(_m.radians(a)), y + L * _m.sin(_m.radians(a))
        st = f' stroke="{renk}"' if renk else ' stroke-dasharray="1.6 1.2"'
        s_ = f'<path d="M{f(x)},{f(y)} L{f(x2)},{f(y2)}" fill="none"{st}/>'
        return s_ + dal(x2, y2, a - 26, L * 0.68, n - 1, renk) + dal(x2, y2, a + 24, L * 0.7, n - 1, renk)
    ust = '<rect x="24" y="50" width="162" height="50" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
    ust += ('<path d="M30,66 L66,80" fill="none" stroke="#E5484D" stroke-width="2.6" stroke-linecap="round"/>'
            '<path d="M30,66 L66,80" fill="none" stroke="#fff" stroke-width="1.2" stroke-dasharray="3 3"/>')
    ust += f'<circle cx="76" cy="84" r="4" fill="{MAVI}" stroke="none"/>'
    ust += ''.join(f'<path d="M{70 + k * 3},{74 - k * 2} q2,-2 4,0" fill="none" stroke="#999" stroke-width="0.5"/>' for k in range(3))
    ust += S._ok(92, 76, 6)
    ust += '<g stroke-width="0.9" stroke-linecap="round">' + dal(122, 96, -90, 18, 5, MAVI) + dal(164, 96, -95, 16, 5, MOR) + '</g>'
    alt = '<rect x="24" y="106" width="162" height="162" rx="4"/>'
    alt += '<path d="M24,240 C70,232 130,246 186,236 L186,268 L24,268 Z"/>'
    govde = '<path d="M50,240 L54,196 L48,184 M54,196 L60,182 M54,196 L58,240" fill="none"/>'
    govde += '<path d="M48,240 C52,226 52,210 52,196 L56,196 C56,212 58,228 60,240 Z"/>'
    govde += '<path d="M152,238 C156,222 156,206 156,192 L160,192 C160,208 162,222 166,238 Z"/>'
    yuz = ''
    for x, y in ((92, 206), (124, 206)):
        yuz += daire(x, y, 14) + daire(x - 5, y - 3, 1.6, ' fill="#222"') + daire(x + 5, y - 3, 1.6, ' fill="#222"')
        yuz += f'<path d="M{x - 6},{y + 4} C{x - 3},{y + 9} {x + 3},{y + 9} {x + 6},{y + 4}" fill="none"/>'
        yuz += f'<path d="M{x - 8},{y + 14} L{x - 12},{y + 34} L{x + 12},{y + 34} L{x + 8},{y + 14} Z"/>'
    orn = '<g stroke="#888" stroke-width="0.6">' + dal(54, 196, -100, 22, 5) + dal(92, 192, -110, 14, 4) + dal(92, 192, -70, 14, 4) + '</g>'
    return boyama(g(ust, kal=0.6) + g(alt, kal=1.0) + g(govde, kal=0.9) + g(yuz, kal=0.9) + orn)


def ip_ile_boyama():
    """İple boyama (ip çekme): bir ipi boyaya batırıp kâğıdın bir yarısına kıvrımlı koy, kâğıdı kapat, elinle
    bastırırken ipi çek. Açınca iki yanı aynı, kelebek ya da çiçek gibi süslü bir şekil çıkar. Üstte adımlar ve
    renkli bir örnek; altta ortadan katlanmış kâğıt üstünde boyanacak büyük aynalı ip desenleri."""
    ust = ''
    for i, x in enumerate((24, 80, 136)):
        ust += f'<rect x="{x}" y="50" width="50" height="50" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
    ust += ('<rect x="34" y="60" width="30" height="34" fill="#fff" stroke="#222" stroke-width="0.6"/>'
            '<path d="M49,60 L49,94" fill="none" stroke="#3D7FE0" stroke-width="0.6" stroke-dasharray="4 1.4 0.8 1.4"/>'
            f'<path d="M50,90 C60,82 52,74 60,68 C56,64 58,60 62,56" fill="none" stroke="{MOR}" stroke-width="1.2"/>')
    ust += ('<path d="M94,62 L120,62 L120,94 L94,94 Z" fill="#fff" stroke="#222" stroke-width="0.6"/>'
            f'<path d="M120,60 C126,56 128,52 130,52" fill="none" stroke="{MOR}" stroke-width="1.2"/>'
            + S._ok(124, 56, 5))
    ust += f'<g fill="none" stroke-width="1.1"><path d="M161,94 C150,82 140,84 144,72 C148,62 156,70 161,60" stroke="{MOR}"/>'
    ust += f'<path d="M161,94 C172,82 182,84 178,72 C174,62 166,70 161,60" stroke="{MOR}"/>'
    ust += f'<path d="M161,90 C154,84 150,76 156,74" stroke="{KIRMIZI}"/><path d="M161,90 C168,84 172,76 166,74" stroke="{KIRMIZI}"/></g>'
    ust += ''.join(S._ok(x, 75, 4) for x in (77, 133))
    alt = '<rect x="24" y="106" width="162" height="162" rx="4"/>' + katla('M105,108 L105,266')

    def ayna(d):
        return f'<path d="{d}" fill="none"/><path d="{d}" fill="none" transform="translate(210 0) scale(-1 1)"/>'
    desen = ''
    desen += ayna('M105,250 C92,236 70,244 64,226 C58,208 86,206 90,220 C92,230 80,232 78,224')
    desen += ayna('M105,228 C96,206 60,206 52,184 C44,160 74,150 84,166 C92,178 80,190 72,182')
    desen += ayna('M105,196 C98,176 76,170 80,150 C84,130 104,138 98,152')
    desen += ayna('M105,150 C96,140 88,124 96,114 C102,108 110,114 104,122')
    desen += ayna('M105,236 C86,224 54,232 40,216 C30,204 40,188 52,196')
    desen += ayna('M105,170 C80,170 60,132 42,138 C30,142 32,158 44,156')
    return boyama(g(ust, kal=0.6) + g(alt, kal=1.0) + g(desen, kal=1.2))


def van_gogh_sandalye():
    """Vincent'in Sandalyesi (Vincent van Gogh, 1888) esinli yeniden çizim: kırmızı karo döşemede, hasır oturaklı
    basit tahta bir sandalye; oturakta pipo ve tütün kesesi. Arkada köşede filizlenmiş soğanlarla dolu bir
    kutu ve bir kapı. Van Gogh Arles'daki sarı evinde kendi sandalyesini çizdi."""
    o = '<rect x="24" y="50" width="162" height="220"/>'
    duvar = '<path d="M24,50 L186,50 L186,142 L24,150 Z"/>'
    kapi = '<path d="M30,50 L30,149 L70,147 L70,50" fill="none"/><path d="M36,60 L64,60 L64,100 L36,100 Z M36,108 L64,108 L64,140 L36,141 Z" fill="none"/>'
    kapi += daire(66, 122, 1.6)
    yer = '<path d="M24,150 L186,142 L186,270 L24,270 Z"/>'
    karo = ''
    for k in range(-6, 14):
        x0 = 24 + k * 16
        karo += f'<path d="M{x0},150 L{x0 + 80},270" fill="none"/>'
        karo += f'<path d="M{x0 + 110},145 L{x0 + 30},270" fill="none"/>'
    karo = f'<g clip-path="url(#vgs)">{karo}</g>'
    klip = '<defs><clipPath id="vgs"><path d="M24,150 L186,142 L186,270 L24,270 Z"/></clipPath></defs>'
    kutu = '<path d="M140,128 L178,126 L180,150 L142,152 Z"/><path d="M140,128 L148,120 L184,118 L178,126" fill="#fff"/>'
    sogan = ''
    for x in (148, 158, 168):
        sogan += f'<ellipse cx="{x}" cy="124" rx="5" ry="4"/>'
        sogan += f'<path d="M{x},120 C{x - 2},112 {x - 1},106 {x - 3},100 M{x},120 C{x + 2},110 {x + 4},106 {x + 5},102" fill="none"/>'
    bacak = ('<path d="M66,246 L70,186 L76,186 L72,248 Z"/>'
             '<path d="M140,246 L134,186 L140,186 L146,248 Z"/>'
             '<path d="M86,222 L90,180 L95,180 L91,224 Z"/>'
             '<path d="M120,222 L116,180 L121,180 L125,224 Z"/>')
    cap = '<path d="M72,228 L142,230 L142,234 L72,232 Z"/><path d="M90,210 L122,210 L122,213 L90,213 Z"/>'
    arka = ('<path d="M86,180 L84,92 L90,92 L92,180 Z"/><path d="M120,180 L122,92 L128,92 L126,180 Z"/>'
            '<path d="M86,110 L124,110 L124,116 L86,116 Z"/><path d="M86,134 L124,134 L124,140 L86,140 Z"/>')
    oturak = '<path d="M68,186 L92,170 L124,170 L146,186 Z"/>'
    hasir = ''.join(f'<path d="M{70 + k * 7.6},{185} L{92 + k * 3.2},{171}" fill="none"/>' for k in range(10))
    pipo = ('<path d="M96,178 L118,174 L118,177 L98,181 Z"/><path d="M116,170 L124,169 L124,178 L117,179 Z"/>'
            '<path d="M102,182 C100,176 108,174 112,178 C114,182 108,186 102,182 Z"/>')
    imza = '<path d="M146,124 L150,118 L154,124 M156,118 L156,124" fill="none"/>'
    return boyama(klip + g(o, kal=0.9) + g(duvar, kal=0.9) + g(kapi, kal=0.8) + g(yer, kal=0.9) + g(karo, kal=0.55)
                  + g(kutu, kal=0.8) + g(sogan, kal=0.7) + g(bacak + cap, kal=0.95) + g(arka, kal=0.95) + g(oturak, kal=1.0)
                  + g(hasir, kal=0.5) + g(pipo, kal=0.8) + g(imza, kal=0.4))


def klee_senecio():
    """Senecio (Paul Klee, 1922) esinli yeniden çizim: sayfayı dolduran yuvarlak bir yüz, içi dikey ve yatay
    çizgilerle renkli yamalara bölünmüş. Bir kaş kocaman bir kemer, gözler daire ve içinde küçük kare, ağız
    küçücük bir dikdörtgen. Arkada kareli bir zemin ve altta boyun."""
    import math as _m
    o = '<rect x="24" y="50" width="162" height="220"/>'
    zem = ''
    for x in (60, 150):
        zem += f'<path d="M{x},50 L{x},270" fill="none"/>'
    for y in (100, 240):
        zem += f'<path d="M24,{y} L186,{y}" fill="none"/>'
    cx, cy, r = 105, 150, 66
    boyun = '<path d="M88,206 L86,270 L124,270 L122,206 Z"/><path d="M86,244 L124,244" fill="none"/>'
    yuz = daire(cx, cy, r)
    bol = ''
    for x in (70, 105, 140):
        h = _m.sqrt(r * r - (x - cx) ** 2)
        bol += f'<path d="M{x},{f(cy - h)} L{x},{f(cy + h)}" fill="none"/>'
    for y in (112, 178):
        w = _m.sqrt(r * r - (y - cy) ** 2)
        bol += f'<path d="M{f(cx - w)},{y} L{f(cx + w)},{y}" fill="none"/>'
    kas = '<path d="M112,128 C114,104 138,98 150,112" fill="none"/>'
    goz = daire(82, 136, 11) + daire(132, 136, 11)
    goz += '<rect x="78" y="132" width="8" height="8"/>' + poly([(132, 130), (137, 140), (127, 140)])
    burun = '<path d="M107,142 C110,152 110,160 104,166" fill="none"/>'
    agiz = '<rect x="98" y="180" width="14" height="6"/>'
    yanak = daire(72, 170, 6) + daire(140, 170, 6)
    return boyama(g(o, kal=0.9) + g(zem, kal=0.7) + g(boyun, kal=1.0) + g(yuz, kal=1.2) + g(bol, kal=0.6)
                  + g(kas, kal=1.1) + g(goz, kal=1.0) + g(burun + agiz + yanak, kal=0.9))


def origami_penguen():
    """Origami penguen: bir yüzü siyah, bir yüzü beyaz kare kâğıttan altı adımda. Kareyi baklava gibi koy, ortadan
    katlayıp aç; iki yanı ortaya katla (beyaz göbek görünür); alt ucu yukarı katla; üst ucu aşağı katla (baş ve
    gaga); ikiye katla ve çevir; göz çiz."""
    o = ''
    kutular = [(22, 50), (84, 50), (146, 50), (22, 152), (84, 152), (146, 152)]
    for i, (x, y) in enumerate(kutular):
        o += f'<rect x="{x}" y="{y}" width="56" height="92" rx="4" fill="none" stroke="#ccc" stroke-width="0.6"/>'
        o += f'<circle cx="{x + 7}" cy="{y + 7}" r="4.2" fill="#C8553D" stroke="none"/>'
        o += f'<text x="{x + 7}" y="{y + 9.2}" text-anchor="middle" font-family="\'Baloo 2\', sans-serif" font-weight="800" font-size="6" fill="#fff">{i + 1}</text>'
    Sy, B = '#3A3F4B', '#fff'
    a = []
    a.append(f'<path d="M50,70 L70,96 L50,122 L30,96 Z" fill="{Sy}"/>' + katla('M50,70 L50,122'))
    a.append(f'<path d="M112,70 L132,96 L112,122 L92,96 Z" fill="{B}"/>' + katla('M112,70 L104,96 L112,122') + katla('M112,70 L120,96 L112,122')
             + '<path d="M95,104 C98,110 102,110 105,104" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>'
             + '<path d="M129,104 C126,110 122,110 119,104" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M174,70 L182,96 L174,122 L166,96 Z" fill="{B}"/><path d="M174,70 L166,96 L158,96 Z M174,70 L182,96 L190,96 Z" fill="{Sy}"/>'
             + f'<path d="M166,96 L174,122 L158,96 Z M182,96 L174,122 L190,96 Z" fill="{Sy}"/>' + katla('M166,112 L182,112')
             + '<path d="M174,124 C178,120 178,116 174,113" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M50,172 L58,198 L50,210 L42,198 Z" fill="{B}"/><path d="M50,172 L42,198 L34,198 L46,214 L50,210 Z M50,172 L58,198 L66,198 L54,214 L50,210 Z" fill="{Sy}"/>'
             + '<path d="M44,212 L56,212 L50,220 Z" fill="#F28C28"/>' + katla('M44,184 L56,184')
             + '<path d="M50,168 C46,172 46,178 50,182" fill="none" stroke="#3D7FE0" stroke-width="0.7"/>')
    a.append(f'<path d="M104,184 L120,184 L122,198 L112,214 L102,198 Z" fill="{B}"/><path d="M104,184 L102,198 L94,198 L108,216 L112,214 L102,198 Z M120,184 L122,198 L130,198 L116,216 L112,214 L122,198 Z" fill="{Sy}"/>'
             + f'<path d="M104,184 L120,184 L112,194 Z" fill="{Sy}"/><path d="M109,190 L115,190 L112,196 Z" fill="#F28C28"/>'
             + '<path d="M108,218 L116,218 L112,224 Z" fill="#F28C28"/>')
    a.append(f'<path d="M166,182 L182,182 L186,198 L174,218 L162,198 Z" fill="{Sy}"/><path d="M168,190 L180,190 L182,200 L174,214 L166,200 Z" fill="{B}"/>'
             + '<path d="M171,188 L177,188 L174,194 Z" fill="#F28C28"/>' + daire(169, 185, 1.4, ' fill="#fff"') + daire(179, 185, 1.4, ' fill="#fff"')
             + daire(169, 185, 0.6, ' fill="#222"') + daire(179, 185, 0.6, ' fill="#222"')
             + '<path d="M166,218 L172,218 L169,222 Z M176,218 L182,218 L179,222 Z" fill="#F28C28"/>')
    oklar = ''.join(S._ok(x, y, 5) for x, y in ((79.5, 96), (141.5, 96), (79.5, 198), (141.5, 198)))
    alt = '<rect x="60" y="250" width="11" height="22" fill="#3A3F4B" stroke="#222" stroke-width="0.6"/><rect x="71" y="250" width="11" height="22" fill="#fff" stroke="#222" stroke-width="0.6"/>'
    alt += '<g transform="translate(96 261)">' + S._ok(-6, 0, 6) + '</g>'
    alt += '<g transform="translate(116 246)" stroke="#222" stroke-width="0.6"><path d="M11,0 L20,14 L11,28 L2,14 Z" fill="#3A3F4B"/><path d="M11,8 L15,16 L11,24 L7,16 Z" fill="#fff"/></g>'
    return S.kagit(S.isaret('adim_adim'), g(o + ''.join(a), kal=0.9) + oklar + alt)


def yirtma_kolaj():
    """Yırtma kolaj: renkli kâğıtları makas kullanmadan elle yırtıp parçaları yapıştırarak resim yapmak. Yırtık
    kenarlar tüylü ve yumuşak görünür. Üstte yırtılmış renkli şeritler; altta yırtık kenarlı bölgelerden oluşan
    bir manzara kalıbı: gökyüzü, güneş, iki dağ, tepeler, deniz ve bir tekne."""
    import random
    rnd = random.Random(30)

    def yirtik(x0, y0, x1, y1, n=16, s_=1.6):
        pts = []
        for k in range(n + 1):
            t = k / n
            pts.append((x0 + (x1 - x0) * t + (rnd.random() - .5) * s_, y0 + (y1 - y0) * t + (rnd.random() - .5) * s_))
        return pts
    ust = ''
    for i, r in enumerate((KIRMIZI, SARI, MAVI, YESIL)):
        x = 30 + i * 38
        p = yirtik(x, 54, x + 30, 56, 10) + yirtik(x + 32, 74, x, 76, 10)
        ust += poly(p, ek=f'{_renkli(r)} stroke="none" opacity="0.85"')
    el = ('<path d="M170,60 C176,56 182,60 180,66 L176,76 L166,72 Z"/>'
          '<path d="M166,72 L160,80" fill="none"/>')
    cer = '<rect x="24" y="84" width="162" height="184" rx="4"/>'
    gun = poly(yirtik(140, 100, 140, 100, 1, 0)) if False else ''
    gun = poly([(150 + 16 * math.cos(math.radians(a)) + (rnd.random() - .5) * 2, 112 + 16 * math.sin(math.radians(a)) + (rnd.random() - .5) * 2) for a in range(0, 360, 15)])
    dag = poly(yirtik(24, 190, 70, 118, 14) + yirtik(70, 118, 124, 190, 14), kapali=True)
    dag2 = poly(yirtik(90, 190, 132, 140, 12) + yirtik(132, 140, 186, 184, 12) + [(186, 190)], kapali=True)
    tepe = poly(yirtik(24, 196, 186, 188, 24) + [(186, 214)] + yirtik(186, 214, 24, 218, 24), kapali=True)
    deniz = poly(yirtik(24, 222, 186, 218, 24) + [(186, 268), (24, 268)], kapali=True)
    tekne = '<path d="M84,236 L124,236 L116,248 L92,248 Z"/><path d="M104,236 L104,206 L122,232 Z"/>'
    dalga = ''.join(f'<path d="M{x},{y} q4,-3 8,0" fill="none"/>' for x, y in ((40, 252), (140, 246), (160, 258), (56, 262)))
    bulut = poly(yirtik(40, 110, 76, 108, 10) + yirtik(76, 100, 40, 100, 10))
    return kes_kagit(g(ust, kal=0.5) + g(el, kal=0.6) + g(cer, kal=1.0) + g(gun + bulut, kal=0.9) + g(dag + dag2, kal=0.9)
                     + g(tepe, kal=0.9) + g(deniz, kal=0.9) + g(tekne + dalga, kal=0.9))


KAGITLAR = {
    'rangoli': rangoli, 'alpana': alpana, 'papel-picado': papel_picado, 'cini': cini, 'geometrik-yildiz': geometrik,
    'hohloma': hohloma, 'azulejo': azulejo, 'cin-kagit-kesme': jianzhi,
    'renk-cemberi': renk_cemberi, 'renk-karistirma': renk_karistirma, 'sicak-soguk': sicak_soguk,
    'ton-merdiveni': ton_merdiveni, 'suluboya-alistirma': suluboya_alistirma, 'pastel-alistirma': pastel_alistirma,
    'yildizli-gece': yildizli_gece, 'aycicekleri': aycicekleri, 'buyuk-dalga': buyuk_dalga,
    'japon-koprusu': japon_koprusu, 'hayat-agaci': hayat_agaci, 'arles-oda': arles_oda, 'kendi-yorumun': kendi_yorumun,
    'aslan-maskesi': aslan_maskesi, 'parmak-kuklalari': parmak_kuklalari, 'pop-up-kart': pop_up_kart,
    'origami-kopek': origami_kopek, 'kolaj-sekiller': kolaj_sekiller, 'kagit-tac': kagit_tac,
    'kente': kente, 'seigaiha': seigaiha, 'tamamlayici-renkler': tamamlayici, 'noktacilik': noktacilik,
    'saskin-kaplan': rousseau_kaplan, 'kandinsky-halkalar': kandinsky_halkalar, 'kagit-firildak': firildak,
    'kagit-fener': kagit_fener,
    'kilim': kilim, 'mola': mola, 'gokkusagi-sirasi': gokkusagi_sirasi, 'komsu-renkler': komsu_renkler,
    'kale-ve-gunes': klee_kale, 'mondrian-kompozisyon': mondrian, 'kagit-bebek-zinciri': kagit_bebek_zinciri,
    'spiral-kagit-yilan': kagit_yilan,
    'talavera': talavera, 'batik-kawung': batik, 'renkler-ve-duygular': duygu_renkleri, 'dogal-renkler': notr_renkler,
    'mavi-at': marc_mavi_at, 'koprude-sagnak': hiroshige_yagmur, 'kagit-kar-tanesi': kagit_kar_tanesi,
    'katla-kes-kelebek': kagit_kelebek,
    'rosemaling': rosemaling, 'matyo-nakisi': matyo, 'tek-renkli-resim': tek_renk,
    'gokyuzu-renkleri': gokyuzu_renkleri, 'meyvelerden-yuz': arcimboldo_yaz, 'kirmizi-fuji': hokusai_kirmizi_fuji,
    'akordeon-tirtil': akordeon_tirtil, 'origami-tilki': origami_tilki,
    'tenango': tenango, 'sashiko': sashiko, 'isik-ve-golge': isik_ve_golge, 'doku-alistirmasi': doku_alistirmasi,
    'badem-cicekleri': van_gogh_badem, 'karda-avcilar': bruegel_avcilar, 'kagit-ucak': kagit_ucak,
    'kup-kalibi': kup_kalibi,
    'wycinanki': wycinanki, 'buta': buta, 'uclu-uyum': uclu_uyum, 'renk-yanilsamasi': renk_yanilsamasi,
    'genc-tavsan': durer_tavsan, 'horoz-ve-ortanca': jakuchu_horoz, 'origami-kurbaga': origami_kurbaga,
    'kese-kagidi-kukla': kese_kagidi_kukla,
    'ndebele': ndebele, 'ebru-lale': ebru_lale, 'mevsim-renkleri': mevsim_renkleri, 'uzak-yakin': uzak_yakin,
    'gelincikler': monet_gelincik, 'balon': vallotton_balon, 'kagit-dokuma': kagit_dokuma,
    'origami-bardak': origami_bardak,
    'maori-koru': maori_koru, 'bogolan': bogolan, 'renk-ritmi': renk_ritmi, 'ten-renkleri': ten_renkleri,
    'elmalar-ve-portakallar': cezanne_elmalar, 'mavi-koltukta-kiz': cassatt_koltuk, 'origami-tekne': origami_tekne,
    'rulo-baykus': rulo_baykus,
    'shippo': shippo, 'kelt-dugumu': kelt_dugumu, 'tarama-ile-renk': tarama_ile_renk, 'acik-koyu': zemin_ve_figur,
    'susenler': van_gogh_susen, 'mavi-dansculer': degas_dansci, 'kagit-yelpaze': kagit_yelpaze,
    'kagit-halka-zincir': kagit_halka_zincir,
    'ikat': ikat, 'suzani': suzani, 'mozaik-renkler': mozaik_renkler, 'renk-gecisi': renk_gecisi,
    'saman-yiginlari': monet_saman, 'ruzgari-arkaya-almak': homer_ruzgar, 'kagit-helikopter': kagit_helikopter,
    'taumatrop': taumatrop,
    'kuba-kumasi': kuba_kumasi, 'hmong-nakisi': hmong_nakisi, 'mum-boya-direnci': mum_boya_direnci,
    'renkli-golgeler': renkli_golgeler, 'elma-agaci': klimt_elma, 'erik-bahcesi': hiroshige_erik,
    'kose-ayraci': kose_ayraci, 'origami-lale': origami_lale,
    'yunan-meandiri': yunan_meandiri, 'tapa-kumasi': tapa_kumasi, 'parmak-boyasi': parmak_boyasi,
    'renkli-kalem-katmanlama': renkli_kalem_katmani, 'durer-gergedan': durer_gergedan, 'sari-inek': marc_sari_inek,
    'origami-balina': origami_balina, 'sallanan-kagit-kus': sallanan_kus,
    'sadu-dokuma': sadu_dokuma, 'kantha-nakisi': kantha_nakisi, 'tuzlu-suluboya': tuzlu_suluboya,
    'sunger-boyama': sunger_boyama, 'gece-kafe-terasi': van_gogh_kafe, 'kedi-ve-kus': klee_kedi_kus,
    'origami-kedi': origami_kedi, 'kagit-tabak-balik': kagit_tabak_balik,
    'ekose': ekose, 'hawaii-yorgani': hawaii_yorgani, 'pipetle-ufleme': pipetle_ufleme,
    'ip-ile-boyama': ip_ile_boyama, 'vincentin-sandalyesi': van_gogh_sandalye, 'senecio': klee_senecio,
    'origami-penguen': origami_penguen, 'yirtma-kolaj': yirtma_kolaj,
}
