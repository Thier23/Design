#!/usr/bin/env python3
# Generates 3 flyer-faithful motion pages (billet, cadeau, recette) sharing one engine.
import re, pathlib, shutil, sys
H = pathlib.Path(__file__).parent
A = H.parent / 'pub_billet' / 'assets'
LEGAL = 'PROMOTEUR IMMOBILIER AGRÉÉ : ARRÊTÉ N°24-00123/MCLU/DGLCV/CAPPI/OLGA DU 05 DEC 2024'

def si(n, size=24, fill='#fff'):
    d = re.search(r' d="([^"]+)"', (A / f'{n}.svg').read_text()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{fill}" d="{d}"/></svg>'

PLANE = '<svg viewBox="0 0 24 24" width="100%" height="100%"><path fill="currentColor" transform="rotate(90 12 12)" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 00-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" width="100%" height="100%"><path class="ck" d="M4 12.5l5 5L20 6.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" pathLength="1"/></svg>'
TREE = '''<svg viewBox="0 0 220 330" width="100%" height="100%">
<rect x="96" y="268" width="28" height="44" fill="#8B5A2B"/>
<polygon id="tr3" points="110,150 210,280 10,280" fill="#2E9E48"/>
<polygon id="tr2" points="110,92 190,200 30,200" fill="#33AA4F"/>
<polygon id="tr1" points="110,40 170,130 50,130" fill="#38B556"/>
<g id="orn"><circle cx="112" cy="102" r="10" fill="#F2C230"/><circle cx="78" cy="176" r="10" fill="#E03A3E"/><circle cx="146" cy="168" r="10" fill="#FFFFFF"/>
<circle cx="120" cy="236" r="10" fill="#F2C230"/><circle cx="58" cy="252" r="10" fill="#FFFFFF"/><circle cx="168" cy="258" r="10" fill="#E03A3E"/></g>
<polygon id="star" points="110,0 120,28 150,28 126,45 135,74 110,57 85,74 94,45 70,28 100,28" fill="#F6C945"/></svg>'''

BASE_CSS = '''
@font-face{font-family:M;font-weight:500;src:url(assets/fonts/montserrat-latin-500-normal.woff2)}
@font-face{font-family:M;font-weight:600;src:url(assets/fonts/montserrat-latin-600-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(assets/fonts/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(assets/fonts/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:900;src:url(assets/fonts/montserrat-latin-900-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg)}
#st{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:M,sans-serif;color:var(--ink);background:var(--bg)}
.abs{position:absolute}
#logo{left:52px;top:84px;width:300px;height:206px;border-radius:18px;background:#fff;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.14);z-index:5}
#logo img{width:262px}
.ln{overflow:hidden;padding:0 0 8px}.ln>span{display:inline-block;will-change:transform}
.hl{left:56px;right:40px;font-weight:800;font-size:106px;line-height:1.08;letter-spacing:-.01em}
/* ticket */
.tk{left:50px;right:50px;background:#fff;border-radius:40px;overflow:visible}
.tk .th{height:104px;background:#C8102E;border-radius:40px 40px 0 0;color:#fff;display:flex;align-items:center;padding:0 46px;font-weight:800;font-size:38px;letter-spacing:.01em;white-space:nowrap;overflow:hidden}
.fd{position:absolute}.fd .l{font-weight:700;font-size:25px;color:#6B6F78;letter-spacing:.03em}.fd .v{font-weight:800;font-size:50px;color:#1C2333;margin-top:8px;white-space:nowrap}
.perf{position:absolute;left:36px;right:36px;height:0;border-top:5px dashed #1C2333;transform-origin:left}
.notch{position:absolute;width:62px;height:62px;border-radius:50%;background:var(--bg)}
.pr .l{font-weight:800;font-size:30px;color:#1C2333}
.num{font-weight:900;font-size:96px;color:#C8102E;line-height:1;display:flex}
.num span{display:inline-block;width:.64em;text-align:center}.num span.sp{width:.24em}
.cur{font-weight:900;font-size:40px;color:#C8102E;margin-left:16px;align-self:flex-end;padding-bottom:10px}
.apport{position:absolute;font-weight:700;font-size:28px;line-height:1.3;white-space:nowrap;color:#1C2333}
.plane{position:absolute;width:64px;height:64px;color:#1C2333}
.stamp{position:absolute;border:9px solid #C8102E;border-radius:22px;color:#C8102E;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:900;opacity:0;padding:14px 28px;background:rgba(255,255,255,.55)}
.stamp b{font-size:50px;letter-spacing:.06em;line-height:1}.stamp span{font-size:20px;letter-spacing:.1em;margin-top:6px}
/* villa interlude */
.vl{position:absolute;left:0;top:310px;width:1080px;height:1470px;opacity:0}
.vl .k{position:absolute;left:56px;top:40px;font-weight:800;font-size:30px;letter-spacing:.22em;color:var(--acc2)}
.vl .n{position:absolute;left:56px;top:92px;font-weight:900;font-size:112px;line-height:1;color:var(--ink)}
.vl .n em{font-style:normal;color:var(--acc)}
.vl .tg{position:absolute;left:56px;top:236px;display:flex;gap:14px}
.vl .tg span{padding:12px 26px;border-radius:100px;font-weight:800;font-size:28px;letter-spacing:.05em;color:#fff;background:#C8102E}
.vl .tg span.o{background:transparent;border:3px solid var(--ink);color:var(--ink)}
.vl .cd{position:absolute;left:50px;right:50px;top:350px;background:#fff;border-radius:34px;padding:14px;box-shadow:0 26px 60px rgba(0,0,0,.22);overflow:hidden}
.vl .cd .im{position:relative;border-radius:22px;overflow:hidden}.vl .cd img{display:block;width:100%}
.vl .cd .nc{position:absolute;right:20px;bottom:14px;font-weight:600;font-style:italic;font-size:22px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.9),0 0 10px rgba(0,0,0,.6)}
.vl .d{position:absolute;left:56px;right:56px;font-weight:700;font-size:40px;line-height:1.35;color:var(--ink)}
.dots{position:absolute;left:56px;top:1390px;display:flex;gap:12px}.dots i{width:16px;height:16px;border-radius:50%;background:var(--ink);opacity:.25}
#legal{left:0;right:0;top:1800px;height:52px;background:#A10F22;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:19.5px;white-space:nowrap;z-index:6;border-top:3px solid #fff}
#foot{left:0;right:0;top:1852px;height:68px;background:#fff;color:#8E0A20;display:flex;align-items:center;justify-content:space-between;padding:0 36px;font-weight:800;font-size:28px;z-index:6}
#foot .soc{display:flex;gap:10px}#foot .soc i{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;overflow:hidden}
'''
FOOT = f'''<div class="abs" id="legal">{LEGAL}</div>
<div class="abs" id="foot"><span>Tél.: +(225) 07 00 07 77 66 &nbsp;|&nbsp; info@tpnsikan.com</span><span class="soc"><i style="background:#1877F2">{si('facebook')}</i><i style="background:#FF0000">{si('youtube')}</i><i style="background:linear-gradient(45deg,#F9A825,#E91E63,#8E24AA)">{si('instagram')}</i><i style="background:#111">{si('tiktok')}</i></span></div>'''

VILLAS = [
 ('familiale.jpg', 'Familiale', ['DUPLEX', 'BINGERVILLE']),
 ('douceur.webp', 'Douceur', ['DUPLEX', 'BINGERVILLE']),
 ('bonheur.webp', 'Bonheur', ['VILLA BASSE', 'BINGERVILLE']),
]
def villas_html(kick):
    out = []
    for i, (img, name, tags) in enumerate(VILLAS):
        tg = ''.join(f'<span class="{"" if j == 0 else "o"}">{x}</span>' for j, x in enumerate(tags))
        dots = ''.join(f'<i style="{"opacity:1" if j == i else ""}"></i>' for j in range(3))
        from PIL import Image as _I
        w, h = _I.open(A / img).size; dt = 350 + 28 + round(952 * h / w) + 56
        out.append(f'''<div class="vl" id="vi{i}"><div class="k">{kick[i]}</div><div class="n">Villa <em>{name}</em></div><div class="tg">{tg}</div>
<div class="cd"><div class="im"><img src="assets/{img}"><div class="nc">Image non contractuelle</div></div></div>
<div class="d" id="vd{i}" style="top:{dt}px">4 ou 5 pièces · Livraison au gros œuvre</div><div class="dots" style="top:{dt+80}px">{dots}</div></div>''')
    return '\n'.join(out)

ENGINE_JS = r'''
const $=i=>document.getElementById(i);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),P=(t,a,b)=>cl((t-a)/(b-a));
const oC=x=>1-Math.pow(1-x,3),oQ=x=>1-Math.pow(1-x,5),ioC=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,ioQ=x=>x<.5?16*x**5:1-Math.pow(-2*x+2,5)/2;
const oB=(x,c1=1.3)=>{const c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
function st(id,o){const e=typeof id==='string'?$(id):id;if(!e)return;for(const k in o)e.style[k]=o[k];}
const T0=9.5,BEAT=60/135,bt=n=>T0+n*BEAT;
function fadeUp(id,t,a,d=.5,dy=40){const p=oQ(P(t,a,a+d));st(id,{opacity:p,transform:`translateY(${(1-p)*dy}px)`});}
function maskUp(id,t,a,d=.55){const p=ioQ(P(t,a,a+d));const e=$(id).firstElementChild;e.style.transform=`translateY(${(1-p)*110}%)`;}
function pop(id,t,a,d=.5,s0=.6){const p=P(t,a,a+d);st(id,{opacity:cl(p*3),transform:`scale(${s0+(1-s0)*oB(p)})`});}
function digits(v){const s=(Math.round(v/50000)*50000).toLocaleString('fr-FR').replace(/\s| | /g,' ');return s.split('').map(c=>c===' '?'<span class="sp"></span>':`<span>${c}</span>`).join('');}
const SCR='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
const _txt={};function scr(id,t,a,d=.5){const e=$(id);if(!(id in _txt))_txt[id]=e.textContent;const s=_txt[id];
 if(t<a){e.style.opacity=0;return;}e.style.opacity=1;const n=Math.floor(cl((t-a)/d)*s.length);
 let o=s.slice(0,n);for(let i=n;i<Math.min(s.length,n+4);i++){const c=s[i];o+=c===' '?' ':SCR[(Math.floor(t*30)*7+i*13)%SCR.length];}e.textContent=o;}
function typ(id,t,a,d){const e=$(id);if(!(id in _txt))_txt[id]=e.textContent;const s=_txt[id];e.textContent=s.slice(0,Math.round(cl((t-a)/d)*s.length));}
function draw(el,t,a,d=.35){const p=oC(P(t,a,a+d));el.style.strokeDasharray=1;el.style.strokeDashoffset=1-p;}
// villas interlude: start a, 8 beats each, horizontal push
function villas(t,a,per=8){for(let i=0;i<3;i++){const s=a+i*per*BEAT,e=s+per*BEAT;const inP=ioQ(P(t,s-.15,s+.45)),outP=ioQ(P(t,e-.25,e+.35));
  const on=t>=s-.15&&t<e+.35;const x=i==0?(1-inP)*0:(1-inP)*1080;st('vi'+i,{opacity:on?1:0,transform:`translateX(${x-outP*1080*(i<2?1:0)}px)`});
  const V=$('vi'+i);[['.k',.2],['.n',.45],['.tg',.8]].forEach(([q,k])=>fadeUp(V.querySelector(q),t,s+BEAT*k,.45,30));
  const c=V.querySelector('.cd');const p=oQ(P(t,s+BEAT*.6,s+BEAT*1.6));st(c,{opacity:p,transform:`translateY(${(1-p)*80}px)`});c.querySelector('img').style.transform=`scale(${1.06-.06*P(t,s,e)})`;
  fadeUp(V.querySelector('.d'),t,s+BEAT*2,.45,24);fadeUp(V.querySelector('.dots'),t,s+BEAT*2.4,.4,10);
  if(i==2){const f=ioQ(P(t,e-.25,e+.35));V.style.opacity=on?1-f:0;}}}
'''

def page(title, css_vars, css, body, js):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title}</title><style>:root{{{css_vars}}}{BASE_CSS}{css}</style></head>
<body><div id="st">
<div class="abs" id="logo"><img src="assets/logo_fete.png"></div>
{body}
{FOOT}
</div><script>{ENGINE_JS}
{js}
seek(T0+1);</script></body></html>'''

# ---------------- TICKET (shared by billet & cadeau) ----------------
def ticket(header, top):
    return f'''<div class="abs tk" id="tk" style="top:{top}px;height:860px">
