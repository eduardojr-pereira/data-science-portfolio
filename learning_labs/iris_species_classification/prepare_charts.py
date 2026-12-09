"""Responsibility: Prepare chart specifications from an executed analytical namespace.
Boundaries: No publication, shared builder changes or implicit notebook execution.
"""
import json
from pathlib import Path
import numpy as np

P = 'content.iris.'
MUTED = 'ep-muted-pastel'
LIPARI = 'ep-lipari-adapted'
CHARTS = {
    'feature_distributions': ('Feature distributions', 'Distribuições das variáveis'),
    'feature_boxplots': ('Feature box plots', 'Diagramas de caixa'),
    'petal_scatter': ('Petal measurements', 'Medidas das pétalas'),
    'pairplot': ('Pairwise feature relationships', 'Relações entre variáveis'),
    'correlation_matrix': ('Correlation matrix', 'Matriz de correlação'),
    'knn_validation': ('KNN validation', 'Validação do KNN'),
    'model_comparison': ('Model comparison', 'Comparação de modelos'),
    'decision_tree': ('Decision tree', 'Árvore de decisão'),
    'confusion_matrix': ('Confusion matrix', 'Matriz de confusão'),
    'pca_explained_variance': ('PCA explained variance', 'Variância explicada pela PCA'),
    'pca_projection_2d': ('PCA projection in two dimensions', 'Projeção PCA em duas dimensões'),
    'pca_projection_3d': ('PCA projection in three dimensions', 'Projeção PCA em três dimensões'),
    'decision_boundaries': ('Two-feature decision boundaries', 'Fronteiras de decisão com duas variáveis'),
    'cluster_evaluation': ('Cluster evaluation', 'Avaliação dos agrupamentos'),
    'cluster_projection': ('Cluster projection', 'Projeção dos agrupamentos'),
}
FEATURE_NAMES = {'sepal_length': ('Sepal length (cm)', 'Comprimento da sépala (cm)'), 'sepal_width': ('Sepal width (cm)', 'Largura da sépala (cm)'), 'petal_length': ('Petal length (cm)', 'Comprimento da pétala (cm)'), 'petal_width': ('Petal width (cm)', 'Largura da pétala (cm)')}
MODEL_NAMES = {'Dummy': ('Dummy classifier', 'Classificador de referência'), 'KNN': ('KNN', 'KNN'), 'Decision Tree': ('Decision tree', 'Árvore de decisão'), 'Logistic Regression': ('Logistic regression', 'Regressão logística'), 'Gaussian Naive Bayes': ('Gaussian Naive Bayes', 'Naive Bayes gaussiano'), 'SVM': ('SVM', 'SVM'), 'MLP': ('MLP', 'MLP')}
SYMBOLS = ['circle', 'square', 'triangle-up']

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)+'\n', encoding='utf-8')

def register(messages, key, en, pt):
    key = P + key
    for lang, val in [('en', en), ('pt-BR', pt)]:
        if key in messages[lang] and messages[lang][key] != val:
            raise ValueError('Translation collision: '+key)
        messages[lang][key] = val
    return key

