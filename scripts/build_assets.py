#!/usr/bin/env python3
"""Builds every original SVG asset for THE GRAND LINE profile.  Run: python scripts/build_assets.py"""
import math, os, sys, random, zlib
sys.path.insert(0, os.path.dirname(__file__))
from lib import *

C, K, GOLD, RED = P['cream'], '#5a3d1a', P['gold'], P['red']
INK = '#2c1a0a'


# ---------------------------------------------------------------- small art helpers
def spiral(cx, cy, r0, r1, turns, ph=0):
    pts = []
    n = 40
    for i in range(n + 1):
        t = i / n
        a = ph + t * turns * 2 * math.pi
        r = r0 + (r1 - r0) * t
        pts.append(f'{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}')
    return 'M' + ' L'.join(pts)


def fruit(cx, cy, s, col, dark, glyph):
    body = 'M0,-46 C-50,-46 -62,10 -36,48 C-20,68 20,68 36,48 C62,10 50,-46 0,-46Z'
    return G(cx, cy, s, f'<path d="M0,-46 q-6,-14 6,-26" stroke="#4c7a32" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M4,-62 q22,-16 38,-4 q-16,18 -38,4z" fill="#5fa04e"/>'
             f'<path d="{body}" fill="{col}" stroke="{dark}" stroke-width="3"/>'
             f'<g fill="none" stroke="{dark}" stroke-width="3.2" stroke-linecap="round" opacity=".75"><path d="{spiral(-24,-8,2,17,2.2)}"/><path d="{spiral(26,-14,2,15,2.1,2)}"/><path d="{spiral(-4,38,2,13,1.8,4)}"/></g>'
             f'<ellipse cx="-26" cy="-26" rx="9" ry="16" fill="#fff" opacity=".28" transform="rotate(25 -26 -26)"/>'
             f'<circle cx="0" cy="18" r="17" fill="{C}" stroke="{dark}" stroke-width="2.4"/>' + text(0, 25, glyph, 17 if len(glyph) < 3 else 14, INK, 'middle'))


def chest(cx, cy, s=1):
    return G(cx, cy, s, f'<circle r="120" fill="url(#cg)"/><rect x="-60" y="-4" width="120" height="58" rx="5" fill="#6b4423" stroke="#2c1a0a" stroke-width="3"/>'
             f'<path d="M-60,-4 Q-60,-52 0,-52 Q60,-52 60,-4Z" fill="#82552b" stroke="#2c1a0a" stroke-width="3"/>'
             f'<rect x="-64" y="-8" width="128" height="10" fill="{GOLD}" stroke="#8a6410"/><rect x="-8" y="-14" width="16" height="22" rx="3" fill="{GOLD}" stroke="#8a6410"/>'
             f'<rect x="-44" y="-50" width="8" height="58" fill="{GOLD}" opacity=".85"/><rect x="36" y="-50" width="8" height="58" fill="{GOLD}" opacity=".85"/>')


def scene_bar(title, label='FAN-ART-INSPIRED COMPOSITION', col=GOLD, w=720, h=320):
    return (f'<rect x="0" y="{h-48}" width="{w}" height="48" fill="#03070f" opacity=".82"/><rect x="0" y="{h-48}" width="{w}" height="2" fill="{col}"/>'
            + text(22, h - 16, title, 21, C, spacing=2.5) + text(w - 18, h - 17, label, 9.5, col, 'end', spacing=2, weight='normal'))


# ================================================================ HERO
def hero():
    W, H = 1280, 500
    defs = (lin('sky', [(0, '#03070f'), (.42, '#0b2a4a'), (.62, '#2d5f8a'), (.71, '#e0a266')]) + lin('sea', [(0, '#14507f'), (1, '#06182c')])
            + rad('sun', [(0, '#fff0b0', 1), (.35, GOLD, .55), (1, GOLD, 0)]) + lin('rib', [(0, '#e6d3a8'), (1, '#c9ae7c')]))
    b = f'<rect width="{W}" height="{H}" fill="url(#sky)"/>' + stars(W, 300, 80)
    b += ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="400" stroke="{C}" stroke-opacity=".05" stroke-dasharray="4 8"/>' for x in range(80, W, 160))
    b += ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{C}" stroke-opacity=".05" stroke-dasharray="4 8"/>' for y in range(80, 400, 80))
    b += f'<circle cx="1010" cy="405" r="330" fill="url(#sun)"/><circle cx="1010" cy="405" r="60" fill="#ffe9a8"/>'
    b += compass(1190, 96, 46, GOLD, .55)
    b += cloud(-250, 120, 1.5, C, .13, 1700, 120, 0) + cloud(-100, 250, 1.1, C, .1, 1600, 95, -40) + cloud(300, 60, 1.0, C, .09, 1700, 140, -60) + cloud(-300, 330, 1.7, '#f6d9a8', .12, 1800, 150, -90)
    b += f'<rect y="400" width="{W}" height="{H-400}" fill="url(#sea)"/>'
    b += wave(W, 398, 40, 6, 130, '#1d5f92', .7, 14) + wave(W, 408, 40, 7, 170, '#12466f', .8, 10, True)
    b += ''.join(f'<ellipse cx="1010" cy="{410+i*10}" rx="{60-i*7}" ry="2.2" fill="#ffe9a8" opacity=".5"><animate attributeName="opacity" values=".15;.6;.15" dur="{2+i*.4}s" repeatCount="indefinite"/></ellipse>' for i in range(5))
    b += ship(1010, 410, 1.0)
    b += wave(W, 420, 150, 9, 170, '#0c3a62', .96, 9) + wave(W, 452, 60, 12, 230, '#06182c', 1, 12, True)
    # title block
    def slide(dx, dur, begin, inner):
        return f'<g><animateTransform attributeName="transform" type="translate" from="{dx} 0" to="0 0" dur="{dur}s" begin="{begin}s" fill="freeze"/>{inner}</g>'
    b += slide(-50, 1.0, .1, text(64, 92, "THE GRAND LINE \u2014 A DEVELOPER'S VOYAGE", 16, GOLD, spacing=5, tl=600))
    b += slide(-70, 1.2, .3, text(68, 194, 'SAURAV D. BHATT', 78, '#000', tl=770, extra='opacity=".45"') + text(64, 190, 'SAURAV D. BHATT', 78, C, tl=770, extra=f'stroke="{GOLD}" stroke-width="1.2" paint-order="stroke"'))
    b += slide(-60, 1.2, .5, f'<rect x="64" y="212" width="770" height="3" fill="{GOLD}"/><path d="M449,206 l9,9 l-9,9 l-9,-9z" fill="{GOLD}"/>' + text(64, 252, 'THE DEVELOPER WHO WILL CONQUER THE GRAND LINE.', 21, C, spacing=2, tl=770))
    b += slide(-60, 1.2, .7, '<path d="M60,282 h640 l-16,26 l16,26 h-640 l16,-26z" fill="url(#rib)" stroke="#8a6a3a" stroke-width="2"/>' + text(380, 316, 'FULL STACK DEVELOPER  |  AI & DATA SCIENCE STUDENT', 18, INK, 'middle', spacing=1.5, tl=520))
    return svg(W, H, b, 'The Grand Line, a developer voyage: Saurav D. Bhatt',
               'Animated banner: the Thousand Sunny sails across the Grand Line at sunset. Title: Saurav D. Bhatt, the developer who will conquer the Grand Line. Full Stack Developer and AI & Data Science student.', defs)


