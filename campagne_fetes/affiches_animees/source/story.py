#!/usr/bin/env python3
# Illustrated campaign spot: the 4 ideas told with animated flat illustrations.
import pathlib, shutil, re
H = pathlib.Path(__file__).parent
A = H.parent / 'pub_billet' / 'assets'
src = (H / 'gen.py').read_text()
ns = {'__file__': str(H / 'gen.py')}
exec(src.split("for name, fn in")[0], ns)   # reuse BASE_CSS, FOOT, ENGINE_JS, TREE, PLANE without building
BASE_CSS, FOOT, ENGINE_JS, TREE = ns['BASE_CSS'], ns['FOOT'], ns['ENGINE_JS'], ns['TREE']
PH = 'M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z'
def phone(sz, fill, rot=0): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" style="transform:rotate({rot}deg)"><path fill="{fill}" d="{PH}"/></svg>'
def house(sz, sw=1.9, col='#fff'): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"><path d="M3 11.2L12 3.5l9 7.7"/><path d="M5.5 9.3V20h13V9.3"/><path d="M10 20v-5.5h4V20"/></svg>'
SK, SKD, SKL = '#8A5A3B', '#6E4329', '#A8714E'

PLANE_SIDE = '''<svg viewBox="0 0 560 200" width="100%" height="100%">
<path d="M40 112 C40 92 70 84 110 84 L430 84 C480 84 525 96 545 112 C525 128 480 136 430 136 L110 136 C70 136 40 130 40 112Z" fill="#FFFFFF"/>
<path d="M545 112 C525 128 480 136 430 136 L110 136 C80 136 55 132 45 122 L540 118Z" fill="#DCE3EC"/>
<path d="M70 86 L30 20 L88 20 L150 86Z" fill="#C8102E"/><path d="M60 40 L84 40" stroke="#fff" stroke-width="6"/>
<path d="M90 112 L40 150 L80 150 L150 116Z" fill="#C8102E" opacity=".9"/>
<path d="M240 118 L330 190 L380 190 L330 118Z" fill="#1C2333"/>
<rect x="280" y="140" width="80" height="26" rx="13" fill="#9AA6B6"/>
<g fill="#5B8FC9">''' + ''.join(f'<rect x="{150+i*26}" y="98" width="14" height="16" rx="5"/>' for i in range(11)) + '''</g>
<path d="M478 92 C500 94 518 100 530 108 L490 108 C484 104 480 98 478 92Z" fill="#1C2333"/>
<rect x="110" y="122" width="320" height="5" fill="#C8102E"/>
</svg>'''

def cloud(w, op):
    return f'<svg viewBox="0 0 300 120" width="{w}" style="opacity:{op}"><g fill="#fff"><circle cx="80" cy="76" r="40"/><circle cx="140" cy="56" r="54"/><circle cx="205" cy="74" r="42"/><rect x="40" y="76" width="210" height="44" rx="22"/></g></svg>'

PIN = '<svg viewBox="0 0 60 80" width="100%" height="100%"><path d="M30 2C15 2 3 14 3 29c0 21 27 49 27 49s27-28 27-49C57 14 45 2 30 2z" fill="#C8102E"/><circle cx="30" cy="29" r="11" fill="#fff"/></svg>'