<div class="th"><span id="tkh">{header}</span></div>
<div class="fd" id="f1" style="left:46px;top:146px"><div class="l">PASSAGER</div><div class="v" id="v1">VOUS et votre famille</div></div>
<div class="fd" id="f2" style="left:46px;top:276px"><div class="l">DESTINATION</div><div class="v" id="v2">BINGERVILLE</div></div>
<div class="fd" id="f3" style="left:560px;top:276px"><div class="l">PIÈCES</div><div class="v" id="v3">4 ou 5</div></div>
<div class="fd" id="f4" style="left:46px;top:406px"><div class="l">CLASSE</div><div class="v" id="v4">VILLA BASSE</div></div>
<div class="fd" id="f5" style="left:560px;top:406px"><div class="l">SURCLASSEMENT</div><div class="v" id="v5">DUPLEX</div></div>
<div class="fd" id="f6" style="left:46px;top:540px"><div class="v" style="font-size:38px;font-weight:700">Livraison au gros œuvre</div></div>
<div class="notch" style="left:-31px;top:600px"></div><div class="notch" style="right:-31px;top:600px"></div>
<div class="perf" id="perf" style="top:629px"></div><div class="plane" id="plane" style="top:600px;left:20px"></div>
<div class="fd pr" id="pr" style="left:46px;top:666px"><div class="l">À PARTIR DE</div><div style="display:flex;margin-top:8px"><div class="num" id="num"></div><div class="cur">F CFA</div></div></div>
<div class="apport" id="ap" style="left:700px;top:708px">Apport initial<br>pour concrétiser<br>votre projet</div>
<div class="stamp" id="stamp" style="left:640px;top:128px"><b id="stb">VALIDÉ</b><span id="sts">SPÉCIAL FÊTES</span></div>
</div>'''

TICKET_JS = r'''
function ticketSeq(t,a){ // a = ticket arrival
  {const p=oQ(P(t,a,a+.6));st('tk',{opacity:cl(p*2),transform:`translateY(${(1-p)*260}px) rotate(${(1-p)*-3}deg)`});}
  typ('tkh',t,a+.35,1.0);
  [['f1','v1',2],['f2','v2',4],['f3','v3',5],['f4','v4',7],['f5','v5',8]].forEach(([f,v,k])=>{fadeUp(f,t,a+BEAT*k,.35,16);scr(v,t,a+BEAT*k+.08,.42);});
  fadeUp('f6',t,a+BEAT*10,.4,16);
  {const s=a+BEAT*12,d=BEAT*3;const p=ioC(P(t,s,s+d));st('perf',{transform:`scaleX(${p})`});const W=$('tk').offsetWidth-72;
   st('plane',{left:(4+p*W)+'px',opacity:t>s-.05&&t<s+d+.25?1-P(t,s+d,s+d+.25):0,transform:`translateY(${-Math.sin(p*Math.PI)*14}px)`});
   const pl=$('plane');if(!pl.innerHTML)pl.innerHTML=PLANE;}
  fadeUp('pr',t,a+BEAT*15,.4,20);$('num').innerHTML=digits(5000000*oC(P(t,a+BEAT*15.5,a+BEAT*19)));
  fadeUp('ap',t,a+BEAT*19,.45,20);
  {const s=a+BEAT*21;const p=P(t,s,s+.16);st('stamp',{opacity:p>0?1:0,transform:`rotate(-10deg) scale(${2.3-1.3*oC(p)})`});
   const sh=t>s+.16&&t<s+.55?Math.sin((t-s)*70)*7*(1-P(t,s+.16,s+.55)):0;if(sh)$('tk').style.transform+=` translate(${sh}px,${sh*.4}px)`;}
}
'''

def build_billet():
    css_vars = '--bg:#F6B624;--ink:#1C2333;--acc:#C8102E;--acc2:#1C2333'
    body = f'''
