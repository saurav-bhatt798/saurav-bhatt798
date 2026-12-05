"""Shared SVG toolkit for THE GRAND LINE profile. Pure stdlib, deterministic output."""
import html, math, os, random, textwrap

P = dict(ocean='#0b2a4a', deep='#06182c', mid='#03070f', cream='#f1e4c3', parch='#d9c29a',
         brown='#7a5a35', gold='#f2b632', zoro='#3f9f4e', flame='#3aa7ff', red='#d73a2f')
SERIF = "'Palatino Linotype','Book Antiqua',Palatino,Georgia,'Times New Roman',serif"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def esc(s):
    return html.escape(str(s), quote=True)


def write(rel, content):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(content)
    return p


COMMON_DEFS = ('<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
               '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>')


def svg(w, h, body, title, desc='', defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc or title)}</desc><defs>{COMMON_DEFS}{defs}</defs>{body}</svg>')


def lin(i, stops, x2=0, y2=1):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(i, stops):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="{i}">{s}</radialGradient>'


def text(x, y, s, size=20, fill=None, anchor='start', weight='bold', spacing=0, family=SERIF, extra='', tl=None):
    fill = fill or P['cream']
    tla = f' textLength="{tl}" lengthAdjust="spacingAndGlyphs"' if tl else ''
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{spacing}"{tla} {extra}>{esc(s)}</text>')


def wrap(s, n):
    return textwrap.wrap(s, n)


# ---------- motion & atmosphere ----------
def wave(w, y, h, amp, period, color, op=1, dur=8, rev=False):
    n = int(w / period) + 3
    seg = f"q {period/4:.1f} {-amp} {period/2:.1f} 0 t {period/2:.1f} 0 "
    d = f"M{-period} {y} " + seg * n + f"L{-period + n*period} {y+h} L{-period} {y+h}Z"
    to = -period if rev else period
    return (f'<path d="{d}" fill="{color}" opacity="{op}"><animateTransform attributeName="transform" type="translate" '
            f'values="0 0;{to} 0" dur="{dur}s" repeatCount="indefinite"/></path>')


def cloud(x, y, s=1, fill='#f1e4c3', op=.2, travel=1500, dur=90, begin=0):
    c = ''.join(f'<ellipse cx="{a}" cy="{b}" rx="{r*1.25}" ry="{r}"/>' for a, b, r in
                [(0, 0, 30), (38, -14, 38), (82, -2, 32), (40, 12, 30)])
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}" fill="{fill}">'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;{travel} 0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>{c}</g></g>')


def stars(w, h, n=50, seed=3, color='#f1e4c3'):
    r = random.Random(seed)
    o = ''
    for _ in range(n):
        x, y, rr = r.uniform(0, w), r.uniform(0, h), r.choice([.8, 1, 1.3, 1.7])
        o += (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr}" fill="{color}"><animate attributeName="opacity" values=".15;.9;.15" '
              f'dur="{r.uniform(2,6):.1f}s" begin="-{r.uniform(0,5):.1f}s" repeatCount="indefinite"/></circle>')
    return o


def compass(cx, cy, r, color=None, op=.5):
    color = color or P['gold']
    pts = []
    for i in range(8):
        a = math.radians(i * 45 - 90)
        rr = r if i % 2 == 0 else r * .42
        pts.append(f'{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}')
        a2 = math.radians(i * 45 - 90 + 22.5)
        pts.append(f'{cx + r*.16*math.cos(a2):.1f},{cy + r*.16*math.sin(a2):.1f}')
    return (f'<g opacity="{op}" fill="none" stroke="{color}" stroke-width="1.4"><circle cx="{cx}" cy="{cy}" r="{r*1.08}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.8}" stroke-dasharray="3 5"/><polygon points="{" ".join(pts)}" fill="{color}" fill-opacity=".25"/></g>'
            + text(cx, cy - r * 1.18, 'N', int(r * .3), color, 'middle'))


