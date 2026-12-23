<div align="center">

# Wine Data Analysis

<p align="center"><a href="../../README.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Da composição química às preferências do consumidor e à dinâmica de mercado*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/wine_data_analysis/reports/index.html"><strong>Explore o projeto interativo</strong></a></p>

---

<a id="overview"></a>

### Visão geral

Estudo integrado de composição química, qualidade, percepção sensorial, disposição a pagar e preços de catálogo. Fontes independentes; sem junções individuais entre elas. A análise europeia permanece privada.

---

<a id="methodology"></a>

### Metodologia

PCA padronizado descritivo; classificação aninhada de cultivares; previsão de notas 3–9 com cinco folds externos agrupados; testes pareados e correção Holm; modelos com covariância agrupada por participante; regressão hedônica HC3 e sensibilidades. Resultados arquivados alimentam os gráficos sem novo ajuste.

#### Tecnologias

`Python` `pandas`

> Execução dos notebooks e leitura dos agregados publicados

`NumPy` `scikit-learn`

> Tecnologias declaradas no catálogo do projeto; os notebooks atuais não reexecutam os modelos históricos

`Plotly`

> Visualizações interativas

`Jupyter` `IPython`

> Execução e inspeção dos notebooks

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

---

<a id="results"></a>

### Resultados e implicações

| Indicador | Valor |
|---|---:|
| Acurácia cultivares | 96,63% |
| Acurácia exata qualidade (R3) | 57,90% |
| Erro de até um ponto | 96,29% |
| MAE ordinal | 0,4613 |
| Disposição média a pagar (EUR/750 mL) | 10,48 |
| Preço mediano registrado (CAD) | 75,00 |

Diagnóstico separado: 98,17% em perfis já presentes no treino versus 58,28% em perfis ausentes, em folds aleatórios convencionais. Não constitui avaliação válida de generalização. Notas raras continuam difíceis de identificar; os folds foram reutilizados adaptativamente; não há teste externo independente. A R4 é comparação exploratória, não substitui a referência R3. Não há inferência causal ou comparação direta de mercados.

---

<a id="resources"></a>

### Recursos do projeto

- [Chemical Composition and Quality](./01_composition_quality.ipynb)
- [Sensory Perception and Consumer Behavior](./02_sensory_consumer.ipynb)
- [Wine Economics](./03_wine_economics.ipynb)
- [Market Dynamics and Integrated Insights](./04_market_insights.ipynb)
- [Outputs](./outputs/) · [Plotly](./outputs/figures/) · [Scientific protocol](./docs/scientific_protocol.md)

<details>
<summary>Árvore do projeto</summary>

```text
wine_data_analysis/
├── 01_composition_quality.ipynb
├── 02_sensory_consumer.ipynb
├── 03_wine_economics.ipynb
├── 04_market_insights.ipynb
├── content/
│   └── project_content.html
├── docs/
│   └── scientific_protocol.md
├── outputs/
│   ├── figures/
│   │   ├── cultivar_centroids.json
│   │   ├── leakage_diagnostic.json
│   │   ├── pca_variance.json
│   │   ├── pt-BR/
│   │   │   ├── cultivar_centroids.json
│   │   │   ├── leakage_diagnostic.json
│   │   │   ├── pca_variance.json
│   │   │   ├── quality_benchmark.json
│   │   │   ├── quality_recall.json
│   │   │   ├── retail_class_summary.json
│   │   │   ├── retail_specifications.json
│   │   │   ├── sensory_omnibus.json
│   │   │   └── wtp_distribution.json
│   │   ├── quality_benchmark.json
│   │   ├── quality_recall.json
│   │   ├── retail_class_summary.json
│   │   ├── retail_specifications.json
│   │   ├── sensory_omnibus.json
│   │   └── wtp_distribution.json
│   ├── metrics.json
│   └── tables/
│       ├── chemical_correlations.csv
│       ├── cultivar_centroids.csv
│       ├── cultivar_confusion.csv
│       ├── information_common_support.csv
│       ├── knowledge_correlations.csv
│       ├── leakage_diagnostic.csv
│       ├── pca_variance.csv
│       ├── quality_benchmark.csv
│       ├── quality_by_type.csv
│       ├── quality_continuous.csv
│       ├── quality_recall.csv
│       ├── retail_class_coefficients.csv
│       ├── retail_class_summary.csv
│       ├── retail_specifications.csv
│       ├── sensory_omnibus.csv
│       ├── sensory_pairs.csv
│       ├── temporal_response_coverage.csv
│       ├── wtp_distribution.csv
│       ├── wtp_gamma.csv
│       └── wtp_logit.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_editorial.py
└── translations.json
```
</details>

---

<a id="installation"></a>

### Configuração e instalação

Abra os quatro notebooks a partir da raiz do projeto, em um ambiente com as dependências pandas, Plotly e IPython fixadas em `requirements.txt` e um kernel Jupyter. A reprodução integral requer os snapshots identificados e o código científico autenticado, preservado fora deste candidato; não está disponível como reprodução autônoma neste pacote. A instalação limpa não foi validada.

---

Os notebooks produzem autonomamente figuras nativas em inglês a partir das tabelas agregadas distribuídas; o relatório consome as figuras públicas e as respectivas traduções. A execução do notebook não exige checkout do Design System.

<a id="validation"></a>

[Registros de validação](../../VALIDATION.md#wine-data-analysis-pt-br).

---

<a id="references"></a>

### Referências

- Aeberhard, S. & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). *Wine Quality* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C56S3T) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Visalli, M., Dubois, M., Schlich, P., Cardebat, J.-M., Ric, F., & Georgantzis, N. (2022). *A dataset on the sensory and affective perception of Bordeaux and Rioja red wines collected from French and Spanish consumers at home and international wine students in the lab* [Dataset], V1. Mendeley Data. [DOI](https://doi.org/10.17632/f9wtj7s9b8.1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Government of British Columbia, Liquor Distribution Branch. *BC Liquor Store Product Price List — Historical Prices*, August 2026 snapshot. [Official catalogue](https://open.canada.ca/data/en/dataset/e43be180-7511-4e6f-84d3-ad6c9f5c3e2b) · [Open Government Licence — British Columbia](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc). Contains information licensed under the Open Government Licence – British Columbia.

- Cortez et al. (2009). [Modeling wine preferences by data mining from physicochemical properties](https://doi.org/10.1016/j.dss.2009.05.016).
- [Protocolo científico e proveniência](./docs/scientific_protocol.md)

---

<a id="license"></a>

### Licença

Os termos de terceiros são independentes das licenças do código e do conteúdo autoral. As atribuições dos quatro conjuntos utilizados estão nas Referências. Os resultados publicados são agregados derivados; não incluem dados brutos, identificadores ou comentários individuais. A fonte europeia permanece excluída. Consulte os avisos transversais de fontes na [documentação central](../../README.pt-BR.md#license).
