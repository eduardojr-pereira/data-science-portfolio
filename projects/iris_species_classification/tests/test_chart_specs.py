"""Responsibility: Validate stored chart specifications and selected numeric bindings.
Boundaries: No notebook execution, training, output writes or network access.
"""
import csv
import json
import math
import unittest
from pathlib import Path
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]

def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def read(name):
    return json.loads((ROOT / name).read_text())

def rows(name):
    with (ROOT / 'outputs/tables' / (name + '.csv')).open(newline='') as handle:
        return list(csv.DictReader(handle))

def trace(name, index=0):
    return read('outputs/figures/' + name + '.json')['data'][index]

class ChartTests(unittest.TestCase):
    def test_native_figures(self):
        mounted, charts = chart_contract(ROOT)
        messages=read('translations.json')
        self.assertEqual(set(messages['en']),set(messages['pt-BR']))
        self.assertEqual(len(mounted),8)
        self.assertEqual(len(charts),15)
        self.assertNotIn('plot-pairplot',{item['id'] for item in mounted})
        self.assertNotIn('outputs/figures/pairplot.json',{item['path'] for item in mounted})
        paths={item['path'] for item in charts}
        self.assertEqual(paths,{p.relative_to(ROOT).as_posix() for p in (ROOT/'outputs/figures').glob('*.json')})
        self.assertEqual({Path(p).name for p in paths},{p.name for p in (ROOT/'outputs/figures/pt-BR').glob('*.json')})
        for item in charts:
            en=read(item['path']); path=Path(item['path'])
            pt=read(path.parent/'pt-BR'/path.name)
            self.assertIn(item['label'],messages['en'])
            for figure in (en,pt):
                go.Figure(figure)
                self.assertEqual(figure['layout']['paper_bgcolor'],'rgba(0,0,0,0)')
                self.assertEqual(figure['layout']['plot_bgcolor'],'rgba(0,0,0,0)')
            for a,b in zip(en['data'],pt['data'],strict=True):
                assert_scientific_fields(a,b)
    def test_native_panels(self):
        for name,count in [('feature_distributions',4),('feature_boxplots',4),('decision_boundaries',4),('cluster_evaluation',2),('pairplot',16)]:
            layout=read('outputs/figures/'+name+'.json')['layout']
            for i in range(count):
                suffix='' if i==0 else str(i+1)
                self.assertIn('xaxis'+suffix,layout);self.assertIn('yaxis'+suffix,layout)
        self.assertEqual(len(trace('correlation_matrix')['z']),4)
        for i in (1,3):self.assertIn('<br>',trace('decision_tree',i)['text'][0])
    def test_numeric_presentation(self):
        model=trace('model_comparison')
        self.assertEqual(model['textposition'],['inside' if x>=.5 else 'outside' for x in model['x']])
        self.assertEqual(model['insidetextanchor'],'start')
        self.assertEqual(model['texttemplate'],'%{x:.5f}')
        tree=read('outputs/figures/decision_tree.json')['layout']
        self.assertEqual(tree['height'],490)
        lo,hi=tree['yaxis']['range']
        geometry=read('outputs/figures/decision_tree.json')['data']
        values=[y for trace in geometry for y in trace['y'] if y is not None]
        self.assertLess(lo,min(values));self.assertGreater(hi,max(values))

    def test_saved_tables(self):
        def close(a,b):
            self.assertEqual(len(a),len(b))
            self.assertTrue(all(math.isclose(float(x),float(y),rel_tol=1e-12,abs_tol=1e-12) for x,y in zip(a,b)))
        r=rows('cross_validation_results'); t=trace('model_comparison')
        self.assertEqual(t['y'],[x['model'] for x in r]);close(t['x'],[x['cv_macro_f1'] for x in r]);close(t['error_x']['array'],[x['cv_f1_sd'] for x in r])
        r=rows('pca_explained_variance');close(trace('pca_explained_variance')['y'],[float(x['explained_variance_ratio'])*100 for x in r])
        r=rows('cluster_evaluation');close(trace('cluster_evaluation')['y'],[x['inertia'] for x in r]);close(trace('cluster_evaluation',1)['y'],[x['silhouette'] for x in r])
        r=rows('confusion_matrix');self.assertEqual(trace('confusion_matrix')['z'],[[int(x[s]) for s in ['setosa','versicolor','virginica']] for x in r])
        r=rows('knn_validation');close(trace('knn_validation')['y'],[x['mean_test_f1_macro'] for x in r]);close(trace('knn_validation',1)['y'],[x['mean_train_f1_macro'] for x in r])
    def test_geometry_counts(self):
        for name in ['petal_scatter','pca_projection_2d','pca_projection_3d']:
            self.assertEqual([len(trace(name,i)['x']) for i in range(3)],[40,40,40])
        self.assertEqual(sum(len(trace('cluster_projection',i)['x']) for i in range(3)),120)



def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('feature_boxplots', 'petal_scatter', 'model_comparison', 'confusion_matrix', 'pca_explained_variance', 'pca_projection_2d', 'cluster_evaluation', 'cluster_projection')
    retained_only = ('feature_distributions', 'correlation_matrix', 'knn_validation', 'decision_tree', 'pca_projection_3d', 'decision_boundaries', 'pairplot')
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.iris.chart.{name}.title_text'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__ == '__main__': unittest.main(verbosity=2)
