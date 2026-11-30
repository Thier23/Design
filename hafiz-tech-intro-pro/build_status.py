# Version « statut WhatsApp » 30 s : construite à partir de premium.html (logo, cartes néon, fin) + catalogue complet calé sur le tempo
import pathlib, json
B=json.load(open('/tmp/claude-0/-home-user-Design/c21475a1-ddb5-5520-9f6c-756cbee7dc63/scratchpad/mus/sel.json'))['B']
h=pathlib.Path('premium.html').read_text()
def R(a,b,n=1):
    global h
    assert h.count(a)==n,(a[:70],h.count(a)); h=h.replace(a,b)
# ---------- polices premium ----------
FONTS='''@font-face{font-family:UB;font-weight:600;src:url(assets/fonts/unbounded-latin-600-normal.woff2)}
@font-face{font-family:UB;font-weight:700;src:url(assets/fonts/unbounded-latin-700-normal.woff2)}
@font-face{font-family:UB;font-weight:800;src:url(assets/fonts/unbounded-latin-800-normal.woff2)}
@font-face{font-family:IT;font-weight:300;src:url(assets/fonts/inter-tight-latin-300-normal.woff2)}
@font-face{font-family:IT;font-weight:400;src:url(assets/fonts/inter-tight-latin-400-normal.woff2)}
@font-face{font-family:IT;font-weight:500;src:url(assets/fonts/inter-tight-latin-500-normal.woff2)}
@font-face{font-family:IT;font-weight:600;src:url(assets/fonts/inter-tight-latin-600-normal.woff2)}
@font-face{font-family:IT;font-weight:700;src:url(assets/fonts/inter-tight-latin-700-normal.woff2)}
@font-face{font-family:IT;font-weight:800;src:url(assets/fonts/inter-tight-latin-800-normal.woff2)}
'''
R("<style>\n","<style>\n"+FONTS,1)
NEW_CSS=f'''
#st{{font-family:IT,sans-serif!important}}
.nc h3,#neoH b,#eNum{{font-family:UB!important;font-weight:700!important;letter-spacing:-.02em!important}}
#neoH{{font-family:IT!important;font-weight:300!important}}
.nc p,#eWa>span,#eTag{{font-family:IT!important}}
/* HOOK + CATALOGUE */
#CAT{{background:#05060a;color:#fff}}
#cGlow{{position:absolute;left:-200px;top:300px;width:1480px;height:1300px;border-radius:50%;opacity:.42}}
#cWord{{position:absolute;left:0;right:0;top:640px;text-align:center;white-space:nowrap;font-family:UB;font-weight:800;font-size:300px;line-height:1;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3px rgba(255,255,255,.14)}}
#cFloor{{position:absolute;left:140px;top:1420px;width:800px;height:130px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,255,255,.16),rgba(255,255,255,0))}}
#cProd{{position:absolute;left:540px;top:930px}}
#cProd img{{position:absolute;left:0;top:0;transform:translate(-50%,-50%);filter:drop-shadow(0 50px 60px rgba(0,0,0,.6))}}
#cTag{{position:absolute;left:80px;top:1540px;font-family:IT;font-weight:700;font-size:26px;letter-spacing:.32em;color:rgba(255,255,255,.65)}}
#cName{{position:absolute;left:80px;right:80px;top:1580px;font-family:UB;font-weight:700;font-size:78px;letter-spacing:-.03em;line-height:1.05}}
#cCount{{position:absolute;right:80px;top:150px;font-family:UB;font-weight:600;font-size:34px;color:rgba(255,255,255,.6)}}
#cBrand{{position:absolute;left:80px;top:150px;font-family:IT;font-weight:800;font-size:26px;letter-spacing:.3em;padding:10px 22px;border-radius:30px;background:#fff;color:#05060a}}
#hook{{position:absolute;left:70px;right:70px;top:230px;font-family:UB;font-weight:800;font-size:92px;line-height:1.0;letter-spacing:-.035em}}
#hook em{{font-style:normal;color:#50C4FF}}
#slam{{position:absolute;left:0;right:0;top:760px;text-align:center;font-family:UB;font-weight:800;font-size:126px;line-height:.98;letter-spacing:-.04em}}
#slam span{{display:block}}#slam .c{{color:#50C4FF}}
/* MUR */
#WALL{{background:radial-gradient(900px 900px at 50% 45%,#10256e,#05070f 65%,#020306)}}
#wallT{{position:absolute;left:0;right:0;top:170px;text-align:center;font-family:UB;font-weight:800;font-size:96px;letter-spacing:-.04em;color:#fff;line-height:1}}
#wallT small{{display:block;font-family:IT;font-weight:500;font-size:36px;letter-spacing:.02em;margin-top:18px;color:#9FE0FF}}
#wall{{position:absolute;left:40px;top:470px;width:1000px;height:1300px}}
.wt{{position:absolute;width:236px;height:290px;border-radius:30px;background:linear-gradient(160deg,rgba(255,255,255,.1),rgba(255,255,255,.03));border:1.5px solid rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center}}
.wt img{{max-width:84%;max-height:68%;filter:drop-shadow(0 18px 18px rgba(0,0,0,.5))}}
.wt b{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-family:IT;font-weight:700;font-size:19px;color:#fff}}
'''
R("#flash{position:absolute;inset:0;background:#fff;opacity:0}","#flash{position:absolute;inset:0;background:#fff;opacity:0}"+NEW_CSS)
NEW_HTML='''
 <div class="sc" id="CAT"><div id="cGlow"></div><div id="cWord"></div><div id="cFloor"></div><div id="cProd"></div>
  <div id="cBrand"></div><div id="cCount"></div><div id="cTag"></div><div id="cName"></div>
  <div id="hook"></div><div id="slam"></div></div>
 <div class="sc" id="WALL"><div id="wallT">Tout est ici.<small>Apple · Samsung · Accessoires · Réparation</small></div><div id="wall"></div></div>
 <div id="flash"></div>'''