def bolt(x, y, s=1, color='#fff6c8', glow='#f2b632'):
    d = 'M0,0 L-18,40 L-2,40 L-22,92 L16,38 L2,38 L22,0 Z'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="{d}" fill="{glow}" opacity=".5" filter="url(#blur)"/>'
            f'<path d="{d}" fill="{color}"><animate attributeName="opacity" values="1;.35;1;1;.5;1" dur="2.4s" repeatCount="indefinite"/></path></g>')


def sparkle(x, y, r, color='#f1e4c3', dur=3, begin=0):
    return (f'<path d="M{x},{y-r} L{x+r*.22},{y-r*.22} L{x+r},{y} L{x+r*.22},{y+r*.22} L{x},{y+r} L{x-r*.22},{y+r*.22} L{x-r},{y} L{x-r*.22},{y-r*.22}Z" fill="{color}">'
            f'<animate attributeName="opacity" values="0;1;0" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></path>')


# ---------- emblems (drawn around 0,0 within ~±70, scaled by s) ----------
def G(cx, cy, s, inner):
    return f'<g transform="translate({cx} {cy}) scale({s})">{inner}</g>'


def e_hat(cx, cy, s=1, band=None):
    band = band or P['red']
    return G(cx, cy, s,
             f'<ellipse cx="0" cy="12" rx="72" ry="16" fill="#c98f1a"/><ellipse cx="0" cy="8" rx="72" ry="15" fill="{P["gold"]}" stroke="#a8740f" stroke-width="2"/>'
             f'<path d="M-42,6 Q-44,-52 0,-54 Q44,-52 42,6 Q0,18 -42,6Z" fill="{P["gold"]}" stroke="#a8740f" stroke-width="2"/>'
             f'<path d="M-42.5,-6 Q0,6 42.5,-6 L42,6 Q0,18 -42,6Z" fill="{band}"/>'
             + ''.join(f'<path d="M{-30+i*15},-44 Q{-30+i*15+4},-20 {-34+i*15},-8" stroke="#c98f1a" stroke-width="1.3" fill="none" opacity=".6"/>' for i in range(5)))


def katana(x, y, ang, s=1, glow=None, L=110):
    g = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    if glow:
        g += f'<rect x="-6" y="{-L}" width="12" height="{L}" rx="5" fill="{glow}" opacity=".5" filter="url(#blur)"/>'
    g += (f'<polygon points="-3.6,0 -3.6,{-L+14} 0,{-L-6} 3.6,{-L+14} 3.6,0" fill="#e4edef"/><line x1="0" y1="0" x2="0" y2="{-L+6}" stroke="#9fb0b6" stroke-width=".9"/>'
          f'<ellipse cx="0" cy="3" rx="11" ry="4.2" fill="{P["gold"]}" stroke="#8a6410"/><rect x="-4.2" y="6" width="8.4" height="34" rx="2" fill="#14151c"/>'
          + ''.join(f'<line x1="-4.2" y1="{10+i*7}" x2="4.2" y2="{14+i*7}" stroke="{P["zoro"]}" stroke-width="1.4"/>' for i in range(4))
          + f'<circle cx="0" cy="42" r="4.4" fill="{P["gold"]}"/></g>')
    return g


def e_swords(cx, cy, s=1, glow=None):
    glow = glow or P['zoro']
    return G(cx, cy, s, katana(0, 40, -38, 1, glow, 100) + katana(0, 40, 38, 1, glow, 100) + katana(0, 46, 0, 1.08, glow, 112))


def flame_path():
    return 'M0,0 C-46,0 -62,-42 -36,-82 C-30,-62 -20,-56 -14,-66 C-20,-102 0,-132 10,-164 C26,-122 56,-92 40,-46 C38,-20 20,0 0,0Z'


