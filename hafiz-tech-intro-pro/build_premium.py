# Construit premium.html à partir de spot_app2.html (logo + fin Jumia + scène Apple) et ajoute les scènes inspirées des références.
import pathlib
SCR='/tmp/claude-0/-home-user-Design/c21475a1-ddb5-5520-9f6c-756cbee7dc63/scratchpad/blockA.js'
h=pathlib.Path('spot_app2.html').read_text()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:70],h.count(a)); h=h.replace(a,b)
blockA=pathlib.Path(SCR).read_text()
R("#lgWipe{left:540px;top:960px;width:10px;height:10px;margin:-5px;border-radius:50%;background:#f5f5f7}","#lgWipe{left:540px;top:960px;width:10px;height:10px;margin:-5px;border-radius:50%;background:#fff}")
R("#portal{left:540px;top:1040px;width:10px;height:10px;margin:-5px;border-radius:30px;background:linear-gradient(160deg,#1E52D8,#071650)}","#portal{left:540px;top:1040px;width:10px;height:10px;margin:-5px;border-radius:30px;background:#040507}")
NEW_HTML='''
 <div class="sc" id="AIR">
  <div class="abs" id="airT"><div class="mask"><span id="airT1">Ultra‑fin.</span></div></div>
  <div class="abs" id="airS"><div class="mask"><span>iPhone Air · disponible chez HAFIZ‑TECH</span></div></div>
  <div class="abs" id="airDos"><img src="assets/air/air_dos.jpg"></div>
  <div class="abs" id="airLine"><img src="assets/air/air_coloris_profil.jpg"></div>
 </div>
 <div class="sc" id="STK">
  <div class="abs" id="stkSpot"></div>
  <div id="stkStage"><div id="stk"></div></div>
  <canvas id="stkP" class="abs" width="1080" height="1920" style="left:0;top:0"></canvas>
  <div class="abs" id="samT"><div class="mask"><span class="k">SAMSUNG GALAXY</span></div><div class="mask"><span class="t">Le meilleur, aussi.</span></div></div>
  <div id="samP"></div>
 </div>
 <div class="sc" id="NEO">
  <div class="abs" id="neoH"><div class="mask"><span>Et si un jour il vous lâche…</span></div><div class="mask"><span><b>on est là.</b></span></div></div>
  <div id="neoC"></div>
 </div>
 <div class="sc" id="END">
  <svg class="abs" id="wave" width="1080" height="300" style="left:0;top:480px"><defs><linearGradient id="wg2" x1="0" x2="1"><stop offset="0" stop-color="#50C4FF" stop-opacity="0"/><stop offset=".3" stop-color="#50C4FF"/><stop offset=".7" stop-color="#1E7BFF"/><stop offset="1" stop-color="#1E7BFF" stop-opacity="0"/></linearGradient></defs><path id="wv" d="" fill="none" stroke="url(#wg2)" stroke-width="7" stroke-linecap="round"/></svg>
  <div class="abs" id="eLogo"><img src="assets/logo_hafiz_tech_blanc.png"></div>
  <div class="abs" id="eTag">ON RESTE AVEC VOUS.</div>
  <div class="abs" id="eNum"></div>
  <div class="abs" id="chev"><i></i><i></i><i></i></div>
  <div class="abs" id="eWa"><b><span id="eWaI"></span>WhatsApp</b><span>Gare SAMSUNG Treichville · Box 315‑316</span></div>
  <div class="abs" id="eLeg">Achat · Réparation · Accessoires — Photos produits : Apple Inc. et Samsung Electronics. Photos : Pexels. Interfaces illustratives.</div>
 </div>
 <div id="flash"></div>'''
