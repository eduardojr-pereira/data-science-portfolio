<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Credit Risk Modeling

*Predictive analytics, econometrics and financial risk management.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/credit_risk_modeling/reports/index.html"><strong>Explore the interactive project</strong></a></p>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Economic Implications](#results) · [Project Resources](#resources) · [Setup and Installation](#installation)<br>
[Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

An applied study of next-month default among credit card clients in Taiwan in 2005. The analysis combines econometrics, probabilistic classification and economic decision analysis. It examines whether risk estimates can inform flagging and financial prioritization under assumed costs and exposure, without treating default classification as prediction of realized credit losses.

| Indicator | Value |
|---|---:|
| Records | 30,000 |
| Original financial predictors | 19 |
| Holdout | 6,004 |
| Holdout defaults | 1,329 |
| Cross-validation fits | 405 |
| Analytical notebook figures | 14 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. **Data integrity:** verify the original XLS, missing values, undocumented codes and repeated financial profiles. Retain records with conflicting outcomes within identical profiles.
2. **Experimental design:** group-isolated development (18,000), calibration (2,997), threshold selection (2,999) and holdout (6,004); five development folds.
3. **Features:** 19 original financial predictors and derived attributes; 602 undefined payment-to-positive-bill ratios in development, represented by zero during preprocessing with a structural indicator. Imputation alternatives were not isolated experimentally.
4. **Econometrics and classification:** binomial GLM with group-clustered robust errors; benchmarks, ablation, bounded tuning and class weighting. Exclude sex, age, education and marital status from training.
5. **Selection and decision:** equally weight two CatBoost models, fit sigmoid calibration on the calibration partition and select thresholds on the dedicated threshold partition only.
6. **Financial risk and governance:** simulate EL = PD × LGD × EAD, examine operational capacity, grouped permutation importance and demographic differences. Freeze decisions before evaluating the holdout.

<a id="technologies"></a>

#### Technologies

| Technology | Purpose |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Analytical execution |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) | Data and tables |
| ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Numerical processing |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Validation, preprocessing and calibration |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Analytical figures |
| statsmodels | Econometric inference |
| CatBoost · XGBoost · LightGBM | Boosting classifier comparison |
| IPython · ipykernel | Notebook execution |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

<a id="business-context"></a>

### Results and Economic Implications

#### Predictive performance

| Metric | Development CV¹ | Threshold selection | Holdout |
|---|---:|---:|---:|
| Average Precision | 0.559488 | 0.585994 | 0.574882 |
| ROC AUC | — | 0.798492 | 0.789218 |
| Brier Score | — | 0.129251 | 0.132300 |
| Log Loss | — | 0.414789 | 0.422728 |

¹ Mean fold AP of the ensemble before calibration. These are not direct cross-partition comparisons. The best individual CV classifier achieved AP 0.558396; the combination yielded a marginal gain and component score correlation of 0.995051. On the holdout, the second component alone achieved AP 0.575722. The ensemble is retained because it was selected before final evaluation. Sigmoid calibration marginally increased Brier score and log loss relative to the raw ensemble, despite a mean PD of 22.3251% versus 22.1352% observed defaults on the holdout.

#### Economic decisions (holdout)

| Policy (5:1 FN:FP cost) | Threshold | FN | FP | Recall | Total cost |
|---|---:|---:|---:|---:|---:|
| Conventional | 50% | 839 | 234 | 36.87% | 4,429 |
| Theoretical | 16.67% | 314 | 1,700 | 76.37% | 3,270 |
| Frozen empirical | 18.0599% | 358 | 1,472 | 73.06% | 3,262 |

The 26.35% reduction refers to hypothetical misclassification cost units, not monetary losses avoided. More false positives and flagging 40.69% of the sample require assessment of actual costs and operational capacity. Under equal costs, the empirical policy performed slightly worse.

#### Portfolio risk (holdout)

| Scenario | LGD | CCF | EL (NT$ million) |
|---|---:|---:|---:|
| Favorable | 30% | 0% | 19.50 |
| Reference | 60% | 25% | 55.90 |
| Adverse | 90% | 50% | 109.20 |

