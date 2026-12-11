#!/usr/bin/env python3
# Photoreal campaign spot: 4 ideas on realistic photo plates + composited UI/motion graphics.
import pathlib
H = pathlib.Path(__file__).parent
OUT = H.parent / 'real'
ns = {'__file__': str(H / 'gen.py')}
exec((H / 'gen.py').read_text().split("for name, fn in")[0], ns)
BASE_CSS, FOOT, ENGINE_JS = ns['BASE_CSS'], ns['FOOT'], ns['ENGINE_JS']
PH = 'M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z'
def phone(sz, fill, rot=0): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" style="transform:rotate({rot}deg)"><path fill="{fill}" d="{PH}"/></svg>'
HOUSE = '<svg width="74" height="74" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round"><path d="M3 11.2L12 3.5l9 7.7"/><path d="M5.5 9.3V20h13V9.3"/><path d="M10 20v-5.5h4V20"/></svg>'
CK = '<svg width="30" height="30" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLANE_I = '<svg viewBox="0 0 24 24" width="40" height="40"><path fill="#fff" transform="rotate(90 12 12)" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 00-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'

CSS = '''
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:#000;will-change:transform}
.plate{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:50% 50%}
.plate>img.bg{position:absolute;left:0;top:0;width:1080px;height:1920px}
.scrimT{position:absolute;left:0;right:0;top:0;height:820px;background:linear-gradient(rgba(5,8,14,.82),rgba(5,8,14,.45) 55%,transparent)}
.scrimB{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(transparent,rgba(5,8,14,.55) 40%,rgba(5,8,14,.88))}
.shade{position:absolute;inset:0;background:#000;opacity:0;z-index:50}
.ttl{position:absolute;left:56px;right:56px;font-weight:800;line-height:1.06;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.45)}
.kick{position:absolute;right:56px;top:150px;text-align:right;font-weight:800;font-size:38px;line-height:1.25;color:#F2C94C;text-shadow:0 2px 14px rgba(0,0,0,.5)}
.glass{background:rgba(255,255,255,.12);border:1.5px solid rgba(255,255,255,.28);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-radius:28px;color:#fff}
.nc{position:absolute;right:16px;bottom:10px;font-weight:600;font-style:italic;font-size:20px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.9)}
/* phone screen UI (bbox 458..764 x 538..1198) */
#scrM{position:absolute;left:0;top:0;width:1080px;height:1920px;-webkit-mask:url(assets/phone_mask.png) 0 0/1080px 1920px no-repeat;mask:url(assets/phone_mask.png) 0 0/1080px 1920px no-repeat}
#ui{position:absolute;left:452px;top:532px;width:318px;height:672px;background:linear-gradient(#1D2536,#0E121A);color:#fff;font-family:M}
#ui .x{position:absolute;left:0;right:0;text-align:center}
#u_in{top:70px;font-weight:500;font-size:19px;color:#AEB4C2}
#u_av{left:94px;top:112px;width:130px;height:130px;border-radius:50%;background:#C8102E;display:grid;place-items:center}
#u_nm{top:262px;font-weight:800;font-size:27px}#u_sb{top:302px;font-weight:500;font-size:15px;color:#D0D4DE}
#u_pr{left:22px;right:22px;top:345px;border-radius:14px;background:#fff;color:#C8102E;padding:8px 0 9px;font-weight:900;font-size:27px}
#u_pr small{display:block;font-weight:700;font-size:12px;color:#1C2333}
.ub{position:absolute;top:500px;width:110px;text-align:center;font-weight:700;font-size:14px}.ub .o{width:76px;height:76px;border-radius:50%;margin:0 auto 8px;display:grid;place-items:center}
#u_no{left:22px}#u_no .o{background:#E5303F}#u_ok{right:22px}#u_ok .o{background:#2DB34A}
#u_rip{position:absolute;right:39px;top:500px;width:76px;height:76px;border-radius:50%;border:4px solid #7CF29A;opacity:0}
#u_call{position:absolute;inset:0;opacity:0;background:#000;overflow:hidden}
#u_call img{position:absolute;top:0;height:100%;left:50%;transform:translateX(-50%)}
#u_call .g{position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.6),transparent 30%,transparent 55%,rgba(0,0,0,.85))}
#u_tm{top:54px;font-weight:600;font-size:16px;color:#9BE3AE}#u_vn{top:78px;font-weight:800;font-size:27px}
#u_inf{left:18px;right:18px;bottom:110px;font-weight:700;font-size:17px;line-height:1.4}
#u_inf b{display:inline-block;background:#C8102E;padding:3px 10px;border-radius:8px;font-weight:900;font-size:20px;margin-top:6px}
#u_end{position:absolute;left:50%;bottom:26px;width:62px;height:62px;margin-left:-31px;border-radius:50%;background:#E5303F;display:grid;place-items:center}
#ui .nc{font-size:12px;bottom:auto;top:118px;right:10px}
#a_glow{position:absolute;left:380px;top:470px;width:460px;height:800px;border-radius:60px;box-shadow:0 0 120px 30px rgba(242,201,76,.0)}
#a_sub{position:absolute;left:56px;right:56px;top:1330px;padding:28px 34px}
#a_sub .l{font-weight:700;font-size:34px;line-height:1.45}
#a_sub .p{margin-top:12px;font-weight:900;font-size:58px;color:#fff}#a_sub .p small{font-weight:700;font-size:28px;color:#F2C94C;display:block}
/* B */
#bp{position:absolute;left:50px;top:1010px;width:980px;height:560px;border-radius:34px;background:#fff;color:#1C2333;box-shadow:0 40px 90px rgba(0,0,0,.45)}
#bp .th{height:92px;border-radius:34px 34px 0 0;background:#C8102E;color:#fff;font-weight:800;font-size:32px;display:flex;align-items:center;gap:14px;padding:0 38px;white-space:nowrap}
.bf{position:absolute}.bf .l{font-weight:700;font-size:21px;color:#6B6F78;letter-spacing:.04em}.bf .v{font-weight:800;font-size:40px;margin-top:6px;white-space:nowrap}
#bp .stub{position:absolute;left:640px;top:92px;right:0;bottom:0;border-left:5px dashed #1C2333;padding:28px 24px}
#bp .stub .l{font-weight:700;font-size:21px;color:#6B6F78}#bp .stub .p{font-weight:900;font-size:44px;color:#C8102E;line-height:1.05;margin-top:6px}#bp .stub .p span{display:block;font-size:28px}
#bp .bc{position:absolute;left:24px;right:24px;bottom:30px;height:84px;background:repeating-linear-gradient(90deg,#1C2333 0 5px,transparent 5px 9px,#1C2333 9px 11px,transparent 11px 18px,#1C2333 18px 25px,transparent 25px 29px)}
#bp .stamp{position:absolute;left:600px;top:300px;border:8px solid #C8102E;border-radius:18px;color:#C8102E;padding:10px 22px;font-weight:900;font-size:46px;letter-spacing:.06em;opacity:0;background:rgba(255,255,255,.6);text-align:center;line-height:1}
#bp .stamp small{display:block;font-size:17px;letter-spacing:.1em;margin-top:6px}
#dest{position:absolute;left:60px;top:960px;width:960px;border-radius:30px;background:#fff;padding:12px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0}
#dest .im{position:relative;border-radius:20px;overflow:hidden}#dest img{display:block;width:100%}
#dcap{position:absolute;left:56px;right:56px;top:1640px;font-weight:800;font-size:40px;color:#fff;opacity:0;text-shadow:0 2px 14px rgba(0,0,0,.6)}
#dcap small{display:block;font-weight:600;font-size:30px;color:#F2C94C}
/* C */
.ing{position:absolute;left:56px;width:620px;padding:22px 26px;display:flex;align-items:center;gap:18px;opacity:0}
.ing .c{width:52px;height:52px;border-radius:50%;background:#2DB34A;display:grid;place-items:center;flex:none}
.ing b{display:block;font-weight:900;font-size:36px}.ing span{display:block;font-weight:600;font-size:25px;color:#E8EAEE}
#steam{position:absolute;left:0;top:0;width:1080px;height:1920px;pointer-events:none}
#steam i{position:absolute;border-radius:50%;background:radial-gradient(rgba(255,255,255,.55),rgba(255,255,255,0) 70%)}
#rv{position:absolute;left:60px;top:700px;width:960px;border-radius:30px;background:#fff;padding:12px;box-shadow:0 30px 80px rgba(0,0,0,.5);opacity:0}
#rv .im{position:relative;border-radius:20px;overflow:hidden}#rv img{display:block;width:100%}
#rv .nm{position:absolute;left:24px;top:22px;background:#C8102E;color:#fff;font-weight:900;font-size:32px;padding:8px 20px;border-radius:12px}
.st{position:absolute;left:56px;right:56px;display:flex;align-items:center;gap:20px;padding:18px 24px;font-weight:700;font-size:31px;opacity:0}
.st .o{width:58px;height:58px;border-radius:50%;background:#C8102E;display:grid;place-items:center;font-weight:900;font-size:30px;flex:none}
/* D */
#snow{position:absolute;left:0;top:0;width:1080px;height:1800px}#snow i{position:absolute;border-radius:50%;background:#fff}
#glow{position:absolute;left:240px;top:1180px;width:600px;height:500px;border-radius:50%;background:radial-gradient(rgba(255,214,120,.75),rgba(255,190,80,.25) 40%,transparent 70%);mix-blend-mode:screen;opacity:0}
#gc{position:absolute;left:60px;right:60px;top:700px;border-radius:30px;background:#fff;color:#1C2333;overflow:hidden;opacity:0;box-shadow:0 30px 80px rgba(0,0,0,.5)}
#gc .h{background:#C8102E;color:#fff;font-weight:800;font-size:31px;padding:18px 32px}
#gc .b{padding:14px 32px 4px;display:flex;align-items:flex-end;gap:14px}#gc .l{font-weight:800;font-size:23px}
#gc .num{font-weight:900;font-size:84px;color:#C8102E;line-height:1;display:flex}#gc .num span{display:inline-block;width:.64em;text-align:center}#gc .num span.sp{width:.24em}
#gc .cu{font-weight:900;font-size:34px;color:#C8102E;padding-bottom:8px}#gc .ap{font-weight:700;font-size:25px;padding:6px 32px 22px}
#cta{position:absolute;left:50px;right:50px;top:1040px;height:176px;border-radius:120px;background:#2DB34A;color:#fff;display:flex;align-items:center;gap:26px;padding:0 36px 0 20px;box-shadow:0 20px 60px rgba(0,0,0,.5);opacity:0}
#cta .ic{width:134px;height:134px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none}
#cta b{display:block;font-weight:700;font-size:31px}#cta strong{display:block;font-weight:900;font-size:72px;line-height:1.05;white-space:nowrap}
#jn{position:absolute;left:0;right:0;top:1250px;text-align:center;font-weight:900;font-size:46px;color:#fff;opacity:0;text-shadow:0 2px 14px rgba(0,0,0,.6)}
#logo{z-index:60}#legal,#foot{z-index:61}
'''

