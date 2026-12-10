"""Writes assets/hero.svg: animated Midnight Ghost banner for the GitHub profile README.
GitHub shows README SVGs through <img>, so no web fonts or scripts: system font stacks and SMIL only."""
import os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG, DEEP, INK, LILAC, MOON, MUTE = '#12102a', '#0b0a1c', '#ecebf7', '#9d8cff', '#f2dfa4', '#a9a6c9'
W, H = 1280, 400
SERIF = "Georgia,'Times New Roman',serif"
SANS = "'Segoe UI',-apple-system,Helvetica,Arial,sans-serif"


def stars(n, seed):
    r = random.Random(seed)
    out = []
    for i in range(n):
        x, y, rad = r.random() * W, r.random() * 250, r.random() * 1.4 + .5
        o = r.random() * .5 + .3
        anim = ''
        if i % 4 == 0:
            d = r.uniform(2.5, 6)
            anim = f'<animate attributeName="opacity" values="{o:.2f};.1;{o:.2f}" dur="{d:.1f}s" repeatCount="indefinite"/>'
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad:.1f}" fill="{INK}" opacity="{o:.2f}">{anim}</circle>')
    return ''.join(out)


def skyline(base, seed, hmin, hmax, fill, lit):
    r = random.Random(seed)
    out, x = [], -10
    while x < W:
        w, h = r.uniform(40, 110), r.uniform(hmin, hmax)
        out.append(f'<rect x="{x:.0f}" y="{base-h:.0f}" width="{w:.0f}" height="{h+60:.0f}" fill="{fill}"/>')
        wy = base - h + 14
        while lit and wy < base - 10:
            wx = x + 8
            while wx < x + w - 12:
                if r.random() < lit:
                    out.append(f'<rect x="{wx:.0f}" y="{wy:.0f}" width="6" height="9" fill="{MOON}" opacity="{r.uniform(.4,.9):.2f}"/>')
                wx += 14
            wy += 22
        x += w + r.uniform(2, 10)
    return ''.join(out)


def rider():
    """Ghost on a bicycle in a 200x200 box, facing right, wheels touch y=178 (same mark as the brand kit)."""
    f = f'fill="none" stroke="{LILAC}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
    spin = '<animateTransform attributeName="transform" type="rotate" from="0 {c} 150" to="360 {c} 150" dur="1.2s" repeatCount="indefinite"/>'
    s = [f'<path d="M146 99 L260 120 L260 175 Z" fill="{MOON}" opacity=".14"><animate attributeName="opacity" values=".14;.22;.14" dur="3s" repeatCount="indefinite"/></path>',
         '<ellipse cx="105" cy="180" rx="72" ry="5" fill="#000" opacity=".3"/>']
    for c in (58, 152):
        s.append(f'<circle cx="{c}" cy="150" r="28" fill="none" stroke="{LILAC}" stroke-width="6"/>'
                 f'<g><path d="M{c} 124 V176 M{c-26} 150 H{c+26}" stroke="{LILAC}" stroke-width="1.6" opacity=".55"/>{spin.format(c=c)}</g>'
                 f'<circle cx="{c}" cy="150" r="4.5" fill="{MOON}"/>')
    s.append(f'<path d="M58 150 L102 150 L88 106 Z M88 106 L140 108 L102 150 M140 108 L152 150" {f}/><path d="M140 108 L136 96 L148 93" {f}/>')
    s.append(f'<path d="M80 103 L96 103" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><circle cx="146" cy="98" r="3.5" fill="{MOON}"/>')
    ghost = (f'<path d="M73 64 A26 26 0 0 1 125 60 C127 80 119 95 104 102 L94 104 Q84 110 75 103 Q66 96 56 103 Q46 109 36 97 C50 92 64 86 73 64 Z" fill="{INK}"/>'
             f'<path d="M99 35 A26 26 0 0 1 125 60 C127 80 119 95 104 102 L98 103 C112 92 118 78 116 60 A24 24 0 0 0 99 35 Z" fill="#c9c6ea" opacity=".6"/>'
             f'<path d="M114 84 Q128 88 138 96" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
             f'<ellipse cx="103" cy="60" rx="3.8" ry="6.5" fill="{BG}"><animate attributeName="ry" values="6.5;6.5;.6;6.5" keyTimes="0;.92;.96;1" dur="5s" repeatCount="indefinite"/></ellipse>'
             f'<ellipse cx="116" cy="60" rx="3.8" ry="6.5" fill="{BG}"><animate attributeName="ry" values="6.5;6.5;.6;6.5" keyTimes="0;.92;.96;1" dur="5s" repeatCount="indefinite"/></ellipse>')
    s.append(f'<g>{ghost}<animateTransform attributeName="transform" type="translate" values="0 0;0 -2.5;0 0" dur="1.2s" repeatCount="indefinite"/></g>')
    s.append(f'<g stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".4"><path d="M14 80 H34"/><path d="M8 92 H26"/><path d="M18 104 H32"/>'
             '<animateTransform attributeName="transform" type="translate" values="0 0;-8 0;0 0" dur=".8s" repeatCount="indefinite"/></g>')
    return ''.join(s)