def e_flame(cx, cy, s=1, c1='#1d6fe0', c2=None, c3='#d6f0ff', dur=1.6):
    c2 = c2 or P['flame']

    def layer(sc, col, d):
        return (f'<g transform="scale({sc})"><g><animateTransform attributeName="transform" type="scale" values="1 1;1.06 .93;.96 1.08;1 1" dur="{d}s" repeatCount="indefinite"/>'
                f'<path d="{flame_path()}" fill="{col}"/></g></g>')
    return G(cx, cy, s, f'<path d="{flame_path()}" fill="{c2}" opacity=".4" filter="url(#blur)" transform="scale(1.15)"/>'
             + layer(1, c1, dur) + layer(.72, c2, dur * .8) + layer(.42, c3, dur * .6))


def e_fork(cx, cy, s=1, col='#e9eef2'):
    return G(cx, cy, s, f'<g stroke="{col}" stroke-width="5" stroke-linecap="round" fill="none"><path d="M-30,-60 V-20 Q-30,-6 -18,-4 H-6 Q6,-6 6,-20 V-60 M-12,-60 V-4 M-18,-4 V60"/></g>'
             f'<g fill="{col}"><path d="M30,-60 Q46,-30 38,-4 H24 Q18,-30 30,-60Z"/><rect x="26" y="-4" width="8" height="64" rx="3"/></g>')


def e_skull(cx, cy, s=1, col='#f4efe2', eye='#06182c', bones=True):
    b = ''
    if bones:
        for a in (35, -35):
            b += (f'<g transform="rotate({a})"><rect x="-64" y="-4" width="128" height="9" rx="4" fill="{col}"/>'
                  f'<circle cx="-64" cy="-5" r="8" fill="{col}"/><circle cx="-64" cy="9" r="8" fill="{col}"/><circle cx="64" cy="-5" r="8" fill="{col}"/><circle cx="64" cy="9" r="8" fill="{col}"/></g>')
    return G(cx, cy, s, b + f'<path d="M-30,10 Q-36,-34 0,-36 Q36,-34 30,10 L20,10 L20,26 H-20 V10Z" fill="{col}" stroke="#bfb69c" stroke-width="2"/>'
             f'<ellipse cx="-13" cy="-4" rx="8" ry="10" fill="{eye}"/><ellipse cx="13" cy="-4" rx="8" ry="10" fill="{eye}"/><path d="M0,6 l-4,9 h8z" fill="{eye}"/>'
             f'<path d="M-10,26 v-9 M0,26 v-9 M10,26 v-9" stroke="{eye}" stroke-width="2"/>')


def e_jolly(cx, cy, s=1):
    """Developer pirate flag emblem: skull under a straw hat, crossed code brackets as bones."""
    br = ('<g fill="none" stroke="#f4efe2" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M-58,-14 L-84,18 L-58,50"/><path d="M58,-14 L84,18 L58,50"/><path d="M12,-20 L-12,60" stroke-width="7"/></g>')
    return G(cx, cy, s, br + e_skull(0, 14, .75, bones=False) + e_hat(0, -40, .62))


def e_tangerine(cx, cy, s=1):
    return G(cx, cy, s, '<circle r="44" fill="#f28c28"/><ellipse cx="-14" cy="-16" rx="14" ry="8" fill="#fff" opacity=".25" transform="rotate(-30)"/>'
             '<path d="M0,-44 q10,-18 28,-14 q-8,16 -28,14z" fill="#4c9a3a"/>'
             '<g stroke="#fff3d6" stroke-width="3" fill="none" opacity=".9"><circle r="62" stroke-dasharray="4 8"/><path d="M0,-72 L0,-54 M0,72 L0,54 M-72,0 L-54,0 M72,0 L54,0"/></g>')


