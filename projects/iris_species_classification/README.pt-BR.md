<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Classificação de Espécies Iris

*Uma introdução à Ciência de Dados e ao Aprendizado de Máquina*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/index.html"><strong>Explore o projeto interativo</strong></a></p>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Interpretação](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation) · [Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Este laboratório introdutório explora a classificação multiclasse de espécies Iris a partir de quatro medidas de flores. O conjunto de dados é a variante incluída no scikit-learn. O notebook integra estatística descritiva, exploração, aprendizado supervisionado, PCA, agrupamento e exercícios guiados.

| Indicador | Valor |
|---|---:|
| Observações | 150 |
| Perfis distintos | 149 |
| Classes | 3 |
| Treinamento / teste reservado | 120 / 30 |
| Folds de desenvolvimento | 5 |
| Figuras / tabelas do notebook | 15 / 13 |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

1. Verificar dimensões, valores ausentes e perfis idênticos.
2. Agrupar perfis repetidos antes da separação estratificada e dos cinco folds de desenvolvimento.
3. Explorar as observações de treinamento; ajustar pré-processamento dentro dos folds.
4. Comparar sete classificadores supervisionados pelo F1 macro médio, com desempate fixo.
5. Reproduzir o modelo selecionado no conjunto de teste reservado.
6. Ajustar PCA e K-Means somente no treinamento.

<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução analítica

`pandas`

> Dados e tabelas

`NumPy`

> Processamento numérico

`scikit-learn`

> Pré-processamento, modelos e validação

`Plotly`

> Gráficos interativos

`JupyterLab`

> Execução e inspeção do notebook

`JavaScript`

> Inferência no navegador

`HTML5`

> Composição do relatório

`CSS`

> Estilos responsivos do laboratório

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Interpretação

| Métrica | Valor |
|---|---:|
| Classificador selecionado | Regressão logística |
| F1 macro médio de desenvolvimento | 0,974967 |
| Acurácia no teste | 0,900000 |
| F1 macro no teste | 0,899749 |
| Dois primeiros componentes da PCA | 95,9895% |
| Maior índice silhouette | 0,570962 (K=2) |

Regressão logística e SVM empatam no F1 macro de desenvolvimento; a ordem predefinida resolve o empate. O classificador selecionado acerta 27 das 30 observações reservadas. Dois grupos maximizam o silhouette examinado; três grupos são apresentados para fins didáticos. A partição reservada já foi examinada, e o dataset histórico público é pequeno: os resultados não estabelecem generalização externa. As probabilidades não foram calibradas independentemente.

<details>
<summary><strong>Limitações e próximos passos</strong></summary>

Dados históricos pequenos; o teste reservado já foi examinado e não constitui validação externa independente. As probabilidades não foram calibradas independentemente.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do Projeto

[Notebook](./iris_species_classification.ipynb) · [Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/index.html)

| Recurso | Finalidade |
|---|---|
| [Notebook](./iris_species_classification.ipynb) | Análise executada e outputs preservados |
| [Testes](./tests/) | Evidências, gráficos e navegador |
| [Requisitos](./requirements.txt) | Versões do ambiente de referência |