def ttl(i, top, size, lines):
    return f'<div class="ttl" style="top:{top}px;font-size:{size}px">' + ''.join(f'<div class="ln" id="{i}{k}"><span>{l}</span></div>' for k, l in enumerate(lines)) + '</div>'

ings = [('5 000 000 F CFA', 'd’apport initial (à partir de)'), ('1 villa basse ou 1 duplex', 'au choix'),
        ('4 ou 5 pièces', 'selon l’appétit de la famille'), ('1 grosse envie', 'd’être chez soi')]
BODY = f'''
<div class="sc" id="scA"><div class="plate" id="pA"><img class="bg" src="assets/r_phone.jpg">
  <div id="scrM"><div id="ui">
   <div class="x" id="u_in">Appel entrant…</div><div class="abs" id="u_av">{HOUSE}</div>
   <div class="x" id="u_nm">Votre future villa</div><div class="x" id="u_sb">Bingerville · Villas basses &amp; duplex</div>
   <div class="x" id="u_pr"><small>Message : « À partir de » (apport initial)</small>5 000 000 F CFA</div>
   <div class="ub" id="u_no"><div class="o">{phone(36,'#fff',135)}</div>Continuer à louer</div>
   <div class="ub" id="u_ok"><div class="o" id="u_okc">{phone(36,'#fff')}</div>Décrocher</div><div id="u_rip"></div>
   <div id="u_call"><img src="assets/familiale.jpg"><div class="g"></div><div class="x" id="u_tm">Appel en cours · 00:01</div><div class="x" id="u_vn">Villa Familiale</div>
     <div class="nc">Image non contractuelle</div>
     <div class="abs" id="u_inf">Duplex · 4 ou 5 pièces<br>Livraison au gros œuvre<br><b>dès 5 000 000 F CFA</b></div><div id="u_end">{phone(30,'#fff',135)}</div></div>
  </div></div></div>
 <div class="scrimT" style="height:560px"></div><div class="scrimB" style="height:700px"></div>
 <div class="kick" id="a_k">Spécial fêtes<br>Noël &amp; Nouvel An</div>
 {ttl('a_t', 300, 76, ['Votre future villa', 'vous appelle !'])}
 <div class="glass" id="a_sub"><div class="l">Bingerville · Villas basses &amp; duplex<br>4 et 5 pièces · Livraison au gros œuvre</div><div class="p"><small>À partir de (apport initial)</small>5 000 000 F CFA</div></div>
 <div class="shade" id="shA"></div></div>

<div class="sc" id="scB"><div class="plate" id="pB"><img class="bg" src="assets/r_plane.jpg"></div>
 <div class="scrimT" style="height:700px;opacity:.8"></div><div class="scrimB" style="height:600px;opacity:.6"></div>
 {ttl('b_t', 300, 84, ['Embarquement', 'immédiat vers', 'votre chez-vous !'])}
 <div id="dest"><div class="im"><img src="assets/douceur.webp"><div class="nc">Image non contractuelle</div></div></div>
 <div id="dcap">Destination : Villa Douceur, Bingerville<small>Duplex · Livraison au gros œuvre</small></div>
 <div id="bp"><div class="th">{PLANE_I}BILLET PROPRIÉTAIRE • PROJET ÉLIXIR</div>
  <div class="bf" id="bf1" style="left:38px;top:122px"><div class="l">PASSAGER</div><div class="v" id="bv1">VOUS et votre famille</div></div>
  <div class="bf" id="bf2" style="left:38px;top:232px"><div class="l">DESTINATION</div><div class="v" id="bv2">BINGERVILLE</div></div>
  <div class="bf" id="bf3" style="left:390px;top:232px"><div class="l">PIÈCES</div><div class="v" id="bv3">4 ou 5</div></div>
  <div class="bf" id="bf4" style="left:38px;top:342px"><div class="l">CLASSE</div><div class="v" id="bv4">VILLA BASSE</div></div>
  <div class="bf" id="bf5" style="left:390px;top:342px"><div class="l">SURCLASSEMENT</div><div class="v" id="bv5">DUPLEX</div></div>
  <div class="bf" id="bf6" style="left:38px;top:456px"><div class="v" style="font-size:30px;font-weight:700">Livraison au gros œuvre</div></div>
  <div class="stub"><div class="l">À PARTIR DE</div><div class="p" id="bpp"></div><div class="l" style="margin-top:8px">Apport initial</div><div class="bc" id="bbc"></div></div>
  <div class="stamp" id="bst">VALIDÉ<small>SPÉCIAL FÊTES</small></div></div>
 <div class="shade" id="shB"></div></div>

<div class="sc" id="scC"><div class="plate" id="pC"><img class="bg" src="assets/r_pot.jpg"><div id="steam"></div><div class="shade" id="dimC" style="z-index:1;opacity:0"></div></div>
 <div class="scrimT" style="height:760px"></div>
 <div class="kick" id="c_k" style="color:#fff">La recette des fêtes</div>
 {ttl('c_t', 300, 74, ['Comment préparer', 'votre propre villa', '<span style="color:#F2C94C">à Bingerville ?</span>'])}
 ''' + ''.join(f'<div class="ing glass" id="g{k}" style="top:{620+k*120}px"><div class="c">{CK}</div><div><b>{a}</b><span>{b}</span></div></div>' for k, (a, b) in enumerate(ings)) + f'''
 <div id="rv"><div class="im"><img src="assets/bonheur.webp"><div class="nm">Villa Bonheur</div><div class="nc">Image non contractuelle</div></div></div>
 <div class="st glass" id="st0" style="top:1240px"><span class="o">1</span><span>Appelez le <b style="color:#F2C94C">07 00 07 77 66</b></span></div>
 <div class="st glass" id="st1" style="top:1350px"><span class="o">2</span><span>Choisissez votre villa</span></div>
 <div class="st glass" id="st2" style="top:1460px"><span class="o">3</span><span>Nous vous accompagnons jusqu’au gros œuvre</span></div>
 <div class="shade" id="shC"></div></div>

<div class="sc" id="scD"><div class="plate" id="pD"><img class="bg" src="assets/r_gift.jpg"><div id="glow"></div><div class="shade" id="dimD" style="z-index:1;opacity:0"></div></div>
 <div id="snow"></div><div class="scrimT" style="height:640px;opacity:.7"></div>
 {ttl('d_t', 300, 92, ['Cette année,', 'offrez-vous', '<span style="color:#F2C94C">les clés !</span>'])}
 <div id="gc"><div class="h">BILLET CADEAU • DÉPART 2027</div><div class="b"><div><div class="l">À PARTIR DE</div><div class="num" id="gnum"></div></div><div class="cu">F CFA</div></div><div class="ap">Apport initial pour concrétiser votre projet</div></div>
 <div id="cta"><div class="ic">{phone(78,'#2DB34A')}</div><div><b>Appelez dès maintenant</b><strong>07 00 07 77 66</strong></div></div>
 <div id="jn">Joyeux Noël &amp; bonne année 2027 !</div></div>
'''

