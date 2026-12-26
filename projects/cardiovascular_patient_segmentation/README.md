<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Cardiovascular Patient Segmentation

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Exploratory segmentation of historical cardiovascular cohorts using mixed-type clustering, missing-data sensitivity analysis and resampling-based stability assessment.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/cardiovascular_patient_segmentation/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

---

<a id="data-sources"></a>

### Data Sources

The study uses the [Heart Disease dataset](https://archive.ics.uci.edu/dataset/45/heart+disease), published by Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989) through the UCI Machine Learning Repository ([DOI: 10.24432/C52P4X](https://doi.org/10.24432/C52P4X)), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Historical cohorts include Cleveland (303), Hungary (294), Switzerland (123) and VA Long Beach (200), totaling 920 records, 13 predictors and 1,932 missing cells.

Multicenter scenario A retains 920 records, eight features and 234 missing cells; conservative scenario B retains 920 records, four features and two missing cells; scenario C is restricted to Cleveland, with 303 records, 13 features and six missing cells. Individual data remain private under the [shared acquisition contract](../../data_acquisition/contract.md).

> [!CAUTION]
> Coverage varies by center and pooled ordinal severity is not comparable because of the Hungary discrepancy. This study explores similarity, not diagnosis, population screening or future risk.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

The analysis compares clustering methods for mixed-type data. The adjusted Rand index (ARI) measures agreement between partitions corrected for chance; silhouette measures cluster cohesion and separation.

Gower dissimilarity supports numerical and categorical attributes. K-Medoids represents clusters by observed records; average linkage builds a hierarchy of clusters. K-Means provides a Euclidean reference, while DBSCAN explores dense regions and noise.

<details>
<summary><strong>Clustering and stability protocol</strong></summary>

1. Harmonize four centers; preserve provenance, missingness and duplicates. Exclude center, identifiers and outcome from fitting.
2. Select attributes by minimum per-center coverage (70% / 90%) or Cleveland reference.
3. Compare mixed-type Gower K-Medoids and average linkage, Euclidean K-Means with fit-local imputation/scaling/one-hot, and nine DBSCAN radius policies. Require at least three jointly observed nonconstant features for Gower.
4. Evaluate k=2–6, ten seeded starts for stochastic methods, 30 approximately 80% center-stratified group subsamples with refitted preprocessing; shared A/B draws.
5. Select only A K-Medoids with convergence, positive silhouette, smallest cluster ≥5%, 30 valid ARIs and median ARI ≥0.60; maximize silhouette then stability then smaller k. Characterize outcome and center only after selection.

</details>

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for environment instructions.

---

<a id="results"></a>

### Results and Interpretation

Only k = 2 and k = 5 were eligible. The selected solution is in bold.

| k | Gower silhouette | Median ARI |
| --- | ---: | ---: |
| 2 | 0.294050 | 0.683653 |
| 3 | 0.245455 | 0.589122 |
| 4 | 0.283949 | 0.248636 |
| **5** | **0.296362** | **0.634921** |
| 6 | 0.300536 | 0.585397 |

The selected five-cluster solution converged; the smallest group contains 128/920 records (13.91%). Two clusters also qualify; the silhouette difference is small and does not establish superiority. For k=5, ARI ranges from 0.227400 to 1.000000 (Q1 0.555415, Q3 0.719545).

Age is the median. The last column gives the observed positive fraction for each cluster.

| ID (n) | Age | Positive (%) |
| --- | ---: | ---: |
| 1 (276) | 54 | 80.43% |
| 2 (218) | 49 | 28.90% |
| 3 (128) | 58 | 75.00% |
| 4 (142) | 58 | 76.76% |
| 5 (156) | 52.5 | 12.18% |

Cramér’s V: center 0.3774; observed binary outcome 0.5672. These are descriptive associations, not individual risks or causal effects. Sensitivity ARI: B 0.7020; C 0.2356; complete cases 0.2740; pooled imputation 0.2532; duplicate collapse 0.5592. Leave-one-center-out agreement with the pooled reference on held-out rows: Cleveland 0.3025, Hungary 0.3748, Switzerland 0.8822, VA Long Beach 0.1070.

Agreement varies substantially with coverage, missing-data treatment and the held-out center. The five-cluster selection satisfies the protocol but does not establish five natural or clinically validated groups.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./cardiovascular_patient_segmentation.ipynb) | Mixed-type clustering and stability assessment |
| [Outputs](./outputs/tables/) | Six analytical tables |
| [Chart specs](./outputs/figures/) | 9 native English JSON figures and Portuguese translations |
| [Data prep](./prepare_data.py) | Source validation and transformation |
| [Analytical code](./cardio_analysis.py) · [Public view](./public_outputs.py) | Clustering and privacy-preserving export |
| [Tests](./tests/) | Saved-evidence validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/project_content.html) | Bilingual report contracts and content |

