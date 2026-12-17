"""Responsibility: Validate saved Credit Risk analytical artifacts and their notebook provenance.
Boundaries: No notebook execution, training, output mutation or publication.
"""
import csv
import hashlib
import io
import json
from pathlib import Path
import ast
from unittest.mock import patch
import plotly.graph_objects as go
import sys
import unittest

import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_SHA = 'c60a3c244e0472ab16e6deae067410cb16012e24d55a1de0101616b66b6262fa'
DATASET_SHA = '30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933'
FIGURES = ('monthly_finances', 'status_rates', 'odds_ratios', 'initial_benchmark',
           'ablation', 'class_weights', 'ensemble_differences', 'permutation_importance',
           'reliability', 'policy_costs', 'sensitivity', 'rating_diagnostics',
           'capacity_tradeoff', 'subgroup_gaps')
def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent))
def native_producer():
    notebook=nbformat.read(ROOT/'credit_risk_modeling.ipynb',4)
    tree=ast.parse(notebook.cells[8].source)
    end=next(i for i,node in enumerate(tree.body) if isinstance(node,ast.FunctionDef) and node.name=='render_credit_figures')
    definitions=tree.body[:end+1]
    if not all(isinstance(node,(ast.Import,ast.ImportFrom,ast.Assign,ast.FunctionDef)) for node in definitions):
        raise ValueError('Unexpected executable statement in producer definitions')
    scope={}
    exec(compile(ast.Module(body=definitions,type_ignores=[]),'<native producer>','exec'),scope)
    return scope

PLOTLY_CELLS = {23: ('monthly_finances',), 28: ('status_rates',), 46: ('odds_ratios',), 56: ('initial_benchmark',), 63: ('ablation',), 81: ('class_weights',), 87: ('ensemble_differences',), 119: ('permutation_importance',), 125: ('reliability', 'policy_costs'), 130: ('sensitivity', 'rating_diagnostics', 'capacity_tradeoff', 'subgroup_gaps')}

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
        notebook=nbformat.read(ROOT/'credit_risk_modeling.ipynb',4)
        self.assertEqual(sum(len(names) for names in PLOTLY_CELLS.values()),len(FIGURES))
        historical={}
        for index,names in PLOTLY_CELLS.items():
            self.assertEqual(len(notebook.cells[index].outputs),len(names))
            self.assertTrue(all('application/vnd.plotly.v1+json' in output.data and 'image/png' not in output.data for output in notebook.cells[index].outputs))
            historical.update({name:output.data['application/vnd.plotly.v1+json'] for name,output in zip(names,notebook.cells[index].outputs,strict=True)})
        scope=native_producer()
        tables={}
        for path in (ROOT/'outputs/tables').glob('*.csv'):
            with path.open(newline='',encoding='utf-8') as stream:tables[path.stem]=list(csv.DictReader(stream))
        # Reproduce the previous global-name collision and verify independence.
        scope['column']='demographic'
        with patch.object(go.Figure,'show'):
            scope['render_credit_figures'](FIGURES,tables)
        folder=ROOT/'outputs/figures'
        self.assertEqual(set(scope['plotly_figures']),set(FIGURES))
        self.assertEqual({p.stem for p in folder.glob('*.json')},set(FIGURES))
        self.assertEqual({p.stem for p in (folder/'pt-BR').glob('*.json')},set(FIGURES))
        for name,figure in scope['plotly_figures'].items():
            with self.subTest(figure=name):
                en=json.loads((folder/f'{name}.json').read_text())
                pt=json.loads((folder/'pt-BR'/f'{name}.json').read_text())
                actual=json.loads(figure.to_json())
                for spec in (en,pt):
                    go.Figure(spec)
                    self.assertEqual(spec['layout']['paper_bgcolor'],'rgba(0,0,0,0)')
                    self.assertEqual(spec['layout']['plot_bgcolor'],'rgba(0,0,0,0)')
                for a,b,c,h in zip(actual['data'],en['data'],pt['data'],historical[name]['data'],strict=True):
                    assert_scientific_fields(a,b,c,h)

    def test_saved_tables(self):
        extract_saved_table=native_producer()['extract_saved_table']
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