POT = '''<svg viewBox="0 0 700 460" width="100%" height="100%">
<ellipse cx="350" cy="440" rx="300" ry="18" fill="#000" opacity=".12"/>
<rect x="40" y="92" width="80" height="36" rx="18" fill="#C8102E"/><rect x="580" y="92" width="80" height="36" rx="18" fill="#C8102E"/>
<path d="M90 80 L610 80 L580 400 C575 425 555 436 530 436 L170 436 C145 436 125 425 120 400Z" fill="#1F3D2E"/>
<path d="M120 400 C125 425 145 436 170 436 L530 436 C555 436 575 425 580 400 L586 330 L114 330Z" fill="#173126"/>
<rect x="132" y="200" width="436" height="16" rx="8" fill="#F6C945" opacity=".9"/>
<ellipse cx="350" cy="80" rx="270" ry="34" fill="#2B5240"/><ellipse cx="350" cy="84" rx="240" ry="24" fill="#E9D9B8"/>
<ellipse id="soup" cx="350" cy="86" rx="232" ry="20" fill="#D9B77C"/>
</svg>'''
FLAME = '''<svg viewBox="0 0 400 110" width="100%" height="100%"><rect x="20" y="70" width="360" height="30" rx="12" fill="#3A3F48"/>
''' + ''.join(f'<g class="fl" style="transform-origin:{60+i*56}px 72px"><path d="M{60+i*56} 72 C{40+i*56} 50 {58+i*56} 30 {60+i*56} 6 C{66+i*56} 30 {82+i*56} 48 {60+i*56} 72Z" fill="#2F80ED"/><path d="M{60+i*56} 72 C{50+i*56} 58 {58+i*56} 46 {60+i*56} 32 C{64+i*56} 46 {72+i*56} 58 {60+i*56} 72Z" fill="#F2C94C"/></g>' for i in range(6)) + '</svg>'
BILLS = '''<svg viewBox="0 0 300 170" width="100%" height="100%">''' + ''.join(f'<g transform="translate({k*10} {-k*14}) rotate({-4+k*4} 150 85)"><rect x="20" y="40" width="260" height="120" rx="12" fill="{c}"/><rect x="34" y="54" width="232" height="92" rx="8" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="3"/><circle cx="150" cy="100" r="26" fill="#fff" fill-opacity=".35"/></g>' for k, c in enumerate(['#2E7D4F', '#36925C', '#3FA86A'])) + '''<rect x="120" y="0" width="60" height="150" fill="#C8102E" transform="translate(20 0)"/><text x="170" y="92" font-family="M" font-weight="900" font-size="22" fill="#fff" text-anchor="middle" transform="rotate(-90 170 85)">5 000 000</text></svg>'''
HOUSES = '''<svg viewBox="0 0 320 180" width="100%" height="100%">
<g><path d="M10 100 L80 52 L150 100Z" fill="#C8102E"/><rect x="24" y="98" width="112" height="72" fill="#fff" stroke="#1F3D2E" stroke-width="5"/><rect x="66" y="126" width="28" height="44" fill="#1F3D2E"/></g>
<g><path d="M176 62 L242 16 L308 62Z" fill="#1F3D2E"/><rect x="188" y="60" width="108" height="110" fill="#F6C945" stroke="#1F3D2E" stroke-width="5"/><rect x="206" y="78" width="28" height="26" fill="#1F3D2E"/><rect x="250" y="78" width="28" height="26" fill="#1F3D2E"/><rect x="228" y="128" width="28" height="42" fill="#1F3D2E"/></g></svg>'''
ROOMS = '''<svg viewBox="0 0 300 160" width="100%" height="100%"><rect x="10" y="10" width="130" height="140" rx="26" fill="#1F3D2E"/><rect x="160" y="10" width="130" height="140" rx="26" fill="#C8102E"/>
<text x="75" y="118" font-family="M" font-weight="900" font-size="110" fill="#fff" text-anchor="middle">4</text><text x="225" y="118" font-family="M" font-weight="900" font-size="110" fill="#fff" text-anchor="middle">5</text></svg>'''
HEART = '<svg viewBox="0 0 24 22" width="100%" height="100%"><path d="M12 21s-9-5.6-9-12A5 5 0 0112 6a5 5 0 019 3c0 6.4-9 12-9 12z" fill="#C8102E"/><path d="M7 6.5a3 3 0 00-2.4 3" stroke="#fff" stroke-opacity=".6" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg>'
SPOON = '<svg viewBox="0 0 80 420" width="100%" height="100%"><rect x="34" y="0" width="14" height="300" rx="7" fill="#B07A47"/><ellipse cx="41" cy="350" rx="34" ry="62" fill="#C08A55"/></svg>'
STEAM = ''.join(f'<path class="stm" d="M{x} 0 C{x-40} -60 {x+40} -120 {x} -180 C{x-40} -240 {x+40} -300 {x} -360" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" pathLength="1"/>' for x in (260, 350, 440))
GIFT = '''<svg viewBox="0 0 460 400" width="100%" height="100%">
<ellipse cx="230" cy="392" rx="210" ry="12" fill="#000" opacity=".25"/>
<g id="gbody"><rect x="40" y="110" width="380" height="280" rx="14" fill="#C8102E"/><rect x="40" y="110" width="380" height="40" fill="#A50D26"/><rect x="200" y="110" width="60" height="280" fill="#F6C945"/></g>
<g id="glid"><rect x="20" y="60" width="420" height="70" rx="14" fill="#E0213F"/><rect x="200" y="60" width="60" height="70" fill="#F6C945"/>
<path d="M230 62 C180 0 120 10 140 46 C150 66 200 64 230 62Z" fill="#F6C945"/><path d="M230 62 C280 0 340 10 320 46 C310 66 260 64 230 62Z" fill="#F2B824"/><circle cx="230" cy="60" r="18" fill="#E5A91A"/></g></svg>'''
KEYS = '''<svg viewBox="0 0 360 420" width="100%" height="100%">
<circle cx="180" cy="50" r="38" fill="none" stroke="#D9DEE6" stroke-width="12"/>
<g transform="rotate(-18 180 88)"><circle cx="150" cy="140" r="52" fill="#F2C230"/><circle cx="150" cy="140" r="20" fill="#0E4535"/><rect x="138" y="186" width="24" height="190" fill="#F2C230"/><rect x="160" y="300" width="34" height="18" fill="#F2C230"/><rect x="160" y="336" width="26" height="18" fill="#F2C230"/></g>
<g transform="rotate(16 180 88)"><circle cx="215" cy="140" r="46" fill="#E5B21E"/><circle cx="215" cy="140" r="17" fill="#0E4535"/><rect x="204" y="182" width="22" height="160" fill="#E5B21E"/><rect x="224" y="290" width="30" height="16" fill="#E5B21E"/></g>
</svg>'''

