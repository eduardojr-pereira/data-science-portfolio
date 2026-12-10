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
from prepare_charts import chart_set


def rows(name):
    with (ROOT/'outputs/tables'/f'{name}.csv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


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
            self.assertEqual(len(subset),4)
            self.assertEqual(sum(int(f['test_n']) for f in subset),int(r['n']))
            self.assertEqual(sum(int(f['positive_n']) for f in subset),int(r['positive_n']))
            self.assertTrue(all(int(f['train_n'])+int(f['test_n'])==int(r['n']) for f in subset))

    def test_chart_contract(self):
        specs,messages=chart_set(ROOT)
        self.assertEqual(len(specs),11)
        self.assertEqual(set(messages['en']),set(messages['pt-BR']))
        self.assertEqual(set(specs),{p.name for p in (ROOT/'content/charts').glob('*.json')})
        # Compare the entire chart namespace, not unrelated report messages.
        local = json.loads((ROOT/'translations.json').read_text(encoding='utf-8'))
        self.assertEqual(set(local), set(messages))
        self.assertEqual(set(local['en']), set(local['pt-BR']))
        chart_messages = {locale: {key: value for key, value in catalog.items()
                                   if key.startswith('content.diabetes.chart.')}
                          for locale, catalog in local.items()}
        self.assertEqual(messages, chart_messages)
        for name,s in specs.items():
            self.assertEqual(s,json.loads((ROOT/'content/charts'/name).read_text(encoding='utf-8')))
            for t in s['figure']['data']:
                self.assertEqual(len(t['x']),len(t['y']))

    def test_public_boundaries(self):
        self.assertFalse(list((ROOT/'outputs').rglob('*.json')))
        self.assertFalse(list(ROOT.glob('LICENSE*')))
        self.assertFalse((ROOT/'datasets').exists())
        for p in ROOT.rglob('*'):
            if p.is_file() and p.suffix in ('.py','.csv','.md','.ipynb','.json'):
                self.assertNotIn('/home/' + 'eduardo',p.read_text(encoding='utf-8'),p.name)

if __name__=='__main__': unittest.main()
