"""Boyama/etkinlik öğe sayfalarına sayfaya özel metin (konu hakkında bilgi, renk ve çizim önerisi).

Metinler arac/ceviri/ozel/<dil>.json içinde, anahtar '<tür-slug>/<öğe-slug>'. Metni olmayan sayfa eskisi gibi kalır
(eksik metin hata sayılmaz; yeni parti öğeleri sonradan yazılabilir). Yazmak/eklemek için: yaz(dil, sozluk).
"""
import json
import pathlib

KLASOR = pathlib.Path(__file__).resolve().parent / 'ceviri' / 'ozel'
_ONBELLEK = {}


def _yukle(dil):
    if dil not in _ONBELLEK:
        f = KLASOR / f'{dil}.json'
        _ONBELLEK[dil] = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
    return _ONBELLEK[dil]


def metin(dil, tur_slug, oge_slug):
    return _yukle(dil).get(f'{tur_slug}/{oge_slug}')


def yaz(dil, yeni):
    """Var olan metinlerle birleştirip dosyayı satır başına bir anahtar olacak biçimde yazar."""
    d = dict(_yukle(dil))
    d.update(yeni)
    KLASOR.mkdir(parents=True, exist_ok=True)
    satirlar = [f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}' for k, v in sorted(d.items())]
    (KLASOR / f'{dil}.json').write_text('{\n' + ',\n'.join(satirlar) + '\n}\n', encoding='utf-8')
    _ONBELLEK[dil] = d