CSS = '''
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;will-change:transform}
.shade{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none;z-index:50}
.kick{position:absolute;right:56px;top:150px;text-align:right;font-weight:800;font-size:40px;line-height:1.25}
.ttl{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.06}
.nc{position:absolute;right:16px;bottom:10px;font-weight:600;font-style:italic;font-size:20px;color:#fff;text-shadow:0 1px 3px rgba(0,0,0,.9),0 0 10px rgba(0,0,0,.6)}
/* A */
#scA{background:radial-gradient(circle at 50% 55%,#26304A 0,#12161F 60%,#0B0D13 100%);color:#fff}
#phW{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1050px}
#ph{position:absolute;left:300px;top:600px;width:480px;height:980px;border-radius:72px;background:#07080C;box-shadow:0 0 0 6px #3A4152,0 40px 90px rgba(0,0,0,.6)}
#scr{position:absolute;left:16px;top:16px;right:16px;bottom:16px;border-radius:58px;overflow:hidden;background:linear-gradient(#1E2638,#10141C)}
#scr .notch{position:absolute;left:50%;top:14px;width:130px;height:34px;margin-left:-65px;border-radius:20px;background:#000;z-index:5}
.sx{position:absolute;left:0;right:0;text-align:center}
#s_in{top:110px;font-weight:500;font-size:30px;color:#AEB4C2}
#s_av{left:124px;top:180px;width:200px;height:200px;border-radius:50%;background:#C8102E;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(242,201,76,.35)}
#s_nm{top:420px;font-weight:800;font-size:40px}#s_sb{top:478px;font-weight:500;font-size:22px;color:#D0D4DE}
#s_pr{left:34px;right:34px;top:540px;border-radius:22px;background:#fff;color:#C8102E;padding:12px 0 14px;font-weight:900;font-size:40px}
#s_pr small{display:block;font-weight:700;font-size:19px;color:#1C2333}
.sb{position:absolute;top:740px;width:150px;text-align:center;font-weight:700;font-size:20px;color:#fff}
.sb .o{width:112px;height:112px;border-radius:50%;margin:0 auto 10px;display:grid;place-items:center}
#s_no{left:30px}#s_no .o{background:#E5303F}#s_ok{right:30px}#s_ok .o{background:#2DB34A}
#s_rip{position:absolute;right:49px;top:740px;width:112px;height:112px;border-radius:50%;border:6px solid #2DB34A;opacity:0}
#call{position:absolute;inset:0;opacity:0;background:#000}
#call img{position:absolute;left:0;top:0;height:100%;left:50%;transform:translateX(-50%)}
#call .gt{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(rgba(0,0,0,.65),transparent)}
#call .gb{position:absolute;left:0;right:0;bottom:0;height:380px;background:linear-gradient(transparent,rgba(0,0,0,.85))}
#c_tm{top:70px;font-weight:600;font-size:24px;color:#9BE3AE}#c_vn{top:104px;font-weight:800;font-size:40px}
#c_inf{left:30px;right:30px;bottom:150px;text-align:left;font-weight:700;font-size:26px;line-height:1.4}
#c_inf b{display:inline-block;background:#C8102E;padding:4px 14px;border-radius:12px;font-weight:900;font-size:30px;margin-top:8px}
#c_end{position:absolute;left:50%;bottom:40px;width:90px;height:90px;margin-left:-45px;border-radius:50%;background:#E5303F;display:grid;place-items:center}
.wave{position:absolute;top:880px;width:120px;height:240px}
/* B */
#scB{background:linear-gradient(#4E9BD8 0,#9ED0F0 45%,#F8D98A 80%,#F6B624 100%);color:#1C2333}
.cl{position:absolute}
#pl1,#pl2{position:absolute;width:420px;height:150px}
#trail{position:absolute;height:10px;border-radius:5px;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.85))}
#bp{position:absolute;left:50px;top:820px;width:980px;height:600px;border-radius:36px;background:#fff;box-shadow:0 30px 70px rgba(30,40,70,.35);overflow:visible}
#bp .th{height:96px;border-radius:36px 36px 0 0;background:#C8102E;color:#fff;font-weight:800;font-size:34px;display:flex;align-items:center;padding:0 40px;gap:16px;white-space:nowrap}
#bp .th svg{width:46px;height:46px}
.bf{position:absolute}.bf .l{font-weight:700;font-size:22px;color:#6B6F78;letter-spacing:.04em}.bf .v{font-weight:800;font-size:42px;margin-top:6px;white-space:nowrap}
#bp .stub{position:absolute;left:640px;top:96px;right:0;bottom:0;border-left:5px dashed #1C2333;padding:30px 26px}
#bp .stub .l{font-weight:700;font-size:22px;color:#6B6F78}#bp .stub .p{font-weight:900;font-size:46px;color:#C8102E;line-height:1.05;margin-top:6px}
#bp .stub .p span{display:block;font-size:30px}
#bp .bc{position:absolute;left:26px;right:26px;bottom:34px;height:90px;background:repeating-linear-gradient(90deg,#1C2333 0 5px,transparent 5px 9px,#1C2333 9px 11px,transparent 11px 18px,#1C2333 18px 25px,transparent 25px 29px)}
#bp .stamp{position:absolute;left:600px;top:330px;border:8px solid #C8102E;border-radius:20px;color:#C8102E;padding:10px 24px;font-weight:900;font-size:50px;letter-spacing:.06em;opacity:0;background:rgba(255,255,255,.6);text-align:center;line-height:1}
#bp .stamp small{display:block;font-size:18px;letter-spacing:.1em;margin-top:6px}
#gr{position:absolute;left:-40px;right:-40px;top:1480px;height:400px}
#dest{position:absolute;left:70px;top:820px;width:940px;border-radius:30px;background:#fff;padding:12px;box-shadow:0 30px 70px rgba(30,40,70,.35);opacity:0}
#dest .im{position:relative;border-radius:20px;overflow:hidden}#dest img{display:block;width:100%}
#pin{position:absolute;left:470px;top:700px;width:110px;height:146px;opacity:0;z-index:3}
#dcap{position:absolute;left:0;right:0;top:1500px;text-align:center;font-weight:800;font-size:46px;color:#1C2333;opacity:0}
#dcap small{display:block;font-weight:700;font-size:34px;margin-top:8px;color:#1C2333}
/* R */
#scR{background:#F4F6F3;color:#1F3D2E}
#pot{position:absolute;left:190px;top:1290px;width:700px;height:460px;transform-origin:50% 100%}
#flame{position:absolute;left:340px;top:1690px;width:400px;height:110px}
.ingr{position:absolute;left:390px;top:710px;width:300px;height:170px;opacity:0}
#cap{position:absolute;left:56px;right:56px;top:910px;text-align:center;font-weight:800;font-size:50px;line-height:1.2;opacity:0}
#cap .ck{display:inline-grid;place-items:center;width:62px;height:62px;border-radius:50%;background:#1F3D2E;margin-right:14px;vertical-align:-10px}
#cnt{position:absolute;left:0;right:0;top:650px;text-align:center;font-weight:900;font-size:34px;letter-spacing:.2em;color:#C8102E;opacity:0}
#spoon{position:absolute;left:600px;top:980px;width:80px;height:420px;transform-origin:40px 380px;opacity:0}
#steam{position:absolute;left:190px;top:1370px;width:700px;height:400px;overflow:visible}
#rv{position:absolute;left:65px;top:640px;width:950px;border-radius:30px;background:#fff;padding:12px;box-shadow:0 26px 60px rgba(0,0,0,.2);opacity:0}
#rv .im{position:relative;border-radius:20px;overflow:hidden}#rv img{display:block;width:100%}
#rv .nm{position:absolute;left:30px;top:26px;background:#C8102E;color:#fff;font-weight:900;font-size:34px;padding:8px 22px;border-radius:14px}
.st{position:absolute;left:56px;right:40px;display:flex;align-items:center;gap:20px;font-weight:700;font-size:33px;opacity:0}
.st .o{width:66px;height:66px;border-radius:50%;background:#1F3D2E;color:#fff;display:grid;place-items:center;font-weight:900;font-size:34px;flex:none}
/* C */
#scC{background:radial-gradient(circle at 40% 70%,#16614B 0,#0E4535 55%,#0A3328 100%);color:#fff}
#snow{position:absolute;left:0;top:0;width:1080px;height:1800px}#snow i{position:absolute;border-radius:50%;background:#fff}
#tree{position:absolute;left:770px;top:330px;width:250px;height:375px}
#rays{position:absolute;left:240px;top:520px;width:600px;height:600px;border-radius:50%;background:repeating-conic-gradient(rgba(246,201,69,.32) 0 8deg,transparent 8deg 22deg);opacity:0;-webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%)}
#gift{position:absolute;left:310px;top:1210px;width:460px;height:400px;transform-origin:50% 100%}
#keys{position:absolute;left:360px;top:620px;width:360px;height:420px;opacity:0;transform-origin:50% 12%}
#tag{position:absolute;left:600px;top:880px;width:250px;height:110px;opacity:0;transform-origin:10% 50%}
#tag div{position:absolute;inset:0;border-radius:18px;background:#C8102E;color:#fff;display:flex;flex-direction:column;justify-content:center;padding-left:46px;font-weight:900;font-size:30px;line-height:1.1;box-shadow:0 12px 30px rgba(0,0,0,.3)}
#tag div small{font-size:18px;font-weight:700;letter-spacing:.08em;color:#FFD9DF}
#tag i{position:absolute;left:16px;top:44px;width:20px;height:20px;border-radius:50%;background:#0E4535;z-index:2}
.spk{position:absolute;width:26px;height:26px;opacity:0}
#gc{position:absolute;left:60px;right:60px;top:1100px;border-radius:30px;background:#fff;color:#1C2333;overflow:hidden;opacity:0}
#gc .h{background:#C8102E;color:#fff;font-weight:800;font-size:32px;padding:20px 34px}
#gc .b{padding:16px 34px 22px;display:flex;align-items:flex-end;gap:16px}
#gc .b .l{font-weight:800;font-size:24px}#gc .num{font-weight:900;font-size:86px;color:#C8102E;line-height:1;display:flex}
#gc .num span{display:inline-block;width:.64em;text-align:center}#gc .num span.sp{width:.24em}
#gc .b .c{font-weight:900;font-size:36px;color:#C8102E;padding-bottom:8px}
#gc .ap{font-weight:700;font-size:26px;padding:0 34px 24px}
#cta{position:absolute;left:50px;right:50px;top:1420px;height:180px;border-radius:120px;background:#2DB34A;display:flex;align-items:center;gap:28px;padding:0 40px 0 22px;box-shadow:0 20px 50px rgba(0,0,0,.35);opacity:0}
#cta .ic{width:136px;height:136px;border-radius:50%;background:#fff;display:grid;place-items:center;flex:none}
#cta b{display:block;font-weight:700;font-size:32px}#cta strong{display:block;font-weight:900;font-size:74px;line-height:1.05;white-space:nowrap}
#jn{position:absolute;left:0;right:0;top:1640px;text-align:center;font-weight:900;font-size:48px;opacity:0}
#logo{z-index:60}#legal,#foot{z-index:61}
'''