def scroll_invite():
    defs = lin('pp', [(0, '#e6d3a8'), (1, '#c9ae7c')])
    b = (f'<rect x="60" y="22" width="880" height="76" fill="url(#pp)" stroke="#8a6a3a" stroke-width="2"/>'
         f'<rect x="40" y="14" width="34" height="92" rx="14" fill="#b99a66" stroke="#8a6a3a" stroke-width="2"/><rect x="926" y="14" width="34" height="92" rx="14" fill="#b99a66" stroke="#8a6a3a" stroke-width="2"/>'
         + text(500, 52, 'UNROLL THE MAP \u2014 THE VOYAGE BEGINS BELOW', 22, INK, 'middle', spacing=3, tl=700)
         + text(500, 82, 'scroll to set sail  \u00b7  follow the dotted route', 14, K, 'middle', spacing=2, weight='normal')
         + f'<g fill="{RED}"><path d="M120,60 l16,-16 v10 h26 v12 h-26 v10z" opacity="0"/></g>'
         + f'<g transform="translate(852 60)"><g><animateTransform attributeName="transform" type="translate" values="0 -5;0 7;0 -5" dur="1.6s" repeatCount="indefinite"/>'
           f'<path d="M0,-12 V10 M-11,0 L0,12 L11,0" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
         + f'<g transform="translate(148 60)"><g><animateTransform attributeName="transform" type="translate" values="0 -5;0 7;0 -5" dur="1.6s" repeatCount="indefinite"/>'
           f'<path d="M0,-12 V10 M-11,0 L0,12 L11,0" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    return svg(1000, 120, b, 'Scroll invitation', 'Parchment scroll inviting the visitor to scroll down and set sail.', defs)


def button(label, color, glyph):
    w = 280
    b = (f'<rect x="2" y="2" width="{w-4}" height="56" rx="10" fill="#0a1626" stroke="{color}" stroke-width="2.5"/>'
         f'<rect x="2" y="2" width="{w-4}" height="56" rx="10" fill="{color}" opacity=".12"/>' + glyph +
         text(150, 37, label, 18, C, 'middle', spacing=2.5))
    return svg(w, 60, b, label, f'Button: {label}')


GH = f'<g transform="translate(34 30)"><circle r="15" fill="none" stroke="{C}" stroke-width="2.5"/><path d="M-7,5 q7,5 14,0 M-7,-5 l4,-5 l3,3 h0 l3,-3 l4,5" stroke="{C}" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>'
LI = f'<g transform="translate(34 30)"><rect x="-14" y="-14" width="28" height="28" rx="6" fill="none" stroke="{C}" stroke-width="2.5"/><circle cx="-6" cy="-5" r="2.2" fill="{C}"/><rect x="-8" y="0" width="4" height="9" fill="{C}"/><path d="M-1,9 V0 h4 q5,0 5,5 V9" stroke="{C}" stroke-width="3" fill="none"/></g>'


# ================================================================ BANNERS
def motif(kind, cx, cy, s):
    return {'hat': lambda: e_hat(cx, cy + 8, s), 'swords': lambda: e_swords(cx, cy, s * .8), 'flame': lambda: e_flame(cx, cy + 55 * s, s * .5),
            'fruit': lambda: fruit(cx, cy, s * .85, '#9a6ad8', '#5b3a95', 'ML'), 'fork': lambda: e_fork(cx, cy, s * .8),
            'skull': lambda: e_skull(cx, cy, s * .9), 'compass': lambda: compass(cx, cy, 42 * s, GOLD, .9), 'jolly': lambda: e_jolly(cx, cy, s * .7),
            'ship': lambda: ship(cx - 10, cy + 40, .26 * s), 'chest': lambda: chest(cx, cy + 6, s * .7), 'scroll': lambda: e_goggles(cx, cy, s * .8)}[kind]()


def banner(fname, title, kicker, accent, kind, tint='#0b2a4a'):
    W, H = 1000, 170
    size = min(44, 560 / (len(title) * .7))
    defs = lin('bg', [(0, '#03070f'), (1, tint)], 1, 0)
    b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect x="8" y="8" width="{W-16}" height="{H-16}" fill="none" stroke="{accent}" stroke-opacity=".55" stroke-width="1.5"/><rect x="14" y="14" width="{W-28}" height="{H-28}" fill="none" stroke="{GOLD}" stroke-opacity=".25" stroke-dasharray="3 6"/>'
    b += stars(W, 90, 22, zlib.crc32(fname.encode()) % 97)
    b += wave(W, 136, 40, 5, 120, accent, .22, 9) + wave(W, 146, 30, 4, 90, accent, .35, 6, True)
    b += motif(kind, 108, 82, 1) + motif(kind, 892, 82, 1)
    b += text(500, 62, kicker, 13, accent, 'middle', spacing=6, tl=min(420, len(kicker) * 12))
    b += text(500, 112, title, size, C, 'middle', spacing=3, tl=round(len(title) * size * .66))
    b += f'<rect x="380" y="126" width="240" height="2" fill="{accent}"/><path d="M500,120 l7,7 l-7,7 l-7,-7z" fill="{GOLD}"/>'
    write(f'assets/banners/{fname}.svg', svg(W, H, b, title, f'{kicker}: {title}', defs))


def divider(fname, col):
    b = wave(1000, 26, 40, 6, 100, col, .55, 8) + wave(1000, 34, 30, 5, 140, col, .35, 11, True) + f'<path d="M470,14 l30,16 l30,-16" stroke="{GOLD}" stroke-width="2" fill="none"/>'
    write(f'assets/ocean/{fname}.svg', svg(1000, 64, b, 'Decorative wave divider', 'Animated wave divider'))


# ================================================================ LUFFY
def gear5():
    W, H = 1000, 520
    defs = (rad('sk', [(0, '#ffffff', 1), (.5, '#cfe4f7', 1), (1, '#6f9fd1', 1)]) + rad('gl', [(0, '#fff', 1), (1, '#fff', 0)]) + lin('fl', [(0, '#2a4f7c'), (1, '#0b2a4a')]))
    rays = ''.join(f'<polygon points="500,250 {500+900*math.cos(math.radians(a-5)):.0f},{250+900*math.sin(math.radians(a-5)):.0f} {500+900*math.cos(math.radians(a+5)):.0f},{250+900*math.sin(math.radians(a+5)):.0f}" fill="#fff" opacity=".35"/>' for a in range(0, 360, 20))
    b = f'<rect width="{W}" height="{H}" fill="url(#sk)"/><g><animateTransform attributeName="transform" type="rotate" from="0 500 250" to="360 500 250" dur="60s" repeatCount="indefinite"/>{rays}</g>'
    b += cloud(-250, 90, 2.0, '#fff', .8, 1500, 70, 0) + cloud(-100, 420, 2.3, '#fff', .85, 1500, 85, -30) + cloud(200, 60, 1.6, '#fff', .75, 1500, 100, -70) + cloud(-300, 250, 1.7, '#e9f2fb', .7, 1500, 110, -50)
    # drums ring + lightning
    b += f'<circle cx="500" cy="250" r="150" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="3 14" opacity=".9"><animateTransform attributeName="transform" type="rotate" from="0 500 250" to="-360 500 250" dur="20s" repeatCount="indefinite"/></circle>'
    b += ''.join(f'<circle cx="{500+170*math.cos(math.radians(a)):.0f}" cy="{250+170*math.sin(math.radians(a)):.0f}" r="9" fill="#fff" stroke="{GOLD}" stroke-width="3"/>' for a in range(0, 360, 45))
    b += bolt(130, 60, 2.2) + bolt(800, 40, 2.0) + bolt(230, 300, 1.4) + bolt(740, 290, 1.5)
    # laughing sun-face
    b += f'<circle cx="500" cy="250" r="210" fill="url(#gl)" opacity=".9"/><circle cx="500" cy="250" r="118" fill="#fff" stroke="{GOLD}" stroke-width="5"/>'
    b += '<path d="M410,246 Q440,200 470,246" stroke="#1b2433" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M530,246 Q560,200 590,246" stroke="#1b2433" stroke-width="10" fill="none" stroke-linecap="round"/>'
    b += f'<path d="M400,282 Q500,420 600,282 Q500,300 400,282Z" fill="#1b2433"/><path d="M430,300 Q500,360 570,300 Q500,312 430,300Z" fill="{RED}"/>'
    b += e_hat(500, 148, 1.6) + ''.join(sparkle(x, y, r, '#fff', 2.5 + i % 3, -i * .4) for i, (x, y, r) in enumerate([(160, 180, 16), (850, 160, 20), (120, 400, 14), (900, 380, 16), (330, 110, 12), (680, 100, 12)]))
    b += '<rect y="420" width="1000" height="100" fill="url(#fl)"/>' + wave(W, 420, 100, 8, 150, '#4a7fb3', .7, 9) + wave(W, 450, 70, 10, 210, '#0b2a4a', 1, 13, True)
    b += text(500, 482, 'THE SUN GOD OF THE GRAND LINE \u00b7 JOY, FREEDOM, MOMENTUM', 18, C, 'middle', spacing=5, tl=760)
    write('assets/luffy/gear5-awakening.svg', svg(W, H, b, 'Gear 5 inspired awakening', 'Original animated composition: radiant sun-face, straw hat, drums, lightning and clouds inspired by Gear 5.', defs))


# ================================================================ ZORO
def zoro_art():
    W, H = 1000, 460
    defs = lin('bg', [(0, '#03070f'), (1, '#0a2414')]) + rad('au', [(0, '#7be08a', .55), (1, '#3f9f4e', 0)])
    b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>' + stars(W, 200, 30, 8, '#bff5c6')
    for i in range(4):
        b += f'<circle cx="500" cy="250" r="{120+i*55}" fill="none" stroke="{P["zoro"]}" stroke-width="2" opacity=".5"><animate attributeName="r" values="{120+i*55};{160+i*55};{120+i*55}" dur="{3+i}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;.1;.6" dur="{3+i}s" repeatCount="indefinite"/></circle>'
    b += '<circle cx="500" cy="250" r="260" fill="url(#au)"/>'
    b += f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="4s" repeatCount="indefinite"/>{e_swords(500, 215, 2.3, "#7be08a")}</g>'
    # mouth-sword band + bandana motif
    for i in range(6):
        b += f'<path d="M{-40+i*220},{60+i*40} l140,-40" stroke="#bff5c6" stroke-width="2" opacity=".18"/>'
    b += ''.join(sparkle(x, y, r, '#bff5c6', 3, -i * .6) for i, (x, y, r) in enumerate([(200, 120, 14), (800, 140, 16), (160, 340, 12), (860, 360, 14)]))
    b += wave(W, 410, 50, 6, 140, P['zoro'], .35, 9) + text(500, 436, 'THREE BLADES \u00b7 ONE UNBREAKABLE FOCUS', 16, '#bff5c6', 'middle', spacing=6, tl=620)
    write('assets/zoro/three-sword-aura.svg', svg(W, H, b, 'Three-sword style inspired composition', 'Original artwork: three katanas fanned over a pulsing green aura.', defs))


def skillcard(fname, num, name, sword, items, acc, desc):
    W, H = 330, 430
    defs = lin('bg', [(0, '#06120b'), (1, '#0c2416')]) + rad('au', [(0, acc, .5), (1, acc, 0)])
    b = f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="12" fill="none" stroke="{acc}" stroke-width="2.5"/><rect x="11" y="11" width="{W-22}" height="{H-22}" rx="8" fill="none" stroke="{acc}" stroke-opacity=".3" stroke-dasharray="3 7"/>'
    b += f'<circle cx="262" cy="130" r="120" fill="url(#au)"><animate attributeName="opacity" values=".6;1;.6" dur="3.5s" repeatCount="indefinite"/></circle>'
    b += f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="3.5s" repeatCount="indefinite"/>{katana(262, 190, 12, 1.25, acc, 130)}</g>'
    b += text(26, 56, num, 40, acc, extra='opacity=".9"') + text(26, 84, name, 22, C, spacing=3)
    b += text(26, 106, sword, 11.5, acc, spacing=3, weight='normal') + f'<rect x="26" y="116" width="150" height="2" fill="{acc}"/>'
    for i, it in enumerate(items):
        y = 168 + i * 50
        b += (f'<path d="M30,{y-10} l9,9 l-9,9 l-9,-9z" fill="{acc}"/>' + f'<rect x="50" y="{y-22}" width="190" height="38" rx="8" fill="{acc}" fill-opacity=".1" stroke="{acc}" stroke-opacity=".6"/>' + text(66, y + 3, it, 17, C, weight='bold'))
    for i, ln in enumerate(wrap(desc, 34)):
        b += text(26, 392 + i * 18 - (len(wrap(desc, 34)) - 1) * 9, ln, 13, '#bcd3c1', weight='normal')
    b += wave(W, 412, 30, 4, 80, acc, .4, 7)
    write(f'assets/zoro/{fname}.svg', svg(W, H, b, f'{name}: {", ".join(items)}', f'Skill group {name}: {", ".join(items)}', defs))


# ================================================================ SANJI
def sanji_art():
    W, H = 1000, 400
    defs = lin('bg', [(0, '#03060c'), (1, '#071a33')]) + rad('fg', [(0, '#3aa7ff', .55), (1, '#3aa7ff', 0)])
    b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>' + stars(W, 200, 30, 11, '#bfe3ff') + '<circle cx="620" cy="250" r="260" fill="url(#fg)"/>'
    b += f'<path d="M110,330 Q380,60 760,200" stroke="{P["flame"]}" stroke-width="3" fill="none" stroke-dasharray="14 10" opacity=".7"><animate attributeName="stroke-dashoffset" values="0;-48" dur="2s" repeatCount="indefinite"/></path>'
    b += e_flame(620, 350, 2.0) + e_flame(500, 360, 1.2, dur=1.3) + e_flame(760, 360, 1.3, dur=1.9)
    b += e_fork(190, 190, 1.2, '#cfe6fb') + ''.join(sparkle(x, y, r, '#d6f0ff', 2.2, -i * .5) for i, (x, y, r) in enumerate([(330, 120, 12), (880, 110, 16), (900, 300, 12), (80, 80, 10), (430, 230, 10)]))
    b += wave(W, 360, 40, 5, 130, P['flame'], .25, 8) + text(500, 384, 'HEAT \u00b7 PRECISION \u00b7 ELEGANCE', 15, '#bfe3ff', 'middle', spacing=8, tl=520)
    write('assets/sanji/blue-flame-kitchen.svg', svg(W, H, b, 'Blue flame kitchen inspired composition', 'Original artwork: animated blue flames with a crossed fork and knife.', defs))


def mission(fname, num, title, desc, stack, repo, status, acc):
    W, H = 800, 300
    defs = lin('bg', [(0, '#060d18'), (1, '#0b1f3a')], 1, 1) + rad('gl', [(0, acc, .35), (1, acc, 0)])
    b = f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="12" fill="none" stroke="{acc}" stroke-width="2.2"/><circle cx="720" cy="270" r="170" fill="url(#gl)"/>'
    b += text(26, 92, num, 72, 'none', extra=f'stroke="{acc}" stroke-width="2" opacity=".55"') + text(126, 48, 'SPECIAL MISSION', 12, acc, spacing=5, weight='normal')
    b += text(126, 86, title, 28 if len(title) < 26 else 23, C, spacing=1)
    if status:
        sw = len(status) * 9 + 26
        b += f'<rect x="{W-sw-24}" y="26" width="{sw}" height="26" rx="13" fill="{GOLD}" fill-opacity=".14" stroke="{GOLD}"/>' + text(W - sw / 2 - 24, 44, status, 11.5, GOLD, 'middle', spacing=1.5)
    for i, ln in enumerate(wrap(desc, 70)[:4]):
        b += text(26, 128 + i * 22, ln, 15.5, '#d4e4f5', weight='normal')
    x, y = 26, 208
    for t in stack:
        w = len(t) * 8.6 + 24
        if x + w > 560:
            x, y = 26, y + 32
        b += f'<rect x="{x}" y="{y}" width="{w}" height="25" rx="12.5" fill="{acc}" fill-opacity=".14" stroke="{acc}" stroke-opacity=".8"/>' + text(x + w / 2, y + 17.5, t, 12.5, C, 'middle', weight='bold')
        x += w + 8
    b += text(26, 284, 'github.com/saurav-bhatt798/' + repo, 12.5, '#8fb5dd', weight='normal', family='Consolas,Menlo,monospace')
    b += e_flame(716, 300, .55, dur=1.5) + e_flame(660, 300, .36, dur=1.2) + e_flame(765, 300, .34, dur=1.8) + wave(W, 288, 20, 3, 70, acc, .3, 6)
    write(f'assets/sanji/mission-{fname}.svg', svg(W, H, b, f'Mission {num}: {title}', f'{desc} Stack: {", ".join(stack)}.', defs))


# ================================================================ CREW
CREW = [
    ('luffy', 'Monkey D. Luffy', 'CAPTAIN', lambda x, y, s: e_hat(x, y, s), '#d73a2f', 'Leads with joy, bold ambition and a refusal to quit.', "Captain's Domain"),
    ('zoro', 'Roronoa Zoro', 'SWORDSMAN', lambda x, y, s: e_swords(x, y, s), '#3f9f4e', 'Disciplined focus: three blades, one clear goal.', "Zoro's Swordsmanship"),
    ('sanji', 'Sanji', 'COOK', lambda x, y, s: e_flame(x, y + 60 * s, s * .55), '#3aa7ff', 'Craft, elegance and fire in everything he serves.', "Sanji's Kitchen"),
    ('nami', 'Nami', 'NAVIGATOR', lambda x, y, s: e_tangerine(x, y, s), '#f28c28', 'Reads the sea ahead; plans the route and charts the map.', 'Grand Line Map'),
    ('usopp', 'Usopp', 'SNIPER \u00b7 INVENTOR', lambda x, y, s: e_goggles(x, y, s), '#c79a3b', 'Inventive problem-solving and a great story to tell.', 'Debugging & demos'),
    ('chopper', 'Tony Tony Chopper', 'DOCTOR', lambda x, y, s: e_chopper(x, y, s), '#ff8fb1', 'Diagnoses what is broken and cares until it is fixed.', 'Bug-fixing mindset'),
    ('robin', 'Nico Robin', 'ARCHAEOLOGIST', lambda x, y, s: e_blossom(x, y, s), '#8a5cc9', 'Curious researcher who reads the history behind the code.', 'Docs & learning'),
    ('franky', 'Franky', 'SHIPWRIGHT', lambda x, y, s: e_star_shades(x, y, s), '#29c5e6', 'Builds the ship itself: solid, strong, a little SUPER.', 'Backend & tooling'),
    ('brook', 'Brook', 'MUSICIAN', lambda x, y, s: e_notes(x, y, s), '#b7a8e8', 'Brings rhythm, soul and a little humor to the journey.', 'Creative front-end'),
    ('jinbe', 'Jinbe', 'HELMSMAN', lambda x, y, s: e_shark(x, y, s), '#2b7fd1', 'Steady hands, loyalty and calm in rough water.', 'Reliability & teamwork'),
]


def crew_card(c):
    fid, name, role, emb, acc, line, guards = c
    W, H = 480, 200
    defs = (lin('pp', [(0, '#e6d3a8'), (1, '#c9ae7c')]) + rad('dv', [(0, '#0f2038', 1), (1, '#050b14', 1)]) + rad('vg', [(.6, '#000', 0), (1, '#3a2410', .5)])
            + '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".03 .05" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>')
    b = f'<rect width="{W}" height="{H}" fill="#03070f" opacity="0"/><rect x="6" y="6" width="{W-12}" height="{H-12}" fill="url(#pp)" filter="url(#rough)"/><rect x="6" y="6" width="{W-12}" height="{H-12}" fill="url(#vg)" filter="url(#rough)"/>'
    b += f'<rect x="16" y="16" width="{W-32}" height="{H-32}" fill="none" stroke="{K}" stroke-width="1.6"/><rect x="16" y="16" width="8" height="{H-32}" fill="{acc}"/>'
    b += f'<circle cx="108" cy="100" r="68" fill="url(#dv)" stroke="{acc}" stroke-width="4"/><circle cx="108" cy="100" r="58" fill="none" stroke="{acc}" stroke-opacity=".5" stroke-dasharray="3 6"/>'
    b += emb(108, 98, .62)
    b += text(196, 54, 'WANTED', 11, K, spacing=6, weight='normal') + text(196, 84, name, 22 if len(name) < 16 else 18.5, INK, spacing=.5)
    b += text(196, 106, role, 12.5, acc, spacing=3, extra=f'stroke="{INK}" stroke-width=".4"')
    for i, ln in enumerate(wrap(line, 31)):
        b += text(196, 132 + i * 17, ln, 13, INK, weight='normal')
    b += text(196, 176, 'GUARDS \u2192 ' + guards.upper(), 10.5, K, spacing=1.6)
    write(f'assets/wanted-posters/{fid}.svg', svg(W, H, b, f'{name}, {role.title()}', f'Wanted-poster style card for {name}: {line} Themed on {guards}.', defs))


def crew_lineup():
    W, H = 1000, 300
    defs = lin('sk', [(0, '#03070f'), (.6, '#1d4a74'), (1, '#e0a266')])
    b = f'<rect width="{W}" height="{H}" fill="url(#sk)"/>' + stars(W, 150, 40, 21)
    b += wave(W, 236, 70, 6, 150, '#0c3a62', 1, 9)
    for i, c in enumerate(CREW):
        x = 60 + i * 98
        y = 170 + (12 if i % 2 else 0)
        b += f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="{3+i%3}s" begin="-{i*.4}s" repeatCount="indefinite"/><circle cx="{x}" cy="{y}" r="40" fill="#060f1d" stroke="{c[4]}" stroke-width="3.5"/>{c[3](x, y - 2, .36)}</g>'
    b += wave(W, 252, 60, 8, 200, '#06182c', 1, 12, True) + text(500, 280, 'TEN DREAMS \u00b7 ONE SHIP \u00b7 ONE GRAND LINE', 15, C, 'middle', spacing=8, tl=640)
    write('assets/straw-hat-crew/crew-lineup.svg', svg(W, H, b, 'The Straw Hat crew emblem line-up', 'Ten original emblems, one per crew member, floating above the sea.', defs))


# ================================================================ DEVIL FRUITS
FRUITS = [
    ('javascript', 'JavaScript', 'Spark-Spark Fruit', 'Brings the web to life', '#f2c230', '#9a7410', 'JS'),
    ('python', 'Python', 'Coil-Coil Fruit', 'Data & AI workhorse', '#4f8fd0', '#1f4e82', 'Py'),
    ('react', 'React', 'Orbit-Orbit Fruit', 'Component-built interfaces', '#3fd0e8', '#16798a', 'Re'),
    ('nodejs', 'Node.js', 'Hex-Hex Fruit', 'JavaScript on the server', '#5fa04e', '#2e5f24', 'No'),
    ('express', 'Express.js', 'Route-Route Fruit', 'Minimal web server framework', '#aab4bd', '#5d6a75', 'Ex'),
    ('mysql', 'MySQL', 'Table-Table Fruit', 'Relational data store', '#2f9ac6', '#17546f', 'SQL'),
    ('machine-learning', 'Machine Learning', 'Mind-Mind Fruit', 'Learns patterns from data', '#9a6ad8', '#5b3a95', 'ML'),
]


def fruit_card(f):
    fid, tech, fname, lab, col, dark, gl = f
    W, H = 220, 290
    defs = lin('bg', [(0, '#09162a'), (1, '#050b14')]) + rad('gw', [(0, col, .5), (1, col, 0)])
    b = (f'<rect width="{W}" height="{H}" rx="14" fill="url(#bg)"/><rect x="3" y="3" width="{W-6}" height="{H-6}" rx="12" fill="none" stroke="{col}" stroke-width="2" stroke-opacity=".8"/>'
         f'<circle cx="110" cy="116" r="100" fill="url(#gw)"><animate attributeName="opacity" values=".6;1;.6" dur="3s" repeatCount="indefinite"/></circle>'
         f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="3.2s" repeatCount="indefinite"/>{fruit(110, 104, 1.3, col, dark, gl)}</g>'
         + text(110, 216, tech, 20, C, 'middle', spacing=1) + text(110, 238, fname.upper(), 10.5, col, 'middle', spacing=2.5)
         + f'<rect x="60" y="248" width="100" height="1.5" fill="{col}" opacity=".6"/>' + text(110, 270, lab, 12, '#a9bdd4', 'middle', weight='normal'))
    write(f'assets/devil-fruits/{fid}.svg', svg(W, H, b, f'{tech} Devil Fruit', f'{fname}: custom fruit icon for {tech}. {lab}.', defs))


# ================================================================ SCENES
def scene(fname, title, body, defs='', col=GOLD, label='FAN-ART-INSPIRED COMPOSITION', desc=None):
    W, H = 720, 320
    write(f'assets/scenes/{fname}.svg', svg(W, H, body + scene_bar(title, label, col), title, desc or f'{title}: original fan-art-inspired animated composition.', defs))


def silhouette(x, y, s, col='#05080f'):
    return G(x, y, s, f'<circle cy="-62" r="13" fill="{col}"/><path d="M-22,-46 L22,-46 L28,10 L16,10 L12,80 L-12,80 L-16,10 L-28,10Z" fill="{col}"/>')


def scenes():
    W = 720
    # --- Luffy
    d = rad('sk', [(0, '#fff', 1), (.6, '#bcd9f2', 1), (1, '#4f86bd', 1)])
    rays = ''.join(f'<polygon points="360,140 {360+700*math.cos(math.radians(a-4)):.0f},{140+700*math.sin(math.radians(a-4)):.0f} {360+700*math.cos(math.radians(a+4)):.0f},{140+700*math.sin(math.radians(a+4)):.0f}" fill="#fff" opacity=".4"/>' for a in range(0, 360, 24))
    scene('luffy-gear5-awakening', 'GEAR 5 AWAKENING', f'<rect width="{W}" height="320" fill="url(#sk)"/><g><animateTransform attributeName="transform" type="rotate" from="0 360 140" to="360 360 140" dur="50s" repeatCount="indefinite"/>{rays}</g>'
          + cloud(-200, 60, 1.6, '#fff', .8, 1000, 60) + cloud(-60, 230, 1.8, '#fff', .85, 1000, 80, -30) + bolt(90, 30, 1.6) + bolt(590, 20, 1.5) + f'<circle cx="360" cy="140" r="80" fill="#fff" stroke="{GOLD}" stroke-width="4"/>' + e_hat(360, 78, 1.0) + sparkle(210, 120, 14, '#fff') + sparkle(520, 180, 12, '#fff', 2.6, -1), d, GOLD)
    d = rad('sk', [(0, '#fff3b8', 1), (1, '#f2b632', 1)])
    scene('luffy-joyful-grin', 'THE JOYFUL GRIN', f'<rect width="{W}" height="320" fill="url(#sk)"/>' + ''.join(f'<circle cx="{120+i*120}" cy="{60+(i%2)*190}" r="{14+i%3*6}" fill="#fff" opacity=".4"><animate attributeName="cy" values="{60+(i%2)*190};{40+(i%2)*190};{60+(i%2)*190}" dur="{2+i*.3}s" repeatCount="indefinite"/></circle>' for i in range(5))
          + '<path d="M250,150 Q290,100 330,150 M390,150 Q430,100 470,150" stroke="#1b2433" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M240,190 Q360,330 480,190 Q360,214 240,190Z" fill="#1b2433"/><path d="M270,226 Q360,290 450,226 Q360,244 270,226Z" fill="#d73a2f"/>' + e_hat(360, 70, .9), d, '#fff3b8')
    d = lin('sk', [(0, '#1d3557'), (.55, '#e07a4a'), (1, '#f2b632')])
    scene('luffy-captain-stands', 'THE CAPTAIN STANDS TALL', f'<rect width="{W}" height="320" fill="url(#sk)"/><circle cx="520" cy="170" r="70" fill="#ffe9a8"/>' + wave(W, 222, 100, 7, 160, '#0b2a4a', 1, 10) + '<path d="M-10,220 L420,220 L380,262 L-10,262Z" fill="#2b1a0c"/>'
          + silhouette(180, 150, 1.1) + e_hat(180, 71, .38, '#05080f') + '<path d="M130,120 L100,140 M230,120 L260,140" stroke="#05080f" stroke-width="9" stroke-linecap="round"/>' + '<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="3s" repeatCount="indefinite"/><path d="M300,60 L300,150" stroke="#05080f" stroke-width="3"/><path d="M300,60 L350,70 L300,82Z" fill="#05080f"/></g>', d, GOLD)
    d = rad('bg', [(0, '#7a1912', 1), (1, '#14060a', 1)])
    scene('luffy-determination', 'A CAPTAIN WILL NOT BACK DOWN', '<rect width="720" height="320" fill="url(#bg)"/>' + ''.join(f'<circle cx="360" cy="150" r="{40+i*45}" fill="none" stroke="{RED}" stroke-width="3" opacity=".6"><animate attributeName="r" values="{40+i*45};{70+i*45};{40+i*45}" dur="{2+i*.5}s" repeatCount="indefinite"/><animate attributeName="opacity" values=".8;0;.8" dur="{2+i*.5}s" repeatCount="indefinite"/></circle>' for i in range(5)) + e_hat(360, 150, 1.5) + sparkle(200, 80, 10, '#ffb4a8') + sparkle(530, 220, 12, '#ffb4a8', 2.4, -1), d, RED)
    # --- Zoro
    d = lin('bg', [(0, '#03070f'), (1, '#0b1f12')]) + rad('mn', [(0, '#e8fff0', 1), (1, '#e8fff0', 0)])
    scene('zoro-nothing-happened', 'NOTHING HAPPENED.', '<rect width="720" height="320" fill="url(#bg)"/><circle cx="560" cy="80" r="90" fill="url(#mn)" opacity=".5"/><circle cx="560" cy="80" r="34" fill="#e8fff0"/>' + stars(720, 140, 25, 31, '#bff5c6')
          + ''.join(f'<path d="M{80+i*90},{250-i*10} L{200+i*90},{60+i*10}" stroke="#bff5c6" stroke-width="{2+i%2}" opacity=".35"/>' for i in range(5)) + silhouette(250, 170, 1.15, '#020504') + katana(250, 176, 30, 1.1, P['zoro'], 110) + katana(250, 176, -28, 1.0, P['zoro'], 90) + wave(720, 262, 60, 5, 120, '#0a2414', 1, 9), d, P['zoro'])
    d = rad('bg', [(0, '#12351d', 1), (1, '#03070f', 1)])
    scene('zoro-three-sword-style', 'THREE-SWORD STYLE', '<rect width="720" height="320" fill="url(#bg)"/>' + ''.join(f'<circle cx="360" cy="165" r="{70+i*40}" fill="none" stroke="{P["zoro"]}" stroke-width="2" opacity=".5"><animate attributeName="opacity" values=".7;.1;.7" dur="{2.5+i*.6}s" repeatCount="indefinite"/></circle>' for i in range(4)) + e_swords(360, 170, 1.6, '#7be08a') + sparkle(150, 90, 12, '#bff5c6') + sparkle(580, 230, 12, '#bff5c6', 2.7, -1), d, P['zoro'])
    d = lin('bg', [(0, '#12041f'), (1, '#04140b')])
    scene('zoro-king-of-hell', 'KING OF HELL', '<rect width="720" height="320" fill="url(#bg)"/>' + f'<circle cx="360" cy="150" r="170" fill="{P["zoro"]}" opacity=".16" filter="url(#blur)"><animate attributeName="opacity" values=".1;.3;.1" dur="3s" repeatCount="indefinite"/></circle>'
          + '<path d="M270,140 Q250,60 300,30 Q290,90 320,120Z M450,140 Q470,60 420,30 Q430,90 400,120Z" fill="#7be08a" opacity=".85"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="22" ry="9" fill="#7be08a"><animate attributeName="opacity" values="1;.4;1" dur="2s" begin="{i*.3}s" repeatCount="indefinite"/></ellipse><ellipse cx="{x}" cy="{y}" rx="8" ry="6" fill="#031008"/>' for i, (x, y) in enumerate([(310, 150), (410, 150), (360, 108)]))
          + '<path d="M290,200 Q360,250 430,200" stroke="#7be08a" stroke-width="5" fill="none" stroke-dasharray="9 7"/>' + katana(150, 270, 40, .9, '#7be08a', 90) + katana(570, 270, -40, .9, '#7be08a', 90), d, '#7be08a')
    d = lin('bg', [(0, '#050b07'), (1, '#0f2a18')])
    scene('zoro-serious-gaze', 'THE SWORDSMAN\u2019S GAZE', '<rect width="720" height="320" fill="url(#bg)"/>' + f'<path d="M170,140 Q360,50 550,140 Q360,230 170,140Z" fill="#e9f2ea" stroke="#05080f" stroke-width="5"/><circle cx="360" cy="140" r="52" fill="{P["zoro"]}"/><circle cx="360" cy="140" r="26" fill="#03100a"/><circle cx="344" cy="124" r="9" fill="#fff"/>'
          + '<path d="M300,40 L420,240" stroke="#05080f" stroke-width="7"/><path d="M300,40 L420,240" stroke="#bff5c6" stroke-width="1.5" stroke-dasharray="8 6" opacity=".8"/>' + sparkle(180, 70, 12, '#bff5c6') + sparkle(560, 230, 14, '#bff5c6', 2.4, -1) + '<path d="M130,120 Q360,10 590,120" stroke="#05080f" stroke-width="12" fill="none" opacity=".7"/>', d, P['zoro'])
    # --- Sanji
    d = rad('bg', [(0, '#5a1308', 1), (1, '#0a0405', 1)])
    scene('sanji-diable-jambe', 'DIABLE JAMBE', '<rect width="720" height="320" fill="url(#bg)"/>' + '<circle cx="360" cy="260" r="200" fill="#ff7a1a" opacity=".22" filter="url(#blur)"/>' + e_flame(360, 270, 1.35, '#c2260c', '#ff7a1a', '#ffe58a', 1.3) + e_flame(220, 275, .7, '#c2260c', '#ff7a1a', '#ffe58a', 1.1) + e_flame(500, 275, .75, '#c2260c', '#ff7a1a', '#ffe58a', 1.5)
          + '<path d="M60,70 Q360,-40 660,90" stroke="#ffb35c" stroke-width="4" fill="none" stroke-dasharray="16 10"><animate attributeName="stroke-dashoffset" values="0;-52" dur="1.4s" repeatCount="indefinite"/></path>' + sparkle(180, 90, 10, '#ffe58a') + sparkle(560, 70, 12, '#ffe58a', 2.2, -.8), d, '#ff7a1a')
    d = rad('bg', [(0, '#0d2d57', 1), (1, '#03070f', 1)])
    scene('sanji-ifrit-jambe', 'IFRIT JAMBE', '<rect width="720" height="320" fill="url(#bg)"/>' + f'<circle cx="360" cy="260" r="220" fill="{P["flame"]}" opacity=".25" filter="url(#blur)"/>' + e_flame(360, 272, 1.6) + e_flame(200, 278, .8, dur=1.2) + e_flame(525, 278, .85, dur=1.8)
          + ''.join(sparkle(x, y, r, '#d6f0ff', 2 + i % 3, -i * .5) for i, (x, y, r) in enumerate([(130, 80, 10), (600, 60, 14), (660, 190, 10), (80, 200, 12), (300, 50, 9)])), d, P['flame'])
    d = lin('bg', [(0, '#03060c'), (1, '#0b2748')])
    scene('sanji-blue-flame-battle', 'BLUE FLAME BATTLE', '<rect width="720" height="320" fill="url(#bg)"/>' + stars(720, 150, 25, 17, '#bfe3ff') + ''.join(f'<path d="M{40+i*10},{250-i*30} Q360,{-40+i*40} {690-i*10},{240-i*20}" stroke="{P["flame"]}" stroke-width="{4-i}" fill="none" opacity="{.8-i*.2}" stroke-dasharray="18 12"><animate attributeName="stroke-dashoffset" values="0;-60" dur="{1.2+i*.3}s" repeatCount="indefinite"/></path>' for i in range(3))
          + silhouette(200, 190, 1.0, '#02050a') + e_flame(330, 255, .8, dur=1.2) + e_flame(560, 262, 1.0, dur=1.5) + wave(720, 262, 60, 5, 120, '#06182c', 1, 8), d, P['flame'])
    d = lin('bg', [(0, '#050a14'), (1, '#10233d')])
    scene('sanji-cook-resolve', 'A COOK\u2019S RESOLVE', '<rect width="720" height="320" fill="url(#bg)"/>' + ''.join(f'<line x1="{x}" y1="0" x2="{x-30}" y2="320" stroke="#8fb5dd" stroke-width="1.2" opacity=".25"><animate attributeName="opacity" values=".1;.4;.1" dur="{1.2+i%3*.4}s" repeatCount="indefinite"/></line>' for i, x in enumerate(range(40, 760, 36)))
          + '<rect x="270" y="150" width="180" height="70" rx="10" fill="#1e2a3a" stroke="#8fb5dd" stroke-width="3"/><rect x="255" y="140" width="210" height="14" rx="7" fill="#2b3b52"/>' + ''.join(f'<path d="M{310+i*50},132 q-12,-22 0,-44 q12,-22 0,-44" stroke="#cfe6fb" stroke-width="4" fill="none" opacity=".6" stroke-linecap="round"><animate attributeName="opacity" values=".2;.7;.2" dur="{2+i*.4}s" repeatCount="indefinite"/></path>' for i in range(3))
          + e_flame(360, 240, .5, dur=1.2) + e_fork(120, 150, .8, '#cfe6fb') + e_fork(600, 150, .8, '#cfe6fb'), d, P['flame'])
    # --- Crew
    d = lin('sk', [(0, '#1d3557'), (.6, '#e07a4a'), (1, '#f2b632')])
    scene('crew-aboard-sunny', 'ABOARD THE THOUSAND SUNNY', '<rect width="720" height="320" fill="url(#sk)"/>' + stars(720, 80, 14, 5) + '<circle cx="580" cy="190" r="56" fill="#ffe9a8"/>' + wave(720, 214, 110, 7, 150, '#0b2a4a', .9, 9) + ship(330, 228, .85) + wave(720, 236, 90, 9, 200, '#06182c', 1, 11, True), d, GOLD)
    d = lin('sk', [(0, '#06182c'), (1, '#1d4a74')])
    scene('crew-reunion', 'THE CREW REUNITES', '<rect width="720" height="320" fill="url(#sk)"/>' + stars(720, 150, 30, 9) + ''.join(
        f'<path d="M360,172 L{360+190*math.cos(math.radians(180+i*20)):.0f},{172+135*math.sin(math.radians(180+i*20)):.0f}" stroke="{c[4]}" stroke-width="1.5" opacity=".35"/><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="{3+i%3}s" begin="-{i*.3}s" repeatCount="indefinite"/><circle cx="{360+190*math.cos(math.radians(180+i*20)):.0f}" cy="{172+135*math.sin(math.radians(180+i*20)):.0f}" r="30" fill="#060f1d" stroke="{c[4]}" stroke-width="3"/>{c[3](360+190*math.cos(math.radians(180+i*20)), 172+135*math.sin(math.radians(180+i*20))-1, .27)}</g>'
        for i, c in enumerate(CREW)) + f'<circle cx="360" cy="172" r="34" fill="{GOLD}" opacity=".9"><animate attributeName="r" values="30;38;30" dur="3s" repeatCount="indefinite"/></circle>' + e_hat(360, 176, .38), d, GOLD)
    d = lin('sk', [(0, '#03070f'), (1, '#16365c')])
    scene('crew-epic-moment', 'AN EPIC STRAW HAT MOMENT', '<rect width="720" height="320" fill="url(#sk)"/>' + bolt(110, 10, 1.4) + bolt(560, 0, 1.6) + ''.join(
        f'<rect x="{50+i*64}" y="{110+(i%2)*20}" width="3" height="150" fill="{c[4]}"/><path d="M{53+i*64},{112+(i%2)*20} l44,10 l-44,12z" fill="{c[4]}"><animate attributeName="d" dur="1.8s" begin="-{i*.2}s" repeatCount="indefinite" values="M{53+i*64},{112+(i%2)*20} l44,10 l-44,12z;M{53+i*64},{112+(i%2)*20} l36,14 l-36,8z;M{53+i*64},{112+(i%2)*20} l44,10 l-44,12z"/></path>' for i, c in enumerate(CREW))
          + wave(720, 250, 80, 7, 140, '#06182c', 1, 8) + e_hat(360, 70, .6), d, GOLD)
    d = lin('bg', [(0, '#e6d3a8'), (1, '#c9ae7c')])
    pts = [(70, 220), (190, 120), (320, 210), (450, 100), (570, 190), (650, 90)]
    path = 'M' + ' L'.join(f'{x},{y}' for x, y in pts)
    scene('crew-grand-line-journey', 'ACROSS THE GRAND LINE', '<rect width="720" height="320" fill="url(#bg)"/>' + compass(640, 240, 38, K, .7) + f'<path d="{path}" stroke="{RED}" stroke-width="3.5" fill="none" stroke-dasharray="10 8"><animate attributeName="stroke-dashoffset" values="0;-36" dur="1.5s" repeatCount="indefinite"/></path>'
          + ''.join(f'<circle cx="{x}" cy="{y}" r="11" fill="{INK}" stroke="{GOLD}" stroke-width="3"/>' for x, y in pts) + f'<g><animateMotion dur="14s" repeatCount="indefinite" path="{path}"/>{ship(0, 6, .1, False)}</g>' + wave(720, 262, 60, 4, 100, '#7a5a35', .2, 8), d, RED)


