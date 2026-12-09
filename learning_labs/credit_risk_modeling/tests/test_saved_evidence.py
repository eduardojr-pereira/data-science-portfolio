"""Responsibility: Validate saved Credit Risk analytical artifacts and their notebook provenance.
Boundaries: No notebook execution, training, output mutation or publication.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest

import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_SHA = 'b7b15e3375c32e57a06ffbbce7c6b7413e7617d73595f5e0cc414555993d8512'
DATASET_SHA = '30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933'
FIGURES = ('monthly_finances', 'status_rates', 'odds_ratios', 'initial_benchmark',
           'ablation', 'class_weights', 'ensemble_differences', 'permutation_importance',
           'reliability', 'policy_costs', 'sensitivity', 'rating_diagnostics',
           'capacity_tradeoff', 'subgroup_gaps')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent))
from prepare_charts import extract_saved_table, prepare
from plotly_notebook import figure_bundle, MIME

PLOTLY_CELLS = {23: ('monthly_finances',), 28: ('status_rates',), 46: ('odds_ratios',), 56: ('initial_benchmark',), 63: ('ablation',), 81: ('class_weights',), 87: ('ensemble_differences',), 119: ('permutation_importance',), 125: ('reliability', 'policy_costs'), 130: ('sensitivity', 'rating_diagnostics', 'capacity_tradeoff', 'subgroup_gaps')}
HISTORICAL_PNG_SHA = {'sensitivity.png': '845841e0d5ed5883a9c94064408faf20a7c63d2e0e63593f5eead2f17a7b2f87', 'permutation_importance.png': '31182e4e4e16b2e0c1b74dbab586368cd1538087d9eeff4356226fce0196df14', 'rating_diagnostics.png': 'b7e2c61bb7ff0de800afd6641d0f06e69da5c20029ec4e30f4c90a3a38ac0168', 'class_weights.png': 'b35d42554a06a1629a32ea6cdb3ba78f9c9f9b342ec4fc7b7fe981b0f831313e', 'subgroup_gaps.png': '8ebfc777120d0dc31549677870b556020f7264d50fd6c170f97964bb186c49db', 'initial_benchmark.png': '8a7be555ab35bb79fa558ad7121481cad19c1eedbfba19aeea2f406ceb0fb8cf', 'capacity_tradeoff.png': '2b3f80a2a3c0828eb2c67c3f33e8f915fa6e1b1caacde158291769ca9968305f', 'ensemble_differences.png': '36aeb706911ee12690397861356488b37cf7a0e9220d47583c69323c13af722b', 'odds_ratios.png': '4d1d1fb0654ff964136f967de1be8f819e60ca5e9db1bcaf1c6335622a9aad1c', 'status_rates.png': 'cd8fa58258785c34f8ea9645fcae36f4a565e98dada3694ec41597a4aab16cb2', 'monthly_finances.png': '6436b5a0ce66dad1274239acb28edfb71b1c2e78f83b3227e3419d7603142067', 'policy_costs.png': '3288c89f08f7b230735033d1d2a9b13b92c8816e0482f6aec76be20521613efe', 'reliability.png': '7597bb89456d3125a3576ee9bbff9612ffe84901012bfa2070a78cd61fb0d06c', 'ablation.png': '9621be1e3b7c1f17de684d138eebcae01fff214e7f4c565d0b8baab7e62faced'}

class SavedEvidenceTests(unittest.TestCase):
    def test_source_and_notebook(self):
        self.assertEqual(digest(ROOT / 'datasets/credit_card_default.xls'), DATASET_SHA)
        path = ROOT / 'credit_risk_modeling.ipynb'
        self.assertEqual(digest(path), NOTEBOOK_SHA)
        notebook = nbformat.read(path, 4)
        nbformat.validate(notebook)
        self.assertEqual(len(notebook.cells), 134)
        self.assertEqual(sum(c.cell_type == 'markdown' and c.source.startswith('## ') for c in notebook.cells), 14)
        code = [c for c in notebook.cells if c.cell_type == 'code']
        self.assertEqual(len(code), 48)
        for cell in code:
            compile(cell.source, '<notebook>', 'exec')
            if notebook.cells.index(cell) not in {8, *PLOTLY_CELLS}:
                self.assertIsNotNone(cell.execution_count)
            self.assertFalse(any(o.output_type == 'error' for o in cell.outputs))

    def test_figures(self):
        notebook = nbformat.read(ROOT / 'credit_risk_modeling.ipynb', 4)
        specs = prepare(ROOT)
        for index, names in PLOTLY_CELLS.items():
            outputs = notebook.cells[index].outputs
            self.assertEqual(len(outputs), len(names))
            for output, name in zip(outputs, names):
                spec = specs[Path('content/charts') / (name + '.json')]
                expected = figure_bundle(ROOT, 'plot-' + name.replace('_', '-'), spec)
                self.assertEqual(output.data[MIME], expected[MIME], name)
                self.assertNotIn('image/png', output.data)
        folder = ROOT / 'outputs/figures'
        self.assertEqual({p.name for p in folder.iterdir()}, set(HISTORICAL_PNG_SHA))
        for name, expected in HISTORICAL_PNG_SHA.items():
            self.assertEqual(digest(folder / name), expected, name)

    def test_chart_data(self):
        subprocess.run([sys.executable, '-B', str(ROOT / 'prepare_charts.py'),
                        '--project', str(ROOT), '--check'], check=True)

    def test_saved_tables(self):
        notebook = nbformat.read(ROOT / 'credit_risk_modeling.ipynb', 4)
        folder = ROOT / 'outputs/tables'
        manifest = json.loads((folder / 'extraction_manifest.json').read_text(encoding='utf-8'))
        self.assertEqual(manifest['source'], 'saved_notebook_html_outputs')
        self.assertEqual(manifest['precision'], 'original displayed values')
        self.assertIs(manifest['notebook_executed'], False)
        tables = manifest['tables']
        self.assertEqual(len(tables), 20)
        self.assertEqual({path.stem for path in folder.glob('*.csv')}, set(tables))
        total_rows = 0
        for name, entry in tables.items():
            with self.subTest(table=name):
                html = notebook.cells[entry['cell']].outputs[entry['output']]['data']['text/html']
                self.assertEqual(hashlib.sha256(html.encode('utf-8')).hexdigest(), entry['source_html_sha256'])
                columns = entry['columns']
                rows = extract_saved_table(name, html, columns)
                self.assertEqual(len(rows), entry['rows'])
                key_indexes = [columns.index(key) for key in entry['unique_keys']]
                self.assertEqual(len({tuple(row[i] for i in key_indexes) for row in rows}), len(rows))
                stream = io.StringIO(newline='')
                writer = csv.writer(stream, lineterminator='\n')
                writer.writerow(columns)
                writer.writerows(rows)
                expected = stream.getvalue().encode('utf-8')
                path = folder / (name + '.csv')
                self.assertEqual(path.read_bytes(), expected)
                self.assertEqual(digest(path), entry['csv_sha256'])
                total_rows += len(rows)
        self.assertEqual(total_rows, 203)


if __name__ == '__main__':
    unittest.main(verbosity=2)