class Chart:
    def __init__(self, name, messages, height=470, palette=MUTED):
        self.name, self.messages = name, messages
        self.data, self.colors, self.lt, self.tt = [], [], {}, []
        self.layout = {'height':height, 'autosize':True, 'margin':{'l':65,'r':30,'t':80,'b':85}, 'legend':{'orientation':'h','x':0,'y':-0.20}}
        self.palette = palette
        self.layout_text('title.text', *CHARTS[name])
    def key(self, key, en, pt):
        return register(self.messages, 'chart.'+self.name+'.'+key, en, pt)
    @staticmethod
    def put(obj,path,value):
        import re
        parts=re.sub(r'\[(\d+)\]',r'.\1',path).split('.')
        for p in parts[:-1]:
            if isinstance(obj,list): obj=obj[int(p)]
            else: obj=obj.setdefault(p,{})
        obj[parts[-1]]=value
    def layout_text(self,path,en,pt):
        self.put(self.layout,path,en)
        self.lt[path]=self.key(path.replace('[','_').replace(']','').replace('.','_'),en,pt)
    def ticktext(self,axis,values,pairs):
        self.layout.setdefault(axis,{}).update(tickmode='array',tickvals=list(values),ticktext=[p[0] for p in pairs])
        self.lt[axis+'.ticktext']=[self.key(axis+'_tick_'+str(i),*p) for i,p in enumerate(pairs)]
    def trace(self, trace, *, label=None, hover=None, color=None, scale=None, line=False):
        i=len(self.data); fields={}
        if label:
            trace['name']=label[0];fields['name']=self.key('trace_'+str(i)+'_name',*label)
        if hover:
            trace['hovertemplate']=hover[0];fields['hovertemplate']=self.key('trace_'+str(i)+'_hover',*hover)
        if color is not None:
            pal,idx=color
            self.colors.append({'trace':i,'path':'line.color' if line else 'marker.color','palette':pal,'index':idx})
        if scale:
            self.colors.append({'trace':i,'path':'colorscale','palette':scale})
        if fields:self.tt.append({'index':i,'fields':fields})
        self.data.append(trace)
    def axes(self, row=0,col=0,rows=1,cols=1,x=None,y=None):
        i=row*cols+col+1;s='' if i==1 else str(i)
        gx=.08 if cols<=2 else .045;gy=.14 if rows<=2 else .065
        w=(1-(cols-1)*gx)/cols;h=(1-(rows-1)*gy)/rows
        left=col*(w+gx);bottom=(rows-1-row)*(h+gy)
        self.layout['xaxis'+s]={'domain':[left,min(1,left+w)],'anchor':'y'+s,'automargin':True}
        self.layout['yaxis'+s]={'domain':[bottom,min(1,bottom+h)],'anchor':'x'+s,'automargin':True}
        if x:self.layout_text('xaxis'+s+'.title.text',*x)
        if y:self.layout_text('yaxis'+s+'.title.text',*y)
        return {'xaxis':'x'+s,'yaxis':'y'+s}
    def annotation(self, x,y,pair):
        a=self.layout.setdefault('annotations',[]);i=len(a)
        a.append({'xref':'paper','yref':'paper','x':x,'y':y,'showarrow':False,'text':pair[0],'xanchor':'center','yanchor':'bottom'})
        self.layout_text(f'annotations[{i}].text',*pair)
    def save(self, root):
        spec={'figure':{'data':self.data,'layout':self.layout},'translations':{'layout':self.lt,'traces':self.tt},'colors':self.colors,'palette':self.palette}
        root[self.name] = spec

