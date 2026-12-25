"""Kâğıt markası (Oguz, 25 Ara 2026): zeminde çok açık logo deseni (tram), sağ altta logo,
site adresi, App Store ve Google Play amblemleri ve ressamim.com'a giden QR kod.
Logo simge.png'deki palet + kalemin vektör çizimidir; Kâğıtlar dilsiz ve 11 dilde ortak olduğundan uygulama adı yazılmaz (adı dile göre değişiyor).
QR kodu sabit matris (qrcode, M düzeyi, https://ressamim.com/).
"""

KOYU = '#3a3a3a'
TRAM = '#ececec'
_QR = '1111111000100000101111111,1000001000100101001000001,1011101011010010101011101,1011101010100110001011101,1011101010011100001011101,1000001011110111101000001,1111111010101010101111111,0000000010101011100000000,1011111000000110001111100,0000100110011100100100010,0011101101011011111011011,0100100101010011011000001,1000101101101100011110111,1001000010000100110101010,1011101010011111101111011,1001010011010011110110001,1000111011110000111110100,0000000010001101100011000,1111111001000110101010111,1000001010001100100011011,1011101010001011111110111,1011101011100000011011111,1011101011011001010001101,1000001001110011101111001,1111111010110000010111111'.split(',')


def logo(x, y, s=1.0, opak=1.0, cizgi=KOYU, renkli=True):
    """Palet ve kalem. (x, y): sol üst köşe; s=1 iken yaklaşık 10×10 mm."""
    r = (lambda c: c) if renkli else (lambda c: 'none')
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{opak}" stroke="{cizgi}" stroke-width="0.45" '
            f'stroke-linejoin="round" stroke-linecap="round">'
            f'<ellipse cx="5" cy="5.3" rx="4.6" ry="3.7" fill="{r("#fdfbf6")}"/>'
            f'<circle cx="6.6" cy="7.2" r="0.75" fill="#fff"/>'
            f'<circle cx="2.9" cy="4.4" r="0.95" fill="{r("#7AA4D6")}" stroke="none"/>'
            f'<circle cx="4.8" cy="3.2" r="0.85" fill="{r("#E99AA8")}" stroke="none"/>'
            f'<circle cx="6.8" cy="3.4" r="0.75" fill="{r("#F2C66D")}" stroke="none"/>'
            f'<circle cx="2.7" cy="6.6" r="0.85" fill="{r("#8CC98F")}" stroke="none"/>'
            f'<g transform="translate(5.2 5.8) rotate(-38)">'
            f'<rect x="-4.2" y="-0.85" width="7" height="1.7" fill="{r("#F0B53D")}"/>'
            f'<path d="M2.8,-0.85 L4.9,0 L2.8,0.85 Z" fill="{r("#F3D9B1")}"/>'
            f'<path d="M4.25,-0.27 L4.9,0 L4.25,0.27 Z" fill="{cizgi}" stroke="none"/>'
            f'<rect x="-5.3" y="-0.85" width="1.1" height="1.7" fill="{r("#E7798A")}"/></g></g>')


def tram():
    """Zeminde çok açık, çapraz dizili logo deseni (boyamayı bozmaz, beyaz dolgulu şekillerin altında kalır).
    Saydamlık yerine açık gri çizgi: PDF'te saydamlık grubu oluşmaz, dosya küçük kalır."""
    out = []
    for j, y in enumerate(range(44, 270, 34)):
        for x in range(18 if j % 2 else 38, 196, 40):
            out.append(logo(x, y, 1.2, cizgi=TRAM, renkli=False).replace(' opacity="1.0"', ''))
    return ''.join(out)


def _rozet(x, y, w, yazi, simge):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="1.3" fill="#111"/>{simge}'
            f'<text x="{x + 6.1}" y="{y + 4.15}" font-family="Baloo 2" font-weight="700" font-size="2.8" fill="#fff">{yazi}</text>')


def _elma(x, y):
    return (f'<path transform="translate({x} {y}) scale(0.21)" fill="#fff" d="M17,13.6c0-2.8,2.3-4.2,2.4-4.3c-1.3-1.9-3.4-2.2-4.1-2.2'
            f'c-1.7-0.2-3.4,1-4.3,1c-0.9,0-2.2-1-3.7-1c-1.9,0-3.6,1.1-4.6,2.8c-2,3.4-0.5,8.5,1.4,11.3c0.9,1.4,2,2.9,3.5,2.8'
            f'c1.4-0.1,1.9-0.9,3.6-0.9c1.7,0,2.1,0.9,3.6,0.9c1.5,0,2.4-1.4,3.3-2.7c1-1.6,1.5-3.1,1.5-3.2C20,18.1,17,17,17,13.6z'
            f'M14.3,5.3c0.8-0.9,1.3-2.2,1.1-3.5c-1.1,0-2.4,0.7-3.2,1.7c-0.7,0.8-1.3,2.1-1.2,3.3C12.2,6.9,13.5,6.2,14.3,5.3z"/>')


def _ucgen(x, y):
    return (f'<g transform="translate({x} {y}) scale(0.95)"><path d="M0,0 L2.6,2.2 L0,4.4 Z" fill="#34A853"/>'
            f'<path d="M0,0 L3.6,2.2 L2.6,2.2 Z" fill="#4285F4"/><path d="M0,4.4 L3.6,2.2 L2.6,2.2 Z" fill="#EA4335"/>'
            f'<path d="M2.6,2.2 L3.6,2.2 L4.2,2.2" stroke="#FBBC04" stroke-width="0.7"/></g>')


def qr(x, y, boy):
    n = len(_QR)
    h = boy / n
    kare = ''.join(f'M{x + c * h:.2f},{y + r * h:.2f}h{h:.2f}v{h:.2f}h-{h:.2f}z'
                   for r, satir in enumerate(_QR) for c, b in enumerate(satir) if b == '1')
    return f'<rect x="{x - 0.8}" y="{y - 0.8}" width="{boy + 1.6}" height="{boy + 1.6}" fill="#fff"/><path d="{kare}" fill="#111"/>'


def _ikon(x, y, boy, simge):
    return f'<rect x="{x}" y="{y}" width="{boy}" height="{boy}" rx="{boy * 0.22:.2f}" fill="#111"/>{simge}'


def alt_blok():
    """Sağ alt köşede tek çerçeveli kart (x 128–198, y 279–295): logo | adres | App Store ve Google Play simgeleri | QR.
    Mağaza adları yazılmaz (Oguz: "sadece ikonları koy")."""
    x, y, w, h = 128, 279, 70, 16
    orta = y + h / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#fff" stroke="#d9d9d9" stroke-width="0.4"/>'
            + logo(x + 2, orta - 5.2, 1.04)
            + f'<text x="{x + 13}" y="{orta + 1.2}" font-family="Baloo 2" font-weight="800" font-size="3.1" fill="#444">ressamim.com</text>'
            + _ikon(x + 36, orta - 3.6, 7.2, _elma(x + 37.45, orta - 3.0))
            + _ikon(x + 44.6, orta - 3.6, 7.2, _ucgen(x + 46.6, orta - 2.2))
            + qr(x + w - 14.6, y + 2, 12))
