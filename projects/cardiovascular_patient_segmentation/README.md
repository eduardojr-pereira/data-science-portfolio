<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Cardiovascular Patient Segmentation

*Exploratory Multicenter Segmentation and Stability*

</div>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Interpretation](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Historical UCI Heart Disease cohorts (Cleveland 303, Hungary 294, Switzerland 123, VA Long Beach 200). All 920 records are retained; 13 predictors, 1,932 missing cells. This Learning Lab explores similarity, not diagnosis, population screening or future risk.

| Scenario | Records | Features | Missing cells |
|---|---:|---:|---:|
| A — multicenter | 920 | 8 | 234 |
| B — conservative | 920 | 4 | 2 |
| C — Cleveland | 303 | 13 | 6 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. Harmonize four centers; preserve provenance, missingness and duplicates. Exclude center, identifiers and outcome from fitting.
2. Select attributes by minimum per-center coverage (70% / 90%) or Cleveland reference.
3. Compare mixed-type Gower K-Medoids and average linkage, Euclidean K-Means with fit-local imputation/scaling/one-hot, and nine DBSCAN radius policies. Require at least three jointly observed nonconstant features for Gower.
4. Evaluate k=2–6, ten seeded starts for stochastic methods, 30 approximately 80% center-stratified group subsamples with refitted preprocessing; shared A/B draws.
5. Select only A K-Medoids with convergence, positive silhouette, smallest cluster ≥5%, 30 valid ARIs and median ARI ≥0.60; maximize silhouette then stability then smaller k. Characterize outcome and center only after selection.

<a id="technologies"></a>

#### Technologies

`Python`

> Execution

`pandas`

> Tables

`NumPy`

> Numerical processing

`scikit-learn`

> Models and validation

`Plotly`

> Shared scientific visualization

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for project-specific dependencies and instructions.

SciPy and Jupyter: hierarchical clustering and notebook execution; versions in [requirements](./requirements.txt).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Interpretation

| k | Gower silhouette | Median ARI | Eligible |
|---:|---:|---:|:---:|
| 2 | 0.294050 | 0.683653 | Yes |
| 3 | 0.245455 | 0.589122 | No |
| 4 | 0.283949 | 0.248636 | No |
| **5** | **0.296362** | **0.634921** | Selected |
| 6 | 0.300536 | 0.585397 | No |

The selected five-cluster solution converged; the smallest group contains 128/920 records (13.91%). Two clusters also qualify; the silhouette difference is small and does not establish superiority. For k=5, ARI ranges from 0.227400 to 1.000000 (Q1 0.555415, Q3 0.719545).

| Cluster | Records | Median age | Observed positive fraction |
|---:|---:|---:|---:|
| 1 | 276 | 54 | 80.43% |
| 2 | 218 | 49 | 28.90% |
| 3 | 128 | 58 | 75.00% |
| 4 | 142 | 58 | 76.76% |
| 5 | 156 | 52.5 | 12.18% |

Cramér’s V: center 0.3774; observed binary outcome 0.5672. These are descriptive associations, not individual risks or causal effects. Sensitivity ARI: B 0.7020; C 0.2356; complete cases 0.2740; pooled imputation 0.2532; duplicate collapse 0.5592. Leave-one-center-out agreement with the pooled reference on held-out rows: Cleveland 0.3025, Hungary 0.3748, Switzerland 0.8822, VA Long Beach 0.1070.

<details>
<summary><strong>Limitations</strong></summary>

Uneven center coverage, nonmetric pairwise Gower, noncomparable pooled ordinal severity (Hungary discrepancy), dependent resamples, heuristic thresholds, local medoid optimization, and no external or clinical validation. One C DBSCAN ARI was undefined. Sex-exclusion sensitivity was blocked by the overlap guard. The private PCA plot retained only 226/920 records (24.57%); it is omitted along with fine cluster-by-center and profile tables to avoid misleading coverage and small-cell disclosure. No individual-level predictions or patient data are released.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

[Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/projects/cardiovascular_patient_segmentation/reports/index.html) · [Notebook](./cardiovascular_patient_segmentation.ipynb) · [Tables](./outputs/tables/) · [Plotly charts](./outputs/figures/)

The notebook produces native Plotly figures; [public_outputs.py](./public_outputs.py) derives the minimized publication view from private saved summaries without fitting. Nine of eleven figures and six tables are retained. The report consumes the allowed figures and Portuguese translations.

<a id="contents"></a>

<details>
<summary><strong>Project tree</strong></summary>

```text
cardiovascular_patient_segmentation/
├── cardio_analysis.py
├── cardiovascular_patient_segmentation.ipynb
├── content/
│   └── project_content.html
├── outputs/
│   ├── figures/
│   │   ├── center_coverage.json
│   │   ├── dbscan_noise.json
│   │   ├── hierarchical_dendrogram.json
│   │   ├── kmeans_objective.json
│   │   ├── kmedoids_objective.json
│   │   ├── median_ari_euclidean.json
│   │   ├── median_ari_gower.json
│   │   ├── pt-BR/
│   │   │   ├── center_coverage.json
│   │   │   ├── dbscan_noise.json
│   │   │   ├── hierarchical_dendrogram.json
│   │   │   ├── kmeans_objective.json
│   │   │   ├── kmedoids_objective.json
│   │   │   ├── median_ari_euclidean.json
│   │   │   ├── median_ari_gower.json
│   │   │   ├── silhouette_euclidean.json
│   │   │   └── silhouette_gower.json
│   │   ├── silhouette_euclidean.json
│   │   └── silhouette_gower.json
│   └── tables/
│       ├── associations.csv
│       ├── cluster_summary.csv
│       ├── coverage.csv
│       ├── model_metrics.csv
│       ├── sensitivity.csv
│       └── stability_summary.csv
├── prepare_data.py
├── project.json
├── public_outputs.py
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Use the recorded Python 3.14.4 environment and [requirements](./requirements.txt); this is not clean-install certification. The [shared acquisition contract](../../data_acquisition/contract.md) and [prepare_data.py](./prepare_data.py) describe the official source and harmonization. No automatic acquisition or installation occurs in the notebook. The exact verified private derived files (including provenance and quality) are pinned in the notebook and are not distributed. A newly acquired provenance may differ; exact end-to-end reproduction with a fresh snapshot is not certified. For an intentional full rerun, use an isolated project copy outside Git and the matching checkouts; the notebook performs fits and writes a complete private export. Do not publish that export. The second command derives the minimized view from already saved evidence without fitting; the third checks public saved evidence.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export CARDIO_DERIVED_ROOT=/path/to/verified/private/derived-version
export CARDIO_OUTPUT_ROOT=/path/to/new/private/export
export CARDIO_PYTHON="$(command -v python)"
```

```bash
python -B public_outputs.py /path/to/private/export /path/to/new/external/view
```

```bash
python -B tests/test_saved_evidence.py
```

Original execution pins:

- Portfolio: `e6d66e6235b117418101cea974e7f261a12ae5cb`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- UCI ZIP SHA-256: `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc`
- Original executed notebook SHA-256: `0d38f68f81546f44654a983391f08557f420d4236567630a929d3fd8f4ef2cdf`

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

**Execution provenance.** The recorded Plotly regeneration executed 12 code cells in an isolated full notebook run. The distributed notebook preserves its pre-regeneration output and execution-metadata state, including missing counters where applicable; it is not a complete transcript of that later run. Figures were regenerated separately.

Original local execution: 28 cells (12 code), 72 configurations plus six k=1 references, 90 subamples, 51,432 assignments, 2,160 resampling records (2,159 valid ARIs), 11 figures and 44 language/theme bundles. Central reconciliation checked 38/38 artifact hashes, all saved ARI records, 11/11 figure MIME bindings and 10/10 figures derivable from tables; dendrogram geometry, raw inputs, medians and complete refitting were not independently reproduced. B/C sensitivity was recomputed from saved partitions; other sensitivities were checked against the receipt. The published-view candidate preserves the original numerical evidence; display cells and explanatory markdown are editorially edited, not rerun. Nine retained MIME outputs and specs are unchanged; one new aggregate table display is derived from saved summaries. No browser acceptance, independent full reproduction or clinical validity is claimed. The original kernel warned about unencrypted TCP; actual exposure was not established. Private evidence remains unchanged.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). [Heart Disease](https://doi.org/10.24432/C52P4X) [Dataset]. UCI Machine Learning Repository.
- [UCI dataset documentation](https://archive.ics.uci.edu/dataset/45/heart+disease).
- [scikit-learn: clustering](https://scikit-learn.org/stable/modules/clustering.html).
- [Data Science Knowledge Base — Machine Learning](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Original code and editorial content follow the Portfolio institutional licenses within the author’s rights: MIT and CC BY-NC 4.0. UCI Heart Disease is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution above. Third-party materials retain their terms. [Portfolio licenses](../../README.md#license).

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
