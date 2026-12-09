"""Responsibility: Produce WDBC Plotly chart specifications from analytical evidence.
Boundaries: No acquisition, fitting, threshold selection or publication.
"""
import numpy as np
from sklearn.metrics import roc_curve, precision_recall_curve

PALETTE = 'ep-muted-pastel'
MODELS = {'dummy': 'Dummy', 'logistic': 'Logistic regression', 'svm': 'SVM', 'forest': 'Random forest', 'selected': 'Inner-selected procedure'}
MODELS_PT = {'dummy': 'Dummy', 'logistic': 'Regressão logística', 'svm': 'SVM', 'forest': 'Floresta aleatória', 'selected': 'Procedimento selecionado internamente'}


def chart_set(counts, folds, predictions, calibration, confusion, importance):
    """Build a single bilingual spec set using list-valued numeric arrays."""
    specs, messages = {}, {'en': {}, 'pt-BR': {}}
    def key(ident, name, en, pt):
        k = f'content.breast_cancer.chart.{ident}.{name}'
        messages['en'][k], messages['pt-BR'][k] = en, pt
        return k
    def add(ident, traces, title, x, y, *, trace_labels=None, colors=None, layout=None, ticks=None):
        fields = {'title.text': key(ident, 'title', *title), 'xaxis.title.text': key(ident, 'x', *x), 'yaxis.title.text': key(ident, 'y', *y)}
        ly = {'height': 420, 'autosize': True, 'margin': {'l': 75, 'r': 25, 't': 70, 'b': 80}, **(layout or {})}
        if ticks:
            for axis, values, labels in ticks:
                ly.setdefault(axis, {}).update(tickmode='array', tickvals=values)
                fields[f'{axis}.ticktext'] = [key(ident, f'{axis}_tick_{i}', *label) for i, label in enumerate(labels)]
        tr = []
        for i, label in enumerate(trace_labels or []):
            tr.append({'index': i, 'fields': {'name': key(ident, f'trace_{i}', *label)}})
        specs[f'{ident}.json'] = {'figure': {'data': traces, 'layout': ly}, 'translations': {'layout': fields, 'traces': tr}, 'colors': colors or [], 'palette': PALETTE}
    def color(i, path, index):
        return {'trace': i, 'path': path, 'palette': PALETTE, 'index': index}
    add('class_distribution', [{'type':'bar','x':[0,1],'y':[int(counts[0]),int(counts[1])], 'text':[str(counts[0]),str(counts[1])], 'textposition':'outside'}], ('Diagnosis distribution','Distribuição do diagnóstico'), ('Diagnosis','Diagnóstico'), ('Records','Registros'), colors=[color(0,'marker.color',[0,2])], ticks=[('xaxis',[0,1],[('Benign','Benigno'),('Malignant','Maligno')])])
    names = list(MODELS)
    labels = [(MODELS[m], MODELS_PT[m]) for m in names]
    for ident, title, xlabel, ylabel, calc in [
        ('roc_curves',('Outer-fold ROC curves','Curvas ROC dos folds externos'),('False positive rate','Taxa de falsos positivos'),('True positive rate','Taxa de verdadeiros positivos'),roc_curve),
        ('precision_recall_curves',('Outer-fold precision–recall curves','Curvas precisão–revocação dos folds externos'),('Recall','Revocação'),('Precision','Precisão'),precision_recall_curve)]:
        traces=[]
        for i,m in enumerate(names):
            sub=predictions[predictions.model==m].sort_values('row_position')
            a,b,_=calc(sub.actual,sub.probability)
            x,y=(a,b) if ident=='roc_curves' else (b[::-1],a[::-1])
            traces.append({'type':'scatter','mode':'lines','x':x.tolist(),'y':y.tolist(),'line':{'dash':['dot','solid','dash','dashdot','longdash'][i]}})
        add(ident,traces,title,xlabel,ylabel,trace_labels=labels,colors=[color(i,'line.color',i) for i in range(len(names))],layout={'xaxis':{'range':[0,1]},'yaxis':{'range':[0,1.02]}})
    traces=[]
    for i,metric in enumerate(['average_precision','roc_auc']):
        means=[float(folds.loc[folds.model==m,metric].mean()) for m in names]
        sd=[float(folds.loc[folds.model==m,metric].std(ddof=1)) for m in names]
        traces.append({'type':'bar','x':list(range(len(names))),'y':means,'error_y':{'type':'data','array':sd,'visible':True}})
    add('fold_comparison',traces,('Outer-fold mean ± SD','Média ± DP dos folds externos'),('Model / procedure','Modelo / procedimento'),('Score','Escore'),trace_labels=[('Average precision','Precisão média'),('ROC AUC','ROC AUC')],colors=[color(0,'marker.color',0),color(1,'marker.color',2)],layout={'barmode':'group','yaxis':{'range':[0,1.10]}},ticks=[('xaxis',list(range(len(names))),labels)])
    traces=[]
    for m in names:
        sub=calibration[calibration.model==m].sort_values('bin')
        traces.append({'type':'scatter','mode':'lines+markers','x':sub.mean_probability.tolist(),'y':sub.observed_fraction.tolist(),'marker':{'symbol':['circle','square','diamond','triangle-up','cross'][names.index(m)]}})
    traces.append({'type':'scatter','mode':'lines','x':[0,1],'y':[0,1],'line':{'dash':'dot'}})
    add('calibration_curves',traces,('Reliability on outer-fold predictions','Calibração nas predições dos folds externos'),('Mean probability','Probabilidade média'),('Observed malignant fraction','Fração maligna observada'),trace_labels=labels+[('Ideal reference','Referência ideal')],colors=[color(i,'line.color',i) for i in range(6)],layout={'xaxis':{'range':[0,1]},'yaxis':{'range':[0,1]}})
    z=[[int(confusion.loc[0,0]),int(confusion.loc[0,1])],[int(confusion.loc[1,0]),int(confusion.loc[1,1])]]
    add('selected_confusion',[{'type':'heatmap','z':z,'x':[0,1],'y':[0,1],'text':[[str(v) for v in row] for row in z],'texttemplate':'%{text}','showscale':False}],('Inner-selected procedure — threshold 0.5','Procedimento selecionado internamente — limiar 0,5'),('Predicted diagnosis','Diagnóstico previsto'),('Actual diagnosis','Diagnóstico real'),colors=[{'trace':0,'path':'colorscale','palette':'nuuk'}],ticks=[(a,[0,1],[('Benign','Benigno'),('Malignant','Maligno')]) for a in ('xaxis','yaxis')])
    top=importance.sort_values('mean_decrease_ap',ascending=False).head(10).sort_values('mean_decrease_ap')
    add('permutation_importance',[{'type':'bar','orientation':'h','x':top.mean_decrease_ap.tolist(),'y':top.feature.tolist(),'error_x':{'type':'data','array':top.sd_across_folds.tolist(),'visible':True}}],('Outer-test permutation importance — top 10','Importância por permutação nos testes externos — 10 maiores'),('Mean decrease in average precision','Redução média da precisão média'),('Feature identifier','Identificador do atributo'),colors=[color(0,'marker.color',0)],layout={'margin':{'l':160,'r':30,'t':75,'b':70}})
    return specs, messages
