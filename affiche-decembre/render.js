const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: +(process.argv[2]||1) });
  await p.goto('file://' + __dirname + '/poster.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: process.argv[3] || 'preview.png' });
  if (process.argv[4]) await p.pdf({ path: process.argv[4], width: '1080px', height: '1350px', printBackground: true });
  await b.close();
})();
