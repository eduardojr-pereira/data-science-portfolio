"""Responsibility: Check saved Wine editorial and scientific evidence.
Boundaries: No publication or source mutation; reproduction tests use saved aggregates.
"""
from pathlib import Path
import sys, json, csv, unittest
from unittest.mock import patch
import pandas as pd
import plotly.graph_objects as go
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


class Editorial(unittest.TestCase):
    def test_charts(self):
        folder=ROOT/'outputs/figures'
        _, saved = chart_contract(ROOT)
        expected={Path(item['path']).stem for item in saved}
        self.assertEqual(len(expected),9)
        produced={}
        def capture(figure,path,**kwargs):
            name=Path(path).stem
            self.assertNotIn(name,produced)
            produced[name]=json.loads(figure.to_json())
        for notebook in sorted(ROOT.glob('*.ipynb')):
            n=json.loads(notebook.read_text())
            scope={'pd':pd,'go':go,'TABLES':ROOT/'outputs/tables','FIGURES':folder}
            with patch.object(go.Figure,'write_json',capture), patch.object(go.Figure,'show'):
                for cell in n['cells']:
                    source=''.join(cell['source'])
                    if cell['cell_type']=='code' and 'fig.write_json(' in source:
                        exec(compile(source,str(notebook),'exec'),scope)
        self.assertEqual(set(produced),expected)
        self.assertEqual({p.stem for p in folder.glob('*.json')},expected)
        self.assertEqual({p.stem for p in (folder/'pt-BR').glob('*.json')},expected)
        for name, actual in produced.items():
            with self.subTest(chart=name):
                en=json.loads((folder/f'{name}.json').read_text())
                pt=json.loads((folder/'pt-BR'/f'{name}.json').read_text())
                for figure in (en,pt):
                    go.Figure(figure)
                    self.assertEqual(figure['layout']['paper_bgcolor'], 'rgba(0,0,0,0)')
                    self.assertEqual(figure['layout']['plot_bgcolor'], 'rgba(0,0,0,0)')
                actual['layout'].pop('template',None)
                en['layout'].pop('template',None)
                self.assertEqual(actual,en)
                self.assertEqual(len(en['data']),len(pt['data']))
                for a,b in zip(en['data'],pt['data'],strict=True):
                    assert_scientific_fields(a,b)
    def test_metrics(self):
        m=json.loads((ROOT/'outputs/metrics.json').read_text())
        self.assertEqual(m['quality_rows'],6497)
        self.assertAlmostEqual(m['cultivar_accuracy'],172/178)
        with (ROOT/'outputs/tables/quality_benchmark.csv').open() as f:
            r={x['model']:x for x in csv.DictReader(f)}
        self.assertAlmostEqual(float(r['R3 Extra Trees']['accuracy']),m['quality_selected']['accuracy'])
    def test_notebooks(self):
        for p in ROOT.glob('*.ipynb'):
            n=json.loads(p.read_text()); self.assertTrue(n['cells']); self.assertTrue(all(not c.get('outputs') for c in n['cells']))


def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('cultivar_centroids', 'quality_benchmark', 'quality_recall', 'leakage_diagnostic', 'sensory_omnibus', 'wtp_distribution', 'retail_class_summary', 'retail_specifications')
    retained_only = ('pca_variance',)
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.wine.chart.{name}.title'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__=='__main__': unittest.main()
