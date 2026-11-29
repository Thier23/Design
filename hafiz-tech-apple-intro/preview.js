// node preview.js <url> <dossier> t1 t2 ...  → captures PNG aux instants donnés
const { chromium } = require('playwright');
(async()=>{
  const [,,url,out,...ts]=process.argv;
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
  await p.goto(url); await p.evaluate(()=>document.fonts.ready);
  for(const t of ts){ await p.evaluate(t=>seek(+t),t); await p.screenshot({path:`${out}/p_${t}.png`}); }
  if(errs.length) console.error(errs.join('\n')); await b.close();
})();
