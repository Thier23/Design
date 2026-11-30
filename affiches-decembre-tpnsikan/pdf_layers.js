// PDF vectoriels SANS la charte (elle est ajoutée en vectoriel par pdf_modifiable.py) -> exports/_sans_charte/
const { chromium } = require('playwright');
const fs = require('fs');
const NAMES = process.argv.slice(2).length ? process.argv.slice(2)
  : ['05_puzzle_3d', '06_cle_3d', '07_brique_3d', '08_plan_3d', '09_chantier', '10_terrain_3d', '11_vision_3d'];
(async () => {
  fs.mkdirSync(`${__dirname}/exports/_sans_charte`, { recursive: true });
  const b = await chromium.launch();
  for (const n of NAMES) {
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
    await p.goto(`file://${__dirname}/${n}.html`, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.addStyleTag({ content: '#pied{display:none!important} html,body{background:#fff!important}' });
    await p.pdf({ path: `${__dirname}/exports/_sans_charte/${n}.pdf`, width: '1080px', height: '1350px', printBackground: true, pageRanges: '1' });
    await p.close();
  }
  await b.close();
})();