def refine_presentation(specs, messages):
    """Apply responsive presentation metadata; never alter analytical coordinates."""
    from copy import deepcopy
    prefix = 'content.iris.chart.'
    def load(name):
        return specs[name]
    def save(name, spec):
        specs[name] = spec
    def add(key, en, pt):
        for lang,val in [('en',en),('pt-BR',pt)]: messages[lang][key]=val
        return key
    for name,count in [('feature_distributions',4),('feature_boxplots',4),('decision_boundaries',4),('cluster_evaluation',2)]:
        if name not in specs: continue
        s=load(name); layout=s['figure']['layout'];layout.setdefault('meta',{})['uiPanels']={'mode':'stack','count':count,'panelHeight':260 if name!='decision_boundaries' else 290}
        if name=='decision_boundaries':
            layout['meta']['uiPanels']['annotationPanels']=list(range(count))
        if name=='feature_boxplots':
            for i in range(count):
                axis=layout['xaxis'+('' if i==0 else str(i+1))];axis['tickangle']=0
        save(name,s)
    if 'pairplot' in specs:
        name='pairplot';s=load(name);layout=s['figure']['layout'];base=prefix+name+'.responsive.'
        labels=list(FEATURE_NAMES.values()); keys=[add(base+'feature_'+str(i),*pair) for i,pair in enumerate(labels)]
        count=add(base+'count','Count','Contagem'); picker=add(base+'picker','Select feature relationship','Selecionar relação entre variáveis')
        short=[('Sepal L.','C. sépala'),('Sepal W.','L. sépala'),('Petal L.','C. pétala'),('Petal W.','L. pétala')]
        panels=[]
        for row in range(4):
            for col in range(4):
                i=row*4+col
                label=add(base+'panel_'+str(i), *( (f'{short[col][lang]} — dist.') if row==col else f'{short[col][lang]} × {short[row][lang]}' for lang in range(2)))
                panels.append({'label':label,'x':keys[col],'y':count if row==col else keys[row]})
        layout.setdefault('meta',{})['uiPanels']={'mode':'select','count':16,'panelHeight':340,'initial':14,'picker':picker,'panels':panels}
        save(name,s)
    if 'decision_tree' in specs:
        name='decision_tree';s=load(name)
        for i in (1,3):
            t=s['figure']['data'][i];key=next(x['fields']['text'] for x in s['translations']['traces'] if x['index']==i)
            for lang in ('en','pt-BR'):
                messages[lang][key]=messages[lang][key].replace(' (cm) ≤','<br>(cm) ≤')
            t['text']=messages['en'][key];t['textfont']={'size':10}
        s['figure']['layout']['height']=490
        s['figure']['layout']['margin'].update(l=25,r=25,b=35)
        s['figure']['layout']['yaxis']['range']=[-2.3,.5]
        save(name,s)
    if 'model_comparison' in specs:
        name='model_comparison';s=load(name);t=s['figure']['data'][0];t['texttemplate']='%{x:.5f}';t['hovertemplate']=t['hovertemplate'].replace(':.4f',':.5f')
        t.update(textposition=['inside' if x>=.5 else 'outside' for x in t['x']],insidetextanchor='start',textangle=0,textfont={'size':12})
        key=s['translations']['traces'][0]['fields']['hovertemplate']
        for lang in ('en','pt-BR'):messages[lang][key]=messages[lang][key].replace(':.4f',':.5f')
        save(name,s)
    if 'correlation_matrix' in specs:
        name='correlation_matrix';s=load(name);layout=s['figure']['layout'];short=[('Sepal L.','C. sépala'),('Sepal W.','L. sépala'),('Petal L.','C. pétala'),('Petal W.','L. pétala')]
        keys=[add(prefix+name+'.responsive.short_'+str(i),*pair) for i,pair in enumerate(short)]
        layout.setdefault('meta',{})['uiShortTicks']={'xaxis':keys,'yaxis':keys}
        # The derived label matrix contains no new measurements; keep all coordinates and r values intact.
        t=s['figure']['data'][0]; full=list(FEATURE_NAMES.values());t['customdata']=[[[full[x][0],full[y][0],full[x][1],full[y][1]] for x in range(4)] for y in range(4)]
        key=s['translations']['traces'][0]['fields']['hovertemplate']; messages['en'][key]='%{customdata[0]} × %{customdata[1]}<br>Pearson r: %{z:.3f}<extra></extra>';messages['pt-BR'][key]='%{customdata[2]} × %{customdata[3]}<br>Pearson r: %{z:.3f}<extra></extra>';t['hovertemplate']=messages['en'][key]
        save(name,s)

