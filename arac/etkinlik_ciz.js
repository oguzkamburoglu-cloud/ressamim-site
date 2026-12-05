// Etkinlik kâğıtlarını (SVG) PDF, PNG ve küçük JPG'ye çevirir. arac/etkinlik.py çağırır.
// Kullanım: node arac/etkinlik_ciz.js is_listesi.json
// İş listesi: {"yazi": "<yazi klasörü>", "isler": [{"svg": "...", "pdf": "...", "png": "...", "jpg": "..."}],
//              "toplu": [{"svgler": ["..."], "pdf": "..."}]}
const fs = require('fs');
const { chromium } = require('playwright');

const liste = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const b64 = fs.readFileSync(`${liste.yazi}/baloo2-latin.woff2`).toString('base64');
const font = `@font-face{font-family:"Baloo 2";src:url(data:font/woff2;base64,${b64}) format("woff2");font-weight:400 800}`;
const sayfa = (svgler) => `<!doctype html><html><head><meta charset="utf-8"><style>${font}
@page{size:A4;margin:0}html,body{margin:0;padding:0}svg{display:block;width:210mm;height:297mm;page-break-after:always}
svg:last-child{page-break-after:auto}</style></head><body>${svgler.join('')}</body></html>`;

(async () => {
  const tarayici = await chromium.launch();
  const pdfSayfa = await tarayici.newPage();
  const buyuk = await tarayici.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1240 / 794 });
  const kucuk = await tarayici.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 0.5 });
  for (const is of liste.isler) {
    const html = sayfa([fs.readFileSync(is.svg, 'utf8')]);
    await pdfSayfa.setContent(html);
    await pdfSayfa.evaluate(() => document.fonts.ready);
    await pdfSayfa.pdf({ path: is.pdf, format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
    for (const [pg, yol, tur] of [[buyuk, is.png, 'png'], [kucuk, is.jpg, 'jpeg']]) {
      await pg.setContent(html);
      await pg.evaluate(() => document.fonts.ready);
      await pg.screenshot({ path: yol, type: tur, ...(tur === 'jpeg' ? { quality: 82 } : {}), clip: { x: 0, y: 0, width: 794, height: 1123 } });
    }
  }
  for (const t of liste.toplu || []) {
    await pdfSayfa.setContent(sayfa(t.svgler.map((s) => fs.readFileSync(s, 'utf8'))));
    await pdfSayfa.evaluate(() => document.fonts.ready);
    await pdfSayfa.pdf({ path: t.pdf, format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  }
  await tarayici.close();
})();
