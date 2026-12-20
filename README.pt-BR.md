<a id="readme-top"></a>

<p align="center"><a href="./README.md">Read in English</a></p>

<div align="center">

# Portfólio de Ciência de Dados

*Economia, Ciência de Dados e Analytics aplicados a problemas de negócio.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><strong>Explorar o portfólio interativo</strong></a></p>

<div align="center">

[Visão Geral](#overview) · [Projetos](#projects) · [Estrutura de Diretórios](#directory-structure)<br>
[Repositórios Relacionados](#related-repositories) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Este portfólio reúne projetos de Ciência de Dados e Analytics que conectam minha formação em Ciências Econômicas (UFV) e pós-graduação em Ciência de Dados (PUC) à resolução de problemas práticos. É o complemento aplicado da Base de Conhecimento em Ciência de Dados.

Os projetos são organizados por finalidade e maturidade, com documentação em inglês e português brasileiro. A infraestrutura de apresentação e build pertence ao Design System, consumido por checkout imutável; nenhuma cópia da biblioteca ou site gerado é mantida neste repositório. Cada projeto documenta dependências, metodologia, validação e limitações; não há um ambiente Python único para todo o repositório. A inclusão de trabalhos exige revisão de autoria, procedência e direitos dos dados, informações sensíveis, reprodutibilidade e documentação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="projects"></a>

### Projetos

O portfólio organiza projetos em três coleções, independentes da ordem de destaque na Landing. O registro declara o domínio principal e os domínios secundários de cada projeto: Análise de Dados, Econometria, Inteligência de Mercado e Modelagem Preditiva.

- [**Projetos Selecionados**](#selected-projects) — Estudos de caso aplicados a problemas reais de negócio e análise de dados.
- [**Laboratórios de Aprendizado**](#learning-labs) — Projetos práticos voltados ao desenvolvimento de competências técnicas e à implementação de soluções.
- [**Experimentos Independentes**](#independent-experiments) — Investigações exploratórias e abordagens experimentais.

<a id="selected-projects"></a>

#### Projetos Selecionados

A [vitrine do website](https://eduardojr-pereira.github.io/data-science-portfolio/#selected-works) destaca projetos independentemente de sua coleção. O catálogo completo abaixo preserva a classificação como Laboratórios de Aprendizado.

<a id="learning-labs"></a>

#### Laboratórios de Aprendizado

| Projeto | Área e tecnologias | Recursos |
|---|---|---|
| **Bike Sharing — Demanda e Análise Operacional** | Análise de demanda · Regressão e avaliação de modelos · `Python` `pandas` `scikit-learn` `Plotly` | [Documentação](./projects/bike_sharing/README.pt-BR.md) · [Código-fonte](./projects/bike_sharing/) · [Demonstração online](https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/) |
| **Credit Risk Modeling** | Modelagem Preditiva · Econometria · `Python` `pandas` `NumPy` `scikit-learn` `statsmodels` `Matplotlib` `Plotly` | [Documentação](./projects/credit_risk_modeling/README.pt-BR.md) · [Código-fonte](./projects/credit_risk_modeling/) · [Demonstração online](https://eduardojr-pereira.github.io/data-science-portfolio/projects/credit_risk_modeling/reports/) |
| **Jogo da Forca — Processamento de Linguagem Natural e Probabilidade** | Processamento de Linguagem Natural · Probabilidade · `Python` `JavaScript` `Matplotlib` `Plotly` | [Documentação](./projects/python_hangman_game/README.pt-BR.md) · [Código-fonte](./projects/python_hangman_game/) · [Demonstração online](https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/) |
| **Classificação de Espécies de Iris** | Modelagem Preditiva · Análise de Dados · `Python` `pandas` `NumPy` `scikit-learn` `Matplotlib` `Plotly` `JavaScript` | [Documentação](./projects/iris_species_classification/README.pt-BR.md) · [Código-fonte](./projects/iris_species_classification/) · [Demonstração online](https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/) |
| **Classificação de Câncer de Mama** | Modelagem Preditiva · Aprendizado de Máquina · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentação](./projects/breast_cancer_classification/README.pt-BR.md) · [Código-fonte](./projects/breast_cancer_classification/) |
| **Segmentação de Pacientes Cardiovasculares** | Aprendizado de Máquina · Análise de Dados · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentação](./projects/cardiovascular_patient_segmentation/README.pt-BR.md) · [Código-fonte](./projects/cardiovascular_patient_segmentation/) |
| **Triagem de Diabetes e Análise de Fatores de Risco** | Análise de Dados · Econometria · Modelagem Preditiva · `Python` `pandas` `NumPy` `scikit-learn` `Plotly` | [Documentação](./projects/diabetes_screening_and_risk_factor_analysis/README.pt-BR.md) · [Código-fonte](./projects/diabetes_screening_and_risk_factor_analysis/) · [Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html) |
| **Mercado de Trabalho e Modelagem de Rendimentos** | Econometria · Análise de Dados · Modelagem Preditiva · `Python` `pandas` `NumPy` `Plotly` | [Documentação](./projects/labor_market_and_wage_modeling/README.pt-BR.md) · [Código-fonte](./projects/labor_market_and_wage_modeling/) |
| **Análise de Dados de Vinhos** | Análise de Dados · Econometria · Modelagem Preditiva · `Python` `pandas` `scikit-learn` `Plotly` | [Documentação](./projects/wine_data_analysis/README.pt-BR.md) · [Código-fonte](./projects/wine_data_analysis/) |

Bike Sharing analisa padrões históricos de demanda diária e horária, segmentos de usuários e avaliação temporal de modelos. Credit Risk Modeling investiga inadimplência, perfis financeiros, análise econométrica, calibração de probabilidades e decisões sob custos hipotéticos. O Jogo da Forca compara quatro estratégias probabilísticas de adivinhação em 24.000 partidas controladas. Iris apresenta classificação multiclasse, PCA, agrupamento e inferência interativa no navegador. A classificação de câncer de mama compara classificadores diagnósticos retrospectivos por validação aninhada; não é uma ferramenta clínica.

> [!CAUTION]
> Os resultados são retrospectivos. Não constituem previsões validadas para produção ou decisões de crédito reais. Consulte a metodologia, as evidências e as limitações de reprodução nos READMEs dos projetos.

<a id="independent-experiments"></a>

#### Experimentos Independentes

Nenhum experimento está registrado nesta coleção.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="directory-structure"></a>

### Estrutura de Diretórios

<details>
<summary><strong>Árvore do repositório</strong></summary>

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

Cada projeto possui documentação e estrutura próprias. **Responsabilidade — `config/registry.json`:** declara IDs estáveis, caminhos de origem, coleções, inclusão no build, ordem de destaque e rotas públicas opcionais; as rotas convencionais são derivadas dos caminhos de origem. **Limites:** sem texto institucional, mídias, evidências ou lógica de runtime. O EP Brand é a fonte institucional canônica. O builder deriva o plano em memória; não há plano autoral independente. Os destaques consomem os gráficos declarados e artefatos salvos originais.

- `config/` — Contém o único registro ordenado de projetos (`registry.json`); `project.json` define metadados bilíngues e referências à documentação e aos notebooks existentes.
- A infraestrutura compartilhada de apresentação e a composição do site pertencem ao Design System. O workflow do GitHub Pages utiliza um commit imutável explícito do EP e exige autorização de publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="related-repositories"></a>

### Repositórios Relacionados

| Repositório | Finalidade |
|---|---|
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Notebooks de estudo, guias e materiais de referência técnica |
| [Design System](https://github.com/eduardojr-pereira/design-system) | Identidade visual, componentes compartilhados e infraestrutura de apresentação |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

**Wine Data Analysis:** agregados de UCI Wine e Wine Quality e Mendeley Data (CC BY 4.0); British Columbia Liquor Distribution Branch (Open Government Licence – British Columbia). Contém informações licenciadas sob a Open Government Licence – British Columbia. Não redistribui dados brutos, registros individuais ou resultados europeus. Consulte a [atribuição completa](./projects/wine_data_analysis/README.pt-BR.md#references).

**PNAD Contínua — 3º trimestre de 2026:** fonte IBGE, Pesquisa Nacional por Amostra de Domicílios Contínua. Resultados agregados de análise própria, com atribuição; microdados, pesos individuais e documentação original não são redistribuídos. A política de privacidade não constitui licença de redistribuição. Consulte a [documentação do projeto](./projects/labor_market_and_wage_modeling/README.pt-BR.md) e o [contrato compartilhado de aquisição](./data_acquisition/contract.md).

**NHANES 2021–2023:** fonte CDC/NCHS, National Health and Nutrition Examination Survey, agosto de 2021 a agosto de 2023. Aplica-se o [NCHS Data User Agreement](https://www.cdc.gov/nchs/policy/data-user-agreement.html); as licenças autorais do portfólio não substituem os termos de terceiros. O projeto distribui apenas resultados agregados, sem microdados ou predições individuais. Consulte a [documentação do projeto](./projects/diabetes_screening_and_risk_factor_analysis/README.pt-BR.md) e o [contrato compartilhado de aquisição](./data_acquisition/contract.md).

**Dados lexicais do Jogo da Forca:** as adaptações dos dados wordfreq seguem CC BY-SA 4.0 na extensão dos direitos licenciáveis, com os avisos originais de terceiros. Não estão sujeitas à restrição não comercial do conteúdo editorial autoral. Consulte a [licença e os avisos do projeto](./projects/python_hangman_game/content/licenses/THIRD-PARTY-NOTICES.txt).

Estas licenças se aplicam somente aos materiais sobre os quais o autor detém os direitos necessários; código e conteúdo editorial podem estar sujeitos a licenças distintas.

Arquivos de conteúdo misto seguem a licença aplicável a cada parte: código executável autoral sob MIT e conteúdo editorial autoral sob CC BY-NC 4.0, quando o autor detém os direitos necessários. Materiais de terceiros mantêm seus respectivos termos. Os ativos da identidade visual EP estão sujeitos aos [termos da identidade visual](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#brand-identity).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts autorais, código dos notebooks, testes e implementação dos relatórios.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Conteúdo editorial e analítico</strong> | READMEs, explicações, estudos de caso, narrativas dos relatórios e conteúdo visual autoral.</td>
</tr>
<tr>
<td align="center" valign="middle">Termos de terceiros</td>
<td valign="middle"><strong>Conteúdo externo</strong> | Datasets, imagens, marcas e outros recursos; aplicam-se os respectivos termos de uso.</td>
</tr>
</table>

> [!WARNING]
> Dados de terceiros, bibliotecas e componentes do EP Brand mantêm seus respectivos termos de licença. Verifique a procedência, os direitos de redistribuição e os avisos aplicáveis antes de publicar novos projetos ou dados.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="Logo EP" height="90"></a>

Vamos trocar ideias sobre ciência de dados.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="E-mail" height="48"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="48"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="48"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="48"></a>

<a href="mailto:eduardojr.pereira@gmail.com">E-mail</a> · <a href="https://www.linkedin.com/in/eduardo-jr-pereira/">LinkedIn</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a> · <a href="https://discord.com/users/533043855122235393">Discord</a>

</div>

<!-- EP-FOOTER:END -->
