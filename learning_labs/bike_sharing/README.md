<a id="readme-top"></a>

<p align="right"><a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Bike Sharing Demand Analysis

*Historical daily and hourly demand, rider behavior, chronological model validation, and interactive operational insights.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html"><strong>Explore the interactive project</strong></a></p>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Operational Insights](#results) · [Project Resources](#resources) · [Setup and Installation](#installation)<br>
[Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

## Overview

This case study examines Capital Bikeshare (Washington, D.C., 2011–2012) to understand how demand varies across the day, calendar and casual/registered rider segments, and how these patterns could inform operational planning hypotheses. The analysis combines exploratory data analysis with retrospective demand estimation and chronological validation.

| Indicator | Value |
|---|---:|
| Total rentals | 3,292,679 |
| Daily observations | 731 |
| Hourly records | 17,379 |
| Period | 2011–2012 |
| Interactive charts | 16 |

The report linked in the header still corresponds to the previous public version; canonical integration has been validated locally and awaits publication.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

<a id="technologies"></a>

## Methodology

1. **Data preparation:** reconcile daily and hourly UCI aggregations; check integrity and the identity `casual + registered = cnt`.
2. **Exploratory analysis:** seasonality, weather, calendar, hourly profiles and rider segments.
3. **Preprocessing:** fit `Pipeline` and `ColumnTransformer` within each fold; exclude target components from features.
4. **Chronological validation:** 584 development days and 147 holdout days; 13,891 hourly development rows and 3,488 holdout rows. Holdout starts on 2012-08-07; `TimeSeriesSplit(n_splits=4, gap=1)` on development data only.
5. **Model selection:** compare mean cross-validation RMSE; evaluate the selected model on the chronological holdout. The separate GridSearch demonstration does not evaluate tuned estimators on the holdout.
6. **Visualization:** saved results and interactive chart specifications, without recomputing report predictions.

### Technologies

| Technology | Purpose |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Analysis and scripts |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Validation and numerical processing |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Pipelines, regression and time-aware validation |
| ![Matplotlib](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/matplotlib.svg) | PNG figures |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Interactive visualizations |
| ![JupyterLab](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/jupyterlab.svg) | Notebook execution and inspection |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

<a id="business-context"></a>

## Results and Operational Insights

### Demand and operational decisions

| Evidence | Potential application |
|---|---|
| **64.4%** increase in mean daily rentals from 2011 to 2012 | Investigate capacity during higher-demand periods. |
| Mean peak of **461.5** rentals between 17:00 and 18:00 over recorded hours | Investigate rebalancing windows, subject to station-level validation. |
| Distinct casual and registered rider profiles | Examine time-of-day and workday needs associated with leisure and commuting. |

### Model evaluation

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
- The chronological holdout was inspected in an earlier revision; it is not entirely independent across versions. Earlier results with different splits and preprocessing are not directly comparable.
- 76 incomplete days and 165 missing recorded clock hours; missing hours were not imputed as zero demand.
- No station-level data, stockouts, rebalancing costs or wait times; operational decisions are hypotheses, not measured impacts.
- Prioritize independent data, features available at prediction time and prospective validation rather than repeatedly tuning on the same holdout.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

<a id="contents"></a>

## Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Daily and hourly analyses |
| [Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html) | Explore evidence and results |
| [Datasets](./datasets/) | UCI [daily](./datasets/day.csv) and [hourly](./datasets/hour.csv) data |
| [Outputs](./outputs/) | Saved figures, metrics and tables; [daily](./outputs/tables/model_comparison.csv) and [hourly](./outputs/hourly/tables/hourly_model_comparison.csv) comparisons |
| [Chart specifications](./content/charts/) | 16 JSON specifications |
| [Chart preparation](./prepare_charts.py) | Generate specifications from saved results |
| [Tests](./tests/) | Specification validation |
| [Analysis](./requirements.txt) · [Validation](./requirements_validation.txt) · [Interactive](./requirements_interactive.txt) | Python dependency profiles |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<details>
<summary><strong>Directory structure</strong></summary>

```text
bike_sharing/
├── content/
│   ├── charts/
│   │   ├── plot-composition.json
│   │   ├── plot-corr.json
│   │   ├── plot-cv.json
│   │   ├── plot-demand.json
│   │   ├── plot-holdout.json
│   │   ├── plot-hourly-cv.json
│   │   ├── plot-hourly-errors.json
│   │   ├── plot-hourly-heatmap.json
│   │   ├── plot-hourly-holdout.json
│   │   ├── plot-hourly-profile.json
│   │   ├── plot-hourly-workday.json
│   │   ├── plot-importance.json
│   │   ├── plot-residuals.json
│   │   ├── plot-seasonality.json
│   │   ├── plot-weather.json
│   │   └── plot-weekday.json
│   └── project_content.html
├── datasets/
│   ├── day.csv
│   └── hour.csv
├── outputs/
│   ├── figures/
│   │   ├── correlation_matrix.png
│   │   ├── cross_validation_comparison.png
│   │   ├── demand_patterns.png
│   │   ├── distributions.png
│   │   ├── holdout_predictions.png
│   │   ├── random_forest_importances.png
│   │   ├── random_forest_tree_excerpt.png
│   │   ├── rentals_by_weather.png
│   │   ├── rider_type_mix.png
│   │   └── weekday_and_season.png
│   ├── hourly/
│   │   ├── figures/
│   │   │   ├── hourly_holdout.png
│   │   │   ├── hourly_rider_segments.png
│   │   │   ├── weekday_hour_heatmap.png
│   │   │   └── workingday_hourly_profiles.png
│   │   ├── tables/
│   │   │   ├── hourly_holdout_predictions.csv
│   │   │   ├── hourly_model_comparison.csv
│   │   │   └── mean_rentals_by_hour.csv
│   │   └── metrics.json
│   ├── tables/
│   │   ├── holdout_predictions.csv
│   │   ├── model_comparison.csv
│   │   └── random_forest_feature_importance.csv
│   └── metrics.json
├── tests/
│   └── test_chart_specs.py
├── README.md
├── README.pt-BR.md
├── bike_sharing_analysis.ipynb
├── prepare_charts.py
├── project.json
├── requirements.txt
├── requirements_interactive.txt
├── requirements_validation.txt
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

<a id="usage"></a>

## Setup and Installation

Run the steps in order. If the repository is already fully cloned, open the project directory; if using Sparse Checkout, add `learning_labs/bike_sharing` from the repository root with `git sparse-checkout add learning_labs/bike_sharing`.

**1. Clone only this project**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set learning_labs/bike_sharing
cd learning_labs/bike_sharing
```

**2. Prepare an isolated reference environment**

The audited reference interpreter is CPython 3.14.4. The three requirements files pin the direct and transitive dependencies of their respective profiles. Install the reference pip separately before installing project dependencies.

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

**Static figure colour dependency (future authorized runs).** The notebook uses the canonical EP `config/colormaps.json` from commit `6b90b2e665c25e4400a0b65025f01ec51d9a86f5` (SHA-256 `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`, Scientific Colour Maps 9.0.0). Supply its absolute local path through `EP_COLORMAPS_PATH` before starting Jupyter; use a checkout at that exact revision, and verify its HEAD. The notebook rejects missing or mismatched catalog content and never fetches it. The static Light profile uses the EP categorical cycle, consistent series roles and line styles, Nuuk for sequential scales, Vik for divergence and VikO for cyclic encodings. The interactive Plotly consumer remains independent. The current PNG exports and saved outputs were generated with this code in the isolated run recorded below. Future reruns must remain outside Git.

**Common temporal protocol.** The executed revision uses the same 80/20 unique-date split and four expanding CV folds with one intervening calendar day, sample fold-RMSE dispersion (`ddof=1`), training-only preprocessing, and mean, median and calendar-group reference baselines (weekday for daily; hour and working-day type for hourly; unseen groups fall back to the training mean). Reference baselines are reported separately from the predefined candidate comparison (the daily median candidate is retained). Selection never uses holdout results; record RMSE, MAE, R² and signed bias. Missing date-hour combinations remain missing. Hourly CV details follow the daily JSON `candidate_cv` / `fold_rmse` contract; the CSV is a summary. The repeatedly inspected holdout is retrospective, not independent validation or operational forecasting evidence.

The reference environment was resolved and checked on Linux. Its requirements were verified against the audited installed packages using offline dry-runs. All 25 code cells executed successfully on the audited Linux environment on 2026-12-05; clean installation in a fresh environment remains unverified. On 2026-12-06 the three dependency profiles were aligned with the audited installed environment; `pip check` and three offline dry-runs passed. These checks do not establish clean installation or absence of vulnerabilities.

The earlier historical output-generation environment was not fully established. The current execution is separately documented below. To build the full site, follow the [builder contract](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/builder.md) with a full Portfolio checkout.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

## Testing and Validation

| Check | Recorded evidence |
|---|---|
| Data integrity | No nulls or duplicate date-hour pairs; totals reconciled and target identity checked |
| Original `day.csv` | SHA-256 `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be` |
| Original `hour.csv` | SHA-256 `e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f` |
| UCI archive retrieved on 2026-12-01 (UTC) | SHA-256 `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401` |
| Source verification | Both versioned CSV files are byte-identical to the retrieved UCI distribution. |
| Analytical output integrity | All 22 current exports (14 PNG, 6 CSV, 2 JSON) were verified against the isolated execution manifest by SHA-256. Earlier results remain in the historical Git revision `8f4cb75`. |
| Evidence lineage | The notebook documents the analytical workflow and exports; `prepare_charts.py` reads the datasets and selected CSV/JSON outputs to prepare the 16 chart specifications. `project.json` declares the report resources and showcase references. |
| Provenance limitation | The current execution establishes local reproducibility of this protocol; it does not establish the exact generating environment for prior historical exports or independent holdout performance. |
| Notebook | 57 cells, including 25 code cells, all executed without errors. Saved outputs retained from the authenticated run; only markdown reconciled afterward. |
| Report | Integrated build and browser tests passed locally; not equivalent to a notebook rerun |

### Recorded analytical execution

Completed in an isolated copy on 2026-12-05 (UTC), 25 code cells, 22 exports; exact historical holdout RMSE, MAE and R² reproduced for both selected models. The notebook was subsequently reconciled in markdown without changing code or saved outputs.

Python 3.14.4; numpy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, matplotlib 3.11.2, cycler 0.12.1, nbformat 5.11.1, nbclient 0.11.0, jupyter-client 8.10.0, ipykernel 7.4.0, joblib 1.6.0.

- EP SHA: `6b90b2e665c25e4400a0b65025f01ec51d9a86f5`
- EP catalog SHA-256: `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`
- Source notebook SHA-256: `02907dcc0a26a48ad34ede3d078c92f5e43d5803d5672bab7c29891cc766cfaa`
- Executed notebook before markdown reconciliation SHA-256: `73d0ed6ae7223027a48dd38e0641f788cdfc555e166436259ce77b7d5c950b38`
- Original execution manifest SHA-256: `5e22499609bcb60bcc8f46833b647dfbdf8a996cbe4adcc168d4cc04698d5805`

### Chart preparation and validation

From the project directory with the environment active, prepare an external copy of the specifications. The script reads existing data, exported predictions, metrics and model tables; it does not train models or publish data. `project.json` (schema v3) declares authorized resources; `translations.json` is the canonical source of all bilingual copy, including charts. The generator resolves existing keys, rejects missing or invalid messages and exports a complete dictionary only to the candidate directory.

**Prepare and validate in a separate environment**

The validation profile includes the libraries required by the chart generator, Plotly, JSON Schema validation and the tested EP Python dependencies. It does not require the complete analytical environment.

Run the commands from the project directory. Set `EP_VALIDATION_COMMIT` to the full approved EP commit compatible with the current Portfolio revision, as recorded at integration. The historical analytical execution SHA above authenticates the palette catalogue and is not a substitute for the integration pin. Integrated acceptance remains a separate verification. The installation commands below are a reproduction procedure; clean installation has not yet been demonstrated in this cycle.

```bash
set -euo pipefail
: "${EP_VALIDATION_COMMIT:?Set the approved full EP commit SHA}"
[[ "$EP_VALIDATION_COMMIT" =~ ^[0-9a-f]{40}$ ]]
PROJECT="$(pwd -P)"
mkdir -p "$HOME/Downloads"
WORK=$(mktemp -d "$HOME/Downloads/bike-validation-XXXXXXXX")
python3.14 -m venv "$WORK/validation"
PY="$WORK/validation/bin/python"
"$PY" -m pip install --only-binary=:all: pip==26.2
"$PY" -m pip install --only-binary=:all: -r requirements_validation.txt
"$PY" -m pip check

git clone --no-checkout https://github.com/eduardojr-pereira/ep-brand-assets.git "$WORK/ep-brand-assets"
git -C "$WORK/ep-brand-assets" checkout --detach "$EP_VALIDATION_COMMIT"
test "$(git -C "$WORK/ep-brand-assets" rev-parse HEAD)" = "$EP_VALIDATION_COMMIT"

"$PY" -I -B prepare_charts.py --project "$PROJECT" --output "$WORK/charts-candidate"
"$PY" -I -B tests/test_chart_specs.py --project "$PROJECT" --prepared "$WORK/charts-candidate" --brand "$WORK/ep-brand-assets"
```

The 25 tests compare the 16 regenerated interactive specifications with the versioned specifications, validate the canonical adapter and Plotly, and check the common temporal protocol, folds, means, sample standard deviation, selection, holdout coverage, training-only references and metrics including bias (tolerance 0.001 for metrics recomputed from rounded CSVs). Candidates remain outside the source repository. The suite also checks complete dictionary equality; no authored translations are regenerated.

<details>
<summary><strong>Analytical definitions and colour presentation</strong></summary>

The 16 chart identifiers and definitions are preserved: daily rider selector and date range, monthly/yearly daily means, annual rider totals, weather/weekday means and counts, Pearson correlations, CV means and standard deviations, chronological holdouts, observed-minus-estimated residuals, top 12 illustrative Random Forest impurity importances, hourly profiles, weekday/hour means, working-day profiles and hourly MAE. Missing hours are not imputed; exported predictions are not recomputed. The selected daily model is Polynomial ridge, not the illustrative Random Forest. The hourly heatmap uses localized numerical weekday codes in hover (0=Sunday); the contract does not translate two-dimensional per-cell text. Technical feature identifiers in the correlation and importance charts are preserved.

The static figures and interactive charts are complementary evidence, not one-to-one reproductions. The notebook uses an eight-variable correlation matrix, cross-validation fold boxplots, up to 15 feature importances, combined monthly means, overall rider proportions and up to 168 initial hourly holdout records. The report uses seven correlation variables, CV means and standard deviations, 12 importances, monthly means by year, annual rider totals and all 3,488 hourly holdout records. Technical variable identifiers in the correlation and importance charts remain unchanged.

| Palette | Applications |
|---|---|
| EP Muted Pastel | 7 categorical charts |
| Nuuk | 6 charts: weather (codes 1–4), daily and hourly CV RMSE, importance, hourly heatmap and hourly MAE |
| Vik | 2 charts: correlation and signed residuals with symmetric zero-centred limits |
| VikO | 1 chart: weekday (0–6, periodic domain 0–7) |

CV text remains in hover rather than on bars; the selected daily model retains a pattern cue. Coordinates, error bars, translations and original outputs are preserved. See the [Colour System](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/colormaps.md).

</details>

<details>
<summary><strong>Showcase integration</strong></summary>

`project.json` selects three original charts and two derived metrics; `translations.json` owns labels and captions. Daily change normalizes annual totals by 365 and 366 days; peak mean uses `hr=17`, column `cnt`, in the hourly CSV. No duplicate results, images or institutional content. EP Brand Assets owns presentation infrastructure.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

## References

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

The three Selected Projects charts reference the original report specifications. The 12 superseded study SVGs are not distributed by the current implementation; their rights review remains pending. Their hashes and historical provenance remain in the [immutable Git record](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). This reference grants no rights. Original analytical data and outputs remain preserved.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

## License

These licenses apply only where the author holds the necessary rights; code and editorial content may have different licenses.

Mixed files follow the applicable license for each part: original executable code under MIT and original editorial content under CC BY-NC 4.0, where the author holds the necessary rights. Third-party materials retain their respective terms. EP visual identity assets are subject to the [brand identity terms](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#brand-identity).

The distributed UCI CSV files are unmodified, as verified on 2026-12-01. Their CC BY 4.0 license is independent of the license applied to original project content.

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Source code</strong> | Original scripts, notebook code, tests and report implementation.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Editorial and analytical content</strong> | Original READMEs, explanations, case studies, report narratives and visual content.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_4_0_data.svg" alt="CC BY 4.0"></a></td>
<td valign="middle"><strong>UCI data</strong> | Hadi Fanaee-T (2013), UCI dataset; retain attribution and <a href="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset">original source</a> when redistributing day.csv and hour.csv.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

> [!WARNING]
> Third-party data, libraries and EP Brand components retain their respective license terms. Review provenance, redistribution rights and applicable notices before releasing additional projects or data.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
