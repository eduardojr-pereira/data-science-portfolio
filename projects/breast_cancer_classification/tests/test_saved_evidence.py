"""Responsibility: Check saved aggregate evidence and Plotly notebook bindings.
Boundaries: No model fitting, notebook execution, network access or artifact writes.
"""
import csv
import json
import math
from pathlib import Path
import unittest
import plotly.graph_objects as go

ROOT = Path(__file__).resolve().parents[1]

def read_table(name):
    with (ROOT / 'outputs/tables' / (name + '.csv')).open(newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))

def figure_title_map(outputs, specs):
    titles = [o['layout']['title']['text'] for o in outputs]
    expected = [o['layout']['title']['text'] for o in specs]
    assert len(titles) == len(set(titles)), 'Duplicate notebook figure title'
    assert len(expected) == len(set(expected)), 'Duplicate saved figure title'
    assert set(titles) == set(expected), 'Figure title mismatch'
    return dict(zip(titles, outputs, strict=True))


class SavedEvidenceTests(unittest.TestCase):
    def test_aggregate_consistency(self):
        folds = read_table('fold_metrics')
        selected = [r for r in folds if r['model'] == 'selected']
        self.assertEqual(len(folds), 25)
        self.assertEqual(len(selected), 5)
        self.assertEqual(sum(int(r['n_test']) for r in selected), 569)
        self.assertTrue(all(r['family'] == 'svm' for r in selected))
        tn, fp, fn, tp = (sum(int(r[k]) for r in selected) for k in ('tn','fp','fn','tp'))
        self.assertEqual((tn, fp, fn, tp), (353,4,10,202))
        metrics = {(r['model'], r['metric']): float(r['pooled_oof']) for r in read_table('metrics')}
        for name, expected in {'accuracy':(tn+tp)/569,'sensitivity':tp/(tp+fn),'specificity':tn/(tn+fp),'precision':tp/(tp+fp),'f1':2*tp/(2*tp+fp+fn)}.items():
            self.assertTrue(math.isclose(metrics['selected',name], expected, abs_tol=1e-12))

    def test_presentation_bindings(self):
        charts = sorted((ROOT / 'outputs/figures').glob('*.json'))
        messages = json.loads((ROOT / 'translations.json').read_text(encoding='utf-8'))
        self.assertEqual(set(messages['en']), set(messages['pt-BR']))
        self.assertEqual(len(charts), 7)
        notebook = json.loads((ROOT / 'breast_cancer_classification.ipynb').read_text(encoding='utf-8'))
        outputs = [o['data']['application/vnd.plotly.v1+json'] for c in notebook['cells'] for o in c.get('outputs',[]) if 'application/vnd.plotly.v1+json' in o.get('data',{})]
        self.assertEqual(len(outputs), len(charts))
        # Check title bindings and trace coordinate equality against native MIME.
        specs = [json.loads(chart.read_text(encoding='utf-8')) for chart in charts]
        by_title = figure_title_map(outputs, specs)
        for chart, spec in zip(charts, specs, strict=True):
            pt = json.loads((chart.parent/'pt-BR'/chart.name).read_text(encoding='utf-8'))
            actual = by_title[spec['layout']['title']['text']]
            for figure in (spec, pt):
                go.Figure(figure)
                self.assertEqual(figure['layout']['paper_bgcolor'], 'rgba(0,0,0,0)')
                self.assertEqual(figure['layout']['plot_bgcolor'], 'rgba(0,0,0,0)')
                self.assertEqual(len(actual['data']), len(figure['data']))
                for a,b in zip(actual['data'], figure['data'], strict=True):
                    for field in ('x','y','z','customdata','type'):
                        if field in a: self.assertEqual(a[field], b[field])
            self.assertEqual({p.name for p in chart.parent.glob('*.json')},
                             {p.name for p in (chart.parent/'pt-BR').glob('*.json')})
        self.assertNotIn('/home/', json.dumps(notebook,ensure_ascii=False))
        self.assertFalse((ROOT / 'audit').exists())

if __name__ == '__main__':
    unittest.main()