JS = r'''
const SA=bt(0),SB=bt(20),SC=bt(40),SD=bt(60),B=k=>k*BEAT,lerp=(a,b,p)=>a+(b-a)*p;
const SCN=[['scA',SA,'shA'],['scB',SB,'shB'],['scC',SC,'shC'],['scD',SD,null]];
function scenes(t){SCN.forEach(([id,s,sh],i)=>{const nx=SCN[i+1];const inP=i==0?1:ioQ(P(t,s-.35,s+.25));const outP=nx?ioQ(P(t,nx[1]-.35,nx[1]+.25)):0;
 const vis=t>=s-.35&&t<(nx?nx[1]+.25:999);st(id,{display:vis?'block':'none',zIndex:i+1,clipPath:i==0?'none':`inset(${(1-inP)*100}% 0 0 0)`,transform:`translateY(${-outP*200}px)`});if(sh)$(sh).style.opacity=outP*.6;});}
function rnd(seed){let s=seed;return()=>(s=(s*9301+49297)%233280)/233280;}
const SN=[];{const R=rnd(5);for(let i=0;i<80;i++){const e=document.createElement('i');const r=2+R()*6;e.style.width=e.style.height=r+'px';e.style.opacity=.25+R()*.55;e.style.filter=r>6?'blur(1.5px)':'none';$('snow').appendChild(e);SN.push([e,R()*1080,R()*1800,20+R()*40,R()*6]);}}
const STM=[];{const R=rnd(9);for(let i=0;i<26;i++){const e=document.createElement('i');const r=120+R()*200;e.style.width=e.style.height=r+'px';$('steam').appendChild(e);STM.push([e,420+R()*260,r,R()*4,.6+R()*.8]);}}
window.seek=function(t){
 scenes(t);pop('logo',t,T0+.05,.55,.7);
 // ===== A: real phone, composited incoming call
 {const s=SA;const u=t-s;const z=ioQ(P(t,s+B(16.5),s+B(20.2)));
  // slow push-in, then dive into the screen (screen centre 611,868)
  const k=1.02+u*.006+z*2.4;st('pA',{transformOrigin:'611px 868px',transform:`scale(${k})`});
  ['a_t0','a_t1'].forEach((h,i)=>maskUp(h,t,s+B(.5+i*.8)));fadeUp('a_k',t,s+B(.3),.45,-20);
  ['a_k','a_t0','a_t1','a_sub'].forEach(e=>{if(t>s+B(16.5))$(e).style.opacity=(+$(e).style.opacity||1)*(1-P(t,s+B(16.5),s+B(17.5)));});
  document.querySelectorAll('#scA .scrimT,#scA .scrimB').forEach(e=>e.style.opacity=1-z);
  const ring=t>s+B(1.5)&&t<s+B(9.6);const vib=ring&&Math.sin((t-T0)*Math.PI/BEAT*2)>0?Math.sin(t*70)*1.2:0;$('ui').style.transform=`translateX(${vib}px)`;
  fadeUp('u_in',t,s+B(1),.4,8);if(ring)$('u_in').style.opacity=.55+.45*Math.abs(Math.sin(u*2.6));
  pop('u_av',t,s+B(1.5),.5,.4);{const g=ring?.5+.5*Math.sin((t-T0)*Math.PI/BEAT*2):0;$('u_av').style.boxShadow=`0 0 0 ${6+g*12}px rgba(242,201,76,${.35-.2*g})`;}
  fadeUp('u_nm',t,s+B(2),.4,10);fadeUp('u_sb',t,s+B(2.4),.4,8);pop('u_pr',t,s+B(3),.45,.7);fadeUp('u_no',t,s+B(4),.4,20);fadeUp('u_ok',t,s+B(4.4),.4,20);
  {const q=t>s+B(5)&&t<s+B(9.4)?1+.12*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT*2)):1;$('u_okc').style.transform=`scale(${q})`;}
  {const p=P(t,s+B(9.4),s+B(10.4));st('u_rip',{opacity:p>0&&p<1?1-p:0,transform:`scale(${1+p*1.8})`});}
  {const p=ioQ(P(t,s+B(9.6),s+B(10.4)));st('u_call',{opacity:p>0?1:0,clipPath:`circle(${p*150}% at 82% 80%)`});
   $('u_tm').textContent='Appel en cours · 00:'+String(Math.max(1,Math.min(59,Math.floor(t-(s+B(10)))+1))).padStart(2,'0');
   $('u_call').querySelector('img').style.transform=`translateX(-50%) scale(${1.04+.05*P(t,s+B(10),s+B(20))})`;fadeUp('u_vn',t,s+B(10.6),.4,10);fadeUp('u_inf',t,s+B(11.2),.45,12);}
  {const p=oQ(P(t,s+B(6),s+B(7)));st('a_sub',{opacity:p*(t>s+B(16.5)?1-P(t,s+B(16.5),s+B(17.5)):1),transform:`translateY(${(1-p)*60}px)`});}
 }
 // ===== B: real sky, boarding pass, destination
 {const s=SB;const u=t-s;st('pB',{transform:`scale(${1.12-u*.006}) translate(${-u*6}px,${u*3}px)`});
  ['b_t0','b_t1','b_t2'].forEach((h,i)=>maskUp(h,t,s+B(.4+i*.7)));
  {const a=s+B(2.6);const p=oQ(P(t,a,a+.6));const out=ioQ(P(t,s+B(12),s+B(12.9)));
   st('bp',{opacity:t>=a?1:0,transform:`translateY(${(1-p)*900+out*1300}px) rotate(${(1-p)*4-out*8}deg)`});
   [1,2,3,4,5].forEach((k,i)=>{fadeUp('bf'+k,t,a+B(1+i*.7),.35,14);scr('bv'+k,t,a+B(1+i*.7)+.06,.4);});fadeUp('bf6',t,a+B(4.6),.35,14);
   $('bpp').innerHTML=(Math.round(5e6*oC(P(t,a+B(4.4),a+B(6.6)))/50000)*50000).toLocaleString('fr-FR').replace(/\s| /g,' ')+'<span>F CFA</span>';
   {const p=oC(P(t,a+B(5),a+B(6.6)));st('bbc',{clipPath:`inset(0 ${(1-p)*100}% 0 0)`});}
   {const q=a+B(7.6);const p=P(t,q,q+.16);st('bst',{opacity:p>0?1:0,transform:`rotate(-10deg) scale(${2.3-1.3*oC(p)})`});const sk=t>q+.16&&t<q+.5?Math.sin((t-q)*70)*8*(1-P(t,q+.16,q+.5)):0;if(sk)$('bp').style.transform+=` translate(${sk}px,${sk*.4}px)`;}}
  {const d=oQ(P(t,s+B(12.6),s+B(13.8)));st('dest',{opacity:d,transform:`translateY(${(1-d)*200}px) scale(${.9+.1*d})`});$('dest').querySelector('img').style.transform=`scale(${1.07-.07*P(t,s+B(12.6),s+B(20))})`;fadeUp('dcap',t,s+B(14.2),.5,20);}
 }
 // ===== C: real pot, steam, ingredients, reveal
 {const s=SC;const u=t-s;st('pC',{transform:`scale(${1.04+u*.008})`,transformOrigin:'50% 75%'});
  STM.forEach(([e,x,r,ph,v])=>{const c=((u*v*.18+ph/4)%1);e.style.left=(x+Math.sin(u*.8+ph)*40-r/2)+'px';e.style.top=(1150-c*700-r/2)+'px';e.style.opacity=Math.sin(c*Math.PI)*.55;e.style.transform=`scale(${.6+c*1.2})`;});
  fadeUp('c_k',t,s+B(.2),.45,-20);['c_t0','c_t1','c_t2'].forEach((h,i)=>maskUp(h,t,s+B(.4+i*.7)));
  const off=ioQ(P(t,s+B(11.6),s+B(12.4)));
  for(let k=0;k<4;k++){const a=s+B(3+k*2);const p=oQ(P(t,a,a+.5));const e=$('g'+k);e.style.opacity=p*(1-off);e.style.transform=`translateX(${(1-p)*-120-off*200}px)`;pop(e.querySelector('.c'),t,a+.15,.4,.2);}
  $('dimC').style.opacity=.45*ioQ(P(t,s+B(12),s+B(13)));
  {const a=s+B(12.4);const p=ioQ(P(t,a,a+B(2)));st('rv',{opacity:p>0?1:0,clipPath:`circle(${p*120}% at 50% 120%)`,transform:`translateY(${(1-p)*80}px)`});$('rv').querySelector('img').style.transform=`scale(${1.08-.08*P(t,a,s+B(20))})`;}
  [0,1,2].forEach(k=>{const a=s+B(14.6+k*.9);const e=$('st'+k);const p=oQ(P(t,a,a+.45));e.style.opacity=p;e.style.transform=`translateX(${(1-p)*-80}px)`;pop(e.querySelector('.o'),t,a,.45,.3);e.style.opacity=p;});
 }
 // ===== D: real gift, glow, keys, offer, CTA
 {const s=SD;const u=t-s;const push=ioQ(P(t,s+B(1),s+B(8)));st('pD',{transformOrigin:'480px 1500px',transform:`scale(${1.02+push*.22})`});
  SN.forEach(([e,x,y,v,ph])=>{const yy=(y+t*v)%1800;e.style.left=(x+Math.sin(t*.6+ph)*14)+'px';e.style.top=yy+'px';});
  ['d_t0','d_t1','d_t2'].forEach((h,i)=>maskUp(h,t,s+B(.3+i*.8)));
  {const a=s+B(2.4);const g=t>a+.5?.5+.5*Math.sin((t-a)*2.2):0;document.querySelector('#d_t2 span').style.textShadow=`0 0 ${22*g}px rgba(246,201,69,${.6*g})`;}
  {const p=P(t,s+B(3),s+B(5));st('glow',{opacity:oC(p)*(.75+.25*Math.sin(u*3))});}
  $('dimD').style.opacity=.3*ioQ(P(t,s+B(7.6),s+B(8.6)));
  {const a=s+B(8);const p=oQ(P(t,a,a+.6));st('gc',{opacity:cl(p*2),transform:`translateY(${(1-p)*200}px)`});$('gnum').innerHTML=digits(5e6*oC(P(t,a+B(.6),a+B(3))));}
  {const a=s+B(10.5);const p=P(t,a,a+.5);const k=t>a+.6?1+.03*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT)):1;st('cta',{opacity:cl(p*2.5),transform:`scale(${(.7+.3*oB(p))*k})`});}
  fadeUp('jn',t,s+B(12),.5,24);
 }
};'''

import base64
MASK='data:image/png;base64,'+base64.b64encode((OUT/'assets'/'phone_mask.png').read_bytes()).decode()
CSS=CSS.replace('url(assets/phone_mask.png)',f'url({MASK})')
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Spot fêtes réaliste</title><style>:root{{--bg:#000;--ink:#fff}}{BASE_CSS}{CSS}</style></head>
<body><div id="st">{BODY}
<div class="abs" id="logo"><img src="assets/logo_fete.png"></div>
{FOOT}</div><script>{ENGINE_JS}
{JS}
seek(T0+1);</script></body></html>'''
(OUT / 'index.html').write_text(html); print('real ok')
