"""Build a standalone script. Trusted plan text is escaped."""
import argparse,html,json,re,math
from pathlib import Path

cli=argparse.ArgumentParser()
cli.add_argument('plan', type=Path)
cli.add_argument('output', type=Path)
cli.add_argument('--rate',type=float, help='spoken non-space characters per minute')
a=cli.parse_args()
plan=json.loads(a.plan.read_text('utf-8-sig'))
rate=a.rate or plan.get('rate',280)
if rate<=0: cli.error('Provide a positive rehearsal rate')
def esc(v):
    return html.escape(str(v)).replace(chr(10),'<br>')
def stamp(n):return f'{n//60}:{n%60:02d}'
ids=set()
parts=[]
t=0
approx=0
for n,s in enumerate(plan['slides']):
    uid=s['id']
    if uid in ids or not re.fullmatch('[a-z][a-z0-9_-]*',uid): cli.error('Invalid or duplicated id')
    ids.add(uid)
    speech=s['speech']
    if not isinstance(speech,list) or not speech or not all(isinstance(x,str) and x.strip() for x in speech):
        cli.error('Expected speech paragraphs')
    count=len(''.join(''.join(speech).split()))
    est=math.ceil(60*count/rate)+s.get('pause',0)
    sec=int(s.get('seconds',est))
    if sec<=0:cli.error('Expected positive duration')
    if est>sec+5:print('Review timing:',uid,est,'s vs',sec,'s allocated')
    approx+=est
    patterns=[re.escape(esc(x)) for x in s.get('emphasis',[]) if x]
    def paragraph(v):
        text=esc(v)
        if patterns:text=re.sub('|'.join(patterns),lambda m:'<b>'+m[0]+'</b>',text)
        return '<p>'+text+'</p>'
    cue='<aside>'+esc(s['cue'])+'</aside>' if s.get('cue') else ''
    parts.append(f'<article data-id="{uid}" data-sec="{sec}" data-count="{count}"><small>{n+1:02}　{stamp(t)} – {stamp(t+sec)}</small><h2>'+esc(s['title'])+'</h2>'+cue+''.join(map(paragraph,speech))+'</article>')
    t+=sec
if not parts:cli.error('Empty script')
target=int(plan.get('target',t))
if max(t,approx)>target: print('WARNING: possible overrun',max(t,approx)-target,'s')
print('Planned',stamp(t),'text estimate',stamp(approx),'target',stamp(target))
tpl=(Path(__file__).resolve().parents[1]/'assets/script.html').read_text('utf-8-sig')
data={'TITLE':esc(plan['title']),'LANG':esc(plan.get('lang','ko')),'TOTAL':stamp(t),'GOAL':stamp(target),'EST':stamp(approx),'TEXT':''.join(parts)}
a.output.parent.mkdir(parents=True,exist_ok=True)
a.output.write_text(re.sub(r'@@([A-Z]+)@@',lambda m:data[m[1]],tpl),'utf8')
