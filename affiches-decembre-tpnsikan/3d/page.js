const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1400, height: 1100 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + __dirname + '/calendar_page.html', { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  await (await p.$('#poster')).screenshot({ path: __dirname + '/tex/calendar_page.png' }); await b.close(); })();
