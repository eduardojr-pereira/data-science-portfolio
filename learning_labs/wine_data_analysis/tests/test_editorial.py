from pathlib import Path
import sys, json, csv, unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from prepare_charts import CHARTS, figure
class Editorial(unittest.TestCase):
    def test_charts(self):
        for chart in CHARTS:
            for lang in ('en','pt-BR'):
                for theme in ('light','dark'):
                    with self.subTest(chart=chart,lang=lang,theme=theme):
                        self.assertTrue(len(figure(chart,lang,theme).data))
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
if __name__=='__main__': unittest.main()
