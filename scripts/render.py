"""Generate SVGs from GitHub's GraphQL API; no third-party Python dependencies."""
import json, os, urllib.request, html
from pathlib import Path

QUERY = '''query($login:String!){user(login:$login){followers{totalCount} repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount} contributionsCollection{totalCommitContributions totalPullRequestContributions totalIssueContributions contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday}}}}}}'''

def fetch():
    request=urllib.request.Request('https://api.github.com/graphql', data=json.dumps({'query':QUERY,'variables':{'login':os.environ['PROFILE_USER']}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'sushi-profile'})
    with urllib.request.urlopen(request,timeout=30) as response: data=json.load(response)
    if data.get('errors'): raise RuntimeError(data['errors'])
    return data['data']['user']

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="#130d22" stroke="#7543a9"/>{body}</svg>'

def txt(x,y,s,size=14,color='#c4b5fd'):
    return f'<text x="{x}" y="{y}" font-family="monospace" font-size="{size}" fill="{color}">{html.escape(str(s))}</text>'

def render(user, out):
    c=user['contributionsCollection']; cal=c['contributionCalendar']
    body=txt(25,30,'SYSTEM TELEMETRY / GITHUB',14)
    items=[('PUBLIC REPOS',user['repositories']['totalCount']),('FOLLOWERS',user['followers']['totalCount']),('CONTRIBUTIONS',cal['totalContributions']),('COMMITS',c['totalCommitContributions']),('PULL REQUESTS',c['totalPullRequestContributions']),('ISSUES',c['totalIssueContributions'])]
    for i,(label,value) in enumerate(items):
        x=25+(i%3)*290; y=48+(i//3)*83
        body+=f'<rect x="{x}" y="{y}" width="270" height="72" rx="7" fill="#211534"/>'+txt(x+12,y+21,label,12)+txt(x+12,y+55,value,28,'#f3e8ff')
    body+=txt(25,225,'Contribution metrics: trailing year / data visible to workflow token',11)
    (out/'stats.svg').write_text(svg(900,242,body))
    body=txt(25,30,'CONTRIBUTION SKYLINE / TRAILING YEAR',14)
    weeks=cal['weeks']; peak=max([d['contributionCount'] for w in weeks for d in w['contributionDays']]+[1]); blocks=[]
    for i,w in enumerate(weeks):
        for d in w['contributionDays']:
            j=d['weekday']; n=d['contributionCount']; x=64+i*14+j*8; y=160+i*1.5-j*7; h=2 if n==0 else 7+55*(n/peak)**.55
            blocks.append((y,x,h,n))
    for y,x,h,n in sorted(blocks):
        top='#35264e' if not n else '#c084fc'; left='#21182e' if not n else '#7040ac'; right='#2a203d' if not n else '#9458d1'
        body+=f'<path d="M{x},{y-h} l7,-4 7,4 -7,4z" fill="{top}"/><path d="M{x},{y-h} l7,4 v{h} l-7,-4z" fill="{left}"/><path d="M{x+7},{y-h+4} l7,-4 v{h} l-7,4z" fill="{right}"/>'
    body+=txt(25,270,f'{cal["totalContributions"]} contributions / height scales with daily activity',12)
    (out/'contributions.svg').write_text(svg(900,287,body))

if __name__=='__main__': render(fetch(),Path('assets'))
