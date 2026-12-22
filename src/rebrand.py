"""One-off: moves the site from the navy tile system to the emerald and lime brand (Dec 2026)."""
import re, os, shutil

ROOT = os.path.join(os.path.dirname(__file__), '..')
MAP = {
    # light side
    '#F6F6F7': '#F2F3EC', '#FAFAFB': '#F7F8F3', '#021932': '#0B2B26', '#22344B': '#26413A', '#5B6676': '#55675F',
    '#8A93A0': '#84948C', '#DFE2E6': '#D9DED4', '#ECEEF0': '#E7EAE2', '#E9EDF1': '#E6EADF', '#DCE2E8': '#D8DFD2',
    '#E4E9EE': '#E2E7DC', '#C9CED5': '#C6CEC4', '#9AA3AF': '#93A29A', '#E1E5EA': '#DEE3D8', '#DDE4EC': '#DAE2D6',
    '#D5DAE0': '#D2D9CE', '#C9CFD7': '#C6CEC3', '#B9C7D8': '#B6C6BC', '#B9C7D6': '#B6C6BC', '#7F93A8': '#7E948A',
    '#0D2C4F': '#123B34',
    # dark side
    '#0C2742': '#123B34', '#1D3753': '#2E5A50', '#D3DAE2': '#C9D6CF', '#93A3B6': '#9DB5AC', '#3D5878': '#3D6358',
    '#1C3755': '#1F4A40', '#4D6A8C': '#4F7A6D', '#2C4A6B': '#2B5348', '#1D3E62': '#1F4A40', '#13304E': '#15433A',
    '#10304F': '#143F37', '#0D2843': '#0F3530', '#0B2440': '#0E302A', '#143B63': '#1A4A40', '#B7C3D1': '#B5C7BE',
    '#8EC3EA': '#DBE64C', '#B7BEC7': '#B4BFB8',
}
DARK = r'(\.inst|\.band|\.panel\.dark|\.chooser|\.emailres\.dark)'


def recolour(t):
    for k, v in MAP.items():
        t = re.sub(re.escape(k) + r'\b', v, t, flags=re.I)
    t = t.replace('rgba(2,25,50', 'rgba(11,43,38')
    return t


def css(t):
    # Buttons on dark grounds become lime (before the hex mapping, which would move #E4E9EE)
    t = re.sub(r'(' + DARK + r'[^{}]*\{[^}]*)--bf:#fff', r'\1--bf:var(--lime)', t)
    t = re.sub(r'(' + DARK + r'[^{}]*:hover\{[^}]*)--bf:#E4E9EE', r'\1--bf:#E8EF85', t)
    t = t.replace('footer .fb .btn{margin-top:8px;background:#fff;color:var(--ink);border-color:#fff}',
                  'footer .fb .btn{margin-top:8px;background:var(--lime);color:var(--ink);border-color:var(--lime)}')
    t = recolour(t)
    # Fonts: Sora for display, Inter for text
    t = re.sub(r'@font-face\{font-family:"Inter Tight"[^}]*\}\n?', '', t)
    sora = ''.join(f'@font-face{{font-family:Sora;font-weight:{w};font-display:swap;src:url(fonts/sora-latin-{w}-normal.woff2) format("woff2")}}\n'
                   for w in (300, 400, 600))
    t = t.replace('@font-face{font-family:Inter;font-weight:400', sora + '@font-face{font-family:Inter;font-weight:400', 1)
    t = t.replace('--display:"Inter Tight","Helvetica Neue",Arial,sans-serif', '--display:Sora,"Helvetica Neue",Arial,sans-serif')
    t = t.replace('font-family:"Inter Tight"', 'font-family:var(--display)')
    t = t.replace('--r:4px;', '--lime:#DBE64C;--fern:#1F6B55;--r:4px;')
    t = t.replace('h1,h2,h3{font-family:var(--display);font-weight:600;line-height:1.04;margin:0;letter-spacing:-.032em;',
                  'h1,h2,h3{font-family:var(--display);font-weight:300;line-height:1.06;margin:0;letter-spacing:-.025em;')
    t = t.replace('h1{font-size:clamp(40px,5.4vw,70px);font-weight:600}', 'h1{font-size:clamp(38px,5.2vw,66px);font-weight:300}')
    t = t.replace('h3{font-size:22px;line-height:1.2;letter-spacing:-.02em}', 'h3{font-size:22px;line-height:1.2;letter-spacing:-.015em;font-weight:400}')
    t = t.replace('.logo{display:inline-flex;align-items:center;gap:11px;color:var(--ink);text-decoration:none;font:600 21px/1 var(--display);letter-spacing:-.035em;',
                  '.logo{display:inline-flex;align-items:center;gap:11px;color:var(--ink);text-decoration:none;font:400 21px/1 var(--display);letter-spacing:-.02em;')
    t = t.replace('::selection{background:var(--ink);color:#fff}', '::selection{background:var(--lime);color:var(--ink)}')
    # Dark-ground focus rings in lime
    t = t.replace('footer :focus-visible,.panel.dark :focus-visible{outline-color:#fff}', 'footer :focus-visible,.panel.dark :focus-visible{outline-color:var(--lime)}')
    t = t.replace('.chooser :focus-visible{outline-color:#fff}', '.chooser :focus-visible{outline-color:var(--lime)}')
    # Header comment
    t = re.sub(r'/\* Carbon Heading: tile system.*?\*/',
               '/* Carbon Heading: emerald and lime\n   Paper #F2F3EC · Emerald #0B2B26 · Moss #123B34 · Hairline #2E5A50 · Lime #DBE64C (dark grounds only) · Fern #1F6B55\n   Sora for display, Inter for text. The corner cut at 045 degrees stays the motif. */',
               t, flags=re.S)
    return t


def edit(path, fn):
    p = os.path.join(ROOT, path)
    t = open(p).read()
    n = fn(t)
    open(p, 'w').write(n)
    print(path, 'changed' if n != t else 'unchanged')


edit('site/assets/site.css', css)
edit('site/assets/admin.css', lambda t: css(t))
for f in ['src/pages.py', 'src/build.py', 'site/assets/admin.js', 'site/assets/site.js', 'site/admin.html', 'site/site.webmanifest', 'src/make_og.py']:
    edit(f, recolour)

# Sora font files
FD = '/home/claude/kit/node_modules/@fontsource/sora/files/'
for w in (300, 400, 600):
    shutil.copy(FD + f'sora-latin-{w}-normal.woff2', os.path.join(ROOT, 'site/assets/fonts'))
print('fonts copied')
