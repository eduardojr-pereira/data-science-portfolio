"""Responsibility: Prepare localized chart specifications from accepted aggregate CSVs.
Boundaries: No training, source acquisition, Git writes or alternate presentation engine.
"""
import csv, json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PALETTE='ep-muted-pastel'
CHARTS=('pca_variance','cultivar_centroids','quality_benchmark','quality_recall','leakage_diagnostic','sensory_omnibus','wtp_distribution','retail_class_summary','retail_specifications')

def chart_set(project=ROOT):
    tables=Path(project)/'outputs/tables'; specs={}; messages={'en':{},'pt-BR':{}}
    def rows(n):
        with (tables/(n+'.csv')).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
    def add(ident,traces,title,x,y,ticks=None,labels=(),layout=None,percent=False):
        def msg(k,pair):
            k=f'content.wine.chart.{ident}.{k}'
            for lang,val in zip(messages,pair):messages[lang][k]=val
            return k
        lay={'height':440,'autosize':True,'margin':{'l':85,'r':25,'t':70,'b':100},**(layout or {})}
        tx={'title.text':msg('title',title),'xaxis.title.text':msg('x',x),'yaxis.title.text':msg('y',y)}
        if ticks is not None:
            lay.setdefault('xaxis',{}).update(tickmode='array',tickvals=list(range(len(ticks))))
            tx['xaxis.ticktext']=[msg(f'tick_{i}',pair) for i,pair in enumerate(ticks)]
        if percent:lay.setdefault('yaxis',{}).update(tickformat='.0%')
        specs[ident+'.json']={'figure':{'data':traces,'layout':lay},'translations':{'layout':tx,'traces':[{'index':i,'fields':{'name':msg(f'trace_{i}',pair)}} for i,pair in enumerate(labels)]},'colors':[{'trace':i,'path':'line.color' if t.get('mode')=='lines+markers' else 'marker.color','palette':PALETTE,'index':i} for i,t in enumerate(traces)],'palette':PALETTE}
    def bar(r,key):return {'type':'bar','x':list(range(len(r))),'y':[float(v[key]) for v in r]}
    def same(v):return (str(v),str(v))
    r=rows('pca_variance');add('pca_variance',[bar(r,'variance_share')],('PCA explained variance','Variância explicada pelo PCA'),('Component','Componente'),('Variance share','Proporção da variância'),[same(v['component']) for v in r],percent=True)
    r=rows('cultivar_centroids');add('cultivar_centroids',[{'type':'scatter','mode':'markers','x':[float(v['pc1'])],'y':[float(v['pc2'])],'marker':{'size':13}} for v in r],('Descriptive PCA centroids','Centroides do PCA descritivo'),('PC1','CP1'),('PC2','CP2'),labels=[(f"Cultivar {v['cultivar']}",f"Cultivar {v['cultivar']}") for v in r],layout={'showlegend':True})
    r=rows('quality_benchmark'); names={'Median':'Mediana','Cumulative logits':'Logits cumulativos','R2 nested selection':'R2 seleção aninhada','R3 weighted ordinal':'R3 ordinal ponderado','R4 unadjusted':'R4 sem ajuste','R4 tuned thresholds':'R4 limiares ajustados'}
    add('quality_benchmark',[bar(r,'accuracy')],('Grouped OOF exact accuracy','Acurácia exata OOF agrupada'),('Model','Modelo'),('Accuracy','Acurácia'),[(v['model'],names.get(v['model'],v['model'])) for v in r],percent=True,layout={'margin':{'l':85,'r':25,'t':70,'b':155},'xaxis':{'tickangle':-30}})
    r=rows('quality_recall');add('quality_recall',[bar(r,'recall')],('Recall by original quality score','Recall por nota original'),('Quality score','Nota de qualidade'),('Recall','Recall'),[same(v['quality']) for v in r],percent=True)
    r=rows('leakage_diagnostic');add('leakage_diagnostic',[bar(r,'accuracy')],('Diagnostic only: random folds','Somente diagnóstico: folds aleatórios'),('Profile overlap','Sobreposição de perfis'),('Accuracy','Acurácia'),[('All folds','Todos os folds'),('Seen profile','Já visto'),('Unseen profile','Não visto')],percent=True,layout={'xaxis':{'tickangle':0}})
    r=rows('sensory_omnibus');add('sensory_omnibus',[bar(r,'p_holm')],('Friedman tests: Holm-adjusted p-values','Testes de Friedman: valores p ajustados por Holm'),('Response code','Código da resposta'),('Adjusted p-value','Valor p ajustado'),[same(v['variable']) for v in r])
    r=rows('wtp_distribution');add('wtp_distribution',[bar(r,'n')],('Willingness to pay: zero and positive bids','Disposição a pagar: lances zero e positivos'),('Bid','Lance'),('Responses','Respostas'),[('Zero','Zero'),('Positive','Positivo')])
    r=rows('retail_class_summary'); country={'France':'França','Italy':'Itália','Canada':'Canadá','USA':'EUA','Australia':'Austrália','Chile':'Chile','Spain':'Espanha','Argentina':'Argentina','Germany':'Alemanha','New Zealand':'Nova Zelândia','Japan':'Japão'}
    def pt_class(s):
        if s=='Other (small groups)':return 'Outros (grupos pequenos)'
        if s=='Port Wine':return 'Vinho do Porto'
        if s=='Prosecco Wine':return 'Prosecco'
        if s=='Japan Sake':return 'Japão — saquê'
        for en,pt in country.items():
            if s.startswith(en+' '):
                suffix=s[len(en)+1:];bc='';
                if suffix.startswith('- BC '):bc=' — BC';suffix=suffix[5:]
                return pt+bc+' — '+{'Red Wine':'tinto','White Wine':'branco','Rose Wine':'rosé','Sparkling Wine':'espumante','Champagne Wine':'champanhe'}[suffix]
        raise ValueError(s)
    add('retail_class_summary',[bar(r,'median')],('Median posted catalog price (CAD)','Preço mediano registrado no catálogo (CAD)'),('Source category','Categoria da fonte'),('CAD','CAD'),[(v['wine_class'],pt_class(v['wine_class'])) for v in r],layout={'height':570,'margin':{'l':85,'r':25,'t':70,'b':210},'xaxis':{'tickangle':-60}})
    r=rows('retail_specifications');order=['class_only','origin_only','both']; traces=[]
    for sample in ['source_taxonomy','without_japan_sake']:
        sub=[v for v in r if v['sample']==sample];traces.append({'type':'bar','x':[order.index(v['specification']) for v in sub],'y':[float(v['r_squared']) for v in sub]})
    add('retail_specifications',traces,('Hedonic specification sensitivity','Sensibilidade das especificações hedônicas'),('Specification','Especificação'),('R² (log price)','R² (log do preço)'),[('Class only','Só categoria'),('Origin only','Só origem'),('Both','Ambos')],[('Source taxonomy','Taxonomia original'),('Without Japan Sake','Sem saquê japonês')],layout={'barmode':'group','showlegend':True},percent=True)
    return specs,messages

def figure(chart_id, language='en', theme='light'):
    if chart_id not in CHARTS:raise ValueError(chart_id)
    sys.path.insert(0,str(ROOT.parent));from plotly_notebook import figure_bundle,MIME
    import plotly.graph_objects as go
    spec=json.loads((ROOT/'content/charts'/(chart_id+'.json')).read_text(encoding='utf-8'))
    data=figure_bundle(ROOT,'plot-'+chart_id.replace('_','-'),spec,locale=language,theme=theme)[MIME]
    return go.Figure(data=data['data'],layout=data['layout'])
