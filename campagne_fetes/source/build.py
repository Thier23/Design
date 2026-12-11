import re, pathlib
h=pathlib.Path(__file__).parent
def si(n,size=50,fill='#fff'):
    d=re.search(r' d="([^"]+)"',(h/'assets'/f'{n}.svg').read_text()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24"><path fill="{fill}" d="{d}"/></svg>'
PH='M6.6 10.8a15.1 15.1 0 006.6 6.6l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.57a1 1 0 01-.25 1z'
def phone(sz,fill,rot=0): return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" style="transform:rotate({rot}deg)"><path fill="{fill}" d="{PH}"/></svg>'
house=lambda sz,sw: f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"><path d="M3 11.2L12 3.5l9 7.7"/><path d="M5.5 9.3V20h13V9.3"/><path d="M10 20v-5.5h4V20"/></svg>'
rep={'{{HOUSE}}':house(170,1.7),'{{HOUSE_S}}':house(48,2.2),
 '{{PHONE}}':phone(84,'#fff'),'{{PHONE_G}}':phone(76,'#2DB34A'),
 '{{HANGUP}}':phone(84,'#fff',135),'{{HANGUP_S}}':phone(40,'#fff',135),
 '{{CHECK}}':'<svg width="40" height="40" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="#2DB34A"/><path d="M6.5 12.5l3.6 3.6L17.5 8.5" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 '{{PIN}}':'<svg width="30" height="30" viewBox="0 0 24 24" style="vertical-align:-4px"><path fill="#fff" d="M12 2a7 7 0 00-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>',
 '{{SIGNAL}}':'<svg width="40" height="28" viewBox="0 0 20 14"><rect x="0" y="9" width="3" height="5" rx="1" fill="#fff"/><rect x="5" y="6" width="3" height="8" rx="1" fill="#fff"/><rect x="10" y="3" width="3" height="11" rx="1" fill="#fff"/><rect x="15" y="0" width="3" height="14" rx="1" fill="#fff"/></svg>',
 '{{WIFI}}':'<svg width="38" height="28" viewBox="0 0 24 18"><path d="M1 6a16 16 0 0122 0M4.5 9.5a11 11 0 0115 0M8 13a6 6 0 018 0" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="12" cy="16" r="1.8" fill="#fff"/></svg>',
 '{{BATT}}':'<svg width="56" height="28" viewBox="0 0 30 14"><rect x="1" y="1" width="25" height="12" rx="3.5" stroke="#fff" stroke-opacity=".6" stroke-width="1.6" fill="none"/><rect x="3" y="3" width="18" height="8" rx="2" fill="#fff"/><rect x="27.5" y="4.5" width="2" height="5" rx="1" fill="#fff" fill-opacity=".6"/></svg>',
 '{{FB}}':si('facebook'),'{{YT}}':si('youtube'),'{{IG}}':si('instagram'),'{{TT}}':si('tiktok'),
 '{{TEL}}':'+225 07 00 07 77 66','{{EMAIL}}':'info@tpnsikan.com',
 '{{LEGAL}}':'PROMOTEUR IMMOBILIER AGRÉÉ : ARRÊTÉ N°24-00123/MCLU/DGLCV/CAPPI/OLGA DU 05 DEC 2024'}
s=(h/'template.html').read_text()
for k,v in rep.items(): s=s.replace(k,v)
assert '{{' not in s, re.findall(r'\{\{\w+\}\}',s)
(h/'index.html').write_text(s); print('ok')
