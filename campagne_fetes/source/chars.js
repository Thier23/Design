// Flat 2D animated characters (SVG), driven by seek(t)
function personSVG(id,o){
 const sk=o.skin||'#7B4A2A', jk=o.jacket||'#1F2A44', pt=o.pants||'#1A2234', sh=o.shirt||'#FFFFFF', hr=o.hair||'#1B1B1B';
 const dress=o.dress, kid=o.kid;
 const legs=dress?`<rect x="160" y="560" width="34" height="190" rx="16" fill="${sk}"/><rect x="206" y="560" width="34" height="190" rx="16" fill="${sk}"/>`:
  `<g id="${id}-lL"><rect x="152" y="470" width="44" height="270" rx="20" fill="${pt}"/></g><g id="${id}-lR"><rect x="204" y="470" width="44" height="270" rx="20" fill="${pt}"/></g>`;
 const shoes=`<ellipse cx="172" cy="752" rx="34" ry="16" fill="#111"/><ellipse cx="228" cy="752" rx="34" ry="16" fill="#111"/>`;
 const torso=dress?`<path d="M135 255 Q200 230 265 255 L300 600 Q200 625 100 600 Z" fill="${dress}"/>`:
  `<rect x="128" y="250" width="144" height="250" rx="40" fill="${jk}"/><path d="M178 252 L200 330 L222 252 Z" fill="${sh}"/>${o.tie?`<path d="M196 262 L204 262 L210 330 L200 346 L190 330 Z" fill="${o.tie}"/>`:''}${o.lapel?`<path d="M178 252 L200 330 L160 300 Z M222 252 L200 330 L240 300 Z" fill="${o.lapel}"/>`:''}`;
 const arm=(side,x)=>`<g id="${id}-a${side}" transform="rotate(0 ${x} 275)"><rect x="${x-19}" y="262" width="38" height="190" rx="19" fill="${dress?sk:jk}"/>${dress?'':`<rect x="${x-19}" y="420" width="38" height="18" fill="${sh}"/>`}<circle cx="${x}" cy="452" r="24" fill="${sk}"/>${o.phone&&side==='R'?`<rect id="${id}-ph" x="${x-14}" y="420" width="28" height="52" rx="6" fill="#222" opacity="0"/>`:''}</g>`;
 const hair=o.bun?`<circle cx="200" cy="86" r="34" fill="${hr}"/><path d="M128 170 Q128 92 200 92 Q272 92 272 170 Q262 128 200 124 Q138 128 128 170Z" fill="${hr}"/>`:
  `<path d="M130 160 Q128 96 200 94 Q272 96 270 160 Q256 120 200 118 Q144 120 130 160Z" fill="${hr}"/>`;
 const beard=o.beard?`<path d="M140 185 Q150 262 200 266 Q250 262 260 185 Q250 236 200 240 Q150 236 140 185Z" fill="${hr}" opacity=".92"/>`:'';
 return `<svg id="${id}" viewBox="0 0 400 800" style="overflow:visible"><g id="${id}-body">
  ${legs}${shoes}${arm('L',138)}
  <g id="${id}-torso">${torso}</g>
  <rect x="184" y="215" width="32" height="44" rx="10" fill="${sk}"/>
  <g id="${id}-head"><ellipse cx="132" cy="175" rx="12" ry="18" fill="${sk}"/><ellipse cx="268" cy="175" rx="12" ry="18" fill="${sk}"/>
   <ellipse cx="200" cy="170" rx="70" ry="78" fill="${sk}"/>${hair}${beard}
   <g id="${id}-eyes"><ellipse cx="174" cy="168" rx="8" ry="10" fill="#1a1a1a"/><ellipse cx="226" cy="168" rx="8" ry="10" fill="#1a1a1a"/><circle cx="177" cy="164" r="2.6" fill="#fff"/><circle cx="229" cy="164" r="2.6" fill="#fff"/></g>
   <path d="M160 146 Q174 138 188 146 M212 146 Q226 138 240 146" stroke="${hr}" stroke-width="6" fill="none" stroke-linecap="round"/>
   <path d="M196 182 Q200 198 206 190" stroke="#4a2a18" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>
   <g id="${id}-mouth"><path d="M178 212 Q200 222 222 212 Q200 238 178 212Z" fill="#5A1E1E"/><path d="M184 214 Q200 220 216 214 L214 218 Q200 222 186 218Z" fill="#fff"/></g>
  </g>${arm('R',262)}</g></svg>`;
}
function rot(el,deg,cx,cy){el&&el.setAttribute('transform',`rotate(${deg} ${cx} ${cy})`);}
function animPerson(id,t,o){
 const g=k=>document.getElementById(id+'-'+k); if(!g('body'))return;
 const talk=o.talk||0, blinkT=(t*0.9+ (o.ph||0))%3.2;
 g('eyes').setAttribute('transform',`translate(0 ${blinkT<.12?168*.9:0}) scale(1 ${blinkT<.12?.1:1})`);
 const m=talk?(.35+.65*Math.abs(Math.sin(t*11+Math.sin(t*5)*1.5))):0.15;
 g('mouth').setAttribute('transform',`translate(200 212) scale(1 ${m}) translate(-200 -212)`);
 const nod=talk?Math.sin(t*3.1)*3:Math.sin(t*1.4)*1.5;
 g('head').setAttribute('transform',`rotate(${nod} 200 240)`);
 // arms
 rot(g('aL'),o.armL!=null?o.armL:6+Math.sin(t*1.3)*2,138,275);
 rot(g('aR'),o.armR!=null?o.armR:-6-Math.sin(t*1.3)*2,262,275);
 if(g('ph'))g('ph').setAttribute('opacity',o.phone?1:0);
 // walking legs
 if(o.walk){const w=Math.sin(t*o.walk)*18;rot(g('lL'),w,174,480);rot(g('lR'),-w,226,480);}
 else{rot(g('lL'),0,174,480);rot(g('lR'),0,226,480);}
 const bob=o.walk?Math.abs(Math.sin(t*o.walk))*-10:0, jump=o.jump||0;
 g('body').setAttribute('transform',`translate(0 ${bob-jump})`);
}
