<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# Data Science Portfolio

*Economics, Data Science and Analytics applied to business problems.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><strong>Explore the interactive portfolio</strong></a></p>

<div align="center">

[Overview](#overview) · [Projects](#projects) · [Directory Structure](#directory-structure)<br>
[Related Repositories](#related-repositories) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

## Overview

This portfolio brings together Data Science and Analytics projects that connect my background in Economics (UFV) and postgraduate studies in Data Science (PUC) with practical problem solving. It is the applied companion to the Data Science Knowledge Base.

Projects are organized by purpose and maturity. Documentation is available in English and Brazilian Portuguese. The linked interactive experiences belong to the previous published version; their canonical local integration is implemented and validated through builds and browser tests; coordinated GitHub Pages publication remains pending. The builder infrastructure uses an isolated, immutable EP Brand checkout; no library copy or generated site is maintained in this repository. Each project documents its dependencies, methodology, validation and limitations; there is no shared Python environment for the entire repository. New work is reviewed for authorship, data provenance and rights, sensitive information, reproducibility and documentation before inclusion.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="projects"></a>

## Projects

Explore the portfolio through three project collections, organized by purpose, technical depth, and maturity.

- [**Selected Projects**](#selected-projects) — Applied case studies addressing real-world business and analytical problems.
- [**Learning Labs**](#learning-labs) — Hands-on projects focused on technical skills and practical implementation.
- [**Independent Experiments**](#independent-experiments) — Exploratory investigations and experimental approaches.

<a id="selected-projects"></a>

### Selected Projects

| Project | Area and technologies | Resources |
|---|---|---|
| **Bike Sharing — Demand & Operational Insights** | Demand analytics · Regression and model evaluation · Python, pandas, scikit-learn, Plotly | [Documentation](./selected_projects/bike_sharing/README.md) · [Source Code](./selected_projects/bike_sharing/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/) |

The study examines historical daily and hourly demand patterns, rider segments and time-aware model evaluation.

> [!CAUTION]
> Results are retrospective, not validated production forecasts. Notebook rerun limitations are documented in the project README.

<a id="learning-labs"></a>

### Learning Labs

No learning lab has been published in this collection yet.

<a id="independent-experiments"></a>

### Independent Experiments

No individual experiment has been published in this collection yet.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="directory-structure"></a>

## Directory Structure

<details>
<summary><strong>Repository tree</strong></summary>

```text
data-science-portfolio/
├── .github/
│   └── workflows/
│       └── pages.yml
├── config/
│   ├── projects.json
│   └── site-plan.json
├── independent_experiments/
│   └── .gitkeep
├── learning_labs/
│   └── .gitkeep
├── selected_projects/
│   └── bike_sharing/
│       ├── content/
│       │   ├── charts/
│       │   │   ├── plot-composition.json
│       │   │   ├── plot-corr.json
│       │   │   ├── plot-cv.json
│       │   │   ├── plot-demand.json
│       │   │   ├── plot-holdout.json
│       │   │   ├── plot-hourly-cv.json
│       │   │   ├── plot-hourly-errors.json
│       │   │   ├── plot-hourly-heatmap.json
│       │   │   ├── plot-hourly-holdout.json
│       │   │   ├── plot-hourly-profile.json
│       │   │   ├── plot-hourly-workday.json
│       │   │   ├── plot-importance.json
│       │   │   ├── plot-residuals.json
│       │   │   ├── plot-seasonality.json
│       │   │   ├── plot-weather.json
│       │   │   └── plot-weekday.json
│       │   └── project_content.html
│       ├── datasets/
│       │   ├── day.csv
│       │   └── hour.csv
│       ├── outputs/
│       │   ├── figures/
│       │   │   ├── correlation_matrix.png
│       │   │   ├── cross_validation_comparison.png
│       │   │   ├── demand_patterns.png
│       │   │   ├── distributions.png
│       │   │   ├── holdout_predictions.png
│       │   │   ├── random_forest_importances.png
│       │   │   ├── random_forest_tree_excerpt.png
│       │   │   ├── rentals_by_weather.png
│       │   │   ├── rider_type_mix.png
│       │   │   └── weekday_and_season.png
│       │   ├── hourly/
│       │   │   ├── figures/
│       │   │   │   ├── hourly_holdout.png
│       │   │   │   ├── hourly_rider_segments.png
│       │   │   │   ├── weekday_hour_heatmap.png
│       │   │   │   └── workingday_hourly_profiles.png
│       │   │   ├── tables/
│       │   │   │   ├── hourly_holdout_predictions.csv
│       │   │   │   ├── hourly_model_comparison.csv
│       │   │   │   └── mean_rentals_by_hour.csv
│       │   │   └── metrics.json
│       │   ├── tables/
│       │   │   ├── holdout_predictions.csv
│       │   │   ├── model_comparison.csv
│       │   │   └── random_forest_feature_importance.csv
│       │   └── metrics.json
│       ├── tests/
│       │   └── test_chart_specs.py
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── bike_sharing_analysis.ipynb
│       ├── prepare_charts.py
│       ├── project.json
│       ├── requirements.txt
│       ├── requirements_interactive.txt
│       ├── requirements_validation.txt
│       └── translations.json
├── .gitignore
├── LICENSE-CODE.txt
├── README.md
└── README.pt-BR.md
```

</details>

Each project has its own documentation and structure. **Responsibility — `config/site-plan.json`:** selects publication routes, report projects and institutional content. **Boundaries:** no institutional editorial text, media or runtime logic. The EP Brand repository is the canonical institutional source. Selected Projects consumes the registered project metadata, original chart specifications and saved output artifacts directly. Institutional content belongs to EP Brand; the Portfolio has no separate landing evidence directory.

- `config/` — Holds the ordered project registry (`projects.json`); individual `project.json` files own bilingual project metadata and references to existing documentation and notebooks.
- Shared presentation infrastructure and site composition belong to EP Brand Assets. The local integration is implemented and validated; coordinated publication remains pending.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="related-repositories"></a>

## Related Repositories

| Repository | Purpose |
|---|---|
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Study notebooks, guides and technical reference materials |
| [EP Brand Assets](https://github.com/eduardojr-pereira/ep-brand-assets) | Visual identity, shared components and presentation infrastructure |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

## License

These licenses apply only where the author holds the necessary rights; code and editorial content may have different licenses.

Mixed files follow the applicable license for each part: original executable code under MIT and original editorial content under CC BY-NC 4.0, where the author holds the necessary rights. Third-party materials retain their respective terms. EP visual identity assets are subject to the [brand identity terms](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#brand-identity).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Source code</strong> | Original scripts, notebook code, tests and report implementation.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Editorial and analytical content</strong> | Original READMEs, explanations, case studies, report narratives and visual content.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

> [!WARNING]
> Third-party data, libraries and EP Brand components retain their respective license terms. Review provenance, redistribution rights and applicable notices before releasing additional projects or data.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