Reference estimated EAD totaled NT$ 485.67 million; the default-conditioned loss proxy was NT$ 54.66 million. Both depend on exposure and severity assumptions. With capacity for 600 contacts, ranking by EL covered NT$ 24.58 million of that proxy versus NT$ 18.39 million when ranking by PD (+33.65%), while capturing fewer defaults (301 versus 432). Ranking by EL maximizes its own sum by construction; comparison against the outcome-conditioned proxy is more informative but does not measure losses actually prevented.

<details>
<summary><strong>Limitations and next steps</strong></summary>

- Historical Taiwanese data; no external or temporal validation.
- Repeated selection on the same folds; small gains do not establish statistical superiority.
- No observed LGD, EAD or intervention efficacy; sensitivity scenarios are not macroeconomic forecasts or Basel/IFRS 9 regulatory measurements.
- Permutation importance concentrated in repayment status; econometric associations and importance do not establish causality.
- Performance differences by age, education and other groups; excluding demographic predictors does not establish fairness. Small groups do not support conclusions.
- Investigate stability on new data, alternative imputation and calibration, and verifiable operational costs before any real application.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

<a id="contents"></a>

| Resource | Purpose |
|---|---|
| [Notebook](./credit_risk_modeling.ipynb) | Full investigation and executed outputs |
| [Dataset](./datasets/credit_card_default.xls) | Original UCI XLS with normalized filename |
| [Dependencies](./requirements.txt) | Reference analytical profile |
| [Saved figures](./outputs/figures/) | 14 preserved historical PNGs; current notebook figures are interactive Plotly outputs |
| [Saved tables](./outputs/tables/) | 20 CSV tables and extraction provenance |
| [Interactive specifications](./content/charts/) | 14 chart specifications derived from saved tables |
| [Chart preparation](./prepare_charts.py) | Reconstruct chart data without fitting models |
| [Tests](./tests/test_saved_evidence.py) | Verify notebook, dataset, figures, tables and chart data |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

Run `python -B tests/test_saved_evidence.py` from the project directory with the reference environment active. This validates stored evidence without executing notebook cells. For chart data alone, run `python -B prepare_charts.py --check`. The shared Plotly producer combines authored chart templates with live notebook tables or authenticated saved CSVs. The notebook displays the resulting figures; the report consumes the same specifications. A matching EP Brand Assets checkout is required for notebook presentation (set `EP_BRAND_ROOT` if needed). Set `PLOTLY_CHART_OUTPUT` to a new external directory for an explicit export from a completed notebook run.

<details>
<summary><strong>Project tree</strong></summary>

```text
credit_risk_modeling/
├── content/
│   ├── chart_templates.json
│   ├── charts/
│   │   ├── ablation.json
│   │   ├── capacity_tradeoff.json
│   │   ├── class_weights.json
│   │   ├── ensemble_differences.json
│   │   ├── initial_benchmark.json
│   │   ├── monthly_finances.json
│   │   ├── odds_ratios.json
│   │   ├── permutation_importance.json
│   │   ├── policy_costs.json
│   │   ├── rating_diagnostics.json
│   │   ├── reliability.json
│   │   ├── sensitivity.json
│   │   ├── status_rates.json
│   │   └── subgroup_gaps.json
│   └── project_content.html
├── datasets/
│   └── credit_card_default.xls
├── outputs/
│   ├── figures/
│   │   ├── ablation.png
│   │   ├── capacity_tradeoff.png
│   │   ├── class_weights.png
│   │   ├── ensemble_differences.png
│   │   ├── initial_benchmark.png
│   │   ├── monthly_finances.png
│   │   ├── odds_ratios.png
│   │   ├── permutation_importance.png
│   │   ├── policy_costs.png
│   │   ├── rating_diagnostics.png
│   │   ├── reliability.png
│   │   ├── sensitivity.png
│   │   ├── status_rates.png
│   │   └── subgroup_gaps.png
│   └── tables/
│       ├── ablation.csv
│       ├── class_weights.csv
│       ├── development_class_distribution.csv
│       ├── ensemble_comparison.csv
│       ├── ensemble_differences.csv
│       ├── extraction_manifest.json
│       ├── holdout_capacity.csv
│       ├── holdout_metrics.csv
│       ├── holdout_policy_costs.csv
│       ├── holdout_ratings.csv
│       ├── holdout_reliability.csv
│       ├── holdout_scenarios.csv
│       ├── holdout_sensitivity.csv
│       ├── holdout_subgroup_gaps.csv
│       ├── initial_feature_comparison.csv
│       ├── monthly_finances.csv
│       ├── odds_ratios.csv
│       ├── partitions.csv
│       ├── permutation_importance.csv
│       ├── status_rates.csv
│       └── threshold_subgroup_gaps.csv
├── tests/
│   └── test_saved_evidence.py
├── credit_risk_modeling.ipynb
├── prepare_charts.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

<a id="usage"></a>

From an isolated copy of the project directory, use CPython 3.14.4 on Linux. Keep the environment outside the repository. The dependency profile records the locally verified environment; it is not a complete immutable record of the analytical execution environment. Clean installation on other platforms has not been validated.

```bash
python3.14 -m venv "$HOME/credit-risk-env"
PY="$HOME/credit-risk-env/bin/python"
"$PY" -m pip install --only-binary=:all: -r requirements.txt
"$PY" -m pip check
```

To reproduce in a separate copy, from the directory containing the notebook and `datasets/`, use:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
"$PY" -m ipykernel install --user --name credit_risk_reproduction
"$PY" - <<'PYCODE'
from pathlib import Path
import nbformat
from nbclient import NotebookClient

notebook = nbformat.read("credit_risk_modeling.ipynb", as_version=4)
NotebookClient(
    notebook, kernel_name="credit_risk_reproduction", timeout=3600,
    resources={"metadata": {"path": str(Path.cwd())}},
).execute()
nbformat.write(notebook, "credit_risk_modeling_reproduced.ipynb")
PYCODE
```

