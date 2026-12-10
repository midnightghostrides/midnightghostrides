"""Inserts the Collaborations sections (with LIKE A KING INC.) into README.md, after Client work."""
import re
R = 'README.md'
B = lambda url, label: (f'<a href="{url}"><img alt="{label} status" src="https://img.shields.io/website?url='
                        + url.replace(':', '%3A').replace('/', '%2F') + f'&label={label}&up_message=live&up_color=9d8cff&down_message=offline&style=flat-square"></a>')
def card(img, url, name, text, label, repo=None):
    r = f' <a href="https://github.com/iboss21/{repo}"><img alt="{repo} repo" src="https://img.shields.io/badge/repo-{repo.replace("-", "--")}-12102a?style=flat-square&logo=github"></a>' if repo else ''
    return (f'<td width="50%" valign="top">\n<a href="{url}"><img src="assets/collab/{img}.jpg" alt="{name}" width="100%"></a>\n\n'
            f'<b><a href="{url}">{name}</a></b><br>\n<sub>{text}</sub><br>\n{B(url, label)}{r}\n</td>')
def table(cards):
    rows = [cards[i:i + 2] for i in range(0, len(cards), 2)]
    out = []
    for r in rows:
        if len(r) == 1: r = r + ['<td width="50%"></td>']
        out.append('<tr>\n' + '\n'.join(r) + '\n</tr>')
    return '<table>\n' + '\n'.join(out) + '\n</table>'
reges = [
    card('regescore', 'https://regescore.pro', 'RegesCore', 'The Reges platform: private AI assistants, automation and dashboards for people and businesses.', 'regescore.pro'),
    card('regescode', 'https://regescode.com', 'Reges Code', 'An AI code editor for developers, with licences and automatic updates.', 'regescode.com'),
    card('regestown', 'https://regestown.com', 'Reges Town', 'A living 3D town of AI characters, streamed live around the clock.', 'regestown.com'),
    card('regesarc', 'https://regesarc.com', 'RegesARC', 'Research: running bigger AI models on everyday 12 GB graphics cards.', 'regesarc.com', 'RegesARC'),
    card('millicent', 'https://heymillicent.com', 'Millicent', 'An AI community member for Discord servers that chats, helps and plays.', 'heymillicent.com'),
    card('mylittlebots', 'https://mylittlebots.com', 'My Little Bots', 'Custom AI bot designs.', 'mylittlebots.com'),
]
web = [
    card('animatedwebs', 'https://animatedwebs.com', 'AnimatedWebs', 'Animated, cinematic website templates, plus a Claude Code plugin with 1,200+ templates through MCP.', 'animatedwebs.com', 'animatedwebs-claude'),
    card('tamada', 'https://animatedwebs.com/demos/tamada-supra-house/index.html', 'Georgian supra house demo', 'A restaurant template: WebGL particles, menu, booking and hours.', 'live%20demo'),
    card('likeakinginc', 'https://likeakinginc.com', 'LIKE A KING INC.', 'Web development, hosting and AI for businesses: websites, online ordering, dashboards and apps.', 'likeakinginc.com'),
    card('davidio', 'https://davidio.dev', 'davidio.dev', 'A developer studio: web development and AI integrations.', 'davidio.dev'),
]
products = [
    card('readyseen', 'https://readyseen.com', 'ReadySeen', 'Patients prepare for doctor visits and book clinics online. Clinics get a ready brief and an inbox.', 'readyseen.com'),
    card('chvenia', 'https://motion.chvenia.com', 'CHVENIA', 'A Georgian clothing brand: “Georgia, worn.” The full store at chvenia.com is launching soon.', 'motion.chvenia.com'),
    card('creditfixexpert', 'https://creditfixexpert.com', 'CreditFixExpert', 'A credit-repair platform with client accounts and online payments.', 'creditfixexpert.com'),
]
sec = f'''<h2 id="collabs">🤝 Collaborations with LIKE A KING INC.</h2>

Projects from our joint work with <a href="https://github.com/iboss21">LIKE A KING INC.</a> (New York): private AI, cinematic web and products we run.

<h3 id="reges">🤖 Reges: private AI platform</h3>

A local-first AI OS whose agents ask before they send, post, pay or share anything. Runs on your own PC or your own server.

{table(reges)}

<h3 id="web">🎨 Web, design and motion</h3>

Cinematic websites, templates and the tools behind them.

{table(web)}

<h3 id="products">💼 Products</h3>

Software that is run and sold.

{table(products)}

<h2 id="video">'''
m = open(R, encoding='utf-8').read()
assert 'id="collabs"' not in m
m = m.replace('<h2 id="video">', sec, 1)
m = m.replace('· [Client work](#clients) ·', '· [Client work](#clients) · [Collaborations](#collabs) ·', 1)
m = m.replace('''    Video and AI creative''', '''    Collaborations
      Reges private AI
      Web design and motion
      Products
    Video and AI creative''', 1)
open(R, 'w', encoding='utf-8').write(m)
print('ok')
