const { chromium } = require('playwright');
(async()=>{
  const [,,url,out,...ts]=process.argv;
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:+process.env.W||1920,height:+process.env.H||1080}});
  await p.goto(url); await p.evaluate(()=>document.fonts.ready);
  await p.waitForFunction(()=>[...document.images].every(i=>i.complete));
  for(const t of ts){ await p.evaluate(t=>seek(+t),t); await p.screenshot({path:`${out}/p_${t}.png`}); }
  await b.close();
})();
