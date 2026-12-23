<div align="center">

# Bike Sharing Demand Analysis

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Historical daily and hourly demand, rider behavior, chronological model validation, and interactive operational insights.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html"><strong>Explore the interactive project</strong></a></p>

---

<a id="overview"></a>

### Overview

This case study examines Capital Bikeshare (Washington, D.C., 2011–2012) to understand how demand varies across the day, calendar and casual/registered rider segments, and how these patterns could inform operational planning hypotheses. The analysis combines exploratory data analysis with retrospective demand estimation and chronological validation.

| Indicator | Value |
|---|---:|
| Total rentals | 3,292,679 |
| Daily observations | 731 |
| Hourly records | 17,379 |
| Period | 2011–2012 |
| Interactive charts | 16 |

---

<a id="methodology"></a>

<a id="technologies"></a>


### Methodology

1. **Data preparation:** reconcile daily and hourly UCI aggregations; check integrity and the identity `casual + registered = cnt`.
2. **Exploratory analysis:** seasonality, weather, calendar, hourly profiles and rider segments.
3. **Preprocessing:** fit `Pipeline` and `ColumnTransformer` within each fold; exclude target components from features.
4. **Chronological validation:** 584 development days and 147 holdout days; 13,891 hourly development rows and 3,488 holdout rows. Holdout starts on 2012-08-07; `TimeSeriesSplit(n_splits=4, gap=1)` on development data only.
5. **Model selection:** compare mean cross-validation RMSE; evaluate the selected model on the chronological holdout. The separate GridSearch demonstration does not evaluate tuned estimators on the holdout.
6. **Visualization:** saved results and interactive chart specifications, without recomputing report predictions.

#### Technologies

`Python`

> Analysis and scripts

`pandas` `NumPy`

> Validation and numerical processing

`scikit-learn`

> Pipelines, regression and time-aware validation

`Plotly`

> Interactive visualizations

`JupyterLab`

> Notebook execution and inspection

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for project-specific dependencies and instructions.

---

<a id="results"></a>

<a id="business-context"></a>

### Results and Operational Insights

#### Demand and operational decisions

| Evidence | Potential application |
|---|---|
| **64.4%** increase in mean daily rentals from 2011 to 2012 | Investigate capacity during higher-demand periods. |
| Mean peak of **461.5** rentals between 17:00 and 18:00 over recorded hours | Investigate rebalancing windows, subject to station-level validation. |
| Distinct casual and registered rider profiles | Examine time-of-day and workday needs associated with leisure and commuting. |

#### Model evaluation

| Indicator | Daily | Hourly |
|---|---:|---:|
| Selected model | Polynomial ridge (degree 2) | Random forest |
| Mean RMSE — CV | 1,427.13 | 102.65 |
| RMSE — holdout | 2,101.41 | 121.83 |
| MAE — holdout | 1,968.90 | 84.95 |
| R² — holdout | −0.257 | 0.695 |
| Sample SD — CV RMSE | 563.99 | 18.11 |
| Signed mean error — holdout | -1,826.16 | -74.73 |
| Strongest evaluated training-only reference — holdout RMSE | 2,529.18 | 144.89 |
| Relative RMSE reduction vs reference | 16.91% | 15.92% |

The strongest evaluated training-only references are the daily median and the hourly mean grouped by hour and working-day type. Reductions in holdout RMSE are retrospective, not new independent validation. Signed error is estimated minus observed; both models underestimate on average. Sample fold dispersion is descriptive, not a confidence interval.

Absolute errors use different units (rentals per day and hour). Negative daily R² indicates performance below the constant holdout mean; the model systematically underestimated late-2012 volume. Daily Random Forest feature importances are illustrative, not from the selected model. See [daily](./outputs/metrics.json) and [hourly](./outputs/hourly/metrics.json) metrics.

<details>
<summary><strong>Limitations and next steps</strong></summary>

- Retrospective conditional estimation using contemporaneously observed weather; neither validated operational forecasting nor causal inference.
- The chronological holdout has been inspected repeatedly; it is retrospective rather than an independent evaluation.
- 76 incomplete days and 165 missing recorded clock hours; missing hours were not imputed as zero demand.
- No station-level data, stockouts, rebalancing costs or wait times; operational decisions are hypotheses, not measured impacts.
- Prioritize independent data, features available at prediction time and prospective validation rather than repeatedly tuning on the same holdout.

</details>


#### Analytical definitions and colour presentation

The 16 chart identifiers and definitions are preserved: daily rider selector and date range, monthly/yearly daily means, annual rider totals, weather/weekday means and counts, Pearson correlations, CV means and standard deviations, chronological holdouts, observed-minus-estimated residuals, top 12 illustrative Random Forest impurity importances, hourly profiles, weekday/hour means, working-day profiles and hourly MAE. Missing hours are not imputed; exported predictions are not recomputed. The selected daily model is Polynomial ridge, not the illustrative Random Forest. The hourly heatmap uses localized numerical weekday codes in hover (0=Sunday); the contract does not translate two-dimensional per-cell text. Technical feature identifiers in the correlation and importance charts are preserved.

