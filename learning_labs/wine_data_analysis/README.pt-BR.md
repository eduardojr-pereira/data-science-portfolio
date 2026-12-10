<a id="readme-top"></a>

<p align="center"><a href="../../README.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Wine Data Analysis

*Da composição química às preferências do consumidor e à dinâmica de mercado*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/wine_data_analysis/reports/index.html"><strong>Explore o projeto interativo</strong></a></p>

[Visão geral](#overview) · [Metodologia](#methodology) · [Resultados e implicações](#results) · [Recursos do projeto](#resources) · [Configuração e instalação](#installation) · [Testes e validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

---

<a id="overview"></a>

### Visão geral

Estudo integrado de composição química, qualidade, percepção sensorial, disposição a pagar e preços de catálogo. Fontes independentes; sem junções individuais entre elas. A análise europeia permanece privada.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

PCA padronizado descritivo; classificação aninhada de cultivares; previsão de notas 3–9 com cinco folds externos agrupados; testes pareados e correção Holm; modelos com covariância agrupada por participante; regressão hedônica HC3 e sensibilidades. Resultados arquivados alimentam os gráficos sem novo ajuste.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do projeto

- [Chemical Composition and Quality](./01_composition_quality.ipynb)
- [Sensory Perception and Consumer Behavior](./02_sensory_consumer.ipynb)
- [Wine Economics](./03_wine_economics.ipynb)
- [Market Dynamics and Integrated Insights](./04_market_insights.ipynb)
- [Outputs](./outputs/) · [Plotly](./prepare_charts.py) · [Scientific protocol](./docs/scientific_protocol.md)

<details>
<summary>Árvore do projeto</summary>

```text
01_composition_quality.ipynb
02_sensory_consumer.ipynb
03_wine_economics.ipynb
04_market_insights.ipynb
README.md
README.pt-BR.md
content/charts/cultivar_centroids.json
content/charts/leakage_diagnostic.json
content/charts/pca_variance.json
content/charts/quality_benchmark.json
content/charts/quality_recall.json
content/charts/retail_class_summary.json
content/charts/retail_specifications.json
content/charts/sensory_omnibus.json
content/charts/wtp_distribution.json
content/project_content.html
docs/scientific_protocol.md
outputs/metrics.json
outputs/tables/chemical_correlations.csv
outputs/tables/cultivar_centroids.csv
outputs/tables/cultivar_confusion.csv
outputs/tables/information_common_support.csv
outputs/tables/knowledge_correlations.csv
outputs/tables/leakage_diagnostic.csv
outputs/tables/pca_variance.csv
outputs/tables/quality_benchmark.csv
outputs/tables/quality_by_type.csv
outputs/tables/quality_continuous.csv
outputs/tables/quality_recall.csv
outputs/tables/retail_class_coefficients.csv
outputs/tables/retail_class_summary.csv
outputs/tables/retail_specifications.csv
outputs/tables/sensory_omnibus.csv
outputs/tables/sensory_pairs.csv
outputs/tables/temporal_response_coverage.csv
outputs/tables/wtp_distribution.csv
outputs/tables/wtp_gamma.csv
outputs/tables/wtp_logit.csv
prepare_charts.py
project.json
requirements.txt
tests/test_editorial.py
translations.json
```
</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Configuração e instalação

Abra os quatro notebooks a partir da raiz do projeto, em um ambiente com pandas e Plotly nas versões de `requirements.txt`, além de Jupyter e IPython. Execute `python -B tests/test_editorial.py` para verificar a leitura dos agregados e a construção das figuras. Este procedimento não reexecuta a ciência. A reprodução integral requer os snapshots identificados e o código científico autenticado, preservado fora deste candidato; não está disponível como reprodução autônoma neste pacote. A instalação limpa não foi validada.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---


A apresentação usa `learning_labs/plotly_notebook.py` e a fundação EP Brand Assets fixada. Use o checkout completo do Portfolio e defina `EP_BRAND_ROOT` para o checkout correspondente. Veja a [documentação central](../../README.pt-BR.md#license). A publicação usa apenas tabelas agregadas explicitamente declaradas.

<a id="validation"></a>

### Testes e validação

Quatro notebooks científicos executados anteriormente; 6.497 previsões M02 auditadas, 5.318 grupos e zero sobreposição de grupos nos folds agrupados. O candidato editorial possui testes de leitura e apresentação, não uma nova avaliação científica. O candidato integrado passou pelo Builder canônico e pelos testes focados de navegador em desktop e mobile, nos dois idiomas e temas. A revisão visual limita-se às evidências capturadas; a entrega pública permanece uma validação separada.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- Aeberhard, S. & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). *Wine Quality* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C56S3T) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Visalli, M., Dubois, M., Schlich, P., Cardebat, J.-M., Ric, F., & Georgantzis, N. (2022). *A dataset on the sensory and affective perception of Bordeaux and Rioja red wines collected from French and Spanish consumers at home and international wine students in the lab* [Dataset], V1. Mendeley Data. [DOI](https://doi.org/10.17632/f9wtj7s9b8.1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Government of British Columbia, Liquor Distribution Branch. *BC Liquor Store Product Price List — Historical Prices*, August 2026 snapshot. [Official catalogue](https://open.canada.ca/data/en/dataset/e43be180-7511-4e6f-84d3-ad6c9f5c3e2b) · [Open Government Licence — British Columbia](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc). Contains information licensed under the Open Government Licence – British Columbia.

- Cortez et al. (2009). [Modeling wine preferences by data mining from physicochemical properties](https://doi.org/10.1016/j.dss.2009.05.016).
- [Protocolo científico e proveniência](./docs/scientific_protocol.md)

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

Os termos de terceiros são independentes das licenças do código e do conteúdo autoral. As atribuições dos quatro conjuntos utilizados estão nas Referências. Os resultados publicados são agregados derivados; não incluem dados brutos, identificadores ou comentários individuais. A fonte europeia permanece excluída. Consulte os avisos transversais de fontes na [documentação central](../../README.pt-BR.md#license).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

### Contato

[Portfolio](https://eduardojr-pereira.github.io/data-science-portfolio/) · [GitHub](https://github.com/eduardojr-pereira)

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

