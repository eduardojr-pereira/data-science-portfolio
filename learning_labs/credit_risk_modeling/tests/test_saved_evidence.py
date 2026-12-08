"""Responsibility: Validate saved Credit Risk analytical artifacts and their notebook provenance.
Boundaries: No notebook execution, training, output mutation or publication.
"""
import ast
import base64
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest
from xml.etree import ElementTree

import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_SHA = 'd64f9b8e9dfeed82bc60e36eaffc9c78af7b7e5a723c8344b24ee3f46943d7f6'
DATASET_SHA = '30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933'
FIGURES = ('monthly_finances', 'status_rates', 'odds_ratios', 'initial_benchmark',
           'ablation', 'class_weights', 'ensemble_differences', 'permutation_importance',
           'reliability', 'policy_costs', 'sensitivity', 'rating_diagnostics',
           'capacity_tradeoff', 'subgroup_gaps')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def saved_figures(notebook):
    """Associate saved PNGs with top-level plot calls, not execution counters."""
    result = {}
    for cell in notebook.cells:
        if cell.cell_type != 'code':
            continue
        calls = [node.value.func.id[5:] for node in ast.parse(cell.source).body
                 if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)
                 and isinstance(node.value.func, ast.Name)
                 and node.value.func.id.startswith('plot_')]
        images = [output['data']['image/png'] for output in cell.outputs
                  if 'image/png' in output.get('data', {})]
        if not calls and not images:
            continue
        if len(calls) != len(images):
            raise ValueError(f'Figure call/output mismatch: {calls}, {len(images)} PNGs')
        for name, encoded in zip(calls, images):
            binary = base64.b64decode(encoded, validate=True)
            if name in result or not binary.startswith(b'\x89PNG\r\n\x1a\n'):
                raise ValueError(f'Invalid or duplicate PNG: {name}')
            result[name] = binary
    if tuple(result) != FIGURES:
        raise ValueError(f'Unexpected figure inventory: {tuple(result)}')
    return result


def extract_saved_table(name, html, columns):
    """Recover exact displayed strings from the audited pandas table format."""
    start = html.index('<table ')
    end = html.index('</table>', start) + len('</table>')
    if html.count('<table ') != 1 or html.count('</table>') != 1:
        raise ValueError(f'Expected one saved table: {name}')
    table = ElementTree.fromstring(html[start:end])
    headers = [[(cell.text or '').strip() for cell in row]
               for row in table.findall('thead/tr')]
    if len(headers) not in (1, 2):
        raise ValueError(f'Unsupported table header: {name}')
    header = headers[0]
    if len(headers) == 2:
        if len(headers[1]) != len(header):
            raise ValueError(f'Header width mismatch: {name}')
        header = [index or column for column, index in zip(header, headers[1])]
    # These are explicit editorial aliases in the original CSV extraction.
    aliases = {'odds_ratios': ('', 'feature'),
               'holdout_metrics': ('', 'method'),
               'development_class_distribution': ('default_next_month', 'class_label')}
    if name in aliases:
        before, after = aliases[name]
        if header[0] != before:
            raise ValueError(f'Unexpected index label: {name}')
        header[0] = after
    drop_index = header == [''] + columns
    if (header[1:] if drop_index else header) != columns:
        raise ValueError(f'Unexpected table columns: {name}: {header}')
    rows = []
    remaining = 0
    group = None
    for row in table.findall('tbody/tr'):
        cells = list(row)
        values = [(cell.text or '').strip() for cell in cells]
        spans = [i for i, cell in enumerate(cells) if 'rowspan' in cell.attrib]
        if any('colspan' in cell.attrib for cell in cells):
            raise ValueError(f'Unsupported column span: {name}')
        if spans:
            if name != 'holdout_reliability' or spans != [0] or remaining:
                raise ValueError(f'Unsupported row span: {name}')
            remaining = int(cells[0].attrib['rowspan']) - 1
            if remaining < 1:
                raise ValueError(f'Invalid row span: {name}')
            group = values[0]
        elif remaining:
            values.insert(0, group)
            remaining -= 1
        if drop_index:
            values = values[1:]
        if len(values) != len(columns):
            raise ValueError(f'Unexpected row width: {name}')
        rows.append(values)
    if remaining:
        raise ValueError(f'Incomplete row span: {name}')
    return rows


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
            self.assertIsNotNone(cell.execution_count)
            self.assertFalse(any(o.output_type == 'error' for o in cell.outputs))

    def test_figures(self):
        notebook = nbformat.read(ROOT / 'credit_risk_modeling.ipynb', 4)
        figures = saved_figures(notebook)
        folder = ROOT / 'outputs/figures'
        self.assertEqual({p.name for p in folder.iterdir()}, {n + '.png' for n in FIGURES})
        for name, binary in figures.items():
            self.assertEqual((folder / (name + '.png')).read_bytes(), binary, name)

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
