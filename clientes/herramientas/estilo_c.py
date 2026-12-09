"""Post-build del estilo C ("editorial cards", ver clientes/estilos/estilo-c-editorial.md).

Uso: python3 clientes/herramientas/estilo_c.py <proyecto>
Lee <proyecto>/estilo_c.json y le agrega al index.html que armó build.py:
  - subtítulos "mixed type": la palabra destacada en serif itálica, blanca, sin píldora;
  - tarjetas: banner (gancho), label (etiqueta de sección arriba), step (pasos numerados), chips.
Correr después de cada build.py. Los colores y fuentes salen del JSON (branding de cada cliente).

estilo_c.json:
{"brand": {"cream": "#F7F4EE", "ink": "#00287F", "gray": "#5E5E5E", "tint": "#C9D6F2",
           "serif": "Cormorant Garamond", "serifFiles": {"600": "x.woff2", "600i": "y.woff2"},
           "emphSize": 1.25},
 "cards": [
  {"type": "banner", "start": 0.1, "end": 5.8, "y": 980, "eyebrow": "...", "text": "What if my *spouse*?"},
  {"type": "label", "start": 6, "end": 17, "y": 236, "eyebrow": "...", "title": "...", "sub": "..."},
  {"type": "step", "start": 25, "end": 37, "y": 880, "n": 1, "title": "...", "sub": "..."},
  {"type": "chips", "start": 40, "end": 47, "y": 900, "items": [["No needles", 40.2], ["Pain-free", 40.7]]}]}
"""
import html, json, re, sys

p = sys.argv[1]
cfg = json.load(open(f'{p}/estilo_c.json'))
b = cfg['brand']
h = open(f'{p}/index.html', encoding='utf-8').read()
if 'id="ec-layer"' in h:
    sys.exit('estilo_c: ya aplicado (correr build.py de nuevo antes)')

serif = b.get('serif', 'Cormorant Garamond')
faces = ''
for k, f in b.get('serifFiles', {}).items():
    w, it = k.rstrip('i'), k.endswith('i')
    faces += (f"@font-face{{font-family:'{serif}';font-weight:{w};font-style:{'italic' if it else 'normal'};"
              f"src:url('assets/fonts/{f}') format('woff2')}}\n")
S = f"'{serif}',serif"
css = faces + f"""
:root{{--ec-cream:{b['cream']};--ec-ink:{b['ink']};--ec-gray:{b['gray']};--ec-tint:{b['tint']}}}
.cap .pill{{background:none!important;padding:0!important;box-shadow:none!important}}
.cap .w.e{{font-family:{S}!important;font-style:italic!important;font-weight:600!important;color:#fff!important;
  text-transform:none!important;letter-spacing:0!important;line-height:.9}}
.ec-clip{{position:absolute;inset:0}}
.ec{{position:absolute;box-sizing:border-box}}
.ec-eb{{font-family:'Montserrat',sans-serif;font-weight:700;font-size:24px;letter-spacing:.22em;
  text-transform:uppercase;color:var(--ec-ink)}}
.ec-label{{right:100px;max-width:800px;white-space:nowrap;background:var(--ec-cream);border:2px solid var(--ec-ink);border-radius:22px;
  padding:12px 26px 12px;box-shadow:0 18px 44px rgba(0,0,0,.30)}}
.ec-label .ec-tt{{font-family:{S};font-weight:600;font-size:60px;line-height:1.0;color:var(--ec-ink);margin-top:4px}}
.ec-label .ec-sb{{font-family:'Montserrat',sans-serif;font-weight:500;font-size:25px;color:var(--ec-gray);margin-top:6px}}
.ec-banner{{left:60px;right:120px;background:var(--ec-ink);border-radius:26px;padding:34px 40px 40px;text-align:center;
  box-shadow:0 24px 60px rgba(0,0,0,.40)}}
.ec-banner::after{{content:'';position:absolute;inset:10px;border:1.5px solid var(--ec-tint);border-radius:18px;opacity:.55}}
.ec-banner .ec-eb{{color:var(--ec-tint)}}
.ec-banner .ec-big{{font-family:{S};font-style:italic;font-weight:600;font-size:92px;line-height:1;color:#fff;margin-top:14px}}
.ec-banner .ec-big em{{color:var(--ec-tint)}}
.ec-step{{left:60px;right:120px;display:flex;align-items:center;gap:26px;background:var(--ec-cream);border-radius:22px;
  padding:18px 28px 18px 20px;box-shadow:0 16px 40px rgba(0,0,0,.28)}}
.ec-num{{flex:none;width:84px;height:84px;border-radius:50%;background:var(--ec-ink);color:#fff;display:flex;
  align-items:center;justify-content:center;font-family:{S};font-weight:600;font-size:56px;line-height:1;padding-bottom:6px;
  box-sizing:border-box}}
.ec-step .ec-tt{{font-family:'Montserrat',sans-serif;font-weight:700;font-size:44px;line-height:1.1;color:var(--ec-ink)}}
.ec-step .ec-sb{{font-family:'Montserrat',sans-serif;font-weight:500;font-size:29px;line-height:1.2;color:var(--ec-gray);margin-top:4px}}
.ec-chips{{right:100px;display:flex;flex-direction:column;align-items:flex-end;gap:16px}}
.ec-chip{{background:var(--ec-cream);border-radius:999px;padding:12px 30px 16px;font-family:{S};font-style:italic;
  font-weight:600;font-size:46px;color:var(--ec-ink);box-shadow:0 12px 30px rgba(0,0,0,.25)}}
"""