# ================================================================ MAP + NAV
ISLES = [
    ('Captain\u2019s Domain', 'captains-domain', 100, 450, RED, 'hat'), ('Zoro\u2019s Swordsmanship', 'zoros-swordsmanship', 230, 270, P['zoro'], 'swords'),
    ('Sanji\u2019s Kitchen', 'sanjis-kitchen', 380, 430, P['flame'], 'flame'), ('Devil Fruit Collection', 'devil-fruit-collection', 520, 250, '#9a6ad8', 'fruit'),
    ('Pirate Missions', 'pirate-missions', 650, 430, '#2b7fd1', 'fork'), ('Bounty Board', 'bounty-board', 770, 240, GOLD, 'skull'),
    ('Crew Gallery', 'crew-gallery', 880, 410, '#f28c28', 'hat'), ('Contact', 'contact', 935, 175, '#c9a23a', 'chest'),
]


def grand_map():
    W, H = 1000, 600
    defs = (lin('pp', [(0, '#ead9b0'), (1, '#c9ae7c')]) + rad('vg', [(.55, '#000', 0), (1, '#3a2410', .6)]) + rad('cg', [(0, GOLD, .5), (1, GOLD, 0)])
            + '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".015 .03" numOctaves="3" seed="11" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="12"/></filter>')
    b = f'<rect width="{W}" height="{H}" fill="#03070f"/><rect x="18" y="18" width="{W-36}" height="{H-36}" fill="url(#pp)" filter="url(#rough)"/><rect x="18" y="18" width="{W-36}" height="{H-36}" fill="url(#vg)" filter="url(#rough)"/>'
    b += ''.join(f'<line x1="{x}" y1="40" x2="{x}" y2="{H-40}" stroke="{K}" stroke-opacity=".12" stroke-dasharray="3 7"/>' for x in range(100, W, 100)) + ''.join(f'<line x1="40" y1="{y}" x2="{W-40}" y2="{y}" stroke="{K}" stroke-opacity=".12" stroke-dasharray="3 7"/>' for y in range(100, H, 100))
    b += wave(W, 520, 80, 5, 90, K, .13, 10) + wave(W, 545, 70, 4, 70, K, .1, 7, True)
    b += text(500, 80, 'THE GRAND LINE', 40, INK, 'middle', spacing=12, tl=520) + text(500, 106, 'A DEVELOPER\u2019S TREASURE MAP \u2014 FOLLOW THE ROUTE', 13, K, 'middle', spacing=5, tl=520, weight='normal')
    b += compass(110, 150, 50, INK, .7)
    # sea creature outlines
    b += f'<path d="M300,540 q20,-40 50,-10 q30,-40 60,0" stroke="{K}" stroke-opacity=".35" stroke-width="3" fill="none"/>'
    p = [(x, y) for _, _, x, y, _, _ in ISLES]
    d = f'M{p[0][0]},{p[0][1]} L{(p[0][0]+p[1][0])/2},{(p[0][1]+p[1][1])/2}'
    for i in range(1, len(p) - 1):
        d += f' Q{p[i][0]},{p[i][1]} {(p[i][0]+p[i+1][0])/2},{(p[i][1]+p[i+1][1])/2}'
    d += f' L{p[-1][0]},{p[-1][1]}'
    b += f'<path d="{d}" stroke="{RED}" stroke-width="4" fill="none" stroke-dasharray="12 9" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="0;-42" dur="1.6s" repeatCount="indefinite"/></path>'
    for i, (nm, aid, x, y, col, mk) in enumerate(ISLES):
        b += (f'<ellipse cx="{x}" cy="{y+14}" rx="60" ry="17" fill="#e8d6a8" stroke="{K}" stroke-width="2"/><path d="M{x-44},{y+12} Q{x},{y-48} {x+44},{y+12}Z" fill="{col}" stroke="{INK}" stroke-width="2.4" opacity=".92"/>'
              f'<g transform="translate({x} {y-6}) scale(.3)">{motif(mk, 0, 0, 1)}</g>'
              f'<circle cx="{x+50}" cy="{y-30}" r="14" fill="{INK}" stroke="{GOLD}" stroke-width="2.5"/>' + text(x + 50, y - 24.5, str(i + 1), 15, GOLD, 'middle')
              + text(x, y + 52, nm, 15.5, '#ead9b0', 'middle', extra='stroke="#ead9b0" stroke-width="4" stroke-linejoin="round"') + text(x, y + 52, nm, 15.5, INK, 'middle'))
    b += f'<g><animateMotion dur="26s" repeatCount="indefinite" path="{d}"/>{ship(0, 4, .16, False)}</g>'
    b += f'<g transform="translate(70 262)"><path d="M-16,-16 l32,32 M16,-16 l-32,32" stroke="{RED}" stroke-width="8" stroke-linecap="round"/></g>' if False else ''
    write('assets/grand-line-map/grand-line-map.svg', svg(W, H, b, 'The Grand Line treasure map', 'Parchment map with an animated dotted route through eight islands: ' + ', '.join(f'{i+1} {n[0]}' for i, n in enumerate(ISLES)), defs))
    for i, (nm, aid, x, y, col, mk) in enumerate(ISLES):
        w, h = 240, 116
        dd = lin('pp', [(0, '#ead9b0'), (1, '#c9ae7c')]) + '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter>'
        t = (f'<rect x="5" y="5" width="{w-10}" height="{h-10}" fill="url(#pp)" filter="url(#rough)"/><rect x="13" y="13" width="{w-26}" height="{h-26}" fill="none" stroke="{K}" stroke-dasharray="3 5"/>'
             f'<circle cx="46" cy="58" r="30" fill="#07111f" stroke="{col}" stroke-width="3.5"/><g transform="translate(46 58) scale(.3)">{motif(mk, 0, 0, 1) if mk != "chest" else chest(0, 0, 1.1)}</g>'
             + text(92, 46, f'ISLE {i+1}', 11, K, spacing=3, weight='normal'))
        for j, ln in enumerate(wrap(nm.upper(), 13)):
            t += text(92, 72 + j * 20, ln, min(15, round(130 / (len(ln) * .72), 1)), INK, spacing=0)
        t += f'<circle cx="214" cy="30" r="6" fill="{RED}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
        write(f'assets/grand-line-map/nav-{i+1}-{aid}.svg', svg(w, h, t, f'Sail to {nm}', f'Navigation tile for {nm}', dd + rad('cg', [(0, GOLD, .5), (1, GOLD, 0)])))


