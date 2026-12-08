"""Refresh real GitHub metrics. No invented values. Supports offline placeholder/test."""
import json, os, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote
from xml.sax.saxutils import escape
OUT=Path(__file__).resolve().parents[1]/'assets/stats.svg'
def api(url, token='', data=None):
    headers={'Accept':'application/vnd.github+json','User-Agent':'nova-profile','Content-Type':'application/json'}
    if token: headers['Authorization']='Bearer '+token
    with urlopen(Request(url, data=json.dumps(data).encode() if data is not None else None, headers=headers),timeout=35) as r: return json.load(r)
def render(repo=None, contributions=None, followers=None, date=None):
    cards=[]
    for x,(label,value,color) in zip((28,350,672), [('Public repositories',repo,'#c7b7ff'),('Visible contributions / 1 year',contributions,'#83d0ff'),('Followers',followers,'#ffa9d2')]):
        value='—' if value is None else f'{int(value):,}'
        cards.append(f'<rect x="{x}" y="65" width="308" height="91" rx="13" fill="#122139" stroke="#3b5274" stroke-width="1.5"/><text x="{x+15}" y="90" font-size="15" fill="#b6c7df">{escape(label)}</text><text x="{x+15}" y="138" font-size="34" font-weight="700" fill="{color}">{value}</text>')
    note=f'Updated {date} UTC · GitHub API · — = unavailable' if date else 'Awaiting first workflow run · No sample statistics displayed'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1008" height="216" viewBox="0 0 1008 216" role="img" aria-label="GitHub profile activity"><rect x="5" y="12" width="998" height="192" rx="20" fill="#0b1526" stroke="#3b5274" stroke-width="2"/><g font-family="Arial,sans-serif"><text x="28" y="44" fill="#83d0ff" font-size="18" font-weight="700">GITHUB / ACTIVITY</text><text x="980" y="44" text-anchor="end" fill="#b6c7df" font-size="13">LIVE DATA</text>{"".join(cards)}<text x="28" y="185" fill="#b6c7df" font-size="14">{escape(note)}</text></g></svg>'
def main():
    if '--placeholder' in sys.argv:
        OUT.write_text(render(),encoding='utf-8'); return
    owner=os.environ['PROFILE_USER']; token=os.environ.get('GH_TOKEN',''); url='https://api.github.com/users/'+quote(owner,safe='')
    try: user=api(url,token)
    except Exception: user=api(url)
    total=None
    try:
        result=api('https://api.github.com/graphql',token,{'query':'query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions}}}}','variables':{'login':owner}})
        total=int(result['data']['user']['contributionsCollection']['contributionCalendar']['totalContributions'])
    except Exception as exc: print('::warning::Contribution total unavailable: '+type(exc).__name__)
    OUT.write_text(render(user['public_repos'],total,user['followers'],datetime.now(timezone.utc).date().isoformat()),encoding='utf-8')
if __name__=='__main__':main()
