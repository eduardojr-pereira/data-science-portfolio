<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Iris Species Classification

*An Introduction to Data Science and Machine Learning*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/iris_species_classification/reports/index.html"><strong>Explore the interactive project</strong></a></p>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Interpretation](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This introductory Learning Lab explores multiclass classification of Iris species using four flower measurements. The dataset is the variant bundled with scikit-learn. The notebook integrates descriptive statistics, exploration, supervised learning, PCA, clustering and guided exercises.

| Indicator | Value |
|---|---:|
| Observations | 150 |
| Distinct feature profiles | 149 |
| Classes | 3 |
| Training / reserved test | 120 / 30 |
| Development folds | 5 |
| Notebook figures / tables | 15 / 13 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. Verify dimensions, missing values and identical feature profiles.
2. Group repeated profiles before the stratified split and five development folds.
3. Explore the training observations; fit preprocessing inside folds.
4. Compare seven supervised classifiers using mean macro F1, with fixed tie-breaking.
5. Reproduce the selected model on the reserved test set.
6. Fit PCA and K-Means on training observations only.

<a id="technologies"></a>

#### Technologies

| Technology | Purpose |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Analytical execution |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) | Data and tables |
| ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Numerical processing |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Preprocessing, models and validation |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Interactive charts |
| ![JupyterLab](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/jupyterlab.svg) | Notebook execution and inspection |
| ![JavaScript](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/javascript.svg) | Browser inference |
| ![HTML5](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/html5.svg) | Report composition |
| ![CSS](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/css.svg) | Responsive laboratory styling |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

<a id="business-context"></a>

### Results and Interpretation

| Metric | Value |
|---|---:|
| Selected classifier | Logistic Regression |
| Development mean macro F1 | 0.974967 |
| Test accuracy | 0.900000 |
| Test macro F1 | 0.899749 |
| First two PCA components | 95.9895% |
| Highest silhouette score | 0.570962 (K=2) |

Logistic regression ties with SVM on development macro F1; the predefined order resolves the tie. The selected classifier correctly identifies 27 of 30 held-out observations. Two clusters maximize the examined silhouette scores; the three-cluster example is educational. The reserved split has already been examined, and the public historical dataset is small: these results do not establish external generalization. Model probabilities are not independently calibrated.

<details>
<summary><strong>Limitations and next steps</strong></summary>

Small historical dataset; the reserved test split has already been inspected and is not independent external validation. Probabilities are not independently calibrated.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

[Notebook](./iris_species_classification.ipynb) · [Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/iris_species_classification/reports/index.html)

| Resource | Purpose |
|---|---|
| [Notebook](./iris_species_classification.ipynb) | Executed analysis and saved outputs |
| [Chart preparation](./prepare_charts.py) | Checks and isolated reproduction |
| [Tests](./tests/) | Evidence, chart and browser validation |
| [Requirements](./requirements.txt) | Reference environment versions |

<a id="contents"></a>

<details>
<summary><strong>Project tree</strong></summary>

```text
iris_species_classification/
├── README.md
├── README.pt-BR.md
├── content/
│   ├── charts/
│   │   ├── cluster_evaluation.json
│   │   ├── cluster_projection.json
│   │   ├── confusion_matrix.json
│   │   ├── correlation_matrix.json
│   │   ├── decision_boundaries.json
│   │   ├── decision_tree.json
│   │   ├── feature_boxplots.json
│   │   ├── feature_distributions.json
│   │   ├── knn_validation.json
│   │   ├── model_comparison.json
│   │   ├── pairplot.json
│   │   ├── pca_explained_variance.json
│   │   ├── pca_projection_2d.json
│   │   ├── pca_projection_3d.json
│   │   └── petal_scatter.json
│   ├── inference_model.json
│   ├── interactive_lab.css
│   ├── interactive_lab.js
│   └── project_content.html
├── iris_species_classification.ipynb
├── outputs/
│   ├── figures/
│   │   ├── cluster_evaluation.png
│   │   ├── cluster_projection.png
│   │   ├── confusion_matrix.png
│   │   ├── correlation_matrix.png
│   │   ├── decision_boundaries.png
│   │   ├── decision_tree.png
│   │   ├── feature_boxplots.png
│   │   ├── feature_distributions.png
│   │   ├── knn_validation.png
│   │   ├── model_comparison.png
│   │   ├── pairplot.png
│   │   ├── pca_explained_variance.png
│   │   ├── pca_projection_2d.png
│   │   ├── pca_projection_3d.png
│   │   └── petal_scatter.png
│   └── tables/
│       ├── class_distribution.csv
│       ├── classification_report.csv
│       ├── cluster_evaluation.csv
│       ├── cluster_species_comparison.csv
│       ├── confusion_matrix.csv
│       ├── correlation_matrix.csv
│       ├── cross_validation_results.csv
│       ├── data_quality.csv
│       ├── descriptive_statistics.csv
│       ├── holdout_metrics.csv
│       ├── knn_validation.csv
│       ├── pca_explained_variance.csv
│       └── statistics_by_species.csv
├── prepare_charts.py
├── project.json
├── requirements.txt
├── tests/
│   ├── test_chart_specs.py
│   ├── test_saved_evidence.py
│   └── test_web.py
└── translations.json
```

