// node render_pro.js [id ...] → affiches_pro/<id>.png (2160×2700) et .jpg (1080×1350)
const { chromium } = require('playwright');
const fs=require('fs'), path=require('path'), { execFileSync }=require('child_process');
(async()=>{
  const D=JSON.parse(fs.readFileSync(path.join(__dirname,'affiches_pro.json'),'utf8'));
  fs.writeFileSync(path.join(__dirname,'index_pro.html'),fs.readFileSync(path.join(__dirname,'template_pro.html'),'utf8').replace('/*DATA*/null',JSON.stringify(D)));
  const ids=process.argv.slice(2).length?process.argv.slice(2):D.affiches.map(a=>a.id);
  const out=path.join(__dirname,'affiches_pro'); fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
  p.on('pageerror',e=>console.error('ERR',e.message));
  for(const id of ids){
    await p.goto('http://127.0.0.1:8766/index_pro.html'); await p.evaluate(()=>document.fonts.ready);
    await p.evaluate(id=>render(id),id); await p.waitForTimeout(200);
    const png=path.join(out,id+'.png'); await p.screenshot({path:png});
    execFileSync('ffmpeg',['-loglevel','error','-y','-i',png,'-vf','scale=1080:1350:flags=lanczos','-q:v','2',path.join(out,id+'.jpg')]);
    console.log(id);
  }
  await b.close();
})();
