"""Veliler / yazdırılabilir çizim sayfaları: 10 A4 şablonun dil sürümleri.

Elle çalıştırılır: python3 arac/yazdirilabilir_dil.py [dil ...]
Metinler arac/ceviri/yazdirilabilir/<dil>.json. Çıktı veliler/yazdirilabilir-cizim-sayfalari/<dil>/
(tek tek PDF + JPG önizleme + hepsi tek PDF). Playwright (node) gerekir.
"""
import html, json, os, subprocess, sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
VERI = KOK / 'arac' / 'ceviri' / 'yazdirilabilir'
CIKTI = KOK / 'veliler' / 'yazdirilabilir-cizim-sayfalari'
ADLAR = ['01-weekly-drawing-plan', '02-what-i-drew-today', '03-finish-the-shape', '04-line-warm-up',
         '05-facial-expressions', '06-comic-page', '07-nature-observation', '08-exhibition-labels',
         '09-colour-mixing-chart', '10-winter-drawing-cards']
HEPSI = 'ressamim-10-drawing-pages.pdf'
FONT = 'Inter,"Liberation Sans","Noto Sans SC","Noto Sans Devanagari","Noto Sans Bengali","Noto Sans Arabic",sans-serif'

CSS = '''@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:%s;color:#3A3936;background:#fff}
.s{width:794px;height:1123px;padding:52px 46px 0;position:relative;overflow:hidden;page-break-after:always}
.bas{display:block}
h1{margin:0;font-size:31px;font-weight:700;color:#C4492C;flex:1;line-height:1.15}
.adim{font-size:13px;white-space:nowrap;position:absolute;top:22px;inset-inline-end:46px}.adim i{display:inline-block;width:150px;border-bottom:1px solid #555;margin-inline-start:4px}
.alt{font-size:13.5px;color:#77736B;margin:6px 0 18px;line-height:1.45}
.ayak{position:absolute;left:46px;right:46px;bottom:28px;display:flex;justify-content:space-between;gap:20px;font-size:9.5px;color:#9A968E}
.cizgi{display:inline-block;border-bottom:1px solid #555;vertical-align:bottom}
[dir=rtl] .alt,[dir=rtl] .ayak{line-height:1.8}
[dir=rtl] .isn{margin-bottom:34px}[dir=rtl] .isn p{margin-bottom:6px}
.gun{border:1px solid #DCD6C6;border-radius:12px;height:108px;margin-bottom:15px;display:flex;align-items:center;gap:18px;padding:0 20px}
.gun .k{width:28px;height:28px;border:2px solid #4A86C5;border-radius:6px;flex:none}
.gun b{display:block;font-size:16px;margin-bottom:3px}.gun span{font-size:13.5px}
.not{font-size:13px;color:#55524C;margin:4px 0 0}
.cer{border:2px solid #D9543A;border-radius:14px;height:640px}
.satir{border-bottom:1px solid #C9C4B8;height:40px}
.iz3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.ks{border:1.6px dashed #BDB7AA;border-radius:14px;height:292px;display:flex;align-items:center;justify-content:center}
.ks svg{width:110px;height:110px}
.isn{margin-bottom:46px}.isn p{margin:0 0 10px;font-size:14px}.isn svg{width:100%%;height:80px}
.yuz{text-align:center;height:292px}.yuz svg{width:150px;height:180px}.yuz p{margin:8px 0 0;font-size:14px;color:#55524C}
.kare{border:2px solid #444;border-radius:14px;height:282px;position:relative}.kare i{position:absolute;top:8px;inset-inline-start:11px;font-size:11px;color:#999;font-style:normal}
.iz2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.cer2{border:2px solid #4A86C5;border-radius:14px;height:560px;margin-bottom:18px}
.soru{font-size:14px;height:76px;border-bottom:1px solid #C9C4B8;padding-top:14px}
.et{border:1.6px dashed #BDB7AA;border-radius:14px;height:212px;padding:18px 16px;font-size:13px;line-height:2.3}
.rk{display:flex;align-items:center;gap:16px;height:142px;font-size:14px}
.d{width:80px;height:80px;border-radius:50%%;border:1.6px solid #444;flex:none}.d.b{width:104px;height:104px;border:2px dashed #444}
.kart{border:1.6px dashed #BDB7AA;border-radius:14px;height:212px;display:flex;align-items:center;justify-content:center;text-align:center;padding:14px;font-size:15.5px;line-height:1.35}
''' % FONT

