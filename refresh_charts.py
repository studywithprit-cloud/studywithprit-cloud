"""Refresh the public profile charts with Python 3.11+. No authentication needed."""
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.request import Request, urlopen

USER = 'studywithprit-cloud'


def fetch(url):
    with urlopen(Request(url, headers={'User-Agent': 'Prit-profile-charts'}), timeout=25) as response:
        return response.read().decode()


calendar = fetch(f'https://github.com/users/{USER}/contributions')
dates = dict(re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[^"]+)"', calendar))
counts = dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>(No|[\d,]+) contributions? on', calendar))
days = [(date.fromisoformat(d), int(counts[k].replace(',', '').replace('No', '0')))
        for d, k in sorted(dates.items())[-14:]]
assert len(days) == 14
repos = json.loads(fetch(f'https://api.github.com/users/{USER}/repos?per_page=100'))
langs = Counter(r['language'] for r in repos if r['language'])
assert langs and len(repos) < 100
ink, muted, red = '#f7f2f0', '#b5bac4', '#ff6877'


def label(x, y, value, size=19, color=ink, anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{value}</text>'


def panel(w, h, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}">
<title>{title}</title>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="#101318" stroke="#303339"/>
<g font-family="Segoe UI,Arial,sans-serif">{body}</g></svg>'''


stamp = days[-1][0].strftime('%d %b %Y')
total = sum(v for _, v in days)
peak = max(2, max(v for _, v in days))
line = label(34, 43, 'Contributions', 26) + label(966, 42, f'{total} in 14 days  ·  through {stamp}', 20, muted, 'end')
for v in (0, peak // 2, peak):
    y = 205 - round(124*v/peak)
    line += f'<path d="M68 {y}H950" stroke="#303339"/>' + label(48, y+6, v, 17, muted, 'end')
points = [(68+68*i, 205-round(124*v/peak)) for i, (_, v) in enumerate(days)]
coords = ' '.join(f'{x},{y}' for x, y in points)
line += f'<polygon points="{coords} 952,205 68,205" fill="#ff6877" opacity=".12"/><polyline points="{coords}" fill="none" stroke="{red}" stroke-width="3"/>'
for (x,y),(day,v) in zip(points, days):
    line += f'<circle cx="{x}" cy="{y}" r="4" fill="{ink}"><title>{day} · {v}</title></circle>'
    line += label(x, 240, day.strftime('%d'), 17, muted, 'middle')
    if v:
        line += label(x, y-12, v, 17, ink, 'middle')
bar = label(30, 42, 'Primary languages', 26) + label(30, 75, f'{langs.total()} public repos with a language  ·  {stamp}', 17, muted)
for i,(lang,n) in enumerate(langs.most_common()):
    y = 115+42*i
    bar += label(30, y, lang) + label(528, y, n, 19, ink, 'end')
    color = ['#f7d873','#89bbef','#91d7c3','#ff8792','#c5a6fb'][i%5]
    bar += f'<rect x="166" y="{y-14}" width="320" height="14" rx="6" fill="#272d36"/><rect x="166" y="{y-14}" width="{320*n/max(langs.values())}" height="14" rx="6" fill="{color}"/>'
Path('activity.svg').write_text(panel(1000,265,'Public contribution calendar',line),encoding='utf8',newline='\n')
Path('languages.svg').write_text(panel(560,110+42*len(langs),'Public repositories by primary language',bar),encoding='utf8',newline='\n')
print(stamp,total,langs)