<div class="abs hl" style="top:340px"><div class="ln" id="h1"><span>Embarquement</span></div><div class="ln" id="h2"><span>immédiat vers</span></div><div class="ln" id="h3"><span>votre chez-vous !</span></div></div>
<div id="flyer">{ticket('BILLET PROPRIÉTAIRE • PROJET ÉLIXIR', 730)}
<div class="abs" id="cta" style="left:56px;right:40px;top:1636px;font-weight:800;font-size:46px">Réservez votre place : <span id="ctn">07 00 07 77 66</span></div></div>
{villas_html(['PORTE 01 · SURCLASSEMENT', 'PORTE 02 · SURCLASSEMENT', 'PORTE 03 · CLASSE'])}'''
    js = TICKET_JS + r'''
const PLANE=`''' + PLANE + r'''`;
const VA=bt(36),VB=bt(60);
window.seek=function(t){
  pop('logo',t,T0+.05,.55,.7);
  ['h1','h2','h3'].forEach((h,k)=>maskUp(h,t,bt(1+k*1.5)));
  ticketSeq(t,bt(6));
  fadeUp('cta',t,bt(29),.45,24);
  // flyer leaves for villas, comes back
  {const o=ioQ(P(t,VA-.3,VA+.3)),r=ioQ(P(t,VB-.1,VB+.5));const y=(o-r)*-1500;const hl=document.querySelector('.hl');
   [hl,$('flyer')].forEach(e=>{e.style.translate=`0 ${y}px`;e.style.opacity=t>VA+.3&&t<VB-.1?0:1;});}
  villas(t,VA);
  {const k=t>VB+1?1+.035*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT)):1;$('ctn').style.display='inline-block';$('ctn').style.transform=`scale(${k})`;$('ctn').style.color=t>VB+1?'#C8102E':'inherit';}
};'''
    return page('Embarquement immédiat', css_vars, '', body, js)

def build_cadeau():
    css_vars = '--bg:#0E4535;--ink:#FFFFFF;--acc:#F6C945;--acc2:#F6C945'
    css = '''#tree{left:790px;top:330px;width:240px;height:360px;z-index:2}.hl{color:#fff;right:290px;font-size:98px}.y{color:#F6C945}
