"""Responsibility: Verify native figures against Bike Sharing datasets, saved exports and temporal protocol.
Boundaries: No source modification, training, page rendering or browser acceptance.
"""
import argparse
import json
import math
from pathlib import Path
import sys
import unittest

import numpy as np
import pandas as pd
import plotly.graph_objects as go


def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


def figure_inventory(charts, actual, translated):
    """Keep the presentation selection separate from saved scientific evidence."""
    mounted_ids = ('composition', 'cv', 'demand', 'holdout', 'hourly-cv',
                   'hourly-errors', 'hourly-profile', 'hourly-workday',
                   'seasonality', 'weather')
    evidence_only_ids = ('corr', 'hourly-heatmap', 'hourly-holdout',
                         'importance', 'residuals', 'weekday')

    def descriptor(name):
        return {'id': 'plot-' + name,
                'path': 'outputs/figures/plot_' + name.replace('-', '_') + '.json',
                'label': 'content.bike.chart.' + name + '.title'}

    mounted = [descriptor(name) for name in mounted_ids]
    evidence_only = [descriptor(name) for name in evidence_only_ids]
    expected_mounted = {item['id']: item for item in mounted}
    if len(charts) != len(mounted) or len({item['id'] for item in charts}) != len(charts):
        raise ValueError('Mounted chart count or identity differs')
    if {item['id']: item for item in charts} != expected_mounted:
        raise ValueError('Mounted chart selection differs')
    combined = [*charts, *evidence_only]
    for field in ('id', 'path', 'label'):
        if len({item[field] for item in combined}) != len(combined):
            raise ValueError('Duplicate scientific chart ' + field)
    expected = {item['path'] for item in combined}
    if actual != expected:
        raise ValueError(f'Chart file inventory differs: {actual ^ expected}')
    if translated != {Path(path).name for path in expected}:
        raise ValueError('Translated chart inventory differs')
    return combined


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, required=True)
    args = parser.parse_args()
    root = args.project
    charts = json.loads((root/'project.json').read_text(encoding='utf-8'))['report']['charts']
    actual = {path.relative_to(root).as_posix() for path in (root/'outputs/figures').glob('*.json')}
    translated = {path.name for path in (root/'outputs/figures/pt-BR').glob('*.json')}
    charts = figure_inventory(charts, actual, translated)
    specs = {item['id']:json.loads((root/item['path']).read_text()) for item in charts}
    pt = {item['id']:json.loads((root/Path(item['path']).parent/'pt-BR'/Path(item['path']).name).read_text()) for item in charts}
    messages=json.loads((root/'translations.json').read_text())
    d = pd.read_csv(root/'datasets/day.csv').sort_values('dteday')
    h = pd.read_csv(root/'datasets/hour.csv')
    p = pd.read_csv(root/'outputs/tables/holdout_predictions.csv').sort_values('date')
    hp = pd.read_csv(root/'outputs/hourly/tables/hourly_holdout_predictions.csv').sort_values(['date','hour'])
    m = pd.read_csv(root/'outputs/tables/model_comparison.csv').sort_values('cv_mean_rmse')
    hm = pd.read_csv(root/'outputs/hourly/tables/hourly_model_comparison.csv').sort_values('cv_mean_rmse')
    imp = pd.read_csv(root/'outputs/tables/random_forest_feature_importance.csv').sort_values('importance',ascending=False).head(12)
    dm=json.loads((root/'outputs/metrics.json').read_text())
    hrm=json.loads((root/'outputs/hourly/metrics.json').read_text())
    def close(a,b):
        np.testing.assert_allclose(a,b,rtol=1e-12,atol=1e-10)
    def data(ident): return specs['plot-'+ident]['data']
    class Checks(unittest.TestCase):
        def test_native_contract(self):
            self.assertEqual(len(specs),16)
            self.assertEqual(set(messages['en']),set(messages['pt-BR']))
            self.assertTrue(all(item['label'] in messages['en'] for item in charts))
            for ident,spec in specs.items():
                with self.subTest(chart=ident):
                    for figure in (spec,pt[ident]):
                        go.Figure(figure)
                        self.assertEqual(figure['layout']['paper_bgcolor'],'rgba(0,0,0,0)')
                        self.assertEqual(figure['layout']['plot_bgcolor'],'rgba(0,0,0,0)')
                    for a,b in zip(spec['data'],pt[ident]['data'],strict=True):
                        assert_scientific_fields(a,b)
        def test_semantic_palettes(self):
            choices={'weather':'x','weekday':'x','cv':'x','hourly-cv':'x','importance':'x','residuals':'y','hourly-errors':'y'}
            for ident,axis in choices.items():
                with self.subTest(chart=ident):
                    trace=data(ident)[0]
                    self.assertEqual(trace['marker']['color'],trace[axis])
                    scale=trace['marker']['colorscale']
                    self.assertEqual(scale[0][0],0);self.assertEqual(scale[-1][0],1)
            marker=data('residuals')[0]['marker']
            self.assertEqual(marker['cmin'],-marker['cmax'])
            for ident in ('weather','weekday','cv','hourly-cv'):
                self.assertEqual(data(ident)[0]['textposition'],'none')
        def test_demand(self):
            for t,col in zip(data('demand'),['cnt','registered','casual'],strict=True):
                self.assertEqual(t['x'],d.dteday.tolist());close(t['y'],d[col])
            layout=specs['plot-demand']['layout']
            self.assertEqual([t['visible'] for t in data('demand')],[True,False,False])
            self.assertEqual([b['args'][0]['visible'] for b in layout['updatemenus'][0]['buttons']],[[True,False,False],[False,True,False],[False,False,True]])
            self.assertTrue(layout['xaxis']['rangeslider']['visible'])
        def test_seasonality(self):
            for year,t in zip([2011,2012],data('seasonality'),strict=True):
                rows=d[d.dteday.str.startswith(str(year))]
                close(t['y'],[rows[rows.mnth==month].cnt.mean() for month in range(1,13)])
        def test_composition(self):
            for col,t in zip(['registered','casual'],data('composition'),strict=True):
                close(t['y'],[d[d.dteday.str.startswith(str(y))][col].sum() for y in [2011,2012]])
        def test_weather(self):
            t=data('weather')[0]
            for i,code in enumerate(t['x']):
                rows=d[d.weathersit==code];close(t['y'][i],rows.cnt.mean());self.assertEqual(t['customdata'][i][0],len(rows))
        def test_weekday(self):
            t=data('weekday')[0]
            for i,code in enumerate(t['x']):
                rows=d[d.weekday==code];close(t['y'][i],rows.cnt.mean());self.assertEqual(t['customdata'][i][0],len(rows))
        def test_correlation(self):
            t=data('corr')[0];close(t['z'],np.corrcoef(d[t['x']].to_numpy().T));self.assertEqual(t['x'],t['y'])
        def check_cv(self,ident,frame):
            t=data(ident)[0];self.assertEqual(t['y'],frame.model.tolist());close(t['x'],frame.cv_mean_rmse);close(t['error_x']['array'],frame.cv_std_rmse)
        def test_daily_cv(self): self.check_cv('cv',m)
        def test_hourly_cv(self): self.check_cv('hourly-cv',hm)
        def check_holdout(self,ident,frame,timestamps):
            for col,t in zip(['observed_rentals','estimated_rentals'],data(ident),strict=True):
                close(t['y'],frame[col]);self.assertEqual(t['x'],timestamps)
        def test_holdout(self): self.check_holdout('holdout',p,p.date.tolist())
        def test_residuals(self): close(data('residuals')[0]['y'],p.observed_rentals-p.estimated_rentals)
        def test_importance(self):
            t=data('importance')[0];self.assertEqual(t['y'],imp.feature.tolist());close(t['x'],imp.importance)
        def test_hourly_profile(self):
            for t,col in zip(data('hourly-profile'),['cnt','registered','casual'],strict=True):close(t['y'],[h[h.hr==n][col].mean() for n in range(24)])
        def test_heatmap(self): close(data('hourly-heatmap')[0]['z'],[[h[(h.weekday==day)&(h.hr==hour)].cnt.mean() for hour in range(24)] for day in range(7)])
        def test_workday(self):
            for t,flag in zip(data('hourly-workday'),[1,0],strict=True):close(t['y'],[h[(h.workingday==flag)&(h.hr==hour)].cnt.mean() for hour in range(24)])
        def test_hourly_holdout(self): self.check_holdout('hourly-holdout',hp,[f'{date}T{hour:02d}:00:00' for date,hour in zip(hp.date,hp.hour,strict=True)])
        def test_hourly_errors(self):
            expected=[]
            for hour in range(24):
                rows=hp[hp.hour==hour];expected.append((rows.observed_rentals-rows.estimated_rentals).abs().mean())
            close(data('hourly-errors')[0]['y'],expected)
        def calendar_partitions(self):
            dates = sorted(d.dteday.unique().tolist())
            self.assertEqual(dates, sorted(h.dteday.unique().tolist()))
            self.assertEqual(len(dates), len(d))
            parsed = pd.to_datetime(dates)
            self.assertTrue(((parsed[1:] - parsed[:-1]) == pd.Timedelta(days=1)).all())
            self.assertEqual(len(dates), 731)
            development = dates[:int(len(dates) * 0.8)]
            holdout = dates[len(development):]
            size = len(development) // 5
            windows = []
            for start in range(len(development) - 4 * size, len(development), size):
                windows.append((development[:start - 1], development[start:start + size]))
            self.assertEqual(len(windows), 4)
            return development, holdout, windows

        def test_common_temporal_protocol(self):
            development, holdout, windows = self.calendar_partitions()
            expected = {
                'version': 'common_date_cv_v1', 'holdout_fraction': 0.2,
                'n_splits': 4, 'cv_gap_days': 1, 'cv_std_ddof': 1,
                'cv_selection_metric': 'mean_fold_rmse',
                'bias_definition': 'mean(estimated - observed)',
                'holdout_independence': 'previously_inspected_retrospective',
                'missing_hour_policy': 'recorded_rows_only_no_zero_imputation',
                'unseen_reference_group': 'training_mean',
                'folds': [dict(train_start=train[0], train_end=train[-1],
                               validation_start=valid[0], validation_end=valid[-1],
                               train_dates=len(train), validation_dates=len(valid))
                          for train, valid in windows],
            }
            self.assertEqual(dm['methodology']['temporal_protocol'], expected)
            self.assertEqual(hrm['temporal_protocol'], expected)
            self.assertEqual(holdout[0], '2012-08-07')
            self.assertEqual(dm['methodology']['holdout_start_date'], holdout[0])
            self.assertEqual(hrm['holdout_start_date'], holdout[0])
            self.assertEqual((dm['methodology']['train_size'], dm['methodology']['holdout_size']),
                             (len(development), len(holdout)))
            self.assertEqual((hrm['train_rows'], hrm['holdout_rows']),
                             (int(h.dteday.isin(development).sum()), int(h.dteday.isin(holdout).sum())))

        def check_fold_statistics(self, record):
            values = np.asarray(record['fold_rmse'], dtype=float)
            self.assertEqual(values.shape, (4,))
            self.assertTrue(np.isfinite(values).all() and (values >= 0).all())
            close(record['cv_mean_rmse'], values.mean())
            close(record['cv_std_rmse'], values.std(ddof=1))

        def test_cv_export_consistency(self):
            for records, selected, frame, count in (
                (dm['validation']['candidate_cv'], dm['validation']['selected_model'], m, 7),
                (hrm['candidate_cv'], hrm['model'], hm, 3),
            ):
                self.assertEqual(len(records), count)
                self.assertEqual(len({record['model'] for record in records}), count)
                self.assertEqual(set(frame.columns), {'model', 'cv_mean_rmse', 'cv_std_rmse'})
                self.assertEqual([record['model'] for record in records], frame.model.tolist())
                self.assertEqual(selected, records[0]['model'])
                self.assertEqual([record['cv_mean_rmse'] for record in records],
                                 sorted(record['cv_mean_rmse'] for record in records))
                for record, row in zip(records, frame.itertuples(index=False), strict=True):
                    self.assertNotIn('cv_fold_rmses', record)
                    self.check_fold_statistics(record)
                    close([record['cv_mean_rmse'], record['cv_std_rmse']],
                          [row.cv_mean_rmse, row.cv_std_rmse])
            close(hrm['cv_mean_rmse'], hrm['candidate_cv'][0]['cv_mean_rmse'])

        def test_holdout_coverage(self):
            _, holdout, _ = self.calendar_partitions()
            daily = d[d.dteday.isin(holdout)].sort_values('dteday')
            hourly = h[h.dteday.isin(holdout)].sort_values(['dteday', 'hr'])
            self.assertFalse(h.duplicated(['dteday', 'hr']).any())
            self.assertTrue(h.hr.between(0, 23).all())
            self.assertEqual(p.date.tolist(), daily.dteday.tolist())
            self.assertEqual(list(zip(hp.date, hp.hour)), list(zip(hourly.dteday, hourly.hr)))
            close(p.observed_rentals, daily.cnt)
            close(hp.observed_rentals, hourly.cnt)
            counts = h.groupby('dteday').size()
            self.assertEqual(hrm['missing_recorded_clock_hours'], int((24 - counts).sum()))
            self.assertEqual(hrm['incomplete_days'], int((counts < 24).sum()))

        def reference_metrics(self, train, evaluation, kind, fields):
            y = evaluation.cnt.to_numpy(dtype=float)
            self.assertGreater(len(train), 0)
            self.assertGreater(len(y), 0)
            if kind == 'mean':
                estimate = np.full(len(y), train.cnt.mean())
            elif kind == 'median':
                estimate = np.full(len(y), train.cnt.median())
            else:
                self.assertEqual(kind, 'calendar_mean')
                # Independent grouped join: groups absent from train use its global mean.
                means = train.groupby(fields, as_index=False)['cnt'].mean().rename(columns={'cnt': 'reference'})
                estimate = evaluation[fields].merge(means, on=fields, how='left', sort=False,
                                                     validate='many_to_one').reference.fillna(train.cnt.mean()).to_numpy()
            error = estimate - y
            total = np.sum((y - y.mean()) ** 2)
            return {'rmse': math.sqrt(np.mean(error ** 2)), 'mae': np.mean(abs(error)),
                    'r2': 1 - np.sum(error ** 2) / total if total else None,
                    'bias': np.mean(error)}

        def test_training_only_references(self):
            development, holdout, windows = self.calendar_partitions()
            for frame, references, fields in (
                (d, dm['validation']['reference_baselines'], ['weekday']),
                (h, hrm['reference_baselines'], ['hr', 'workingday']),
            ):
                self.assertEqual([record['reference'] for record in references],
                                 ['mean', 'median', 'calendar_mean'])
                for record in references:
                    kind = record['reference']
                    self.assertEqual(record['group_fields'], fields if kind == 'calendar_mean' else [])
                    self.check_fold_statistics(record)
                    self.assertEqual(len(record['fold_metrics']), 4)
                    partitions = [*windows, (development, holdout)]
                    metrics = [*record['fold_metrics'], record['holdout']]
                    for (train_dates, valid_dates), saved in zip(partitions, metrics, strict=True):
                        actual = self.reference_metrics(frame[frame.dteday.isin(train_dates)],
                                                        frame[frame.dteday.isin(valid_dates)], kind, fields)
                        self.assertEqual(set(saved), set(actual))
                        for key, value in actual.items():
                            if value is None:
                                self.assertIsNone(saved[key])
                            else:
                                close(saved[key], value)
                    close(record['fold_rmse'], [item['rmse'] for item in record['fold_metrics']])

        def test_metrics(self):
            for frame, expected in (
                (p, dm['validation']['holdout']),
                (hp, {key: hrm['holdout_' + key] for key in ('rmse', 'mae', 'r2', 'bias')}),
            ):
                y = frame.observed_rentals.to_numpy()
                error = frame.estimated_rentals.to_numpy() - y
                actual = {'rmse': math.sqrt(np.mean(error ** 2)), 'mae': np.mean(abs(error)),
                          'r2': 1 - np.sum(error ** 2) / np.sum((y - y.mean()) ** 2),
                          'bias': np.mean(error)}
                # Exported estimates have two decimals; the JSON stores unrounded metrics.
                self.assertEqual(set(expected), set(actual))
                for key, value in actual.items():
                    self.assertAlmostEqual(value, expected[key], delta=0.0001 if key == 'r2' else 0.00500001)
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    if not result.wasSuccessful(): raise SystemExit(1)

if __name__=='__main__': main()
