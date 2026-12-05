"""Kâğıttaki yazıları Baloo 2 yazı tipinden SVG yoluna çevirir.

PDF'e yazı tipi gömülmez (dosyalar küçük kalır) ve her yazıcıda aynı görünür.
"""
import functools
import pathlib

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

YAZI = pathlib.Path(__file__).resolve().parent.parent / 'yazi' / 'baloo2-latin.woff2'


@functools.lru_cache(maxsize=None)
def _font(agirlik: int):
    t = TTFont(YAZI)
    return instantiateVariableFont(t, {'wght': agirlik})


def yazi(metin: str, x: float, y: float, boy: float, agirlik: int = 700, hiza: str = 'start',
         renk: str = '#222') -> str:
    """metin'i taban çizgisi y olacak şekilde yol olarak döndürür. hiza: start | middle | end."""
    f = _font(agirlik)
    cmap = f.getBestCmap()
    gs = f.getGlyphSet()
    hmtx = f['hmtx']
    upm = f['head'].unitsPerEm
    olcek = boy / upm
    adlar = [cmap.get(ord(ch)) or cmap.get(ord('?')) for ch in metin]
    genislik = sum(hmtx[a][0] for a in adlar) * olcek
    bx = x - (genislik / 2 if hiza == 'middle' else genislik if hiza == 'end' else 0)
    pen = SVGPathPen(gs, ntos=lambda v: f'{v:.2f}'.rstrip('0').rstrip('.'))
    imlec = 0
    for a in adlar:
        tp = TransformPen(pen, (olcek, 0, 0, -olcek, bx + imlec * olcek, y))
        gs[a].draw(tp)
        imlec += hmtx[a][0]
    d = pen.getCommands()
    return f'<path d="{d}" fill="{renk}" stroke="none"/>' if d else ''


def genislik(metin: str, boy: float, agirlik: int = 700) -> float:
    f = _font(agirlik)
    cmap = f.getBestCmap()
    hmtx = f['hmtx']
    return sum(hmtx[cmap.get(ord(ch)) or cmap.get(ord('?'))][0] for ch in metin) * boy / f['head'].unitsPerEm