<a id="contents"></a>

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
iris_species_classification/
├── content/
│   ├── inference_model.json
│   ├── interactive_lab.css
│   ├── interactive_lab.js
│   └── project_content.html
├── iris_species_classification.ipynb
├── outputs/
│   ├── figures/
│   │   ├── cluster_evaluation.json
│   │   ├── cluster_projection.json
│   │   ├── confusion_matrix.json
│   │   ├── correlation_matrix.json
│   │   ├── decision_boundaries.json
│   │   ├── decision_tree.json
│   │   ├── feature_boxplots.json
│   │   ├── feature_distributions.json
│   │   ├── knn_validation.json
│   │   ├── model_comparison.json
│   │   ├── pairplot.json
│   │   ├── pca_explained_variance.json
│   │   ├── pca_projection_2d.json
│   │   ├── pca_projection_3d.json
│   │   ├── petal_scatter.json
│   │   └── pt-BR/
│   │       ├── cluster_evaluation.json
│   │       ├── cluster_projection.json
│   │       ├── confusion_matrix.json
│   │       ├── correlation_matrix.json
│   │       ├── decision_boundaries.json
│   │       ├── decision_tree.json
│   │       ├── feature_boxplots.json
│   │       ├── feature_distributions.json
│   │       ├── knn_validation.json
│   │       ├── model_comparison.json
│   │       ├── pairplot.json
│   │       ├── pca_explained_variance.json
│   │       ├── pca_projection_2d.json
│   │       ├── pca_projection_3d.json
│   │       └── petal_scatter.json
│   └── tables/
│       ├── class_distribution.csv
│       ├── classification_report.csv
│       ├── cluster_evaluation.csv
│       ├── cluster_species_comparison.csv
│       ├── confusion_matrix.csv
│       ├── correlation_matrix.csv
│       ├── cross_validation_results.csv
│       ├── data_quality.csv
│       ├── descriptive_statistics.csv
│       ├── holdout_metrics.csv
│       ├── knn_validation.csv
│       ├── pca_explained_variance.csv
│       └── statistics_by_species.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   ├── test_chart_specs.py
│   ├── test_saved_evidence.py
│   └── test_web.py
└── translations.json
```

</details>

O Laboratório Interativo executa a regressão logística congelada inteiramente no navegador. O StandardScaler e os coeficientes multinomiais são exportados do reajuste somente no treino; as probabilidades estimadas não são calibradas independentemente.

O relatório utiliza o builder canônico EP e o adaptador Plotly compartilhado. O notebook é responsável pelos exports analíticos; o relatório não treina modelos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

O relatório exibe 14 das 15 figuras nativas. O pairplot permanece como evidência científica salva e não é montado no website.

**Visualização científica.** O notebook produz autonomamente figuras Plotly nativas em inglês a partir dos seus insumos analíticos, em um diretório isolado. O relatório consome essas figuras e as traduções correspondentes em português brasileiro. Os PNGs históricos são preservados no arquivo de evidências original, não utilizados como insumos. O notebook não exige checkout do Design System.

Utilize um ambiente Python compatível existente ou configure intencionalmente um conforme `requirements.txt`. Copie o projeto para fora do Git, abra o notebook no diretório isolado e selecione **Restart Kernel → Run All Cells**. Não é necessário baixar o dataset nem utilizar checkout do Design System.

A execução registrada utiliza Python 3.14.4. As versões das bibliotecas constam de `requirements.txt`. A reexecução grava em `outputs/` na cópia isolada. O builder constitui etapa de validação separada; a publicação requer aceite.

Compare os resultados antes de substituir qualquer arquivo versionado. O notebook grava os outputs somente na cópia isolada. Para o site, siga o [contrato do builder](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.pt-BR.md).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 23 células de código em uma execução integral isolada do notebook. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

A reprodução local compara os índices das partições, os cinco folds, a seleção do modelo, métricas, matriz de confusão, variância da PCA e índices de agrupamento com as evidências científicas validadas. As figuras Plotly nativas preservam as cores científicas definidas pelo notebook; os PNGs históricos permanecem nas evidências originais. O relatório utiliza os serviços globais de tema e idioma. Aceite em navegador e publicação são etapas separadas.

Os testes a seguir não executam o notebook nem ajustam modelos:

```bash
python -B tests/test_saved_evidence.py
python -B tests/test_chart_specs.py
python -B tests/test_web.py
```

O teste web requer Playwright e Chromium disponíveis no ambiente. Para testar a interface integrada, sirva o site construído localmente e passe `--url` com o endereço do relatório. A conferência de gráficos compara vínculos tabulares e estrutura; não reconstitui independentemente todas as geometrias sem reexecução.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- Fisher, R. A. (1988). [Iris](https://doi.org/10.24432/C56C76) [Dataset]. UCI Machine Learning Repository.
- [scikit-learn: load_iris](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html) e [cuidados metodológicos](https://scikit-learn.org/stable/common_pitfalls.html).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).
- [Base de Conhecimento de Machine Learning](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

Código executável original: MIT; material editorial original: CC BY-NC 4.0, quando o autor detiver os direitos necessários. Materiais de terceiros mantêm seus termos. O conjunto de dados UCI original é [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); esta análise utiliza a variante incluída no scikit-learn. Os recursos de identidade EP seguem os [termos de marca](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#brand-identity).

| Licença | Escopo |
|:---:|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit) | Código autoral |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0) | Conteúdo editorial autoral |
| [![CC BY 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_4_0_data.svg)](https://creativecommons.org/licenses/by/4.0/) | Dataset UCI original |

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