#snow{left:0;top:0;width:1080px;height:1800px;pointer-events:none}#snow i{position:absolute;border-radius:50%;background:#fff}
.vl .tg span.o{border-color:#fff;color:#fff}'''
    body = f'''<div class="abs" id="snow"></div>
<div class="abs hl" style="top:340px"><div class="ln" id="h1"><span>Cette année,</span></div><div class="ln" id="h2"><span>offrez-vous</span></div><div class="ln" id="h3"><span class="y">les clés !</span></div></div>
<div class="abs" id="tree">{TREE}</div>
<div id="flyer">{ticket('BILLET CADEAU • DÉPART 2027', 730)}
<div class="abs" id="cta" style="left:56px;right:40px;top:1636px;font-weight:800;font-size:46px;color:#fff">Joyeux Noël &amp; bonne année 2027 !</div></div>
{villas_html(['VOTRE CADEAU · DUPLEX', 'VOTRE CADEAU · DUPLEX', 'VOTRE CADEAU · VILLA BASSE'])}'''
    js = TICKET_JS + r'''
const PLANE=`''' + PLANE + r'''`;
const VA=bt(36),VB=bt(60);
// static-seeded snow, gentle fall
const SN=[];{let s=7;const R=()=>(s=(s*9301+49297)%233280)/233280;for(let i=0;i<70;i++){const e=document.createElement('i');const r=2+R()*5;e.style.width=e.style.height=r+'px';e.style.opacity=.25+R()*.45;$('snow').appendChild(e);SN.push([e,R()*1080,R()*1800,14+R()*26,R()*6]);}}
window.seek=function(t){
  SN.forEach(([e,x,y,v,ph])=>{const yy=(y+t*v)%1800;e.style.left=(x+Math.sin(t*.6+ph)*14)+'px';e.style.top=yy+'px';});
  pop('logo',t,T0+.05,.55,.7);
  ['h1','h2'].forEach((h,k)=>maskUp(h,t,bt(1+k*1.5)));
  {const a=bt(4);maskUp('h3',t,a);const g=t>a+.5?.5+.5*Math.sin((t-a)*2.2):0;document.querySelector('#h3 span').style.textShadow=`0 0 ${18*g}px rgba(246,201,69,${.55*g})`;}
  // tree builds bottom-up, star pops, ornaments twinkle
  ['tr3','tr2','tr1'].forEach((id,k)=>{const p=oB(P(t,bt(1.5+k*.5),bt(1.5+k*.5)+.4),1.6);const e=$(id);e.style.transformOrigin='110px 280px';e.style.transformBox='view-box';e.style.transform=`scale(${cl(p,0,2)})`;e.style.opacity=p>0?1:0;});
  {const p=P(t,bt(3.5),bt(3.5)+.5);const e=$('star');e.style.transformBox='fill-box';e.style.transformOrigin='center';e.style.transform=`scale(${oB(p,2)}) rotate(${(1-oC(p))*-140}deg)`;e.style.opacity=p>0?1:0;
   e.style.filter=t>bt(4)?`drop-shadow(0 0 ${6+6*Math.abs(Math.sin(t*2))}px rgba(246,201,69,.9))`:'none';}
  [...$('orn').children].forEach((c,k)=>{const a=bt(3.8)+k*.08;const p=oB(P(t,a,a+.3),2);c.style.transformBox='fill-box';c.style.transformOrigin='center';
   const tw=t>bt(6)?.85+.15*Math.sin((t-T0)*Math.PI/BEAT*2+k*1.7):1;c.style.transform=`scale(${cl(p,0,2)*tw})`;});
  {const sw=Math.sin(t*1.3)*1.2;$('tree').style.transform=`rotate(${sw}deg)`;$('tree').style.transformOrigin='50% 100%';}
  ticketSeq(t,bt(6));
  fadeUp('cta',t,bt(29),.45,24);
  {const o=ioQ(P(t,VA-.3,VA+.3)),r=ioQ(P(t,VB-.1,VB+.5));const y=(o-r)*-1500;
   [document.querySelector('.hl'),$('flyer'),$('tree')].forEach(e=>{e.style.translate=`0 ${y}px`;e.style.opacity=t>VA+.3&&t<VB-.1?0:1;});}
  villas(t,VA);
};'''
    h = page('Offrez-vous les clés', css_vars, css, body, js)
    return h.replace('id="stb">VALIDÉ', 'id="stb">CADEAU').replace('id="sts">SPÉCIAL FÊTES', 'id="sts">NOËL 2026')

def build_recette():
    css_vars = '--bg:#F4F6F3;--ink:#1F3D2E;--acc:#C8102E;--acc2:#C8102E'
    css = '''.hl{color:#1F3D2E;font-size:92px}.r{color:#C8102E}
#kick{right:56px;top:150px;font-weight:800;font-size:42px;color:#C8102E}
.sec{position:absolute;left:56px;font-weight:900;font-size:44px;color:#1F3D2E;letter-spacing:.01em}
.ing{position:absolute;left:56px;right:40px;display:flex;align-items:center;gap:18px;font-weight:500;font-size:37px;color:#1F3D2E}
.ing .c{width:44px;height:44px;flex:none;color:#1F3D2E}
.ing b{font-weight:800}
.stp{position:absolute;left:56px;right:30px;display:flex;align-items:center;gap:24px;font-weight:700;font-size:33px;color:#1F3D2E}
.stp .o{width:78px;height:78px;border-radius:50%;background:#1F3D2E;color:#fff;display:grid;place-items:center;font-weight:900;font-size:40px;flex:none}
#end{left:0;right:0;top:1660px;text-align:center;font-weight:900;font-size:50px;color:#C8102E}
#steam{left:0;top:0}'''
    ings = [('<b id="ip">5 000 000 F CFA</b>&nbsp;d’apport initial (à partir de)'), ('1 villa basse ou 1 duplex, au choix'),
            ('4 ou 5 pièces, selon l’appétit de la famille'), ('1 grosse envie d’être chez soi')]
    ing_html = ''.join(f'<div class="ing" id="i{k}" style="top:{820+k*80}px"><span class="c">{CHECK}</span><span>{x}</span></div>' for k, x in enumerate(ings))
    stps = ['Appelez le <span id="tel" style="display:inline-block;margin-left:10px">07 00 07 77 66</span>.', 'Choisissez votre villa.', 'Nous vous accompagnons jusqu’au gros œuvre.']
    stp_html = ''.join(f'<div class="stp" id="s{k}" style="top:{1250+k*120}px"><span class="o">{k+1}</span><span>{x}</span></div>' for k, x in enumerate(stps))
    body = f'''<div class="abs" id="kick">La recette des fêtes</div>
<div class="abs hl" style="top:340px"><div class="ln" id="h1"><span>Comment préparer</span></div><div class="ln" id="h2"><span>votre propre villa</span></div><div class="ln" id="h3"><span class="r">à Bingerville ?</span></div></div>
<div id="flyer"><div class="sec" id="sI" style="top:730px">LES INGRÉDIENTS</div>{ing_html}
<div class="sec" id="sP" style="top:1160px">LA PRÉPARATION</div>{stp_html}
<div class="abs" id="end">À savourer en famille. Joyeuses fêtes !</div></div>
{villas_html(['ÉTAPE 2 · CHOISISSEZ', 'ÉTAPE 2 · CHOISISSEZ', 'ÉTAPE 2 · CHOISISSEZ'])}'''
    js = r'''
const VA=bt(32),VB=bt(56);
window.seek=function(t){
  pop('logo',t,T0+.05,.55,.7);fadeUp('kick',t,bt(.5),.45,-24);
  ['h1','h2','h3'].forEach((h,k)=>maskUp(h,t,bt(1.5+k*1.5)));
  fadeUp('sI',t,bt(7),.4,20);
  for(let k=0;k<4;k++){const a=bt(8+k*2);fadeUp('i'+k,t,a,.4,0);const e=$('i'+k);e.style.transform=`translateX(${(1-oQ(P(t,a,a+.45)))*-60}px)`;draw(e.querySelector('.ck'),t,a+.1,.35);
    const c=e.querySelector('.c');c.style.transform=`scale(${t>a+.1?oB(P(t,a+.1,a+.45),2):0})`;}
  {const a=bt(8);const p=oC(P(t,a,a+1.4));$('ip').textContent=(Math.round(5e6*p/50000)*50000).toLocaleString('fr-FR').replace(/\s| /g,' ')+' F CFA';}
  fadeUp('sP',t,bt(16),.4,20);
  for(let k=0;k<3;k++){const a=bt(17+k*3);const e=$('s'+k);fadeUp(e,t,a,.45,0);e.style.transform=`translateX(${(1-oQ(P(t,a,a+.5)))*-60}px)`;pop(e.querySelector('.o'),t,a,.45,.3);}
  {const a=bt(17.5);const p=P(t,a,a+.5);const g=$('tel');g.style.color=t>a?'#C8102E':'inherit';g.style.transform=`scale(${1+.12*Math.sin(p*Math.PI)})`;}
  fadeUp('end',t,bt(27),.5,30);
  {const o=ioQ(P(t,VA-.3,VA+.3)),r=ioQ(P(t,VB-.1,VB+.5));const y=(o-r)*-1500;
   [document.querySelector('.hl'),$('flyer'),$('kick')].forEach(e=>{e.style.translate=`0 ${y}px`;e.style.opacity=t>VA+.3&&t<VB-.1?0:1;});}
  villas(t,VA);
  // final: highlight step 1 phone with pulse
  if(t>VB+1){const k=1+.05*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT));$('tel').style.transform=`scale(${k})`;}
};'''
    return page('La recette des fêtes', css_vars, css, body, js)

for name, fn in [('billet', build_billet), ('cadeau', build_cadeau), ('recette', build_recette)]:
    d = H / name; d.mkdir(exist_ok=True)
    if not (d / 'assets').exists(): shutil.copytree(A, d / 'assets')
    (d / 'index.html').write_text(fn())
    print(name, 'ok')