C = {'sari': '#E9C10A', 'mavi': '#4A86C5', 'kirmizi': '#D9432F', 'beyaz': '#FFFFFF', 'siyah': '#3A3936'}
RK = [('sari', 'mavi'), ('kirmizi', 'sari'), ('mavi', 'kirmizi'), ('kirmizi', 'beyaz'), ('mavi', 'beyaz'), ('sari', 'siyah')]
SEKIL = ['<circle cx="40" cy="40" r="22"/>', '<path d="M18 62 L40 18 L62 62"/>', '<path d="M12 52 Q40 10 68 52"/>',
         '<rect x="18" y="18" width="44" height="44" rx="6"/>', '<path d="M18 56 Q40 18 62 56"/>', '<path d="M24 66 V22 H60"/>',
         '<path d="M10 56 Q22 30 32 56 Q44 30 56 56 Q64 40 70 50"/>', '<ellipse cx="40" cy="40" rx="30" ry="16"/>',
         '<path d="M40 8 V72 M8 40 H72"/>']


def isinma(i):
    st = 'fill="none" stroke="#B5AD9C" stroke-width="4" stroke-dasharray="10 7" stroke-linecap="round"'
    if i == 0: d = 'M10 30 H700'
    elif i == 1: d = 'M10 50 ' + ' '.join(f'L{10+35*k+17} 12 L{10+35*(k+1)} 50' for k in range(20))
    elif i == 2: d = 'M10 32 ' + ' '.join(f'q17 -26 34 0' if k % 2 == 0 else f'q17 26 34 0' for k in range(20))
    elif i == 3: d = 'M10 48 ' + ' '.join('c0 -40 30 -40 30 0' for _ in range(28)).replace('c0 -40 30 -40 30 0', 'c-6 -38 26 -38 24 0')
    elif i == 4: d = 'M10 52 L80 14 L150 52 L220 14 L300 52 M370 18 H420 V52 H460 V18 H500 V52 H560 V18 H620 V52 H700'
    else:
        return f'<svg viewBox="0 0 714 64" preserveAspectRatio="none">' + ''.join(f'<circle cx="{40+75*k}" cy="32" r="27" {st}/>' for k in range(9)) + '</svg>'
    return f'<svg viewBox="0 0 714 64" preserveAspectRatio="none"><path d="{d}" {st}/></svg>'


def sayfa(v, n, dir_):
    e = html.escape
    b, a = v['sayfalar'][n]['baslik'], v['sayfalar'][n]['alt']
    S = v['sayfalar'][n]
    if n == 0:
        ic = ''.join(f'<div class="gun"><div class="k"></div><div><b>{e(g)}</b><span>{e(p)}</span></div></div>' for g, p in S['gunler'])
        ic += f'<p class="not">{e(S["not"])}</p>'
    elif n == 1:
        ic = f'<div class="cer"></div><p style="font-size:14px;margin:20px 0 6px">{e(S["tarih"])} <span class="cizgi" style="width:110px"></span></p>' + '<div class="satir"></div>' * 5
    elif n == 2:
        ic = '<div class="iz3">' + ''.join(f'<div class="ks"><svg viewBox="0 0 80 80" fill="none" stroke="#333" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{s}</svg></div>' for s in SEKIL) + '</div>'
    elif n == 3:
        ic = ''.join(f'<div class="isn"><p>{e(t)}</p>{isinma(i)}</div>' for i, t in enumerate(S['satirlar']))
    elif n == 4:
        ic = '<div class="iz3">' + ''.join(f'<div class="yuz"><svg viewBox="0 0 120 140"><ellipse cx="60" cy="70" rx="56" ry="66" fill="none" stroke="#333" stroke-width="3"/></svg><p>{e(t)}</p></div>' for t in S['duygular']) + '</div>'
    elif n == 5:
        ic = f'<p style="font-size:14px;margin:0 0 12px">{e(S["etiket"])} <span class="cizgi" style="width:330px"></span></p><div class="iz2">' + ''.join(f'<div class="kare"><i>{k}</i></div>' for k in range(1, 7)) + '</div>'
    elif n == 6:
        ic = '<div class="cer2"></div>' + ''.join(f'<div class="soru">{e(q)}</div>' for q in S['sorular'])
    elif n == 7:
        f = S['alanlar']
        et = (f'<div class="et">{e(f[0])} <span class="cizgi" style="width:120px"></span><br>{e(f[1])} <span class="cizgi" style="width:92px"></span> {e(f[2])} <span class="cizgi" style="width:30px"></span><br>'
              f'{e(f[3])} <span class="cizgi" style="width:120px"></span><br>{e(f[4])} <span class="cizgi" style="width:80px"></span></div>')
        ic = '<div class="iz2">' + et * 8 + '</div>'
    elif n == 8:
        R = S['renkler']
        ic = ''.join(f'<div class="rk"><div class="d" style="background:{C[x]}"></div>+<div class="d" style="background:{C[y]}"></div>=<div class="d b"></div><span>{e(R[x])} + {e(R[y])} = <span class="cizgi" style="width:70px"></span></span></div>' for x, y in RK)
    else:
        ic = '<div class="iz3">' + ''.join(f'<div class="kart">{e(t)}</div>' for t in S['kartlar']) + '</div>'
    ayak = f'<div class="ayak"><span>{e(v["adres"])} · {e(v["sayfa"].format(n=n+1))}</span><span>{e(v["marka"])}</span></div>'
    return f'<div class="s"><div class="bas"><h1>{e(b)}</h1><span class="adim">{e(v["adim"])}<i></i></span></div><p class="alt">{e(a)}</p>{ic}{ayak}</div>'


