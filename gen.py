"""Builds the animated agent-graph profile cards (dark_mode.svg, light_mode.svg).

Runs daily in .github/workflows/profile.yml. Without GITHUB_TOKEN the stats block is skipped (local preview).
"""
import datetime
import json
import os
import time
import urllib.request
from xml.sax.saxutils import escape

USER = 'SyedAshhadIbrar'
JOINED = datetime.date(2024, 7, 18)  # GitHub account creation date


def plural(n, word):
    return f'{n} {word}' + ('s' if n != 1 else '')


def uptime(start, today):
    y, m, d = today.year - start.year, today.month - start.month, today.day - start.day
    if d < 0:
        m -= 1
        d += (today.replace(day=1) - datetime.timedelta(days=1)).day  # days in the previous month
    if m < 0:
        y, m = y - 1, m + 12
    return f'{plural(y, "year")}, {plural(m, "month")}, {plural(d, "day")}'


def github_stats():
    token = os.environ.get('GITHUB_TOKEN')
    if not token:
        return None
    # shortcut: stars summed over the first 100 repos only, paginate if that is ever exceeded
    query = '''query($u: String!) { user(login: $u) {
      followers { totalCount }
      repositories(ownerAffiliations: OWNER, privacy: PUBLIC, first: 100) { totalCount nodes { name stargazerCount } }
      contributionsCollection { contributionCalendar { totalContributions } } } }'''
    req = urllib.request.Request(
        'https://api.github.com/graphql',
        json.dumps({'query': query, 'variables': {'u': USER}}).encode(),
        {'Authorization': f'bearer {token}'},
    )
    user = json.load(urllib.request.urlopen(req))['data']['user']
    repos = user['repositories']
    pairs = [
        ('Repos', repos['totalCount']),
        ('Stars', sum(n['stargazerCount'] for n in repos['nodes'])),
        ('Followers', user['followers']['totalCount']),
        ('Contributions (1y)', user['contributionsCollection']['contributionCalendar']['totalContributions']),
    ]
    return pairs, lines_of_code(token, [n['name'] for n in repos['nodes']])


def lines_of_code(token, repo_names):
    """Lines added and deleted by USER across their repos, from GitHub's per-contributor weekly stats."""
    added = deleted = 0
    for name in repo_names:
        req = urllib.request.Request(f'https://api.github.com/repos/{USER}/{name}/stats/contributors',
                                     headers={'Authorization': f'bearer {token}'})
        data = None
        for _ in range(10):  # GitHub answers 202 while it computes the stats
            resp = urllib.request.urlopen(req)
            if resp.status != 202:
                data = json.loads(resp.read() or b'[]')  # 204 = empty repo
                break
            time.sleep(3)
        # shortcut: a repo whose stats never finish computing is skipped; the next daily run includes it
        for contributor in data or []:
            if (contributor.get('author') or {}).get('login') == USER:
                added += sum(w['a'] for w in contributor['weeks'])
                deleted += sum(w['d'] for w in contributor['weeks'])
    return added, deleted


LAYERS = [  # agent graph, drawn left to right as a neural net
    ['query'],
    ['planner', 'router'],
    ['retriever', 'tools', 'memory', 'code'],
    ['critic', 'evals'],
    ['answer'],
]

THEMES = {
    'dark': dict(bg1='#05060f', bg2='#0c0b22', edge='#2a2e5c', dot='#161936', fg='#eef0ff', mute='#7a7fa8', border='#1d2042',
                 hues=['#22d3ee', '#38bdf8', '#818cf8', '#c084fc', '#f472b6'], node='#0b0d1f'),
    'light': dict(bg1='#ffffff', bg2='#f3f2ff', edge='#d3d5ee', dot='#e8e8f6', fg='#141433', mute='#6a6d90', border='#e1e2f3',
                  hues=['#0891b2', '#0284c7', '#4f46e5', '#7c3aed', '#db2777'], node='#ffffff'),
}


def fmt(n):
    return '--' if n is None else f'{n:,}'


def nodes():
    """(layer, x, y, label) for every node, each layer centred vertically."""
    out = []
    for li, layer in enumerate(LAYERS):
        x = 455 + li * 125
        for ni, label in enumerate(layer):
            out.append((li, x, 186 + (ni - (len(layer) - 1) / 2) * 68, label))
    return out


