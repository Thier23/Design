// node render.js <url> <sortie.mp4> [fps=30] [durée=16]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
(async()=>{
  const [,,url,out,fpsA,durA]=process.argv; const fps=+(fpsA||30), dur=+(durA||16), n=Math.round(fps*dur);
  const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-c:v','png','-i','-','-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],{stdio:['pipe','inherit','inherit']});
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
  await p.goto(url); await p.evaluate(()=>document.fonts.ready);
  for(let i=0;i<n;i++){
    await p.evaluate(t=>seek(t),i/fps);
    const buf=await p.screenshot({type:'png'});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%60===0) console.error('image',i,'/',n);
  }
  ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.error('terminé');
})();
