// SVG'leri PNG'ye çevirir (QA ve otomatik çıkarım için). Kullanım: node arac/etkinlik_raster.js liste.json
// liste: [{"svg": "<svg ...>", "png": "/yol.png", "w": 400, "h": 400}]
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const liste = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const is of liste) {
    await p.setViewportSize({ width: is.w, height: is.h });
    await p.setContent(`<html><body style="margin:0;background:#fff">${is.svg}</body></html>`);
    const el = await p.$('svg');
    await el.screenshot({ path: is.png, omitBackground: false });
  }
  await b.close();
})();
