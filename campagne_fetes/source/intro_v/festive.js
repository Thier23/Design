// Festive layer: snow, fairy lights, ornaments, fireworks, Santa hat (deterministic, driven by t)
const FX=(function(){
 let sd=97;const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
 const NS='http://www.w3.org/2000/svg';
 function el(tag,attrs,parent){const e=document.createElementNS(NS,tag);for(const k in attrs)e.setAttribute(k,attrs[k]);parent&&parent.appendChild(e);return e;}
 function layer(host,z,back){const d=document.createElement('div');d.style.cssText=`position:absolute;inset:0;pointer-events:none;overflow:hidden;z-index:${back?0:(z||40)}`;back?host.insertBefore(d,host.firstChild.nextSibling):host.appendChild(d);return d;}
 function snow(host,n,W,H,opts={}){const L=layer(host,opts.z,opts.back);const P=[];for(let i=0;i<n;i++){const e=document.createElement('i');const s=4+r()*9;
   const gold=opts.gold&&r()<.45;e.style.cssText=`position:absolute;width:${s}px;height:${s}px;border-radius:50%;background:${gold?'#FFD36B':'#fff'};box-shadow:0 0 ${gold?10:6}px ${gold?'rgba(255,200,80,.9)':'rgba(255,255,255,.7)'};opacity:.9`;
   L.appendChild(e);P.push({e,x:r()*W,y:r()*H,v:60+r()*110,a:20+r()*40,ph:r()*6.3});}
   return t=>{P.forEach(p=>{const y=((p.y+p.v*t)%(H+40))-20;p.e.style.transform=`translate(${p.x+Math.sin(t*1.2+p.ph)*p.a}px,${y}px)`;});};}
 function lights(host,y,W,n,amp,opts={}){const L=layer(host,opts.z);const svg=el('svg',{width:W,height:y+amp+60,style:'position:absolute;left:0;top:0;overflow:visible'},L);
   const sag=amp;let d=`M -20 ${y}`;const seg=W/3;for(let k=0;k<3;k++){const x0=-20+k*(seg+14);d+=` Q ${x0+seg/2} ${y+sag} ${x0+seg+14} ${y}`;}
   el('path',{d,stroke:'#2A4A2A',"stroke-width":4,fill:'none'},svg);
   const path=svg.querySelector('path');const len=path.getTotalLength();const B=[];const cols=['#FF3B3B','#FFD23F','#3BD16F','#4FA3FF','#FF8A1E','#FF5FD2'];
   for(let i=0;i<n;i++){const pt=path.getPointAtLength((i+.5)/n*len);const g=el('g',{transform:`translate(${pt.x} ${pt.y+8})`},svg);
     const c=cols[i%cols.length];const glow=el('circle',{r:20,fill:c,opacity:.35},g);el('rect',{x:-5,y:-14,width:10,height:8,rx:2,fill:'#555'},g);const b=el('ellipse',{rx:9,ry:13,fill:c},g);B.push({glow,b,ph:r()*6.3,sp:2+r()*3});}
   return t=>{B.forEach(q=>{const v=.45+.55*Math.max(0,Math.sin(t*q.sp+q.ph));q.b.setAttribute('opacity',.55+.45*v);q.glow.setAttribute('opacity',.1+.5*v);q.glow.setAttribute('r',14+12*v);});};}
 function ornaments(host,list,opts={}){const L=layer(host,opts.z);const O=[];list.forEach(([x,len,col,size])=>{const svg=el('svg',{width:size*2+20,height:len+size*2+20,style:`position:absolute;left:${x-size-10}px;top:-10px;overflow:visible;transform-origin:${size+10}px 0px`},L);
   el('line',{x1:size+10,y1:0,x2:size+10,y2:len,stroke:'#C9A227','stroke-width':3},svg);el('rect',{x:size+2,y:len-6,width:16,height:12,rx:3,fill:'#D9B43A'},svg);
   el('circle',{cx:size+10,cy:len+size,r:size,fill:col},svg);el('circle',{cx:size+10-size*.35,cy:len+size-size*.35,r:size*.28,fill:'#fff',opacity:.55},svg);
   el('path',{d:`M ${10} ${len+size} Q ${size+10} ${len+size+size*.5} ${size*2+10} ${len+size}`,stroke:'rgba(255,255,255,.5)','stroke-width':3,fill:'none'},svg);
   O.push({svg,ph:r()*6.3,amp:4+r()*5});});
   return (t,drop=1)=>{O.forEach(o=>{o.svg.style.transform=`translateY(${-(1-drop)*400}px) rotate(${Math.sin(t*1.6+o.ph)*o.amp}deg)`;});};}
 function bursts(host,specs,opts={}){ // specs: [t0,x,y,n,scale]
   const L=layer(host,opts.z);const cols=['#FFD36B','#FF4D4D','#4DFF88','#FFFFFF','#FF9F1C','#66B3FF'];const BS=specs.map(([t0,x,y,n,sc])=>{
     const parts=[];for(let i=0;i<n;i++){const e=document.createElement('i');const c=cols[(i+Math.floor(r()*6))%6];e.style.cssText=`position:absolute;left:${x}px;top:${y}px;width:12px;height:12px;border-radius:50%;background:${c};box-shadow:0 0 16px 5px ${c};opacity:0`;L.appendChild(e);
       const ang=i/n*6.283+r()*.2,sp=(260+r()*220)*(sc||1);parts.push({e,vx:Math.cos(ang)*sp,vy:Math.sin(ang)*sp});}
     const core=document.createElement('i');core.style.cssText=`position:absolute;left:${x-60}px;top:${y-60}px;width:120px;height:120px;border-radius:50%;background:radial-gradient(circle,rgba(255,240,200,.95),rgba(255,200,80,0) 70%);opacity:0`;L.appendChild(core);
     return {t0,parts,core};});
   return t=>{BS.forEach(b=>{const dt=t-b.t0;b.core.style.opacity=dt>0&&dt<.35?1-dt/.35:0;b.core.style.transform=`scale(${1+dt*3})`;
     b.parts.forEach(p=>{if(dt<0||dt>1.6){p.e.style.opacity=0;return;}const k=1-Math.exp(-dt*3.2);const x=p.vx*k/3.2*1.0,y=p.vy*k/3.2+120*dt*dt;
       p.e.style.opacity=dt<1.1?1:(1.6-dt)/.5;p.e.style.transform=`translate(${x}px,${y}px) scale(${1-dt*.4})`;});});};}
 function hatSVG(w){return `<svg width="${w}" height="${w*0.9}" viewBox="0 0 100 90" style="overflow:visible"><path d="M12 70 C 22 30, 48 6, 78 14 C 90 18, 95 34, 88 46 C 78 34, 66 32, 60 40 C 70 52, 76 60, 80 70 Z" fill="#D81E2B"/><path d="M12 70 C 22 30, 48 6, 78 14 C 70 20, 50 34, 40 70 Z" fill="#B3121F" opacity=".5"/><rect x="4" y="64" width="84" height="20" rx="10" fill="#FFFFFF"/><circle cx="90" cy="48" r="11" fill="#FFFFFF"/></svg>`;}
 return {snow,lights,ornaments,bursts,hatSVG};
})();