def prepare(ns, names=None):
    requested=set(CHARTS if names is None else names)
    if not requested or not requested <= set(CHARTS): raise ValueError('Unknown chart selection')
    root={}
    messages={'en':{},'pt-BR':{}}
    species=list(ns['SPECIES']);features=list(ns['FEATURES']);X=ns['X_train'];y=np.asarray(ns['y_train']); coords=ns.get('coords');var=ns.get('variance');models=list(ns.get('models',{})); model_ids={m:i for i,m in enumerate(models)}
    def species_scatter(c,x,z,ax=None,legend=True,size=8):
        for i,s in enumerate(species):
            mask=y==i
            c.trace({'type':'scatter','mode':'markers','x':np.asarray(x)[mask].tolist(),'y':np.asarray(z)[mask].tolist(),'name':s,'legendgroup':s,'showlegend':legend,'marker':{'symbol':SYMBOLS[i],'size':size,'opacity':.8},**(ax or {})},color=(MUTED,i),hover=('%{fullData.name}<br>x: %{x:.2f}<br>y: %{y:.2f}<extra></extra>','%{fullData.name}<br>x: %{x:.2f}<br>y: %{y:.2f}<extra></extra>'))
    def hist(c,f,ax,bins,legend):
        edges=np.histogram_bin_edges(X[f],bins=bins);centers=(edges[:-1]+edges[1:])/2
        for i,s in enumerate(species):
            count=np.histogram(X.loc[y==i,f],bins=edges)[0]
            c.trace({'type':'scatter','mode':'lines+markers','x':centers.tolist(),'y':count.tolist(),'name':s,'legendgroup':s,'showlegend':legend,'line':{'shape':'hvh','dash':['solid','dash','dot'][i]},'marker':{'symbol':SYMBOLS[i],'size':5},**ax},color=(MUTED,i),line=True,hover=('%{fullData.name}<br>Bin center: %{x:.2f}<br>Count: %{y}<extra></extra>','%{fullData.name}<br>Centro do intervalo: %{x:.2f}<br>Contagem: %{y}<extra></extra>'))
    if 'feature_distributions' in requested:
        c=Chart('feature_distributions',messages,620)
        for i,f in enumerate(features):hist(c,f,c.axes(i//2,i%2,2,2,FEATURE_NAMES[f],('Count','Contagem')),12,i==0)
        c.save(root)
    if 'feature_boxplots' in requested:
        c=Chart('feature_boxplots',messages,650)
        for j,f in enumerate(features):
            ax=c.axes(j//2,j%2,2,2,None,FEATURE_NAMES[f])
            for i,s in enumerate(species):
                c.trace({'type':'box','x':[s]*int((y==i).sum()),'y':X.loc[y==i,f].tolist(),'name':s,'legendgroup':s,'showlegend':j==0,'boxpoints':'outliers','marker':{'symbol':SYMBOLS[i]},**ax},color=(MUTED,i))
        c.save(root)
    if 'petal_scatter' in requested:
        c=Chart('petal_scatter',messages);ax=c.axes(x=FEATURE_NAMES['petal_length'],y=FEATURE_NAMES['petal_width']);species_scatter(c,X.petal_length,X.petal_width,ax);c.save(root)
    if 'pairplot' in requested:
        c=Chart('pairplot',messages,880);c.layout['margin'].update(l=65,r=20,t=85,b=95)
        for i,a in enumerate(features):
            for j,b in enumerate(features):
                ax=c.axes(i,j,4,4,FEATURE_NAMES[b] if i==3 else None,FEATURE_NAMES[a] if j==0 and i!=j else (('Count','Contagem') if i==j and j==0 else None))
                if i==j:hist(c,a,ax,10,i==0)
                else:species_scatter(c,X[b],X[a],ax,False,5)
                if i!=3:c.layout['xaxis'+('' if i*4+j==0 else str(i*4+j+1))]['showticklabels']=False
        c.save(root)
    if 'correlation_matrix' in requested:
        c=Chart('correlation_matrix',messages,510);c.axes();pairs=[FEATURE_NAMES[f] for f in features];c.ticktext('xaxis',features,pairs);c.ticktext('yaxis',features,pairs);c.layout['yaxis']['autorange']='reversed';c.trace({'type':'heatmap','x':features,'y':features,'z':ns['corr'].to_numpy().tolist(),'zmin':-1,'zmax':1,'zmid':0,'texttemplate':'%{z:.2f}','colorbar':{'title':{'text':'r'}}},scale='vik',hover=('Pearson r: %{z:.3f}<extra></extra>','r de Pearson: %{z:.3f}<extra></extra>'));c.save(root)
    if 'knn_validation' in requested:
        c=Chart('knn_validation',messages,470,LIPARI);c.axes(x=('Number of neighbors','Número de vizinhos'),y=('Macro F1','F1 macro'));r=ns['knn_results'];ks=r['param_kneighborsclassifier__n_neighbors'].astype(int).tolist()
        for i,(column,label) in enumerate([('mean_test_f1_macro',('Validation','Validação')),('mean_train_f1_macro',('Training','Treinamento'))]):
            trace={'type':'scatter','mode':'lines+markers','x':ks,'y':r[column].tolist(),'line':{'dash':['solid','dash'][i]},'marker':{'symbol':['circle','square'][i]}}
            if i==0:trace['error_y']={'type':'data','array':r.std_test_f1_macro.tolist(),'visible':True}
            c.trace(trace,label=label,color=(LIPARI,i),line=True)
        c.save(root)
    if 'model_comparison' in requested:
        c=Chart('model_comparison',messages,530,LIPARI);c.axes(x=('Mean CV macro F1','F1 macro médio na validação cruzada'));r=ns['comparison'];names=r.model.tolist();c.ticktext('yaxis',names,[MODEL_NAMES[n] for n in names]);c.layout['yaxis'].update(autorange='reversed',categoryorder='array',categoryarray=names);c.layout['xaxis']['range']=[0,1.08];c.trace({'type':'bar','orientation':'h','x':r.cv_macro_f1.tolist(),'y':names,'error_x':{'type':'data','array':r.cv_f1_sd.tolist(),'visible':True},'texttemplate':'%{x:.3f}','textposition':'auto','showlegend':False},color=(LIPARI,[model_ids[n] for n in names]),hover=('Mean macro F1: %{x:.4f}<extra></extra>','F1 macro médio: %{x:.4f}<extra></extra>'));c.save(root)
    if 'decision_tree' in requested:
        c=Chart('decision_tree',messages,680,LIPARI);t=ns['searches']['Decision Tree'].best_estimator_.tree_;positions={};leaf=[0]
        def place(i,depth=0):
            l,r=int(t.children_left[i]),int(t.children_right[i]);
            if l<0: x=leaf[0];leaf[0]+=1
            else:x=(place(l,depth+1)+place(r,depth+1))/2
            positions[i]=(x,-depth);return x
        place(0);ex=[];ey=[]
        for i,(x,z) in positions.items():
            for child in [int(t.children_left[i]),int(t.children_right[i])]:
                if child>=0:ex.extend([x,positions[child][0],None]);ey.extend([z,positions[child][1],None])
        c.axes();c.layout['xaxis'].update(visible=False,range=[-.7,leaf[0]-.3]);c.layout['yaxis'].update(visible=False,range=[min(z for x,z in positions.values())-.6,.7]);c.trace({'type':'scatter','mode':'lines','x':ex,'y':ey,'hoverinfo':'skip','showlegend':False},color=(LIPARI,4),line=True)
        for i in range(t.node_count):
            x,z=positions[i];cls=int(np.argmax(t.value[i]));f=int(t.feature[i]);name=species[cls];samples=int(t.n_node_samples[i]);pair=(f'{FEATURE_NAMES[features[f]][0]} ≤ {t.threshold[i]:.2f}' if f>=0 else name,f'{FEATURE_NAMES[features[f]][1]} ≤ {t.threshold[i]:.2f}' if f>=0 else name)
            c.trace({'type':'scatter','mode':'markers+text','x':[x],'y':[z],'text':pair[0],'textposition':'top center','marker':{'size':16,'symbol':'square' if f>=0 else SYMBOLS[cls]},'showlegend':False,'name':name,'customdata':[[samples]]},color=(MUTED,cls),hover=('Samples: %{customdata[0]}<br>Majority: %{fullData.name}<extra></extra>','Amostras: %{customdata[0]}<br>Maioria: %{fullData.name}<extra></extra>'))
            c.tt[-1]['fields']['text']=c.key('node_'+str(i),*pair)
        c.save(root)
    if 'confusion_matrix' in requested:
        c=Chart('confusion_matrix',messages,480);c.axes(x=('Predicted species','Espécie prevista'),y=('Actual species','Espécie observada'));c.layout['yaxis']['autorange']='reversed';c.trace({'type':'heatmap','x':species,'y':species,'z':ns['cm'].tolist(),'zmin':0,'texttemplate':'%{z}'},scale='nuuk',hover=('Actual: %{y}<br>Predicted: %{x}<br>Count: %{z}<extra></extra>','Observada: %{y}<br>Prevista: %{x}<br>Contagem: %{z}<extra></extra>'));c.save(root)
    if 'pca_explained_variance' in requested:
        c=Chart('pca_explained_variance',messages,430,LIPARI);c.axes(y=('Explained variance (%)','Variância explicada (%)'));c.trace({'type':'bar','x':['PC1','PC2','PC3'],'y':(var*100).tolist(),'texttemplate':'%{y:.2f}%','textposition':'auto','showlegend':False},color=(LIPARI,0));c.save(root)
    if 'pca_projection_2d' in requested:
        c=Chart('pca_projection_2d',messages);c.axes(x=(f'PC1 ({var[0]:.1%})',f'PC1 ({var[0]:.1%})'),y=(f'PC2 ({var[1]:.1%})',f'PC2 ({var[1]:.1%})'));species_scatter(c,coords[:,0],coords[:,1]);c.save(root)
    if 'pca_projection_3d' in requested:
        c=Chart('pca_projection_3d',messages,560);c.layout['scene']={a+'axis':{'title':{'text':'PC'+str(i+1)}} for i,a in enumerate('xyz')}
        for i,s in enumerate(species):
            mask=y==i;c.trace({'type':'scatter3d','mode':'markers','x':coords[mask,0].tolist(),'y':coords[mask,1].tolist(),'z':coords[mask,2].tolist(),'name':s,'marker':{'size':5,'symbol': ['circle','square','diamond'][i]}},color=(MUTED,i))
        c.save(root)
    if 'decision_boundaries' in requested:
        c=Chart('decision_boundaries',messages,780);xx,yy=ns['xx'],ns['yy'];grids=ns['boundary_grids'];
        for j,(model,zz) in enumerate(grids.items()):
            ax=c.axes(j//2,j%2,2,2,FEATURE_NAMES['petal_length'],FEATURE_NAMES['petal_width']);s='' if j==0 else str(j+1);xd=c.layout['xaxis'+s]['domain'];yd=c.layout['yaxis'+s]['domain'];c.annotation(sum(xd)/2,yd[1],MODEL_NAMES[model]);
            # Render every second mesh point, preserving the predicted category of each displayed point.
            xs,ys,zs=xx[::2,::2],yy[::2,::2],zz[::2,::2]
            for i,sp in enumerate(species):
                mask=zs==i;c.trace({'type':'scattergl','mode':'markers','x':xs[mask].tolist(),'y':ys[mask].tolist(),'name':sp,'legendgroup':sp,'showlegend':False,'hoverinfo':'skip','marker':{'size':4,'symbol':'square','opacity':.22},**ax},color=(MUTED,i))
            species_scatter(c,X.petal_length,X.petal_width,ax,j==0,6)
        c.save(root)
    if 'cluster_evaluation' in requested:
        c=Chart('cluster_evaluation',messages,500,LIPARI);r=ns['cluster_scores'];
        for i,(col,pair) in enumerate([('inertia',('Inertia','Inércia')),('silhouette',('Silhouette score','Índice silhouette'))]):
            ax=c.axes(0,i,1,2,('Clusters','Grupos'),pair);c.trace({'type':'scatter','mode':'lines+markers','x':r.k.tolist(),'y':r[col].tolist(),'showlegend':False,**ax},label=pair,color=(LIPARI,i),line=True)
        c.save(root)
    if 'cluster_projection' in requested:
        c=Chart('cluster_projection',messages,510,LIPARI);c.axes(x=('PC1','PC1'),y=('PC2','PC2'));km=ns['km3'];cent=ns['cluster_projection'];
        for i in range(3):
            mask=km.labels_==i;c.trace({'type':'scatter','mode':'markers','x':coords[mask,0].tolist(),'y':coords[mask,1].tolist(),'marker':{'symbol':SYMBOLS[i],'size':8}},label=(f'Cluster {i}',f'Grupo {i}'),color=(LIPARI,i))
        c.trace({'type':'scatter','mode':'markers','x':cent[:,0].tolist(),'y':cent[:,1].tolist(),'marker':{'symbol':'x','size':15}},label=('Centroids','Centroides'),color=(LIPARI,4));c.save(root)
    assert set(root)==requested
    refine_presentation(root, messages)
    return root,messages


def generate(ns, root):
    """Explicit export from a completed analytical namespace; never executes it."""
    specs,messages=prepare(ns)
    for name,spec in specs.items(): write_json(root/'content/charts'/f'{name}.json',spec)
    return messages


def render_section(project, names, namespace, registry, dictionary):
    from plotly_notebook import display_chart
    specs,messages=prepare(namespace,names)
    for lang in ('en','pt-BR'): dictionary[lang].update(messages[lang])
    for name,spec in specs.items(): display_chart(project,'plot-'+name.replace('_','-'),spec,local=dictionary)
    registry.update(specs)



def main():
    """Check saved evidence or explicitly reproduce in a fresh isolated directory."""
    import argparse
    import os
    import shutil
    import subprocess
    import sys
    import tempfile

    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--reproduce', action='store_true')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    project = Path(__file__).resolve().parent
    if args.check:
        subprocess.run([sys.executable, '-B', str(project / 'tests/test_chart_specs.py')], check=True)
        return
    if args.output is None:
        parser.error('--reproduce requires --output NEW_DIRECTORY')
    target = args.output.expanduser().resolve()
    if target.exists() or not target.parent.is_dir() or any((p / '.git').exists() for p in (target, *target.parents)):
        parser.error('Output must be a new directory outside Git repositories')
    import nbformat
    from nbclient import NotebookClient
    from jupyter_client import KernelManager
    from jupyter_client.kernelspec import KernelSpecManager
    # Use the current interpreter, not an unrelated registered kernel.
    if not os.environ.get('EP_BRAND_ROOT'):
        parser.error('Set EP_BRAND_ROOT to the matching local EP checkout')
    target.mkdir()
    shutil.copyfile(project / 'iris_species_classification.ipynb', target / 'iris_species_classification.ipynb')
    shutil.copyfile(__file__, target / 'prepare_charts.py')
    shutil.copyfile(project.parent / 'plotly_notebook.py', target / 'plotly_notebook.py')
    shutil.copyfile(project / 'translations.json', target / 'translations.json')
    notebook = nbformat.read(target / 'iris_species_classification.ipynb', as_version=4)
    with tempfile.TemporaryDirectory() as tmp:
        spec = Path(tmp) / 'iris'; spec.mkdir()
        (spec / 'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Iris isolated','language':'python'}))
        manager = KernelManager(kernel_name='iris', kernel_spec_manager=KernelSpecManager(kernel_dirs=[tmp]))
        client = NotebookClient(notebook, km=manager, timeout=600, allow_errors=False)
        env = dict(os.environ, PLOTLY_CHART_OUTPUT=str(target / 'chart-export'), PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1')
        client.execute(cwd=str(target), env=env, cleanup_kc=True)
    nbformat.write(notebook, target / 'iris_species_classification.ipynb')
    print('Reproduced candidate:', target, '\nReview numerical and editorial differences before replacing any saved files.')


if __name__ == '__main__':
    main()
