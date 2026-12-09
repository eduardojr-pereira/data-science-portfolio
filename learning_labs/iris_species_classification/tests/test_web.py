"""Responsibility: Test browser inference and, optionally, the built report UI.
Boundaries: No training, installation, publishing or external inference.
"""
import argparse
import itertools
import json
import math
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]

def expected(model, values):
    z=[(v-m)/s for v,m,s in zip(values,model['mean'],model['scale'])]
    scores=[sum(w*v for w,v in zip(row,z))+b for row,b in zip(model['coef'],model['intercept'])]
    exp=[math.exp(v-max(scores)) for v in scores];p=[v/sum(exp) for v in exp]
    return {'index':p.index(max(p)), 'probabilities':p}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--browser');parser.add_argument('--url',help='Locally served canonical report URL');args=parser.parse_args()
    model=json.loads((ROOT/'content/inference_model.json').read_text())
    vectors=[model['example'],*map(list,itertools.product(*model['bounds']))]
    import random
    rng=random.Random(42)
    vectors.extend([[rng.uniform(*b) for b in model['bounds']] for _ in range(256)])
    with sync_playwright() as p:
        binary=args.browser or shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
        browser=p.chromium.launch(headless=True,**({'executable_path':binary} if binary else {}))
        page=browser.new_page()
        page.evaluate('window.module={exports:{}}')
        page.add_script_tag(path=str(ROOT/'content/interactive_lab.js'))
        actual=page.evaluate('({model,vectors})=>vectors.map(v=>module.exports.predict(model,v))',{'model':model,'vectors':vectors})
        for v,a in zip(vectors,actual):
            e=expected(model,v);assert a['index']==e['index'];assert max(abs(x-y) for x,y in zip(a['probabilities'],e['probabilities']))<1e-12
        assert page.evaluate('m=>[[],[NaN,3,2,1],[100,3,2,1],[5,3,2,"1"]].every(v=>{try{module.exports.predict(m,v);return false}catch{return true}})',model)
        print(f'Browser numerical contract: {len(vectors)}/{len(vectors)} PASS; invalid inputs 4/4 PASS')
        if args.url:
            from urllib.parse import urlsplit
            assert urlsplit(args.url).hostname in {'localhost','127.0.0.1','::1'},'Use a local report URL'
            errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(args.url,wait_until='domcontentloaded');lab=page.locator('[data-iris-lab]');lab.locator('meter').first.wait_for()
            assert lab.locator('input[type=range]').count()==4
            assert lab.locator('meter').count()==3
            def labels():
                import re
                assert lab.get_by_role('slider',name=re.compile('sepal|petal|sépala|pétala',re.I)).count()==4
                assert lab.locator('input[type=range]').evaluate_all("els=>els.every(e=>e.id&&e.labels.length===1&&e.labels[0].control===e&&e.labels[0].htmlFor===e.id&&e.getAttribute('aria-valuetext')===e.parentElement.querySelector('output').textContent)")
            labels()
            assert lab.get_attribute('data-motion')=='reveal-up' and lab.get_attribute('data-scroll-trigger')=='repeat'
            def values(): return lab.locator('input[type=range]').evaluate_all('(ns)=>ns.map(n=>Number(n.value))')
            def verify():
                e=expected(model,values());actual=lab.locator('meter').evaluate_all('(ns)=>ns.map(n=>n.value)');assert max(abs(a-b) for a,b in zip(actual,e['probabilities']))<1e-12
                assert lab.locator('strong').inner_text()=='Iris '+model['classes'][e['index']]
            verify();lab.locator('input').last.focus();page.keyboard.press('End');verify();before=values()
            for locale in ['pt-BR','en']:
                page.evaluate('locale=>UI.i18n.set(locale)',locale);assert values()==before;verify();labels()
            for theme in ['dark','light']:
                page.evaluate('theme=>UI.theme.set(theme)',theme);assert values()==before;verify()
            lab.locator('button').click();assert values()==model['example'];verify();assert not errors,errors
            print('Integrated report: PASS (controls, reset, locale/theme state)')
        else: print('Integrated report: NOT_RUN (supply --url)')
        browser.close()

if __name__=='__main__': main()
