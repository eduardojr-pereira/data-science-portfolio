<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Wine Data Analysis

*From chemical composition to consumer preferences and market dynamics*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/wine_data_analysis/reports/index.html"><strong>Explore the interactive project</strong></a></p>

[Overview](#overview) · [Methodology](#methodology) · [Results and Operational Insights](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

---

<a id="overview"></a>

### Overview

Integrated study of chemical composition, quality, sensory perception, willingness to pay and posted catalog prices. Independent sources; no individual-level cross-source linkage. European market analysis remains private.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

Standardized descriptive PCA; nested cultivar classification; prediction of grades 3–9 with five grouped outer folds; paired tests with Holm adjustment; participant-clustered models; HC3 hedonic regression and sensitivities. Archived results feed the charts without refitting.

#### Technologies

`Python` `pandas`

> Notebook execution and reading published aggregates

`NumPy` `scikit-learn`

> Technologies listed in the project catalog; the current notebooks do not refit the historical models

`Plotly`

> Interactive visualizations

`Jupyter` `IPython`

> Notebook execution and inspection

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for project-specific dependencies and instructions.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Operational Insights

| Indicator | Value |
|---|---:|
| Cultivar accuracy | 96.63% |
| Exact quality accuracy (R3) | 57.90% |
| Within one quality point | 96.29% |
| Ordinal MAE | 0.4613 |
| Mean willingness to pay (EUR/750 mL) | 10.48 |
| Median posted price (CAD) | 75.00 |

Separate diagnostic: 98.17% for profiles present in training versus 58.28% for absent profiles under conventional random folds. Not a valid generalization assessment. Rare grades remain difficult to identify; folds were adaptively reused; no independent external test. R4 is exploratory, not a replacement for R3. No causal or direct cross-market price comparison.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

- [Chemical Composition and Quality](./01_composition_quality.ipynb)
- [Sensory Perception and Consumer Behavior](./02_sensory_consumer.ipynb)
- [Wine Economics](./03_wine_economics.ipynb)
- [Market Dynamics and Integrated Insights](./04_market_insights.ipynb)
- [Outputs](./outputs/) · [Plotly](./outputs/figures/) · [Scientific protocol](./docs/scientific_protocol.md)

<details>
<summary>Project tree</summary>

```text
wine_data_analysis/
├── 01_composition_quality.ipynb
├── 02_sensory_consumer.ipynb
├── 03_wine_economics.ipynb
├── 04_market_insights.ipynb
├── content/
│   └── project_content.html
├── docs/
│   └── scientific_protocol.md
├── outputs/
│   ├── figures/
│   │   ├── cultivar_centroids.json
│   │   ├── leakage_diagnostic.json
│   │   ├── pca_variance.json
│   │   ├── pt-BR/
│   │   │   ├── cultivar_centroids.json
│   │   │   ├── leakage_diagnostic.json
│   │   │   ├── pca_variance.json
│   │   │   ├── quality_benchmark.json
│   │   │   ├── quality_recall.json
│   │   │   ├── retail_class_summary.json
│   │   │   ├── retail_specifications.json
│   │   │   ├── sensory_omnibus.json
│   │   │   └── wtp_distribution.json
│   │   ├── quality_benchmark.json
│   │   ├── quality_recall.json
│   │   ├── retail_class_summary.json
│   │   ├── retail_specifications.json
│   │   ├── sensory_omnibus.json
│   │   └── wtp_distribution.json
│   ├── metrics.json
│   └── tables/
│       ├── chemical_correlations.csv
│       ├── cultivar_centroids.csv
│       ├── cultivar_confusion.csv
│       ├── information_common_support.csv
│       ├── knowledge_correlations.csv
│       ├── leakage_diagnostic.csv
│       ├── pca_variance.csv
│       ├── quality_benchmark.csv
│       ├── quality_by_type.csv
│       ├── quality_continuous.csv
│       ├── quality_recall.csv
│       ├── retail_class_coefficients.csv
│       ├── retail_class_summary.csv
│       ├── retail_specifications.csv
│       ├── sensory_omnibus.csv
│       ├── sensory_pairs.csv
│       ├── temporal_response_coverage.csv
│       ├── wtp_distribution.csv
│       ├── wtp_gamma.csv
│       └── wtp_logit.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_editorial.py
└── translations.json
```
</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Open the four notebooks from the project root in an environment with the pinned pandas, Plotly and IPython dependencies in `requirements.txt` and a Jupyter kernel. Run `python -B tests/test_editorial.py` to check aggregate reading and figure construction. This procedure does not rerun the science. Full reproduction requires the identified snapshots and authenticated scientific code retained outside this candidate; standalone scientific reproduction is not provided by this package. A clean installation has not been validated.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---


The notebooks independently produce native English figures from the distributed aggregate tables; the report consumes the public figures and corresponding Portuguese translations. No Design System checkout is required for notebook execution.

<a id="validation"></a>

### Testing and Validation

**Execution provenance.** The recorded Plotly regeneration executed 34 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments. The distributed notebooks preserve their pre-regeneration output and execution-metadata state, including missing counters where applicable; they are not a complete transcript of that later run. Figures were regenerated separately.

Four scientific notebooks previously executed; 6,497 audited M02 predictions, 5,318 groups and zero group overlap in grouped folds. Editorial tests concern reading and presentation, not a new scientific evaluation. The integrated candidate passed the canonical Builder and the focused desktop/mobile browser checks in both languages and themes. Visual review is limited to the captured evidence; public delivery remains a separate validation.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- Aeberhard, S. & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). *Wine Quality* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C56S3T) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Visalli, M., Dubois, M., Schlich, P., Cardebat, J.-M., Ric, F., & Georgantzis, N. (2022). *A dataset on the sensory and affective perception of Bordeaux and Rioja red wines collected from French and Spanish consumers at home and international wine students in the lab* [Dataset], V1. Mendeley Data. [DOI](https://doi.org/10.17632/f9wtj7s9b8.1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Government of British Columbia, Liquor Distribution Branch. *BC Liquor Store Product Price List — Historical Prices*, August 2026 snapshot. [Official catalogue](https://open.canada.ca/data/en/dataset/e43be180-7511-4e6f-84d3-ad6c9f5c3e2b) · [Open Government Licence — British Columbia](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc). Contains information licensed under the Open Government Licence – British Columbia.

- Cortez et al. (2009). [Modeling wine preferences by data mining from physicochemical properties](https://doi.org/10.1016/j.dss.2009.05.016).
- [Scientific protocol and provenance](./docs/scientific_protocol.md)

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Third-party terms are separate from the licenses of original code and editorial content. The four source datasets are attributed in References. The proposed distributed results are derived aggregates; no raw data, participant identifiers or individual comments are included. The European source remains excluded. See the Portfolio-wide source notices in the [central documentation](../../README.md#license).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

### Contact

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/">Portfolio</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a></p>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

