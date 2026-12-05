"""Çizimlerden otomatik etkinlik çıkarma: noktaları birleştir (dış hat) ve sayılarla boyama (bölgeler).

Çizim tarayıcıda (Playwright) 400×400 piksele çizilir, sonra numpy ile işlenir. Sonuçlar
arac/etkinlik_onbellek.json içinde saklanır; çizim değişmedikçe yeniden hesaplanmaz.
"""
import hashlib
import json
import math
import pathlib
import subprocess
import tempfile
from collections import deque

import numpy as np
from PIL import Image

from etkinlik_cizim import CIZIMLER

KOK = pathlib.Path(__file__).resolve().parent.parent
ONBELLEK = KOK / 'arac' / 'etkinlik_onbellek.json'
OLCEK = 2  # piksel / çizim birimi
BOY = 200 * OLCEK


def rasterle(isler):
    """isler: {ad: svg} -> {ad: np.ndarray (H,W,3)}"""
    with tempfile.TemporaryDirectory() as d:
        liste = []
        for ad, svg in isler.items():
            liste.append({'svg': svg, 'png': f'{d}/{ad}.png', 'w': BOY, 'h': BOY})
        (pathlib.Path(d) / 'l.json').write_text(json.dumps(liste))
        subprocess.run(['node', str(KOK / 'arac' / 'etkinlik_raster.js'), f'{d}/l.json'], check=True)
        return {ad: np.array(Image.open(f'{d}/{ad}.png').convert('RGB')) for ad in isler}


def _svg(ic, kenar=True):
    k = ' shape-rendering="crispEdges"' if not kenar else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{BOY}" height="{BOY}"{k}>'
            f'<rect width="200" height="200" fill="#fff"/>{ic}</svg>')


def _grup(ic, dolgu, kalinlik=3.3):
    return (f'<g fill="{dolgu}" stroke="#000" color="#000" stroke-width="{kalinlik}" stroke-linejoin="round" '
            f'stroke-linecap="round">{ic}</g>')


# ---------------- yardımcılar ----------------

def _bos_doldur(maske):
    """Kenardan ulaşılamayan boşlukları doldurur (siluet)."""
    h, w = maske.shape
    dis = np.zeros_like(maske)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if not maske[y, x] and not dis[y, x]:
                dis[y, x] = True
                q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if not maske[y, x] and not dis[y, x]:
                dis[y, x] = True
                q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and not maske[ny, nx] and not dis[ny, nx]:
                dis[ny, nx] = True
                q.append((ny, nx))
    return ~dis


def _asindir(maske, n):
    m = maske.copy()
    for _ in range(n):
        k = m.copy()
        k[1:, :] &= m[:-1, :]
        k[:-1, :] &= m[1:, :]
        k[:, 1:] &= m[:, :-1]
        k[:, :-1] &= m[:, 1:]
        m = k
    return m


def _en_buyuk_parca(maske):
    h, w = maske.shape
    etiket = np.zeros(maske.shape, dtype=np.int32)
    en, en_id, sayac = 0, 0, 0
    for y0, x0 in zip(*np.nonzero(maske)):
        if etiket[y0, x0]:
            continue
        sayac += 1
        q = deque([(y0, x0)])
        etiket[y0, x0] = sayac
        alan = 0
        while q:
            y, x = q.popleft()
            alan += 1
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and maske[ny, nx] and not etiket[ny, nx]:
                    etiket[ny, nx] = sayac
                    q.append((ny, nx))
        if alan > en:
            en, en_id = alan, sayac
    return etiket == en_id


def _hat(maske):
    """Moore komşuluğuyla dış hattı izler; [(x, y)] piksel, saat yönünde (ekranda)."""
    ys, xs = np.nonzero(maske)
    i = np.argmin(ys * 10000 + xs)
    bas = (int(xs[i]), int(ys[i]))
    komsu = [(-1, 0), (-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1)]
    h, w = maske.shape

    def dolu(x, y):
        return 0 <= x < w and 0 <= y < h and maske[y, x]
    hat = [bas]
    cur, geri = bas, 0  # geri: geldiğimiz yönün indeksi (batı)
    for _ in range(200000):
        bulundu = False
        for k in range(8):
            j = (geri + 1 + k) % 8
            nx, ny = cur[0] + komsu[j][0], cur[1] + komsu[j][1]
            if dolu(nx, ny):
                geri = (j + 4) % 8
                cur = (nx, ny)
                bulundu = True
                break
        if not bulundu or cur == bas:
            break
        hat.append(cur)
    return hat