R(' <div id="flash"></div>',NEW_HTML)
JS=f'''
const BT={B:.6f};
const CATP=[
 ['APPLE','IPHONE','apple_iphone18pro','iPhone Pro',760,'#2f6bff'],
 ['APPLE','IPHONE','apple_iphone_air','iPhone Air',430,'#3d7dff'],
 ['APPLE','IPHONE','apple_iphone_duo','iPhone Duo',900,'#4c5cff'],
 ['APPLE','MAC','apple_macbook_pro','MacBook Pro',920,'#3a4a8a'],
 ['APPLE','WATCH','apple_watch_ultra4','Apple Watch Ultra',520,'#ff7a2f'],
 ['APPLE','WATCH','apple_watch_s12','Apple Watch',800,'#e0304f'],
 ['APPLE','AIRPODS','airpods5_out','AirPods',470,'#2a9bd6'],
 ['APPLE','AIRPODS','apple_airpods_pro3','AirPods Pro',520,'#2f6cc9'],
 ['APPLE','AIRPODS','../acc/airpods_max','AirPods Max',560,'#3d7dff'],
 ['SAMSUNG','GALAXY','samsung_s26_series','Samsung Galaxy',780,'#7b5cff'],
 ['SAMSUNG','FOLD','samsung_z_fold8_ultra','Galaxy Z Fold',400,'#6a3cff'],
 ['SAMSUNG','FLIP','samsung_z_flip8','Galaxy Z Flip',560,'#e0458f'],
 ['SAMSUNG','WATCH','samsung_watch_ultra2','Galaxy Watch',780,'#e08a2a'],
 ['SAMSUNG','BUDS','samsung_buds4','Galaxy Buds',480,'#4a58d6']];
const HOOKP=['apple_iphone18pro','samsung_z_fold8_ultra','apple_watch_ultra4','apple_airpods_pro3'];
$('cProd').innerHTML=CATP.map((p,i)=>`<img id="cp${{i}}" src="assets/produits/${{p[2]}}.png" style="width:${{p[4]}}px">`).join('')+HOOKP.map((f,i)=>`<img id="hp${{i}}" src="assets/produits/${{f}}.png" style="width:${{[700,380,500,520][i]}}px">`).join('');
$('wall').innerHTML=CATP.map((p,i)=>`<div class="wt" id="wt${{i}}" style="left:${{(i%4)*254}}px;top:${{Math.floor(i/4)*306}}px"><img src="assets/produits/${{p[2]}}.png"><b>${{p[3]}}</b></div>`).join('')+`<div class="wt" id="wt14" style="left:${{508}}px;top:${{3*306}}px;width:490px;background:#fff"><img src="assets/logo_hafiz_tech.png" style="max-width:86%;filter:none"></div>`;
'''
R("window.seek=seek;",JS+"\nwindow.seek=seek;")
s0=h.index("function seek(T){"); e0=h.index("\n/* --- logo --- */",s0) if "\n/* --- logo --- */" in h[s0:] else None
# remplacer uniquement la fonction seek (dernière définition)
i=h.index("function seek(T){"); j=h.index("\n}\n",i)+3
NEWSEEK=r'''function seek(T){
 const b=T/BT;
 ['L','AIR','A','B','C','D','STK','NEO','J','END','CAT','WALL'].forEach(id=>{$(id).style.visibility='hidden';$(id).style.opacity=1;$(id).style.transform='';});
 $('flash').style.opacity=0;
 // 0–4 temps : accroche (4 produits qui claquent sur les temps)
 if(b<4.05)hook(T,b);
 // 4–8 temps : logo (animation accélérée)
 if(b>=4&&b<8.05){sceneL((b-4)*BT*2.05);const z=P(b,7.4,8,E.iC);$('L').style.opacity=1-z;}
 // 8–38 temps : TOUT APPLE / catalogue / TOUT SAMSUNG / catalogue
 if(b>=8&&b<40.05)catalogue(T,b);
 // 38–42 temps : le mur de produits
 if(b>=40&&b<44.05)wall(T,b);
 // 42–50 temps : services en cartes néon (accéléré)
 if(b>=42&&b<50.05){const tl=(b-42)*BT;sceneNeon(T_NEO+tl*1.38);}
 // 50 temps → fin : contacts
 if(b>=50)sceneEnd(T_END+(b-50)*BT);
 $('grain').style.transform=`translate(${(Math.floor(T*30)*37)%128}px,${(Math.floor(T*30)*91)%128}px)`;
}
function flashOn(b,beats,amt=.35){let f=0;for(const k of beats){if(b>=k)f=Math.max(f,amt*Math.exp(-(b-k)*BT*12));}$('flash').style.opacity=f;}
function hook(T,b){$('CAT').style.visibility='visible';
 ['cBrand','cCount','cTag','cName','cWord','slam'].forEach(id=>$(id).style.opacity=0);
 CATP.forEach((p,i)=>$('cp'+i).style.opacity=0);
 const i=Math.min(3,Math.floor(b)),ph=(b-i)*BT;
 HOOKP.forEach((f,k)=>{const e=$('hp'+k);if(k!==i){e.style.opacity=0;return;}const k2=E.oX(clamp(ph/.22));
  e.style.opacity=1;e.style.transform=`translate(-50%,-50%) scale(${lerp(1.5,1,k2)*(1+.06*ph)}) rotate(${(k%2?-1:1)*lerp(10,0,k2)}deg)`;e.style.filter=`blur(${(1-k2)*16}px) drop-shadow(0 50px 60px rgba(0,0,0,.6))`;});
 $('cGlow').style.background=`radial-gradient(closest-side,${['#1E4FD0','#6c4cff','#ff7a2f','#50C4FF'][i]},rgba(0,0,0,0))`;
 const hk=$('hook');hk.innerHTML='Le téléphone<br>que vous voulez&nbsp;?<br><em>On l’a.</em>';hk.style.opacity=P(b,0,.5);hk.style.transform=`translateY(${lerp(40,0,P(b,0,.6))}px)`;
 flashOn(b,[0,1,2,3],.1);
 $('CAT').style.opacity=1-P(b,3.7,4,E.lin);}
function catalogue(T,b){$('CAT').style.visibility='visible';HOOKP.forEach((f,k)=>$('hp'+k).style.opacity=0);$('hook').style.opacity=0;
 // titres « TOUT APPLE. » (8–10) et « TOUT SAMSUNG. » (26–28)
 const sl=$('slam');let showSlam=false;
 if(b<10){showSlam=true;sl.innerHTML='<span>TOUT</span><span class="c">APPLE.</span>';}
 else if(b>=28&&b<30){showSlam=true;sl.innerHTML='<span>TOUT</span><span class="c">SAMSUNG.</span>';}
 const sb=b<10?b-8:b-28;sl.style.opacity=showSlam?1:0;sl.style.transform=`scale(${showSlam?lerp(1.6,1,E.oX(clamp(sb*BT/.25)))*(1+.03*sb):1})`;sl.style.filter=`blur(${showSlam?(1-E.oX(clamp(sb*BT/.25)))*14:0}px)`;
 // produit courant : 2 temps chacun
 let idx=-1,pb=0;
 if(b>=10&&b<28){idx=Math.floor((b-10)/2);pb=(b-10)-idx*2;}
 if(b>=30&&b<40){idx=9+Math.floor((b-30)/2);pb=(b-30)-(idx-9)*2;}
 CATP.forEach((p,i)=>{const e=$('cp'+i);if(i!==idx){e.style.opacity=0;return;}
  const t=pb*BT,k=E.oX(clamp(t/.3)),out=E.iC(clamp((t-(2*BT-.16))/.16)),dir=i%2?-1:1;
  e.style.opacity=1;e.style.transform=`translate(-50%,-50%) translateX(${dir*lerp(420,0,k)-dir*600*out}px) scale(${lerp(.85,1,k)*(1+.05*t)}) rotate(${dir*lerp(8,0,k)}deg)`;e.style.filter=`blur(${(1-k)*14+out*18}px) drop-shadow(0 50px 60px rgba(0,0,0,.6))`;});
 const on=idx>=0;['cBrand','cCount','cTag','cName','cWord'].forEach(id=>$(id).style.opacity=on?1:0);
 if(on){const p=CATP[idx];const t=pb*BT;
  $('cBrand').textContent=p[0];$('cCount').textContent=String(idx<9?idx+1:idx-8).padStart(2,'0')+(idx<9?' / 09':' / 05');
  $('cTag').textContent='NOUVEAUTÉ · '+p[1];$('cName').textContent=p[3];$('cWord').textContent=p[1];
  const tk=E.oX(clamp((t-.06)/.3));$('cName').style.transform=`translateY(${lerp(50,0,tk)}px)`;$('cName').style.opacity=tk;$('cTag').style.opacity=tk*.9;
  $('cWord').style.transform=`translateX(${-(t*120)}px) scale(${lerp(1.15,1,E.oX(clamp(t/.4)))})`;
  $('cGlow').style.background=`radial-gradient(closest-side,${p[5]},rgba(0,0,0,0))`;}
 else $('cGlow').style.background='radial-gradient(closest-side,#1E4FD0,rgba(0,0,0,0))';
 const beats=[8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38];flashOn(b,beats,.08);
 $('CAT').style.opacity=1-P(b,39.7,40,E.lin);}
function wall(T,b){$('WALL').style.visibility='visible';const t=(b-40)*BT;
 for(let i=0;i<15;i++){const e=$('wt'+i),s=i*.045,k=E.oB(clamp((t-s)/.35));e.style.opacity=clamp((t-s)/.1);e.style.transform=`translateY(${lerp(140,0,clamp(k))}px) scale(${lerp(.6,1,k)})`;}
 const tk=E.oX(clamp(t/.4));$('wallT').style.opacity=tk;$('wallT').style.transform=`scale(${lerp(1.3,1,tk)})`;
 $('WALL').style.transform=`scale(${1+.03*t})`;flashOn(b,[40],.14);$('WALL').style.opacity=1-P(b,43.7,44,E.lin);}
'''
h=h[:i]+NEWSEEK+h[j:]
R("const TA=0,TB=5,TC=13,TD=19.5,TJ=24.5,DUR=35;","const TA=0,TB=5,TC=13,TD=19.5,TJ=24.5,DUR=30;")
pathlib.Path('status.html').write_text(h); print('ok')
