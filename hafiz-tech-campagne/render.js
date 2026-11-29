// node render.js → affiches/*.png (2160×2700) et .jpg (1080×1350)
const { chromium } = require('playwright'); const { execFileSync }=require('child_process'); const fs=require('fs');
(async()=>{ fs.mkdirSync(__dirname+'/affiches',{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
  p.on('pageerror',e=>console.error('ERR',e.message));
  await p.goto('file://'+__dirname+'/affiches.html'); await p.evaluate(()=>document.fonts.ready);
  await p.waitForFunction(()=>[...document.images].every(i=>i.complete)); await p.waitForTimeout(300);
  for(const [id,n] of [['a1','01_vitrine_hafiz-tech'],['a2','02_commandez_en_un_message']]){
    const png=`${__dirname}/affiches/${n}.png`; await (await p.$('#'+id)).screenshot({path:png});
    execFileSync('ffmpeg',['-loglevel','error','-y','-i',png,'-vf','scale=1080:1350:flags=lanczos','-q:v','2',png.replace('.png','.jpg')]); console.log(n);}
  await b.close(); })();