The report consumes 15 of the 16 native notebook figures directly; the correlation matrix remains in the scientific evidence and is not mounted on the website. Technical feature identifiers remain unchanged.

| Palette | Applications |
|---|---|
| EP Muted Pastel | 7 categorical charts |
| Nuuk | 6 charts: weather (codes 1–4), daily and hourly CV RMSE, importance, hourly heatmap and hourly MAE |
| Vik | 2 charts: correlation and signed residuals with symmetric zero-centred limits |
| VikO | 1 chart: weekday (0–6, periodic domain 0–7) |

CV text remains in hover rather than on bars; the selected daily model retains a pattern cue. Coordinates, error bars, translations and original outputs are preserved.

#### Showcase integration

`project.json` selects three original charts and two derived metrics; `translations.json` owns labels and captions. Daily change normalizes annual totals by 365 and 366 days; peak mean uses `hr=17`, column `cnt`, in the hourly CSV. No duplicate results, images or institutional content. Design System owns presentation infrastructure.

---

<a id="resources"></a>

<a id="contents"></a>

### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Daily and hourly analyses |
| [Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html) | Explore evidence and results |
| [Datasets](./datasets/) | UCI [daily](./datasets/day.csv) and [hourly](./datasets/hour.csv) data |
| [Outputs](./outputs/) | Saved figures, metrics and tables; [daily](./outputs/tables/model_comparison.csv) and [hourly](./outputs/hourly/tables/hourly_model_comparison.csv) comparisons |
| [Chart specifications](./outputs/figures/) | 16 native English JSON figures and Portuguese translations |
| [Tests](./tests/) | Specification validation |
| [Analysis](./requirements.txt) · [Validation](./requirements_validation.txt) · [Interactive](./requirements_interactive.txt) | Python dependency profiles |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<details>
<summary><strong>Project tree</strong></summary>

```text
bike_sharing/
├── bike_sharing_analysis.ipynb
├── content/
│   └── project_content.html
├── datasets/
│   ├── day.csv
│   └── hour.csv
├── outputs/
│   ├── figures/
│   │   ├── plot_composition.json
│   │   ├── plot_corr.json
│   │   ├── plot_cv.json
│   │   ├── plot_demand.json
│   │   ├── plot_holdout.json
│   │   ├── plot_hourly_cv.json
│   │   ├── plot_hourly_errors.json
│   │   ├── plot_hourly_heatmap.json
│   │   ├── plot_hourly_holdout.json
│   │   ├── plot_hourly_profile.json
│   │   ├── plot_hourly_workday.json
│   │   ├── plot_importance.json
│   │   ├── plot_residuals.json
│   │   ├── plot_seasonality.json
│   │   ├── plot_weather.json
│   │   ├── plot_weekday.json
│   │   └── pt-BR/
│   │       ├── plot_composition.json
│   │       ├── plot_corr.json
│   │       ├── plot_cv.json
│   │       ├── plot_demand.json
│   │       ├── plot_holdout.json
│   │       ├── plot_hourly_cv.json
│   │       ├── plot_hourly_errors.json
│   │       ├── plot_hourly_heatmap.json
│   │       ├── plot_hourly_holdout.json
│   │       ├── plot_hourly_profile.json
│   │       ├── plot_hourly_workday.json
│   │       ├── plot_importance.json
│   │       ├── plot_residuals.json
│   │       ├── plot_seasonality.json
│   │       ├── plot_weather.json
│   │       └── plot_weekday.json
│   ├── hourly/
│   │   ├── figures/
│   │   ├── metrics.json
│   │   └── tables/
│   │       ├── hourly_holdout_predictions.csv
│   │       ├── hourly_model_comparison.csv
│   │       └── mean_rentals_by_hour.csv
│   ├── metrics.json
│   └── tables/
│       ├── holdout_predictions.csv
│       ├── model_comparison.csv
│       └── random_forest_feature_importance.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── requirements_interactive.txt
├── requirements_validation.txt
├── tests/
│   └── test_chart_specs.py
└── translations.json
```

</details>

---

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

**Scientific visualization.** The notebook independently produces native English Plotly figures from its analytical inputs in an isolated project directory. The report consumes those figures and the corresponding Brazilian Portuguese translations. Historical PNGs are retained in the original evidence archive, not used as inputs. No Design System checkout is required to run the notebook.

Run the steps in order. If the repository is already fully cloned, open the project directory; if using Sparse Checkout, add `projects/bike_sharing` from the repository root with `git sparse-checkout add projects/bike_sharing`.

