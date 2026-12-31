"""Render a slide plan from trusted local files, without network access."""
import argparse, base64, html, json, mimetypes, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('plan', type=Path)
parser.add_argument('output', type=Path)
parser.add_argument('--theme', choices=['lab','paper','night'])
parser.add_argument('--preview', action='store_true')
args = parser.parse_args()
plan = json.loads(args.plan.read_text('utf-8-sig'))
pages = plan['slides']
themes = ('lab','paper','night')
theme = args.theme or plan.get('theme')
if not args.preview and theme not in themes:
    parser.error('Choose a theme with the user first: lab, paper, night')
if not pages or len({s['id'] for s in pages}) != len(pages):
    parser.error('Supply slides with unique ids')
def esc(v):
    return html.escape(str(v), quote=True).replace(chr(10),'<br>')
def embed(name):
    base=args.plan.resolve().parent
    path=(base/name).resolve()
    if base not in path.parents or path.suffix.lower() not in {'.jpg','.png','.jpeg','.webp','.gif','.mp4','.webm','.woff2'}:
        raise ValueError('Use a local media file inside the plan directory')
    return 'data:'+mimetypes.guess_type(path)[0]+';base64,'+base64.b64encode(path.read_bytes()).decode()
def panel(p):
    result='<h3>'+esc(p.get('heading',''))+'</h3>' if p.get('heading') else ''
    if 'metric' in p:
        result+='<b class="metric">'+esc(p['metric'])+'</b>'
    if 'media' in p:
        uri=embed(p['media'])
        alt=esc(p['alt'])
        if uri.startswith('data:video/'):
            result+=f'<video src="{uri}" muted loop playsinline controls aria-label="{alt}"></video>'
        else:
            result+=f'<img src="{uri}" alt="{alt}">'
    if p.get('items'):
        result+='<ul>'+''.join('<li>'+esc(t)+'</li>' for t in p['items'])+'</ul>'
    if p.get('table'):
        rows=[]
        for n,row in enumerate(p['table']):
            tag='th' if n==0 else 'td'
            rows.append('<tr>'+''.join(f'<{tag}>{esc(v)}</{tag}>' for v in row)+'</tr>')
        result+='<table>'+''.join(rows)+'</table>'
    if p.get('bars'):
        for label,pct in p['bars']:
            if not 0<=pct<=100: raise ValueError('Expected 0–100%')
            result+=f'<div class="bar">{esc(label)} <b>{pct}%</b><div><i style="width:{pct}%"></i></div></div>'
    return '<div class="panel">'+result+'</div>'

groups=list(dict.fromkeys(p['group'] for p in pages[1:] if p.get('group')))
def page(s,n):
    uid=s['id']
    if not re.fullmatch('[a-z][a-z0-9_-]*',uid): raise ValueError(uid)
    title=esc(s['title'])
    pre=f'<section data-id="{uid}"'
    if not n:
        return pre+' class="cover"><small>'+esc(plan.get('label',''))+'</small><h1>'+title+'</h1><p>'+esc(s.get('subtitle',''))+'</p><div class="agenda">'+''.join('<span>'+esc(g)+'</span>' for g in groups)+'</div></section>'
    tabs=''.join('<span class="'+('on' if g==s.get('group') else '')+'">'+esc(g)+'</span>' for g in groups)
    panels=s.get('panels',[])
    if len(panels)>3: raise ValueError('Use at most three panels')
    content=''.join(panel(p) for p in panels)
    if 'scene' in s:
        if panels: raise ValueError('Choose either panels or a trusted HTML scene')
        content=s['scene']
    if not content: raise ValueError('Missing content for '+uid)
    return pre+'><h2>'+title+'</h2><div class="tabs">'+tabs+'</div><div class="body">'+content+'</div><footer><strong>'+esc(s.get('takeaway',''))+'</strong></footer><small class="number">'+str(n+1)+' / '+str(len(pages))+'</small></section>'
def write(path,style,subset):
    template=(root/'assets/deck.html').read_text('utf-8-sig')
    data={'TITLE':esc(plan['title']),'LANG':esc(plan.get('lang','ko')),'STYLE':style,
          'PAGES':''.join(page(p,n) for n,p in enumerate(subset)),
          'FONT':'@font-face{font-family:DeckFont;src:url('+embed(plan['font'])+')}' if plan.get('font') else '',
          'CSS':plan.get('css','')}
    result=re.sub(r'@@([A-Z]+)@@',lambda m:data[m[1]],template)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(result,'utf8')
    print(path)
if args.preview:
    sample=pages[:2]
    if len(pages)>2:
        sample.append(next((s for s in pages[2:] if any('bars' in p or 'table' in p for p in s.get('panels',[]))),pages[-1]))
    for style in themes: write(args.output/(style+'.html'),style,sample)
else:
    write(args.output,theme,pages)
