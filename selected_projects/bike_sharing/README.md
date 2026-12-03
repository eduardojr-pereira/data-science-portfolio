<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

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
4. **Chronological validation:** 584 development days and 147 holdout days; 13,891 hourly development rows and 3,488 holdout rows. Holdout starts on 2012-08-07; `TimeSeriesSplit(n_splits=4)` on development data only.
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
| Mean RMSE — CV | 1,431.31 | 102.65 |
| RMSE — holdout | 2,101.41 | 121.83 |
| MAE — holdout | 1,968.90 | 84.95 |
| R² — holdout | −0.257 | 0.695 |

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

Run the steps in order. If the repository is already fully cloned, open the project directory; if using Sparse Checkout, add `selected_projects/bike_sharing` from the repository root with `git sparse-checkout add selected_projects/bike_sharing`.

**1. Clone only this project**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set selected_projects/bike_sharing
cd selected_projects/bike_sharing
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

The reference environment was resolved and checked on Linux. Its requirements were verified against the audited installed packages using offline dry-runs. Clean installation on other platforms and full notebook execution have not been established.

The previously documented controlled execution reported Python 3.13.5, pandas 2.2.3, scikit-learn 1.8.0, Matplotlib 3.10.8 and Plotly 6.5.2. The saved notebook contains separate environment evidence: Python 3.14.4, pandas 3.1.1 and scikit-learn 1.9.1. The corresponding Matplotlib and Plotly versions have not been established. These records do not identify the exact environment that generated each exported artifact. Current requirements pin the audited candidate environment, not the historical output-generation environment. A full rerun of the current version remains unverified. To build the full site, follow the [builder contract](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/builder.md) with a full Portfolio checkout.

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
| Analytical output integrity | All 22 declared outputs (14 PNG, 6 CSV and 2 JSON files) were verified individually by SHA-256 and match the audited Git revision `8f4cb75`. |
| Evidence lineage | The notebook documents the analytical workflow and exports; `prepare_charts.py` reads the datasets and selected CSV/JSON outputs to prepare the 16 chart specifications. `project.json` declares the report resources and showcase references. |
| Provenance limitation | File integrity does not establish the historical execution date, the exact generating notebook revision or full reproducibility of the current version. |
| Notebook | 57 cells, including 25 code cells; 18 have saved execution counters and 7 do not. No error outputs are stored. Full execution of the current version remains unverified. |
| Report | Integrated build and browser tests passed locally; not equivalent to a notebook rerun |

### Chart preparation and validation

From the project directory with the environment active, prepare an external copy of the specifications. The script reads existing data, exported predictions, metrics and model tables; it does not train models or publish data. `project.json` (schema v2) declares authorized resources and `translations.json` also contains editorial copy; never overwrite it with generated chart translations without reconciling keys.

**Prepare and validate in a separate environment**

The validation profile includes the libraries required by the chart generator, Plotly, JSON Schema validation and the tested EP Python dependencies. It does not require the complete analytical environment.

Run the following commands from the project directory. The EP revision is the immutable C04–C05 reference; it is not the final publication revision. The integrated acceptance remains a separate verification.

```bash
PROJECT="$(pwd -P)"
mkdir -p "$HOME/Downloads"
WORK=$(mktemp -d "$HOME/Downloads/bike-validation-XXXXXXXX")
python3.14 -m venv "$WORK/validation"
PY="$WORK/validation/bin/python"
"$PY" -m pip install --only-binary=:all: pip==26.2
"$PY" -m pip install --only-binary=:all: -r requirements_validation.txt
"$PY" -m pip check

git clone --no-checkout https://github.com/eduardojr-pereira/ep-brand-assets.git "$WORK/ep-brand-assets"
git -C "$WORK/ep-brand-assets" checkout --detach ced42f08e23cd04ae9e0c03827cf43f571bb10ca

"$PY" -I -B prepare_charts.py --project "$PROJECT" --output "$WORK/charts-candidate"
"$PY" -I -B tests/test_chart_specs.py --project "$PROJECT" --prepared "$WORK/charts-candidate" --brand "$WORK/ep-brand-assets"
```

The suite compares the 16 figures against saved evidence, checks holdout metrics within 0.001 and validates the specifications through the canonical adapter and Plotly. Candidates remain outside the source repository. Preserve the editorial translation keys.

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