**1. Clone only this project**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set projects/bike_sharing
cd projects/bike_sharing
```

**2. Prepare an isolated reference environment**

The reference interpreter is CPython 3.14.4. The three requirements files pin the direct and transitive dependencies of their respective profiles. Install the reference pip separately before installing project dependencies.

The following commands use Linux/Bash and keep virtual environments outside the source repository.

```bash
PROJECT="$(pwd -P)"
mkdir -p "$HOME/Downloads"
WORK=$(mktemp -d "$HOME/Downloads/bike-environment-XXXXXXXX")
python3.14 --version
python3.14 -m venv "$WORK/analysis"
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: pip==26.2
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: -r requirements.txt
"$WORK/analysis/bin/python" -m pip check
```

**3. Install the optional interactive profile**

```bash
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: -r requirements_interactive.txt
"$WORK/analysis/bin/python" -m pip check
```

This profile includes the analytical requirements and adds JupyterLab and ipykernel. The validation profile is separate and is documented below.

**4. Inspect the notebook**

```bash
"$WORK/analysis/bin/python" -m jupyterlab bike_sharing_analysis.ipynb
```

Inspect the saved results without running the cells. Any future analytical rerun must use a separate project copy outside Git repositories; the notebook protects versioned outputs by blocking normal initialization inside a repository. Analysis requires no internet after dependencies are installed.

The notebook also produces a fitted-estimator tree illustration for internal use; 15 of the 16 native figures feed the report; the correlation matrix remains notebook evidence.

**Common temporal protocol.** The protocol uses an 80/20 unique-date split and four expanding CV folds with one intervening calendar day, sample fold-RMSE dispersion (`ddof=1`), training-only preprocessing, and mean, median and calendar-group reference baselines (weekday for daily; hour and working-day type for hourly; unseen groups fall back to the training mean). Reference baselines are reported separately from the predefined candidate comparison (the daily median candidate is retained). Selection never uses holdout results; record RMSE, MAE, R² and signed bias. Missing date-hour combinations remain missing. Hourly CV details follow the daily JSON `candidate_cv` / `fold_rmse` contract; the CSV is a summary. The repeatedly inspected holdout is retrospective, not independent validation or operational forecasting evidence.

To build the full site, follow the [builder contract](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md) with a full Portfolio checkout.

---

<a id="validation"></a>

[Validation records](../../VALIDATION.md#bike-sharing).

---

<a id="references"></a>

### References

| Resource | Link |
|---|---|
| Original dataset and attribution | Fanaee-T, H. (2013). [Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) [Dataset]. UCI Machine Learning Repository. [DOI: 10.24432/C5W894](https://doi.org/10.24432/C5W894). |
| Associated scientific paper | Fanaee-T, H.; Gama, J. (2014). *Event labeling combining ensemble detectors and background knowledge*. Progress in Artificial Intelligence, 2, 113–127. [DOI: 10.1007/s13748-013-0040-3](https://doi.org/10.1007/s13748-013-0040-3). |
| Machine Learning | [Knowledge Base — Area 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Data Analysis & Visualization | [Knowledge Base — Area 02](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/02_data_analysis_visualization) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Linear Regression | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) |
| Data leakage and pipelines | [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) |
| Time-aware cross-validation | [scikit-learn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) |

<details>
<summary><strong>Evidence provenance</strong></summary>

The three showcase chart references resolve to the report specifications. The 12 study SVGs with unresolved redistribution rights are excluded from distribution. Their hashes and provenance are documented in the [immutable Git record](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). This reference grants no rights. Original analytical data and outputs remain preserved.

</details>

---

<a id="license"></a>

### License

These licenses apply only where the author holds the necessary rights; code and editorial content may have different licenses.

Mixed files follow the applicable license for each part: original executable code under MIT and original editorial content under CC BY-NC 4.0, where the author holds the necessary rights. Third-party materials retain their respective terms. EP visual identity assets are subject to the [brand identity terms](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#brand-identity).

The distributed UCI CSV files are unmodified, as verified on 2026-12-01. Their CC BY 4.0 license is independent of the license applied to original project content.

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Source code</strong> | Original scripts, notebook code, tests and report implementation.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Editorial and analytical content</strong> | Original READMEs, explanations, case studies, report narratives and visual content.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_4_0_data.svg" alt="CC BY 4.0"></a></td>
<td valign="middle"><strong>UCI data</strong> | Hadi Fanaee-T (2013), UCI dataset; retain attribution and <a href="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset">original source</a> when redistributing day.csv and hour.csv.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

> [!WARNING]
> Third-party data, libraries and EP Brand components retain their respective license terms. Review provenance, redistribution rights and applicable notices before releasing additional projects or data.