</details>

The Interactive Lab runs the frozen logistic regression entirely in the browser. Its StandardScaler and multinomial coefficients are exported from the training-only refit; model probability estimates are not independently calibrated.

The report uses the canonical EP builder and the shared Plotly adapter. The notebook is responsible for analytical exports; the report does not train models.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

**Scientific visualization.** The notebook and web report share a Plotly producer. Saved interactive outputs are generated from authenticated analytical evidence, without new training or benchmark trials. Historical PNGs, where present, remain unchanged. Set `EP_BRAND_ROOT` to the corresponding local checkout; retain the shared `learning_labs/plotly_notebook.py` helper and project translation dictionary. `PLOTLY_CHART_OUTPUT` optionally exports a new external chart candidate. Full scientific reproduction remains a separate intentional operation.

Use an existing compatible Python environment or provision one intentionally from `requirements.txt`. Copy the project to an isolated directory outside Git repositories. Set `EP_BRAND_ROOT` to the matching local EP checkout and retain the shared notebook helper. Open the notebook from the isolated project directory and choose **Restart Kernel → Run All Cells**. No dataset download is required.

The recorded execution uses Python 3.14.4. Library versions are listed in `requirements.txt`. Recomputing exports deliberately writes to `outputs/` in the isolated copy. The builder is a separate validation step; do not publish without release approval.

From the project root with a compatible environment active and `EP_BRAND_ROOT` configured, deliberately reproduce the analysis (including training) in a new directory outside Git:

```bash
python -B prepare_charts.py --reproduce --output "$HOME/iris-reproduction"
```

Compare results before replacing any versioned file. The script does not modify saved specifications. For the website, follow the [builder contract](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/builder.md).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

The local reproduction compares group-aware partition indices, five folds, model selection, metrics, confusion matrix, PCA variance and clustering scores against the validated scientific evidence. Static figures use the pinned light profile. The public report uses the global theme and language services. Integrated browser and publication acceptance are separate gates.

The following checks do not execute the notebook or fit models:

```bash
python -B tests/test_saved_evidence.py
python -B prepare_charts.py --check
python -B tests/test_web.py
```

The web test requires an existing Playwright and Chromium environment. To test the integrated UI, serve the built site locally and pass `--url` with the report URL. The chart check compares tabular bindings and structure; it does not independently reconstruct every geometry without re-execution.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- Fisher, R. A. (1988). [Iris](https://doi.org/10.24432/C56C76) [Dataset]. UCI Machine Learning Repository.
- [scikit-learn: load_iris](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) and [common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).
- [Machine Learning Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Original executable code: MIT; original editorial material: CC BY-NC 4.0, where the author holds the necessary rights. Third-party materials retain their terms. The original UCI dataset is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); this analysis uses the bundled scikit-learn variant. EP identity assets follow the [brand identity terms](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#brand-identity).

| License | Scope |
|:---:|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#mit) | Original code |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#cc-by-nc-4-0) | Original editorial content |
| [![CC BY 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_4_0_data.svg)](https://creativecommons.org/licenses/by/4.0/) | Original UCI dataset |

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
