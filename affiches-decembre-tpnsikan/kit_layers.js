// Exporte chaque calque (entete, pied) en PNG transparent 2160x2700 dans kit/<affiche>/
const { chromium } = require('playwright');
const fs = require('fs');
const NAMES = process.argv.slice(2).length ? process.argv.slice(2) : ['05_puzzle_3d', '06_cle_3d', '07_brique_3d', '08_plan_3d', '10_terrain_3d', '11_vision_3d'];
(async () => {
  const b = await chromium.launch();
  for (const n of NAMES) {
    fs.mkdirSync(`${__dirname}/kit/${n}`, { recursive: true });
    for (const [layer, out] of [['entete', 'titres'], ['pied', 'charte']]) {
      const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
      await p.goto(`file://${__dirname}/${n}.html`, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.addStyleTag({ content: `html,body{background:transparent!important} #fond,#entete,#pied{visibility:hidden} #${layer},#${layer} *{visibility:visible}` });
      await (await p.$('#poster')).screenshot({ path: `${__dirname}/kit/${n}/${out}.png`, omitBackground: true });
      await p.close();
    }
  }
  await b.close();
})();
