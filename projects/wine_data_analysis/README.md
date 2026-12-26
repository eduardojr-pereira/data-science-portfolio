<a id="readme-top"></a>

<div align="center">

# Wine Data Analysis

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*From chemical composition to consumer preferences and market dynamics*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/wine_data_analysis/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="overview"></a>

### Data Sources

The study combines four independent sources of chemical composition, sensory responses and posted prices, without individual-level linkage.

<a id="data-sources"></a>

- Aeberhard, S. & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). *Wine Quality* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C56S3T) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Visalli, M., Dubois, M., Schlich, P., Cardebat, J.-M., Ric, F., & Georgantzis, N. (2022). *A dataset on the sensory and affective perception of Bordeaux and Rioja red wines collected from French and Spanish consumers at home and international wine students in the lab* [Dataset], V1. Mendeley Data. [DOI](https://doi.org/10.17632/f9wtj7s9b8.1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Government of British Columbia, Liquor Distribution Branch. *BC Liquor Store Product Price List — Historical Prices*, August 2026 snapshot. [Official catalogue](https://open.canada.ca/data/en/dataset/e43be180-7511-4e6f-84d3-ad6c9f5c3e2b) · [Open Government Licence — British Columbia](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc). Contains information licensed under the Open Government Licence – British Columbia.

The Wine dataset contains 178 observations of three cultivars; Wine Quality contains 6,497 observations and 5,318 identical-feature groups. The sensory study includes 251 participants, with 204 in the common-support subset. The Canadian catalogue records posted prices, not transactions. European market evidence remains private.

> [!CAUTION]
> Only aggregate evidence is distributed. Manual source identity and pack semantics remain unconfirmed; no participant identifiers or individual comments are published.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

Descriptive standardized PCA and nested cultivar classification (five grouped outer and three inner folds) are followed by quality prediction on grades 3–9 using five grouped outer folds. R3 rounded Extra Trees regression is the reference; R4 remains exploratory. Sensory analysis uses Friedman and paired Wilcoxon tests with Holm adjustment, participant-clustered estimates and common support. Retail analysis uses cross-sectional log posted-price regression with HC3 covariance and alternative specifications, including sake sensitivity. No pooling or price harmonization is performed.

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python and pandas process aggregate evidence, JupyterLab and IPython support notebook execution, and Plotly produces native interactive figures. NumPy and scikit-learn are historical analytical technologies; no refitting is performed in the public notebooks.

---

<a id="results"></a>

### Results and Interpretation

| Indicator | Value |
|---|---:|
| Cultivar accuracy | 96.63% |
| Exact quality accuracy (R3) | 57.90% |
| Within one quality point | 96.29% |
| Ordinal MAE | 0.4613 |
| Mean willingness to pay (EUR/750 mL) | 10.48 |
| Median posted price (CAD) | 75.00 |

The separate random-fold diagnostic gives 98.17% accuracy for profiles present in training and 58.28% for absent profiles; it is not a valid generalization assessment. Rare grades remain difficult to predict. The posted median price is CAD 75, not a per-bottle or transaction price; willingness to pay is a separate EUR/750 mL measure.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
| --- | --- |
| [Notebook 01](./01_composition_quality.ipynb) | Composition and quality |
| [Notebook 02](./02_sensory_consumer.ipynb) | Sensory and consumer analysis |
| [Notebook 03](./03_wine_economics.ipynb) | Wine economics |
| [Notebook 04](./04_market_insights.ipynb) | Integrated market insights |
| [tables](./outputs/tables/) | 20 analytical tables |
| [figures](./outputs/figures/) | Nine native figures per language |
| [Protocol](./docs/scientific_protocol.md) | Scientific protocol and provenance |
| [tests](./tests/) | Editorial validation |

<details>
<summary><strong>Project Structure</strong></summary>

```text
wine_data_analysis/
├── 01_composition_quality.ipynb
├── 02_sensory_consumer.ipynb
├── 03_wine_economics.ipynb
├── 04_market_insights.ipynb
├── content/
├── docs/
├── outputs/
│   ├── figures/pt-BR/
│   ├── tables/
│   └── metrics.json
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Cortez et al. (2009) | [DOI](https://doi.org/10.1016/j.dss.2009.05.016) |
| Statistics | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Sampling and Experiments | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/04_amostragem_e_experimentos.pdf) |
| Hypothesis Testing | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/08_testes_de_hipoteses.pdf) |
| Machine Learning | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Trees and Ensembles | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Classifier Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |


---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory.

```bash
cd projects/wine_data_analysis
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab
```

Select the isolated kernel and verify `sys.executable`. Copy the project outside Git before running all four notebooks; they regenerate English figures from distributed aggregates, without refitting or a Design System checkout. The report consumes saved figures and Portuguese translations.

---

<a id="validation"></a>

### Testing and Validation

[Validation records](../../VALIDATION.md#wine-data-analysis).

> [!CAUTION]
> Adaptive reuse of outer folds prevents independent external validation. No causal inference or direct cross-market comparison is supported. Original scientific executors and snapshots are private; standalone scientific reproduction is not provided.

<details>
<summary><strong>Recorded Environment</strong></summary>

Clean Linux environment: CPython 3.14.4, pip 26.2; all four declared dependencies installed from wheels, including JupyterLab 4.6.6, IPython 9.18.1, pandas 3.1.1 and Plotly 7.1.0. NumPy 2.5.5 was resolved transitively. `pip check` passed.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical regeneration executed 34 code cells. Three editorial tests passed in the clean environment (0.617 s), checking nine figures per language, saved metrics and notebook integrity. Eight figures are mounted in the report; PCA variance is retained separately. No original model was refitted. Eight `Pandas4Warning` messages concerning `float_precision` were observed across three notebooks; compatibility with pandas 4 requires separate numerical validation.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B tests/test_editorial.py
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
