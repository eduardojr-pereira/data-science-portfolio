"""Responsibility: Check saved Cardiovascular publication-view evidence.
Boundaries: No fit, network, notebook execution or writes.
"""
import csv,json,math,hashlib,ast
import plotly.graph_objects as go
from pathlib import Path
P=Path(__file__).resolve().parents[1]

def rows(name):
    with (P/'outputs/tables'/f'{name}.csv').open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f))

def native_mime_map(outputs, charts):
    pairs = [(''.join(o['data']['text/plain']).removeprefix('Plotly figure: '),
              o['data']['application/vnd.plotly.v1+json']) for o in outputs
             if 'application/vnd.plotly.v1+json' in o.get('data', {})]
    assert len(pairs) == len(charts) and {name for name, _ in pairs} == charts, 'Native figure ID mismatch'
    return dict(pairs)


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
    charts={f.stem for f in (P/'outputs/figures').glob('*.json')};assert charts=={'center_coverage','kmeans_objective','kmedoids_objective','silhouette_gower','silhouette_euclidean','median_ari_gower','median_ari_euclidean','dbscan_noise','hierarchical_dendrogram'}
    tables={f.stem for f in (P/'outputs/tables').glob('*.csv')};assert tables=={'coverage','model_metrics','stability_summary','sensitivity','associations','cluster_summary'}
    n=json.loads((P/'cardiovascular_patient_segmentation.ipynb').read_text());assert len(n['cells'])==28
    c=[c for c in n['cells'] if c['cell_type']=='code'];assert len(c)==12 and [x['execution_count'] for x in c]==list(range(1,13))
    assert all(o['output_type']!='error' for x in c for o in x['outputs'])
    mime=native_mime_map([o for x in c for o in x['outputs']], charts)
    messages=json.loads((P/'translations.json').read_text());assert set(messages['en'])==set(messages['pt-BR'])
    declared, saved = chart_contract(P)
    assert {Path(item['path']).stem for item in saved}==charts
    assert all(item['label'] in messages['en'] for item in declared)
    assert {f.stem for f in (P/'outputs/figures/pt-BR').glob('*.json')}==charts
    assert {f.relative_to(P/'outputs/figures').as_posix() for f in (P/'outputs/figures').rglob('*.json')}=={f'{name}.json' for name in charts}|{f'pt-BR/{name}.json' for name in charts}
    for name in charts:
        historic=mime[name]
        for folder in (P/'outputs/figures',P/'outputs/figures/pt-BR'):
            figure=json.loads((folder/f'{name}.json').read_text())
            go.Figure(figure)
            assert figure['layout']['paper_bgcolor']==figure['layout']['plot_bgcolor']=='rgba(0,0,0,0)'
            assert len(historic['data'])==len(figure['data'])
            for a,b in zip(historic['data'],figure['data'],strict=True):
                for k in ('x','y','z','customdata','type'):
                    if k in a:assert a[k]==b[k],(name,k)
    for x in c:ast.parse(''.join(x['source']))
    assert not (P/'audit').exists()
    print('PASS | 78 metrics, 2159 valid ARIs (saved summaries), selection, 5 cluster summaries, 9 chart arrays, 6 tables, notebook structure; no refit')



def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('center_coverage', 'silhouette_gower', 'median_ari_gower', 'dbscan_noise')
    retained_only = ('kmeans_objective', 'kmedoids_objective', 'silhouette_euclidean', 'median_ari_euclidean', 'hierarchical_dendrogram')
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.cardiovascular.chart.{name}.title'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__=='__main__':main()
