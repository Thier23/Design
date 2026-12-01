// Rendu image par image de index.html -> séquence PNG
// usage : node render.js <outDir> [fps] [t1,t2,... pour des images isolées]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = process.argv[2], fps = +(process.argv[3] || 30), only = process.argv[4];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1115, height: 1280 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, '../index.html'));
  await page.waitForFunction(() => window.READY === true);
  const dur = await page.evaluate(() => window.DUR);
  const times = only ? only.split(',').map(Number) : [...Array(Math.round(dur * fps)).keys()].map(i => i / fps);
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(t => window.seek(t), times[i]);
    const name = only ? `t_${times[i].toFixed(2)}.png` : `f_${String(i).padStart(4, '0')}.png`;
    await page.screenshot({ path: path.join(out, name) });
    if (!only && i % 60 === 0) console.log('frame', i, '/', times.length);
  }
  await browser.close();
})();
