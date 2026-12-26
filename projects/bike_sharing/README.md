<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Bike Sharing Demand Analysis

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Retrospective analysis of bicycle rental demand, rider behavior and regression models with temporal validation using historical daily and hourly Capital Bikeshare records.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="data-sources"></a>

### Data Sources

The study uses the [Bike Sharing dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), compiled by Hadi Fanaee-T (2013) and published by the UCI Machine Learning Repository ([DOI: 10.24432/C5W894](https://doi.org/10.24432/C5W894)). It covers bicycle rentals in Washington, D.C., during 2011 and 2012, with 3,292,679 rentals across 731 daily observations and 17,379 hourly records.

The two complementary files, [`day.csv`](./datasets/day.csv) and [`hour.csv`](./datasets/hour.csv), contain calendar and weather variables, including season, working-day status, temperature, humidity and wind speed. Rental counts distinguish casual and registered users; their sum equals the total count (`cnt`). The hourly records support analysis of intraday demand, while daily aggregates support comparisons across dates and seasons.

Both distributed CSV files were verified byte-identical to the UCI distribution on December 1, 2026. The dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); retain attribution and the original source when redistributing. See the [institutional license](../../LICENSE.md#english) for additional terms.

> [!CAUTION]
> The records contain 76 incomplete days and 165 missing clock hours; missing hours are not imputed as zero demand. Station-level availability, stockouts, rebalancing costs and wait times are not recorded. Operational applications are therefore hypotheses, not measured impacts.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

The analysis reconciles daily and hourly UCI aggregates and checks record integrity, including the identity `casual + registered = cnt`. Exploratory analysis characterizes seasonality, weather, calendar effects, hourly profiles and differences between casual and registered riders.

Modeling uses `Pipeline` and `ColumnTransformer` fitted within each fold, excluding target components from predictors. Development comprises 584 days and 13,891 hourly records; the chronological test set (holdout) begins on 2012-08-07 and comprises 147 days and 3,488 hourly records. Cross-validation (CV) compares mean RMSE using `TimeSeriesSplit(n_splits=4, gap=1)` on development data only. The separate GridSearch demonstration does not evaluate tuned estimators on the holdout. The report uses saved results without recomputing predictions.

<details>
<summary><strong>Temporal evaluation protocol</strong></summary>

The protocol uses an 80/20 unique-date split and four expanding CV folds with one intervening calendar day, sample fold-RMSE dispersion (`ddof=1`), training-only preprocessing, and mean, median and calendar-group reference baselines (weekday for daily; hour and working-day type for hourly; unseen groups fall back to the training mean). Reference baselines are reported separately from the predefined candidate comparison (the daily median candidate is retained). Selection never uses holdout results. Evaluation records RMSE, MAE, R² and signed bias. Hourly CV details follow the daily JSON `candidate_cv` / `fold_rmse` contract; the CSV is a summary.

</details>

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

---

<a id="results"></a>

<a id="business-context"></a>

### Results and Interpretation

#### Demand and operational decisions

| Evidence | Potential application |
|---|---|
| **64.4%** increase in mean daily rentals from 2011 to 2012 | Investigate capacity during higher-demand periods. |
| Mean peak of **461.5** rentals between 17:00 and 18:00 over recorded hours | Investigate rebalancing windows, subject to station-level validation. |
| Distinct casual and registered rider profiles | Examine time-of-day and workday needs associated with leisure and commuting. |

#### Model evaluation

**Selected model** — daily: Polynomial ridge (degree 2). Hourly: Random forest.

The reference was the strongest one evaluated on training data alone.

SD = standard deviation.

| Indicator | Daily | Hourly |
| --- | ---: | ---: |
| Mean RMSE — CV | 1,427.13 | 102.65 |
| RMSE — holdout | 2,101.41 | 121.83 |
| MAE — holdout | 1,968.90 | 84.95 |
| R² — holdout | −0.257 | 0.695 |
| Sample SD — CV RMSE | 563.99 | 18.11 |
| Signed mean error — holdout | -1,826.16 | -74.73 |
| Reference RMSE — holdout | 2,529.18 | 144.89 |
| Relative RMSE reduction vs reference | 16.91% | 15.92% |

The strongest evaluated training-only references are the daily median and the hourly mean grouped by hour and working-day type. Reductions in holdout RMSE are retrospective, not new independent validation. Signed error is estimated minus observed; both models underestimate on average. Sample fold dispersion is descriptive, not a confidence interval.

Absolute errors use different units (rentals per day and hour). Negative daily R² indicates performance below the constant holdout mean; the model systematically underestimated late-2012 volume. Daily Random Forest feature importances are illustrative, not from the selected model. See [daily](./outputs/metrics.json) and [hourly](./outputs/hourly/metrics.json) metrics.

---

<a id="resources"></a>

<a id="contents"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Daily and hourly analyses |
| [Outputs](./outputs/) | Saved figures, metrics and tables; [daily](./outputs/tables/model_comparison.csv) and [hourly](./outputs/hourly/tables/hourly_model_comparison.csv) comparisons |
| [Chart specifications](./outputs/figures/) | 16 native English JSON figures and Portuguese translations |
| [Tests](./tests/) | Specification validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<details>
<summary><strong>Project Structure</strong></summary>

```text
bike_sharing/
├── bike_sharing_analysis.ipynb
├── content/
├── datasets/
├── outputs/
│   ├── figures/
│   ├── hourly/
│   ├── metrics.json
│   └── tables/
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Visualization and integration specifications</strong></summary>

The 16 chart identifiers and definitions are preserved: daily rider selector and date range, monthly/yearly daily means, annual rider totals, weather/weekday means and counts, Pearson correlations, CV means and standard deviations, chronological holdouts, observed-minus-estimated residuals, top 12 illustrative Random Forest impurity importances, hourly profiles, weekday/hour means, working-day profiles and hourly MAE. The hourly heatmap uses localized numerical weekday codes in hover (0=Sunday); the contract does not translate two-dimensional per-cell text. Technical feature identifiers in the correlation and importance charts are preserved.

The report consumes 15 of the 16 native notebook figures directly; the correlation matrix remains in the scientific evidence and is not mounted on the website.

| Palette | Applications |
|---|---|
| EP Muted Pastel | 7 categorical charts |
| Nuuk | 6 charts: weather (codes 1–4), daily and hourly CV RMSE, importance, hourly heatmap and hourly MAE |
| Vik | 2 charts: correlation and signed residuals with symmetric zero-centred limits |
| VikO | 1 chart: weekday (0–6, periodic domain 0–7) |

CV text remains in hover rather than on bars; the selected daily model retains a pattern cue. Coordinates, error bars, translations and original outputs are preserved.

**Showcase integration**

`project.json` selects three original charts and two derived metrics; `translations.json` owns labels and captions. Daily change normalizes annual totals by 365 and 366 days; peak mean uses `hr=17`, column `cnt`, in the hourly CSV. No duplicate results, images or institutional content. Design System owns presentation infrastructure.

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Fanaee-T, H.; Gama, J. (2014). *Event labeling combining ensemble detectors and background knowledge*. Progress in Artificial Intelligence, 2, 113–127. | [DOI: 10.1007/s13748-013-0040-3](https://doi.org/10.1007/s13748-013-0040-3). |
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

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project's directory. From the root of a checkout containing the project:

```bash
cd projects/bike_sharing
```

#### 1. Install dependencies and verify the environment

Use an isolated environment outside the repository. The consolidated dependency set targets CPython 3.14.4 and pip 26.2.

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab bike_sharing_analysis.ipynb
```

Select the kernel for the active environment and check `sys.executable`. Inspect saved results without executing cells in the repository. For analytical reproduction, copy the project outside Git repositories; notebook initialization protects versioned outputs. No internet or Design System checkout is required for analysis after dependencies are installed.

For the complete website, use a full checkout and follow the [builder contract](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md).

---

<a id="validation"></a>

### Testing and Validation

See this project's [validation results, recorded environments and limitations](../../VALIDATION.md#bike-sharing). Technical details and reproduction procedures remain below.

<details>
<summary><strong>Recorded Environment</strong></summary>

Python 3.14.4 · NumPy 2.5.4 · pandas 3.1.1 · scikit-learn 1.9.1 · Matplotlib 3.11.2 · cycler 0.12.1 · nbformat 5.11.1 · nbclient 0.11.0 · jupyter-client 8.10.0 · ipykernel 7.4.0 · joblib 1.6.0.

These versions document the recorded environment; they are not exact installation requirements or a complete dependency list.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

The recorded isolated analytical run executed 25 code cells and verified 22 exports. The 23 saved-evidence tests cover the 16 native figures in both languages, chronological splits, training-only baselines and metrics. On December 23, 2026, all 99 pinned dependencies passed clean installation and `pip check` on Linux (CPython 3.14.4, pip 26.2), and all 23 saved-evidence tests passed. The distributed notebook preserves earlier execution metadata; it is not a complete transcript of the later figure regeneration.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

After installing dependencies as described above, from the project directory:

```bash
python -m pip check
python -B tests/test_chart_specs.py --project .
```

These checks read saved evidence without fitting models. For notebook reproduction, use an isolated project copy and the appropriate kernel, then choose **Restart Kernel → Run All Cells**. Inspect assertions, figures and exports. Matplotlib was present in the historical environment but is not directly imported by the current notebook. Full notebook reproduction in the consolidated environment has not been verified.

</details>

> [!CAUTION]
> The chronological holdout has been inspected repeatedly. Estimates use contemporaneously observed weather and do not establish independent prospective forecasting or causal effects. Prioritize independent data, features available at prediction time and prospective validation. Dependency validation does not establish cross-platform compatibility or absence of vulnerabilities.

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../../LICENSE.md#mit), and the original editorial content under [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0), within the scope of the author’s rights.

Third-party materials remain subject to their respective licensing terms. See the [License](../../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../../SECURITY.md#english).
