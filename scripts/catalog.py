"""Render the public Markdown catalog using only the Python standard library."""
from pathlib import Path
from html import escape
from urllib.parse import urlparse
from collections import defaultdict
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ORDER = ['agent-skills', 'ui-ux', 'video-motion', 'audio-transcription', 'roblox', 'marketing']
CREDIT = 'Las imágenes enlazan al recurso. Las skills de un paquete comparten su portada. GitHub genera algunas vistas a partir del repositorio.'
START, END = '<!-- catalog:start -->', '<!-- catalog:end -->'
generated = {}
entries = []
sources = set()
backlinks = defaultdict(list)


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def emit(name, text):
    if name.endswith('.svg'):
        ET.fromstring(text)
    generated[name] = text.rstrip() + '\n'


def slug(s):
    ascii_name = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub('[^a-z0-9]+', '-', ascii_name.lower()).strip('-')


def region(name, block, initial):
    content = read(name)
    new = START + '\n' + block.rstrip() + '\n' + END
    if START in content:
        before, tail = content.split(START)
        _, after = tail.split(END)
        content = before + new + after
    else:
        assert initial in content, name
        content = content.replace(initial, new, 1)
    emit(name, content)


def thumbnail(topic, number):
    title = escape(topic['title'])
    names = []
    for x in topic['items']:
        name = x['name'].split(' · ')[0]
        if len(' · '.join(names + [name])) <= 32:
            names.append(name)
        if len(names) == 2:
            break
    hint = escape(' · '.join(names) or topic['items'][0]['name'][:30])
    count = len(topic['items'])
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 94">
<title>{title} · {count} fichas</title>
<rect x="1" y="1" width="430" height="92" rx="13" fill="#1D1F1A" stroke="#41453A"/>
<g transform="translate(18 24)" stroke="#141512" stroke-width="2" stroke-linejoin="round">
<path d="M0 0H18L25 6H50V44H0Z" fill="#8E9B7C"/>
<path d="M4 10H47V40H4Z" fill="#F5F2EB"/>
<path d="M0 44L6 15H56L50 44Z" fill="#C7CE92"/>
<text x="28" y="36" font-family="monospace" font-size="17" font-weight="bold" stroke="none" text-anchor="middle" fill="#141512">{number:02}</text>
</g>
<g font-family="DM Sans,Arial,sans-serif">
<text x="92" y="41" font-size="{21 if len(topic['title']) > 21 else 23}" font-weight="bold" fill="#F5F2EB">{title}</text>
<text x="92" y="67" font-size="16" fill="#C1C5B9">{hint}</text>
</g>
<path d="M388 46h21m-9-9 9 9-9 9" stroke="#C7CE92" stroke-width="2.5" stroke-linecap="round" fill="none"/>
</svg>"""


def linked_img(link, image, alt, width):
    return (f'<a href="{escape(link)}"><img src="{escape(image)}" '
            f'width="{width}" alt="{escape(alt)}"></a>')


def card(x, number, cat, path):
    name, url, image = x['name'], x['url'], x['image']
    for u in [url, image]:
        parsed = urlparse(u)
        assert parsed.scheme == 'https' and parsed.hostname and not parsed.username, u
    assert url.rstrip('/') not in sources, url
    sources.add(url.rstrip('/'))
    assert x['status'] in ('research', 'hold', 'skip', 'tested', 'archived')
    assert 24 <= x['width'] <= 410 and (ROOT/'resources'/x['note']).is_file()
    anchor = 'ficha-' + slug(name)
    assert not any(e[1] == path + '#' + anchor for e in entries), name
    entries.append((name, path + '#' + anchor, cat))
    backlinks[x['note']].append((name, path + '#' + anchor))
    preview = linked_img(url, image, f"{x['credit']} · {name}", x['width'])
    return f"""<a id="{anchor}"></a>

## {number:02} · {name}

{preview}

{x['summary']}

**Entorno** · {x['compat']}<br>
**Coste** · {x['cost']}<br>
**Licencia** · {x['license']}

<sub>{x['credit']} · <code>{x['status']}</code></sub>