def render(theme, stats, today):
    c = THEMES[theme]
    W, H = 1000, 360
    pairs = dict(stats[0]) if stats else {}
    loc = stats[1] if stats else (None, None)
    up = uptime(JOINED, today)
    for a, b in ((' years', 'y'), (' year', 'y'), (' months', 'm'), (' month', 'm'), (' days', 'd'), (' day', 'd'), (',', '')):
        up = up.replace(a, b)
    mono = 'ui-monospace,SFMono-Regular,Consolas,Menlo,monospace'
    sans = '-apple-system,"Segoe UI",Helvetica,Arial,sans-serif'
    hue = c['hues']
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">',
        '<title id="t">Syed Ashhad Ibrar, AI/ML and LLM Engineer: an animated agent graph from query to grounded answer.</title>',
        '<defs>',
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>',
        f'<linearGradient id="nm" x1="0" x2="1"><stop offset="0" stop-color="{hue[0]}"/><stop offset=".5" stop-color="{hue[2]}"/><stop offset="1" stop-color="{hue[4]}"/></linearGradient>',
        f'<radialGradient id="halo"><stop offset="0" stop-color="{hue[2]}" stop-opacity=".22"/><stop offset="1" stop-color="{hue[2]}" stop-opacity="0"/></radialGradient>',
        f'<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="{c["dot"]}"/></pattern>',
        '<filter id="g" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
        '</defs>',
        f'<style>text{{fill:{c["fg"]};font-family:{sans}}}.m{{font-family:{mono}}}.mu{{fill:{c["mute"]}}}'
        '.p{stroke-dasharray:24 76;animation:flow 2.4s linear infinite}@keyframes flow{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}'
        '.n{animation:fire 2.4s ease-in-out infinite}@keyframes fire{0%,100%{opacity:.35}20%{opacity:1}45%{opacity:.35}}'
        '.cur{animation:cur 1.1s steps(2,start) infinite}@keyframes cur{to{visibility:hidden}}'
        '@media (prefers-reduced-motion:reduce){.p,.n,.cur{animation:none}.p{stroke-dasharray:none;opacity:.5}}</style>',
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="url(#bg)" stroke="{c["border"]}"/>',
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#dots)"/>',
        '<ellipse cx="705" cy="186" rx="300" ry="170" fill="url(#halo)"/>',
    ]
    ns = nodes()
    # edges: dim wire + travelling signal, delayed per layer so activation sweeps left to right
    for li in range(len(LAYERS) - 1):
        for _, x1, y1, _ in (n for n in ns if n[0] == li):
            for _, x2, y2, _ in (n for n in ns if n[0] == li + 1):
                d = f'M{x1},{y1:.0f} C{x1 + 62},{y1:.0f} {x2 - 62},{y2:.0f} {x2},{y2:.0f}'
                o.append(f'<path d="{d}" fill="none" stroke="{c["edge"]}" stroke-width="1.2"/>')
                o.append(f'<path class="p" pathLength="100" d="{d}" fill="none" stroke="{hue[li]}" stroke-width="2.2" stroke-linecap="round" '
                         f'style="animation-delay:{li * .48 - 2.4:.2f}s" filter="url(#g)"/>')
    for li, x, y, label in ns:
        r = 13 if li in (0, 4) else 10
        o += [
            f'<circle cx="{x}" cy="{y:.0f}" r="{r + 7}" fill="{hue[li]}" class="n" opacity=".35" style="animation-delay:{li * .48 - 2.4:.2f}s;fill-opacity:.18"/>',
            f'<circle cx="{x}" cy="{y:.0f}" r="{r}" fill="{c["node"]}" stroke="{hue[li]}" stroke-width="2"/>',
            f'<circle cx="{x}" cy="{y:.0f}" r="{r / 3:.1f}" fill="{hue[li]}" filter="url(#g)"/>',
            f'<text class="m mu" x="{x}" y="{y + r + 17:.0f}" font-size="10.5" text-anchor="middle" letter-spacing=".5">{label}</text>',
        ]
    # left: identity + agent trace
    trace = [
        ('$', 'agent.run("who is ashhad?")', 'fg'),
        ('→', f'github.repos={fmt(pairs.get("Repos"))}  stars={fmt(pairs.get("Stars"))}', 'mute'),
        ('→', f'contrib.1y={fmt(pairs.get("Contributions (1y)"))}  uptime={up}', 'mute'),
        ('→', f'loc +{fmt(loc[0])} / -{fmt(loc[1])}', 'mute'),
        ('✓', 'evals passed · answer grounded', 'ok'),
    ]
    o += [
        f'<text class="m" x="44" y="62" font-size="11" letter-spacing="3" style="fill:{hue[0]}">AGENTIC AI · LLM ENGINEER</text>',
        '<text x="42" y="112" font-size="42" font-weight="800" letter-spacing="-1" style="fill:url(#nm)">Syed Ashhad</text>',
        '<text x="42" y="158" font-size="42" font-weight="800" letter-spacing="-1">Ibrar</text>',
        '<text class="mu" x="44" y="190" font-size="15">Multi-agent systems, grounded RAG &amp; the evals</text>',
        '<text class="mu" x="44" y="210" font-size="15">that keep them honest. <tspan font-style="italic" style="fill:' + c['fg'] + '">Measured, not guessed.</tspan></text>',
        f'<rect x="40" y="232" width="330" height="100" rx="10" fill="{c["node"]}" fill-opacity=".6" stroke="{c["border"]}"/>',
    ]
    for i, (sym, txt, kind) in enumerate(trace):
        col = {'fg': c['fg'], 'mute': c['mute'], 'ok': hue[0]}[kind]
        o.append(f'<text class="m" x="54" y="{254 + i * 17}" font-size="11.5" style="fill:{col}"><tspan style="fill:{hue[3]}">{sym}</tspan> {escape(txt)}</text>')
    o.append(f'<rect class="cur" x="290" y="{254 + 4 * 17 - 10}" width="7" height="12" fill="{hue[0]}"/>')
    o.append('</svg>')
    return '\n'.join(o)


assert uptime(datetime.date(2024, 7, 18), datetime.date(2026, 10, 22)) == '2 years, 3 months, 4 days'
assert uptime(datetime.date(2024, 7, 18), datetime.date(2026, 3, 10)) == '1 year, 7 months, 20 days'

assert len(nodes()) == sum(map(len, LAYERS)) and fmt(None) == '--' and fmt(1234) == '1,234'

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    stats, today = github_stats(), datetime.date.today()
    for theme in THEMES:
        with open(os.path.join(here, f'{theme}_mode.svg'), 'w', encoding='utf-8') as f:
            f.write(render(theme, stats, today))
