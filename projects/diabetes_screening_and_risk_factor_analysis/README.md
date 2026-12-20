<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Diabetes Screening and Risk Factor Analysis

*Survey-weighted Epidemiology and Cross-sectional Classification*

</div>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Interpretation](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Learning Lab using NHANES 2021–2023: epidemiology, classification of reported diagnosis and screening for glycemic flags without reported diagnosis. Cross-sectional study, not incident-risk prediction or a clinical tool.

| Indicator | Value |
|---|---:|
| NHANES | 11,933 |
| Adults | 7,809 |
| Fasting domain | 2,938 |
| Configurations | 20 |
| Charts / tables | 11 / 13 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. Verify seven XPORTs and seven codebooks, recover binary-confirmed zero values, and merge on SEQN without deleting rows.
2. Estimate prevalence using specific weights, strata and PSU; retain the positive-weight base for domain analysis.
3. Fit exploratory complete-case logistic regressions with Taylor covariance.
4. Compare B1 (age, sex, education, income ratio, smoking) and B2 (plus BMI, waist and blood pressure), with no biomarkers or identifiers as predictors. Race/ethnicity is descriptive and for subgroup evaluation only.
5. Nested 4/3 PSU-grouped folds; Dummy, logistic regression, Random Forest and HistGradientBoosting; hyperparameter selection, calibration and threshold setting within inner folds. Illustrative 80% sensitivity target.
6. Evaluate weighted OOF metrics, held-out logistic permutation importance, subgroups and sensitivity to excluding borderline responses.

<a id="technologies"></a>

#### Technologies

`Python`

> Execution

`pandas`

> Tables

`NumPy`

> Numerical processing

`scikit-learn`

> Modeling

`Plotly`

> Shared visualization

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for project-specific dependencies and instructions.

SciPy and statsmodels support survey inference.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Interpretation

NCHS benchmark matched at displayed precision: 11.3% diagnosed, 4.5% undiagnosed and 15.8% total (n=2,938). B2 improved AP and AUC in all six non-Dummy comparisons.

| Cohort / model | AP B1 | AP B2 | AUC B1 | AUC B2 |
|---|---:|---:|---:|---:|
| MEC / Random Forest | 0.2426 | 0.3257 | 0.7399 | 0.7939 |
| Fasting / Logistic | 0.0883 | 0.1740 | 0.6700 | 0.7691 |

In screening 2,529 participants without reported diagnosis (156 flags), B2 logistic showed 83.87% sensitivity, 57.84% specificity and approximately 9.6% precision. Specificity among ages 60+ was about 21%. No statistical superiority or definitive winner is established.

<details>
<summary><strong>Limitations</strong></summary>

Cross-sectional; no incident-risk, clinical or external validation; low precision and subgroup heterogeneity. Exploratory complete-case inference without multiplicity adjustment. Logit-t intervals and project reliability screen are not the official NCHS standards. Underweight estimates suppressed; sparse calibration bins omitted; curves on fixed grid, AP/AUC on private OOF scores. No design-based predictive CIs; dependent folds. Unknown pregnancy retained. No central independent microdata reproduction.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

[Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html) · [Notebook](./diabetes_screening_and_risk_factor_analysis.ipynb) · [Tables](./outputs/tables/) · [Plotly charts](./outputs/figures/)

The notebook produces native English Plotly figures from saved aggregate evidence without refitting. The report consumes those outputs and the corresponding Portuguese translations.

<a id="contents"></a>

<details>
<summary><strong>Project tree</strong></summary>

```text
diabetes_screening_and_risk_factor_analysis/
├── content/
│   ├── charts/
│   └── project_content.html
├── diabetes_analysis.py
├── diabetes_screening_and_risk_factor_analysis.ipynb
├── outputs/
│   ├── figures/
│   │   ├── benchmark.json
│   │   ├── fasting_age_performance.json
│   │   ├── fasting_ap.json
│   │   ├── fasting_calibration.json
│   │   ├── fasting_importance.json
│   │   ├── fasting_pr.json
│   │   ├── fasting_roc.json
│   │   ├── mec_ap.json
│   │   ├── odds_ratios.json
│   │   ├── prevalence_age.json
│   │   ├── prevalence_bmi.json
│   │   └── pt-BR/
│   │       ├── benchmark.json
│   │       ├── fasting_age_performance.json
│   │       ├── fasting_ap.json
│   │       ├── fasting_calibration.json
│   │       ├── fasting_importance.json
│   │       ├── fasting_pr.json
│   │       ├── fasting_roc.json
│   │       ├── mec_ap.json
│   │       ├── odds_ratios.json
│   │       ├── prevalence_age.json
│   │       └── prevalence_bmi.json
│   └── tables/
│       ├── benchmark.csv
│       ├── calibration_bins.csv
│       ├── cohort_flow.csv
│       ├── curve_grid.csv
│       ├── fold_metrics.csv
│       ├── metrics.csv
│       ├── missing_features.csv
│       ├── odds_ratios.csv
│       ├── paired_deltas.csv
│       ├── permutation_importance.csv
│       ├── prevalence.csv
│       ├── subgroup_metrics.csv
│       └── survey_domains.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── survey_design.py
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Use a compatible environment with [requirements.txt](./requirements.txt). The evidence notebook neither downloads data nor fits models. For independent scientific reproduction, explicitly run from an isolated copy with verified snapshots under the [shared contract](../../data_acquisition/contract.md). Source, pins and reconstruction are in `prepare_data.py`. Do not publish records or individual results. Original versions are recorded in requirements; no clean-install or byte-identical reproduction certification.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export PYTHONPATH="$PORTFOLIO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
export DIABETES_SNAPSHOT_ROOT=/path/to/private/snapshots
```

Deliberate reproduction (fits models; aggregate results remain in memory):

```python
import os
from prepare_data import reconstruct
from diabetes_analysis import analyze

frame, quality = reconstruct(os.environ['DIABETES_SNAPSHOT_ROOT'])
epidemiology, prediction = analyze(frame)
```

The original run read a private intermediate CSV; conversion or version differences may alter a new run. Independent reconstruction was not executed at this stage.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

**Execution provenance.** The recorded Plotly regeneration executed 11 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments. The distributed notebook preserves its pre-regeneration output and execution-metadata state, including missing counters where applicable; it is not a complete transcript of that later run. Figures were regenerated separately.

Scientific execution on 2026-12-10: 20 configurations, 80 outer folds, six synthetic design tests, benchmark matching three estimates and SEs at displayed precision. Aggregate evidence reconciled before presentation. The following test neither fits predictive models nor accesses the network.

```bash
python -B tests/test_saved_evidence.py
```

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- CDC/NCHS: [NHANES August 2021–August 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023).
- [NCHS Data Brief 516](https://www.cdc.gov/nchs/products/databriefs/db516.htm).
- [NHANES analytic guidelines](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx).
- [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

[Portfolio licenses](../../README.md#license). The [NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html) applies to NHANES data; attribution to CDC/NCHS. No duplicated local license or reassignment of third-party rights.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let’s talk about data science.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="48"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="48"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="48"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="48"></a>

<a href="mailto:eduardojr.pereira@gmail.com">Email</a> · <a href="https://www.linkedin.com/in/eduardo-jr-pereira/">LinkedIn</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a> · <a href="https://discord.com/users/533043855122235393">Discord</a>

</div>

<!-- EP-FOOTER:END -->