def ttl(id_, top, size, lines):
    return f'<div class="ttl" style="top:{top}px;font-size:{size}px">' + ''.join(f'<div class="ln" id="{id_}{k}"><span>{l}</span></div>' for k, l in enumerate(lines)) + '</div>'

BODY = f'''
<div class="sc" id="scA">
 <div class="kick" id="a_k" style="color:#F2C94C">Spécial fêtes<br>Noël &amp; Nouvel An</div>
 {ttl('a_t', 330, 84, ['Votre future villa', 'vous appelle !'])}
 <div id="phW">
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920" id="handB">
   <path d="M330 1920 L360 1640 C370 1560 420 1500 520 1480 L680 1470 C760 1470 800 1520 790 1600 L770 1920Z" fill="{SK}"/>
   <path d="M310 1920 L330 1780 L790 1780 L800 1920Z" fill="#1C2333"/><path d="M325 1790 L795 1790 L793 1820 L322 1820Z" fill="#F4F6F3"/>
  </svg>
  <div class="wave" id="wL" style="left:150px"><svg viewBox="0 0 120 240" width="120" height="240"><path d="M100 40 C60 90 60 150 100 200" stroke="#F2C94C" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M60 10 C0 80 0 160 60 230" stroke="#F2C94C" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/></svg></div>
  <div class="wave" id="wR" style="left:810px"><svg viewBox="0 0 120 240" width="120" height="240" style="transform:scaleX(-1)"><path d="M100 40 C60 90 60 150 100 200" stroke="#F2C94C" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M60 10 C0 80 0 160 60 230" stroke="#F2C94C" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/></svg></div>
  <div id="ph"><div id="scr"><div class="notch"></div>
   <div class="sx" id="s_in">Appel entrant…</div>
   <div class="abs" id="s_av">{house(120)}</div>
   <div class="sx" id="s_nm">Votre future villa</div>
   <div class="sx" id="s_sb">Bingerville · Villas basses &amp; duplex</div>
   <div class="sx" id="s_pr"><small>Message : « À partir de » (apport initial)</small>5 000 000 F CFA</div>
   <div class="sb" id="s_no"><div class="o">{phone(54,'#fff',135)}</div>Continuer à louer</div>
   <div class="sb" id="s_ok"><div class="o" id="s_okc">{phone(54,'#fff')}</div>Décrocher</div><div id="s_rip"></div>
   <div id="call"><img src="assets/familiale.jpg"><div class="gt"></div><div class="gb"></div>
     <div class="sx" id="c_tm">Appel en cours · 00:01</div><div class="sx" id="c_vn">Villa Familiale</div>
     <div class="abs" id="c_inf">Duplex · 4 ou 5 pièces<br>Bingerville · Livraison au gros œuvre<br><b>dès 5 000 000 F CFA</b></div>
     <div class="nc" style="bottom:auto;top:160px">Image non contractuelle</div>
     <div id="c_end">{phone(44,'#fff',135)}</div></div>
  </div></div>
  <svg class="abs" style="left:0;top:0" width="1080" height="1920" viewBox="0 0 1080 1920" id="handF">
   ''' + ''.join(f'<rect x="{214+k*8}" y="{1060+k*86}" width="{130-k*8}" height="78" rx="39" fill="{SK}"/><rect x="{214+k*8}" y="{1104+k*86}" width="{130-k*8}" height="30" rx="15" fill="{SKD}" opacity=".45"/><rect x="{226+k*8}" y="{1072+k*86}" width="30" height="14" rx="7" fill="{SKL}" opacity=".6"/>' for k in range(4)) + f'''
   <g id="thumb"><rect x="-38" y="0" width="76" height="250" rx="38" fill="{SK}"/><rect x="-38" y="120" width="30" height="130" rx="15" fill="{SKD}" opacity=".35"/><rect x="-26" y="10" width="52" height="62" rx="22" fill="{SKL}"/></g>
  </svg>
 </div>
 <div class="shade" id="shA"></div>
</div>

<div class="sc" id="scB">
 <div class="cl" id="cl1" style="left:-60px;top:640px">{cloud(380,.9)}</div><div class="cl" id="cl2" style="left:640px;top:560px">{cloud(300,.75)}</div>
 <div class="cl" id="cl3" style="left:380px;top:1180px">{cloud(460,.8)}</div><div class="cl" id="cl4" style="left:-120px;top:1380px">{cloud(340,.7)}</div>
 {ttl('b_t', 320, 88, ['Embarquement', 'immédiat vers', 'votre chez-vous !'])}
 <div id="trail"></div><div id="pl1">{PLANE_SIDE}</div>
 <svg id="gr" viewBox="0 0 1160 400" preserveAspectRatio="none"><path d="M0 120 C200 40 400 60 580 100 C760 140 940 60 1160 90 L1160 400 L0 400Z" fill="#5FAE4E"/><path d="M0 200 C260 150 520 190 700 170 C880 150 1000 190 1160 170 L1160 400 L0 400Z" fill="#3E8E3A"/></svg>
 <div id="dest"><div class="im"><img src="assets/douceur.webp"><div class="nc">Image non contractuelle</div></div></div>
 <div id="pin">{PIN}</div>
 <div id="dcap">Arrivée : Villa Douceur · Bingerville<small>Duplex · Livraison au gros œuvre</small></div>
 <div id="bp"><div class="th"><svg viewBox="0 0 24 24"><path fill="#fff" transform="rotate(90 12 12)" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 00-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>BILLET PROPRIÉTAIRE • PROJET ÉLIXIR</div>
  <div class="bf" id="bf1" style="left:40px;top:130px"><div class="l">PASSAGER</div><div class="v" id="bv1">VOUS et votre famille</div></div>
  <div class="bf" id="bf2" style="left:40px;top:245px"><div class="l">DESTINATION</div><div class="v" id="bv2">BINGERVILLE</div></div>
  <div class="bf" id="bf3" style="left:390px;top:245px"><div class="l">PIÈCES</div><div class="v" id="bv3">4 ou 5</div></div>
  <div class="bf" id="bf4" style="left:40px;top:360px"><div class="l">CLASSE</div><div class="v" id="bv4">VILLA BASSE</div></div>
  <div class="bf" id="bf5" style="left:390px;top:360px"><div class="l">SURCLASSEMENT</div><div class="v" id="bv5">DUPLEX</div></div>
  <div class="bf" id="bf6" style="left:40px;top:478px"><div class="v" style="font-size:32px;font-weight:700">Livraison au gros œuvre</div></div>
  <div class="stub"><div class="l">À PARTIR DE</div><div class="p" id="bpp"></div><div class="l" style="margin-top:10px">Apport initial</div><div class="bc" id="bbc"></div></div>
  <div class="stamp" id="bst">VALIDÉ<small>SPÉCIAL FÊTES</small></div>
 </div>
 <div id="pl2" style="opacity:0">{PLANE_SIDE}</div>
 <div class="shade" id="shB"></div>
</div>

<div class="sc" id="scR">
 <div class="kick" id="r_k" style="color:#C8102E">La recette des fêtes</div>
 {ttl('r_t', 330, 78, ['Comment préparer', 'votre propre villa', '<span style="color:#C8102E">à Bingerville ?</span>'])}
 <div id="cnt">LES INGRÉDIENTS</div>
 <div id="cap"></div>
 <div class="ingr" id="g0">{BILLS}</div><div class="ingr" id="g1">{HOUSES}</div><div class="ingr" id="g2">{ROOMS}</div><div class="ingr" id="g3" style="left:440px;width:200px">{HEART}</div>
 <div id="rv"><div class="im"><img src="assets/bonheur.webp"><div class="nm">Villa Bonheur</div><div class="nc">Image non contractuelle</div></div></div>
 <div class="st" id="st0" style="top:1140px"><span class="o">1</span><span>Appelez le <b style="color:#C8102E">07 00 07 77 66</b>.</span></div>
 <div class="st" id="st1" style="top:1220px"><span class="o">2</span><span>Choisissez votre villa.</span></div>
 <div class="st" id="st2" style="top:1300px"><span class="o">3</span><span>Nous vous accompagnons jusqu’au gros œuvre.</span></div>
 <svg id="steam" viewBox="0 -400 700 400"><g opacity=".85" style="filter:blur(3px)">{STEAM}</g></svg>
 <div id="spoon">{SPOON}</div>
 <div id="pot">{POT}</div><div id="flame">{FLAME}</div>
 <div class="shade" id="shR"></div>
</div>

<div class="sc" id="scC">
 <div id="snow"></div>
 <div class="ttl" style="top:330px;left:56px;right:300px;text-align:left;font-size:96px">
  <div class="ln" id="c_t0"><span>Cette année,</span></div><div class="ln" id="c_t1"><span>offrez-vous</span></div><div class="ln" id="c_t2"><span style="color:#F6C945">les clés !</span></div></div>
 <div id="tree">{TREE}</div>
 <div id="rays"></div>
 <div id="keys">{KEYS}</div>
 <div id="tag"><i></i><div><small>VOTRE</small>VILLA 2027</div></div>
 ''' + ''.join(f'<svg class="spk" id="sp{k}" viewBox="0 0 24 24"><path d="M12 0L14.5 9.5 24 12 14.5 14.5 12 24 9.5 14.5 0 12 9.5 9.5Z" fill="#F6C945"/></svg>' for k in range(10)) + f'''
 <div id="gift">{GIFT}</div>
 <div id="gc"><div class="h">BILLET CADEAU • DÉPART 2027</div><div class="b"><div><div class="l">À PARTIR DE</div><div class="num" id="gnum"></div></div><div class="c">F CFA</div></div><div class="ap">Apport initial pour concrétiser votre projet</div></div>
 <div id="cta"><div class="ic">{phone(80,'#2DB34A')}</div><div><b>Appelez dès maintenant</b><strong>07 00 07 77 66</strong></div></div>
 <div id="jn">Joyeux Noël &amp; bonne année 2027 !</div>
</div>
'''

