const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:+process.argv[5]},deviceScaleFactor:+process.argv[3]});
await p.goto('file://'+process.cwd()+'/'+process.argv[4]+'');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.screenshot({path:process.argv[2],type:'jpeg',quality:95});await b.close()})()