def e_goggles(cx, cy, s=1):
    return G(cx, cy, s, '<path d="M-64,-4 Q0,-30 64,-4" stroke="#6b3f1d" stroke-width="10" fill="none"/>'
             '<circle cx="-26" cy="0" r="24" fill="#f6c453" stroke="#6b3f1d" stroke-width="7"/><circle cx="26" cy="0" r="24" fill="#f6c453" stroke="#6b3f1d" stroke-width="7"/>'
             '<circle cx="-26" cy="0" r="12" fill="#17324d"/><circle cx="26" cy="0" r="12" fill="#17324d"/><path d="M-6,-2 h12" stroke="#6b3f1d" stroke-width="7"/>'
             '<path d="M0,34 V70 M-20,48 L0,34 L20,48" stroke="#8a5a2b" stroke-width="7" fill="none" stroke-linecap="round"/>')


def e_chopper(cx, cy, s=1):
    return G(cx, cy, s, '<g stroke="#8a5a2b" stroke-width="7" fill="none" stroke-linecap="round"><path d="M-30,-22 Q-52,-50 -40,-72 M-30,-34 L-52,-40"/><path d="M30,-22 Q52,-50 40,-72 M30,-34 L52,-40"/></g>'
             '<path d="M-44,10 Q-48,-40 0,-44 Q48,-40 44,10Z" fill="#ff8fb1" stroke="#c4577d" stroke-width="2.5"/><ellipse cx="0" cy="10" rx="54" ry="11" fill="#ff8fb1" stroke="#c4577d" stroke-width="2.5"/>'
             '<path d="M-6,-32 h12 v10 h10 v12 h-10 v10 h-12 v-10 h-10 v-12 h10z" fill="#fff"/>')


def e_blossom(cx, cy, s=1, col='#8a5cc9'):
    pet = ''.join(f'<ellipse cx="0" cy="-30" rx="14" ry="28" fill="{col}" opacity=".9" transform="rotate({i*45})"/>' for i in range(8))
    return G(cx, cy, s, pet + '<circle r="13" fill="#f1e4c3"/><g transform="translate(0 62)"><rect x="-26" y="-6" width="52" height="26" rx="3" fill="#5a2f8f"/><path d="M0,-6 V20" stroke="#d9c4f5" stroke-width="2"/></g>')


def e_star_shades(cx, cy, s=1):
    def star(x):
        return '<polygon transform="translate(%d 0)" points="0,-22 6,-7 22,-7 9,3 14,19 0,9 -14,19 -9,3 -22,-7 -6,-7" fill="#ffe27a"/>' % x
    return G(cx, cy, s, '<rect x="-62" y="-26" width="124" height="52" rx="14" fill="#101a2c" stroke="#29c5e6" stroke-width="4"/>' + star(-30) + star(30)
             + '<g transform="translate(0 60)" fill="#29c5e6"><rect x="-10" y="-10" width="20" height="26" rx="4"/><rect x="-5" y="-20" width="10" height="12" rx="2"/></g>')


def e_notes(cx, cy, s=1, col='#b7a8e8'):
    return G(cx, cy, s, e_skull(0, 4, .8, bones=False) + f'<g fill="{col}"><circle cx="-62" cy="-30" r="8"/><rect x="-56" y="-62" width="4" height="34"/><path d="M-52,-62 q14,4 10,18" stroke="{col}" stroke-width="4" fill="none"/>'
             f'<circle cx="60" cy="-52" r="8"/><rect x="66" y="-82" width="4" height="32"/></g>')


def e_shark(cx, cy, s=1):
    return G(cx, cy, s, '<path d="M-64,36 Q-30,20 -6,-60 Q10,-20 40,10 Q58,24 64,36Z" fill="#2b7fd1" stroke="#1a4f8a" stroke-width="2.5"/>'
             '<g fill="none" stroke="#9fd0ff" stroke-width="4" stroke-linecap="round"><path d="M-70,48 Q-50,38 -30,48 T10,48 T50,48 T90,48"/><path d="M-70,62 Q-50,52 -30,62 T10,62 T50,62 T90,62" opacity=".6"/></g>')


