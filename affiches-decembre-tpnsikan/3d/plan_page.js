const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2100, height: 1485 }, deviceScaleFactor: 1.4 });
  await p.goto('file://' + __dirname + '/plan_page.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  await (await p.$('#poster')).screenshot({ path: __dirname + '/tex/plan_page.png' }); await b.close(); })();
