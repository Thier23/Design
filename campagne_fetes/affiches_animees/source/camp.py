#!/usr/bin/env python3
# One campaign spot (9:16) chaining the 4 flyer ideas: Appel -> Billet -> Recette -> Villas -> Cadeau/CTA
import pathlib, shutil, sys
sys.argv = [sys.argv[0]]
import gen
from gen import BASE_CSS, FOOT, ENGINE_JS, TICKET_JS, PLANE, CHECK, TREE, ticket, villas_html, A
H = pathlib.Path(__file__).parent
PH = 'M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z'
def phone(sz, fill, rot=0): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" style="transform:rotate({rot}deg)"><path fill="{fill}" d="{PH}"/></svg>'
HOUSE = '<svg width="170" height="170" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round"><path d="M3 11.2L12 3.5l9 7.7"/><path d="M5.5 9.3V20h13V9.3"/><path d="M10 20v-5.5h4V20"/></svg>'

CSS = '''
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:var(--bg);color:var(--ink);will-change:transform}
#scA{--bg:#12161F;--ink:#fff;--acc:#C8102E;--acc2:#F2C94C}
#scB{--bg:#F6B624;--ink:#1C2333;--acc:#C8102E;--acc2:#1C2333}
#scR{--bg:#F4F6F3;--ink:#1F3D2E;--acc:#C8102E;--acc2:#C8102E}
#scC{--bg:#0E4535;--ink:#fff;--acc:#F6C945;--acc2:#F6C945}
.shade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}
/* A appel */
#a_sp{right:56px;top:150px;text-align:right;font-weight:800;font-size:40px;line-height:1.25;color:#F2C94C}
#a_in{left:0;right:0;top:370px;text-align:center;font-weight:500;font-size:44px;color:#B7BCC8}
#a_ic{left:390px;top:470px;width:300px;height:300px}
#a_ic .ring{position:absolute;inset:-26px;border-radius:50%;border:3px solid rgba(242,201,76,.75)}
#a_ic .wv{position:absolute;inset:0;border-radius:50%;border:4px solid rgba(200,16,46,.8)}
#a_ic .c{position:absolute;inset:0;border-radius:50%;background:#C8102E;display:grid;place-items:center;box-shadow:0 20px 60px rgba(200,16,46,.45)}
#a_t{left:40px;right:40px;top:860px;text-align:center;font-weight:800;font-size:96px;line-height:1.08;color:#fff}
#a_s{left:0;right:0;top:1110px;text-align:center;font-weight:500;font-size:40px;line-height:1.5;color:#E6E8EE}
#a_m{left:90px;right:90px;top:1250px;height:150px;border-radius:30px;background:#fff;text-align:center;padding-top:20px}
#a_m .l{font-weight:700;font-size:30px;color:#1C2333}#a_m .p{font-weight:900;font-size:72px;color:#C8102E;line-height:1.15}
.btn{position:absolute;top:1450px;width:300px;text-align:center;font-weight:700;font-size:30px;color:#fff}
.btn .o{width:150px;height:150px;border-radius:50%;margin:0 auto 14px;display:grid;place-items:center}
#a_no{left:130px}#a_no .o{background:#C8102E}#a_ok{left:650px}#a_ok .o{background:#2DB34A}
#a_iris{position:absolute;left:800px;top:1525px;width:10px;height:10px;margin:-5px 0 0 -5px;border-radius:50%;background:#F6B624;transform:scale(0)}
/* B billet */
#scB .hl{font-size:100px}
/* R recette */
#r_k{right:56px;top:150px;font-weight:800;font-size:42px;color:#C8102E}
#scR .hl{font-size:92px;color:#1F3D2E}.r{color:#C8102E}
.sec{position:absolute;left:56px;font-weight:900;font-size:44px;color:#1F3D2E}
.ing{position:absolute;left:56px;right:40px;display:flex;align-items:center;gap:18px;font-weight:500;font-size:37px;color:#1F3D2E}
.ing .c{width:44px;height:44px;flex:none;color:#1F3D2E}.ing b{font-weight:800}
.stp{position:absolute;left:56px;right:30px;display:flex;align-items:center;gap:24px;font-weight:700;font-size:33px;color:#1F3D2E}
.stp .o{width:78px;height:78px;border-radius:50%;background:#1F3D2E;color:#fff;display:grid;place-items:center;font-weight:900;font-size:40px;flex:none}
/* C cadeau */
#scC .hl{color:#fff;right:290px;font-size:98px}.y{color:#F6C945}
#tree{left:790px;top:330px;width:240px;height:360px}
#snow{left:0;top:0;width:1080px;height:1800px}#snow i{position:absolute;border-radius:50%;background:#fff}
#gift{left:50px;right:50px;top:740px;height:460px;background:#fff;border-radius:40px}
#gift .th{height:104px;background:#C8102E;border-radius:40px 40px 0 0;color:#fff;display:flex;align-items:center;padding:0 46px;font-weight:800;font-size:38px;white-space:nowrap;overflow:hidden}
#c_pr{left:46px;top:150px}#c_ap{left:46px;top:340px;font-weight:700;font-size:32px;color:#1C2333}
#c_cta{left:50px;right:50px;top:1260px;height:190px;border-radius:120px;background:#2DB34A;display:flex;align-items:center;gap:30px;padding:0 40px 0 24px;color:#fff;box-shadow:0 20px 50px rgba(0,0,0,.3)}
#c_cta .ic{width:142px;height:142px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none}
#c_cta b{display:block;font-weight:700;font-size:34px}#c_cta strong{display:block;font-weight:900;font-size:76px;line-height:1.05;white-space:nowrap}
#c_j{left:0;right:0;top:1530px;text-align:center;font-weight:900;font-size:52px;color:#fff}
#c_j2{left:0;right:0;top:1610px;text-align:center;font-weight:700;font-size:34px;color:#F6C945}
#logo{z-index:20}#legal,#foot{z-index:21}
'''

