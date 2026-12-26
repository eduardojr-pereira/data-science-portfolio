<a id="readme-top"></a>

<div align="center">

# Labor Market and Wage Modeling

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Complex survey econometrics and grouped wage prediction*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/labor_market_and_wage_modeling/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="overview"></a>

<a id="data-sources"></a>

### Data Sources

PNAD Contínua Q3 2026: weighted labor-income estimates, Mincer models, gender decomposition and fixed UPA-grouped evaluation. The project is exploratory, not a wage-setting tool.

Source: [IBGE — PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/9173-pesquisa-nacional-por-amostra-de-domicilios-continua-trimestral.html). The official quarterly benchmark is [IBGE 2026T3](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Comentarios_Sinteticos/2026_3_trimestre/pnadc_202603_trimestre_comentarios_sinteticos_Brasil.pdf). The adapter pins six resources by SHA-256: microdata, SAS layout, dictionary, deflators, deflator guide and keys. All 27 habitual factors equal 1.0 for this quarter, without historical extrapolation. Raw records and source documentation are not redistributed.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

533,366 unique records; 238,460 employed persons aged 14 or older with positive habitual income, 1–120 weekly hours and complete covariates. Income uses all jobs, 52/12 weeks per month, and the 27 verified Habitual deflators. 200 calibrated replicate weights; covariance centered on the full estimate, scale 1/199. Eight official indicators match displayed rounding.

Weighted Mincer and extended log-income models. Schooling is capped at 16+; potential experience is max(age − schooling − 6, 0). Extended controls include sex, urban residence, region and employment position (VD4009). Estimated associations, not causal returns. Excluding the 21 rare family helpers changes common coefficients by at most 0.00005223 log units; their own coefficient is not emphasized.

UPA denotes a primary sampling unit. Experience enters the model in decades and as its square.

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python is used for execution, JupyterLab for notebook inspection, NumPy for weighted least squares and numerical inference, pandas for tables, and Plotly for scientific figures.

---

<a id="results"></a>

### Results and Interpretation

Weighted mean R$22.60/hour and median R$13.85/hour. Percentiles are descriptive: seven replicate standard errors are zero in the discrete distribution, not evidence of certainty. Employee comparisons are contract/statutory proxies only, not an official all-worker informality rate.

Twofold Oaxaca–Blinder on weighted mean log income, with male and female reference structures and core covariates only. The difference in weighted mean log income is 0.07038; composition is negative and coefficient structure positive. The unexplained component is not a direct measure of discrimination.

Fixed UPA-disjoint split: 190,298 development and 48,162 holdout, no household overlap. Weighted log RMSE: 0.7981 constant, 0.6912 Mincer, 0.6447 extended. Previously inspected holdout; no new untouched test set, tuning, temporal or external predictive validation.

Eight official indicators match rounding, three pilot covariances are independently reproduced, and rare-category sensitivity is negligible for the common coefficients.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./labor_market_and_wage_modeling.ipynb) | Saved aggregate analysis |
| [Outputs](./outputs/tables/) | 14 analytical tables |
| [Chart specifications](./outputs/figures/) | 7 native figures and Portuguese translations |
| [prepare_data.py](./prepare_data.py) | Private reconstruction |
| [wage_analysis.py](./wage_analysis.py) | Weighted econometrics |
| [Tests](./tests/) | Saved evidence and synthetic checks |
| [project.json](./project.json) · [translations.json](./translations.json) · [content](./content/project_content.html) | Bilingual report contracts and content |

<details>
<summary><strong>Project Structure</strong></summary>

```text
labor_market_and_wage_modeling/
├── content/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── labor_market_and_wage_modeling.ipynb
├── prepare_data.py
├── wage_analysis.py
├── project.json
├── translations.json
├── requirements.txt
├── README.md
└── README.pt-BR.md
```

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| PNADcIBGE | [PNADcIBGE](https://rdrr.io/cran/PNADcIBGE/src/R/pnadc_design.R) |
| survey | [survey](https://rdrr.io/cran/survey/src/R/surveyrep.R) |
| Statistics | [Knowledge Base — Area 03](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Machine Learning | [Knowledge Base — Area 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Linear Regression | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) |
| Interpretability and Reproducibility | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

---

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory. From the repository root, enter the project directory:

```bash
cd projects/labor_market_and_wage_modeling
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab labor_market_and_wage_modeling.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`.

#### 3. Isolated reproduction

Use a compatible environment with [requirements.txt](./requirements.txt). The notebook reads saved aggregate evidence without refitting. Private scientific reproduction is deliberate, requires six pinned snapshots, and uses the shared acquisition foundation. The portable adapter has not yet been run end to end.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export PYTHONPATH="$PORTFOLIO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
```

```python
from prepare_data import reconstruct
from wage_analysis import analyze
a, weights, factors = reconstruct("/path/to/private/snapshots", "/path/to/new/private/stage")
results = analyze(a, weights, factors)
```

Run the notebook in an isolated copy outside Git. Figure regeneration does not refit models. The cited R packages are methodological references, not runtime dependencies.

---

<a id="validation"></a>

### Testing and Validation

[Validation records](../../VALIDATION.md#labor-market-and-wage-modeling).

> [!CAUTION]
> Cross-sectional, conditional on employment and valid reported income; no causal identification, external R equivalence, quantile regression or temporal validation. Normal intervals are exploratory and unadjusted for multiple comparisons; quantiles have no inferential intervals.

<details>
<summary><strong>Recorded Environment</strong></summary>

Five original versions preserved; JupyterLab 4.6.6 added. Clean installation on Linux with Python 3.14.4 and pip 26.2 passed for all six declared dependencies, with no conflicts reported by `pip check`.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical regeneration: 22 cells; seven retained figures, six mounted in the report. All nine saved-evidence and synthetic tests passed in the clean environment. This is not model reproduction.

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