Full execution includes 405 CV fits, final fits and the already frozen evaluation. Do not use the holdout for renewed selection. Existing outputs can be inspected without rerunning.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

| Check | Evidence |
|---|---|
| Data | 30,000 records; no source nulls; six partition-isolation checks |
| Reproduction | Historical scientific run: 48 code cells, 14 PNGs, 40 reconciliation checks passed; Plotly outputs regenerated without retraining |
| Coverage | Selected initial benchmark, ablation and econometric metrics; later experiment tables and probabilities; holdout reproduced |
| Notebook | 134 cells, 14 chapters; no error outputs |
| Limitation | Local reproduction with the same data and partitions; not external validation |

The hashes identify the analytical freeze on 2026-12-06, the original inputs and the distributed notebook. The analytical freeze identifies the recorded execution; the distributed hash identifies the repository artifact.

| Artifact | SHA-256 |
|---|---|
| UCI ZIP | `56c885f84457f6680f8438f02bfcdac9579323d8a94465ee5f26e32baa727602` |
| XLS | `30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933` |
| Notebook — analytical freeze | `76c2f2119f24b3a7b15b80f038b229ae41c71d90e1af9bd5adee33378418cf09` |
| Distributed notebook | `d64f9b8e9dfeed82bc60e36eaffc9c78af7b7e5a723c8344b24ee3f46943d7f6` |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- [Yeh, I.-C. (2016). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository.](https://doi.org/10.24432/C55S3H)
- [Yeh, I.-C., & Lien, C.-H. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*, 36(2), 2473–2480.](https://doi.org/10.1016/j.eswa.2007.12.020)
- [scikit-learn — StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)
- [scikit-learn — Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [statsmodels — Generalized linear models](https://www.statsmodels.org/stable/glm.html)
- [Basel Committee on Banking Supervision — Basel Framework, CRE35](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/35/inforce/2019-12-15/published/2019-12-15)
- [IFRS Foundation — IFRIC Update, March 2022 (IFRS 9, paragraph 5.5.17)](https://www.ifrs.org/news-and-events/updates/ifric/2022/ifric-update-march-2022/)

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Licenses apply only where the author holds the necessary rights. Original executable code: MIT; original editorial and analytical content: CC BY-NC 4.0. Third-party data and materials retain their respective terms. The UCI XLS is distributed under CC BY 4.0, with attribution to I.-C. Yeh and unchanged workbook contents.

| License | Scope |
|---|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#mit) | Original code |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#cc-by-nc-4-0) | Original editorial content |
| [![CC BY 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_4_0_data.svg)](https://creativecommons.org/licenses/by/4.0/) | [UCI — Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) |

[EP Brand identity](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#brand-identity).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
