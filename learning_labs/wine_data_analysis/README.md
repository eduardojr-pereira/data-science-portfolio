<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Wine Data Analysis

*From chemical composition to consumer preferences and market dynamics*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/wine_data_analysis/reports/index.html"><strong>Explore the interactive project</strong></a></p>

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
- [Outputs](./outputs/) · [Plotly](./prepare_charts.py) · [Scientific protocol](./docs/scientific_protocol.md)

<details>
<summary>Project tree</summary>

```text
01_composition_quality.ipynb
02_sensory_consumer.ipynb
03_wine_economics.ipynb
04_market_insights.ipynb
README.md
README.pt-BR.md
content/charts/cultivar_centroids.json
content/charts/leakage_diagnostic.json
content/charts/pca_variance.json
content/charts/quality_benchmark.json
content/charts/quality_recall.json
content/charts/retail_class_summary.json
content/charts/retail_specifications.json
content/charts/sensory_omnibus.json
content/charts/wtp_distribution.json
content/project_content.html
docs/scientific_protocol.md
outputs/metrics.json
outputs/tables/chemical_correlations.csv
outputs/tables/cultivar_centroids.csv
outputs/tables/cultivar_confusion.csv
outputs/tables/information_common_support.csv
outputs/tables/knowledge_correlations.csv
outputs/tables/leakage_diagnostic.csv
outputs/tables/pca_variance.csv
outputs/tables/quality_benchmark.csv
outputs/tables/quality_by_type.csv
outputs/tables/quality_continuous.csv
outputs/tables/quality_recall.csv
outputs/tables/retail_class_coefficients.csv
outputs/tables/retail_class_summary.csv
outputs/tables/retail_specifications.csv
outputs/tables/sensory_omnibus.csv
outputs/tables/sensory_pairs.csv
outputs/tables/temporal_response_coverage.csv
outputs/tables/wtp_distribution.csv
outputs/tables/wtp_gamma.csv
outputs/tables/wtp_logit.csv
prepare_charts.py
project.json
requirements.txt
tests/test_editorial.py
translations.json
```
</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Open the four notebooks from the project root in an environment with pandas and Plotly at the versions in `requirements.txt`, plus Jupyter and IPython. Run `python -B tests/test_editorial.py` to check aggregate reading and figure construction. This procedure does not rerun the science. Full reproduction requires the identified snapshots and authenticated scientific code retained outside this candidate; standalone scientific reproduction is not provided by this package. A clean installation has not been validated.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---


Presentation uses `learning_labs/plotly_notebook.py` and the pinned EP Brand Assets foundation. Use the complete Portfolio checkout and set `EP_BRAND_ROOT` to the matching checkout. See [central documentation](../../README.md#license). Only explicitly declared aggregate tables are distributed.

<a id="validation"></a>

### Testing and Validation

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

[Portfolio](https://eduardojr-pereira.github.io/data-science-portfolio/) · [GitHub](https://github.com/eduardojr-pereira)

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