<a id="contents"></a>

<details>
<summary><strong>Project Structure</strong></summary>

```text
cardiovascular_patient_segmentation/
├── cardio_analysis.py
├── cardiovascular_patient_segmentation.ipynb
├── content/
├── outputs/
│   ├── figures/
│   └── tables/
├── prepare_data.py
├── project.json
├── public_outputs.py
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Visualization and integration specifications</strong></summary>

Nine Plotly figures and six tables are retained; four figures are mounted in the report. [public_outputs.py](./public_outputs.py) derives the minimized public view from private saved evidence without refitting.

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Clustering | [scikit-learn](https://scikit-learn.org/stable/modules/clustering.html) |
| Scientific Colour Maps | [Official website](https://www.fabiocrameri.ch/colourmaps/) |
| Machine Learning | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Experimental Methodology | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Data Preparation and Pipelines | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validation and Optimization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| K-Means and Hierarchical Clustering | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/15_kmeans_hierarquico.pdf) |
| DBSCAN and Clustering Evaluation | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/16_dbscan_avaliacao.pdf) |
| Interpretability and Reproducibility | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

The Knowledge Base technical guides are in Portuguese.

---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project’s directory. From the repository root, enter the project directory:

```bash
cd projects/cardiovascular_patient_segmentation
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab cardiovascular_patient_segmentation.ipynb
```

Select the kernel corresponding to the isolated environment and verify `sys.executable`. Inspect saved outputs without executing the notebook in the repository.

#### 3. Prepare a private rerun

Use an isolated copy outside Git and the original verified private derived files. A fresh acquisition may produce different provenance; exact end-to-end reproduction with a new snapshot is not certified. See [prepare_data.py](./prepare_data.py). Do not publish the private export.

<details>
<summary><strong>Historical execution provenance and input verification</strong></summary>

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export CARDIO_DERIVED_ROOT=/path/to/verified/private/derived-version
export CARDIO_OUTPUT_ROOT=/path/to/new/private/export
export CARDIO_PYTHON="$(command -v python)"
```

```bash
python -B public_outputs.py /path/to/private/export /path/to/new/external/view
```

The notebook verifies hashes and sizes of `features.csv`, `observations.csv`, `provenance.json` and `quality.json` under `CARDIO_DERIVED_ROOT`. The output directory must be new, outside the project and outside any Git checkout; the kernel must match `CARDIO_PYTHON`. Run the isolated copy only after these checks. The public export command above uses previously generated private evidence without refitting. Do not bypass integrity guards.

</details>

---

<a id="validation"></a>

### Testing and Validation

See the [validation results, recorded environments and limitations](../../VALIDATION.md#cardiovascular-patient-segmentation).

<details>
<summary><strong>Recorded Environment</strong></summary>

Recorded reference interpreter: Python 3.14.4. Declared versions are listed in [`requirements.txt`](./requirements.txt). Subsequent clean installation: Linux x86-64, CPython 3.14.4, pip 26.2 and all 12 declared dependencies, including JupyterLab 4.6.6. Declared versions are not a complete list of transitive dependencies.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

- Portfolio: `e6d66e6235b117418101cea974e7f261a12ae5cb`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- UCI ZIP SHA-256: `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc`
- Original executed notebook SHA-256: `0d38f68f81546f44654a983391f08557f420d4236567630a929d3fd8f4ef2cdf`

Historical evidence includes 12 code cells and 38/38 reconciled artifact hashes. See the institutional record for execution provenance and limitations.

**Clean environment validation.** Binary-only installation and `pip check` passed. The saved-evidence test verified 78 metrics, 2,159 valid ARIs, selection, five cluster summaries, nine chart arrays, six tables and notebook structure without refitting. No new full notebook execution was performed.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

> [!CAUTION]
> Potentially nonmetric pairwise Gower, dependent resamples, heuristic thresholds, local medoid optimization, and no external or clinical validation. One C DBSCAN ARI was undefined. Sex-exclusion sensitivity was blocked by the overlap guard. The private PCA plot retained only 226/920 records (24.57%); it is omitted along with fine cluster-by-center and profile tables to avoid misleading coverage and small-cell disclosure. No individual-level predictions or patient data are released.

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../../LICENSE.md#mit), and the original editorial content under [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0), within the scope of the author’s rights.

Third-party materials remain subject to their respective licensing terms. See the [License](../../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../../SECURITY.md#english).
