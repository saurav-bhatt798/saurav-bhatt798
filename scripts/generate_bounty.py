#!/usr/bin/env python3
"""Generate assets/generated/bounty-board.svg from REAL GitHub data (stdlib only).

Used by .github/workflows/bounty-board.yml (needs GITHUB_TOKEN, read-only API calls).
If the API is unreachable the existing SVG is left untouched (graceful fallback).
Offline snapshot:  python scripts/generate_bounty.py --offline   (unknown values shown as an em dash)
"""
import datetime, json, os, sys, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from lib import P, SERIF, esc, svg, text, write, lin, rad, wave, compass, e_hat

USER = os.environ.get('GH_USER', 'saurav-bhatt798')
OUT = 'assets/generated/bounty-board.svg'

QUERY = """query($login:String!){user(login:$login){followers{totalCount} following{totalCount}
 repositories(privacy:PUBLIC,ownerAffiliations:OWNER,first:100){totalCount nodes{stargazerCount isFork}}
 contributionsCollection{contributionCalendar{totalContributions}}}}"""

EVENT_LABEL = {'PushEvent': 'Pushed commits to', 'CreateEvent': 'Created in', 'WatchEvent': 'Starred',
               'ForkEvent': 'Forked', 'PullRequestEvent': 'Pull request in', 'IssuesEvent': 'Issue in',
               'IssueCommentEvent': 'Commented in', 'PublicEvent': 'Open-sourced', 'ReleaseEvent': 'Released in'}


def api(url, data=None):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': 'grand-line-bounty', 'Accept': 'application/vnd.github+json'})
    tok = os.environ.get('GITHUB_TOKEN')
    if tok:
        req.add_header('Authorization', f'Bearer {tok}')
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch():
    g = api('https://api.github.com/graphql', json.dumps({'query': QUERY, 'variables': {'login': USER}}).encode())
    u = g['data']['user']
    ev = api(f'https://api.github.com/users/{USER}/events/public?per_page=30')
    acts = []
    for e in ev:
        if e['type'] in EVENT_LABEL:
            acts.append(f"{EVENT_LABEL[e['type']]} {e['repo']['name'].split('/')[-1]}")
        if len(acts) == 4:
            break
    return dict(followers=u['followers']['totalCount'], following=u['following']['totalCount'],
                repos=u['repositories']['totalCount'],
                stars=sum(n['stargazerCount'] for n in u['repositories']['nodes']),
                contribs=u['contributionsCollection']['contributionCalendar']['totalContributions'], activity=acts)


def render(d, note):
    def val(k):
        return '\u2014' if d.get(k) is None else f'{d[k]:,}'
    stats = [('FOLLOWERS', val('followers')), ('PUBLIC REPOS', val('repos')), ('STARS EARNED', val('stars')), ('CONTRIBUTIONS (1Y)', val('contribs'))]
    defs = (lin('pg', [(0, '#e6d3a8'), (1, '#c9ae7c')]) + rad('vg', [(.7, '#000', 0), (1, '#3a2410', .28)]) +
            '<filter id="rough"><feTurbulence type="fractalNoise" baseFrequency=".02 .04" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7"/></filter>')
    b = '<rect width="900" height="470" fill="#03070f"/>'
    b += '<rect x="20" y="16" width="860" height="438" fill="url(#pg)" filter="url(#rough)"/><rect x="20" y="16" width="860" height="438" fill="url(#vg)" filter="url(#rough)"/>'
    b += f'<rect x="40" y="36" width="820" height="398" fill="none" stroke="{P["brown"]}" stroke-width="3"/><rect x="48" y="44" width="804" height="382" fill="none" stroke="{P["brown"]}" stroke-width="1" stroke-dasharray="5 4"/>'
    b += text(450, 96, 'WANTED', 52, '#2c1a0a', 'middle', spacing=14, tl=380)
    b += text(450, 124, 'FOR VENTURING ACROSS THE GRAND LINE OF CODE', 14, '#5a3d1a', 'middle', spacing=3, tl=560)
    b += '<g opacity=".92">' + e_hat(450, 190, .55) + '</g>'
    b += text(450, 252, 'SAURAV D. BHATT', 26, '#2c1a0a', 'middle', spacing=4, tl=330)
    for i, (k, v) in enumerate(stats):
        x = 70 + i * 196
        b += (f'<rect x="{x}" y="272" width="180" height="86" rx="6" fill="#2c1a0a" fill-opacity=".12" stroke="{P["brown"]}"/>'
              + text(x + 90, 318, v, 34, '#2c1a0a', 'middle') + text(x + 90, 344, k, 11.5, '#5a3d1a', 'middle', spacing=1.5))
    b += text(70, 388, 'RECENT SIGHTINGS', 12, '#5a3d1a', spacing=3)
    acts = d.get('activity')
    if acts:
        for i, a in enumerate(acts[:4]):
            b += text(70 + (i % 2) * 400, 403 + (i // 2) * 16, '\u2022 ' + a, 13.5, '#2c1a0a', weight='normal')
    else:
        b += text(70, 408, 'Activity feed appears after the first scheduled sync.', 13.5, '#2c1a0a', weight='normal')
    b += text(830, 444, note, 10.5, '#5a3d1a', 'end', weight='normal')
    return svg(900, 470, b, 'GitHub bounty board for saurav-bhatt798',
               'Wanted poster showing real GitHub statistics: ' + ', '.join(f'{k.title()}: {v}' for k, v in stats), defs)


def main():
    offline = '--offline' in sys.argv
    today = datetime.date.today().isoformat()
    if offline:
        d = dict(followers=0, repos=29, stars=None, contribs=None, activity=None)
        write(OUT, render(d, f'Verified snapshot {today} \u00b7 live data from the sync workflow'))
        print('wrote offline snapshot')
        return
    try:
        d = fetch()
    except Exception as ex:  # graceful fallback: keep previous SVG
        print(f'::warning::GitHub API unavailable ({ex}); leaving existing bounty-board.svg unchanged')
        return
    write(OUT, render(d, f'Source: GitHub API \u00b7 synced {today} UTC'))
    print('bounty board updated', d)


if __name__ == '__main__':
    main()
