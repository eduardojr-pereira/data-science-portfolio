<a id="readme-top"></a>

<p align="center"><a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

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

### Overview

This portfolio brings together Data Science and Analytics projects that connect my background in Economics (UFV) and postgraduate studies in Data Science (PUC) with practical problem solving. It is the applied companion to the Data Science Knowledge Base.

Projects are organized by purpose and maturity, with documentation in English and Brazilian Portuguese. Presentation and build infrastructure belongs to Design System, consumed through an immutable checkout; no library copy or generated site is maintained in this repository. Each project documents dependencies, methodology, validation and limitations; there is no shared Python environment for the entire repository. Inclusion requires review of authorship, data provenance and rights, sensitive information, reproducibility and documentation.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="projects"></a>

### Projects

The portfolio organizes projects into three collections, independently of feature order on the Landing. The registry declares each project's primary and secondary domains: Data Analytics, Econometrics, Market Intelligence and Predictive Modeling.

- [**Selected Projects**](#selected-projects) — Applied case studies addressing real-world business and analytical problems.
- [**Learning Labs**](#learning-labs) — Hands-on projects focused on technical skills and practical implementation.
- [**Independent Experiments**](#independent-experiments) — Exploratory investigations and experimental approaches.

<a id="selected-projects"></a>

#### Selected Projects

The [website showcase](https://eduardojr-pereira.github.io/data-science-portfolio/#selected-works) features projects independently of their collection. The full catalog below retains the Learning Lab classification.

<a id="learning-labs"></a>

#### Learning Labs

| Project | Area and technologies | Resources |
|---|---|---|
| **Bike Sharing — Demand & Operational Insights** | Demand analytics · Regression and model evaluation · `Python` `pandas` `scikit-learn` `Plotly` | [Documentation](./projects/bike_sharing/README.md) · [Source Code](./projects/bike_sharing/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/) |
| **Credit Risk Modeling** | Predictive Modeling · Econometrics · `Python` `pandas` `NumPy` `scikit-learn` `statsmodels` `Matplotlib` `Plotly` | [Documentation](./projects/credit_risk_modeling/README.md) · [Source Code](./projects/credit_risk_modeling/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/credit_risk_modeling/reports/) |
| **Hangman — Natural Language Processing & Probability** | Natural Language Processing · Probability · `Python` `JavaScript` `Matplotlib` `Plotly` | [Documentation](./projects/python_hangman_game/README.md) · [Source Code](./projects/python_hangman_game/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/) |
| **Iris Species Classification** | Predictive Modeling · Data Analytics · `Python` `pandas` `NumPy` `scikit-learn` `Matplotlib` `Plotly` `JavaScript` | [Documentation](./projects/iris_species_classification/README.md) · [Source Code](./projects/iris_species_classification/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/) |
| **Breast Cancer Classification** | Predictive Modeling · Machine Learning · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentation](./projects/breast_cancer_classification/README.md) · [Source Code](./projects/breast_cancer_classification/) |
| **Cardiovascular Patient Segmentation** | Machine Learning · Data Analytics · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentation](./projects/cardiovascular_patient_segmentation/README.md) · [Source Code](./projects/cardiovascular_patient_segmentation/) |
| **Diabetes Screening and Risk Factor Analysis** | Data Analytics · Econometrics · Predictive Modeling · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentation](./projects/diabetes_screening_and_risk_factor_analysis/README.md) · [Source Code](./projects/diabetes_screening_and_risk_factor_analysis/) · [Live Demo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html) |
| **Labor Market and Wage Modeling** | Econometrics · Data Analytics · Predictive Modeling · `Python` `pandas` `NumPy` `Plotly` | [Documentation](./projects/labor_market_and_wage_modeling/README.md) · [Source Code](./projects/labor_market_and_wage_modeling/) |
| **Wine Data Analysis** | Data Analytics · Econometrics · Predictive Modeling · `Python` `pandas` `scikit-learn` `Plotly` | [Documentation](./projects/wine_data_analysis/README.md) · [Source Code](./projects/wine_data_analysis/) |

Bike Sharing examines historical daily and hourly demand patterns, rider segments and time-aware model evaluation. Credit Risk Modeling examines default, financial profiles, econometric analysis, probability calibration and decisions under hypothetical costs. Hangman compares four probabilistic guessing strategies in 24,000 controlled games. Iris introduces multiclass classification, PCA, clustering and interactive browser-based inference. Breast Cancer Classification compares retrospective diagnostic classifiers using nested validation; it is not a clinical tool.

> [!CAUTION]
> Results are retrospective. They are not validated production forecasts or real credit decisions. Consult the project READMEs for methodology, evidence and reproducibility limitations.

<a id="independent-experiments"></a>

#### Independent Experiments

No experiment is registered in this collection.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="directory-structure"></a>

### Directory Structure

<details>
<summary><strong>Repository tree</strong></summary>

```text
data-science-portfolio/
├── .github/
│   ├── dependabot.yml
│   └── workflows/
│       ├── ci.yml
│       └── pages.yml
├── .gitignore
├── config/
│   └── registry.json
├── data_acquisition/
│   ├── __init__.py
│   ├── contract.md
│   ├── snapshots.py
│   └── tests/
│       └── test_snapshots.py
├── independent_experiments/
│   └── .gitkeep
├── LICENSE-CODE.txt
├── projects/
│   ├── bike_sharing/
│   │   ├── bike_sharing_analysis.ipynb
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── datasets/
│   │   │   ├── day.csv
│   │   │   └── hour.csv
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── plot_composition.json
│   │   │   │   ├── plot_corr.json
│   │   │   │   ├── plot_cv.json
│   │   │   │   ├── plot_demand.json
│   │   │   │   ├── plot_holdout.json
│   │   │   │   ├── plot_hourly_cv.json
│   │   │   │   ├── plot_hourly_errors.json
│   │   │   │   ├── plot_hourly_heatmap.json
│   │   │   │   ├── plot_hourly_holdout.json
│   │   │   │   ├── plot_hourly_profile.json
│   │   │   │   ├── plot_hourly_workday.json
│   │   │   │   ├── plot_importance.json
│   │   │   │   ├── plot_residuals.json
│   │   │   │   ├── plot_seasonality.json
│   │   │   │   ├── plot_weather.json
│   │   │   │   ├── plot_weekday.json
│   │   │   │   └── pt-BR/
│   │   │   │       ├── plot_composition.json
│   │   │   │       ├── plot_corr.json
│   │   │   │       ├── plot_cv.json
│   │   │   │       ├── plot_demand.json
│   │   │   │       ├── plot_holdout.json
│   │   │   │       ├── plot_hourly_cv.json
│   │   │   │       ├── plot_hourly_errors.json
│   │   │   │       ├── plot_hourly_heatmap.json
│   │   │   │       ├── plot_hourly_holdout.json
│   │   │   │       ├── plot_hourly_profile.json
│   │   │   │       ├── plot_hourly_workday.json
│   │   │   │       ├── plot_importance.json
│   │   │   │       ├── plot_residuals.json
│   │   │   │       ├── plot_seasonality.json
│   │   │   │       ├── plot_weather.json
│   │   │   │       └── plot_weekday.json
│   │   │   ├── hourly/
│   │   │   │   ├── figures/
│   │   │   │   ├── metrics.json
│   │   │   │   └── tables/
│   │   │   │       ├── hourly_holdout_predictions.csv
│   │   │   │       ├── hourly_model_comparison.csv
│   │   │   │       └── mean_rentals_by_hour.csv
│   │   │   ├── metrics.json
│   │   │   └── tables/
│   │   │       ├── holdout_predictions.csv
│   │   │       ├── model_comparison.csv
│   │   │       └── random_forest_feature_importance.csv
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── requirements_interactive.txt
│   │   ├── requirements_validation.txt
│   │   ├── tests/
│   │   │   └── test_chart_specs.py
│   │   └── translations.json
│   ├── breast_cancer_classification/
│   │   ├── breast_cancer_classification.ipynb
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── calibration_curves.json
│   │   │   │   ├── class_distribution.json
│   │   │   │   ├── fold_comparison.json
│   │   │   │   ├── permutation_importance.json
│   │   │   │   ├── precision_recall_curves.json
│   │   │   │   ├── pt-BR/
│   │   │   │   │   ├── calibration_curves.json
│   │   │   │   │   ├── class_distribution.json
│   │   │   │   │   ├── fold_comparison.json
│   │   │   │   │   ├── permutation_importance.json
│   │   │   │   │   ├── precision_recall_curves.json
│   │   │   │   │   ├── roc_curves.json
│   │   │   │   │   └── selected_confusion.json
│   │   │   │   ├── roc_curves.json
│   │   │   │   └── selected_confusion.json
│   │   │   └── tables/
│   │   │       ├── calibration_bins.csv
│   │   │       ├── class_distribution.csv
│   │   │       ├── confusion_matrix.csv
│   │   │       ├── feature_summary.csv
│   │   │       ├── fold_metrics.csv
│   │   │       ├── inner_selection.csv
│   │   │       ├── metrics.csv
│   │   │       └── permutation_importance.csv
│   │   ├── prepare_data.py
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── tests/
│   │   │   └── test_saved_evidence.py
│   │   └── translations.json
│   ├── cardiovascular_patient_segmentation/
│   │   ├── cardio_analysis.py
│   │   ├── cardiovascular_patient_segmentation.ipynb
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── center_coverage.json
│   │   │   │   ├── dbscan_noise.json
│   │   │   │   ├── hierarchical_dendrogram.json
│   │   │   │   ├── kmeans_objective.json
│   │   │   │   ├── kmedoids_objective.json
│   │   │   │   ├── median_ari_euclidean.json
│   │   │   │   ├── median_ari_gower.json
│   │   │   │   ├── pt-BR/
│   │   │   │   │   ├── center_coverage.json
│   │   │   │   │   ├── dbscan_noise.json
│   │   │   │   │   ├── hierarchical_dendrogram.json
│   │   │   │   │   ├── kmeans_objective.json
│   │   │   │   │   ├── kmedoids_objective.json
│   │   │   │   │   ├── median_ari_euclidean.json
│   │   │   │   │   ├── median_ari_gower.json
│   │   │   │   │   ├── silhouette_euclidean.json
│   │   │   │   │   └── silhouette_gower.json
│   │   │   │   ├── silhouette_euclidean.json
│   │   │   │   └── silhouette_gower.json
│   │   │   └── tables/
│   │   │       ├── associations.csv
│   │   │       ├── cluster_summary.csv
│   │   │       ├── coverage.csv
│   │   │       ├── model_metrics.csv
│   │   │       ├── sensitivity.csv
│   │   │       └── stability_summary.csv
│   │   ├── prepare_data.py
│   │   ├── project.json
│   │   ├── public_outputs.py
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── tests/
│   │   │   └── test_saved_evidence.py
│   │   └── translations.json
│   ├── credit_risk_modeling/
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── credit_risk_modeling.ipynb
│   │   ├── datasets/
│   │   │   └── credit_card_default.xls
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── ablation.json
│   │   │   │   ├── capacity_tradeoff.json
│   │   │   │   ├── class_weights.json
│   │   │   │   ├── ensemble_differences.json
│   │   │   │   ├── initial_benchmark.json
│   │   │   │   ├── monthly_finances.json
│   │   │   │   ├── odds_ratios.json
│   │   │   │   ├── permutation_importance.json
│   │   │   │   ├── policy_costs.json
│   │   │   │   ├── pt-BR/
│   │   │   │   │   ├── ablation.json
│   │   │   │   │   ├── capacity_tradeoff.json
│   │   │   │   │   ├── class_weights.json
│   │   │   │   │   ├── ensemble_differences.json
│   │   │   │   │   ├── initial_benchmark.json
│   │   │   │   │   ├── monthly_finances.json
│   │   │   │   │   ├── odds_ratios.json
│   │   │   │   │   ├── permutation_importance.json
│   │   │   │   │   ├── policy_costs.json
│   │   │   │   │   ├── rating_diagnostics.json
│   │   │   │   │   ├── reliability.json
│   │   │   │   │   ├── sensitivity.json
│   │   │   │   │   ├── status_rates.json
│   │   │   │   │   └── subgroup_gaps.json
│   │   │   │   ├── rating_diagnostics.json
│   │   │   │   ├── reliability.json
│   │   │   │   ├── sensitivity.json
│   │   │   │   ├── status_rates.json
│   │   │   │   └── subgroup_gaps.json
│   │   │   └── tables/
│   │   │       ├── ablation.csv
│   │   │       ├── class_weights.csv
│   │   │       ├── development_class_distribution.csv
│   │   │       ├── ensemble_comparison.csv
│   │   │       ├── ensemble_differences.csv
│   │   │       ├── extraction_manifest.json
│   │   │       ├── holdout_capacity.csv
│   │   │       ├── holdout_metrics.csv
│   │   │       ├── holdout_policy_costs.csv
│   │   │       ├── holdout_ratings.csv
│   │   │       ├── holdout_reliability.csv
│   │   │       ├── holdout_scenarios.csv
│   │   │       ├── holdout_sensitivity.csv
│   │   │       ├── holdout_subgroup_gaps.csv
│   │   │       ├── initial_feature_comparison.csv
│   │   │       ├── monthly_finances.csv
│   │   │       ├── odds_ratios.csv
│   │   │       ├── partitions.csv
│   │   │       ├── permutation_importance.csv
│   │   │       ├── status_rates.csv
│   │   │       └── threshold_subgroup_gaps.csv
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── tests/
│   │   │   └── test_saved_evidence.py
│   │   └── translations.json
│   ├── diabetes_screening_and_risk_factor_analysis/
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── diabetes_analysis.py
│   │   ├── diabetes_screening_and_risk_factor_analysis.ipynb
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── benchmark.json
│   │   │   │   ├── fasting_age_performance.json
│   │   │   │   ├── fasting_ap.json
│   │   │   │   ├── fasting_calibration.json
│   │   │   │   ├── fasting_importance.json
│   │   │   │   ├── fasting_pr.json
│   │   │   │   ├── fasting_roc.json
│   │   │   │   ├── mec_ap.json
│   │   │   │   ├── odds_ratios.json
│   │   │   │   ├── prevalence_age.json
│   │   │   │   ├── prevalence_bmi.json
│   │   │   │   └── pt-BR/
│   │   │   │       ├── benchmark.json
│   │   │   │       ├── fasting_age_performance.json
│   │   │   │       ├── fasting_ap.json
│   │   │   │       ├── fasting_calibration.json
│   │   │   │       ├── fasting_importance.json
│   │   │   │       ├── fasting_pr.json
│   │   │   │       ├── fasting_roc.json
│   │   │   │       ├── mec_ap.json
│   │   │   │       ├── odds_ratios.json
│   │   │   │       ├── prevalence_age.json
│   │   │   │       └── prevalence_bmi.json
│   │   │   └── tables/
│   │   │       ├── benchmark.csv
│   │   │       ├── calibration_bins.csv
│   │   │       ├── cohort_flow.csv
│   │   │       ├── curve_grid.csv
│   │   │       ├── fold_metrics.csv
│   │   │       ├── metrics.csv
│   │   │       ├── missing_features.csv
│   │   │       ├── odds_ratios.csv
│   │   │       ├── paired_deltas.csv
│   │   │       ├── permutation_importance.csv
│   │   │       ├── prevalence.csv
│   │   │       ├── subgroup_metrics.csv
│   │   │       └── survey_domains.csv
│   │   ├── prepare_data.py
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── survey_design.py
│   │   ├── tests/
│   │   │   └── test_saved_evidence.py
│   │   └── translations.json
│   ├── iris_species_classification/
│   │   ├── content/
│   │   │   ├── inference_model.json
│   │   │   ├── interactive_lab.css
│   │   │   ├── interactive_lab.js
│   │   │   └── project_content.html
│   │   ├── iris_species_classification.ipynb
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── cluster_evaluation.json
│   │   │   │   ├── cluster_projection.json
│   │   │   │   ├── confusion_matrix.json
│   │   │   │   ├── correlation_matrix.json
│   │   │   │   ├── decision_boundaries.json
│   │   │   │   ├── decision_tree.json
│   │   │   │   ├── feature_boxplots.json
│   │   │   │   ├── feature_distributions.json
│   │   │   │   ├── knn_validation.json
│   │   │   │   ├── model_comparison.json
│   │   │   │   ├── pairplot.json
│   │   │   │   ├── pca_explained_variance.json
│   │   │   │   ├── pca_projection_2d.json
│   │   │   │   ├── pca_projection_3d.json
│   │   │   │   ├── petal_scatter.json
│   │   │   │   └── pt-BR/
│   │   │   │       ├── cluster_evaluation.json
│   │   │   │       ├── cluster_projection.json
│   │   │   │       ├── confusion_matrix.json
│   │   │   │       ├── correlation_matrix.json
│   │   │   │       ├── decision_boundaries.json
│   │   │   │       ├── decision_tree.json
│   │   │   │       ├── feature_boxplots.json
│   │   │   │       ├── feature_distributions.json
│   │   │   │       ├── knn_validation.json
│   │   │   │       ├── model_comparison.json
│   │   │   │       ├── pairplot.json
│   │   │   │       ├── pca_explained_variance.json
│   │   │   │       ├── pca_projection_2d.json
│   │   │   │       ├── pca_projection_3d.json
│   │   │   │       └── petal_scatter.json
│   │   │   └── tables/
│   │   │       ├── class_distribution.csv
│   │   │       ├── classification_report.csv
│   │   │       ├── cluster_evaluation.csv
│   │   │       ├── cluster_species_comparison.csv
│   │   │       ├── confusion_matrix.csv
│   │   │       ├── correlation_matrix.csv
│   │   │       ├── cross_validation_results.csv
│   │   │       ├── data_quality.csv
│   │   │       ├── descriptive_statistics.csv
│   │   │       ├── holdout_metrics.csv
│   │   │       ├── knn_validation.csv
│   │   │       ├── pca_explained_variance.csv
│   │   │       └── statistics_by_species.csv
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── tests/
│   │   │   ├── test_chart_specs.py
│   │   │   ├── test_saved_evidence.py
│   │   │   └── test_web.py
│   │   └── translations.json
│   ├── labor_market_and_wage_modeling/
│   │   ├── content/
│   │   │   └── project_content.html
│   │   ├── labor_market_and_wage_modeling.ipynb
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── decomposition.json
│   │   │   │   ├── employee_proxy.json
│   │   │   │   ├── hourly_means.json
│   │   │   │   ├── model_rmse.json
│   │   │   │   ├── pt-BR/
│   │   │   │   │   ├── decomposition.json
│   │   │   │   │   ├── employee_proxy.json
│   │   │   │   │   ├── hourly_means.json
│   │   │   │   │   ├── model_rmse.json
│   │   │   │   │   ├── quantiles.json
│   │   │   │   │   ├── sample_flow.json
│   │   │   │   │   └── schooling.json
│   │   │   │   ├── quantiles.json
│   │   │   │   ├── sample_flow.json
│   │   │   │   └── schooling.json
│   │   │   └── tables/
│   │   │       ├── coefficients.csv
│   │   │       ├── contrasts.csv
│   │   │       ├── covariance_reproduction.csv
│   │   │       ├── domain_diagnostics.csv
│   │   │       ├── hourly_means.csv
│   │   │       ├── model_metrics.csv
│   │   │       ├── oaxaca_blinder.csv
│   │   │       ├── official_benchmark.csv
│   │   │       ├── partitions.csv
│   │   │       ├── position_support.csv
│   │   │       ├── quantiles.csv
│   │   │       ├── rare_position_sensitivity.csv
│   │   │       ├── sample_flow.csv
│   │   │       └── schooling_heterogeneity.csv
│   │   ├── prepare_data.py
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── tests/
│   │   │   └── test_saved_evidence.py
│   │   ├── translations.json
│   │   └── wage_analysis.py
│   ├── python_hangman_game/
│   │   ├── benchmark.py
│   │   ├── content/
│   │   │   ├── game.css
│   │   │   ├── game.js
│   │   │   ├── licenses/
│   │   │   │   └── THIRD-PARTY-NOTICES.txt
│   │   │   ├── project_content.html
│   │   │   └── vocabulary/
│   │   │       ├── en.json
│   │   │       └── pt_br.json
│   │   ├── engine.py
│   │   ├── hangman.ipynb
│   │   ├── hangman.py
│   │   ├── outputs/
│   │   │   ├── figures/
│   │   │   │   ├── cost.json
│   │   │   │   ├── difficulty.json
│   │   │   │   ├── lengths.json
│   │   │   │   ├── presence.json
│   │   │   │   ├── pt-BR/
│   │   │   │   │   ├── cost.json
│   │   │   │   │   ├── difficulty.json
│   │   │   │   │   ├── lengths.json
│   │   │   │   │   ├── presence.json
│   │   │   │   │   ├── vocabulary.json
│   │   │   │   │   ├── wins.json
│   │   │   │   │   └── zipf.json
│   │   │   │   ├── vocabulary.json
│   │   │   │   ├── wins.json
│   │   │   │   └── zipf.json
│   │   │   └── tables/
│   │   │       ├── algorithm_evaluation.csv
│   │   │       └── paired_comparisons.csv
│   │   ├── project.json
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── requirements.txt
│   │   ├── strategies.py
│   │   ├── tests/
│   │   │   ├── test_hangman.py
│   │   │   └── test_web.py
│   │   ├── translations.json
│   │   └── vocabulary.py
│   └── wine_data_analysis/
│       ├── 01_composition_quality.ipynb
│       ├── 02_sensory_consumer.ipynb
│       ├── 03_wine_economics.ipynb
│       ├── 04_market_insights.ipynb
│       ├── content/
│       │   └── project_content.html
│       ├── docs/
│       │   └── scientific_protocol.md
│       ├── outputs/
│       │   ├── figures/
│       │   │   ├── cultivar_centroids.json
│       │   │   ├── leakage_diagnostic.json
│       │   │   ├── pca_variance.json
│       │   │   ├── pt-BR/
│       │   │   │   ├── cultivar_centroids.json
│       │   │   │   ├── leakage_diagnostic.json
│       │   │   │   ├── pca_variance.json
│       │   │   │   ├── quality_benchmark.json
│       │   │   │   ├── quality_recall.json
│       │   │   │   ├── retail_class_summary.json
│       │   │   │   ├── retail_specifications.json
│       │   │   │   ├── sensory_omnibus.json
│       │   │   │   └── wtp_distribution.json
│       │   │   ├── quality_benchmark.json
│       │   │   ├── quality_recall.json
│       │   │   ├── retail_class_summary.json
│       │   │   ├── retail_specifications.json
│       │   │   ├── sensory_omnibus.json
│       │   │   └── wtp_distribution.json
│       │   ├── metrics.json
│       │   └── tables/
│       │       ├── chemical_correlations.csv
│       │       ├── cultivar_centroids.csv
│       │       ├── cultivar_confusion.csv
│       │       ├── information_common_support.csv
│       │       ├── knowledge_correlations.csv
│       │       ├── leakage_diagnostic.csv
│       │       ├── pca_variance.csv
│       │       ├── quality_benchmark.csv
│       │       ├── quality_by_type.csv
│       │       ├── quality_continuous.csv
│       │       ├── quality_recall.csv
│       │       ├── retail_class_coefficients.csv
│       │       ├── retail_class_summary.csv
│       │       ├── retail_specifications.csv
│       │       ├── sensory_omnibus.csv
│       │       ├── sensory_pairs.csv
│       │       ├── temporal_response_coverage.csv
│       │       ├── wtp_distribution.csv
│       │       ├── wtp_gamma.csv
│       │       └── wtp_logit.csv
│       ├── project.json
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── requirements.txt
│       ├── tests/
│       │   └── test_editorial.py
│       └── translations.json
├── README.md
└── README.pt-BR.md
```

</details>

Each project has its own documentation and structure. **Responsibility — `config/registry.json`:** declares stable IDs, source paths, collections, publication selection, feature order and optional public route overrides; conventional routes resolve from source paths. **Boundaries:** no institutional editorial copy, media, evidence or runtime logic. Design System owns institutional content. The builder derives the site plan in memory; no independent authorial plan is maintained. Featured projects consume the original declared charts and saved artifacts.

- `config/` — Holds the single ordered project registry (`registry.json`); individual `project.json` files own bilingual metadata and references to existing documentation and notebooks.
- Shared presentation infrastructure and site composition belong to Design System. The GitHub Pages workflow uses an explicit immutable Design System commit and requires publication authorization.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="related-repositories"></a>

### Related Repositories

| Repository | Purpose |
|---|---|
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Study notebooks, guides and technical reference materials |
| [Design System](https://github.com/eduardojr-pereira/design-system) | Visual identity, shared components and presentation infrastructure |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

**Wine Data Analysis:** derived aggregates from UCI Wine and Wine Quality and Mendeley Data (CC BY 4.0); British Columbia Liquor Distribution Branch (Open Government Licence – British Columbia). Contains information licensed under the Open Government Licence – British Columbia. No raw data, individual records or European results are redistributed. See [full attribution](./projects/wine_data_analysis/README.md#references).

**PNAD Contínua — Q3 2026:** source IBGE, Continuous National Household Sample Survey. Original aggregate analytical results are attributed to IBGE; microdata, individual weights and original source documentation are not redistributed. The privacy policy is not a redistribution license. See the [project documentation](./projects/labor_market_and_wage_modeling/README.md) and [shared acquisition contract](./data_acquisition/contract.md).

**NHANES 2021–2023:** source CDC/NCHS, National Health and Nutrition Examination Survey, August 2021–August 2023. The [NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html) applies; Portfolio licenses do not override third-party terms. The project distributes aggregate results only, without microdata or individual predictions. See the [project documentation](./projects/diabetes_screening_and_risk_factor_analysis/README.md) and [shared acquisition contract](./data_acquisition/contract.md).

**Hangman lexical data:** adaptations of wordfreq data are governed by CC BY-SA 4.0 to the extent of licensable rights, with original third-party notices. The noncommercial restriction for original editorial content does not apply to these data. See the [project data license and notices](./projects/python_hangman_game/content/licenses/THIRD-PARTY-NOTICES.txt).

These licenses apply only where the author holds the necessary rights; code and editorial content may have different licenses.

Mixed files follow the applicable license for each part: original executable code under MIT and original editorial content under CC BY-NC 4.0, where the author holds the necessary rights. Third-party materials retain their respective terms. EP visual identity assets are subject to the [brand identity terms](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#brand-identity).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Source code</strong> | Original scripts, notebook code, tests and report implementation.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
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