# ================================================================ OTHER
def treasure_and_farewell():
    W, H = 1000, 380
    defs = rad('cg', [(0, GOLD, .55), (1, GOLD, 0)]) + lin('bg', [(0, '#03070f'), (1, '#14100a')])
    b = f'<rect width="{W}" height="{H}" fill="url(#bg)"/>' + ''.join(f'<polygon points="500,230 {500+700*math.cos(math.radians(a-3)):.0f},{230+700*math.sin(math.radians(a-3)):.0f} {500+700*math.cos(math.radians(a+3)):.0f},{230+700*math.sin(math.radians(a+3)):.0f}" fill="{GOLD}" opacity=".07"/>' for a in range(-170, -10, 14))
    b += '<path d="M0,380 L0,120 Q120,40 230,130 L170,380Z M1000,380 L1000,110 Q890,30 790,130 L840,380Z" fill="#0a0806"/>'
    b += chest(500, 270, 1.8) + ''.join(sparkle(x, y, r, '#fff1b8', 2 + i % 3, -i * .4) for i, (x, y, r) in enumerate([(380, 150, 14), (640, 170, 16), (450, 100, 10), (560, 90, 12), (330, 260, 10), (700, 280, 12)]))
    b += ''.join(f'<circle cx="{x}" cy="{352}" r="9" fill="{GOLD}" stroke="#8a6410" stroke-width="2"/>' for x in range(380, 640, 22))
    b += text(500, 44, 'THE TREASURE ROOM', 15, GOLD, 'middle', spacing=14, tl=380)
    write('assets/banners/treasure-room.svg', svg(W, H, b, 'The Treasure Room', 'A glowing treasure chest in a dark cave with drifting sparkles.', defs))
    W, H = 1000, 340
    defs = lin('sk', [(0, '#03070f'), (.45, '#1d4a74'), (.75, '#e0a266'), (1, '#f2b632')]) + rad('sun', [(0, '#fff0b0', 1), (.4, GOLD, .5), (1, GOLD, 0)])
    b = (f'<rect width="{W}" height="{H}" fill="url(#sk)"/>' + stars(W, 150, 40, 41) + '<circle cx="500" cy="250" r="260" fill="url(#sun)"/><circle cx="500" cy="250" r="52" fill="#ffe9a8"/>'
         + cloud(-250, 70, 1.4, C, .14, 1500, 110) + cloud(-100, 170, 1.0, C, .12, 1500, 90, -40)
         + wave(W, 246, 100, 6, 140, '#1d5f92', .8, 12) + ship(500, 262, 1.15) + wave(W, 262, 90, 9, 180, '#0c3a62', .96, 9) + wave(W, 292, 60, 10, 230, '#06182c', 1, 12, True))
    write('assets/banners/sunny-farewell.svg', svg(W, H, b, 'Thousand Sunny sailing into the sunset', 'The Thousand Sunny sails toward a golden sunset across calm waves.', defs))