GROUND = 352
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Midnight Ghost · AI Workflow Designer">
<defs>
<radialGradient id="sky" cx=".78" cy=".2" r=".95"><stop offset="0" stop-color="#2a2463"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="{DEEP}"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{LILAC}" stop-opacity=".32"/><stop offset="1" stop-color="{LILAC}" stop-opacity="0"/></radialGradient>
<mask id="cm"><rect x="1000" y="0" width="260" height="200" fill="#fff"/><circle cx="1143" cy="77" r="40" fill="#000"/></mask>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars(110, 7)}
<circle cx="1126" cy="92" r="100" fill="url(#glow)"><animate attributeName="r" values="92;108;92" dur="6s" repeatCount="indefinite"/></circle>
<circle cx="1126" cy="92" r="46" fill="{LILAC}" mask="url(#cm)"/>
<path d="M1190 52l2.6 6.4 6.4 2.6-6.4 2.6-2.6 6.4-2.6-6.4-6.4-2.6 6.4-2.6z" fill="{MOON}"><animate attributeName="opacity" values="1;.3;1" dur="3s" repeatCount="indefinite"/></path>
<g opacity=".9">{skyline(GROUND, 3, 50, 150, '#1b1840', .12)}</g>
{skyline(GROUND, 11, 20, 70, '#15123a', .05)}
<rect y="{GROUND}" width="{W}" height="{H-GROUND}" fill="{DEEP}"/>
<path d="M40 {GROUND+22} C 360 {GROUND+2}, 700 {GROUND+40}, 1240 {GROUND+20}" fill="none" stroke="{LILAC}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 14" opacity=".8">
<animate attributeName="stroke-dashoffset" values="0;-30" dur="1s" repeatCount="indefinite"/></path>
<circle cx="40" cy="{GROUND+22}" r="8" fill="none" stroke="{INK}" stroke-width="3"/>
<text x="56" y="{GROUND+39}" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="2" fill="{MUTE}">C · C++</text>
<circle cx="1240" cy="{GROUND+20}" r="9" fill="{MOON}"/>
<text x="1222" y="{GROUND+39}" text-anchor="end" font-family="{SANS}" font-size="13" font-weight="700" letter-spacing="2" fill="{MOON}">AI AGENTS</text>
<g transform="translate(860,{GROUND-178*1.12:.0f}) scale(1.12)">{rider()}</g>
<text x="64" y="96" font-family="{SANS}" font-size="15" font-weight="700" letter-spacing="5" fill="{LILAC}">RIDE 001 · BALADE 001</text>
<text x="60" y="176" font-family="{SERIF}" font-size="78" font-weight="700" fill="{INK}">Midnight Ghost</text>
<text x="64" y="222" font-family="{SANS}" font-size="24" font-weight="600" fill="{MOON}">AI Workflow Designer · Brand Systems · Creator Ops</text>
<text x="64" y="258" font-family="{SANS}" font-size="17" fill="{MUTE}">From C++ compilers to AI agents · English &amp; Français</text>
</g>
</svg>'''

os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
open(os.path.join(ROOT, 'assets', 'hero.svg'), 'w', encoding='utf-8').write(svg)
print('hero.svg', len(svg), 'bytes')