# ---------- ship & flag ----------
def ship(x, y, s=1, bob=True):
    petals = ''.join(f'<polygon points="0,-30 7,-18 -7,-18" fill="#f2b632" transform="rotate({i*30})"/>' for i in range(12))
    body = (
        '<rect x="15" y="-196" width="7" height="170" fill="#4b3318"/><rect x="108" y="-150" width="6" height="124" fill="#4b3318"/>'
        '<rect x="-6" y="-192" width="52" height="6" fill="#4b3318"/><rect x="88" y="-146" width="46" height="5" fill="#4b3318"/>'
        '<path d="M-40,-182 Q18,-166 76,-182 L76,-76 Q18,-60 -40,-76Z" fill="#f1e4c3" stroke="#bfae86" stroke-width="2"/>'
        '<path d="M82,-140 Q110,-128 140,-140 L140,-70 Q110,-58 82,-70Z" fill="#ece0bd" stroke="#bfae86" stroke-width="2"/>'
        f'<g transform="translate(18 -122) scale(.42)">{e_jolly(0, 0, 1)}</g>'
        '<path d="M22,-196 L22,-218 L58,-210 L22,-202Z" fill="#14151c"><animate attributeName="d" dur="1.8s" repeatCount="indefinite" '
        'values="M22,-196 L22,-218 L58,-210 L22,-202Z;M22,-196 L22,-218 L50,-214 L22,-202Z;M22,-196 L22,-218 L58,-210 L22,-202Z"/></path>'
        '<path d="M-124,-24 L176,-24 C166,10 112,34 20,34 C-62,34 -114,14 -124,-24Z" fill="#8a5a2b" stroke="#4b3318" stroke-width="3"/>'
        '<path d="M-124,-24 L176,-24 L172,-14 L-120,-14Z" fill="#f1e4c3"/><path d="M-110,0 Q20,16 164,-2" stroke="#d73a2f" stroke-width="5" fill="none"/>'
        + ''.join(f'<circle cx="{-70+i*52}" cy="8" r="5" fill="#1b2433" stroke="#f1e4c3" stroke-width="2"/>' for i in range(5)) +
        '<rect x="-124" y="-36" width="300" height="13" fill="#f1e4c3" stroke="#bfae86"/><rect x="-96" y="-58" width="60" height="26" rx="3" fill="#a56d33" stroke="#4b3318" stroke-width="2"/>'
        f'<g transform="translate(192 -20)">{petals}<circle r="15" fill="#f6d36a" stroke="#a8740f" stroke-width="2"/><circle cx="-5" cy="-3" r="2" fill="#14151c"/><circle cx="5" cy="-3" r="2" fill="#14151c"/>'
        '<path d="M-5,5 Q0,9 5,5" stroke="#14151c" stroke-width="2" fill="none"/></g>')
    if bob:
        body = ('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0;0 3;0 0" dur="4s" repeatCount="indefinite"/>'
                '<g><animateTransform attributeName="transform" type="rotate" values="-1.4 20 30;1.4 20 30;-1.4 20 30" dur="4s" repeatCount="indefinite"/>' + body + '</g></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{body}</g>'


def flag_svg():
    body = ('<rect width="640" height="440" fill="#03070f"/>'
            '<g><animateTransform attributeName="transform" type="skewY" values="-1.2;1.2;-1.2" dur="4s" repeatCount="indefinite"/>'
            f'<rect x="90" y="60" width="460" height="300" fill="#10151f" stroke="{P["gold"]}" stroke-width="5" rx="4"/>'
            f'<rect x="104" y="74" width="432" height="272" fill="none" stroke="{P["gold"]}" stroke-width="1.5" stroke-dasharray="6 6" opacity=".7"/>'
            + e_jolly(320, 205, 1.55) + text(320, 335, '</> SAURAV D. BHATT', 20, P['gold'], 'middle', spacing=3) + '</g>'
            f'<rect x="70" y="50" width="12" height="360" rx="5" fill="{P["brown"]}"/>')
    return svg(640, 440, body, 'Developer pirate flag', 'Original Jolly Roger: skull under a straw hat, crossed code brackets as bones.')
