const { chromium } = require('playwright');
const { spawn } = require('child_process');
(async()=>{
  const [,,url,out,f0,f1]=process.argv;
  const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libx264','-preset','slow','-crf','14','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:+process.env.W||1920,height:+process.env.H||1080}});
  await p.goto(url); await p.evaluate(()=>document.fonts.ready);
  await p.waitForFunction(()=>[...document.images].every(i=>i.complete));
  for(let n=+f0;n<=+f1;n++){
    await p.evaluate(t=>seek(t),n/30);
    const buf=await p.screenshot({type:'png'});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(n%150===0) console.error('frame',n);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.error('done');
})();
