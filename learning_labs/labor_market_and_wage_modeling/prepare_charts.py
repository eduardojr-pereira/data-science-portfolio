"""Canonical bilingual Plotly specifications from aggregate tables; no fitting."""
import csv
from pathlib import Path
PALETTE='ep-muted-pastel'
GROUPS=[('All','Total'),('Men','Homens'),('Women','Mulheres'),('North','Norte'),('Northeast','Nordeste'),('Southeast','Sudeste'),('South','Sul'),('Central-West','Centro-Oeste')]
MODELS=[('Constant','Constante'),('Mincer','Mincer'),('Extended','Ampliado')]

def chart_set(project):
    tables=Path(project)/'outputs/tables'; specs={}; messages={'en':{},'pt-BR':{}}
    def read(n):
        with (tables/(n+'.csv')).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
    def add(ident,traces,title,x,y,ticks,labels=(),layout=None):
        def msg(key,pair):
            key=f'content.wage.chart.{ident}.{key}'
            for lang,value in zip(messages,pair):messages[lang][key]=value
            return key
        lay={'height':420,'autosize':True,'margin':{'l':85,'r':25,'t':70,'b':90},**(layout or {})}
        lay.setdefault('xaxis',{}).update(tickmode='array',tickvals=list(range(len(ticks))))
        trans={'title.text':msg('title',title),'xaxis.title.text':msg('x',x),'yaxis.title.text':msg('y',y),'xaxis.ticktext':[msg(f'tick_{i}',pair) for i,pair in enumerate(ticks)]}
        specs[ident+'.json']={'figure':{'data':traces,'layout':lay},'translations':{'layout':trans,'traces':[{'index':i,'fields':{'name':msg(f'trace_{i}',pair)}} for i,pair in enumerate(labels)]},'colors':[{'trace':i,'path':'marker.color' if t['type']=='bar' or t.get('mode')=='markers' else 'line.color','palette':PALETTE,'index':i} for i,t in enumerate(traces)],'palette':PALETTE}
    def bar(values):return {'type':'bar','x':list(range(len(values))),'y':values}
    def errors(rows,transform=float):
        y=[transform(float(r['estimate'])) for r in rows]; t=bar(y); t['error_y']={'type':'data','symmetric':False,'array':[transform(float(r['ci_high']))-v for r,v in zip(rows,y)],'arrayminus':[v-transform(float(r['ci_low'])) for r,v in zip(rows,y)]};return t
    from math import expm1
    r=read('sample_flow');add('sample_flow',[bar([int(v['n']) for v in r])],('Analytical sample flow','Fluxo da amostra analítica'),('Stage','Etapa'),('Records','Registros'),[('All','Total'),('Age 14+','14 anos ou mais'),('Employed','Ocupados'),('Income/hours valid','Renda/jornada válidas'),('Complete','Completos')])
    r=read('hourly_means');add('hourly_means',[errors(r[:8])],('Weighted hourly labor income','Rendimento horário ponderado'),('Group','Grupo'),('BRL per hour','R$ por hora'),GROUPS)
    add('employee_proxy',[errors(r[8:])],('Employee contract/statutory proxy','Proxy de carteira/vínculo estatutário'),('Employee group','Grupo de empregados'),('BRL per hour','R$ por hora'),[('Signed/statutory','Carteira/estatutário'),('No signed contract','Sem carteira')])
    r=read('model_metrics');add('model_rmse',[bar([float(v['weighted_rmse_log']) for v in r])],('Fixed grouped holdout: weighted RMSE','Holdout fixo por grupos: RMSE ponderado'),('Model','Modelo'),('Log-income RMSE','RMSE do log da renda'),MODELS)
    r=read('schooling_heterogeneity');add('schooling',[errors(r,lambda x:100*expm1(x))],('Schooling associations by group','Associação de escolaridade por grupo'),('Group','Grupo'),('Difference (%)','Diferença (%)'),GROUPS[1:])
    r=read('oaxaca_blinder');add('decomposition',[bar([float(r[i]['estimate']) for i in [1,3]]),bar([float(r[i]['estimate']) for i in [2,4]])],('Oaxaca–Blinder: two reference structures','Oaxaca–Blinder: duas estruturas de referência'),('Reference','Referência'),('Log income gap components','Componentes da diferença log'),[('Male','Masculina'),('Female','Feminina')],[('Composition','Composição'),('Coefficient structure','Estrutura dos coeficientes')],{'barmode':'group'})
    r=read('quantiles');tr=[]
    for j in range(3):tr.append({'type':'scatter','mode':'lines+markers','x':list(range(5)),'y':[float(v['estimate']) for v in r[j*5:j*5+5]]})
    add('quantiles',tr,('Weighted descriptive percentiles','Percentis descritivos ponderados'),('Percentile','Percentil'),('BRL per hour','R$ por hora'),[(v,v) for v in ['P10','P25','P50','P75','P90']],GROUPS[:3])
    return specs,messages