def belge(dil, v, sayfalar):
    dir_ = 'rtl' if dil in ('ar', 'ur') else 'ltr'
    return f'<!DOCTYPE html><html lang="{dil}" dir="{dir_}"><head><meta charset="utf-8"><style>{CSS}</style></head><body>' + ''.join(sayfa(v, n, dir_) for n in sayfalar) + '</body></html>'


def main(diller):
    is_ = []
    for dil in diller:
        v = json.loads((VERI / f'{dil}.json').read_text(encoding='utf-8'))
        d = CIKTI / dil
        d.mkdir(parents=True, exist_ok=True)
        tmp = Path('/tmp/ys') / dil
        tmp.mkdir(parents=True, exist_ok=True)
        for n, ad in enumerate(ADLAR):
            (tmp / f'{ad}.html').write_text(belge(dil, v, [n]), encoding='utf-8')
            is_.append([str(tmp / f'{ad}.html'), str(d / f'{ad}.pdf'), str(d / f'{ad}.png')])
        (tmp / 'hepsi.html').write_text(belge(dil, v, range(10)), encoding='utf-8')
        is_.append([str(tmp / 'hepsi.html'), str(d / HEPSI), ''])
    js = Path('/tmp/ys/r.js')
    js.write_text('''const {chromium}=require('playwright');const I=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123}});
for(const [h,pdf,png] of I){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);
const of=await p.evaluate(()=>{const o=[];document.querySelectorAll('.s *').forEach(e=>{if(e.children.length==0&&e.textContent.trim()&&(e.scrollWidth>e.clientWidth+1||e.scrollHeight>e.clientHeight+2))o.push(e.textContent.slice(0,30))});
document.querySelectorAll('.s').forEach(s=>{const a=s.querySelector('.ayak').getBoundingClientRect();const k=[...s.children].filter(c=>!c.classList.contains('ayak')).map(c=>c.getBoundingClientRect().bottom);if(Math.max(...k)>a.top-6)o.push('AYAK CAKISMA '+Math.round(Math.max(...k)))});
const h1=document.querySelector('h1');if(h1.scrollHeight>45)o.push('H1 IKI SATIR');return o});
await p.pdf({path:pdf,format:'A4',printBackground:true,preferCSSPageSize:true});if(png)await p.screenshot({path:png});console.log(pdf.split('/').slice(-2).join('/'),JSON.stringify(of));}
await b.close();})();''')
    subprocess.run(['node', str(js), json.dumps(is_)], check=True, cwd='/tmp')
    from PIL import Image
    for _, _, png in is_:
        if png:
            Image.open(png).convert('RGB').resize((397, 561), Image.LANCZOS).save(png[:-4] + '.jpg', quality=80)
            os.remove(png)


if __name__ == '__main__':
    main(sys.argv[1:] or ['en', 'es', 'fr', 'pt', 'ru', 'zh', 'hi', 'bn', 'ar', 'ur'])
