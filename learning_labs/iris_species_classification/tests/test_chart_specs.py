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

def read(name):
    return json.loads((ROOT / name).read_text())

def rows(name):
    with (ROOT / 'outputs/tables' / (name + '.csv')).open(newline='') as handle:
        return list(csv.DictReader(handle))

def trace(name, index=0):
    return read('content/charts/' + name + '.json')['figure']['data'][index]

class ChartTests(unittest.TestCase):
    def test_specs(self):
        meta = read('project.json')['report']
        messages = read('translations.json')
        self.assertEqual(set(messages['en']), set(messages['pt-BR']))
        self.assertEqual(len(meta['charts']), 15)
        self.assertEqual(len({x['id'] for x in meta['charts']}), 15)
        self.assertEqual({x['path'] for x in meta['charts']}, {p.relative_to(ROOT).as_posix() for p in (ROOT/'content/charts').glob('*.json')})
        for item in meta['charts']:
            with self.subTest(chart=item['id']):
                spec = read(item['path'])
                go.Figure(spec['figure'])
                self.assertIn(item['label'], messages['en'])
                refs = list(spec['translations']['layout'].values())
                for t in spec['translations']['traces']:
                    self.assertLess(t['index'], len(spec['figure']['data']))
                    refs.extend(t['fields'].values())
                for ref in refs:
                    for key in ref if isinstance(ref, list) else [ref]: self.assertIn(key, messages['en'])
                for binding in spec['colors']:
                    self.assertGreaterEqual(binding['trace'], 0)
                    self.assertLess(binding['trace'], len(spec['figure']['data']))
                    self.assertIn(binding['palette'], {'ep-muted-pastel','ep-lipari-adapted','nuuk','vik'})
                    if 'index' in binding:
                        for i in binding['index'] if isinstance(binding['index'],list) else [binding['index']]: self.assertTrue(0 <= i < 8)
    def test_responsive_profiles(self):
        messages=read('translations.json')
        for name,count in [('feature_distributions',4),('feature_boxplots',4),('decision_boundaries',4),('cluster_evaluation',2),('pairplot',16)]:
            spec=read('content/charts/'+name+'.json');layout=spec['figure']['layout'];p=layout['meta']['uiPanels']
            self.assertEqual(p['count'],count)
            self.assertEqual(p['mode'],'select' if name=='pairplot' else 'stack')
            for i in range(count):
                suffix='' if i==0 else str(i+1)
                self.assertIn('xaxis'+suffix,layout);self.assertIn('yaxis'+suffix,layout)
            if p['mode']=='select':
                self.assertEqual(len(p['panels']),count);self.assertTrue(0<=p['initial']<count)
                for ref in [p['picker']]+[v for panel in p['panels'] for v in panel.values()]:self.assertIn(ref,messages['en'])
        spec=read('content/charts/correlation_matrix.json');self.assertEqual(len(spec['figure']['data'][0]['customdata']),4)
        for keys in spec['figure']['layout']['meta']['uiShortTicks'].values():
            self.assertEqual(len(keys),4)
            for key in keys:self.assertIn(key,messages['en'])
        self.assertEqual(trace('model_comparison')['texttemplate'],'%{x:.5f}')
        for i in (1,3):self.assertIn('<br>',trace('decision_tree',i)['text'])

    def test_residual_presentation(self):
        messages=read('translations.json')
        profile=read('content/charts/pairplot.json')['figure']['layout']['meta']['uiPanels']
        for lang in ('en','pt-BR'):
            for panel in profile['panels']:
                self.assertLessEqual(len(messages[lang][panel['label']]),24)
                self.assertGreater(len(messages[lang][panel['x']]),len(messages[lang][panel['label']].split(' × ')[0].split(' — ')[0]))
        model=trace('model_comparison')
        self.assertEqual(model['textposition'],['inside' if x>=.5 else 'outside' for x in model['x']])
        self.assertEqual(model['insidetextanchor'],'start')
        self.assertEqual(model['texttemplate'],'%{x:.5f}')
        tree=read('content/charts/decision_tree.json')['figure']['layout']
        self.assertEqual(tree['height'],490)
        self.assertEqual(tree['yaxis']['range'],[-2.3,.5])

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

if __name__ == '__main__': unittest.main(verbosity=2)