JS = r'''
const SA=bt(0),SB=bt(20),SR=bt(40),SC=bt(60);
const SCN=[['scA',SA,'shA'],['scB',SB,'shB'],['scR',SR,'shR'],['scC',SC,null]];
function scenes(t){SCN.forEach(([id,s,sh],i)=>{const inP=i==0?1:ioQ(P(t,s-.4,s+.25));const nx=SCN[i+1];const outP=nx?ioQ(P(t,nx[1]-.4,nx[1]+.25)):0;
 const vis=t>=s-.4&&t<(nx?nx[1]+.25:999);st(id,{display:vis?'block':'none',transform:`translateY(${(1-inP)*1920-outP*420}px)`,zIndex:i+1,borderRadius:inP<1?'64px 64px 0 0':'0'});if(sh)$(sh).style.opacity=outP*.5;});}
const SN=[];{let s=11;const R=()=>(s=(s*9301+49297)%233280)/233280;for(let i=0;i<70;i++){const e=document.createElement('i');const r=2+R()*6;e.style.width=e.style.height=r+'px';e.style.opacity=.2+R()*.5;$('snow').appendChild(e);SN.push([e,R()*1080,R()*1800,16+R()*30,R()*6]);}}
const B=k=>k*BEAT;
const lerp=(a,b,p)=>a+(b-a)*p;
function thumbAt(x,y,a){$('thumb').setAttribute('transform',`translate(${x} ${y}) rotate(${a})`);}
window.seek=function(t){
 scenes(t); pop('logo',t,T0+.05,.55,.7);
 // ================= A : the phone rings
 {const s=SA;
  fadeUp('a_k',t,s+B(.3),.45,-24);maskUp('a_t0',t,s+B(.5));maskUp('a_t1',t,s+B(1.3));
  const rise=oQ(P(t,s,s+.9));
  const ring=t>s+B(2)&&t<s+B(9.6);
  const sh=ring?(Math.sin((t-T0)*Math.PI/BEAT*2)>0?Math.sin(t*60)*1.6:0):0;
  // zoom into screen at end
  const z=ioQ(P(t,s+B(16.5),s+B(20)));
  st('phW',{transform:`translateY(${(1-rise)*900}px) rotate(${sh}deg) scale(${1+z*1.9})`});
  ['wL','wR'].forEach((w,k)=>{const ph=((t-s)/BEAT)%1;st(w,{opacity:ring?(1-ph)*.9:0,transform:`translateX(${(k?1:-1)*ph*40}px) scale(${.8+ph*.4})`});});
  fadeUp('s_in',t,s+B(1.4),.4,10);$('s_in').style.opacity=t<s+B(1.4)?0:(ring?.55+.45*Math.abs(Math.sin((t-s)*2.5)):1);
  pop('s_av',t,s+B(2),.5,.4);{const g=ring?.5+.5*Math.sin((t-T0)*Math.PI/BEAT*2):0;$('s_av').style.boxShadow=`0 0 0 ${10+g*16}px rgba(242,201,69,${.35-.2*g})`;}
  fadeUp('s_nm',t,s+B(2.5),.4,16);fadeUp('s_sb',t,s+B(3),.4,12);pop('s_pr',t,s+B(3.6),.45,.7);
  fadeUp('s_no',t,s+B(4.5),.4,30);fadeUp('s_ok',t,s+B(5),.4,30);
  {const k=t>s+B(5.5)&&t<s+B(9.5)?1+.1*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT*2)):1;$('s_okc').style.transform=`scale(${k})`;}
  // thumb: rest -> press green (phone coords: green btn centre = 300+16+(448-30-56)=678 , 600+16+740+56=1412)
  {const m=ioC(P(t,s+B(8),s+B(9.4)));const pr=P(t,s+B(9.4),s+B(9.7));const dip=Math.sin(pr*Math.PI)*14;
   const back=ioC(P(t,s+B(10),s+B(11.2)));
   const x=lerp(lerp(770,662,m),780,back),y=lerp(lerp(1300,1404+dip,m),1330,back),a=lerp(lerp(-30,-36,m),-32,back);thumbAt(x,y,a);}
  {const p=P(t,s+B(9.5),s+B(10.6));st('s_rip',{opacity:p>0&&p<1?1-p:0,transform:`scale(${1+p*1.8})`});}
  {const p=ioQ(P(t,s+B(9.8),s+B(10.6)));st('call',{opacity:p>0?1:0,clipPath:`circle(${p*150}% at 82% 80%)`});
   const sec=Math.max(1,Math.floor((t-(s+B(10)))+1));$('c_tm').textContent='Appel en cours · 00:'+String(Math.min(59,sec)).padStart(2,'0');
   $('call').querySelector('img').style.transform=`translateX(-50%) scale(${1.04+.06*P(t,s+B(10),s+B(20))})`;
   fadeUp('c_vn',t,s+B(10.8),.45,16);fadeUp('c_inf',t,s+B(11.6),.5,20);}
 }
 // ================= B : boarding to Bingerville
 {const s=SB;const u=t-s;
  [['cl1',-22],['cl2',-14],['cl3',-34],['cl4',-26]].forEach(([c,v])=>st(c,{transform:`translateX(${u*v}px)`}));
  maskUp('b_t0',t,s+B(.4));maskUp('b_t1',t,s+B(1.1));maskUp('b_t2',t,s+B(1.8));
  {const a=s+B(1),b=s+B(7.5);const p=P(t,a,b);const x=-460+p*1700,y=640-p*120+Math.sin(p*6)*8;
   st('pl1',{left:x+'px',top:y+'px',transform:`rotate(${-5+Math.sin(p*6)*1.2}deg)`,opacity:t>a&&t<b?1:0});
   st('trail',{left:'-40px',top:(y+76)+'px',width:Math.max(0,x+40)+'px',opacity:t>a&&t<b+.5?.9*(1-P(t,b,b+.5)):0});}
  // ticket
  {const a=s+B(3.5);const p=oQ(P(t,a,a+.6));const out=ioQ(P(t,s+B(12.5),s+B(13.4)));
   st('bp',{opacity:t>=a?1:0,transform:`translateY(${(1-p)*900+out*1300}px) rotate(${(1-p)*4-out*6}deg)`});
   [1,2,3,4,5].forEach((k,i)=>{fadeUp('bf'+k,t,a+B(1+i*.7),.35,14);scr('bv'+k,t,a+B(1+i*.7)+.06,.4);});fadeUp('bf6',t,a+B(4.6),.35,14);
   $('bpp').innerHTML=(Math.round(5e6*oC(P(t,a+B(4.4),a+B(6.6)))/50000)*50000).toLocaleString('fr-FR').replace(/\s| /g,' ')+'<span>F CFA</span>';
   {const p=oC(P(t,a+B(5),a+B(6.6)));st('bbc',{clipPath:`inset(0 ${(1-p)*100}% 0 0)`});}
   {const q=a+B(7.4);const p=P(t,q,q+.16);st('bst',{opacity:p>0?1:0,transform:`rotate(-10deg) scale(${2.3-1.3*oC(p)})`});const shk=t>q+.16&&t<q+.5?Math.sin((t-q)*70)*8*(1-P(t,q+.16,q+.5)):0;if(shk)$('bp').style.transform+=` translate(${shk}px,${shk*.4}px)`;}}
  // arrival
  {const p=oQ(P(t,s+B(12.8),s+B(14)));st('gr',{transform:`translateY(${(1-p)*420}px)`});
   const d=oQ(P(t,s+B(13.4),s+B(14.4)));st('dest',{opacity:d,transform:`translateY(${(1-d)*160}px) scale(${.92+.08*d})`});
   $('dest').querySelector('img').style.transform=`scale(${1.06-.06*P(t,s+B(13.4),s+B(20))})`;
   const pn=P(t,s+B(14.6),s+B(15.4));const bo=pn<.6?-(1-pn/.6)*150:Math.sin((pn-.6)/.4*Math.PI)*-24;st('pin',{opacity:cl(pn*4),transform:`translateY(${bo}px)`});
   fadeUp('dcap',t,s+B(15.4),.5,24);
   const a2=s+B(13.6),b2=s+B(19.5);const q=P(t,a2,b2);st('pl2',{opacity:0,left:(1100-q*1700)+'px',top:(520+q*60)+'px',transform:`scaleX(-1) rotate(${-3}deg) scale(.62)`});}
 }
 // ================= R : the recipe
 {const s=SR;
  fadeUp('r_k',t,s+B(.2),.45,-24);['r_t0','r_t1','r_t2'].forEach((id,k)=>maskUp(id,t,s+B(.4+k*.7)));
  {const p=oQ(P(t,s+B(1.4),s+B(2.4)));st('pot',{transform:`translateY(${(1-p)*600}px)`});st('flame',{opacity:p,transform:`translateY(${(1-p)*300}px)`});}
  document.querySelectorAll('.fl').forEach((f,k)=>{f.style.transform=`scaleY(${.85+.2*Math.abs(Math.sin(t*9+k*1.3))}) scaleX(${.92+.08*Math.sin(t*13+k)})`;});
  const caps=['<span class="ck"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>5 000 000 F CFA<br><span style="font-weight:600;font-size:40px">d’apport initial (à partir de)</span>','<span class="ck"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>1 villa basse ou 1 duplex<br><span style="font-weight:600;font-size:40px">au choix</span>','<span class="ck"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>4 ou 5 pièces<br><span style="font-weight:600;font-size:40px">selon l’appétit de la famille</span>','<span class="ck"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>1 grosse envie<br><span style="font-weight:600;font-size:40px">d’être chez soi</span>'];
  fadeUp('cnt',t,s+B(3),.4,16);if(t>s+B(12))$('cnt').style.opacity=1-P(t,s+B(12),s+B(12.5));
  let cur=-1,wob=0;
  for(let k=0;k<4;k++){const a=s+B(3.4+k*2.1);const pop_=oB(P(t,a,a+.35),1.8);const fall=P(t,a+B(1),a+B(1.6));const f2=fall*fall;
   const g=$('g'+k);const vis=t>=a&&fall<1;g.style.opacity=vis?1:0;g.style.transform=`translateY(${f2*600}px) scale(${cl(pop_,0,2)*(1-.5*f2)}) rotate(${f2*(k%2?40:-40)}deg)`;
   if(t>=a&&t<a+B(2.1))cur=k;const sp=P(t,a+B(1.6),a+B(2.2));if(sp>0&&sp<1)wob=Math.sin(sp*Math.PI*3)*(1-sp)*.06;}
  {const c=$('cap');if(cur>=0){if(c.dataset.k!=cur){c.innerHTML=caps[cur];c.dataset.k=cur;}const a=s+B(3.4+cur*2.1);const p=oQ(P(t,a,a+.4));const o=1-P(t,a+B(1.8),a+B(2.1));c.style.opacity=p*o;c.style.transform=`translateY(${(1-p)*24}px)`;}else c.style.opacity=0;}
  $('pot').style.transform+=` scale(${1+wob},${1-wob})`;
  // stir + steam
  {const a=s+B(11.8),b=s+B(14.2);const on=t>a&&t<b+.3;const p=P(t,a,b);st('spoon',{opacity:on?1-P(t,b,b+.3):0,transform:`translate(${Math.sin(p*Math.PI*4)*-120}px,${Math.cos(p*Math.PI*4)*12}px) rotate(${Math.sin(p*Math.PI*4)*14-20}deg)`});
   document.querySelectorAll('.stm').forEach((m,k)=>{const q=P(t,a+k*.15,a+k*.15+B(2.5));m.style.strokeDasharray='0.35 1';m.style.strokeDashoffset=-q*1.1+'';m.style.opacity=q>0&&q<1?.8:0;});}
  {const a=s+B(13.6);const p=ioQ(P(t,a,a+B(2)));st('rv',{opacity:p>0?1:0,clipPath:`circle(${p*120}% at 50% 110%)`,transform:`translateY(${(1-p)*60}px)`});$('rv').querySelector('img').style.transform=`scale(${1.08-.08*P(t,a,s+B(20))})`;}
  {const d=ioQ(P(t,s+B(15),s+B(16)));st('pot',{opacity:1-d*.0});$('pot').style.transform+=` translateY(${d*700}px)`;st('flame',{transform:`translateY(${d*700}px)`});}
  [0,1,2].forEach(k=>{const a=s+B(15.6+k*.9);const e=$('st'+k);const p=oQ(P(t,a,a+.45));e.style.opacity=p;e.style.transform=`translateX(${(1-p)*-60}px)`;pop(e.querySelector('.o'),t,a,.45,.3);e.style.opacity=p;});
 }
 // ================= C : the gift and the keys
 {const s=SC;
  SN.forEach(([e,x,y,v,ph])=>{const yy=(y+t*v)%1800;e.style.left=(x+Math.sin(t*.6+ph)*14)+'px';e.style.top=yy+'px';});
  ['c_t0','c_t1','c_t2'].forEach((id,k)=>maskUp(id,t,s+B(.2+k*.8)));
  {const a=s+B(2.2);const g=t>a+.5?.5+.5*Math.sin((t-a)*2.2):0;document.querySelector('#c_t2 span').style.textShadow=`0 0 ${18*g}px rgba(246,201,69,${.55*g})`;}
  ['tr3','tr2','tr1'].forEach((id,k)=>{const a=s+B(.6+k*.5);const p=oB(P(t,a,a+.4),1.6);const e=$(id);e.style.transformOrigin='110px 280px';e.style.transformBox='view-box';e.style.transform=`scale(${cl(p,0,2)})`;e.style.opacity=p>0?1:0;});
  {const a=s+B(2.1);const p=P(t,a,a+.5);const e=$('star');e.style.transformBox='fill-box';e.style.transformOrigin='center';e.style.transform=`scale(${oB(p,2)}) rotate(${(1-oC(p))*-140}deg)`;e.style.opacity=p>0?1:0;e.style.filter=t>a+.5?`drop-shadow(0 0 ${6+6*Math.abs(Math.sin(t*2))}px rgba(246,201,69,.9))`:'none';}
  [...$('orn').children].forEach((c,k)=>{const a=s+B(2.4)+k*.08;const p=oB(P(t,a,a+.3),2);c.style.transformBox='fill-box';c.style.transformOrigin='center';const tw=t>s+B(4)?.85+.15*Math.sin((t-T0)*Math.PI/BEAT*2+k*1.7):1;c.style.transform=`scale(${cl(p,0,2)*tw})`;});
  $('tree').style.transform=`rotate(${Math.sin(t*1.3)*1.2}deg)`;$('tree').style.transformOrigin='50% 100%';
  // gift drop, shake, open
  {const a=s+B(2.4);const p=P(t,a,a+.55);const y=p<1?-(1-oB(p,1.2))*900:0;const shk=t>s+B(4)&&t<s+B(5.3)?Math.sin((t-s)*40)*4*Math.sin(P(t,s+B(4),s+B(5.3))*Math.PI):0;
   const away=ioQ(P(t,s+B(8.6),s+B(9.6)));st('gift',{opacity:t>a?1:0,transform:`translateY(${Math.min(0,y)+away*700}px) rotate(${shk}deg)`});
   const o=P(t,s+B(5.3),s+B(6.2));const lid=document.getElementById('glid');lid.style.transformBox='fill-box';lid.style.transformOrigin='100% 100%';lid.style.transform=`translate(${oC(o)*160}px,${-Math.sin(o*Math.PI*.8)*360+o*o*160}px) rotate(${o*60}deg)`;lid.style.opacity=1-P(t,s+B(6),s+B(6.6));}
  {const a=s+B(5.4);const p=P(t,a,a+B(1.6));st('rays',{opacity:t>a?cl(p*2)*(1-P(t,s+B(8.6),s+B(9.4))*.6):0,transform:`rotate(${(t-a)*18}deg) scale(${.4+.6*oC(p)})`});}
  {const a=s+B(5.5);const p=oQ(P(t,a,a+B(1.8)));const sw=Math.sin((t-a)*2.4)*6*(t>a?1:0);st('keys',{opacity:t>a?cl(p*2):0,transform:`translateY(${(1-p)*520}px) rotate(${sw}deg) scale(${.6+.4*p})`});
   const q=oB(P(t,a+B(2),a+B(2.8)),1.4);st('tag',{opacity:t>a+B(2)?1:0,transform:`translateY(${(1-p)*520}px) rotate(${(1-cl(q,0,1))*-90+sw*1.5}deg) scale(${cl(q,0,1.2)})`});}
  for(let k=0;k<10;k++){const a=s+B(5.6)+k*.09;const p=P(t,a,a+1.1);const ang=k*36*Math.PI/180;const r=120+oC(p)*240;st('sp'+k,{left:(540+Math.cos(ang)*r-13)+'px',top:(830+Math.sin(ang)*r*.8-13)+'px',opacity:p>0&&p<1?Math.sin(p*Math.PI):0,transform:`scale(${.5+Math.sin(p*Math.PI)}) rotate(${p*180}deg)`});}
  {const a=s+B(9);const p=oQ(P(t,a,a+.6));st('gc',{opacity:cl(p*2),transform:`translateY(${(1-p)*200}px)`});$('gnum').innerHTML=digits(5e6*oC(P(t,a+B(.6),a+B(3))));}
  {const a=s+B(11);const p=P(t,a,a+.5);const k=t>a+.6?1+.03*Math.max(0,Math.sin((t-T0)*Math.PI/BEAT)):1;st('cta',{opacity:cl(p*2.5),transform:`scale(${(.7+.3*oB(p))*k})`});}
  fadeUp('jn',t,s+B(12.5),.5,24);
 }
};'''

html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Campagne fêtes illustrée</title><style>:root{{--bg:#12161F;--ink:#fff}}{BASE_CSS}{CSS}</style></head>
<body><div id="st">{BODY}
<div class="abs" id="logo"><img src="assets/logo_fete.png"></div>
{FOOT}</div><script>{ENGINE_JS}
{JS}
seek(T0+1);</script></body></html>'''
d = H / 'story'; d.mkdir(exist_ok=True)
if not (d / 'assets').exists(): shutil.copytree(A, d / 'assets')
(d / 'index.html').write_text(html); print('story ok')
