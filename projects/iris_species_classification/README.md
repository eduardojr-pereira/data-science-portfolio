<a id="readme-top"></a>

<div align="center">

# Iris Species Classification

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*An introduction to data science and machine learning*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="overview"></a>

<a id="data-sources"></a>

### Data Sources

The lab uses the Iris variant bundled with [scikit-learn (`load_iris`)](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html). The original dataset reference is Fisher, R. A. (1988), [Iris](https://doi.org/10.24432/C56C76), UCI Machine Learning Repository, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The analysis uses the bundled variant, not a fresh UCI acquisition. It contains 150 observations, 149 distinct profiles and three species, with four sepal and petal measurements. The notebook integrates exploration, classification, PCA, clustering and guided exercises.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

1. Verify dimensions, missing values and identical feature profiles.
2. Group repeated profiles before the stratified split and five development folds.
3. Explore the training observations; fit preprocessing inside folds.
4. Compare seven supervised classifiers using mean macro F1, with fixed tie-breaking.
5. Refit the selected model on the 120 development observations and evaluate it on the 30 reserved observations.
6. Fit PCA and K-Means on training observations only.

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
| Web Interface | [JavaScript](https://developer.mozilla.org/docs/Web/JavaScript), [HTML](https://developer.mozilla.org/docs/Web/HTML), [CSS](https://developer.mozilla.org/docs/Web/CSS) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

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
| Variance explained by the first two PCA components | 95.9895% |
| Highest silhouette score | 0.570962 (K=2) |

Logistic regression ties with SVM on development macro F1; the predefined order resolves the tie. The selected classifier correctly identifies 27 of 30 held-out observations. Two clusters maximize the examined silhouette scores; the three-cluster example is educational.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./iris_species_classification.ipynb) | Analysis and guided exercises |
| [Outputs](./outputs/tables/) | 13 analytical tables |
| [Chart specifications](./outputs/figures/) | 15 native figures and translations |
| [Tests](./tests/) | Evidence, chart and browser validation |
| [Interactive Lab](./content/) | Browser inference and content |
| [Metadata](./project.json) · [Translations](./translations.json) | Report contracts and translations |

<a id="contents"></a>

<details>
<summary><strong>Project Structure</strong></summary>

```text
iris_species_classification/
├── content/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── iris_species_classification.ipynb
├── project.json
├── translations.json
├── requirements.txt
├── README.md
└── README.pt-BR.md
```

</details>

The Interactive Lab runs the frozen logistic regression entirely in the browser. Its StandardScaler and multinomial coefficients are exported from the training-only refit; model probability estimates are not independently calibrated.

The report uses the canonical EP builder and the shared Plotly adapter. The notebook is responsible for analytical exports; the report does not train models.

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Common pitfalls | [scikit-learn](https://scikit-learn.org/stable/common_pitfalls.html) |
| Scientific Colour Maps | [Official website](https://www.fabiocrameri.ch/colourmaps/) |
| Machine Learning | [Knowledge Base — Area 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Logistic Regression | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Support Vector Machines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/08_svm.pdf) |
| Trees and Ensembles | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Classifier Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| K-Means and Hierarchical Clustering | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/15_kmeans_hierarquico.pdf) |
| DBSCAN and Clustering Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/16_dbscan_avaliacao.pdf) |
| Interpretability and Reproducibility | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

The Knowledge Base technical guides are in Portuguese.

---

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory. From the repository root, enter the project directory:

```bash
cd projects/iris_species_classification
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab iris_species_classification.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`.

#### 3. Isolated scientific reproduction

The notebook independently produces native English Plotly figures from its analytical inputs in an isolated project directory. The report consumes those figures and the corresponding Brazilian Portuguese translations. Historical PNGs are retained in the original evidence archive, not used as inputs. No Design System checkout is required to run the notebook.

Use a compatible existing environment or deliberately provision one from `requirements.txt`. Copy the project outside Git, open the notebook from that isolated project directory and choose **Restart Kernel → Run All Cells**. No dataset download is required.

The recorded execution uses Python 3.14.4. Library versions are listed in `requirements.txt`. Recomputing exports deliberately writes to `outputs/` in the isolated copy. The builder is a separate validation step; do not publish without release approval.

Compare results before replacing any versioned file. For the website, follow the [builder contract](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md).

---

<a id="validation"></a>

### Testing and Validation

[Validation records](../../VALIDATION.md#iris-species-classification).

> [!CAUTION]
> The historical dataset is small and the reserved test split has already been examined; it is not independent external validation. Probabilities are not independently calibrated.

<details>
<summary><strong>Recorded Environment</strong></summary>

Historical execution used Python 3.14.4. The nine original versions were preserved and JupyterLab 4.6.6 added. Clean installation on Linux with Python 3.14.4 and pip 26.2 passed for all ten declared dependencies, with no conflicts reported by `pip check`.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical regeneration: 23 cells. In this revision, three evidence tests and five chart tests passed without refitting. The contract declares eight figures mounted in the report and 15 retained scientific figures per language; the integrated interface was not revalidated.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
python -B tests/test_chart_specs.py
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
