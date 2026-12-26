<a id="readme-top"></a>

<div align="center">

# Hangman

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Natural language processing and probability*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/index.html?lang=en"><strong>Explore the interactive project</strong></a></p>

<a id="overview"></a>

---

<a id="data-sources"></a>

### Data Sources

A bilingual word game and controlled comparison of four probabilistic guessing strategies. The lexical source is [wordfreq 3.1.1](https://pypi.org/project/wordfreq/3.1.1/) (Robyn Speer, 2022), checked against SCOWL (EN-US) and VERO (PT-BR). The adapted vocabularies are distributed in `content/vocabulary/` under CC BY-SA 4.0, with [original notices](./content/licenses/THIRD-PARTY-NOTICES.txt).

Of 211,868 retained entries, 211,456 are eligible for drawing: 80,056 English entries (99.65%) and 131,400 Brazilian Portuguese entries (99.90%). The remaining 280 and 132 entries, respectively, are ineligible. Counts describe lexical entries rather than token frequencies in running text.

> [!CAUTION]
> Lexical filtering is heuristic; eligibility does not guarantee editorial suitability. Inappropriate or ambiguous words may remain.

---

<a id="methodology"></a>

### Methodology and Technologies

#### Methodology

The game permits six distinct incorrect guesses. Repeated or invalid guesses do not consume attempts. The terminal implementation separates game state, vocabulary and guessing strategies; the browser implementation provides an interactive counterpart.

1. Letter presence counts each letter once per entry; diacritics are folded for comparison. Zipf bins describe estimated corpus frequency.
2. Random samples untried letters; Frequency ranks global letter presence; Adaptive filters by length, revealed positions and misses; Entropy maximizes expected information over reveal patterns. Lexical familiarity and computational difficulty are distinct proxies.
3. The balanced experiment contains 24,000 trials: 500 words per language and difficulty, four strategies and two scenarios. Closed includes the answer in the reference vocabulary; Unseen excludes all selected folded groups. Decision time excludes initialization, observation and I/O.
4. The analysis uses paired comparisons against Random, Wilson intervals per stratum, and preserved aggregate evidence.

<a id="technologies"></a>

#### Technologies

| Category | Technologies |
|---|---|
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/) |
| Data Visualization | [Plotly](https://plotly.com/python/) |
| Web Interface | [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript), [HTML](https://developer.mozilla.org/en-US/docs/Web/HTML), [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS) |

Python supports the game engine, lexical processing and experiments. JupyterLab and IPython provide the notebook environment, Plotly produces scientific figures, JavaScript implements the browser game and strategies, and HTML and CSS support report composition and responsive styling.

---

<a id="results"></a>

### Results and Interpretation

#### Experimental performance

| Strategy | Closed | Unseen |
|---|---:|---:|
| Random | 0.47% | 0.47% |
| Frequency | 17.83% | 17.83% |
| Adaptive | 90.47% | 18.60% |
| Entropy | 90.00% | 17.73% |

Adaptive is the default because it combines competitive observed wins with lower decision time than Entropy on this machine. Known vocabulary is decisive; the advantage shrinks sharply for unseen words. Rarer words can be easier for a dictionary-based solver.

The benchmark is balanced across languages and difficulty levels, rather than weighted by lexical prevalence.


No statistical superiority of Adaptive over Entropy is established.

---

<a id="resources"></a>

### Resources and References

#### Project Resources

| Resource | Purpose |
|---|---|
| [Notebook](./hangman.ipynb) | Lexical analysis and historical aggregate visualization |
| [Terminal game](./hangman.py) · [Engine](./engine.py) · [Strategies](./strategies.py) | Game rules and guessing algorithms |
| [Vocabulary loader](./vocabulary.py) · [Lexicons](./content/vocabulary/) | Lexical data and drawing eligibility |
| [Benchmark](./benchmark.py) · [Tables](./outputs/tables/) | Experimental protocol and aggregate results |
| [Figures](./outputs/figures/) | Seven native figures and Portuguese translations |
| [Tests](./tests/) | Functional and browser validation |
| [Metadata](./project.json) · [Translations](./translations.json) · [Content](./content/) | Bilingual report and browser game |

<details>
<summary><strong>Project Structure</strong></summary>

```text
python_hangman_game/
├── README.md / README.pt-BR.md
├── hangman.ipynb / hangman.py
├── engine.py / strategies.py / vocabulary.py / benchmark.py
├── content/ (game, vocabulary, notices)
├── outputs/ (figures, tables)
├── tests/
├── project.json / translations.json
└── requirements.txt
```

</details>

<a id="references"></a>

#### References

| Reference | Access |
|---|---|
| Shannon (1948), A Mathematical Theory of Communication | [DOI](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) |
| Natural Language Processing | [Knowledge Base — Area 06](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/06_natural_language_processing) |
| NLP Foundations | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/06_natural_language_processing/reference_materials/01_fundamentos_pln.pdf) |
| Tokenization and Normalization | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/06_natural_language_processing/reference_materials/03_tokenizacao_normalizacao.pdf) |
| Statistics | [Knowledge Base — Area 03](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Sampling and Experiments | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/04_amostragem_e_experimentos.pdf) |
| Probability Foundations | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/05_fundamentos_de_probabilidade.pdf) |
| Inference and Confidence Intervals | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/07_inferencia_e_intervalos_de_confianca.pdf) |
| Hypothesis Testing | [Technical Guide](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/08_testes_de_hipoteses.pdf) |