def body():
    ings = ['<b id="ip">5 000 000 F CFA</b>&nbsp;d’apport initial (à partir de)', '1 villa basse ou 1 duplex, au choix',
            '4 ou 5 pièces, selon l’appétit de la famille', '1 grosse envie d’être chez soi']
    ing = ''.join(f'<div class="ing" id="i{k}" style="top:{820+k*80}px"><span class="c">{CHECK}</span><span>{x}</span></div>' for k, x in enumerate(ings))
    stps = ['Appelez le <span id="tel" style="display:inline-block;margin-left:10px">07 00 07 77 66</span>.', 'Choisissez votre villa.', 'Nous vous accompagnons jusqu’au gros œuvre.']
    stp = ''.join(f'<div class="stp" id="s{k}" style="top:{1250+k*120}px"><span class="o">{k+1}</span><span>{x}</span></div>' for k, x in enumerate(stps))
    gift_num = '<div style="display:flex;margin-top:8px"><div class="num" id="c_num"></div><div class="cur">F CFA</div></div>'
    return f'''
<div class="sc" id="scA">
 <div class="abs" id="a_sp">Spécial fêtes<br>Noël &amp; Nouvel An</div>
 <div class="abs" id="a_in">Appel entrant…</div>
 <div class="abs" id="a_ic"><div class="wv" id="w1"></div><div class="wv" id="w2"></div><div class="ring"></div><div class="c" id="a_hc">{HOUSE}</div></div>
 <div class="abs" id="a_t"><div class="ln" id="a_h1"><span>Votre future villa</span></div><div class="ln" id="a_h2"><span>vous appelle !</span></div></div>
 <div class="abs" id="a_s">Bingerville · Villas basses &amp; duplex<br>4 et 5 pièces · Livraison au gros œuvre</div>
 <div class="abs" id="a_m"><div class="l">Message : « À partir de » (apport initial)</div><div class="p">5 000 000 F CFA</div></div>
 <div class="btn" id="a_no"><div class="o">{phone(80,'#fff',135)}</div>Continuer à louer</div>
 <div class="btn" id="a_ok"><div class="o" id="a_okc">{phone(80,'#fff')}</div>Décrocher</div>
 <div id="a_iris"></div><div class="shade" id="shA"></div>
</div>
<div class="sc" id="scB">
 <div class="abs hl" style="top:340px"><div class="ln" id="b_h1"><span>Embarquement</span></div><div class="ln" id="b_h2"><span>immédiat vers</span></div><div class="ln" id="b_h3"><span>votre chez-vous !</span></div></div>
 {ticket('BILLET PROPRIÉTAIRE • PROJET ÉLIXIR', 730)}
 <div class="abs" id="b_cta" style="left:56px;right:40px;top:1636px;font-weight:800;font-size:46px">Réservez votre place : <span style="color:#C8102E">07 00 07 77 66</span></div>
 <div class="shade" id="shB"></div>
</div>
<div class="sc" id="scR">
 <div class="abs" id="r_k">La recette des fêtes</div>
 <div id="rfly"><div class="abs hl" style="top:340px"><div class="ln" id="r_h1"><span>Comment préparer</span></div><div class="ln" id="r_h2"><span>votre propre villa</span></div><div class="ln" id="r_h3"><span class="r">à Bingerville ?</span></div></div>
 <div class="sec" id="sI" style="top:730px">LES INGRÉDIENTS</div>{ing}
 <div class="sec" id="sP" style="top:1160px">LA PRÉPARATION</div>{stp}</div>
 {villas_html(['ÉTAPE 2 · CHOISISSEZ VOTRE VILLA']*3)}
 <div class="shade" id="shR"></div>
</div>
<div class="sc" id="scC">
 <div class="abs" id="snow"></div>
 <div class="abs hl" style="top:340px"><div class="ln" id="c_h1"><span>Cette année,</span></div><div class="ln" id="c_h2"><span>offrez-vous</span></div><div class="ln" id="c_h3"><span class="y">les clés !</span></div></div>
 <div class="abs" id="tree">{TREE}</div>
 <div class="abs" id="gift"><div class="th"><span id="c_th">BILLET CADEAU • DÉPART 2027</span></div>
   <div class="fd pr" id="c_pr"><div class="l">À PARTIR DE</div>{gift_num}</div><div class="abs" id="c_ap">Apport initial pour concrétiser votre projet</div></div>
 <div class="abs" id="c_cta"><div class="ic">{phone(84,'#2DB34A')}</div><div><b>Appelez dès maintenant</b><strong>07 00 07 77 66</strong></div></div>
 <div class="abs" id="c_j">Joyeux Noël &amp; bonne année 2027 !</div>
 <div class="abs" id="c_j2">TP N’SIKAN · Projet Élixir · Bingerville</div>
</div>'''

