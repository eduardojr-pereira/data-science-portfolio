"""Validate published analytical artifacts without executing notebook cells."""
import ast
import base64
import hashlib
from pathlib import Path
import unittest

import nbformat

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_SHA = '76c2f2119f24b3a7b15b80f038b229ae41c71d90e1af9bd5adee33378418cf09'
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

if __name__ == '__main__':
    unittest.main(verbosity=2)
