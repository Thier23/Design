// node render.js [scale]  -> exports/*.png (+ .pdf)
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const scale = +(process.argv[2] || 2);
  const b = await chromium.launch();
  for (const f of fs.readdirSync(__dirname).filter(f => /^\d\d_.*\.html$/.test(f))) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
    await p.goto('file://' + __dirname + '/' + f, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const base = 'exports/' + f.replace('.html', '');
    await (await p.$('#poster')).screenshot({ path: `${base}${scale > 1 ? '_' + 1080*scale + 'x' + 1350*scale : ''}.png` });
    if (scale > 1) await p.pdf({ path: base + '.pdf', width: '1080px', height: '1350px', printBackground: true, pageRanges: '1' });
    await p.close();
  }
  await b.close();
})();
