"""Responsibility: Produce bilingual Plotly specifications from saved aggregate tables.
Boundaries: No fitting, acquisition, presentation overrides or individual-level data.
"""
import csv
from pathlib import Path

PALETTE = 'ep-muted-pastel'
MODEL_NAMES = {'dummy': 'Dummy', 'logistic': 'Logistic Regression',
               'random_forest': 'Random Forest', 'hist_gradient_boosting': 'HistGradientBoosting'}
FAST = 'glycemic_flag_no_report_fasting'
MEC = 'diagnosed_common_mec'
AGE = ['20-39', '40-59', '60+']


def chart_set(project):
    tables = Path(project) / 'outputs/tables'
    def read(name):
        with (tables / (name + '.csv')).open(encoding='utf-8', newline='') as stream:
            return list(csv.DictReader(stream))
    def numeric(row, name):
        return float(row[name]) if row[name] else None
    specs = {}
    messages = {'en': {}, 'pt-BR': {}}
    def add(ident, traces, title, x, y, labels=(), layout=None, ticks=None):
        def msg(key, pair):
            key = f'content.diabetes.chart.{ident}.{key}'
            for lang, value in zip(messages, pair):
                messages[lang][key] = value
            return key
        lay = {'height': 420, 'autosize': True,
               'margin': {'l': 75, 'r': 25, 't': 70, 'b': 85}, **(layout or {})}
        trans = {'title.text': msg('title', title), 'xaxis.title.text': msg('x', x),
                 'yaxis.title.text': msg('y', y)}
        if ticks:
            axis, vals, pairs = ticks
            lay.setdefault(axis, {}).update(tickmode='array', tickvals=vals)
            trans[axis+'.ticktext'] = [msg(f'tick_{i}', pair) for i, pair in enumerate(pairs)]
        specs[ident+'.json'] = {'figure': {'data': traces, 'layout': lay},
            'translations': {'layout': trans, 'traces': [{'index': i, 'fields': {'name': msg(f'trace_{i}', pair)}} for i,pair in enumerate(labels)]},
            'colors': [{'trace': i, 'path': 'marker.color' if tr['type']=='bar' or tr.get('mode')=='markers' else 'line.color', 'palette': PALETTE, 'index': i} for i,tr in enumerate(traces)], 'palette': PALETTE}
    def bar(x,y): return {'type':'bar','x':x,'y':y}
    def line(x,y,mode='lines'): return {'type':'scatter','mode':mode,'x':x,'y':y}
    prevalence = read('prevalence')
    for group, cats, ident, label, ticks in [
        ('age_group', AGE, 'prevalence_age', ('Age group','Faixa etária'), [('20–39','20–39'),('40–59','40–59'),('60+','60+')]),
        ('bmi_group', ['healthy_range','overweight','obesity'], 'prevalence_bmi', ('BMI group','Categoria de IMC'), [('Healthy range','Faixa saudável'),('Overweight','Sobrepeso'),('Obesity','Obesidade')])]:
        traces=[]
        for endpoint in ('diagnosed','undiagnosed'):
            rows=[next(r for r in prevalence if r['weight']=='WTSAF2YR' and r['domain']=='subgroup' and r['group']==group and r['category']==cat and r['endpoint']==endpoint) for cat in cats]
            traces.append(bar(list(range(len(cats))),[100*numeric(r,'estimate') for r in rows]))
        add(ident,traces,(('Weighted diabetes prevalence by age','Prevalência ponderada de diabetes por idade') if group=='age_group' else ('Weighted diabetes prevalence by BMI','Prevalência ponderada de diabetes por IMC')),label,('Prevalence (%)','Prevalência (%)'),[('Diagnosed','Diagnosticado'),('Undiagnosed','Não diagnosticado')],{'barmode':'stack','yaxis':{'rangemode':'tozero'}},('xaxis',list(range(len(cats))),ticks))
    r=read('benchmark');x=list(range(len(r)))
    add('benchmark',[bar(x,[100*numeric(q,'estimate') for q in r]),bar(x,[numeric(q,'official_percent') for q in r])],('NCHS benchmark: displayed estimates','Referência NCHS: estimativas publicadas'),('Outcome','Desfecho'),('Prevalence (%)','Prevalência (%)'),[('Python estimate','Estimativa Python'),('NCHS published','NCHS publicado')],{'barmode':'group'},('xaxis',x,[('Diagnosed','Diagnosticado'),('Undiagnosed','Não diagnosticado'),('Total','Total')]))
    metrics=read('metrics')
    for cohort,ident,title in [(MEC,'mec_ap',('Diagnosed diabetes: weighted AP','Diabetes autorrelatado: AP ponderada')),(FAST,'fasting_ap',('Glycemic flag: weighted AP','Alteração glicêmica: AP ponderada'))]:
        traces=[]
        for variant in ('B1','B2'):
            rows=[next(r for r in metrics if r['cohort']==cohort and r['variant']==variant and r['model']==m and r['scope']=='pooled_weighted') for m in MODEL_NAMES]
            traces.append(bar(list(range(4)),[numeric(r,'average_precision') for r in rows]))
        add(ident,traces,title,('Model','Modelo'),('Average precision','Average precision'),[('B1: interview','B1: entrevista'),('B2: plus exam','B2: mais exame')],{'barmode':'group'},('xaxis',list(range(4)),[(x,x) for x in MODEL_NAMES.values()]))
    curve=read('curve_grid')
    for ident,title,xlab,ylab,xkey,ykey in [('fasting_roc',('Glycemic flag: ROC (fixed grid)','Alteração glicêmica: ROC (grade fixa)'),('False positive rate','Taxa de falsos positivos'),('True positive rate','Taxa de verdadeiros positivos'),'fpr','tpr'),('fasting_pr',('Glycemic flag: PR (fixed grid)','Alteração glicêmica: PR (grade fixa)'),('Recall','Sensibilidade'),('Precision','Precisão'),'tpr','precision')]:
        traces=[];labels=[]
        for m,label in MODEL_NAMES.items():
            rows=[r for r in curve if r['cohort']==FAST and r['variant']=='B2' and r['model']==m and r[ykey]!='']
            traces.append(line([numeric(r,xkey) for r in rows],[numeric(r,ykey) for r in rows]));labels.append((label,label))
        add(ident,traces,title,xlab,ylab,labels,{'xaxis':{'range':[0,1]},'yaxis':{'range':[0,1]}})
    bins=read('calibration_bins');traces=[];labels=[]
    for m,label in MODEL_NAMES.items():
        rows=[r for r in bins if r['cohort']==FAST and r['variant']=='B2' and r['model']==m]
        traces.append(line([numeric(r,'predicted') for r in rows],[numeric(r,'observed') for r in rows],'markers'));labels.append((label,label))
    traces.append(line([0,1],[0,1]));labels.append(('Perfect calibration','Calibração perfeita'))
    add('fasting_calibration',traces,('Glycemic flag: calibration bins','Alteração glicêmica: classes de calibração'),('Mean predicted probability','Probabilidade média prevista'),('Observed fraction','Fração observada'),labels,{'xaxis':{'range':[0,1]},'yaxis':{'range':[0,1]}})
    imp=read('permutation_importance');rows=sorted([r for r in imp if r['cohort']==FAST and r['variant']=='B2'],key=lambda r:numeric(r,'mean'))
    terms={'age':('Age','Idade'),'sex':('Sex','Sexo'),'education':('Education','Escolaridade'),'income_ratio':('Income ratio','Renda/pobreza'),'smoking':('Smoking','Tabagismo'),'bmi':('BMI','IMC'),'waist':('Waist','Cintura'),'systolic':('Systolic BP','PAS'),'diastolic':('Diastolic BP','PAD')}
    idx=list(range(len(rows)));add('fasting_importance',[{'type':'bar','orientation':'h','x':[numeric(r,'mean') for r in rows],'y':idx}],('Logistic B2: held-out permutation importance','Logística B2: importância por permutação externa'),('Mean decrease in AP','Redução média de AP'),('Feature','Atributo'),layout={'margin':{'l':135,'r':25,'t':70,'b':85}},ticks=('yaxis',idx,[terms[r['feature']] for r in rows]))
    subgroup=read('subgroup_metrics');rows=[next(r for r in subgroup if r['cohort']==FAST and r['variant']=='B2' and r['model']=='logistic' and r['group']=='age_group' and r['category']==a) for a in AGE]
    add('fasting_age_performance',[bar([0,1,2],[100*numeric(r,k) for r in rows]) for k in ('sensitivity','specificity')],('Logistic B2: age-group performance','Logística B2: desempenho por idade'),('Age group','Faixa etária'),('Rate (%)','Taxa (%)'),[('Sensitivity','Sensibilidade'),('Specificity','Especificidade')],{'barmode':'group','yaxis':{'range':[0,100]}},('xaxis',[0,1,2],[(a,a) for a in AGE]))
    rows=[r for r in read('odds_ratios') if r['weight']=='WTMEC2YR' and r['term']!='intercept'];idx=list(range(len(rows)))
    terms={'age_per_10_years':('Age / 10 years','Idade / 10 anos'),'female_vs_male':('Female vs male','Feminino vs masculino'),'college_vs_less':('College vs less','Superior vs menos'),'income_ratio_per_unit':('Income ratio / unit','Renda/pobreza / unidade'),'former_vs_never':('Former vs never','Ex-fumante vs nunca'),'current_vs_never':('Current vs never','Fumante vs nunca'),'bmi_per_5_units':('BMI / 5 units','IMC / 5 unidades'),'systolic_per_10_mmhg':('Systolic / 10 mmHg','PAS / 10 mmHg')}
    x=[numeric(r,'odds_ratio') for r in rows]
    add('odds_ratios',[{'type':'scatter','mode':'markers','x':x,'y':idx,'error_x':{'type':'data','symmetric':False,'array':[numeric(r,'ci_high')-v for r,v in zip(rows,x)],'arrayminus':[v-numeric(r,'ci_low') for r,v in zip(rows,x)]}}],('Adjusted odds ratios: exploratory','Razões de chances ajustadas: exploratórias'),('Odds ratio (log scale)','Razão de chances (escala log)'),('Term','Termo'),layout={'xaxis':{'type':'log'},'margin':{'l':160,'r':25,'t':70,'b':85},'shapes':[{'type':'line','xref':'x','x0':1,'x1':1,'yref':'paper','y0':0,'y1':1,'line':{'dash':'dot','width':1}}]},ticks=('yaxis',idx,[terms[r['term']] for r in rows]))
    return specs,messages
