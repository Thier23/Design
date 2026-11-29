// node render.js [id ...]  → affiches/<id>.png (2160 px) et .jpg (1080 px)
const { chromium } = require('playwright');
const fs=require('fs'), path=require('path'), { execFileSync }=require('child_process');
(async()=>{
  const D=JSON.parse(fs.readFileSync(path.join(__dirname,'affiches.json'),'utf8'));
  const html=fs.readFileSync(path.join(__dirname,'template.html'),'utf8').replace('/*DATA*/null',JSON.stringify(D));
  fs.writeFileSync(path.join(__dirname,'index.html'),html);
  const ids=process.argv.slice(2).length?process.argv.slice(2):D.affiches.map(a=>a.id);
  const out=path.join(__dirname,'affiches'); fs.mkdirSync(out,{recursive:true});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:2});
  p.on('pageerror',e=>console.error('ERR',e.message));
  for(const id of ids){
    await p.goto('file://'+path.join(__dirname,'index.html')); await p.evaluate(()=>document.fonts.ready);
    await p.evaluate(id=>render(id),id);
    await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));
    await p.waitForTimeout(150);
    const png=path.join(out,id+'.png'); await p.screenshot({path:png});
    execFileSync('ffmpeg',['-loglevel','error','-y','-i',png,'-vf','scale=1080:1080:flags=lanczos','-q:v','2',path.join(out,id+'.jpg')]);
    console.log(id);
  }
  await b.close();
})();
