"""Responsibility: Generate Credit Risk Plotly charts from live or saved analytical tables.
Boundaries: No model fitting, notebook execution, publication or implicit source writes.
"""
import argparse
import csv
import json
import math
from copy import deepcopy
from xml.etree import ElementTree
from pathlib import Path


def column(rows, name, convert=float):
    return [convert(row[name]) for row in rows]


def indexed(rows, *keys):
    result = {tuple(row[key] for key in keys): row for row in rows}
    if len(result) != len(rows):
        raise ValueError(f'Duplicate table keys: {keys}')
    return result


def trace(x, y, **extra):
    return {'x': x, 'y': y, **extra}


def reconstruct(project, *, tables=None, names=None):
    """Produce data in the existing editorial trace order, independently of chart values."""
    requested = set(CHART_NAMES if names is None else names)
    if not requested or not requested <= set(CHART_NAMES):
        raise ValueError('Unknown chart selection')

    def table(name):
        if tables is not None:
            return tables[name]
        with (project / 'outputs/tables' / f'{name}.csv').open(encoding='utf-8', newline='') as stream:
            return list(csv.DictReader(stream))

    data = {}
    if 'monthly_finances' in requested:
        rows = table('monthly_finances')
        months = column(rows, 'month', str)
        data['monthly_finances'] = [trace(months, column(rows, field)) for field in
                                    ('mean_bill_ntd', 'median_bill_ntd', 'mean_payment_ntd', 'median_payment_ntd')]

    if 'status_rates' in requested:
        rows = table('status_rates')
        status, counts = column(rows, 'pay_0', str), column(rows, 'records')
        data['status_rates'] = [trace(status, [v / 100 for v in column(rows, 'default_rate_pct')], customdata=counts),
                                trace(status, counts, customdata=counts)]

    if 'odds_ratios' in requested:
        rows = table('odds_ratios')
        odds = column(rows, 'odds_ratio')
        lower, upper = column(rows, 'ci_lower_95'), column(rows, 'ci_upper_95')
        data['odds_ratios'] = [trace(odds, column(rows, 'feature', str),
                                    customdata=[list(pair) for pair in zip(lower, upper)],
                                    error_x={'array': [hi - value for hi, value in zip(upper, odds)],
                                             'arrayminus': [value - lo for value, lo in zip(odds, lower)]})]

    if 'initial_benchmark' in requested:
        rows = table('initial_feature_comparison')
        data['initial_benchmark'] = [trace(column(rows, field), column(rows, 'family', str)) for field in ('raw', 'augmented')]

    if 'ablation' in requested:
        lookup = indexed(table('ablation'), 'family', 'specification')
        configurations = ('baseline', 'advanced', 'without_bill', 'without_payment', 'without_delay')
        data['ablation'] = []
        for family, offset in [('hist_gradient_boosting', -0.11), ('random_forest', 0.11)]:
            rows = [lookup[family, key] for key in configurations]
            deviations = column(rows, 'ap_std')
            data['ablation'].append(trace(column(rows, 'ap_mean'), [i + offset for i in range(len(rows))],
                                          customdata=deviations, error_x={'array': deviations}))

    if 'class_weights' in requested:
        weights = table('class_weights')
        families = ('catboost', 'lightgbm', 'xgboost')
        data['class_weights'] = []
        for field in ('mean_score', 'brier_mean'):
            for family in families:
                rows = sorted((r for r in weights if r['family'] == family), key=lambda r: float(r['positive_weight']))
                data['class_weights'].append(trace(column(rows, 'positive_weight'), column(rows, field)))
        distribution = indexed(table('development_class_distribution'), 'class_label')
        prevalence = int(distribution['default',]['records']) / sum(int(r['records']) for r in distribution.values())
        weight_values = column(weights, 'positive_weight', int)
        data['class_weights'].append(trace([min(weight_values), max(weight_values)], [prevalence, prevalence]))

    if 'ensemble_differences' in requested:
        rows = table('ensemble_differences')
        data['ensemble_differences'] = [trace(column(rows, 'fold', str), column(rows, 'catboost_two_specifications'))]

    if 'permutation_importance' in requested:
        rows = table('permutation_importance')
        data['permutation_importance'] = []
        for stem in ('ap_drop', 'brier_increase'):
            deviations = column(rows, f'{stem}_std')
            data['permutation_importance'].append(trace(column(rows, f'{stem}_mean'), column(rows, 'block', str),
                                                        customdata=deviations, error_x={'array': deviations}))

    if 'reliability' in requested:
        reliability = table('holdout_reliability')
        data['reliability'] = [trace([0, 1], [0, 1])]
        for method in ('raw', 'sigmoid'):
            rows = [r for r in reliability if r['method'] == method]
            data['reliability'].append(trace(column(rows, 'mean_pd'), column(rows, 'observed_rate'), customdata=column(rows, 'records')))

    if 'policy_costs' in requested:
        lookup = indexed(table('holdout_policy_costs'), 'fn_to_fp_cost_ratio', 'policy')
        ratios = sorted({key[0] for key in lookup}, key=int)
        labels = [f'{r}:1' for r in ratios]
        baseline = [int(lookup[r, 'fixed_0_50']['total_cost']) for r in ratios]
        data['policy_costs'] = []
        for policy in ('theoretical', 'empirical_minimum'):
            costs = [int(lookup[r, policy]['total_cost']) for r in ratios]
            data['policy_costs'].append(trace(labels, [a / b for a, b in zip(costs, baseline)], customdata=costs))
        data['policy_costs'].append(trace(labels, [1] * len(ratios)))

    if 'sensitivity' in requested:
        rows = table('holdout_sensitivity')
        lookup = indexed(rows, 'lgd', 'ccf', 'pd_odds_multiplier')
        lgds, ccfs, multipliers = (sorted({row[key] for row in rows}, key=float) for key in ('lgd', 'ccf', 'pd_odds_multiplier'))
        grids = [[[float(lookup[l, c, m]['expected_loss']) / 1_000_000 for c in ccfs] for l in lgds] for m in multipliers]
        maximum = max(value for grid in grids for row in grid for value in row)
        data['sensitivity'] = [trace(list(map(float, ccfs)), list(map(float, lgds)), z=grid, zmin=0, zmax=maximum) for grid in grids]

    if 'rating_diagnostics' in requested:
        rows = table('holdout_ratings')
        ratings = column(rows, 'rating', str)
        counts = column(rows, 'records')
        data['rating_diagnostics'] = [trace(ratings, column(rows, field), customdata=counts) for field in
                                       ('mean_pd', 'observed_rate', 'expected_loss_share')]

    if 'capacity_tradeoff' in requested:
        capacity = table('holdout_capacity')
        data['capacity_tradeoff'] = []
        for field in ('default_capture', 'default_loss_proxy_capture'):
            for method in ('pd', 'expected_loss', 'exposure'):
                rows = sorted((r for r in capacity if r['method'] == method), key=lambda r: float(r['capacity']))
                data['capacity_tradeoff'].append(trace(column(rows, 'capacity'), column(rows, field), customdata=column(rows, 'selected')))

    if 'subgroup_gaps' in requested:
        data['subgroup_gaps'] = []
        for metric in ('tpr', 'fpr'):
            for name in ('threshold_subgroup_gaps', 'holdout_subgroup_gaps'):
                rows = [r for r in table(name) if r['metric'] == metric]
                data['subgroup_gaps'].append(trace(column(rows, 'max_minus_min'), column(rows, 'attribute', str),
                                                    customdata=column(rows, 'eligible_groups')))

    return data


