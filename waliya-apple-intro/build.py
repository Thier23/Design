import json, re, pathlib
here = pathlib.Path(__file__).parent
cfg = json.loads((here/'config.json').read_text(encoding='utf-8'))
ig = re.search(r' d="([^"]+)"', (here/'assets'/'instagram.svg').read_text()).group(1)
h = (here/'template.html').read_text(encoding='utf-8')
h = h.replace('/*CONFIG*/null', json.dumps(cfg, ensure_ascii=False)).replace('/*IG*/', ig)
(here/'index.html').write_text(h, encoding='utf-8'); print('index.html ok')
