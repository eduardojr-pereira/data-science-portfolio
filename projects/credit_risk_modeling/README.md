<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Credit Risk Modeling

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Predictive analytics, econometrics and financial risk management.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/credit_risk_modeling/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="data-sources"></a>

### Data Sources

The [Default of Credit Card Clients](https://doi.org/10.24432/C55S3H) dataset by I.-C. Yeh (2016), distributed by UCI under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), contains 30,000 records from Taiwan in 2005. The [original XLS](./datasets/credit_card_default.xls) retains the source workbook contents under a normalized filename. The study uses 19 original financial predictors; the outcome is next-month default.

> [!CAUTION]
> Historical Taiwanese data, without external or temporal validation.

---

<a id="methodology"></a>

### Methodology and Technologies

An applied study of next-month default among credit card clients in Taiwan in 2005. The analysis combines econometrics, probabilistic classification and economic decision analysis. It examines whether risk estimates can inform flagging and financial prioritization under assumed costs and exposure, without treating default classification as prediction of realized credit losses.

#### Methodology

1. **Data integrity:** verify the original XLS, missing values, undocumented codes and repeated financial profiles. Retain records with conflicting outcomes within identical profiles.
2. **Experimental design:** group-isolated development (18,000), calibration (2,997), threshold selection (2,999) and holdout (6,004); five development folds.
3. **Features:** 19 original financial predictors and derived attributes; 602 undefined payment-to-positive-bill ratios in development, represented by zero during preprocessing with a structural indicator. Imputation alternatives were not isolated experimentally.
4. **Econometrics and classification:** binomial GLM with group-clustered robust errors; benchmarks, ablation, bounded tuning and class weighting. Exclude sex, age, education and marital status from training.
5. **Selection and decision:** equally weight two CatBoost models, fit sigmoid calibration on the calibration partition and select thresholds on the dedicated threshold partition only.
6. **Financial risk and governance:** simulate EL = PD × LGD × EAD (expected loss, probability of default, loss given default and exposure at default, respectively), examine operational capacity, grouped permutation importance and demographic differences. Freeze decisions before evaluating the holdout.

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/), [CatBoost](https://catboost.ai/), [XGBoost](https://xgboost.readthedocs.io/), [LightGBM](https://lightgbm.readthedocs.io/) |
| Econometrics | [statsmodels](https://www.statsmodels.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

---

<a id="results"></a>

<a id="business-context"></a>

### Results and Interpretation

#### Predictive performance

Development CV¹ reports only Average Precision (0.559488). Sel. denotes threshold selection and Test denotes the holdout.

AP = Average Precision; AUC = ROC AUC; Brier = Brier Score; LL = Log Loss.

| Metric | Sel. | Test |
| --- | ---: | ---: |
| AP | 0.585994 | 0.574882 |
| AUC | 0.798492 | 0.789218 |
| Brier | 0.129251 | 0.132300 |
| LL | 0.414789 | 0.422728 |

¹ Mean fold AP of the ensemble before calibration. These are not direct cross-partition comparisons. The best individual CV classifier achieved AP 0.558396; the combination yielded a marginal gain and component score correlation of 0.995051. On the holdout, the second component alone achieved AP 0.575722. The ensemble is retained because it was selected before final evaluation. Sigmoid calibration marginally increased Brier score and log loss relative to the raw ensemble, despite a mean PD of 22.3251% versus 22.1352% observed defaults on the holdout.

#### Economic decisions (holdout)

**Economic decisions** — FN:FP cost ratio of 5:1. Base denotes the conventional policy.

T = theoretical policy. E = frozen empirical policy.

| Policy | Cutoff | Total cost |
| --- | ---: | ---: |
| Base | 50% | 4,429 |
| T | 16.67% | 3,270 |
| E | 18.0599% | 3,262 |

**Classification performance**

| Policy | FN / FP | Recall |
| --- | ---: | ---: |
| Base | 839 / 234 | 36.87% |
| T | 314 / 1,700 | 76.37% |
| E | 358 / 1,472 | 73.06% |

The 26.35% reduction refers to hypothetical misclassification cost units, not monetary losses avoided. More false positives and flagging 40.69% of the sample require assessment of actual costs and operational capacity. Under equal costs, the empirical policy performed slightly worse.

#### Portfolio risk (holdout)

CCF denotes the assumed credit conversion factor.

| Scenario | LGD / CCF | EL (NT$ million) |
| --- | ---: | ---: |
| Favorable | 30% / 0% | 19.50 |
| Reference | 60% / 25% | 55.90 |
| Adverse | 90% / 50% | 109.20 |

Reference estimated EAD totaled NT$ 485.67 million; the default-conditioned loss proxy was NT$ 54.66 million. Both depend on exposure and severity assumptions. With capacity for 600 contacts, ranking by EL covered NT$ 24.58 million of that proxy versus NT$ 18.39 million when ranking by PD (+33.65%), while capturing fewer defaults (301 versus 432). Ranking by EL maximizes its own sum by construction; comparison against the outcome-conditioned proxy is more informative but does not measure losses actually prevented.


---

<a id="resources"></a>

### Resources and References

#### Project Resources

<a id="contents"></a>

| Resource | Purpose |
|---|---|
| [Notebook](./credit_risk_modeling.ipynb) | Default classification and economic decision analysis |
| [Outputs](./outputs/tables/) | 20 CSV tables and extraction provenance |
| [Chart specifications](./outputs/figures/) | 14 native English JSON figures and Portuguese translations |
| [Tests](./tests/) | Saved-evidence validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<details>
<summary><strong>Project Structure</strong></summary>

```text
credit_risk_modeling/
├── content/
├── datasets/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── credit_risk_modeling.ipynb
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
└── translations.json
```

</details>

<a id="references"></a>

#### References

The scikit-learn links cover grouped stratification with `StratifiedGroupKFold` and probability calibration.

| Reference | Access |
|---|---|
| Yeh, I.-C., & Lien, C.-H. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*, 36(2), 2473–2480. | [DOI](https://doi.org/10.1016/j.eswa.2007.12.020) |
| Grouped stratified folds | [Docs](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html) |
| Probability calibration | [Docs](https://scikit-learn.org/stable/modules/calibration.html) |
| statsmodels — Generalized linear models | [GLM](https://www.statsmodels.org/stable/glm.html) |
| Basel Committee on Banking Supervision — Basel Framework, CRE35 | [BIS](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/35/inforce/2019-12-15/published/2019-12-15) |
| IFRS Foundation — IFRIC Update, March 2022 (IFRS 9, paragraph 5.5.17) | [IFRS](https://www.ifrs.org/news-and-events/updates/ifric/2022/ifric-update-march-2022/) |
| Machine Learning | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Trees and Ensembles | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Classifier Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Interpretability and Reproducibility | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

The Knowledge Base technical guides are in Portuguese.

---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory. From the repository root, enter the project directory:

```bash
cd projects/credit_risk_modeling
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab credit_risk_modeling.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`. Inspect saved outputs without executing the notebook in the repository.

<a id="usage"></a>

#### 3. Isolated reproduction

To reproduce in a separate copy, from the directory containing the notebook and `datasets/`, use:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
python -m ipykernel install --user --name credit_risk_reproduction
python - <<'PYCODE'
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

---

<a id="validation"></a>

### Testing and Validation

See the [validation records](../../VALIDATION.md#credit-risk-modeling).

<details>
<summary><strong>Recorded Environment</strong></summary>

Linux x86-64; CPython 3.14.4; pip 26.2. Clean installation of all 65 pinned requirements (64 historical pins plus JupyterLab 4.6.6) passed using wheels only, with `pip check` and JupyterLab version verification. Cross-platform installation and a new full scientific run were not verified.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical execution: 48 code cells, 40 reconciliation checks, 134 notebook cells and 14 native figures (13 in the report). All three saved-evidence tests passed in the clean environment: source and notebook, 14 reconstructed figures and saved tables. No models were refitted.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

<details>
<summary><strong>Limitations and next steps</strong></summary>

- Repeated selection on the same folds; small gains do not establish statistical superiority.
- No observed LGD, EAD or intervention efficacy; sensitivity scenarios are not macroeconomic forecasts or Basel/IFRS 9 regulatory measurements.
- Permutation importance concentrated in repayment status; econometric associations and importance do not establish causality.
- Performance differences by age, education and other groups; excluding demographic predictors does not establish fairness. Small groups do not support conclusions.
- Investigate stability on new data, alternative imputation and calibration, and verifiable operational costs before any real application.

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
