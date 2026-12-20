<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projects</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Hangman

*Natural Language Processing & Probability*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/index.html"><strong>Explore the interactive project</strong></a></p>



<div align="center">

[Overview](#overview) · [Methodology](#methodology) · [Results and Linguistic Insights](#results) · [Project Resources](#resources) · [Setup and Installation](#installation)<br>
[Testing and Validation](#validation) · [References](#references) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

A bilingual word game and controlled comparison of four probabilistic guessing strategies.

A six-error game provides a controlled setting for lexical exploration, conditional probability and information theory.

| Indicator | Value |
|---|---:|
| Lexical entries | 211,868 |
| Eligible entries | 211,456 |
| Experimental games | 24,000 |
| Algorithms | 4 |
| Experimental strata | 48 |
| Interactive charts | 7 |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="methodology"></a>

### Methodology

1. wordfreq 3.1.1 frequency lists were normalized and checked against local spelling dictionaries. The retained lexicon has 211,868 entries; 211,456 are eligible for drawing. Eligibility is not a guarantee of editorial suitability. English: 80,056 eligible (99.65%), 280 not eligible (0.35%). Brazilian Portuguese: 131,400 eligible (99.90%), 132 not eligible (0.10%). The logarithmic axis makes both groups visible.
2. Counts describe the retained lexical entries, not token frequencies in running text. Letter presence counts each letter once per entry; diacritics are folded for comparison. Zipf bins describe estimated corpus frequency.
3. Random samples untried letters; Frequency ranks global letter presence; Adaptive filters by length, revealed positions and misses; Entropy maximizes expected information over reveal patterns. Lexical familiarity and computational difficulty are distinct proxies.
4. The balanced experiment contains 24,000 trials: 500 words per language and difficulty, four strategies and two scenarios. Closed includes the answer in the reference vocabulary; Unseen excludes all selected folded groups. Decision time excludes initialization, observation and I/O.
5. Use paired comparisons against Random, Wilson intervals per stratum, and preserved aggregate evidence.

#### Technologies

`Python`

> Game engine, lexical processing and experiments

`JavaScript`

> Browser game and guessing strategies

`HTML5`

> Report composition

`CSS`

> Responsive component styling

`Plotly`

> Interactive report charts

> [!NOTE]
> See [requirements.txt](./requirements.txt) and [Setup and Installation](#installation) for notebook dependencies and instructions.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="results"></a>

### Results and Linguistic Insights

#### Experimental performance

| Strategy | Closed | Unseen |
|---|---:|---:|
| Random | 0.47% | 0.47% |
| Frequency | 17.83% | 17.83% |
| Adaptive | 90.47% | 18.60% |
| Entropy | 90.00% | 17.73% |

Adaptive is the default because it combines competitive observed wins with lower decision time than Entropy on this machine. Known vocabulary is decisive; the advantage shrinks sharply for unseen words. Rarer words can be easier for a dictionary-based solver.

The benchmark is balanced across languages and difficulty levels, rather than weighted by lexical prevalence.

<details>
<summary><strong>Limitations and next steps</strong></summary>

The diagnostic partition was previously inspected; this is not independent external validation. One seeded random realization per word, possible morphological relatives across partitions, no human difficulty validation and machine-specific timings. No statistical superiority of Adaptive over Entropy is established.

Lexical filtering is heuristic; inappropriate or ambiguous words may remain.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="resources"></a>

### Project Resources

The source, vocabulary, scientific notebook and aggregate outputs are included. Private execution evidence is retained separately.

| Resource | Purpose |
|---|---|
| [hangman.ipynb](./hangman.ipynb) | Scientific analysis |
| [hangman.py](./hangman.py) | Terminal game |
| [benchmark.py](./benchmark.py) | Experimental analysis |
| [outputs/tables/](./outputs/tables/) | Aggregate metrics and paired comparisons |
| [content/](./content/) | Report and interactive game sources |
| [THIRD-PARTY-NOTICES.txt](./content/licenses/THIRD-PARTY-NOTICES.txt) | Third-party notices |

<details>
<summary><strong>Project tree</strong></summary>

```text
python_hangman_game/
├── benchmark.py
├── content/
│   ├── game.css
│   ├── game.js
│   ├── licenses/
│   │   └── THIRD-PARTY-NOTICES.txt
│   ├── project_content.html
│   └── vocabulary/
│       ├── en.json
│       └── pt_br.json
├── engine.py
├── hangman.ipynb
├── hangman.py
├── outputs/
│   ├── figures/
│   │   ├── cost.json
│   │   ├── difficulty.json
│   │   ├── lengths.json
│   │   ├── presence.json
│   │   ├── pt-BR/
│   │   │   ├── cost.json
│   │   │   ├── difficulty.json
│   │   │   ├── lengths.json
│   │   │   ├── presence.json
│   │   │   ├── vocabulary.json
│   │   │   ├── wins.json
│   │   │   └── zipf.json
│   │   ├── vocabulary.json
│   │   ├── wins.json
│   │   └── zipf.json
│   └── tables/
│       ├── algorithm_evaluation.csv
│       └── paired_comparisons.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── strategies.py
├── tests/
│   ├── test_hangman.py
│   └── test_web.py
├── translations.json
└── vocabulary.py
```

</details>

The two vocabulary JSONs are distributed with their data license and original notices. The executed benchmark database remains separate.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

**Scientific visualization.** The notebook independently produces native English Plotly figures from its analytical inputs in an isolated project directory. The report consumes those figures and the corresponding Brazilian Portuguese translations. Historical PNGs are retained in the original evidence archive, not used as inputs. No Design System checkout is required to run the notebook.

The terminal engine uses Python standard-library modules. For notebook execution, install the pinned dependencies from `requirements.txt` in an existing Jupyter kernel environment. The included lexicons are in `content/vocabulary/`; retain the data license and original notices.

```bash
python -B hangman.py --language en
python -B hangman.py --language en --vocabulary-dir content/vocabulary
```

Two-player mode can run without a lexicon. Single-player and computer modes need the corresponding vocabulary. The notebook reproduces lexical analysis and figures from the included vocabularies and historical aggregates. Individual benchmark games are not replayed and their database has not been located.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

**Execution provenance.** The recorded Plotly regeneration executed 8 code cells using preserved aggregate evidence; it did not independently reproduce the original fitted models or experiments. The 24,000 historical games were not replayed individually. The distributed notebook preserves its pre-regeneration output and execution-metadata state, including missing counters where applicable; it is not a complete transcript of that later run. Figures were regenerated separately.

```bash
python -B -m unittest discover -s tests -p test_hangman.py
```

Recorded validation: 24 unit tests, 12 deterministic Python/JavaScript differential cases, 13 browser test groups in a private fixture, 24,000 trials across 48 strata, 36 paired contrasts, and 8 executed notebook code cells. Integrated regression: 32/32 Chromium scenarios; visual refinements: 12/12 plus 12/12 targeted scenarios. No full accessibility certification or independent cross-browser validation is claimed.

Scientific status: PASS_WITH_LIMITATIONS. No independent human or external validation is claimed.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- Robyn Speer — [wordfreq 3.1.1](https://pypi.org/project/wordfreq/3.1.1/); [original notices and terms](./content/licenses/THIRD-PARTY-NOTICES.txt).
- [Claude E. Shannon — A Mathematical Theory of Communication (1948)](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x).
- SCOWL / EN-US; VERO / PT-BR — [original notices](./content/licenses/THIRD-PARTY-NOTICES.txt).

The historical NOTICE preserves credits for the upstream corpora, OpenSubtitles and SUBTLEX authors. SUBTLEX is freely available data.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

Licenses apply only to material for which the author holds the necessary rights. Independent original editorial content does not impose noncommercial restrictions on CC BY-SA data.

| License | Scope |
|---|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit) | Original code |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0) | Independent original editorial content |
| [![CC BY-SA 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_sa_4_0_data.svg)](https://creativecommons.org/licenses/by-sa/4.0/) | wordfreq data and lexical adaptations; [data license and scope](./content/licenses/THIRD-PARTY-NOTICES.txt) |
| [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) | wordfreq code |
| Third-party terms | [SCOWL / VERO](./content/licenses/THIRD-PARTY-NOTICES.txt) |

The vocabularies adapt wordfreq 3.1.1 data (Robyn Speer, 2022; CC BY-SA 4.0). Changes: Unicode normalization, spelling checks against SCOWL (EN-US) and VERO (PT-BR), filtering, difficulty and draw-eligibility annotations. Wordfreq code is Apache 2.0. The spelling dictionaries retain their original rights and notices; no license over third-party rights is granted here. MIT covers original code only; CC BY-NC 4.0 covers independent original editorial material only, not the lexical data or their CC BY-SA adaptations. No endorsement or confirmation by the dictionary authors is claimed. See the data license and original third-party notices.

[EP Brand identity](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#brand-identity).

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