def _rdp(pts, eps):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1e-9
    en, idx = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * pts[i][0] - dx * pts[i][1] + x2 * y1 - y2 * x1) / L
        if d > en:
            en, idx = d, i
    if en > eps:
        return _rdp(pts[:idx + 1], eps)[:-1] + _rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


def _kapali_rdp(pts, eps):
    # en uzak iki noktadan böl
    i = max(range(len(pts)), key=lambda k: (pts[k][0] - pts[0][0]) ** 2 + (pts[k][1] - pts[0][1]) ** 2)
    a = _rdp(pts[:i + 1], eps)
    b = _rdp(pts[i:] + [pts[0]], eps)
    return a[:-1] + b[:-1]


def _sadelestir(hat, n):
    """Kapalı hattı yaklaşık n köşeye indirger, sonra eksikse uzun kenarları böler."""
    lo, hi = 0.3, 60.0
    en_iyi = None
    for _ in range(30):
        orta = (lo + hi) / 2
        s = _kapali_rdp(hat, orta)
        if len(s) > n:
            lo = orta
        else:
            hi = orta
            en_iyi = s
    s = en_iyi or _kapali_rdp(hat, hi)
    s = [list(map(float, q)) for q in s]
    # birbirine çok yakın noktaları ayıkla (6 piksel = 3 birim)
    degisti = True
    while degisti and len(s) > 3:
        degisti = False
        for i in range(len(s)):
            if math.dist(s[i], s[(i + 1) % len(s)]) < 9:
                del s[(i + 1) % len(s)]
                degisti = True
                break
    while len(s) < n:
        k = max(range(len(s)), key=lambda i: math.dist(s[i], s[(i + 1) % len(s)]))
        a, b = s[k], s[(k + 1) % len(s)]
        s.insert(k + 1, [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2])
    return s


def _anahtar(*parca):
    return hashlib.sha1(json.dumps(parca, sort_keys=True).encode()).hexdigest()[:16]


def _onbellek():
    return json.loads(ONBELLEK.read_text()) if ONBELLEK.exists() else {}


# ---------------- noktaları birleştir ----------------

def _dis_svg(cz, dis):
    pc = CIZIMLER[cz]['parcalar']
    return ''.join(pc[i] for i in (dis if dis is not None else range(len(pc))))


def noktalar_cikar(istekler):
    """istekler: {ad: (cizim, nokta_sayisi[, dış hat parçaları[, iç parçalar]])}
    -> {ad: {'noktalar': [...], 'kirp': [...]}} (çizim birimi)."""
    ob = _onbellek()
    sonuc, gerek = {}, {}
    for ad, istek in istekler.items():
        cz, n = istek[0], istek[1]
        dis = istek[2] if len(istek) > 2 else None
        k = _anahtar('nokta3', _dis_svg(cz, dis), n)
        if k in ob:
            sonuc[ad] = ob[k]
        else:
            gerek[ad] = (cz, n, k, dis)
    if gerek:
        resim = rasterle({ad: _svg(_grup(_dis_svg(cz, dis), '#000')) for ad, (cz, n, k, dis) in gerek.items()})
        for ad, (cz, n, k, dis) in gerek.items():
            koyu = resim[ad].mean(axis=2) < 128
            silu = _en_buyuk_parca(_bos_doldur(koyu))
            hat = _hat(silu)
            pts = _sadelestir(hat, n)
            # saat yönü (ekran koordinatı, y aşağı): alan > 0
            alan = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1]
                       for i in range(len(pts)))
            if alan < 0:
                pts.reverse()
            ust = min(range(len(pts)), key=lambda i: (pts[i][1], pts[i][0]))
            pts = pts[ust:] + pts[:ust]
            ic = _asindir(silu, 9)
            ic = _en_buyuk_parca(ic) if ic.any() else ic
            kirp = _kapali_rdp(_hat(ic), 0.8) if ic.any() else []
            # piksel merkezinden çizim birimine; hat dış kenarda, çizgi ortasına 1,6 birim içeri çek
            cx = sum(q[0] for q in pts) / len(pts)
            cy = sum(q[1] for q in pts) / len(pts)
            np_ = []
            for x, y in pts:
                X, Y = (x + .5) / OLCEK, (y + .5) / OLCEK
                dx, dy = cx / OLCEK - X, cy / OLCEK - Y
                L = math.hypot(dx, dy) or 1
                np_.append([round(X + dx / L * 1.6, 1), round(Y + dy / L * 1.6, 1)])
            v = {'noktalar': np_, 'kirp': [[round((x + .5) / OLCEK, 1), round((y + .5) / OLCEK, 1)] for x, y in kirp]}
            ob[k] = v
            sonuc[ad] = v
        ONBELLEK.write_text(json.dumps(ob))
    return sonuc