R(' <div id="flash"></div>',NEW_HTML)
NEW_CSS='''
#AIR{background:#fff;color:#1d1d1f}
#airT{left:0;right:0;top:200px;text-align:center;font-size:88px;line-height:1.04;font-weight:700;letter-spacing:-.05em}
#airS{left:0;right:0;top:420px;text-align:center;font-size:40px;font-weight:600;color:#6e6e73;letter-spacing:-.02em}
#airDos,#airLine{left:540px;top:1180px}
#airDos img,#airLine img{position:absolute;height:1150px;width:auto;max-width:none;transform:translate(-50%,-50%)}
#STK{background:radial-gradient(900px 700px at 50% 30%,#1b2440 0%,#090b12 55%,#030305 100%)}
#stkSpot{left:0;right:0;top:1200px;height:720px;background:linear-gradient(180deg,rgba(255,255,255,.05),rgba(255,255,255,0))}
#stkStage{position:absolute;left:0;top:0;width:1080px;height:1920px;perspective:2600px;perspective-origin:50% 35%}
#stk{position:absolute;left:290px;top:520px;width:500px;height:900px;transform-style:preserve-3d}
.lay{position:absolute;inset:0;border-radius:44px;overflow:hidden;-webkit-box-reflect:below 30px linear-gradient(transparent 55%,rgba(255,255,255,.18));box-shadow:0 0 0 1px rgba(255,255,255,.15)}
.lay.l0{background:linear-gradient(160deg,#0A1F5C,#1E4FD0)}
.lay.l1{background:#f4f7fd}
.lay.l2{background:transparent;box-shadow:none;overflow:visible}
.lay .hd{display:flex;align-items:center;justify-content:space-between;padding:30px 28px}
.lay .hd img{height:44px}
.tile2{position:absolute;width:214px;height:250px;border-radius:24px;background:#fff;box-shadow:0 20px 40px rgba(0,0,0,.35);display:grid;place-items:center}
.tile2 img{max-width:84%;max-height:70%}
.tile2 b{position:absolute;left:14px;bottom:14px;font-size:18px;color:#0A1F5C}
#samT{left:70px;right:70px;top:230px;color:#fff}
#samT .k{font-size:28px;font-weight:800;letter-spacing:.3em;color:#9FE0FF}
#samT .t{font-size:96px;font-weight:800;letter-spacing:-.04em}
.sp{position:absolute}
.sp img{display:block;width:100%;-webkit-box-reflect:below 6px linear-gradient(transparent 60%,rgba(255,255,255,.22));filter:drop-shadow(0 30px 30px rgba(0,0,0,.55))}
.sp b{position:absolute;left:-60px;right:-60px;top:-60px;text-align:center;color:#fff;font-size:30px;font-weight:800;white-space:nowrap}
#NEO{background:radial-gradient(900px 800px at 50% 50%,#0c1a44 0%,#05070f 60%,#020305 100%);color:#fff;perspective:2000px}
#neoH{left:0;right:0;top:220px;text-align:center;font-family:IDL;font-size:62px;line-height:1.08;letter-spacing:-.03em;color:#fff}#neoH b{font-family:ID;font-weight:800;color:#9FE0FF}
.nc{position:absolute;left:110px;top:560px;width:860px;height:820px;border-radius:44px;background:linear-gradient(160deg,rgba(20,26,50,.97),rgba(6,8,18,.99));padding:44px;transform-origin:50% 0}
.nc .hd{display:flex;align-items:center;gap:22px}
.nc .ic{width:84px;height:84px;border-radius:24px;display:grid;place-items:center;flex:none}
.nc h3{font-size:56px;font-weight:800;letter-spacing:-.03em;line-height:1.05}
.nc p{margin-top:18px;font-size:30px;font-weight:500;color:rgba(220,232,255,.85)}
.nc .pic{position:absolute;left:44px;right:44px;bottom:44px;height:460px;border-radius:30px;overflow:hidden;background:linear-gradient(160deg,#eef3ff,#c9d8f8);display:grid;place-items:center}
.nc .pic img{max-width:86%;max-height:86%;filter:drop-shadow(0 26px 24px rgba(0,8,40,.35))}
.nc .pic img.ph{max-width:none;max-height:none;width:100%;height:100%;object-fit:cover;object-position:50% 25%;filter:none}
#END{background:radial-gradient(800px 700px at 50% 42%,#0d2470 0%,#050a20 55%,#010206 100%);color:#fff}
#eLogo{left:140px;top:680px;width:800px}#eLogo img{width:100%;filter:drop-shadow(0 0 30px rgba(80,180,255,.55))}
#eTag{left:0;right:0;top:920px;text-align:center;font-size:28px;font-weight:700;letter-spacing:.45em;text-indent:.45em;color:#DCEBFF}
#eNum{left:0;right:0;top:1040px;text-align:center;font-size:84px;font-weight:800}
#eNum small{display:block;font-size:52px;color:#9FE0FF;margin-top:6px}
#chev{left:480px;top:1330px;width:120px}
#chev i{display:block;width:90px;height:90px;margin:-50px auto 0;border-right:14px solid #50C4FF;border-bottom:14px solid #50C4FF;transform:rotate(45deg);border-radius:6px;filter:drop-shadow(0 0 14px rgba(80,196,255,.9))}
#eWa{left:0;right:0;top:1560px;text-align:center}
#eWa b{display:inline-flex;align-items:center;gap:14px;padding:22px 44px;border-radius:60px;background:#25D366;font-size:40px;font-weight:800;box-shadow:0 0 50px rgba(37,211,102,.55)}
#eWa>span{display:block;margin-top:24px;font-size:30px;font-weight:700;color:#DCEBFF}
#eLeg{left:110px;right:110px;bottom:34px;text-align:center;font-size:16px;color:rgba(200,215,245,.45)}
'''
R("#flash{position:absolute;inset:0;background:#fff;opacity:0}","#flash{position:absolute;inset:0;background:#fff;opacity:0}"+NEW_CSS)
NEW_JS=r'''
const SAMP=[['samsung_s26_series','Galaxy S26',235,440],['samsung_z_fold8_ultra','Galaxy Z Fold8 Ultra',545,300],['samsung_z_flip8','Galaxy Z Flip8',850,380]];
$('samP').innerHTML=SAMP.map(([f,n,x,ww],i)=>`<div class="sp" id="sp${i}" style="left:${x-ww/2}px;width:${ww}px;top:${i===1?660:860}px"><b>${n}</b><img src="assets/produits/${f}.png"></div>`).join('');
$('stk').innerHTML=`<div class="lay l0"><div class="hd"><img src="assets/logo_hafiz_tech_blanc.png"></div></div>
<div class="lay l1"><div class="hd"><img src="assets/logo_hafiz_tech.png"></div>${[['apple_iphone18pro','iPhone 18 Pro'],['samsung_s26_series','Galaxy S26'],['apple_airpods_pro3','AirPods Pro 3'],['samsung_z_flip8','Z Flip8']].map(([f,n],i)=>`<div class="tile2" style="left:${24+(i%2)*238}px;top:${130+Math.floor(i/2)*270}px"><img src="assets/produits/${f}.png"><b>${n}</b></div>`).join('')}</div>
<div class="lay l2">${[['assets/produits/apple_watch_ultra4.png',30,600],['assets/produits/samsung_buds4.png',260,640],['assets/air/air_dos.jpg',150,60]].map(([f,x,y])=>`<div class="tile2 fl" style="left:${x}px;top:${y}px"><img src="${f}"></div>`).join('')}</div>`;
const NEOC=[['#A56BFF','Vente','Apple · Samsung · dernières sorties','p','apple_iphone18pro'],['#50C4FF','Réparation d’écran','Écran neuf, posé dans notre atelier','ph','people/photo_19895841.jpg'],['#FFD23F','Batterie & charge','Batterie, connecteur de charge, diagnostic','ph','people/photo_6238108.jpg'],['#FF8A3D','Accessoires','Chargeurs · câbles · coques · écouteurs','p','apple_airpods_pro3'],['#3DDC84','Suivi après-vente','On reste disponibles, même après l’achat','ph','people/photo_5915255.jpg']];
const NIC='<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"/></svg>';
$('neoC').innerHTML=NEOC.map(([c,t,s,k,f],i)=>`<div class="nc" id="nc${i}" style="border:3px solid ${c};box-shadow:0 0 0 1px ${c}55,0 0 30px ${c}aa,0 0 90px ${c}55,inset 0 0 40px ${c}22"><div class="hd"><div class="ic" style="background:${c}">${NIC}</div><h3>${t}</h3></div><p>${s}</p><div class="pic">${k==='p'?`<img src="assets/produits/${f}.png">`:`<img class="ph" src="assets/${f}">`}</div></div>`).join('');
$('eNum').innerHTML='07 07 97 62 94<small>01 01 01 28 95</small>';$('eWaI').innerHTML=WA2;
'''
R("window.seek=seek;",NEW_JS+"\nwindow.seek=seek;")
s0=h.index("function seek(T){"); e0=h.index("\n/* --- logo --- */")
NEWSEEK=r'''const T_AIR=4,T_APL=9,T_STK=13,T_NEO=19,T_J=24.5,T_END=30;
function sceneApple(T){const t=(T-T_APL)*1.25;$('A').style.visibility='visible';let fl=0;
'''+blockA.replace(" if(t<TB+.05){","{")+r'''}
function sceneAir(T){const a=T_AIR;$('AIR').style.visibility='visible';
 const tx=$('airT1');if(T<a+2.6){tx.innerHTML='Le téléphone que<br>vous attendiez…';tx.style.transform=`translateY(${lerp(115,0,P(T,a+.25,a+.75))}%)`;}else{tx.innerHTML='…est déjà<br>chez nous.';tx.style.transform=`translateY(${lerp(115,0,P(T,a+2.6,a+3.0))}%)`;}
 $('airS').querySelector('span').style.transform=`translateY(${lerp(115,0,P(T,a+3.1,a+3.6))}%)`;
 const r=P(T,a+1.2,a+2.0,E.io),d=$('airDos').firstChild;
 d.style.transform=`translate(-50%,-50%) translateY(${lerp(300,0,P(T,a,a+.9))}px) perspective(2000px) rotateY(${lerp(-18,0,P(T,a,a+.9))+r*88}deg) scale(${lerp(.9,1,P(T,a,a+.9))})`;d.style.opacity=r<.97?1:0;
 const sp=P(T,a+2.1,a+3.2,E.io),ed=$('airLine').firstChild;$('airLine').style.opacity=T>=a+1.95?1:0;
 ed.style.clipPath=`inset(0 ${(1-lerp(.76,1,sp))*100}% 0 ${lerp(.52,0,sp)*100}%)`;
 ed.style.transform=`translate(-50%,-50%) translateX(${lerp(-64*1150/1305*788/788,0,sp)}px) scale(${lerp(1.1,1,sp)})`;
 $('AIR').style.opacity=1-P(T,T_APL-.35,T_APL,E.iC);}
function rev(root,t,a,out){root.querySelectorAll('.mask>span').forEach((s,j)=>{const k=P(t,a+j*.08,a+j*.08+.45),e=out==null?0:P(t,out,out+.25,E.iC);s.style.transform=`translateY(${lerp(115,0,k)-115*e}%)`;});}
function sceneStack(T){const a=T_STK,lt=T-a;$('STK').style.visibility='visible';
 const k=P(T,a,a+.7,E.oC),sep=P(T,a+.6,a+2.2,E.io),gone=P(T,a+2.4,a+2.9,E.lin);
 $('stk').style.transform=`translateY(${lerp(600,0,k)}px) rotateX(${lerp(60,52,sep)}deg) rotateZ(${-32+6*Math.sin(lt*.6)}deg)`;
 [...$('stk').children].forEach((l,i)=>{l.style.transform=`translateZ(${i*lerp(30,170,sep)}px)`;l.style.opacity=1-gone;});
 $('stk').querySelectorAll('.fl').forEach((f,i)=>{f.style.transform=`translateZ(${60*sep}px) rotate(${(i-1)*8*sep}deg)`;});
 const c=$('stkP').getContext('2d');c.clearRect(0,0,1080,1920);
 if(T>=a+2.3&&T<a+4.2){const q=clamp((T-a-2.3)/1.9);let s=9;const Rn=()=>(s=s*16807%2147483647)/2147483647;
  for(let i=0;i<1100;i++){const x0=300+Rn()*480,y0=560+Rn()*760,r1=Rn(),tx=r1<.34?250:(r1<.67?540:830),ty=900+Rn()*450,dl=Rn()*.3,b=E.io(clamp((q-dl)/.7));
   const x=lerp(x0,tx+(Rn()-.5)*240,b)+Math.sin(q*9+i)*20*(1-b),y=lerp(y0,ty,b)-Math.sin(b*Math.PI)*200;
   c.fillStyle=`rgba(${150+Rn()*100|0},${200+Rn()*55|0},255,${Math.max(0,(1-Math.abs(q-.5)*1.7))*.9})`;c.fillRect(x,y,2.6,2.6);}}
 SAMP.forEach((s,i)=>{const e=$('sp'+i),kk=P(T,a+3.3+i*.2,a+4.0+i*.2,E.oB);e.style.opacity=clamp(kk*2);e.style.transform=`translateY(${lerp(200,-10*Math.sin(lt*1.4+i),clamp(kk))}px) scale(${lerp(.7,1,clamp(kk))})`;});
 rev($('samT'),T,a+3.4,T_NEO-.4);
 $('STK').style.opacity=1-P(T,T_NEO-.3,T_NEO,E.iC);}
function sceneNeon(T){const a=T_NEO;$('NEO').style.visibility='visible';
 rev($('neoH'),T,a+.1,T_J-.4);
 NEOC.forEach((n,i)=>{const s=a+.2+i*1.05,k=P(T,s,s+.55,E.oB);let depth=0;for(let j=i+1;j<NEOC.length;j++)depth+=P(T,a+.2+j*1.05,a+.75+j*1.05,E.io);
  const el=$('nc'+i);el.style.zIndex=i;el.style.opacity=T>=s?Math.max(0,1-depth*.3):0;
  el.style.transform=`translateY(${lerp(1300,0,clamp(k))-depth*70}px) scale(${1-depth*.07}) rotateX(${lerp(25,0,clamp(k))}deg)`;el.style.filter=`brightness(${1-depth*.3})`;});
 $('NEO').style.opacity=1-P(T,T_J-.3,T_J,E.iC);}
function sceneEnd(T){const a=T_END,lt=T-a;$('END').style.visibility='visible';
 let d='';for(let x=0;x<=1080;x+=10){const y=150+60*Math.sin(x/120+lt*3)*Math.sin(Math.PI*x/1080);d+=(x?'L':'M')+x+' '+y.toFixed(1);}$('wv').setAttribute('d',d);
 $('wave').style.opacity=P(T,a,a+.6);$('wv').style.strokeDasharray='1400';$('wv').style.strokeDashoffset=1400*(1-P(T,a,a+1.0,E.io));
 const lk=P(T,a+.1,a+.8,E.oB);$('eLogo').style.transform=`scale(${lerp(.6,1,clamp(lk))})`;$('eLogo').style.opacity=clamp(lk*2);
 const tk=P(T,a+.6,a+1.1);$('eTag').style.opacity=tk;$('eTag').style.letterSpacing=lerp(1,.45,tk)+'em';
 const nk=P(T,a+.9,a+1.4);$('eNum').style.opacity=nk;$('eNum').style.transform=`translateY(${lerp(40,0,nk)}px)`;
 [...$('chev').children].forEach((c,i)=>{c.style.opacity=(.25+.75*Math.max(0,Math.sin(lt*5-i*1.1)))*P(T,a+1.2,a+1.6);});
 const wk=P(T,a+1.5,a+2.0,E.oB);$('eWa').style.opacity=clamp(wk*2);$('eWa').style.transform=`scale(${clamp(wk)*(1+.02*Math.sin(lt*6))})`;
 $('eLeg').style.opacity=P(T,a+2,a+2.5);}
function seek(T){
 ['L','AIR','A','B','C','D','STK','NEO','J','END'].forEach(id=>{$(id).style.visibility='hidden';});
 $('flash').style.opacity=0;
 if(T<T_AIR+.05)sceneL(T);
 if(T>=T_AIR&&T<T_APL+.05)sceneAir(T);
 if(T>=T_APL&&T<T_STK+.05)sceneApple(T);
 if(T>=T_STK-.05&&T<T_NEO+.05)sceneStack(T);
 if(T>=T_NEO-.05&&T<T_J+.05)sceneNeon(T);
 if(T>=T_J-.05&&T<T_END+.05)sceneJ(T);
 if(T>=T_END-.05)sceneEnd(T);
 $('grain').style.transform=`translate(${(Math.floor(T*30)*37)%128}px,${(Math.floor(T*30)*91)%128}px)`;
}
'''
h=h[:s0]+NEWSEEK+h[e0:]
R("const TA=0,TB=5,TC=13,TD=19.5,TJ=23.5,DUR=33;","const TA=0,TB=5,TC=13,TD=19.5,TJ=24.5,DUR=35;")
pathlib.Path('premium.html').write_text(h); print('ok')
