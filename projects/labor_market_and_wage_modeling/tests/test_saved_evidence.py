"""Responsibility: Check saved Wage evidence and scientific contracts.
Boundaries: No data acquisition or publication; reproduction tests use saved aggregates.
"""
from pathlib import Path
import sys, json, unittest, math
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import nbformat
P=Path(__file__).resolve().parents[1];sys.path.insert(0,str(P))
import ast
from wage_analysis import fit,inference,decomposition,quantiles_sorted,split_group

def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def read(n):return pd.read_csv(P/'outputs/tables'/f'{n}.csv')
class Evidence(unittest.TestCase):
    def test_flow(self):self.assertEqual(read('sample_flow').n.tolist(),[533366,439277,243332,238460,238460]);self.assertEqual(read('partitions').n.sum(),238460)
    def test_benchmark(self):
        t=read('official_benchmark');self.assertEqual(len(t),8);self.assertTrue((t.difference.abs()<=t.rounding_tolerance+1e-9).all())
    def test_inference(self):
        for n in ['coefficients','hourly_means','oaxaca_blinder','schooling_heterogeneity','contrasts','rare_position_sensitivity']:
            t=read(n);np.testing.assert_allclose(t.estimate-1.95996398454*t.se,t.ci_low,atol=1e-10);np.testing.assert_allclose(t.estimate+1.95996398454*t.se,t.ci_high,atol=1e-10)
    def test_decomposition(self):
        t=read('oaxaca_blinder').estimate;self.assertAlmostEqual(t[0],t[1]+t[2],places=10);self.assertAlmostEqual(t[0],t[3]+t[4],places=10)
    def test_quantile_policy(self):
        t=read('quantiles');self.assertEqual(len(t),15);self.assertEqual(int(t.replicate_se_zero.sum()),7);self.assertNotIn('ci_low',t.columns)
    def test_sensitivity(self):self.assertLess(read('rare_position_sensitivity').delta.abs().max(),0.0001);self.assertEqual(len(read('covariance_reproduction')),3)
    def test_native_figures(self):
        # Execute only the notebook producer definitions, not cells that write/show outputs.
        notebook = json.loads((P/'labor_market_and_wage_modeling.ipynb').read_text(encoding='utf-8'))
        source = ''.join(notebook['cells'][4]['source'])
        tree = ast.parse(source)
        end = next(i for i,node in enumerate(tree.body) if isinstance(node, ast.FunctionDef) and node.name=='build_figures')
        definitions = tree.body[:end+1]
        self.assertTrue(all(isinstance(node,(ast.Import,ast.ImportFrom,ast.Assign,ast.FunctionDef)) for node in definitions))
        scope = {}
        exec(compile(ast.Module(body=definitions,type_ignores=[]),'<notebook producer>','exec'),scope)
        figures = scope['build_figures'](P)
        _, saved = chart_contract(P)
        paths = {Path(item['path']).stem: P/item['path'] for item in saved}
        self.assertEqual(len(paths),7)
        self.assertEqual(set(figures),set(paths))
        self.assertEqual(set(paths.values()),set((P/'outputs/figures').glob('*.json')))
        messages=json.loads((P/'translations.json').read_text())
        self.assertEqual(set(messages['en']),set(messages['pt-BR']))
        for name,fig in figures.items():
            with self.subTest(figure=name):
                en=json.loads(paths[name].read_text())
                pt=json.loads((paths[name].parent/'pt-BR'/paths[name].name).read_text())
                for spec in (en,pt):
                    go.Figure(spec)
                    self.assertEqual(spec['layout']['paper_bgcolor'],'rgba(0,0,0,0)')
                    self.assertEqual(spec['layout']['plot_bgcolor'],'rgba(0,0,0,0)')
                produced=json.loads(fig.to_json())
                # Plotly's bundled default template may differ between installed versions.
                produced['layout'].pop('template',None)
                en['layout'].pop('template',None)
                self.assertEqual(produced,en)
                for a,b in zip(en['data'],pt['data'],strict=True):
                    assert_scientific_fields(a,b)

    def test_notebook(self):nbformat.validate(nbformat.read(P/'labor_market_and_wage_modeling.ipynb',as_version=4))
    def test_synthetic(self):
        x=np.column_stack([np.ones(6),np.arange(6.)]);y=np.arange(6.)*2+3;w=np.arange(1.,7.)
        np.testing.assert_allclose(fit(x,y,w)[0],[3,2]);np.testing.assert_allclose(fit(x,y,w*10)[0],[3,2]);np.testing.assert_allclose(quantiles_sorted(np.arange(1.,5.),np.ones(4),(.5,)),[2]);np.testing.assert_allclose(decomposition(x,y,w,x,y+1,w)[0],[-1,0,-1,0,-1],atol=1e-10)
        p=np.array([1.]);rep=np.repeat(p[None,:],200,axis=0);self.assertEqual(inference(p,rep)['se'],[0.]);self.assertEqual(split_group(np.array([b'a',b'a'])).tolist()[0],split_group(np.array([b'a',b'a'])).tolist()[1])


def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('hourly_means', 'employee_proxy', 'model_rmse', 'schooling', 'decomposition', 'quantiles')
    retained_only = ('sample_flow',)
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.wage.chart.{name}.title'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__=='__main__':unittest.main(verbosity=2)