# ---------------- sayılarla boyama ----------------

def _renk_kodu(i):
    return (40 + (i * 37) % 200, 60 + (i * 91) % 180, 50 + (i * 53) % 190)


def _uzaklik(maske):
    """Kare-satranç (chamfer 3-4) uzaklık dönüşümü, piksel/3 birimi."""
    h, w = maske.shape
    B = 10 ** 6
    d = np.where(maske, B, 0).astype(np.int64)
    for y in range(h):
        for x in range(w):
            if d[y, x]:
                v = d[y, x]
                if y > 0:
                    v = min(v, d[y - 1, x] + 3)
                    if x > 0:
                        v = min(v, d[y - 1, x - 1] + 4)
                    if x < w - 1:
                        v = min(v, d[y - 1, x + 1] + 4)
                if x > 0:
                    v = min(v, d[y, x - 1] + 3)
                d[y, x] = v
    for y in range(h - 1, -1, -1):
        for x in range(w - 1, -1, -1):
            if d[y, x]:
                v = d[y, x]
                if y < h - 1:
                    v = min(v, d[y + 1, x] + 3)
                    if x < w - 1:
                        v = min(v, d[y + 1, x + 1] + 4)
                    if x > 0:
                        v = min(v, d[y + 1, x - 1] + 4)
                if x < w - 1:
                    v = min(v, d[y, x + 1] + 3)
                d[y, x] = v
    return d / 3.0


def bolgeler_cikar(istekler):
    """istekler: {ad: (cizim, [renk no ya da None, parça başına])}
    -> {ad: [{'x','y','boy','no'}...]} etiketler (çizim birimi)."""
    ob = _onbellek()
    sonuc, gerek = {}, {}
    for ad, (cz, renkler) in istekler.items():
        k = _anahtar('bolge2', CIZIMLER[cz]['parcalar'], renkler)
        if k in ob:
            sonuc[ad] = ob[k]
        else:
            gerek[ad] = (cz, renkler, k)
    if gerek:
        isler = {}
        for ad, (cz, renkler, k) in gerek.items():
            ic = ''.join(_grup(pc, 'rgb(%d,%d,%d)' % _renk_kodu(i + 1)) for i, pc in enumerate(CIZIMLER[cz]['parcalar']))
            isler[ad] = _svg(ic, kenar=False)
        resim = rasterle(isler)
        for ad, (cz, renkler, k) in gerek.items():
            im = resim[ad].astype(np.int32)
            etiketler = []
            for i, no in enumerate(renkler):
                if not no:
                    continue
                kod = np.array(_renk_kodu(i + 1))
                maske = (np.abs(im - kod).sum(axis=2) < 12)
                # bağlı parçalar
                kalan = maske.copy()
                while kalan.any():
                    parca = _en_buyuk_parca(kalan)
                    kalan &= ~parca
                    alan = int(parca.sum())
                    if alan < 150:
                        continue
                    ys, xs = np.nonzero(parca)
                    y0, y1, x0, x1 = ys.min(), ys.max() + 2, xs.min(), xs.max() + 2
                    alt = np.zeros((y1 - y0 + 2, x1 - x0 + 2), bool)
                    alt[1:-1, 1:-1] = parca[y0:y1, x0:x1]
                    dd = _uzaklik(alt)
                    yy, xx = np.unravel_index(np.argmax(dd), dd.shape)
                    yaricap = dd[yy, xx] / OLCEK
                    if yaricap < 4:
                        continue
                    etiketler.append({'x': round((x0 + xx - 1 + .5) / OLCEK, 1), 'y': round((y0 + yy - 1 + .5) / OLCEK, 1),
                                      'boy': round(min(9.0, yaricap * 1.25), 1), 'no': no, 'parca': i,
                                      'yaricap': round(float(yaricap), 1)})
            ob[k] = etiketler
            sonuc[ad] = etiketler
        ONBELLEK.write_text(json.dumps(ob))
    return sonuc
