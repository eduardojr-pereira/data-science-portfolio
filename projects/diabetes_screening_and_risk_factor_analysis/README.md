<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Diabetes Screening and Risk Factor Analysis

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Survey-weighted epidemiology and cross-sectional classification*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="data-sources"></a>

### Data Sources

Learning Lab using NHANES 2021–2023: epidemiology, classification of reported diagnosis and screening for glycemic flags without reported diagnosis. Cross-sectional study, not incident-risk prediction or a clinical tool.

The source is [NHANES August 2021–August 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023), published by CDC/NCHS. It includes 11,933 participants, 7,809 adults and 2,938 in the fasting domain. Seven modules (DEMO_L, DIQ_L, BMX_L, BPXO_L, SMQ_L, GHB_L and GLU_L) use verified XPORT files and codebooks. Microdata remain private under the [acquisition contract](../../data_acquisition/contract.md). The [NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html) applies.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

1. Verify seven XPORTs and seven codebooks, recover binary-confirmed zero values, and merge on SEQN without deleting rows.
2. Estimate prevalence using specific weights, strata and PSU; retain the positive-weight base for domain analysis.
3. Fit exploratory complete-case logistic regressions with Taylor covariance.
4. Compare B1 (age, sex, education, income ratio, smoking) and B2 (plus BMI, waist and blood pressure), with no biomarkers or identifiers as predictors. Race/ethnicity is descriptive and for subgroup evaluation only.
5. Nested 4/3 PSU-grouped folds; Dummy, logistic regression, Random Forest and HistGradientBoosting; hyperparameter selection, calibration and threshold setting within inner folds. Illustrative 80% sensitivity target.
6. Evaluate weighted OOF metrics, held-out logistic permutation importance, subgroups and sensitivity to excluding borderline responses.

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Statistical Inference | [statsmodels](https://www.statsmodels.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

---

<a id="results"></a>

### Results and Interpretation

NCHS benchmark matched at displayed precision: 11.3% diagnosed, 4.5% undiagnosed and 15.8% total (n=2,938). B2 improved AP and AUC in all six non-Dummy comparisons.

**MEC — Random Forest**

| Metric | B1 | B2 |
| --- | ---: | ---: |
| AP | 0.2426 | 0.3257 |
| AUC | 0.7399 | 0.7939 |

**Fasting — Logistic**

| Metric | B1 | B2 |
| --- | ---: | ---: |
| AP | 0.0883 | 0.1740 |
| AUC | 0.6700 | 0.7691 |

In screening 2,529 participants without reported diagnosis (156 flags), B2 logistic showed 83.87% sensitivity, 57.84% specificity and approximately 9.6% precision. Specificity among ages 60+ was about 21%. No statistical superiority or definitive winner is established.

<details>
<summary><strong>Limitations</strong></summary>

Cross-sectional; no incident-risk, clinical or external validation; low precision and subgroup heterogeneity. Exploratory complete-case inference without multiplicity adjustment. Logit-t intervals and project reliability screen are not the official NCHS standards. Underweight estimates suppressed; sparse calibration bins omitted; curves on fixed grid, AP/AUC on private OOF scores. No design-based predictive CIs; dependent folds. Unknown pregnancy retained. No central independent microdata reproduction.

</details>

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./diabetes_screening_and_risk_factor_analysis.ipynb) | Aggregate evidence |
| [Outputs](./outputs/tables/) | 13 analytical tables |
| [Chart specifications](./outputs/figures/) | 11 native figures and translations |
| [Data preparation](./prepare_data.py) | Data reconstruction |
| [Analysis](./diabetes_analysis.py) · [Survey design](./survey_design.py) | Inference and classification |
| [Tests](./tests/test_saved_evidence.py) | Saved-evidence validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

The notebook produces native English Plotly figures from saved aggregate evidence without refitting. The report consumes those outputs and the corresponding Portuguese translations.

<a id="contents"></a>

<details>
<summary><strong>Project Structure</strong></summary>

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

---

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| NCHS Data Brief 516 | [Published benchmark](https://www.cdc.gov/nchs/products/databriefs/db516.htm) |
| NHANES | [Analytic guidelines](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx) |
| Machine Learning | [Knowledge Base — Area 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Logistic Regression | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Trees and Ensembles | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Classifier Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Interpretability and Reproducibility | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |
| Statistics | [Knowledge Base — Area 03](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |

---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory. From the repository root, enter the project directory:

```bash
cd projects/diabetes_screening_and_risk_factor_analysis
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab diabetes_screening_and_risk_factor_analysis.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`. Inspect saved outputs without executing the notebook in the repository.

#### 3. Isolated scientific reproduction

The evidence notebook neither downloads data nor fits models. Use an isolated copy and verified private snapshots under the acquisition contract. Do not publish individual records.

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

---

<a id="validation"></a>

### Testing and Validation

See the [validation records](../../VALIDATION.md#diabetes-screening-and-risk-factor-analysis).

<details>
<summary><strong>Recorded Environment</strong></summary>

The maintainer confirmed clean installation of the 13 declared dependencies, including JupyterLab 4.6.6. Original versions were preserved.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical scientific execution: 20 configurations, 80 outer folds and six synthetic design tests. Plotly regeneration used 11 code cells and aggregate evidence without refitting. Seven saved-evidence tests passed in the isolated baseline copy; this does not certify independent microdata reproduction.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../../LICENSE.md#mit), and the original editorial content under [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0), within the scope of the author’s rights.

Third-party materials remain subject to their respective licensing terms. See the [License](../../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../../SECURITY.md#english).