[Abrir fuente ↗]({url}) · [Leer nota](../../resources/{x['note']}) · [Arriba](#en-esta-guia)
"""


def masthead(title, subtitle):
    # Share the outlined wordmark with the cover.
    wordmark = re.search(r'<svg x="34".*?</svg>', read('assets/motion/hero.svg'), re.S)[0]
    wordmark = wordmark.replace('x="34" y="10" width="158" height="54"',
                                'x="457" y="11" width="119" height="41"')
    size = min(39, 900 // max(len(title), 1))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 126">
<title>{escape(title)}</title>
<rect width="600" height="126" rx="15" fill="#1D1F1A"/>
<path d="M26 57H574" stroke="#41453A" stroke-width="2"/>
<text x="26" y="40" font-family="monospace" font-size="20" fill="#C7CE92">{escape(subtitle.upper())}</text>
<text x="24" y="103" font-family="DM Sans,Arial,sans-serif" font-weight="bold" font-size="{size}" fill="#F5F2EB">{escape(title)}</text>
{wordmark}
</svg>"""


def render(g):
    cat, title, topics = g['category'], g['title'], g['topics']
    total = sum(len(t['items']) for t in topics)
    tiles = []
    for i, t in enumerate(topics):
        stem = cat + '/' + t['slug']
        path = 'catalog/' + stem + '.md'
        svg = 'assets/catalog/' + stem + '.svg'
        emit(svg, thumbnail(t, i + 1))
        banner = 'assets/catalog/' + stem + '-title.svg'
        emit(banner, masthead(t['title'], f"{title} / {i+1:02} de {len(topics):02}"))
        header = linked_img(f'../../resources/{cat}/README.md', '../../' + banner, t['title'], 600)
        tiles.append(linked_img('../../' + path, '../../' + svg, t['title'], 385))
        nav = [f'[← {title}](../../resources/{cat}/README.md)', '[A–Z](../README.md)']
        for j, label in [(i-1, 'Anterior'), (i+1, 'Siguiente →')]:
            if 0 <= j < len(topics):
                nav.append(f"[{label}]({topics[j]['slug']}.md)")
        menu = ' · '.join(nav)
        jumps, cards = [], []
        for n, x in enumerate(t['items'], 1):
            jumps.append(f"[{x['name']}](#ficha-{slug(x['name'])})")
            cards.append(card(x, n, title, path))
        emit(path, f"""<a id="en-esta-guia"></a>

# {header}

{menu}

<details>
<summary>Ir a una de las {len(jumps)} fichas</summary>

{' · '.join(jumps)}

</details>

{chr(10).join(cards)}

---

{menu}

<sub>{CREDIT} [Criterios](../../METHOD.md#fichas-visuales)</sub>""")
    block = f"""[← Inicio](../../README.md) · [A–Z](../../catalog/README.md) · [Notas](#notas)

<img src="../../assets/motion/{cat}.svg" width="490" alt="{title}">

**{total} fichas** · Elige una carpeta para ver imágenes, requisitos, costes y fuentes.

<p align="center">
{chr(10).join(tiles)}
</p>

## Notas"""
    region(f'resources/{cat}/README.md', block,
           'Notas de research. Cotejar vigencia antes de instalar: no son pruebas de runtime.')


for cat in ORDER:
    group = json.loads(read('catalog/' + cat + '.json'))
    assert group['category'] == cat
    render(group)

emit('assets/catalog/index.svg', masthead('Índice A–Z', 'Open Builder Vault'))
index = defaultdict(list)
for name, href, title in sorted(entries, key=lambda e: slug(e[0])):
    letter = slug(name)[0].upper()
    key = letter if letter.isalpha() else '0-9'
    index[key].append(f"- [{name}]({href.removeprefix('catalog/')}) · {title}")
links = ' · '.join(f'[{k}](#grupo-{k.lower()})' for k in index)
parts = [f"""[← Inicio](../README.md) · [Cómo leer las fichas](../METHOD.md#fichas-visuales)

# <img src="../assets/catalog/index.svg" width="600" alt="Índice A–Z">

{len(entries)} fichas en seis categorías. Toca una letra o busca un nombre en la página.

<a id="letras"></a>

{links}"""]
for k, rows in index.items():
    parts.append(f'<a id="grupo-{k.lower()}"></a>\n\n## {k}\n\n' + '\n'.join(rows) + '\n\n[↑ Letras](#letras)')
emit('catalog/README.md', '\n\n'.join(parts))
for note, references in backlinks.items():
    name = 'resources/' + note
    s = read(name)
    heading = re.search('^# [^\n]+', s, flags=re.M)
    assert heading, name
    items = ' · '.join(f'[{label}](../../{url})' for label, url in references)
    if len(references) > 3:
        block = f'<details>\n<summary>Ver {len(references)} fichas con imágenes</summary>\n\n{items}\n\n</details>'
    else:
        block = '**Fichas** · ' + items
    if START not in s:
        s = s[:heading.end()] + '\n\n' + START + END + s[heading.end():]
    before, tail = s.split(START)
    emit(name, before + START + '\n' + block + '\n' + END + tail.split(END)[1])

for filename, label in [('prompts/README.md', 'Prompt Vault'), ('METHOD.md', 'Método de curación'),
                        ('CONTRIBUTING.md', 'Contribuir'), ('CHANGELOG.md', 'Historial de cambios')]:
    image = 'assets/catalog/' + slug(label) + '.svg'
    emit(image, masthead(label, 'Open Builder Vault'))
    prefix = '../' if '/' in filename else ''
    heading = f'# <img src="{prefix}{image}" width="600" alt="{label}">'
    emit(filename, re.sub(r'^# [^\n]*', heading, read(filename), count=1))

changed = []
for name, text in generated.items():
    file = ROOT/name
    if not file.exists() or read(name) != text:
        changed.append(name)
        if '--check' not in sys.argv:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_bytes(text.encode('utf-8'))
print(f'{len(entries)} fichas, {len(changed)} archivos con diferencias')
if '--check' in sys.argv and changed:
    raise SystemExit(', '.join(changed))
