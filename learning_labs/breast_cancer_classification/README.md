<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Breast Cancer Classification

*Retrospective Diagnostic Classification and Nested Validation*

</div>

<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Interpretation](#results) · [Project Resources](#resources) · [Setup and Installation](#installation) · [Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This Learning Lab examines cell-nucleus measurements from digitized fine-needle aspirate images in the historical WDBC dataset. It compares binary classifiers and evaluates discrimination, calibration and errors. It is not population screening, future-risk prediction or a clinical tool.

| Indicator | Value |
|---|---:|
| Observations | 569 |
| Predictors | 30 |
| Benign / malignant | 357 / 212 |
| Outer / inner folds | 5 / 4 |
| Charts / tables | 7 / 8 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. Check hashes, dimensions, nonfinite values and duplicate profiles; exclude the identifier.
2. Prespecify all 30 features, seed 42 and threshold 0.5.
3. Compare a prior-only Dummy, logistic regression (C: 0.1, 1, 10), RBF SVM (C: 0.5, 2, 8; gamma: scale or 0.01), and random forest (120 trees, depth 4 or unlimited, minimum leaf size 1 or 5).
4. Select hyperparameters and family by mean AP in four inner folds within each outer fold; exclude Dummy from family selection. Fit scaling within training partitions and calibrate SVM by sigmoid in three folds within each fit.
5. Evaluate five outer folds, OOF probabilities, ten calibration bins and outer-test permutation importance for interpretation only.

<a id="technologies"></a>

#### Technologies

| Technology | Purpose |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Execution |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) | Tables |
| ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Numerical processing |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Models and validation |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Shared scientific visualization |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Interpretation

| Procedure | Mean outer AP | OOF AP | OOF ROC-AUC | OOF accuracy | OOF Brier |
|---|---:|---:|---:|---:|---:|
| Dummy | 0.372582 | 0.370324 | 0.495494 | 0.627417 | 0.233774 |
| Logistic regression | 0.995290 | 0.993783 | 0.995032 | 0.973638 | 0.023117 |
| SVM | 0.994465 | 0.994018 | 0.995283 | 0.975395 | 0.022094 |
| Random forest | 0.987552 | 0.985274 | 0.987613 | 0.952548 | 0.034693 |
| Inner-selected procedure | 0.994465 | 0.994018 | 0.995283 | 0.975395 | 0.022094 |

SVM was internally selected in all five outer folds. At the fixed threshold there were 353 true negatives, 4 false positives, 10 false negatives and 202 true positives; sensitivity 0.952830 and specificity 0.988796. Logistic regression had slightly higher mean outer AP. No statistical superiority is established. AP differs from trapezoidal precision–recall AUC; standard deviation across dependent folds is not a confidence interval.

<details>
<summary><strong>Limitations</strong></summary>

Single historical dataset; no external holdout, prospective clinical validation, causal inference or deployment model. Permutation importance is sensitive to correlated features. OOF curves combine fold-specific estimators. The threshold is not recommended for clinical decisions.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

[Notebook](./breast_cancer_classification.ipynb) · [Tables](./outputs/tables/) · [Plotly charts](./content/charts/)

The [prepare_charts.py](./prepare_charts.py) producer is shared by the notebook and report specifications; [prepare_data.py](./prepare_data.py) validates the source and prepares the data. The integrated report reuses these specifications through the canonical Builder; publication requires separate approval.

<a id="contents"></a>

<details>
<summary><strong>Project tree</strong></summary>

```text
breast_cancer_classification/
├── README.md
├── README.pt-BR.md
├── breast_cancer_classification.ipynb
├── content/
│   ├── charts/
│   │   ├── calibration_curves.json
│   │   ├── class_distribution.json
│   │   ├── fold_comparison.json
│   │   ├── permutation_importance.json
│   │   ├── precision_recall_curves.json
│   │   ├── roc_curves.json
│   │   └── selected_confusion.json
│   └── project_content.html
├── outputs/
│   └── tables/
│       ├── calibration_bins.csv
│       ├── class_distribution.csv
│       ├── confusion_matrix.csv
│       ├── feature_summary.csv
│       ├── fold_metrics.csv
│       ├── inner_selection.csv
│       ├── metrics.csv
│       └── permutation_importance.csv
├── prepare_charts.py
├── prepare_data.py
├── project.json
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

Use a compatible environment with [requirements.txt](./requirements.txt). Python 3.14.4 and the NumPy, pandas, scikit-learn, Plotly, nbformat, nbclient, IPython and ipykernel versions are recorded; the three supporting pins are canonical infrastructure references, matched in the recorded local environment. This is not a clean-install certification. Full reproduction is deliberate and includes fitting: copy the project outside Git, use the corresponding Portfolio and EP checkouts, set the variables below and run all cells from the isolated copy. The private data must already be prepared; the notebook does not download them. The destination must be new and outside Git.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export EP_BRAND_ROOT=/path/to/ep-brand-assets
export WDBC_DATA_ROOT="$HOME/.local/share/data-science-portfolio"
export WDBC_OUTPUT_ROOT=/path/to/new/external/output
```

Execution revisions:

- Portfolio: `d68587c35bada410bd4beac05c471c2ff017dbff`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- Derived version: `1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18`
- `analytical.csv` SHA-256: `7c351d3266a59443aacecf4a9b372ed31ed29a24a8b68de2cd0e20f15feb07f6`
- `provenance.json` SHA-256: `65f4179668918c9fc1b53ac579ec720660d08923717d924511bdcf922ecc033a`

The notebook checks these hashes. Original acquisition and preparation were separate via the snapshot foundation and adapter, using official `wdbc.data` and `wdbc.names`; do not acquire automatically. Raw data, analytical input, individual predictions and fold membership are not included in this candidate.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

Original execution on 2026-12-09: 10 code cells, 2,845 OOF predictions, 25 fold evaluation records, seven figures and 28 locale/theme combinations. Independent reconciliation of saved artifacts checked 25 partitions, 550 metric/count values and 41 calibration bins without refitting models. G02 accepted with limitations. This notebook copy preserves all sources, numerical results, figures and execution counts. The 375 identical SVC FutureWarnings in scikit-learn 1.9.1 were condensed into one editorial warning with the count and local path removed. The private original was preserved. The announced removal of the probability parameter in 1.11 requires future compatibility validation; training code was not changed. No integrated report visual test or additional full reproduction was performed.

Saved-evidence test, without fitting or network access:

```bash
python -B tests/test_saved_evidence.py
```

Original executed notebook hash (private): `916dfc5604d306bc1dd0e6067153b1c55a8affffc466b8c997ef7dd3da306051`.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). [Breast Cancer Wisconsin (Diagnostic)](https://doi.org/10.24432/C5DW2B) [Dataset]. UCI Machine Learning Repository.
- [UCI dataset 17](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic).
- [scikit-learn: nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Original code and editorial content follow the Portfolio institutional licenses within the scope of the author’s rights: MIT and CC BY-NC 4.0. The original WDBC dataset is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution appears in References. Third-party materials retain their terms.

[Portfolio licenses](../../README.md#license)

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
