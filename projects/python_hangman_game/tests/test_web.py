"""Responsibility: Check browser application contracts in a private fixture.
Boundaries: No production shell, public server, benchmark or dependency installation.
"""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import shutil
import sys
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from contextlib import contextmanager
from urllib.parse import urlsplit


def require(ok, message):
    if not ok:
        raise RuntimeError(message)

def run(project, ep, data, evidence, browser_path=None):
    from jinja2 import ChoiceLoader, FileSystemLoader
    sys.path.insert(0,str(ep/'tools'))
    from presentation import environment, head_resources, validate_bindings
    from playwright.sync_api import sync_playwright
    content=project/'content'
    dictionaries=json.loads((project/'translations.json').read_bytes())
    require(set(dictionaries)=={'en','pt-BR'} and dictionaries['en'].keys()==dictionaries['pt-BR'].keys(),'Locale parity')
    env=environment(dictionaries)
    env.loader=ChoiceLoader([FileSystemLoader(content),env.loader])
    module=env.get_template('project_content.html').module
    paths={'content/vocabulary/en.json':'/en.json','content/vocabulary/pt_br.json':'/pt_br.json'}
    mount=str(module.game({'files':paths}))
    html=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
          +str(head_resources('/shared/',dictionaries))+'<link rel="stylesheet" href="/game.css"><script defer src="/game.js"></script>'
          '</head><body><main>'+mount+'</main></body></html>').encode()
    validate_bindings(html.decode(),dictionaries)
    static={'/':(html,'text/html; charset=utf-8'),'/game.js':((content/'game.js').read_bytes(),'text/javascript'),'/game.css':((content/'game.css').read_bytes(),'text/css')}
    print('FIXTURE: canonical shell resources and actual report game macro',flush=True)
    counts=Counter(); faults=set(); malformed=set(); checks=[]; errors=[]; screens=[]
    diagnostics={'responses':[], 'console':[], 'page_errors':errors, 'request_failures':[], 'checks':checks}
    # Loopback-only origin; never expose the private data to a LAN or public host.
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            path=urlsplit(self.path).path
            counts[path]+=1
            if path in faults: code,body,mime=503,b'Unavailable','text/plain'
            elif path in malformed: code,body,mime=200,b'{"rows":null}','application/json'
            elif path in ('/en.json','/pt_br.json'): code,body,mime=200,(data/path[1:]).read_bytes(),'application/json'
            elif path in static: code=200;body,mime=static[path]
            elif path.startswith('/shared/'):
                file=(ep/path.removeprefix('/shared/')).resolve()
                if file.is_relative_to(ep.resolve()) and file.is_file():code,body,mime=200,file.read_bytes(),mimetypes.guess_type(file.name)[0] or 'application/octet-stream'
                else:code,body,mime=404,b'Not found','text/plain' 
            else: code,body,mime=404,b'Not found','text/plain'
            self.send_response(code);self.send_header('Content-Type',mime);self.send_header('Content-Length',str(len(body)))
            self.send_header('Cache-Control','no-store');self.send_header('X-Content-Type-Options','nosniff');self.end_headers()
            try:self.wfile.write(body)
            except (BrokenPipeError,ConnectionResetError):pass
    @contextmanager
    def loopback():
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        thread=Thread(target=server.serve_forever,daemon=True);thread.start()
        try:yield 'http://127.0.0.1:'+str(server.server_port)+'/'
        finally:server.shutdown();server.server_close();thread.join(timeout=5)
    def save_diagnostics():
        diagnostics['requests']=dict(counts)
        (evidence/'browser_diagnostics.json').write_text(json.dumps(diagnostics,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    def passed(name): checks.append(name);print('PASS | '+name,flush=True)
    with loopback() as url, sync_playwright() as pw:
        exe=browser_path or shutil.which('chromium') or shutil.which('chromium-browser') or shutil.which('google-chrome')
        browser=pw.chromium.launch(headless=True, **({'executable_path':exe} if exe else {}))
        ctx=browser.new_context(locale='en-US', viewport={'width':1100,'height':800}, service_workers='block');page=ctx.new_page()
        # Deny external requests; the fixture only uses the loopback origin.
        ctx.route('**/*',lambda route: route.continue_() if route.request.url.startswith(url) else route.abort())
        page.add_init_script("""window.__hangmanMenuEvents=[];for(const type of ['click','toggle','ui:filterchange'])document.addEventListener(type,e=>{const n=e.target.closest?.('[data-hm] details');if(!n)return;const a=window.__hangmanMenuEvents;a.push({type,field:n.closest('[data-hm]').dataset.hm,open:n.open,inert:n.inert,target:e.target.tagName,value:n.dataset.uiValue,time:performance.now()});if(a.length>100)a.shift()},true);""")
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:diagnostics['console'].append({'type':m.type,'text':m.text[:1000]}) if m.type in ('error','warning') else None)
        page.on('response',lambda r:diagnostics['responses'].append({'path':urlsplit(r.url).path,'status':r.status}))
        page.on('requestfailed',lambda r:diagnostics['request_failures'].append({'path':urlsplit(r.url).path,'failure':r.failure}))
        try:
            response=page.goto(url,wait_until='load',timeout=20000)
            require(response is not None and response.status==200,'Fixture navigation failed')
            page.wait_for_function("document.querySelector('[data-hangman]')?.dataset.ready === 'true'",timeout=10000)
            require(page.locator('[data-hangman]').is_visible(),'Game root invisible')
            diagnostics['startup']=page.evaluate("""()=>({ready:document.readyState, root:!!document.querySelector('[data-hangman]'), mounted:document.querySelector('[data-hangman]')?.dataset.ready||null, i18n:typeof window.UI?.i18n?.bind, theme:typeof window.UI?.theme?.current, locale:document.documentElement.lang, scripts:[...document.scripts].map(s=>s.getAttribute('src')), styles:[...document.querySelectorAll('link[rel=stylesheet]')].map(s=>s.getAttribute('href'))})""")
            print('STARTUP:',json.dumps(diagnostics['startup']),flush=True)
            require(not errors,'Startup JS errors: '+str(errors))
        except Exception:
            try:diagnostics['startup']=page.evaluate("""()=>({ready:document.readyState, root:!!document.querySelector('[data-hangman]'), mounted:document.querySelector('[data-hangman]')?.dataset.ready||null, i18n:typeof window.UI?.i18n?.bind, theme:typeof window.UI?.theme?.current, locale:document.documentElement.lang, scripts:[...document.scripts].map(s=>s.getAttribute('src')), styles:[...document.querySelectorAll('link[rel=stylesheet]')].map(s=>s.getAttribute('href'))})""")
            except Exception as exc:diagnostics['startup_probe_error']=str(exc)
            save_diagnostics();print('STARTUP DIAGNOSTICS:',json.dumps(diagnostics,ensure_ascii=False),flush=True);print('DIAGNOSTICS:',evidence/'browser_diagnostics.json',flush=True);raise
        try:
            def h(name): return page.locator(f'[data-hm="{name}"]')
            def locale(lang): page.evaluate('(lang)=>UI.i18n.set(lang)',lang)
            def theme(t): page.evaluate('(t)=>UI.theme.set(t)',t)
            def choose(field,value):
                # Do not toggle a disclosure which is already open. Use real clicks,
                # not JS assignment, force-clicks or retries of a failed selection.
                group=h(field);menu=group.locator('details');summary=menu.locator('summary')
                record={'field':field,'value':value};diagnostics.setdefault('selections',[]).append(record)
                def observe():
                    return menu.evaluate("""n=>({open:n.open,inert:n.inert,selected:n.dataset.uiValue,hidden:n.closest('[data-hm]').hidden,summaryDisabled:n.querySelector('summary').getAttribute('aria-disabled'),active:document.activeElement?.outerHTML.slice(0,240),panelDisplay:getComputedStyle(n.querySelector('.ui-dropdown__panel')).display,options:[...n.querySelectorAll('[data-ui-filter-value]')].map(b=>({value:b.dataset.uiFilterValue,pressed:b.getAttribute('aria-pressed'),visible:!!b.getClientRects().length}))})""")
                try:
                    record['before']=observe()
                    page.wait_for_function('field=>{const n=document.querySelector(`[data-hm="${field}"] details`);return n&&!n.inert&&!n.closest("[data-hm]").hidden&&n.querySelector("summary").getAttribute("aria-disabled")!=="true"}',arg=field,timeout=10000)
                    summary.wait_for(state='visible',timeout=10000)
                    if not menu.evaluate('n=>n.open'):
                        summary.click(timeout=10000)
                    record['after_open_action']=observe()
                    page.wait_for_function('field=>document.querySelector(`[data-hm="${field}"] details`).open',arg=field,timeout=10000)
                    option=menu.locator(f'[data-ui-filter-value="{value}"]')
                    option.wait_for(state='visible',timeout=10000)
                    option.click(timeout=10000)
                    require(menu.get_attribute('data-ui-value')==value,'Selection mismatch')
                    require(option.get_attribute('aria-pressed')=='true','Selected option not pressed')
                    page.wait_for_function('(field)=>!document.querySelector(`[data-hm="${field}"] details`).open',arg=field,timeout=10000)
                    # Let the native toggle event and associated canonical close cleanup settle.
                    page.evaluate('()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
                    record['after_select']=observe()
                    require(not record['after_select']['open'],'Dropdown reopened unexpectedly')
                except Exception:
                    try:
                        record['failure_state']=observe()
                        record['events']=page.evaluate('()=>window.__hangmanMenuEvents.slice(-80)')
                        page.screenshot(path=str(evidence/'selection_failure.png'))
                    except Exception as exc:record['probe_error']=str(exc)
                    print('DROPDOWN DIAGNOSTIC:',json.dumps(record,ensure_ascii=False),flush=True)
                    raise
            def begin(mode,word=None,strategy=None,level=None):
                choose('mode',mode)
                if word is not None:h('secret').fill(word)
                if strategy is not None:choose('strategy',strategy)
                if level is not None:choose('level',level)
                h('start').click();page.wait_for_function("!document.querySelector('[data-hm=start]').disabled || document.querySelector('[data-hm=reset]').hidden===false")
            def snapshot():
                return page.evaluate("""()=>({mask:document.querySelector('[data-hm=mask]').textContent, keys:[...document.querySelectorAll('[data-letter]')].map(n=>[n.disabled,n.dataset.outcome]),parts:[...document.querySelectorAll('.hm-figure > :not(:first-child)')].map(n=>n.hasAttribute('hidden'))})""")
            def stable(lang,t):
                before=snapshot();locale(lang);theme(t);require(snapshot()==before,'Round state changed')
            def click(c):page.locator(f'[data-letter="{c}"]').click()
            def reset():h('reset').click()
            # Differential fixtures: same reference and public outcomes as the verified Python engine.
            sys.path.insert(0,str(project))
            from engine import Game
            from strategies import Guesser
            reference=['baba','baca','bada','baza','baaa','caba','babe','maçã','maca','gato','rato','pato','sapo','abc','bac','bca','bbb']
            cases=[]
            for word in ('baba','maçã','gato','zzzz'):
                for algorithm in ('frequency','adaptive','entropy'):
                    g=Game(word);guesser=Guesser(reference);trace=[]
                    while not g.finished:
                        c=guesser.choose(algorithm,g.public);outcome=g.guess(c).value
                        trace.append([c,outcome,g.masked,len(g.incorrect),g.answer])
                    cases.append({'word':word,'strategy':algorithm,'expected':trace})
            result=page.evaluate("""({source,reference,cases})=>{
                const module={exports:{}};new Function('module',source)(module);
                const {Game,Guesser,letter,spelling,DrawSession,vocabulary}=module.exports;
                const check=(ok,msg)=>{if(!ok)throw Error(msg);};
                check(letter('Ç')==='c'&&spelling(' MAÇÃ ')==='maçã','Unicode');
                for(const test of cases){const g=new Game(test.word),q=new Guesser(reference),trace=[];while(!g.finished){const c=q.choose(test.strategy,g.public);trace.push([c,g.guess(c),g.masked,g.public.misses.size,g.answer]);}check(JSON.stringify(trace)===JSON.stringify(test.expected),'Parity '+test.word+' '+test.strategy);}
                const g=new Game('gato');check(g.guess('12')==='invalid'&&g.guess('z')==='miss'&&g.guess('Z')==='repeated'&&g.public.misses.size===1,'Guess guards');
                const d=new DrawSession(),v=vocabulary({dictionary:'pt_BR',columns:['word','zipf_x100','difficulty_proxy','difficulty_game','draw_candidate'],rows:[['maçã',400,'easy','easy',true],['maca',350,'medium','medium',true],['gato',400,'easy','easy',true]]},'pt-BR');
                check(d.choose(v,'pt-BR','easy',()=>0)==='maçã'&&d.choose(v,'pt-BR','easy',()=>0)==='gato','Draw session');
                let exhausted=false;try{d.choose(v,'pt-BR','medium',()=>0);}catch(e){exhausted=e.message==='pool_exhausted';}check(exhausted,'Normalized repeat');
                return cases.length;
            }""",{'source':(content/'game.js').read_text(),'reference':reference,'cases':cases})
            require(result==12,'Parity count');passed('12 complete deterministic Python/JS differential fixtures; Unicode and folded draw guards')
            require(counts['/en.json']==counts['/pt_br.json']==0,'Eager dataset request');passed('lazy loading')
            require(page.locator('[data-hangman] select').count()==0,'Native selector remains')
            require(not h('accent-note').is_visible(),'Accent note before round')
            for width in (320,390,430,768,1100):
                page.set_viewport_size({'width':width,'height':800})
                for field,val in (('mode','computer'),('strategy','entropy'),('mode','single'),('level','medium')):
                    summary=h(field).locator('summary');summary.focus();page.keyboard.press('Enter')
                    panel=h(field).locator('.ui-dropdown__panel');panel.wait_for(state='visible')
                    require(panel.evaluate('n=>{const r=n.getBoundingClientRect();return r.left>=-1&&r.right<=innerWidth+1}'),'Dropdown overflow')
                    page.keyboard.press('Escape');require(summary.evaluate('n=>n===document.activeElement'),'Escape focus')
                    if field=='mode' and val=='computer':
                        page.keyboard.press('Enter');panel.wait_for(state='visible')
                    choose(field,val)
            passed('canonical dropdowns, keyboard, responsive panel and selection')
            page.set_viewport_size({'width':1100,'height':800})
            begin('two','maçã');require(h('secret').input_value()=='','Secret field not cleared');click('a');require(h('mask').inner_text()=='_ a _ ã','Accent display');stable('pt-BR','dark');require(not h('accent-note').is_visible(),'English round accent note');require(h('mode').locator('details').evaluate('n=>n.inert'),'Round settings unlocked');require('Inglês' in h('round-language').inner_text(),'Round locale changed');page.keyboard.press('z');require(h('errors').inner_text()=='Erros: 1/6','Physical keyboard');stable('en','light');page.keyboard.press('z');require(h('errors').inner_text()=='Errors: 1/6','Repeated miss counted');click('c');click('m');require(h('answer').inner_text()=='Answer: maçã','Win');stable('pt-BR','dark');require('maçã' in h('answer').inner_text(),'Answer changed');require(counts['/en.json']==counts['/pt_br.json']==0,'Two-player loaded data');passed('two-player accents, keyboard, repeat, EN/PT locale, win')
            begin('two','gato');require('Português' in h('round-language').inner_text(),'New language not adopted');require(h('accent-note').is_visible(),'Portuguese round note missing');stable('en','light');require(h('accent-note').is_visible(),'Note lost in English interface');stable('pt-BR','dark');
            for c in 'bcdefh': click(c)
            require(h('errors').inner_text()=='Erros: 6/6' and h('answer').inner_text()=='Resposta: gato','Loss');stable('en','light');passed('six errors, loss and locale after finish')
            begin('two','a b');require('3–20' in h('status').inner_text(),'Invalid secret');passed('invalid word')
            # Every strategy runs a complete game using the public-state interface.
            for algorithm in ('random','frequency','adaptive','entropy'):
                begin('computer','gato',algorithm);require(h('next').is_visible(),'Computer start')
                h('next').click();stable('pt-BR','dark');stable('en','light')
                for _ in range(25):
                    if not h('next').is_visible(): break
                    h('next').click()
                require(not h('next').is_visible() and 'gato' in h('answer').inner_text(),'Computer did not finish');passed('computer '+algorithm+' with locale/theme changes')
            require(counts['/en.json']==1,'English cache not reused');passed('English cache')
            # Fault injection before Portuguese is cached; verify no silent fallback.
            locale('pt-BR');faults.add('/pt_br.json');begin('single',level='easy');require('indisponível' in h('status').inner_text(),'Missing data fallback');faults.clear();passed('dataset failure')
            malformed.add('/pt_br.json');begin('single',level='easy');require('indisponível' in h('status').inner_text(),'Malformed vocabulary fallback');malformed.clear();passed('malformed dataset HTTP 200')
            begin('single',level='easy');require(h('mask').inner_text()!='—','Missing random word');stable('en','light');require('Brazilian Portuguese' in h('round-language').inner_text(),'Frozen Portuguese locale');reset();locale('pt-BR');begin('single',level='hard');require(counts['/pt_br.json']==3,'Portuguese cache not reused');passed('single player both difficulty and language/cache contracts')
            for width in (320,768,1440):
                page.set_viewport_size({'width':width,'height':900});require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'),'Horizontal overflow '+str(width));
                for t in ('light','dark'):
                    theme(t);path=evidence/f'game_{width}_{t}.png';page.locator('[data-hangman]').screenshot(path=str(path));screens.append(path.name)
            passed('responsive widths 320/768/1440, light and dark')
            require(not errors,'Browser errors: '+str(errors))
        except Exception:
            print('BROWSER FAILURE:',json.dumps(diagnostics,ensure_ascii=False),flush=True)
            raise
        finally:
            save_diagnostics();print('DIAGNOSTICS:',evidence/'browser_diagnostics.json',flush=True)
            ctx.close();browser.close()
    return {'checks':checks,'screenshots':screens,'requests':dict(counts),'browser_errors':errors,'design_commit': 'candidate (guarded by integration executor)'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--project',type=Path,required=True);p.add_argument('--ep-root',type=Path,required=True);p.add_argument('--data',type=Path,required=True);p.add_argument('--evidence',type=Path,required=True);p.add_argument('--browser');a=p.parse_args();a.evidence.mkdir(parents=True,exist_ok=True);print(json.dumps(run(a.project,a.ep_root,a.data,a.evidence,a.browser)))
