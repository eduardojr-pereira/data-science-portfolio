<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Labor Market and Wage Modeling

*Complex Survey Econometrics and Grouped Wage Prediction*

</div>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Interpretation](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

PNAD Contínua Q3 2026: weighted labor-income estimates, Mincer models, gender decomposition and fixed UPA-grouped evaluation. The project is exploratory, not a wage-setting tool.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

533,366 unique records; 238,460 occupied persons aged 14+ with positive habitual income, 1–120 weekly hours and complete covariates. Income uses all jobs, 52/12 weeks per month, and the 27 verified Habitual deflators. 200 calibrated replicate weights; covariance centered on the full estimate, scale 1/199. Eight official indicators match displayed rounding.

Weighted Mincer and extended log-income models. Schooling is capped at 16+; potential experience is max(age − schooling − 6, 0). Extended controls include sex, urban residence, region and employment position (VD4009). Estimated associations, not causal returns. Excluding the 21 rare family helpers changes common coefficients by at most 0.00005223 log units; their own coefficient is not emphasized.


<a id="technologies"></a>

#### Technologies

`Python`

> Execution

`pandas`

> Tables

`NumPy`

> Numerical econometrics

`Plotly`

> Shared visualization

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for project-specific dependencies and instructions.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Interpretation

Weighted mean R$22.60/hour and median R$13.85/hour. Percentiles are descriptive: seven replicate standard errors are zero in the discrete distribution, not evidence of certainty. Employee comparisons are contract/statutory proxies only, not an official all-worker informality rate.

Twofold Oaxaca–Blinder on weighted mean log income, with male and female reference structures and core covariates only. The log gap is 0.07038; composition is negative and coefficient structure positive. The unexplained component is not a direct measure of discrimination.

Fixed UPA-disjoint split: 190,298 development and 48,162 holdout, no household overlap. Weighted log RMSE: 0.7981 constant, 0.6912 Mincer, 0.6447 extended. Previously inspected holdout; no new untouched test set, tuning, temporal or external predictive validation.

Eight official indicators match rounding, three pilot covariances are independently reproduced, and rare-category sensitivity is negligible for the common coefficients.

Cross-sectional, conditional on employment and valid reported income; no causal identification, external R equivalence, quantile regression or temporal validation. Normal intervals are exploratory and unadjusted for multiple comparisons; quantiles have no inferential intervals.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

[Notebook](./labor_market_and_wage_modeling.ipynb) · [CSV](./outputs/tables/) · [Plotly](./outputs/figures/)

The notebook produces native English Plotly figures from saved aggregate evidence without refitting; the report consumes those outputs.

<details>
<summary><strong>Project tree</strong></summary>

```text
labor_market_and_wage_modeling/
├── content/
│   ├── charts/
│   └── project_content.html
├── labor_market_and_wage_modeling.ipynb
├── outputs/
│   ├── figures/
│   │   ├── decomposition.json
│   │   ├── employee_proxy.json
│   │   ├── hourly_means.json
│   │   ├── model_rmse.json
│   │   ├── pt-BR/
│   │   │   ├── decomposition.json
│   │   │   ├── employee_proxy.json
│   │   │   ├── hourly_means.json
│   │   │   ├── model_rmse.json
│   │   │   ├── quantiles.json
│   │   │   ├── sample_flow.json
│   │   │   └── schooling.json
│   │   ├── quantiles.json
│   │   ├── sample_flow.json
│   │   └── schooling.json
│   └── tables/
│       ├── coefficients.csv
│       ├── contrasts.csv
│       ├── covariance_reproduction.csv
│       ├── domain_diagnostics.csv
│       ├── hourly_means.csv
│       ├── model_metrics.csv
│       ├── oaxaca_blinder.csv
│       ├── official_benchmark.csv
│       ├── partitions.csv
│       ├── position_support.csv
│       ├── quantiles.csv
│       ├── rare_position_sensitivity.csv
│       ├── sample_flow.csv
│       └── schooling_heterogeneity.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
├── translations.json
└── wage_analysis.py
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

**Execution provenance.** The recorded Plotly regeneration executed 22 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments. The distributed notebook preserves its pre-regeneration output and execution-metadata state, including missing counters where applicable; it is not a complete transcript of that later run. Figures were regenerated separately.

Eight official indicators match rounding, three pilot covariances are independently reproduced, and rare-category sensitivity is negligible for the common coefficients.

```bash
python -B tests/test_saved_evidence.py
```

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- [IBGE — PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/9173-pesquisa-nacional-por-amostra-de-domicilios-continua-trimestral.html)
- [IBGE 2026T3](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Comentarios_Sinteticos/2026_3_trimestre/pnadc_202603_trimestre_comentarios_sinteticos_Brasil.pdf)
- [PNADcIBGE](https://rdrr.io/cran/PNADcIBGE/src/R/pnadc_design.R)
- [survey](https://rdrr.io/cran/survey/src/R/surveyrep.R)
- [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base)

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

[Portfolio licenses](../../README.md#license). Source attribution: IBGE. No redistribution of raw records or source documentation; see portfolio licensing.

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
