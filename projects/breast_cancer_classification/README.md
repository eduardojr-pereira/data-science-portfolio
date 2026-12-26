<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Breast Cancer Classification

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Retrospective analysis of breast cancer diagnostic classification using cell-nucleus measurements, supervised learning, nested cross-validation and probability calibration.*

</div>


<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/breast_cancer_classification/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="data-sources"></a>

### Data Sources

The study uses the [Breast Cancer Wisconsin (Diagnostic) dataset (WDBC)](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic), published by Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993) through the UCI Machine Learning Repository ([DOI: 10.24432/C5DW2B](https://doi.org/10.24432/C5DW2B)). It contains 569 observations, including 357 benign and 212 malignant cases, and 30 predictors derived from cell-nucleus measurements in digitized fine-needle aspirate images.

The official source files are [`wdbc.data`](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data) and [`wdbc.names`](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.names). The dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Raw data, analytical inputs, individual predictions, fold membership and original provenance are retained privately under the [shared acquisition contract](../../data_acquisition/contract.md).

> [!CAUTION]
> This single historical dataset supports retrospective diagnostic classification, not population screening or future-risk prediction.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

The analysis compares binary classifiers in terms of discrimination, calibration and classification errors. Source integrity and feature preparation precede nested cross-validation. Hyperparameter and model-family selection occur exclusively within the inner folds, while the outer folds estimate performance on observations excluded from fitting.

<details>
<summary><strong>Nested validation protocol</strong></summary>

1. Source hashes, dimensions, nonfinite values and duplicate profiles were checked; the identifier was excluded.
2. All 30 features, seed 42 and threshold 0.5 were prespecified.
3. The comparison included a prior-only Dummy, logistic regression (C: 0.1, 1, 10), support vector machine (SVM) with a radial basis function (RBF) kernel (C: 0.5, 2, 8; gamma: scale or 0.01), and random forest (120 trees, depth 4 or unlimited, minimum leaf size 1 or 5).
4. Hyperparameters and model family were selected by mean average precision (AP) in four inner folds within each outer fold; Dummy was excluded from family selection. Scaling was fitted within training partitions, and SVM was calibrated by sigmoid in three folds within each fit.
5. Evaluation used five outer folds, out-of-fold (OOF) probabilities, ten calibration bins and outer-test permutation importance for interpretation only.

</details>

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

---

<a id="results"></a>

### Results and Interpretation

Logistic = logistic regression. Forest = random forest. Selected = procedure selected in the inner loop.

| Method | Mean outer AP | OOF AP |
| --- | ---: | ---: |
| Dummy | 0.372582 | 0.370324 |
| Logistic | 0.995290 | 0.993783 |
| SVM | 0.994465 | 0.994018 |
| Forest | 0.987552 | 0.985274 |
| Selected | 0.994465 | 0.994018 |

| Method | OOF ROC AUC | OOF accuracy |
| --- | ---: | ---: |
| Dummy | 0.495494 | 0.627417 |
| Logistic | 0.995032 | 0.973638 |
| SVM | 0.995283 | 0.975395 |
| Forest | 0.987613 | 0.952548 |
| Selected | 0.995283 | 0.975395 |

| Method | OOF Brier |
| --- | ---: |
| Dummy | 0.233774 |
| Logistic | 0.023117 |
| SVM | 0.022094 |
| Forest | 0.034693 |
| Selected | 0.022094 |

SVM was internally selected in all five outer folds. At the fixed threshold there were 353 true negatives, 4 false positives, 10 false negatives and 202 true positives; sensitivity 0.952830 and specificity 0.988796. Logistic regression had slightly higher mean outer AP. No statistical superiority is established. AP differs from trapezoidal precision–recall AUC; standard deviation across dependent folds is not a confidence interval.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./breast_cancer_classification.ipynb) | Diagnostic classification and probability calibration |
| [Outputs](./outputs/tables/) | Eight analytical tables |
| [Chart specifications](./outputs/figures/) | 7 native English JSON figures and Portuguese translations |
| [Data preparation](./prepare_data.py) | Source validation and transformation |
| [Tests](./tests/) | Saved-evidence validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<a id="contents"></a>

<details>
<summary><strong>Project Structure</strong></summary>

```text
breast_cancer_classification/
├── breast_cancer_classification.ipynb
├── content/
├── outputs/
│   ├── figures/
│   └── tables/
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Visualization and integration specifications</strong></summary>

The bilingual report integrates seven native Plotly figures and their Portuguese translations. Figures and analytical tables are retained as saved evidence; integration does not require model refitting. Publication contracts, bilingual labels and editorial content are maintained in the respective resources listed above.

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Nested cross-validation | [scikit-learn nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html) |
| Scientific Colour Maps | [Official website](https://www.fabiocrameri.ch/colourmaps/) |
| Machine Learning | [Knowledge Base — Area 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Logistic Regression | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Support Vector Machines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/08_svm.pdf) |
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
cd projects/breast_cancer_classification
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab breast_cancer_classification.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`. Inspect saved outputs without executing the notebook in the repository. Full execution requires a copy outside Git, the corresponding Portfolio checkout, verified private data and a new external output directory.

#### 3. Prepare and verify the analytical input

<details>
<summary><strong>Historical execution provenance and input verification</strong></summary>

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

The notebook verifies both files under `$WDBC_DATA_ROOT/derived/breast_cancer_classification/1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18/`. The execution revisions above identify the historical scientific run, not the later publication commit.

Acquire the two official files linked in [Data Sources](#data-sources), following the acquisition contract. Use a trusted private directory outside Git and the public build, and verify the observed source digests below; these are recorded snapshot hashes, not checksums supplied by UCI. From the isolated project directory containing `prepare_data.py`, substitute your existing local source paths and run the following offline check. It reconstructs and verifies the analytical CSV in memory without fitting models or writing files.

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

</details>

---

<a id="validation"></a>

### Testing and Validation

See the [validation results, recorded environments and limitations](../../VALIDATION.md#breast-cancer-classification). Technical details and reproduction procedures remain below.

<details>
<summary><strong>Recorded Environment</strong></summary>

**Historical execution:** Python 3.14.4; NumPy 2.5.4; pandas 3.1.1; scikit-learn 1.9.1; Plotly 7.1.0; nbformat 5.11.1; nbclient 0.11.0; IPython 9.18.1; ipykernel 7.4.0.

**Local reference environment:** jupyter-client 8.10.0.

**Subsequent clean installation:** CPython 3.14.4, pip 26.2 and all ten declared dependencies, including JupyterLab 4.6.6. These versions are not a complete list of transitive dependencies.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

**Execution provenance.** The recorded Plotly regeneration executed 10 code cells in an isolated full notebook run. The distributed notebook preserves its pre-regeneration output and execution-metadata state, including missing counters where applicable; it is not a complete transcript of that later run. Figures were regenerated separately.

**Original execution.** On 2026-12-09: 10 code cells, 2,845 OOF predictions, 25 fold evaluation records, seven figures and 28 locale/theme combinations.

**Evidence reconciliation.** Independent reconciliation of saved artifacts checked 25 partitions, 550 metric/count values and 41 calibration bins without refitting models. The analytical acceptance was limited to these checks. The published notebook preserves all sources, numerical results, figures and execution counts.

**Compatibility warning.** The 375 identical SVC `FutureWarning` messages in scikit-learn 1.9.1 were condensed into one editorial warning retaining the count and removing the private local path. The original was preserved privately. The announced removal of the probability parameter in 1.11 requires a separate compatibility assessment and scientific revalidation; training code was not changed.

**Integration validation.** Integration validation covered seven figures across two languages, two themes and desktop/mobile Chromium viewports (56/56 presentations), without refitting. The complete published site passed the recorded HTTP 200, size and SHA-256 audit for 213/213 public files. These checks do not establish human visual acceptance, cross-browser compatibility, clinical validity, a clean installation or an independent full scientific reproduction.

**Clean environment validation.** A separate Linux virtual environment with CPython 3.14.4 and pip 26.2 installed all ten declared dependencies using binary distributions, including JupyterLab 4.6.6. All ten version and import checks passed, `pip check` reported no broken requirements, and both saved-evidence tests passed. The repository remained unchanged.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

From the project directory, verify dependencies and saved evidence without fitting models or accessing the network:

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

> [!CAUTION]
> No external holdout, prospective clinical validation, causal inference or deployment model is provided. Permutation importance is sensitive to correlated features; OOF curves combine fold-specific estimators. The threshold is not recommended for clinical decisions. Clean installation does not establish cross-platform compatibility, absence of vulnerabilities or independent full scientific reproduction.

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../../LICENSE.md#mit), and the original editorial content under [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0), within the scope of the author’s rights.

Third-party materials remain subject to their respective licensing terms. See the [License](../../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../../SECURITY.md#english).
