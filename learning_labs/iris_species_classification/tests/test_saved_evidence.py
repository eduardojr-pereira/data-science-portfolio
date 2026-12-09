"""Responsibility: Check published notebook outputs and analytical exports.
Boundaries: Read-only; no execution of analytical cells or model fitting.
"""
import base64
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
        self.assertEqual([c.execution_count for c in code],list(range(1,24)))
        images=[]
        for c in code:
            compile(c.source,'<notebook>','exec')
            for o in c.outputs:
                self.assertNotEqual(o.output_type,'error')
                self.assertFalse(o.output_type=='stream' and o.get('name')=='stderr')
                if 'image/png' in o.get('data',{}): images.append(base64.b64decode(o.data['image/png'],validate=True))
        self.assertEqual(len(images),15)
        self.assertTrue(all(x.startswith(b'\x89PNG\r\n\x1a\n') for x in images))
        self.assertEqual(len(list((ROOT/'outputs/figures').glob('*.png'))),15)
        self.assertEqual(len(list((ROOT/'outputs/tables').glob('*.csv'))),13)
        for f in (ROOT/'outputs/figures').glob('*.png'): self.assertTrue(f.read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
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
        self.assertEqual(len(artifacts),28)
        self.assertEqual(set(artifacts),{f.relative_to(ROOT).as_posix() for f in (ROOT/'outputs').rglob('*') if f.is_file()})
        for f in p['report']['files']: self.assertTrue((ROOT/f['path']).is_file(),f['path'])

if __name__=='__main__': unittest.main(verbosity=2)
