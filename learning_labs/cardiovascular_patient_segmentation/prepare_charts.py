"""Single source of bilingual Plotly specs, built only from analytical summaries."""
import numpy as np
from scipy.cluster.hierarchy import dendrogram

PALETTE='ep-muted-pastel'
METHODS={'kmedoids':('K-Medoids','K-Medoids'),'hierarchical':('Average linkage','Ligação média'),'kmeans':('K-Means','K-Means')}

def chart_set(coverage,metrics,sensitivity,profiles,projection,selection,tree,proj_info):
    specs={};messages={'en':{},'pt-BR':{}}
    def add(ident,traces,title,x,y,labels=(),colors=(),layout=None):
        def msg(key,en,pt):
            k=f'content.cardiovascular.chart.{ident}.{key}';messages['en'][k]=en;messages['pt-BR'][k]=pt;return k
        spec={'figure':{'data':traces,'layout':{'height':420,'autosize':True,'margin':{'l':75,'r':25,'t':70,'b':85},**(layout or {})}},'translations':{'layout':{'title.text':msg('title',*title),'xaxis.title.text':msg('x',*x),'yaxis.title.text':msg('y',*y)},'traces':[{'index':i,'fields':{'name':msg(f'trace_{i}',*pair)}} for i,pair in enumerate(labels)]},'colors':list(colors),'palette':PALETTE}
        specs[ident+'.json']=spec
    def color(i,path='line.color',index=None):return {'trace':i,'path':path,'palette':PALETTE,'index':i if index is None else index}
    centers=['Cleveland','Hungary','Switzerland','VA Long Beach'];z=(coverage.to_numpy()*100).round(2).tolist()
    add('center_coverage',[{'type':'heatmap','x':list(coverage.columns),'y':centers,'z':z,'zmin':0,'zmax':100,'hovertemplate':'%{y} / %{x}: %{z:.1f}%<extra></extra>'}],('Observed feature coverage by center','Cobertura observada por centro'),('Feature','Atributo'),('Center','Centro'),colors=[{'trace':0,'path':'colorscale','palette':'nuuk'}],layout={'margin':{'l':130,'r':25,'t':70,'b':85}})
    for method in ('kmedoids','kmeans'):
        rows=metrics[(metrics.scenario=='A')&(metrics.method==method)].sort_values('k')
        title=('K-Medoids distance objective','Objetivo de distância K-Medoids') if method=='kmedoids' else ('K-Means within-cluster SSE','Soma de quadrados intragrupos K-Means')
        add(method+'_objective',[{'type':'scatter','mode':'lines+markers','x':rows.k.astype(int).tolist(),'y':rows.objective.tolist()}],title,('k','k'),('Objective','Objetivo'),colors=[color(0)])
    for metric,title,ylab in [('silhouette',('Scenario A: silhouette in native geometry','Cenário A: silhouette na geometria própria'),('Silhouette','Silhouette')),('median_ari',('Scenario A: median resampling stability','Cenário A: estabilidade mediana'),('Adjusted Rand Index','Índice Rand ajustado'))]:
        # Separate geometry panels rather than an across-geometry ranking.
        for geometry,methods in [('gower',('kmedoids','hierarchical')),('euclidean',('kmeans',))]:
            traces=[];labels=[]
            for method in methods:
                r=metrics[(metrics.scenario=='A')&(metrics.method==method)&(metrics.k>=2)].sort_values('k')
                vals=[None if not np.isfinite(v) else float(v) for v in r[metric]]
                traces.append({'type':'scatter','mode':'lines+markers','x':r.k.astype(int).tolist(),'y':vals});labels.append(METHODS[method])
            suffix=(' — Gower',' — Gower') if geometry=='gower' else (' — Euclidean',' — Euclidiana')
            add(metric+'_'+geometry,traces,tuple(a+b for a,b in zip(title,suffix)),('k','k'),ylab,labels,[color(i) for i in range(len(traces))],{'yaxis':{'range':[-1,1.05]}})
    r=metrics[(metrics.scenario=='A')&(metrics.method=='dbscan')].sort_values(['min_samples','eps_quantile'])
    traces=[];labels=[]
    for m in sorted(r.min_samples.unique()):
        q=r[r.min_samples==m];traces.append({'type':'scatter','mode':'lines+markers','x':q.eps_quantile.tolist(),'y':(q.noise_fraction*100).tolist()});labels.append((f'min_samples={int(m)}',f'min_samples={int(m)}'))
    add('dbscan_noise',traces,('DBSCAN: noise across radius policies','DBSCAN: ruído por política de raio'),('Neighbor-distance quantile','Quantil da distância de vizinhança'),('Noise (%)','Ruído (%)'),labels,[color(i) for i in range(len(traces))])
    den=dendrogram(tree,truncate_mode='lastp',p=20,no_plot=True,show_leaf_counts=True)
    # A single line trace with gaps, no row IDs or leaf membership.
    xx=[];yy=[]
    for x,y in zip(den['icoord'],den['dcoord']):xx.extend([*map(float,x),None]);yy.extend([*map(float,y),None])
    add('hierarchical_dendrogram',[{'type':'scatter','mode':'lines','x':xx,'y':yy,'hoverinfo':'skip'}],('Average-linkage dendrogram (20 terminal groups)','Dendrograma de ligação média (20 grupos terminais)'),('Contracted terminal groups','Grupos terminais contraídos'),('Gower fusion distance','Distância de fusão Gower'),colors=[color(0)],layout={'xaxis':{'showticklabels':False}})
    if selection['k'] is not None:
        ct=profiles['centers'];cl=sorted(ct.cluster.unique());traces=[]
        for i,c in enumerate(centers):
            raw=['cleveland','hungary','switzerland','va_long_beach'][i];v=ct[ct.center==raw].set_index('cluster').records.reindex(cl,fill_value=0)
            traces.append({'type':'bar','x':[int(k) for k in cl],'y':v.astype(int).tolist()})
        qualifier=('','') if selection['accepted'] else (' (diagnostic only)',' (apenas diagnóstico)')
        add('cluster_centers',traces,('Reference cluster composition'+qualifier[0],'Composição dos grupos de referência'+qualifier[1]),('Cluster','Grupo'),('Records','Registros'),[(c,c) for c in centers],[color(i,'marker.color') for i in range(4)],{'barmode':'stack'})
        traces=[];labels=[]
        for c in sorted(projection.cluster.unique()):
            t=projection[projection.cluster==c];traces.append({'type':'scatter','mode':'markers','x':t.pc1.tolist(),'y':t.pc2.tolist(),'marker':{'size':(5+3*np.sqrt(t.records)).tolist()},'customdata':t.records.astype(int).tolist(),'hovertemplate':'n=%{customdata}<extra></extra>'});labels.append((f'Cluster {c}',f'Grupo {c}'))
        if traces:add('pca_aggregate',traces,('Aggregated PCA projection (visual only)'+qualifier[0],'Projeção PCA agregada (somente visual)'+qualifier[1]),('PC1','CP1'),('PC2','CP2'),labels,[color(i,'marker.color') for i in range(len(traces))])
    return specs,messages
