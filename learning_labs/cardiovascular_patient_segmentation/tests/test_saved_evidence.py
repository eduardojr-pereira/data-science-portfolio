"""Saved publication-view checks; no fit, network or writes."""
import csv,json,math,hashlib,ast
from pathlib import Path
P=Path(__file__).resolve().parents[1]

def rows(name):
    with (P/'outputs/tables'/f'{name}.csv').open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))

def main():
    m=rows('model_metrics');assert len(m)==78 and len({(r['scenario'],r['config']) for r in m})==78
    assert sum(int(float(r['valid_repeats'])) for r in m)==2159
    eligible=[r for r in m if r['scenario']=='A' and r['method']=='kmedoids' and r['k'] and float(r['k'])>=2 and r['converged']=='True' and float(r['clusters'])==float(r['k']) and float(r['silhouette'])>0 and float(r['min_cluster_fraction'])>=.05 and int(float(r['valid_repeats']))==30 and float(r['median_ari'])>=.6]
    assert {int(float(r['k'])) for r in eligible}=={2,5}
    best=max(eligible,key=lambda r:(float(r['silhouette']),float(r['median_ari']),-float(r['k'])))
    assert int(float(best['k']))==5 and math.isclose(float(best['silhouette']),.2963621597765439) and math.isclose(float(best['median_ari']),.6349214926200654)
    summary=rows('cluster_summary');assert [int(r['records']) for r in summary]==[276,218,128,142,156]
    assert [int(r['disease_present']) for r in summary]==[222,63,96,109,19]
    assert sum(int(r['records']) for r in summary)==920 and sum(int(r['disease_present']) for r in summary)==509
    for r in summary:
        n,p=int(r['records']),int(r['disease_present']);assert min(p,n-p)>=5 and math.isclose(float(r['observed_fraction']),p/n)
    charts={f.stem for f in (P/'content/charts').glob('*.json')};assert charts=={'center_coverage','kmeans_objective','kmedoids_objective','silhouette_gower','silhouette_euclidean','median_ari_gower','median_ari_euclidean','dbscan_noise','hierarchical_dendrogram'}
    tables={f.stem for f in (P/'outputs/tables').glob('*.csv')};assert tables=={'coverage','model_metrics','stability_summary','sensitivity','associations','cluster_summary'}
    n=json.loads((P/'cardiovascular_patient_segmentation.ipynb').read_text());assert len(n['cells'])==28
    c=[c for c in n['cells'] if c['cell_type']=='code'];assert len(c)==12 and [x['execution_count'] for x in c]==list(range(1,13))
    assert all(o['output_type']!='error' for x in c for o in x['outputs'])
    mime={''.join(o['data']['text/plain']).removeprefix('Plotly figure: '):o['data']['application/vnd.plotly.v1+json'] for x in c for o in x['outputs'] if 'application/vnd.plotly.v1+json' in o.get('data',{})};assert set(mime)==charts
    messages=json.loads((P/'translations.json').read_text());used=set()
    for name in charts:
        spec=json.loads((P/'content/charts'/f'{name}.json').read_text());p=mime[name]
        assert len(p['data'])==len(spec['figure']['data'])
        for a,b in zip(p['data'],spec['figure']['data']):
            for k in ('x','y','z','customdata'):
                if k in b:assert a[k]==b[k]
        fields=list(spec['translations']['layout'].values())
        for t in spec['translations']['traces']:fields.extend(t['fields'].values())
        for k in fields:used.update(k if isinstance(k,list) else [k])
    assert all(set(messages[l])==used | set(['content.cardiovascular.artifact.associations.title', 'content.cardiovascular.artifact.cluster_summary.title', 'content.cardiovascular.artifact.coverage.title', 'content.cardiovascular.artifact.model_metrics.title', 'content.cardiovascular.artifact.sensitivity.title', 'content.cardiovascular.artifact.stability_summary.title', 'content.cardiovascular.metadata.description', 'content.cardiovascular.metadata.section.conclusion.label', 'content.cardiovascular.metadata.section.data.label', 'content.cardiovascular.metadata.section.density.label', 'content.cardiovascular.metadata.section.geometry.label', 'content.cardiovascular.metadata.section.methodology.label', 'content.cardiovascular.metadata.section.outputs.label', 'content.cardiovascular.metadata.section.project_intro.label', 'content.cardiovascular.metadata.section.references.label', 'content.cardiovascular.metadata.section.sensitivity.label', 'content.cardiovascular.metadata.section.validation.label', 'content.cardiovascular.metadata.subtitle', 'content.cardiovascular.metadata.title', 'content.cardiovascular.report.center_v_label', 'content.cardiovascular.report.chart_unavailable', 'content.cardiovascular.report.clusters_label', 'content.cardiovascular.report.complete_ari_label', 'content.cardiovascular.report.context', 'content.cardiovascular.report.data', 'content.cardiovascular.report.data_description', 'content.cardiovascular.report.data_license', 'content.cardiovascular.report.data_source', 'content.cardiovascular.report.density', 'content.cardiovascular.report.finding', 'content.cardiovascular.report.finding_body', 'content.cardiovascular.report.geometry', 'content.cardiovascular.report.imputed_ari_label', 'content.cardiovascular.report.limitations', 'content.cardiovascular.report.median_ari_label', 'content.cardiovascular.report.methodology', 'content.cardiovascular.report.next_steps', 'content.cardiovascular.report.objective1', 'content.cardiovascular.report.objective2', 'content.cardiovascular.report.objective3', 'content.cardiovascular.report.outcome_v_label', 'content.cardiovascular.report.provenance', 'content.cardiovascular.report.sensitivity', 'content.cardiovascular.report.silhouette_label', 'content.cardiovascular.report.valid_repeats_label', 'content.cardiovascular.report.validation', 'content.cardiovascular.report.validation_ref']) for l in ('en','pt-BR'))
    for x in c:ast.parse(''.join(x['source']))
    assert not (P/'audit').exists()
    print('PASS | 78 metrics, 2159 valid ARIs (saved summaries), selection, 5 cluster summaries, 9 chart arrays, 6 tables, notebook structure; no refit')

if __name__=='__main__':main()
