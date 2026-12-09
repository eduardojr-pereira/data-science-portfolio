"""Responsibility: Generate Hangman notebook/report charts from lexical profiles and paired aggregate results.
Boundaries: No trial execution, sampling, model fitting, database access or source writes.
"""
from copy import deepcopy
import csv
import json
from pathlib import Path

LANGUAGES=('en','pt-BR')
LEVELS=('easy','medium','hard')
SCENARIOS=('closed','unseen')
STRATEGIES=('random','frequency','adaptive','entropy')
NAMES=('vocabulary','lengths','presence','zipf','difficulty','wins','cost')


def saved_inputs(root):
    """Use only public, frozen lexicons and the saved algorithm evaluation table."""
    from vocabulary import Vocabulary
    from benchmark import linguistics
    vocabs=[Vocabulary.load(root/'content/vocabulary',lang) for lang in LANGUAGES]
    profiles=[linguistics(v) for v in vocabs]
    eligible=[sum(e.draw_candidate for e in v.entries) for v in vocabs]
    with (root/'outputs/tables/algorithm_evaluation.csv').open(encoding='utf-8',newline='') as stream:
        results=list(csv.DictReader(stream))
    return profiles,eligible,results


def prepare(root, profiles=None, eligible=None, results=None, names=None):
    """Use live notebook data or the explicit frozen evidence, never the generated specs."""
    requested=set(NAMES if names is None else names)
    if not requested or not requested <= set(NAMES): raise ValueError('Unknown chart selection')
    if profiles is None and eligible is None and results is None: profiles,eligible,results=saved_inputs(root)
    templates=json.loads((root/'content/chart_templates.json').read_text())
    messages=json.loads((root/'translations.json').read_text());specs={}
    if requested & set(NAMES[:5]):
        if profiles is None or eligible is None or [p['language'] for p in profiles]!=list(LANGUAGES): raise ValueError('Missing lexical inputs')
    if requested & {'wins','cost'}:
        if results is None: raise ValueError('Missing algorithm evaluation')
        lookup={(r['language'],r['level'],r['scenario'],r['strategy']):r for r in results}
        if len(lookup)!=len(results) or len(lookup)!=48 or any(int(r['n'])!=500 for r in results): raise ValueError('Unexpected paired aggregate inventory')
    for name in NAMES:
        if name not in requested: continue
        s=deepcopy(templates[name]);traces=s['figure']['data']
        if name=='vocabulary':
            for i,t in enumerate(traces):
                t['y']=[int(n if i==0 else p['entries']-n) for n,p in zip(eligible,profiles)]
                if any(n<=0 for n in t['y']): raise ValueError('Unexpected lexical eligibility')
                text=[]
                for j,(n,p) in enumerate(zip(t['y'],profiles)):
                    en=f"{n:,} ({100*n/p['entries']:.2f}%)"
                    pt=en.translate(str.maketrans({',':'.','.':','}))
                    key=f'content.hangman.chart.vocabulary.detail_{i}_{j}'
                    messages['en'][key]=en;messages['pt-BR'][key]=pt;text.append(en)
                t['text']=text
        elif name in ('lengths','zipf','presence'):
            for t,p in zip(traces,profiles):
                counts={str(k):v for k,v in p[name].items()}
                categories=t['y'] if name=='presence' else t['x']
                if set(categories)!=set(counts): raise ValueError('Lexical category inventory differs: '+name)
                denom=p['entries'] if name=='presence' else sum(counts.values())
                t['x' if name=='presence' else 'y']=[100*counts[k]/denom for k in categories]
        elif name=='difficulty':
            for i,t in enumerate(traces):
                # The public chart groups by computational proxy and stacks game levels.
                t['y']=[p['difficulty_transitions'].get(level+'|'+LEVELS[i],0) for p in profiles for level in LEVELS]
        else:
            field='win_rate' if name=='wins' else 'mean_choice_ms'
            for t,strategy in zip(traces,STRATEGIES):
                t['y']=[sum(float(lookup[lang,level,scenario,strategy][field]) for level in LEVELS)/3*(100 if name=='wins' else 1) for lang in LANGUAGES for scenario in SCENARIOS]
        specs[name]=s
    return specs,messages


def notebook_extras(profiles=None,results=None):
    """Preserve the non-report letter occurrence and stratum-level analytical views."""
    from plotly.subplots import make_subplots
    import plotly.graph_objects as go
    def specification(fig,title):
        figure=json.loads(fig.to_json());figure['layout'].pop('template',None);figure['layout']['title']={'text':title}
        return {'figure':figure,'palette':'ep-muted-pastel','colors':[],'translations':{}}
    out={}
    if profiles is not None:
        f=go.Figure()
        for p in profiles:
            keys=list(p['letters']);values=list(p['letters'].values());f.add_trace(go.Scatter(x=keys,y=[v/sum(values) for v in values],mode='lines+markers',name=p['language']))
        f.update_layout(xaxis_title='Letter',yaxis_title='Proportion');out['letter-occurrence']=specification(f,'Base-letter occurrence distribution')
    if results is not None:
        lookup={(r['language'],r['level'],r['scenario'],r['strategy']):r for r in results}
        for field,label in [('win_rate','Win rate'),('mean_errors','Mean errors'),('mean_guesses','Mean guesses'),('hit_rate','Letter hit rate'),('mean_choice_ms','Decision time per game (ms)')]:
            for lang in LANGUAGES:
                f=make_subplots(rows=1,cols=2,shared_yaxes=True,subplot_titles=SCENARIOS)
                for j,scenario in enumerate(SCENARIOS,1):
                    for i,strategy in enumerate(STRATEGIES):
                        rows=[lookup[lang,l,scenario,strategy] for l in LEVELS];y=[float(r[field]) for r in rows]
                        error=dict(type='data',symmetric=False,array=[float(r['wilson_high'])-v for r,v in zip(rows,y)],arrayminus=[v-float(r['wilson_low']) for r,v in zip(rows,y)]) if field=='win_rate' else None
                        f.add_trace(go.Scatter(x=list(LEVELS),y=y,error_y=error,mode='lines+markers',name=strategy,legendgroup=strategy,showlegend=j==1,line={'dash':('solid','dash','dot','dashdot')[i]},marker={'symbol':('circle','square','diamond','triangle-up')[i]}),row=1,col=j)
                f.update_yaxes(title_text=label,row=1,col=1)
                if field in ('win_rate','hit_rate'): f.update_yaxes(tickformat='.0%')
                s=specification(f,lang+' — '+label)
                for index in range(8): s['colors'].append({'trace':index,'path':'line.color','palette':'ep-muted-pastel','index':(0,1,2,5)[index%4]})
                out[f'{lang}-{field}']=s
    return out


def render_section(root, names, registry, dictionary, *, profiles=None, eligible=None, results=None, extras=False):
    from plotly_notebook import display_chart
    specs,messages=prepare(root,profiles=profiles,eligible=eligible,results=results,names=names)
    for lang in LANGUAGES: dictionary[lang].update(messages[lang])
    for name,s in specs.items(): display_chart(root,'plot-'+name,s,local=dictionary)
    if extras:
        for name,s in notebook_extras(profiles,results).items(): display_chart(root,name,s,local=dictionary)
    registry.update(specs)