def snake_placeholder(dark):
    bg = '#0b1626' if dark else '#ead9b0'
    fg = C if dark else INK
    b = (f'<rect width="880" height="190" rx="12" fill="{bg}"/><rect x="4" y="4" width="872" height="182" rx="10" fill="none" stroke="{GOLD}" stroke-dasharray="6 6"/>'
         + wave(880, 120, 70, 5, 110, P['flame'] if dark else K, .25, 8)
         + text(440, 84, 'THE VOYAGE LOG IS AWAITING ITS FIRST ENTRY', 20, fg, 'middle', spacing=3, tl=620)
         + text(440, 112, 'Run the \u201cVoyage Log \u2013 Contribution Snake\u201d workflow once and the snake takes its place here.', 13.5, GOLD if dark else K, 'middle', weight='normal'))
    write(f'assets/generated/snake{"-dark" if dark else ""}.svg', svg(880, 190, b, 'Contribution snake placeholder', 'Placeholder replaced by the generated contribution snake after the first workflow run.'))


def icons():
    write('assets/icons/btn-github.svg', button('GITHUB', C, GH))
    write('assets/icons/btn-linkedin.svg', button('LINKEDIN', '#4aa3ff', LI))


def main():
    write('assets/hero/hero.svg', hero())
    write('assets/hero/scroll-invite.svg', scroll_invite())
    write('assets/hero/jolly-roger-flag.svg', flag_svg())
    icons()
    for args in [('captain', "THE CAPTAIN'S DOMAIN", 'LUFFY \u00b7 GEAR 5 \u00b7 NIKA', RED, 'hat', '#2a0c0c'),
                 ('zoro', 'THE THREE-SWORD TECHNIQUE', 'ZORO \u00b7 SKILLS', P['zoro'], 'swords', '#0a2414'),
                 ('sanji', 'THE BLUE FLAME KITCHEN', 'SANJI \u00b7 PROJECTS', P['flame'], 'flame', '#0a1f3a'),
                 ('fruits', 'THE DEVIL FRUIT COLLECTION', 'TECHNOLOGIES', '#9a6ad8', 'fruit', '#1b1033'),
                 ('crew', 'THE STRAW HAT CREW', 'CHARACTER GALLERY', GOLD, 'jolly', '#14243a'),
                 ('scenes', 'ICONIC MOMENTS', 'SPECIAL SCENES', '#f28c28', 'compass', '#2a1a0a'),
                 ('bounty', 'THE BOUNTY BOARD', 'GITHUB STATISTICS', GOLD, 'skull', '#2a1f08'),
                 ('map', 'THE GRAND LINE MAP', 'NAVIGATION', RED, 'compass', '#0b2a4a'),
                 ('voyage', 'THE VOYAGE LOG', 'CONTRIBUTION SNAKE', P['flame'], 'ship', '#0b2a4a')]:
        banner(*args)
    for n, c in [('green', P['zoro']), ('blue', P['flame'])]:
        divider(f'wave-{n}', c)
    gear5(); zoro_art(); sanji_art()
    skillcard('frontend', 'I', 'FRONTEND', 'WADO \u00b7 THE FIRST BLADE', ['HTML', 'CSS', 'JavaScript', 'React'], '#7be08a', 'Interfaces that feel crisp, clear and alive.')
    skillcard('backend', 'II', 'BACKEND', 'SANDAI KITETSU \u00b7 THE HEAVY BLADE', ['Node.js', 'Express.js', 'MySQL'], '#3f9f4e', 'Servers, APIs and data that hold the ship together.')
    skillcard('ai-data-science', 'III', 'AI & DATA', 'ENMA \u00b7 THE HIDDEN BLADE', ['Python', 'Machine Learning', 'Artificial Intelligence'], '#2fb39a', 'Learning from data and building smarter software.')
    missions = [
        ('event-manager', '01', 'Smart Event Manager', 'Event management web app with a custom front end and an Express + Mongoose backend (package name: smart-event-manager, \u201cfuturistic UI and MongoDB backend\u201d).', ['JavaScript', 'Node.js', 'Express.js', 'MongoDB', 'Mongoose', 'HTML', 'CSS'], 'final-2025', '', P['flame']),
        ('student-analysis', '02', 'Student Analysis System', 'Browser-based student analysis project built with plain HTML, CSS and JavaScript. The repository includes screenshots and a demo video.', ['HTML', 'CSS', 'JavaScript'], 'student-analysis-system', '', '#4fc3ff'),
        ('civictrack', '03', 'CivicTrack', 'Community issue-reporting system that bridges citizens and authorities for transparent civic issue resolution. Architecture and API design are documented in the README.', ['React 18', 'Vite', 'React Router', 'Firebase', 'Zod', 'React Query'], 'CivicTrack', '', '#2f9ac6'),
        ('linkpulse', '04', 'LinkPulse', 'URL shortener and analytics platform: custom short links, click tracking, link analytics, QR codes, user authentication and an admin dashboard.', ['Node.js', 'Express.js', 'MongoDB', 'EJS', 'Bootstrap', 'Chart.js'], 'LinkPulse', '', '#5aa9ff'),
        ('bookmark-manager', '05', 'Bookmark Manager Extension', 'Chrome extension to save, organize and search bookmarks with folders, tags, a right-click menu, instant search and notifications.', ['JavaScript', 'HTML', 'CSS', 'Chrome Storage'], 'bookmark_manager_extension-', '', '#3aa7ff'),
        ('ai-chatbot', '06', 'AI Chatbot (Fork)', 'Fork of Vercel\u2019s open-source Next.js AI chatbot template, built with the App Router, AI SDK, shadcn/ui and NextAuth. Forked, not originally authored.', ['Next.js', 'TypeScript', 'AI SDK', 'Tailwind CSS'], 'ai-chatbot', 'FORK', '#7aa8ff'),
    ]
    for m in missions:
        mission(*m)
    for c in CREW:
        crew_card(c)
    crew_lineup()
    for f in FRUITS:
        fruit_card(f)
    scenes()
    grand_map()
    treasure_and_farewell()
    snake_placeholder(False); snake_placeholder(True)
    print('assets built')


if __name__ == '__main__':
    main()
