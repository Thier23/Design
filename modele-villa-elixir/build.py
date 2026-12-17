import json, re, pathlib
here=pathlib.Path(__file__).parent
cfg=json.loads((here/'config.json').read_text())
def si(name,size=28,fill='#fff'):
    d=re.search(r' d="([^"]+)"',(here/'assets'/f'{name}.svg').read_text()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{fill}" d="{d}"/></svg>'
def chk(c='#fff'): return f'<svg width="60%" height="60%" viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def ic(path): return f'<svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
rep={
 '{{VILLA_UP}}':cfg['villa'].upper(),'{{VILLA}}':cfg['villa'],'{{PRICE}}':str(int(cfg['prix'])),
 '{{PHONE}}':cfg['telephone'],'{{EMAIL}}':cfg['email'],'{{LEGAL}}':cfg['mention_legale'],
 '{{CHECK}}':chk(),'{{CHECK_R}}':chk('#A20B25'),
 '{{PHONE_IC}}':'<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#A20B25" d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
 '{{MAIL_IC}}':'<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#3E9A2C" d="M3 5h18a1 1 0 011 1v12a1 1 0 01-1 1H3a1 1 0 01-1-1V6a1 1 0 011-1zm9 7.2L4.2 7H4v.6l8 5.3 8-5.3V7h-.2z"/></svg>',
 '{{PHONE_IC_W}}':'<svg width="34" height="34" viewBox="0 0 24 24"><path fill="#fff" d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
 '{{MAIL_IC_W}}':'<svg width="34" height="34" viewBox="0 0 24 24"><path fill="#fff" d="M3 5h18a1 1 0 011 1v12a1 1 0 01-1 1H3a1 1 0 01-1-1V6a1 1 0 011-1zm9 7.2L4.2 7H4v.6l8 5.3 8-5.3V7h-.2z"/></svg>',
 '{{PHONE_IC_W2}}':'<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#fff" d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>',
 '{{MAIL_IC_W2}}':'<svg width="24" height="24" viewBox="0 0 24 24"><path fill="#fff" d="M3 5h18a1 1 0 011 1v12a1 1 0 01-1 1H3a1 1 0 01-1-1V6a1 1 0 011-1zm9 7.2L4.2 7H4v.6l8 5.3 8-5.3V7h-.2z"/></svg>',
 '{{ARROW_R}}':'<svg width="46" height="46" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="#A20B25" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 '{{IC1}}':ic('<circle cx="9" cy="8" r="3.2"/><path d="M3.5 19a5.5 5.5 0 0111 0"/><path d="M15.5 11.5l2 2 3.5-4"/>'),
 '{{IC2}}':ic('<path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/>'),
 '{{IC3}}':ic('<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>'),
 '{{FB}}':si('facebook'),'{{YT}}':si('youtube'),'{{IG}}':si('instagram'),'{{TT}}':si('tiktok'),
 'assets/finie.webp':cfg['image_finie'],'assets/gros_oeuvre.webp':cfg['image_gros_oeuvre']}
h=(here/'template.html').read_text()
for k,v in rep.items(): h=h.replace(k,v)
assert '{{' not in h, re.findall(r'\{\{\w+\}\}',h)
(here/'index.html').write_text(h); print('ok')
