"""Responsibility: Reconcile saved aggregate tables and canonical chart specifications.
Boundaries: No model fitting, network, source data or write operations.
"""
import csv
import json
import math
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import ast
import plotly.graph_objects as go


def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def rows(name):
    with (ROOT/'outputs/tables'/f'{name}.csv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def assert_fold_set(rows):
    assert sorted(int(row['fold']) for row in rows) == list(range(4)), "Unexpected fold IDs"


class SavedEvidence(unittest.TestCase):
    def test_tables(self):
        counts = {'benchmark':3,'calibration_bins':65,'cohort_flow':5,'curve_grid':2020,
                  'fold_metrics':80,'metrics':40,'missing_features':27,'odds_ratios':16,
                  'paired_deltas':8,'permutation_importance':33,'prevalence':114,
                  'subgroup_metrics':220,'survey_domains':4}
        self.assertEqual({p.stem for p in (ROOT/'outputs/tables').glob('*.csv')},set(counts))
        for name,n in counts.items(): self.assertEqual(len(rows(name)),n,name)

    def test_benchmark(self):
        r=rows('benchmark')
        for v in r:
            self.assertEqual(int(v['n']),2938)
            self.assertAlmostEqual(round(float(v['estimate'])*100,1),float(v['official_percent']))
            self.assertAlmostEqual(round(float(v['se'])*100,1),float(v['official_se_percentage_points']))
        self.assertAlmostEqual(float(r[0]['estimate'])+float(r[1]['estimate']),float(r[2]['estimate']),places=12)

    def test_prevalence_and_suppression(self):
        suppressed=[]
        for r in rows('prevalence'):
            if r['reliability_screen_pass']=='False':
                suppressed.append(r)
                self.assertTrue(all(r[k]=='' for k in ('estimate','se','variance','ci_low','ci_high','deff_srs_with_replacement','effective_n_capped')))
            else:
                self.assertAlmostEqual(float(r['se'])**2,float(r['variance']),places=12)
                self.assertLessEqual(float(r['ci_low']),float(r['estimate']))
                self.assertLessEqual(float(r['estimate']),float(r['ci_high']))
        self.assertEqual(len(suppressed),3)
        self.assertEqual({r['category'] for r in suppressed},{'underweight'})

    def test_metrics(self):
        for r in rows('metrics')+rows('fold_metrics'):
            tp,fn,tn,fp=(float(r[k]) for k in ('tp','fn','tn','fp'))
            self.assertAlmostEqual(tp+fn+tn+fp,1,places=12)
            self.assertAlmostEqual(tp+fn,float(r['prevalence']),places=12)
            self.assertAlmostEqual(tp/(tp+fn),float(r['sensitivity']),places=12)
            self.assertAlmostEqual(tn/(tn+fp),float(r['specificity']),places=12)
        weighted=[r for r in rows('metrics') if r['scope']=='pooled_weighted']
        self.assertEqual(len(weighted),20)
        for r in rows('paired_deltas'):
            a,b=[next(m for m in weighted if (m['cohort'],m['model'],m['variant'])==(r['cohort'],r['model'],v)) for v in ('B1','B2')]
            for k in ('average_precision','roc_auc','brier','sensitivity','specificity'):
                self.assertAlmostEqual(float(b[k])-float(a[k]),float(r[k]),places=12)

    def test_fold_coverage(self):
        for r in rows('metrics'):
            subset=[f for f in rows('fold_metrics') if all(f[k]==r[k] for k in ('cohort','variant','model'))]
            assert_fold_set(subset)
            self.assertEqual(sum(int(f['test_n']) for f in subset),int(r['n']))
            self.assertEqual(sum(int(f['positive_n']) for f in subset),int(r['positive_n']))
            self.assertTrue(all(int(f['train_n'])+int(f['test_n'])==int(r['n']) for f in subset))

    def test_native_figures(self):
        # Execute only the notebook producer definitions, not cells that write/show outputs.
        notebook = json.loads((ROOT/'diabetes_screening_and_risk_factor_analysis.ipynb').read_text(encoding='utf-8'))
        source = ''.join(notebook['cells'][3]['source'])
        tree = ast.parse(source)
        end = next(i for i,node in enumerate(tree.body) if isinstance(node, ast.FunctionDef) and node.name=='build_figures')
        definitions = tree.body[:end+1]
        self.assertTrue(all(isinstance(node,(ast.Import,ast.ImportFrom,ast.Assign,ast.FunctionDef)) for node in definitions))
        scope = {}
        exec(compile(ast.Module(body=definitions,type_ignores=[]),'<notebook producer>','exec'),scope)
        figures = scope['build_figures'](ROOT)
        _, saved = chart_contract(ROOT)
        paths = {Path(item['path']).stem: ROOT/item['path'] for item in saved}
        self.assertEqual(len(paths),11)
        self.assertEqual(set(figures),set(paths))
        self.assertEqual(set(paths.values()),set((ROOT/'outputs/figures').glob('*.json')))
        messages=json.loads((ROOT/'translations.json').read_text())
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

    def test_public_boundaries(self):
        _, saved = chart_contract(ROOT)
        en = {ROOT/item['path'] for item in saved}
        pt = {path.parent/'pt-BR'/path.name for path in en}
        self.assertEqual(set((ROOT/'outputs').rglob('*.json')), en | pt)
        self.assertFalse(list(ROOT.glob('LICENSE*')))
        self.assertFalse((ROOT/'datasets').exists())
        for p in ROOT.rglob('*'):
            if p.is_file() and p.suffix in ('.py','.csv','.md','.ipynb','.json'):
                self.assertNotIn('/home/' + 'eduardo',p.read_text(encoding='utf-8'),p.name)



def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('benchmark', 'prevalence_age', 'prevalence_bmi', 'odds_ratios', 'mec_ap', 'fasting_ap', 'fasting_pr', 'fasting_calibration', 'fasting_age_performance')
    retained_only = ('fasting_importance', 'fasting_roc')
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.diabetes.chart.{name}.title'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__=='__main__': unittest.main()
