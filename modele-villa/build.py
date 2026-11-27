import json, re, pathlib, sys
here=pathlib.Path(__file__).parent
cfg=json.loads((here/'config.json').read_text())
icons=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else here/'assets'
def si(name,size=26,fill='#fff'):
    d=re.search(r' d="([^"]+)"',(icons/f'{name}.svg').read_text()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{fill}" d="{d}"/></svg>'
CHECK='<svg width="58%" height="58%" viewBox="0 0 24 24"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PHONE='<svg width="22" height="22" viewBox="0 0 24 24"><path fill="#fff" d="M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z"/></svg>'
MAIL='<svg width="22" height="22" viewBox="0 0 24 24"><path fill="#fff" d="M3 5h18a1 1 0 011 1v12a1 1 0 01-1 1H3a1 1 0 01-1-1V6a1 1 0 011-1zm9 7.2L4.2 7H4v.6l8 5.3 8-5.3V7h-.2z"/></svg>'
ARROWS='<svg width="34" height="34" viewBox="0 0 24 24"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6" fill="none" stroke="#1E1C1D" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R='<svg width="24" height="24" viewBox="0 0 24 24"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
h=(here/'template.html').read_text()
rep={'{{VILLA}}':cfg['villa'],'{{PRICE}}':str(int(cfg['prix'])),'{{PHONE}}':cfg['telephone'],'{{EMAIL}}':cfg['email'],
 '{{LEGAL}}':cfg['mention_legale'],'{{CHECK}}':CHECK,'{{PHONE_IC}}':PHONE,'{{MAIL_IC}}':MAIL,'{{ARROWS}}':ARROWS,'{{ARROW_R}}':ARROW_R,
 '{{FB}}':si('facebook'),'{{YT}}':si('youtube'),'{{IG}}':si('instagram'),'{{TT}}':si('tiktok'),
 'assets/finie.webp':cfg['image_finie'],'assets/gros_oeuvre.webp':cfg['image_gros_oeuvre']}
for k,v in rep.items(): h=h.replace(k,v)
assert '{{' not in h, re.findall(r'\{\{\w+\}\}',h)
(here/'index.html').write_text(h); print('ok')