def prepare(project, *, tables=None, names=None):
    """Generate complete chart specifications from authored presentation and analytical rows."""
    generated = reconstruct(project, tables=tables, names=names)
    records = json.loads((project / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    paths = {Path(r['path']).stem: Path(r['path']) for r in records}
    if set(paths) != set(CHART_NAMES) or len(paths) != len(records):
        raise ValueError('Chart inventory differs from the preparation contract')
    messages = json.loads((project / 'translations.json').read_text(encoding='utf-8'))
    result = {}
    templates = json.loads((project / 'content/chart_templates.json').read_text(encoding='utf-8'))
    if set(templates) != set(CHART_NAMES):
        raise ValueError('Template inventory differs')
    for name, payloads in generated.items():
        relative = paths[name]
        if relative != Path('content/charts') / f'{name}.json':
            raise ValueError(f'Unexpected chart path: {relative}')
        specification = deepcopy(templates[name])
        traces = specification['figure']['data']
        if len(traces) != len(payloads):
            raise ValueError(f'Trace count mismatch: {name}')
        for original, payload in zip(traces, payloads):
            for key, value in payload.items():
                if key.startswith('error_'):
                    original.setdefault(key, {}).update(value)
                else:
                    original[key] = value
        if name == 'reliability':
            for item in traces[1:]:
                counts = item['customdata']
                item['marker']['size'] = [6 + 14 * math.sqrt(n / max(counts)) for n in counts]
        if name == 'status_rates':
            for item in traces:
                item['marker']['pattern']['shape'] = ['/' if n < 20 else '' for n in item['customdata']]
            for binding in specification['colors']:
                binding['index'] = [1 if n < 20 else 0 for n in traces[binding['trace']]['customdata']]
        # Refuse changed categories rather than silently reassigning editorial labels.
        layout = specification['figure']['layout']
        for item in traces:
            for coordinate in ('x', 'y'):
                axis = layout[coordinate + 'axis' + item[coordinate + 'axis'][1:]]
                if 'categoryarray' in axis and axis['categoryarray'] != item[coordinate]:
                    raise ValueError(f'Category order differs from saved evidence: {name}')
                if 'categoryarray' in axis and axis.get('tickvals') != item[coordinate]:
                    raise ValueError(f'Category ticks differ from saved evidence: {name}')
        # Counts embedded in rating labels must also remain consistent in both languages.
        if name == 'rating_diagnostics':
            labels = [f'{r} (n={int(n)})' for r, n in zip(payloads[0]['x'], payloads[0]['customdata'])]
            for axis in ('xaxis', 'xaxis2'):
                specification['figure']['layout'][axis]['ticktext'] = labels
                keys = specification['translations']['layout'][f'{axis}.ticktext']
                for locale, dictionary in messages.items():
                    if [dictionary[k] for k in keys] != labels:
                        raise ValueError(f'Rating count labels differ from saved evidence: {locale}, {axis}')
        result[relative] = specification
    return result



CHART_NAMES = ('monthly_finances', 'status_rates', 'odds_ratios', 'initial_benchmark', 'ablation', 'class_weights', 'ensemble_differences', 'permutation_importance', 'reliability', 'policy_costs', 'sensitivity', 'rating_diagnostics', 'capacity_tradeoff', 'subgroup_gaps')
TABLE_COLUMNS = {'partitions': ['partition', 'records', 'share_pct', 'financial_groups'], 'monthly_finances': ['month', 'mean_bill_ntd', 'median_bill_ntd', 'mean_payment_ntd', 'median_payment_ntd', 'positive_delay_pct'], 'status_rates': ['pay_0', 'records', 'defaults', 'default_rate_pct'], 'odds_ratios': ['feature', 'coefficient', 'odds_ratio', 'ci_lower_95', 'ci_upper_95', 'p_value_nominal'], 'initial_feature_comparison': ['family', 'augmented', 'raw', 'augmented_minus_raw_ap'], 'ablation': ['family', 'configuration', 'specification', 'ap_mean', 'ap_std', 'roc_auc_mean', 'brier_mean'], 'class_weights': ['family', 'configuration', 'specification', 'positive_weight', 'ap_mean', 'ap_std', 'roc_auc_mean', 'brier_mean', 'log_loss_mean', 'mean_score'], 'ensemble_comparison': ['candidate', 'ap_mean', 'ap_std', 'roc_auc_mean', 'brier_mean', 'log_loss_mean', 'delta_ap_vs_champion', 'folds_beating_champion'], 'ensemble_differences': ['fold', 'catboost_alternative', 'catboost_initial', 'catboost_lightgbm', 'catboost_tuned', 'catboost_two_specifications', 'catboost_xgboost', 'lightgbm_tuned', 'three_family_vote', 'xgboost_tuned'], 'permutation_importance': ['block', 'ap_drop_mean', 'ap_drop_std', 'brier_increase_mean', 'brier_increase_std'], 'holdout_metrics': ['method', 'ap', 'roc_auc', 'brier', 'log_loss', 'mean_pd', 'observed_rate'], 'holdout_reliability': ['method', 'bin', 'records', 'mean_pd', 'observed_rate'], 'holdout_policy_costs': ['fn_to_fp_cost_ratio', 'policy', 'threshold', 'tn', 'fp', 'fn', 'tp', 'flag_rate', 'precision', 'recall', 'cost_per_record', 'total_cost'], 'holdout_scenarios': ['scenario', 'lgd', 'ccf', 'records', 'defaults', 'mean_pd', 'observed_rate', 'total_ead', 'exposure_weighted_pd', 'expected_loss', 'observed_default_loss_proxy'], 'holdout_sensitivity': ['lgd', 'ccf', 'pd_odds_multiplier', 'records', 'defaults', 'mean_pd', 'observed_rate', 'total_ead', 'exposure_weighted_pd', 'expected_loss', 'observed_default_loss_proxy'], 'holdout_ratings': ['rating', 'records', 'defaults', 'mean_pd', 'observed_rate', 'total_ead', 'exposure_weighted_pd', 'expected_loss', 'observed_default_loss_proxy', 'expected_loss_share'], 'holdout_capacity': ['method', 'capacity', 'selected', 'defaults_captured', 'default_capture', 'expected_loss_captured', 'expected_loss_capture', 'default_loss_proxy_captured', 'default_loss_proxy_capture'], 'holdout_subgroup_gaps': ['attribute', 'metric', 'eligible_groups', 'max_minus_min'], 'development_class_distribution': ['class_label', 'records', 'share_pct'], 'threshold_subgroup_gaps': ['attribute', 'metric', 'eligible_groups', 'max_minus_min']}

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


def table_rows(name, frame):
    """Use the same displayed precision and column aliases as the audited table export."""
    return [dict(zip(TABLE_COLUMNS[name], row)) for row in
            extract_saved_table(name, frame.to_html(), TABLE_COLUMNS[name])]


def render_credit_charts(project, names, tables):
    """Render the requested section from current analytical tables without reading web output."""
    import sys
    shared = str(project.parent)
    if shared not in sys.path:
        sys.path.insert(0, shared)
    from plotly_notebook import display_chart
    specs = prepare(project, tables=tables, names=names)
    for name in names:
        display_chart(project, 'plot-' + name.replace('_', '-'), specs[Path('content/charts') / f'{name}.json'])
    return specs


def export_credit_charts(project, specifications, output):
    """Explicitly export the complete generated inventory to a new external directory."""
    if set(specifications) != {Path('content/charts') / f'{name}.json' for name in CHART_NAMES}:
        raise ValueError('Incomplete chart export')
    output = Path(output).expanduser().resolve()
    repository = next((parent for parent in (project, *project.parents)
                       if (parent / '.git').exists()), project)
    if output.is_relative_to(repository) or output.exists():
        raise ValueError('Output must be a new directory outside the source repository')
    (output / 'content/charts').mkdir(parents=True)
    for relative, spec in specifications.items():
        (output / relative).write_text(json.dumps(spec, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path(__file__).resolve().parent)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true', help='Compare reconstructed payloads with versioned specifications')
    mode.add_argument('--output', type=Path, help='Write reconstructed specifications to a new directory outside the project')
    args = parser.parse_args()
    project = args.project.resolve(strict=True)
    specifications = prepare(project)
    if args.check:
        for relative, spec in specifications.items():
            original = json.loads((project / relative).read_text(encoding='utf-8'))
            if original != spec:
                raise SystemExit(f'Data mismatch: {relative}')
            print(f'PASS: {relative.name}')
    else:
        export_credit_charts(project, specifications, args.output)
    print(f'PASS: {len(specifications)} chart specifications; source files unchanged')


if __name__ == '__main__':
    main()
