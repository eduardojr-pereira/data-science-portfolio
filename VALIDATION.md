<a id="english"></a>

<div align="center">

# Validation

<p align="center"><a href="#portugues">Ler em português</a></p>

*Recorded validation evidence, execution environments and project limitations.*

</div>

---

### Validation Scope

Nine projects and 12 notebooks. The project-specific historical records below were migrated from revision `2ab80213`; they do not represent a new execution. **Recorded** identifies historical claims carried forward from the source documentation, not independently authenticated results. **Not verified** identifies checks not established by the available evidence. Dates and revisions are retained where documented; otherwise they are unspecified.

Across the projects below, distributed notebooks preserve their pre-regeneration outputs and execution metadata, including missing counters where applicable; they are not complete transcripts of the later runs. Figures were regenerated separately. Project-specific execution scopes are stated in each record.

### Reference Environment

CI uses Python 3.14.4. See the project-specific environments below.

### Reproduction and Interpretation

See the [contribution guide](./CONTRIBUTING.md#setup).

> [!CAUTION]
> Execution, hashes and passing tests do not establish scientific validity or production readiness.

### Shared Infrastructure Validation

[CI](./.github/workflows/ci.yml) defines schema checks, isolated builds, saved-evidence tests, synthetic controls and source preservation. It uses an institutional environment separate from scientific installations (see the [contribution guide](./CONTRIBUTING.md#setup)); it does not execute notebooks, fit models or deploy. The [publication workflow](./.github/workflows/pages.yml) checks links and requires explicit publication authorization. Configuration alone does not establish a successful run.

#### Complementary CLA audit — Lot I local acceptance (2026-12-30)

The candidate removes two unused imports and an unreferenced local constant, consolidates shared saved-evidence assertions across nine test entry points, and removes duplicated and unreachable Hangman template branches. A targeted check compared all existing scientific test bodies (except the extracted helpers), 49 trace cases and 35 chart-contract cases against the baseline, including negative controls. Twenty-five synthetic Hangman tests passed. The shared test module remained available in a cone-mode sparse-checkout fixture; both localized Hangman template renders were byte-identical to the baseline with the verified Design System components and a controlled report context.

The preliminary checks used Python 3.13.5 and Jinja2 3.1.6 on a partial, blob-verified source copy. Subsequent isolated validation in the pinned Python 3.14.4 environment passed all nine complete suites for both the baseline and candidate, the absolute-path and sparse-checkout controls, and two complete-site builds with identical generated-file SHA-256 manifests (12 pages and 180 resource files per build). Source and scientific-file preservation checks passed. No scientific output was regenerated; no deployment or repository commit was performed. The locally accepted Lot I changes were applied under the controlled CLA-I.02 receipt; the cumulative validation record and the exact candidate file hashes were verified. Integration and publication remain separate.

#### Integrated site acceptance — 2026-12-30

Local acceptance of the isolated Landing and Design System candidate was consolidated from the complementary R2, R3 and R4 validation records. All 18 technical gates passed cumulatively; the recorded failures and their corrections remain part of the evidence.

| Verification | Result |
|---|---|
| Build and integrity | 12 HTML pages (Landing, nine reports and two legal pages); 180 resources; 193 generated files verified against the accepted hash manifest. |
| Technical validation | 18/18 accumulated gates: shared components and browser behavior, schemas, real reports and shared pages, snapshot and saved-evidence contracts, synthetic controls and the Hangman and Iris web tests. |
| Visual acceptance | 36/36 combinations approved by the owner: nine Landing sections in EN/PT-BR and Light/Dark, reviewed at desktop, tablet and mobile sizes. |
| Local environment | Python 3.14.4, Jinja2 3.1.6, Playwright 1.65.2, Node.js 26.15.0 and Chrome 156.0.8078.47. Existing environment with declared dependency versions verified; no clean installation or hosted CI execution is implied. |

The source and generated-file manifests identify the accepted candidate. The existing Design System pin was preserved at this checkpoint. The tests did not rerun notebooks, refit models, establish scientific validity or authorize deployment. Contact was tested locally, including simulated service responses; production activation, delivery and operational acceptance remain separate. The visual review does not certify other browsers or accessibility conformance.

---

<a id="bike-sharing"></a>

<details>
<summary><strong>Bike Sharing Demand Analysis</strong></summary>

#### Validation Results

**Execution provenance.** The recorded Plotly regeneration executed 25 code cells in an isolated full notebook run.

| Verification | Status | Result |
|---|:---:|---|
| Data integrity | **Recorded** | No nulls or duplicate date-hour pairs; totals reconciled and target identity checked |
| Original `day.csv` | **Recorded** | SHA-256 `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be` |
| Original `hour.csv` | **Recorded** | SHA-256 `e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f` |
| UCI archive retrieved on 2026-12-01 (UTC) | **Recorded** | SHA-256 `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401` |
| Source verification | **Recorded** | Both versioned CSV files are byte-identical to the retrieved UCI distribution. |
| Historical output integrity | **Recorded** | The earlier isolated run verified 22 exports against its manifest by SHA-256; historical PNGs are no longer distributed. |
| Evidence lineage | **Recorded** | The notebook produces 16 native public figures from data and analytical outputs. `project.json` declares the report resources. |
| Provenance limitation | **Not verified** | The recorded execution establishes local reproducibility of this protocol, not independent holdout performance. |
| Notebook | **Recorded** | 57 cells, including 25 code cells, all executed without errors. Saved outputs originate from the authenticated analytical run. |
| Report | **Recorded** | Integrated build and browser tests passed locally; not equivalent to a notebook rerun |

#### Recorded analytical execution

Recorded in an isolated copy on 2026-12-05 (UTC): 25 code cells, 22 exports, and verified RMSE, MAE and R² for both selected models. The analytical input and executed notebook hashes identify the run; the repository notebook hash identifies the distributed artifact.

Python 3.14.4; numpy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, matplotlib 3.11.2, cycler 0.12.1, nbformat 5.11.1, nbclient 0.11.0, jupyter-client 8.10.0, ipykernel 7.4.0, joblib 1.6.0.

- EP SHA: `6b90b2e665c25e4400a0b65025f01ec51d9a86f5`
- EP catalog SHA-256: `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`
- Source notebook SHA-256: `02907dcc0a26a48ad34ede3d078c92f5e43d5803d5672bab7c29891cc766cfaa`
- Executed analytical notebook SHA-256: `73d0ed6ae7223027a48dd38e0641f788cdfc555e166436259ce77b7d5c950b38`
- Original execution manifest SHA-256: `5e22499609bcb60bcc8f46833b647dfbdf8a996cbe4adcc168d4cc04698d5805`
- Historical distributed notebook SHA-256: `6e9a06d7ec7c639ff0b8c9261c2d0e6767070327b0d8243e41fb2be747a98920`

#### Native figure and saved evidence validation

Use a compatible existing environment or deliberately provision one from `requirements.txt`. The following checks read the existing datasets, predictions, metrics and native figures; they neither fit models nor modify outputs.

```bash
python -B tests/test_chart_specs.py --project .
```

The 23 tests cover the 16 native figures in both languages, the temporal protocol, cross-validation folds and statistics, holdout coverage, training-only references, and metrics recomputed from saved evidence. The regression uses tolerances appropriate to stored precision. Full notebook reproduction and website validation are separate operations.

The reference environment is Linux. The 25 code cells executed successfully on 2026-12-05. The three dependency profiles passed `pip check` of the installed environment and three offline dry-runs on 2026-12-06. Those historical checks did not establish clean installation or absence of vulnerabilities.

**Consolidated environment validation (2026-12-23).** A clean Linux virtual environment using CPython 3.14.4 and pip 26.2 successfully installed all 99 pinned dependencies from the consolidated `requirements.txt` using binary distributions. `pip check` reported no broken requirements, and all 23 saved-evidence tests passed. This validation did not rerun the notebook or establish cross-platform compatibility or absence of vulnerabilities.

[Project documentation](./projects/bike_sharing/README.md)

</details>

---

<a id="credit-risk-modeling"></a>

<details>
<summary><strong>Credit Risk Modeling</strong></summary>

#### Validation Results

The report displays 13 of the 14 native figures. The paired ensemble-difference figure remains saved scientific evidence and is not mounted on the website.

**Execution provenance.** The recorded Plotly regeneration executed 48 code cells in an isolated full notebook run.

| Verification | Status | Result |
|---|:---:|---|
| Data | **Recorded** | 30,000 records; no source nulls; six partition-isolation checks |
| Reproduction | **Recorded** | Historical scientific run: 48 code cells, 14 PNGs, 40 reconciliation checks passed; focused tests reconstruct figures without retraining |
| Coverage | **Recorded** | Selected initial benchmark, ablation and econometric metrics; later experiment tables and probabilities; holdout reproduced |
| Notebook | **Recorded** | 134 cells, 14 chapters; no error outputs |
| Clean installation | **PASS** | Linux x86-64; CPython 3.14.4; pip 26.2; 65 pinned requirements; wheels only; pip check; JupyterLab 4.6.6 |
| Saved evidence | **PASS** | 3/3 tests in the clean environment; no refitting |
| Limitation | **Not verified** | New full scientific execution, external validation and cross-platform installation |

The hashes identify the analytical freeze on 2026-12-06, the original inputs and the distributed notebook. The analytical freeze identifies the recorded execution; the distributed hash identifies the repository artifact.

| Artifact | SHA-256 |
|---|---|
| UCI ZIP | `56c885f84457f6680f8438f02bfcdac9579323d8a94465ee5f26e32baa727602` |
| XLS | `30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933` |
| Notebook — analytical freeze | `76c2f2119f24b3a7b15b80f038b229ae41c71d90e1af9bd5adee33378418cf09` |
| Distributed notebook | `d64f9b8e9dfeed82bc60e36eaffc9c78af7b7e5a723c8344b24ee3f46943d7f6` |

[Project documentation](./projects/credit_risk_modeling/README.md)



Run `python -B tests/test_saved_evidence.py` from the project directory in a compatible environment. The tests verify the dataset and notebook, reconstruct the 14 native figures from authenticated saved CSVs using notebook-local producer definitions, and compare the saved HTML tables with CSVs without fitting models. For a full reproduction, execute the notebook in an isolated copy outside Git.

</details>

---

<a id="python-hangman-game"></a>

<details>
<summary><strong>Hangman</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | 24 unit tests; 8 code cells |
| Python tests | **PASS** | 26/26; 4.368 s; historical aggregate evidence checked |
| Clean environment | **PASS** | Python 3.14.4; pip 26.2; 3 declared dependencies; JupyterLab 4.6.6; pip check |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 8 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments. The 24,000 historical games were not replayed individually.

```bash
python -B -m unittest discover -s tests -p test_hangman.py
```

Recorded validation: 24 unit tests, 12 deterministic Python/JavaScript differential cases, 13 browser test groups in a private fixture, 24,000 trials across 48 strata, 36 paired contrasts, and 8 executed notebook code cells. Integrated regression: 32/32 Chromium scenarios; visual refinements: 12/12 plus 12/12 targeted scenarios. No full accessibility certification or independent cross-browser validation is claimed.

Scientific status: PASS_WITH_LIMITATIONS. No independent human or external validation is claimed.

[Project documentation](./projects/python_hangman_game/README.md)

</details>

---

<a id="iris-species-classification"></a>

<details>
<summary><strong>Iris Species Classification</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | 23 code cells |
| Saved evidence and charts | **PASS** | 8/8 tests without refitting |
| Clean environment | **PASS** | Python 3.14.4; pip 26.2; 10 declared dependencies; JupyterLab 4.6.6; pip check |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 23 code cells in an isolated full notebook run.

The local reproduction compares group-aware partition indices, five folds, model selection, metrics, confusion matrix, PCA variance and clustering scores against the validated scientific evidence. Native Plotly figures retain the scientific colors defined by the notebook; historical PNGs are preserved in the original evidence. The public report uses the global theme and language services. Integrated browser and publication acceptance are separate gates.

The following checks do not execute the notebook or fit models:

```bash
python -B tests/test_saved_evidence.py
python -B tests/test_chart_specs.py
python -B tests/test_web.py
```

The web test requires an existing Playwright and Chromium environment. To test the integrated UI, serve the built site locally and pass `--url` with the report URL. The chart check compares tabular bindings and structure; it does not independently reconstruct every geometry without re-execution.

[Project documentation](./projects/iris_species_classification/README.md)

</details>

---

<a id="breast-cancer-classification"></a>

<details>
<summary><strong>Breast Cancer Classification</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | 10 code cells; 25 fold records |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 10 code cells in an isolated full notebook run.

Original execution on 2026-12-09: 10 code cells, 2,845 OOF predictions, 25 fold evaluation records, seven figures and 28 locale/theme combinations. Independent reconciliation of saved artifacts checked 25 partitions, 550 metric/count values and 41 calibration bins without refitting models. The analytical acceptance was limited to these checks. The published notebook preserves all sources, numerical results, figures and execution counts. The 375 identical SVC FutureWarnings in scikit-learn 1.9.1 were condensed into one editorial warning retaining the count and removing the private local path. The original was preserved privately. The announced removal of the probability parameter in 1.11 requires a separate compatibility assessment and scientific revalidation; training code was not changed.

Integration validation covered seven figures across two languages, two themes and desktop/mobile Chromium viewports (56/56 presentations), without refitting. The complete published site passed the recorded HTTP 200, size and SHA-256 audit for 213/213 public files. These checks do not establish human visual acceptance, cross-browser compatibility, clinical validity, a clean installation or an independent full scientific reproduction.

Saved-evidence test, without fitting or network access:

```bash
python -B tests/test_saved_evidence.py
```

Original executed notebook hash (private): `916dfc5604d306bc1dd0e6067153b1c55a8affffc466b8c997ef7dd3da306051`.

[Project documentation](./projects/breast_cancer_classification/README.md)

**Clean environment validation.** A separate Linux virtual environment with CPython 3.14.4 and pip 26.2 installed all ten declared dependencies using binary distributions, including JupyterLab 4.6.6. All ten version and import checks passed, `pip check` reported no broken requirements, and both saved-evidence tests passed. The repository remained unchanged.

</details>

---

<a id="cardiovascular-patient-segmentation"></a>

<details>
<summary><strong>Cardiovascular Patient Segmentation</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | 12 code cells; 38/38 artifact hashes |
| Clean installation | **PASS** | Linux x86-64; CPython 3.14.4; pip 26.2; 12 pinned dependencies; wheels only; pip check; JupyterLab 4.6.6 |
| Saved-evidence validation | **PASS** | 78 metrics; 2,159 valid ARIs; selection; five cluster summaries; nine chart arrays; six tables; notebook structure; no refit |
| New full notebook execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 12 code cells in an isolated full notebook run.

Original local execution: 28 cells (12 code), 72 configurations plus six k=1 references, 90 subamples, 51,432 assignments, 2,160 resampling records (2,159 valid ARIs), 11 figures and 44 language/theme bundles. Central reconciliation checked 38/38 artifact hashes, all saved ARI records, 11/11 figure MIME bindings and 10/10 figures derivable from tables; dendrogram geometry, raw inputs, medians and complete refitting were not independently reproduced. B/C sensitivity was recomputed from saved partitions; other sensitivities were checked against the receipt. The published-view candidate preserves the original numerical evidence; display cells and explanatory markdown are editorially edited, not rerun. Nine retained MIME outputs and specs are unchanged; one new aggregate table display is derived from saved summaries. No browser acceptance, independent full reproduction or clinical validity is claimed. The original kernel warned about unencrypted TCP; actual exposure was not established. Private evidence remains unchanged.

```bash
python -B tests/test_saved_evidence.py
```

[Project documentation](./projects/cardiovascular_patient_segmentation/README.md)

</details>

---

<a id="diabetes-screening-and-risk-factor-analysis"></a>

<details>
<summary><strong>Diabetes Screening and Risk Factor Analysis</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | 20 configurations; 80 outer folds |
| Clean environment | **PASS** | 13 declared dependencies; maintainer confirmation |
| Saved evidence | **PASS** | 7 tests in isolated baseline |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 11 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments.

Scientific execution on 2026-12-10: 20 configurations, 80 outer folds, six synthetic design tests, benchmark matching three estimates and SEs at displayed precision. Aggregate evidence reconciled before presentation. The following test neither fits predictive models nor accesses the network.

```bash
python -B tests/test_saved_evidence.py
```

[Project documentation](./projects/diabetes_screening_and_risk_factor_analysis/README.md)

</details>

---

<a id="labor-market-and-wage-modeling"></a>

<details>
<summary><strong>Labor Market and Wage Modeling</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | Eight official indicators match rounding |
| Saved evidence | **PASS** | 9/9 tests; no private microdata refit |
| Clean environment | **PASS** | Python 3.14.4; pip 26.2; 6 declared dependencies; JupyterLab 4.6.6; pip check |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 22 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments.

Eight official indicators match rounding, three pilot covariances are independently reproduced, and rare-category sensitivity is negligible for the common coefficients.

```bash
python -B tests/test_saved_evidence.py
```

[Project documentation](./projects/labor_market_and_wage_modeling/README.md)

</details>

---

<a id="wine-data-analysis"></a>

<details>
<summary><strong>Wine Data Analysis</strong></summary>

#### Validation Results

| Verification | Status | Result |
|---|:---:|---|
| Historical evidence | **Recorded** | Four notebooks; 6,497 audited predictions |
| Clean environment | **PASS** | Linux; CPython 3.14.4; pip 26.2; four declared pins installed from wheels; `pip check` passed |
| Editorial tests | **PASS** | 3/3 in 0.617 s; eight `Pandas4Warning` messages for `float_precision` across three notebooks |
| New execution | **Not verified** | Not performed in this documentation revision |

**Execution provenance.** The recorded Plotly regeneration executed 34 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments.

Four scientific notebooks previously executed; 6,497 audited M02 predictions, 5,318 groups and zero group overlap in grouped folds. Editorial tests concern reading and presentation, not a new scientific evaluation. The integrated candidate passed the canonical Builder and the focused desktop/mobile browser checks in both languages and themes. Visual review is limited to the captured evidence; public delivery remains a separate validation.

Run `python -B tests/test_editorial.py` to check aggregate reading and figure construction. This procedure does not rerun the science.

[Project documentation](./projects/wine_data_analysis/README.md)

</details>

---

### CLA-IV — local acceptance and controlled application (2026-12-30)

The isolated candidate adds a shared CSP meta, substitutes two owner-approved Q82 WebP assets and consolidates catalog test helpers without removing tests. The initial browser gate exposed a blocked blob image during native Plotly PNG export; R2 permits blob images solely in img-src on the nine chart reports. Cumulative IV-V01–V08 passed in Python 3.14.4 with the approved Chromium: 38/38 catalog tests in both versions (14 subTest sites), 12/12 resource checks, 12 HTML pages identical except CSP, 193 generated files and only the two expected image resource changes. Browser checks covered 64 charts, PNG export, locale/theme, Lottie, synthetic contact and negative controls, with zero real transmissions. CLA-IV.04 applied 11/11 files locally, preserving 29/29 previous paths (28 byte-identical and this cumulative record additive), branches, refs, HEADs and indexes; no unexpected source changes. Checkpoint: CLA_IV_R2_LOCAL_APPLIED. Evidence archive SHA-256: `ec3d7cd2bea0f83d1455fc39ffaa349e3b720033f2d2c09c3c4e6c52dd6740b2`. No notebooks were rerun, models refitted, commits made or deployment performed; integration, Contact production acceptance, distribution rights and publication remain separate.

---

<a id="portugues"></a>

<div align="center">

# Validação

<p align="center"><a href="#english">Read in English</a></p>

*Evidências registradas, ambientes de execução e limitações dos projetos.*

</div>

---

### Escopo da Validação

Nove projetos e 12 notebooks. Os registros históricos específicos dos projetos abaixo foram transferidos da revisão `2ab80213`; não representam nova execução. **Registrado** identifica alegações históricas transferidas da documentação de origem, não resultados autenticados independentemente. **Não verificado** identifica verificações não demonstradas pelas evidências disponíveis. Datas e revisões são preservadas quando documentadas; caso contrário, não são especificadas.

Nos projetos abaixo, os notebooks distribuídos preservam as saídas e os metadados de execução anteriores à regeneração, inclusive contadores ausentes quando aplicável; não constituem transcrições integrais das execuções posteriores. As figuras foram regeneradas separadamente. O escopo específico de execução é indicado em cada registro.

### Ambiente de Referência

O CI utiliza Python 3.14.4. Consulte os ambientes específicos abaixo.

### Reprodução e Interpretação

Consulte o [guia de contribuição](./CONTRIBUTING.md#setup-pt-br).

> [!CAUTION]
> Execução, hashes e testes aprovados não comprovam validade científica ou prontidão para produção.

### Validação da Infraestrutura Compartilhada

O [CI](./.github/workflows/ci.yml) define verificações de schemas, build isolado, testes de evidências salvas, controles sintéticos e preservação das fontes. Usa ambiente institucional independente das instalações científicas (consulte o [guia de contribuição](./CONTRIBUTING.md#setup-pt-br)); não executa notebooks, não ajusta modelos nem realiza deploy. O [workflow de publicação](./.github/workflows/pages.yml) verifica links e exige autorização explícita para publicar. A configuração não comprova uma execução bem-sucedida.

#### Auditoria complementar CLA — aceite local do Lote I (30/12/2026)

O candidato elimina dois imports sem uso e uma constante sem referência local, consolida verificações compartilhadas de evidências salvas em nove entradas de teste e remove blocos duplicados e inalcançáveis do template Hangman. A verificação direcionada comparou todos os corpos de testes científicos existentes (exceto os auxiliares extraídos), 49 casos de traços e 35 casos de contratos gráficos com a baseline, incluindo controles negativos. Vinte e cinco testes sintéticos do Hangman passaram. O módulo compartilhado permaneceu disponível em uma fixture de checkout seletivo em modo cone; as duas renderizações localizadas do template Hangman foram idênticas à baseline, byte a byte, com os componentes verificados do Design System e um contexto de relatório controlado.

As verificações preliminares utilizaram Python 3.13.5 e Jinja2 3.1.6 em cópia parcial das fontes, verificada por hashes dos blobs. A validação isolada posterior no ambiente fixado Python 3.14.4 aprovou as nove suítes completas tanto na baseline quanto no candidato, os controles de caminhos absolutos e checkout seletivo e dois builds integrais com manifestos SHA-256 idênticos dos arquivos gerados (12 páginas e 180 arquivos de recursos por build). As verificações de preservação das fontes e dos arquivos científicos foram aprovadas. Nenhum resultado científico foi regenerado; não houve deployment nem commit no repositório. As alterações aceitas do Lote I foram aplicadas localmente conforme o recibo controlado CLA-I.02; o registro cumulativo de validação e os hashes exatos dos arquivos do candidato foram verificados. Integração e publicação permanecem separadas.

#### Aceite do site integrado — 30/12/2026

O aceite local do candidato isolado da Landing e do Design System foi consolidado a partir dos registros complementares de validação R2, R3 e R4. Os 18 grupos de verificações técnicas foram aprovados de forma acumulada; as falhas registradas e suas correções permanecem nas evidências.

| Verificação | Resultado |
|---|---|
| Build e integridade | 12 páginas HTML (Landing, nove relatórios e duas páginas legais); 180 recursos; 193 arquivos gerados conferidos com o manifesto de hashes aceito. |
| Validação técnica | 18/18 grupos acumulados: componentes compartilhados e comportamento no navegador, schemas, relatórios reais e páginas compartilhadas, contratos de snapshots e evidências salvas, controles sintéticos e testes web de Hangman e Iris. |
| Aceite visual | 36/36 combinações aprovadas pelo titular: nove seções da Landing em EN/PT-BR e nos temas claro/escuro, revisadas em dimensões de desktop, tablet e mobile. |
| Ambiente local | Python 3.14.4, Jinja2 3.1.6, Playwright 1.65.2, Node.js 26.15.0 e Chrome 156.0.8078.47. Ambiente existente com versões declaradas das dependências verificadas; não implica instalação limpa nem execução do CI hospedado. |

Os manifestos de fontes e arquivos gerados identificam o candidato aceito. O pin existente do Design System foi preservado neste checkpoint. Os testes não reexecutaram notebooks, não reajustaram modelos, não comprovaram validade científica nem autorizaram deploy. Contact foi testado localmente, inclusive com respostas simuladas do serviço; ativação, entrega e aceite operacional em produção permanecem separados. A revisão visual não certifica outros navegadores nem conformidade de acessibilidade.

---

<a id="bike-sharing-pt-br"></a>

<details>
<summary><strong>Análise da Demanda por Bicicletas Compartilhadas</strong></summary>

#### Resultados da Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 25 células de código em uma execução integral isolada do notebook.

| Verificação | Status | Resultado |
|---|:---:|---|
| Integridade dos dados | **Registrado** | Sem nulos ou duplicações data/hora; totais conciliados e identidade da variável-alvo verificada |
| `day.csv` original | **Registrado** | SHA-256 `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be` |
| `hour.csv` original | **Registrado** | SHA-256 `e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f` |
| ZIP da UCI recuperado em 2026-12-01 (UTC) | **Registrado** | SHA-256 `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401` |
| Verificação da origem | **Registrado** | Os dois CSVs versionados são idênticos, byte a byte, aos arquivos da distribuição recuperada da UCI. |
| Integridade dos resultados históricos | **Registrado** | A execução isolada anterior verificou 22 exports por SHA-256 contra seu manifesto; os PNGs históricos não são mais distribuídos. |
| Cadeia de evidências | **Registrado** | O notebook produz 16 figuras públicas nativas a partir dos dados e resultados analíticos. `project.json` declara os recursos do relatório. |
| Limitação da proveniência | **Não verificado** | A execução registrada demonstra reprodutibilidade local desse protocolo, não desempenho em holdout independente. |
| Notebook | **Registrado** | 57 células, incluindo 25 de código, todas executadas sem erros. Outputs armazenados provenientes da execução analítica autenticada. |
| Relatório | **Registrado** | Build integrado e testes de navegador aprovados localmente; não equivalem à reexecução do notebook |

#### Execução analítica registrada

Registrada em cópia isolada em 2026-12-05 (UTC): 25 células de código, 22 exports e RMSE, MAE e R² verificados para os dois modelos selecionados. Os hashes de entrada e execução identificam a execução analítica; o hash do notebook no repositório identifica o artefato distribuído.

Python 3.14.4; numpy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, matplotlib 3.11.2, cycler 0.12.1, nbformat 5.11.1, nbclient 0.11.0, jupyter-client 8.10.0, ipykernel 7.4.0, joblib 1.6.0.

- EP SHA: `6b90b2e665c25e4400a0b65025f01ec51d9a86f5`
- Catálogo EP SHA-256: `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`
- Notebook-fonte histórico SHA-256: `02907dcc0a26a48ad34ede3d078c92f5e43d5803d5672bab7c29891cc766cfaa`
- Notebook analítico executado SHA-256: `73d0ed6ae7223027a48dd38e0641f788cdfc555e166436259ce77b7d5c950b38`
- Manifesto original da execução SHA-256: `5e22499609bcb60bcc8f46833b647dfbdf8a996cbe4adcc168d4cc04698d5805`
- Notebook distribuído histórico SHA-256: `6e9a06d7ec7c639ff0b8c9261c2d0e6767070327b0d8243e41fb2be747a98920`

#### Validação de figuras nativas e evidências salvas

Utilize um ambiente compatível existente ou configure intencionalmente um conforme `requirements.txt`. Os controles abaixo leem datasets, previsões, métricas e figuras nativas existentes; não ajustam modelos nem alteram outputs.

```bash
python -B tests/test_chart_specs.py --project .
```

Os 23 testes cobrem as 16 figuras nativas nos dois idiomas, protocolo temporal, folds e estatísticas da validação cruzada, cobertura do holdout, referências calculadas apenas no treino e métricas recalculadas a partir das evidências salvas. A regressão utiliza tolerâncias compatíveis com a precisão armazenada. Reprodução integral do notebook e validação do website são operações separadas.

O ambiente de referência é Linux. As 25 células de código foram executadas com sucesso em 2026-12-05. Os três perfis de dependências passaram por `pip check` do ambiente instalado e três dry-runs offline em 06/12/2026. Esses testes históricos não comprovaram instalação limpa nem ausência de vulnerabilidades.

**Validação do ambiente consolidado (23/12/2026).** Um ambiente virtual limpo em Linux, com CPython 3.14.4 e pip 26.2, permitiu instalar as 99 dependências com versões fixadas do `requirements.txt` consolidado utilizando distribuições binárias. O `pip check` não identificou conflitos e os 23 testes de evidências armazenadas foram aprovados. Essa validação não reexecutou o notebook nem comprovou compatibilidade multiplataforma ou ausência de vulnerabilidades.

[Documentação do projeto](./projects/bike_sharing/README.pt-BR.md)

</details>

---

<a id="credit-risk-modeling-pt-br"></a>

<details>
<summary><strong>Modelagem de Risco de Crédito</strong></summary>

#### Resultados da Validação

O relatório exibe 13 das 14 figuras nativas. O gráfico de diferenças pareadas do ensemble permanece como evidência científica salva e não é montado no website.

**Proveniência da execução.** A regeneração Plotly registrada executou 48 células de código em uma execução integral isolada do notebook.

| Verificação | Status | Resultado |
|---|:---:|---|
| Dados | **Registrado** | 30.000 registros; nenhum nulo na origem; seis verificações de isolamento entre partições |
| Reprodução | **Registrado** | Execução científica histórica: 48 células de código, 14 PNGs e 40 controles aprovados; testes focados reconstroem figuras sem novo treinamento |
| Abrangência | **Registrado** | Métricas selecionadas de benchmark inicial, ablação e econometria; tabelas e probabilidades dos experimentos posteriores; holdout reproduzido |
| Notebook | **Registrado** | 134 células, 14 capítulos; sem outputs de erro |
| Instalação limpa | **PASS** | Linux x86-64; CPython 3.14.4; pip 26.2; 65 requisitos fixados; apenas wheels; pip check; JupyterLab 4.6.6 |
| Evidências armazenadas | **PASS** | 3/3 testes no ambiente limpo; sem novo ajuste de modelos |
| Limitação | **Não verificado** | Nova execução científica integral, validação externa e instalação multiplataforma |

Os hashes identificam o registro analítico de 06/12/2026, as entradas originais e o notebook distribuído. O registro analítico identifica a execução; o hash do notebook distribuído identifica o artefato do repositório.

| Artefato | SHA-256 |
|---|---|
| UCI ZIP | `56c885f84457f6680f8438f02bfcdac9579323d8a94465ee5f26e32baa727602` |
| XLS | `30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933` |
| Notebook — registro analítico | `76c2f2119f24b3a7b15b80f038b229ae41c71d90e1af9bd5adee33378418cf09` |
| Notebook distribuído | `d64f9b8e9dfeed82bc60e36eaffc9c78af7b7e5a723c8344b24ee3f46943d7f6` |

[Documentação do projeto](./projects/credit_risk_modeling/README.pt-BR.md)



Execute `python -B tests/test_saved_evidence.py` no diretório do projeto, em ambiente compatível. Os testes verificam o dataset e o notebook, reconstroem as 14 figuras nativas a partir dos CSVs autenticados usando as definições do notebook e comparam as tabelas HTML salvas com os CSVs sem ajustar modelos. Para reprodução integral, execute o notebook em cópia isolada fora do Git.

</details>

---

<a id="python-hangman-game-pt-br"></a>

<details>
<summary><strong>Jogo da Forca</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | 24 testes unitários; 8 células de código |
| Testes Python | **PASS** | 26/26; 4,368 s; evidências agregadas históricas verificadas |
| Ambiente limpo | **PASS** | Python 3.14.4; pip 26.2; 3 dependências declaradas; JupyterLab 4.6.6; pip check |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 8 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais. As 24.000 partidas históricas não foram repetidas individualmente.

```bash
python -B -m unittest discover -s tests -p test_hangman.py
```

Validação registrada: 24 testes unitários, 12 casos diferenciais determinísticos Python/JavaScript, 13 grupos de testes em fixture privada no navegador, 24.000 partidas em 48 estratos, 36 contrastes pareados e 8 células de código do notebook executadas. Regressão integrada: 32/32 cenários Chromium; refinamentos visuais: 12/12 mais 12/12 cenários direcionados. Não se reivindica certificação integral de acessibilidade ou validação independente entre navegadores.

Status científico: PASS_WITH_LIMITATIONS. Não se reivindica validação humana ou externa independente.

[Documentação do projeto](./projects/python_hangman_game/README.pt-BR.md)

</details>

---

<a id="iris-species-classification-pt-br"></a>

<details>
<summary><strong>Classificação de Espécies de Iris</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | 23 células de código |
| Evidências e gráficos | **PASS** | 8/8 testes sem reajuste |
| Ambiente limpo | **PASS** | Python 3.14.4; pip 26.2; 10 dependências declaradas; JupyterLab 4.6.6; pip check |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 23 células de código em uma execução integral isolada do notebook.

A reprodução local compara os índices das partições, os cinco folds, a seleção do modelo, métricas, matriz de confusão, variância da PCA e índices de agrupamento com as evidências científicas validadas. As figuras Plotly nativas preservam as cores científicas definidas pelo notebook; os PNGs históricos permanecem nas evidências originais. O relatório utiliza os serviços globais de tema e idioma. Aceite em navegador e publicação são etapas separadas.

Os testes a seguir não executam o notebook nem ajustam modelos:

```bash
python -B tests/test_saved_evidence.py
python -B tests/test_chart_specs.py
python -B tests/test_web.py
```

O teste web requer Playwright e Chromium disponíveis no ambiente. Para testar a interface integrada, sirva o site construído localmente e passe `--url` com o endereço do relatório. A conferência de gráficos compara vínculos tabulares e estrutura; não reconstitui independentemente todas as geometrias sem reexecução.

[Documentação do projeto](./projects/iris_species_classification/README.pt-BR.md)

</details>

---

<a id="breast-cancer-classification-pt-br"></a>

<details>
<summary><strong>Classificação de Câncer de Mama</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | 10 células de código; 25 registros de folds |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 10 células de código em uma execução integral isolada do notebook.

Execução original em 09/12/2026: 10 células de código, 2.845 predições OOF, 25 registros de avaliação por fold, sete figuras e 28 combinações de idioma/tema. A reconciliação independente dos artefatos salvos verificou 25 particionamentos, 550 valores de métricas/contagens e 41 bins de calibração, sem reajustar modelos. O aceite analítico limitou-se a essas verificações. O notebook publicado preserva todas as fontes, resultados numéricos, figuras e contagens de execução. As 375 ocorrências idênticas de FutureWarning do SVC em scikit-learn 1.9.1 foram condensadas em um aviso editorial que mantém a contagem e omite o caminho local privado. O original foi preservado privadamente. A remoção anunciada do parâmetro probability em 1.11 exige avaliação específica de compatibilidade e revalidação científica; o código de treino não foi alterado.

A validação de integração abrangeu sete figuras em dois idiomas, dois temas e viewports desktop/mobile do Chromium (56/56 apresentações), sem reajuste dos modelos. O site publicado passou na auditoria registrada de HTTP 200, tamanho e SHA-256 para 213/213 arquivos públicos. Essas verificações não certificam aceite visual humano, compatibilidade entre navegadores, validade clínica, instalação limpa ou reprodução científica integral independente.

Teste de evidência salva, sem treino ou rede:

```bash
python -B tests/test_saved_evidence.py
```

Hash do notebook executado original (privado): `916dfc5604d306bc1dd0e6067153b1c55a8affffc466b8c997ef7dd3da306051`.

[Documentação do projeto](./projects/breast_cancer_classification/README.pt-BR.md)

**Validação do ambiente limpo.** Um ambiente virtual Linux separado, com CPython 3.14.4 e pip 26.2, instalou as dez dependências declaradas utilizando distribuições binárias, incluindo JupyterLab 4.6.6. As dez verificações de versões e importações foram aprovadas, o `pip check` não identificou conflitos e os dois testes de evidências armazenadas foram aprovados. O repositório permaneceu inalterado.

</details>

---

<a id="cardiovascular-patient-segmentation-pt-br"></a>

<details>
<summary><strong>Segmentação de Pacientes Cardiovasculares</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | 12 células de código; 38/38 hashes de artefatos |
| Instalação limpa | **PASS** | Linux x86-64; CPython 3.14.4; pip 26.2; 12 dependências fixadas; somente wheels; pip check; JupyterLab 4.6.6 |
| Validação de evidências salvas | **PASS** | 78 métricas; 2.159 ARIs válidos; seleção; cinco resumos de grupos; nove arrays de gráficos; seis tabelas; estrutura do notebook; sem reajuste |
| Nova execução integral do notebook | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 12 células de código em uma execução integral isolada do notebook.

Execução local original: 28 células (12 código), 72 configurações mais seis referências k=1, 90 subamostras, 51.432 atribuições, 2.160 registros de reamostragem (2.159 ARIs válidos), 11 gráficos e 44 combinações idioma/tema. Reconciliação central: 38/38 hashes de artefatos, todos os registros ARI salvos, 11/11 vínculos MIME e 10/10 gráficos deriváveis das tabelas; geometria do dendrograma, dados brutos, medianas e reajuste integral não reproduzidos independentemente. Sensibilidade B/C recalculada pelas partições salvas; demais confrontadas com recibo. O candidato à publicação preserva a evidência numérica; células de exibição e Markdown explicativo foram editados editorialmente, não reexecutados. Nove outputs MIME e specs mantidos sem alteração; uma nova exibição agregada deriva de tabelas salvas. Não se alega aceite visual em navegador, reprodução integral independente ou validade clínica. O kernel original alertou sobre TCP sem criptografia; exposição efetiva não determinada. Evidências privadas preservadas.

```bash
python -B tests/test_saved_evidence.py
```

[Documentação do projeto](./projects/cardiovascular_patient_segmentation/README.pt-BR.md)

</details>

---

<a id="diabetes-screening-and-risk-factor-analysis-pt-br"></a>

<details>
<summary><strong>Triagem de Diabetes e Análise de Fatores de Risco</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | 20 configurações; 80 folds externos |
| Ambiente limpo | **PASS** | 13 dependências declaradas; confirmação do mantenedor |
| Evidências salvas | **PASS** | 7 testes na baseline isolada |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 11 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais.

Execução científica em 10/12/2026: 20 configurações, 80 folds externos, seis testes sintéticos de desenho, benchmark com três estimativas e erros-padrão na precisão publicada. Evidências agregadas reconciliadas antes da apresentação. O teste abaixo não treina nem acessa a rede.

```bash
python -B tests/test_saved_evidence.py
```

[Documentação do projeto](./projects/diabetes_screening_and_risk_factor_analysis/README.pt-BR.md)

</details>

---

<a id="labor-market-and-wage-modeling-pt-br"></a>

<details>
<summary><strong>Mercado de Trabalho e Modelagem de Rendimentos</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | Oito indicadores oficiais coincidem no arredondamento |
| Evidências salvas | **PASS** | 9/9 testes; sem reajuste com microdados privados |
| Ambiente limpo | **PASS** | Python 3.14.4; pip 26.2; 6 dependências declaradas; JupyterLab 4.6.6; pip check |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 22 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais.

Oito indicadores oficiais coincidem no arredondamento, três covariâncias do piloto foram reproduzidas independentemente e a sensibilidade da categoria rara é mínima nos coeficientes comuns.

```bash
python -B tests/test_saved_evidence.py
```

[Documentação do projeto](./projects/labor_market_and_wage_modeling/README.pt-BR.md)

</details>

---

<a id="wine-data-analysis-pt-br"></a>

<details>
<summary><strong>Análise de Dados de Vinhos</strong></summary>

#### Resultados da Validação

| Verificação | Status | Resultado |
|---|:---:|---|
| Evidência histórica | **Registrado** | Quatro notebooks; 6.497 predições auditadas |
| Ambiente limpo | **PASS** | Linux; CPython 3.14.4; pip 26.2; quatro dependências declaradas instaladas por wheels; `pip check` aprovado |
| Testes editoriais | **PASS** | 3/3 em 0,617 s; oito avisos `Pandas4Warning` relativos a `float_precision` em três notebooks |
| Nova execução | **Não verificado** | Não realizada nesta revisão documental |

**Proveniência da execução.** A regeneração Plotly registrada executou 34 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais.

Quatro notebooks científicos executados anteriormente; 6.497 previsões M02 auditadas, 5.318 grupos e zero sobreposição de grupos nos folds agrupados. O candidato editorial possui testes de leitura e apresentação, não uma nova avaliação científica. O candidato integrado passou pelo Builder canônico e pelos testes focados de navegador em desktop e mobile, nos dois idiomas e temas. A revisão visual limita-se às evidências capturadas; a entrega pública permanece uma validação separada.

Execute `python -B tests/test_editorial.py` para verificar a leitura dos agregados e a construção das figuras. Este procedimento não reexecuta a ciência.

[Documentação do projeto](./projects/wine_data_analysis/README.pt-BR.md)

</details>

### CLA-IV — aceite e aplicação local controlada (30/12/2026)

O candidato isolado adiciona meta CSP compartilhada, substitui dois recursos WebP Q82 aprovados pelo titular e consolida auxiliares dos testes de catálogo sem remover testes. O primeiro gate de navegador identificou o bloqueio de imagem blob durante a exportação PNG nativa do Plotly; R2 permite imagens blob exclusivamente em img-src nos nove relatórios com gráficos. IV-V01–V08 passaram cumulativamente em Python 3.14.4 com o Chromium homologado: 38/38 testes do catálogo nas duas versões (14 locais subTest), 12/12 verificações de recursos, 12 páginas HTML idênticas exceto pela CSP, 193 arquivos gerados e somente as duas alterações esperadas de imagens. As verificações de navegador abrangeram 64 gráficos, exportação PNG, idioma/tema, Lottie, contato sintético e controles negativos, com zero transmissões reais. CLA-IV.04 aplicou 11/11 arquivos localmente, preservando 29/29 caminhos anteriores (28 idênticos byte a byte e este registro cumulativo aditivo), branches, refs, HEADs e índices, sem alterações inesperadas nas fontes. Checkpoint: CLA_IV_R2_LOCAL_APPLIED. SHA-256 do pacote de evidências: `ec3d7cd2bea0f83d1455fc39ffaa349e3b720033f2d2c09c3c4e6c52dd6740b2`. Não houve reexecução de notebooks, reajuste de modelos, commits ou deployment; integração, aceite do Contact em produção, direitos de distribuição e publicação permanecem separados.
