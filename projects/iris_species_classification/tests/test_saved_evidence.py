"""Responsibility: Check published notebook outputs and analytical exports.
Boundaries: Read-only; no execution of analytical cells or model fitting.
"""
import csv
import hashlib
import json
import math
import unittest
from pathlib import Path
import nbformat

ROOT=Path(__file__).resolve().parents[1]

def read_csv(name):
    with (ROOT/'outputs/tables'/name).open(newline='') as f: return list(csv.DictReader(f))

class EvidenceTests(unittest.TestCase):
    def test_notebook(self):
        n=nbformat.read(ROOT/'iris_species_classification.ipynb',as_version=4);nbformat.validate(n)
        self.assertEqual(len(n.cells),53)
        code=[c for c in n.cells if c.cell_type=='code']
        self.assertEqual(len(code),23)
        for i,c in enumerate(n.cells):
            if c.cell_type=='code' and i not in [2, 3, 5, 19, 21, 23, 29, 31, 33, 35, 38, 40, 42, 44, 51, 52]: self.assertIsNotNone(c.execution_count)
        images=[]
        for c in code:
            compile(c.source,'<notebook>','exec')
            for o in c.outputs:
                self.assertNotEqual(o.output_type,'error')
                self.assertFalse(o.output_type=='stream' and o.get('name')=='stderr')
                if 'application/vnd.plotly.v1+json' in o.get('data',{}): images.append(o.data['application/vnd.plotly.v1+json'])
        self.assertEqual(len(images),15)
        self.assertTrue(all(isinstance(x,dict) and 'data' in x and 'layout' in x for x in images))
        figures=ROOT/'outputs/figures'
        en={f.name for f in figures.glob('*.json')}
        pt={f.name for f in (figures/'pt-BR').glob('*.json')}
        self.assertEqual(len(en),15)
        self.assertEqual(en,pt)
        self.assertFalse(list(figures.rglob('*.png')))
        self.assertEqual(len(list((ROOT/'outputs/tables').glob('*.csv'))),13)
        for f in figures.rglob('*.json'):
            native=json.loads(f.read_text())
            self.assertEqual(set(native),{'data','layout'})
            self.assertIsInstance(native['data'],list)
            self.assertIsInstance(native['layout'],dict)
    def test_science(self):
        counts=read_csv('class_distribution.csv');self.assertEqual([(int(x['all_count']),int(x['training_count']),int(x['test_count'])) for x in counts],[(50,40,10)]*3)
        cm=read_csv('confusion_matrix.csv');matrix=[[int(x[s]) for s in ['setosa','versicolor','virginica']] for x in cm]
        self.assertEqual(matrix,[[10,0,0],[0,8,2],[0,1,9]])
        metrics={x['']:float(x['value']) for x in read_csv('holdout_metrics.csv')}
        self.assertAlmostEqual(metrics['accuracy'],27/30,places=12)
        self.assertAlmostEqual(metrics['macro_f1'],sum(2*matrix[i][i]/(sum(matrix[i])+sum(r[i] for r in matrix)) for i in range(3))/3,places=12)
        r=read_csv('cross_validation_results.csv');self.assertEqual(r[0]['model'],'Logistic Regression');self.assertEqual(r[1]['model'],'SVM');self.assertEqual(float(r[0]['cv_macro_f1']),float(r[1]['cv_macro_f1']))
        self.assertEqual(max(read_csv('cluster_evaluation.csv'),key=lambda r:float(r['silhouette']))['k'],'2')
    def test_declared_files(self):
        p=json.loads((ROOT/'project.json').read_text())
        artifacts=[f['path'] for f in p['report']['files'] if f['role']=='artifact']
        self.assertEqual(len(artifacts),13)
        self.assertEqual(set(artifacts),{f.relative_to(ROOT).as_posix() for f in (ROOT/'outputs/tables').glob('*.csv')})
        mounted, saved = chart_contract(ROOT)
        declared={f['path'] for f in mounted}
        self.assertEqual(len(declared),8)
        self.assertNotIn('outputs/figures/pairplot.json',declared)
        expected={f['path'] for f in saved}
        self.assertEqual(len(expected),15)
        expected|={str(Path(f).parent/'pt-BR'/Path(f).name) for f in expected}
        self.assertEqual(set(artifacts)|expected,{f.relative_to(ROOT).as_posix() for f in (ROOT/'outputs').rglob('*') if f.is_file()})
        for f in p['report']['files']: self.assertTrue((ROOT/f['path']).is_file(),f['path'])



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

if __name__=='__main__': unittest.main(verbosity=2)
