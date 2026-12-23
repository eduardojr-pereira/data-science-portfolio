<div align="center">

# Breast Cancer Classification

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Retrospective Diagnostic Classification and Nested Validation*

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

---

<a id="resources"></a>

### Project Resources

[Interactive report](https://eduardojr-pereira.github.io/data-science-portfolio/projects/breast_cancer_classification/reports/index.html) · [Notebook](./breast_cancer_classification.ipynb) · [Tables](./outputs/tables/) · [Plotly charts](./outputs/figures/)

The notebook produces native Plotly figures; [prepare_data.py](./prepare_data.py) validates the source and prepares the data. The report consumes the public figures and corresponding Portuguese translations.

<a id="contents"></a>

<details>
<summary><strong>Project tree</strong></summary>

```text
breast_cancer_classification/
├── breast_cancer_classification.ipynb
├── content/
│   └── project_content.html
├── outputs/
│   ├── figures/
│   │   ├── calibration_curves.json
│   │   ├── class_distribution.json
│   │   ├── fold_comparison.json
│   │   ├── permutation_importance.json
│   │   ├── precision_recall_curves.json
│   │   ├── pt-BR/
│   │   │   ├── calibration_curves.json
│   │   │   ├── class_distribution.json
│   │   │   ├── fold_comparison.json
│   │   │   ├── permutation_importance.json
│   │   │   ├── precision_recall_curves.json
│   │   │   ├── roc_curves.json
│   │   │   └── selected_confusion.json
│   │   ├── roc_curves.json
│   │   └── selected_confusion.json
│   └── tables/
│       ├── calibration_bins.csv
│       ├── class_distribution.csv
│       ├── confusion_matrix.csv
│       ├── feature_summary.csv
│       ├── fold_metrics.csv
│       ├── inner_selection.csv
│       ├── metrics.csv
│       └── permutation_importance.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

---

<a id="installation"></a>

### Setup and Installation

Use a compatible environment with [requirements.txt](./requirements.txt). Python 3.14.4 and the NumPy, pandas, scikit-learn, Plotly, nbformat, nbclient, IPython and ipykernel versions are recorded; the supporting jupyter-client pin was matched in the recorded local environment. This is not a clean-install certification. Full reproduction is deliberate and includes fitting: copy the project outside Git, use the corresponding Portfolio checkout, set the variables below and run all cells from the isolated copy. The private data must already be prepared; the notebook does not download them. The destination must be new and outside Git.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export WDBC_DATA_ROOT="$HOME/.local/share/data-science-portfolio"
export WDBC_OUTPUT_ROOT=/path/to/new/external/output
```

Execution revisions:

- Portfolio: `d68587c35bada410bd4beac05c471c2ff017dbff`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- Derived version: `1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18`
- `analytical.csv` SHA-256: `7c351d3266a59443aacecf4a9b372ed31ed29a24a8b68de2cd0e20f15feb07f6`
- `provenance.json` SHA-256: `65f4179668918c9fc1b53ac579ec720660d08923717d924511bdcf922ecc033a`

The notebook verifies both files under `$WDBC_DATA_ROOT/derived/breast_cancer_classification/1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18/`. The execution revisions above identify the historical scientific run, not the later publication commit. Raw data, analytical input, individual predictions, fold membership and original provenance are retained privately rather than included in the public repository.

#### Preparing and verifying the analytical input

Acquire the official [wdbc.data](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data) and [wdbc.names](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.names) separately, under the [shared acquisition contract](../../data_acquisition/contract.md). Use a trusted private directory outside Git and the public build, and verify the observed source digests below; these are recorded snapshot hashes, not checksums supplied by UCI. From the isolated project directory containing `prepare_data.py`, substitute your existing local source paths and run the following offline check. It reconstructs and verifies the analytical CSV in memory without fitting models or writing files.

```bash
python -B - /path/to/wdbc.data /path/to/wdbc.names <<'PY'
import sys
from hashlib import sha256
from pathlib import Path
from prepare_data import validate

raw, names = (Path(p).read_bytes() for p in sys.argv[1:])
assert sha256(raw).hexdigest() == 'd606af411f3e5be8a317a5a8b652b425aaf0ff38ca683d5327ffff94c3695f4a'
assert sha256(names).hexdigest() == '840e04e3f20f8a5b326892f3b9cbc01c4cd6f7e6c597630b701ef6c0ac79f5ef'
analytical, quality = validate(raw, names)
assert sha256(analytical).hexdigest() == '7c351d3266a59443aacecf4a9b372ed31ed29a24a8b68de2cd0e20f15feb07f6'
print(quality)
PY
```

For an exact rerun of the preserved notebook, the original verified `analytical.csv` and `provenance.json` must already be present at the derived path above. A newly generated provenance receipt may differ in timestamps and local paths; it must not be presented as the original or used to bypass the notebook's hash guard. Independent readers can verify the analytical transformation and inspect the saved outputs using the public code and official source files; an exact end-to-end rerun with newly acquired provenance is not provided by this release. Do not run acquisition automatically as part of the notebook or site build.

---

<a id="validation"></a>

[Validation records](../../VALIDATION.md#breast-cancer-classification).

---

<a id="references"></a>

### References

- Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). [Breast Cancer Wisconsin (Diagnostic)](https://doi.org/10.24432/C5DW2B) [Dataset]. UCI Machine Learning Repository.
- [UCI dataset 17](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic).
- [scikit-learn: nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).

---

<a id="license"></a>

### License

Original code and editorial content follow the Portfolio institutional licenses within the scope of the author’s rights: MIT and CC BY-NC 4.0. The original WDBC dataset is [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution appears in References. Third-party materials retain their terms.

[Portfolio licenses](../../README.md#license)
