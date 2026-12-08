"""Responsibility: Reconstruct Credit Risk interactive chart payloads from saved tables.
Boundaries: No notebook execution, model fitting, presentation redesign or source writes.
"""
import argparse
import csv
import json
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


def reconstruct(project):
    """Produce data in the existing editorial trace order, independently of chart values."""
    def table(name):
        with (project / 'outputs/tables' / f'{name}.csv').open(encoding='utf-8', newline='') as stream:
            return list(csv.DictReader(stream))

    data = {}
    rows = table('monthly_finances')
    months = column(rows, 'month', str)
    data['monthly_finances'] = [trace(months, column(rows, field)) for field in
                                ('mean_bill_ntd', 'median_bill_ntd', 'mean_payment_ntd', 'median_payment_ntd')]

    rows = table('status_rates')
    status, counts = column(rows, 'pay_0', str), column(rows, 'records')
    data['status_rates'] = [trace(status, [v / 100 for v in column(rows, 'default_rate_pct')], customdata=counts),
                            trace(status, counts, customdata=counts)]

    rows = table('odds_ratios')
    odds = column(rows, 'odds_ratio')
    lower, upper = column(rows, 'ci_lower_95'), column(rows, 'ci_upper_95')
    data['odds_ratios'] = [trace(odds, column(rows, 'feature', str),
                                customdata=[list(pair) for pair in zip(lower, upper)],
                                error_x={'array': [hi - value for hi, value in zip(upper, odds)],
                                         'arrayminus': [value - lo for value, lo in zip(odds, lower)]})]

    rows = table('initial_feature_comparison')
    data['initial_benchmark'] = [trace(column(rows, field), column(rows, 'family', str)) for field in ('raw', 'augmented')]

    lookup = indexed(table('ablation'), 'family', 'specification')
    configurations = ('baseline', 'advanced', 'without_bill', 'without_payment', 'without_delay')
    data['ablation'] = []
    for family, offset in [('hist_gradient_boosting', -0.11), ('random_forest', 0.11)]:
        rows = [lookup[family, key] for key in configurations]
        deviations = column(rows, 'ap_std')
        data['ablation'].append(trace(column(rows, 'ap_mean'), [i + offset for i in range(len(rows))],
                                      customdata=deviations, error_x={'array': deviations}))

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

    rows = table('ensemble_differences')
    data['ensemble_differences'] = [trace(column(rows, 'fold', str), column(rows, 'catboost_two_specifications'))]

    rows = table('permutation_importance')
    data['permutation_importance'] = []
    for stem in ('ap_drop', 'brier_increase'):
        deviations = column(rows, f'{stem}_std')
        data['permutation_importance'].append(trace(column(rows, f'{stem}_mean'), column(rows, 'block', str),
                                                    customdata=deviations, error_x={'array': deviations}))

    reliability = table('holdout_reliability')
    data['reliability'] = [trace([0, 1], [0, 1])]
    for method in ('raw', 'sigmoid'):
        rows = [r for r in reliability if r['method'] == method]
        data['reliability'].append(trace(column(rows, 'mean_pd'), column(rows, 'observed_rate'), customdata=column(rows, 'records')))

    lookup = indexed(table('holdout_policy_costs'), 'fn_to_fp_cost_ratio', 'policy')
    ratios = sorted({key[0] for key in lookup}, key=int)
    labels = [f'{r}:1' for r in ratios]
    baseline = [int(lookup[r, 'fixed_0_50']['total_cost']) for r in ratios]
    data['policy_costs'] = []
    for policy in ('theoretical', 'empirical_minimum'):
        costs = [int(lookup[r, policy]['total_cost']) for r in ratios]
        data['policy_costs'].append(trace(labels, [a / b for a, b in zip(costs, baseline)], customdata=costs))
    data['policy_costs'].append(trace(labels, [1] * len(ratios)))

    rows = table('holdout_sensitivity')
    lookup = indexed(rows, 'lgd', 'ccf', 'pd_odds_multiplier')
    lgds, ccfs, multipliers = (sorted({row[key] for row in rows}, key=float) for key in ('lgd', 'ccf', 'pd_odds_multiplier'))
    grids = [[[float(lookup[l, c, m]['expected_loss']) / 1_000_000 for c in ccfs] for l in lgds] for m in multipliers]
    maximum = max(value for grid in grids for row in grid for value in row)
    data['sensitivity'] = [trace(list(map(float, ccfs)), list(map(float, lgds)), z=grid, zmin=0, zmax=maximum) for grid in grids]

    rows = table('holdout_ratings')
    ratings = column(rows, 'rating', str)
    counts = column(rows, 'records')
    data['rating_diagnostics'] = [trace(ratings, column(rows, field), customdata=counts) for field in
                                   ('mean_pd', 'observed_rate', 'expected_loss_share')]

    capacity = table('holdout_capacity')
    data['capacity_tradeoff'] = []
    for field in ('default_capture', 'default_loss_proxy_capture'):
        for method in ('pd', 'expected_loss', 'exposure'):
            rows = sorted((r for r in capacity if r['method'] == method), key=lambda r: float(r['capacity']))
            data['capacity_tradeoff'].append(trace(column(rows, 'capacity'), column(rows, field), customdata=column(rows, 'selected')))

    data['subgroup_gaps'] = []
    for metric in ('tpr', 'fpr'):
        for name in ('threshold_subgroup_gaps', 'holdout_subgroup_gaps'):
            rows = [r for r in table(name) if r['metric'] == metric]
            data['subgroup_gaps'].append(trace(column(rows, 'max_minus_min'), column(rows, 'attribute', str),
                                                customdata=column(rows, 'eligible_groups')))
    return data


def prepare(project):
    """Reuse authored specs as presentation templates; replace every supported data field."""
    generated = reconstruct(project)
    records = json.loads((project / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    paths = {Path(r['path']).stem: Path(r['path']) for r in records}
    if set(paths) != set(generated) or len(paths) != len(records):
        raise ValueError('Chart inventory differs from the preparation contract')
    messages = json.loads((project / 'translations.json').read_text(encoding='utf-8'))
    result = {}
    fields = {'x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'zmin', 'zmax'}
    for name, payloads in generated.items():
        relative = paths[name]
        if relative != Path('content/charts') / f'{name}.json':
            raise ValueError(f'Unexpected chart path: {relative}')
        specification = json.loads((project / relative).read_text(encoding='utf-8'))
        traces = specification['figure']['data']
        if len(traces) != len(payloads):
            raise ValueError(f'Trace count mismatch: {name}')
        for original, payload in zip(traces, payloads):
            if set(original) & fields != set(payload):
                raise ValueError(f'Unsupported or missing data field: {name}')
            for key, value in payload.items():
                if key.startswith('error_'):
                    if set(original[key]) & {'array', 'arrayminus'} != set(value):
                        raise ValueError(f'Error array mismatch: {name}')
                    original[key].update(value)
                else:
                    original[key] = value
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
        output = args.output.resolve()
        repository = next((parent for parent in (project, *project.parents)
                           if (parent / '.git').exists()), project)
        if output.is_relative_to(repository) or output.exists():
            parser.error('Output must be a new directory outside the source repository')
        (output / 'content/charts').mkdir(parents=True)
        for relative, spec in specifications.items():
            (output / relative).write_text(json.dumps(spec, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    print(f'PASS: {len(specifications)} chart specifications; source files unchanged')


if __name__ == '__main__':
    main()