JS = TICKET_JS.replace('function ticketSeq(t,a){', 'function ticketSeq(t,a,BEAT){') + r'''
const PLANE=`''' + PLANE + r'''`;
const SA=bt(0),SB=bt(16),SR=bt(32),SV=bt(48),SC=bt(72);
const SCN=[['scA',SA,SB,'shA'],['scB',SB,SR,'shB'],['scR',SR,SC,'shR'],['scC',SC,999,null]];
const SN=[];{let s=7;const R=()=>(s=(s*9301+49297)%233280)/233280;for(let i=0;i<60;i++){const e=document.createElement('i');const r=2+R()*5;e.style.width=e.style.height=r+'px';e.style.opacity=.25+R()*.45;$('snow').appendChild(e);SN.push([e,R()*1080,R()*1800,14+R()*26,R()*6]);}}
function scenes(t){SCN.forEach(([id,s,e,sh],i)=>{const inP=i==0?1:ioQ(P(t,s-.4,s+.2));const nx=SCN[i+1];const outP=nx?ioQ(P(t,nx[1]-.4,nx[1]+.2)):0;
  const vis=t>=s-.4&&t<(nx?nx[1]+.2:999);st(id,{display:vis?'block':'none',transform:`translateY(${(1-inP)*1920-outP*380}px)`,zIndex:i+1,borderRadius:inP<1?'60px 60px 0 0':'0'});
  if(sh)$(sh).style.opacity=outP*.45;});}
window.seek=function(t){
  scenes(t);
  pop('logo',t,T0+.05,.55,.7);
  // ---- A : incoming call (16 beats)
  fadeUp('a_sp',t,bt(.5),.45,-24);
  {const p=P(t,bt(1),bt(1)+.6);$('a_in').style.opacity=t<bt(1)?0:.6+.4*Math.abs(Math.sin((t-bt(1))*2.4));}
  pop('a_ic',t,bt(1),.55,.4);
  {const ring=t>bt(2)&&t<bt(12.2);const sh=ring?Math.sin(t*46)*6*(Math.sin((t-T0)*Math.PI/BEAT)>0?1:0):0;$('a_hc').style.transform=`rotate(${sh}deg)`;
   ['w1','w2'].forEach((w,k)=>{const ph=((t-bt(2))/(BEAT*2)+k*.5)%1;st(w,{opacity:ring?(1-ph)*.8:0,transform:`scale(${1+ph*.7})`});});}
  maskUp('a_h1',t,bt(3));maskUp('a_h2',t,bt(4));
  fadeUp('a_s',t,bt(5.5),.5,24);
  pop('a_m',t,bt(7),.5,.7);
  fadeUp('a_no',t,bt(8.5),.45,60);fadeUp('a_ok',t,bt(9),.45,60);
  {const k=t>bt(10)&&t<bt(12)?1+.12*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT*2)):1;$('a_okc').style.transform=`scale(${k*(t>bt(12)?1-.1*P(t,bt(12),bt(12.3)):1)})`;}
  {const p=ioQ(P(t,bt(12.5),bt(15.5)));st('a_iris',{transform:`scale(${p*480})`});}
  // ---- B : boarding pass (16 beats)
  ['b_h1','b_h2','b_h3'].forEach((h,k)=>maskUp(h,t,SB+.15+k*BEAT));
  ticketSeq(t,SB+BEAT*3,BEAT*.55);
  fadeUp('b_cta',t,SB+BEAT*14.6,.45,24);
  // ---- R : recipe (16 beats) then villas (24 beats)
  fadeUp('r_k',t,SR+.1,.45,-24);
  ['r_h1','r_h2','r_h3'].forEach((h,k)=>maskUp(h,t,SR+.15+k*BEAT));
  fadeUp('sI',t,SR+BEAT*3,.4,20);
  for(let k=0;k<4;k++){const a=SR+BEAT*(3.6+k*1.3);const e=$('i'+k);fadeUp(e,t,a,.4,0);e.style.transform=`translateX(${(1-oQ(P(t,a,a+.45)))*-60}px)`;draw(e.querySelector('.ck'),t,a+.1,.35);e.querySelector('.c').style.transform=`scale(${t>a+.1?oB(P(t,a+.1,a+.45),2):0})`;}
  {const a=SR+BEAT*3.6;const p=oC(P(t,a,a+1.3));$('ip').textContent=(Math.round(5e6*p/50000)*50000).toLocaleString('fr-FR').replace(/\s| /g,' ')+' F CFA';}
  fadeUp('sP',t,SR+BEAT*9,.4,20);
  for(let k=0;k<3;k++){const a=SR+BEAT*(9.6+k*1.6);const e=$('s'+k);fadeUp(e,t,a,.45,0);e.style.transform=`translateX(${(1-oQ(P(t,a,a+.5)))*-60}px)`;pop(e.querySelector('.o'),t,a,.45,.3);}
  $('tel').style.color=t>SR+BEAT*10?'#C8102E':'inherit';
  {const o=ioQ(P(t,SV-.3,SV+.3));const y=o*-1500;$('rfly').style.translate=`0 ${y}px`;$('rfly').style.opacity=t>SV+.3?0:1;$('r_k').style.opacity=t>SV+.3?0:(+$('r_k').style.opacity);}
  villas(t,SV);
  // ---- C : gift + CTA (16 beats, music ending)
  SN.forEach(([e,x,y,v,ph])=>{const yy=(y+t*v)%1800;e.style.left=(x+Math.sin(t*.6+ph)*14)+'px';e.style.top=yy+'px';});
  maskUp('c_h1',t,SC+.15);maskUp('c_h2',t,SC+.15+BEAT);
  {const a=SC+.15+BEAT*2;maskUp('c_h3',t,a);const g=t>a+.5?.5+.5*Math.sin((t-a)*2.2):0;document.querySelector('#c_h3 span').style.textShadow=`0 0 ${18*g}px rgba(246,201,69,${.55*g})`;}
  ['tr3','tr2','tr1'].forEach((id,k)=>{const a=SC+BEAT*(.5+k*.5);const p=oB(P(t,a,a+.4),1.6);const e=$(id);e.style.transformOrigin='110px 280px';e.style.transformBox='view-box';e.style.transform=`scale(${cl(p,0,2)})`;e.style.opacity=p>0?1:0;});
  {const a=SC+BEAT*2;const p=P(t,a,a+.5);const e=$('star');e.style.transformBox='fill-box';e.style.transformOrigin='center';e.style.transform=`scale(${oB(p,2)}) rotate(${(1-oC(p))*-140}deg)`;e.style.opacity=p>0?1:0;e.style.filter=t>a+.5?`drop-shadow(0 0 ${6+6*Math.abs(Math.sin(t*2))}px rgba(246,201,69,.9))`:'none';}
  [...$('orn').children].forEach((c,k)=>{const a=SC+BEAT*2.3+k*.08;const p=oB(P(t,a,a+.3),2);c.style.transformBox='fill-box';c.style.transformOrigin='center';const tw=t>SC+BEAT*4?.85+.15*Math.sin((t-T0)*Math.PI/BEAT*2+k*1.7):1;c.style.transform=`scale(${cl(p,0,2)*tw})`;});
  $('tree').style.transform=`rotate(${Math.sin(t*1.3)*1.2}deg)`;$('tree').style.transformOrigin='50% 100%';
  {const a=SC+BEAT*3.5;const p=oQ(P(t,a,a+.55));st('gift',{opacity:cl(p*2),transform:`translateY(${(1-p)*220}px) rotate(${(1-p)*-3}deg)`});typ('c_th',t,a+.3,.8);
   fadeUp('c_pr',t,a+BEAT*1.5,.4,20);$('c_num').innerHTML=digits(5e6*oC(P(t,a+BEAT*1.8,a+BEAT*4.5)));fadeUp('c_ap',t,a+BEAT*4.5,.4,16);}
  {const a=SC+BEAT*9;const p=P(t,a,a+.5);const k=t>a+.6?1+.03*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT)):1;st('c_cta',{opacity:cl(p*2.5),transform:`scale(${(.7+.3*oB(p))*k})`});}
  fadeUp('c_j',t,SC+BEAT*11,.5,30);fadeUp('c_j2',t,SC+BEAT*12,.5,20);
};'''

html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Campagne fêtes</title><style>:root{{--bg:#12161F;--ink:#fff}}{BASE_CSS}{CSS}</style></head>
<body><div id="st">{body()}
<div class="abs" id="logo"><img src="assets/logo_fete.png"></div>
{FOOT}</div><script>{ENGINE_JS}
{JS}
seek(T0+1);</script></body></html>'''
d = H / 'campagne'; d.mkdir(exist_ok=True)
if not (d / 'assets').exists(): shutil.copytree(A, d / 'assets')
(d / 'index.html').write_text(html); print('campagne ok')