---

<a id="installation"></a>

<a id="usage"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../../CONTRIBUTING.md#setup), using this project's directory.

```bash
cd projects/python_hangman_game
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Start JupyterLab and verify the kernel

```bash
python -m jupyterlab hangman.ipynb
```

Select the isolated kernel and verify `sys.executable`.

#### 3. Play and reproduce the analysis

```bash
python -B hangman.py --language en
python -B hangman.py --language en --vocabulary-dir content/vocabulary
```

The terminal game uses the standard library. Two-player mode does not require a lexicon; individual and computer modes require the corresponding vocabulary. Run the notebook in an isolated copy using the included lexicons and saved aggregate tables. It regenerates native English Plotly figures; Portuguese translations are retained separately. No Design System checkout or benchmark replay is required for notebook execution. For the website, follow the [builder contract](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md).

---

<a id="validation"></a>

### Testing and Validation

[Validation records](../../VALIDATION.md#python-hangman-game).

> [!CAUTION]
> The diagnostic partition was previously inspected. One seeded random realization per word, possible morphological relatives across partitions, no human difficulty validation and machine-specific timings limit interpretation. The individual historical game database was not located; the 24,000 games were not replayed. No independent external validation or full accessibility certification is claimed.

<details>
<summary><strong>Recorded Environment</strong></summary>

Clean Linux environment: Python 3.14.4, pip 26.2, three declared dependencies, JupyterLab 4.6.6 and successful `pip check`. All 26 Python tests passed in 4.368 s.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

Historical evidence includes 24 unit tests, 12 deterministic Python/JavaScript differential cases, 13 browser test groups and eight executed notebook cells. The current baseline passed 26 Python tests, including saved figure and aggregate contracts. Historical browser results are not a new browser validation.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python -m pip check
python -B -m unittest discover -s tests -p test_hangman.py
```

</details>

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../../LICENSE.md#mit), and the original editorial content under [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0), within the scope of the author’s rights.

The adapted wordfreq 3.1.1 lexical data remain under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the wordfreq code is Apache 2.0. Adaptations include Unicode normalization, spelling checks, filtering, difficulty and drawing eligibility classification. SCOWL and VERO retain their original terms. The [third-party notices](./content/licenses/THIRD-PARTY-NOTICES.txt) preserve source corpus credits, including OpenSubtitles and SUBTLEX. No endorsement is claimed. The editorial license does not impose noncommercial restrictions on CC BY-SA data.

Third-party materials remain subject to their respective licensing terms. See the [License](../../LICENSE.md#english) for details.

---

<a id="contributions"></a>

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../../SECURITY.md#english).
