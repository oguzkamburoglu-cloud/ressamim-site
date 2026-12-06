"""arac/ceviri/etkinlik/<dil>.json dosyalarını sıkı biçimde yazar (satır başına birkaç anahtar)."""
import json


def _satirlar(ogeler, grup=None, gen=120):
    out, satir, onceki = [], '', None
    for k, v in ogeler:
        parca = f'{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}'
        g = grup(k) if grup else None
        if satir and (len(satir) + len(parca) + 2 > gen or g != onceki):
            out.append(satir + ',')
            satir = ''
        satir = f'{satir}, {parca}' if satir else parca
        onceki = g
    if satir:
        out.append(satir)
    return out


def yaz(yol, j):
    s = ['{', '"ad": {', *_satirlar(sorted(j['ad'].items())), '},', '"kisa": {',
         *_satirlar(j['kisa'].items(), lambda k: k.split('/')[0], 130), '},']
    sb = json.dumps(j['sablon'], ensure_ascii=False)
    s.append('"sablon": ' + sb)
    s.append('}')
    open(yol, 'w').write('\n'.join(s) + '\n')
