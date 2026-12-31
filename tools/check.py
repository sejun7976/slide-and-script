"""Check rendered HTML against a trusted local plan. Requires Playwright and Chrome."""
from pathlib import Path
import argparse,json
from playwright.sync_api import sync_playwright
cli=argparse.ArgumentParser()
cli.add_argument("plan",type=Path)
cli.add_argument("--deck",type=Path)
cli.add_argument("--script",type=Path)
cli.add_argument("--shots",type=Path)
cli.add_argument("--channel",default="chrome")
args=cli.parse_args()
if not (args.deck or args.script):cli.error("Select --deck and/or --script")
slides=json.loads(args.plan.read_text('utf-8-sig'))['slides']
issues=[]
def check(value,message):
    if not value:issues.append(message)
def norm(s):return ' '.join(s.split())
if args.shots:args.shots.mkdir(exist_ok=True,parents=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel=args.channel or None)
    for kind,file in [('deck',args.deck),('script',args.script)]:
        if not file:continue
        page=browser.new_page(viewport={'width':1280,'height':720})
        page.on("pageerror",lambda e:issues.append(str(e)))
        page.on("request",lambda r:check(not r.url.startswith(('https:','http:')),'Remote dependency: '+r.url[:120]))
        page.context.set_offline(True)
        page.goto(file.resolve().as_uri())
        page.evaluate("document.fonts.ready")
        deck=kind=='deck'
        sel='main>section' if deck else 'article'
        ids=page.locator(sel).evaluate_all('nodes=>nodes.map(n=>n.dataset.id)')
        check(ids==[s['id'] for s in slides],kind+': IDs / order')
        if deck:
            for s in slides:
                for text in s.get('speech',[]):
                    if len(text)>15:check(text not in file.read_text('utf8'),'Check repeated narration on '+s['id'])
            page.keyboard.press('g')
            check(page.locator('body.overview').count()==1,'Overview')
            page.keyboard.press('g')
        for w,h in [(1280,720),(390,844)]:
            page.set_viewport_size({'width':w,'height':h})
            if deck:page.keyboard.press('Home')
            check(page.evaluate('document.body.scrollWidth<=innerWidth+1'),kind+' width')
            for n,s in enumerate(slides):
                loc=page.locator(sel).nth(n)
                uid=kind+' '+s['id']
                check(norm(loc.locator('h1,h2').first.inner_text())==norm(s['title']),uid+' title')
                if deck:
                    check(loc.is_visible(),uid+' navigation')
                    for _ in range(loc.locator('[data-step]').count()):page.keyboard.press('ArrowRight')
                    page.keyboard.press('p')
                    bad=loc.evaluate("""e=>{
                        const result=[], box=e.getBoundingClientRect()
                        for(const x of [e,...e.querySelectorAll('h1,h2,h3,.body,.panel,li,footer,th,td,.tabs,.agenda,video,img')]){
                            const r=x.getBoundingClientRect()
                            if(r.left<box.left-1||r.top<box.top-1||r.right>box.right+1||r.bottom>box.bottom+1||x.scrollWidth>x.clientWidth+2||x.scrollHeight>x.clientHeight+2)result.push(x.tagName)
                            if(x.tagName==='IMG'&&!x.naturalWidth)result.push('image')
                            if(x.tagName==='VIDEO'&&x.error)result.push('video')
                        }
                        const nodes=[...e.querySelectorAll('h2,.tabs,.panel,footer')].map(x=>x.getBoundingClientRect())
                        nodes.forEach((r,i)=>nodes.slice(i+1).forEach(b=>{if(Math.min(b.right,r.right)-Math.max(b.left,r.left)>1&&Math.min(b.bottom,r.bottom)-Math.max(b.top,r.top)>1)result.push('overlap')}))
                        return result
                    }""")
                    check(not bad,uid+' '+str(w)+' '+str(bad))
                else:
                    check([norm(t) for t in loc.locator('p').all_text_contents()]==[norm(t) for t in s['speech']],uid+' speech')
                    if 'seconds' in s:check(int(loc.get_attribute('data-sec'))==s['seconds'],uid+' duration')
                if args.shots:loc.screenshot(path=str(args.shots/f'{kind}-{w}-{n+1}.png'))
                if deck and n+1<len(slides):page.keyboard.press('ArrowRight')
        if not deck:
            page.click('#start')
            page.wait_for_timeout(350)
            if len(slides)>1:page.click('#next')
            page.click('#save')
            check(page.locator('#report').inner_text().find('1장')>=0,'Rehearsal record')
            page.click('#reset')
        page.close()
    browser.close()
if issues:raise SystemExit('\n'.join(issues))
print('PASS',len(slides),'slides. Inspect screenshots, custom animations, facts and spoken transitions separately.')