def rich(t):  # *palabra* -> <em>
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', html.escape(t))


divs, tw = [], []
for i, c in enumerate(cfg['cards']):
    cid, s, e = f'ec{i}', c['start'], c['end']
    attrs = f'id="{cid}" class="clip ec-clip" data-start="{s:.3f}" data-duration="{e - s:.3f}" data-track-index="7"'
    st = f'top:{c["y"]}px'
    eb = f'<div class="ec-eb">✦ {html.escape(c["eyebrow"])}</div>' if c.get('eyebrow') else ''
    if c['type'] == 'label':
        inner = eb + f'<div class="ec-tt">{rich(c["title"])}</div>' + (
            f'<div class="ec-sb">{html.escape(c["sub"])}</div>' if c.get('sub') else '')
    elif c['type'] == 'banner':
        inner = eb + f'<div class="ec-big">{rich(c["text"])}</div>'
    elif c['type'] == 'step':
        inner = (f'<div class="ec-num">{c["n"]}</div><div><div class="ec-tt">{rich(c["title"])}</div>' +
                 (f'<div class="ec-sb">{html.escape(c["sub"])}</div>' if c.get('sub') else '') + '</div>')
    elif c['type'] == 'chips':
        inner = ''.join(f'<div class="ec-chip" id="{cid}c{j}">✦ {html.escape(t)}</div>' for j, (t, _) in enumerate(c['items']))
    divs.append(f'<div {attrs}><div id="{cid}i" class="ec ec-{c["type"]}" style="{st}">{inner}</div></div>')
    if c['type'] == 'chips':
        for j, (_, t0) in enumerate(c['items']):
            tw.append(f'tl.fromTo("#{cid}c{j}",{{opacity:0,x:30}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{t0:.3f});')
    elif c['type'] == 'banner':
        tw.append(f'tl.fromTo("#{cid}i",{{opacity:0,y:24,scale:.96}},{{opacity:1,y:0,scale:1,duration:.55,ease:"power3.out"}},{s:.3f});')
        tw.append(f'tl.fromTo("#{cid} .ec-big",{{opacity:0,y:18}},{{opacity:1,y:0,duration:.5,ease:"power2.out"}},{s + .2:.3f});')
    elif c['type'] == 'step':
        tw.append(f'tl.fromTo("#{cid}i",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.45,ease:"power3.out"}},{s:.3f});')
        tw.append(f'tl.fromTo("#{cid} .ec-num",{{scale:.4}},{{scale:1,duration:.5,ease:"back.out(2)"}},{s + .05:.3f});')
    else:
        tw.append(f'tl.fromTo("#{cid}i",{{opacity:0,y:12}},{{opacity:1,y:0,duration:.45,ease:"power2.out"}},{s:.3f});')
    if not c.get('hold'):
        tw.append(f'tl.to("#{cid}i",{{opacity:0,duration:.25,ease:"power1.in"}},{e - .27:.3f});')

h = h.replace('</style>', css + '</style>', 1)
h = h.replace('<div class="layer" id="z8">', '<div class="layer" id="ec-layer">' + ''.join(divs) + '</div><div class="layer" id="z8">', 1)
if 'id="ec-layer"' not in h:
    sys.exit('estilo_c: no encontré la capa de subtítulos (z8)')
h = h.replace('window.__timelines["main"] = tl;', '\n  '.join(tw) + '\n  window.__timelines["main"] = tl;', 1)
open(f'{p}/index.html', 'w', encoding='utf-8').write(h)
print(f'estilo_c: {len(divs)} tarjetas')
