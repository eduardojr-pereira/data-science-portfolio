<a id="readme-top"></a>

<div align="center">

# Análise de Dados de Vinhos

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Da composição química às preferências do consumidor e à dinâmica de mercado*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/wine_data_analysis/reports/index.html?lang=pt-BR"><strong>Explore o projeto interativo</strong></a></p>

---

<a id="overview"></a>

### Fontes de Dados

O estudo combina quatro fontes independentes de composição química, respostas sensoriais e preços de catálogo, sem vinculação individual.

<a id="data-sources"></a>

- Aeberhard, S. & Forina, M. (1992). *Wine* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Cortez, P., Cerdeira, A., Almeida, F., Matos, T., & Reis, J. (2009). *Wine Quality* [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C56S3T) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Visalli, M., Dubois, M., Schlich, P., Cardebat, J.-M., Ric, F., & Georgantzis, N. (2022). *A dataset on the sensory and affective perception of Bordeaux and Rioja red wines collected from French and Spanish consumers at home and international wine students in the lab* [Dataset], V1. Mendeley Data. [DOI](https://doi.org/10.17632/f9wtj7s9b8.1) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Government of British Columbia, Liquor Distribution Branch. *BC Liquor Store Product Price List — Historical Prices*, August 2026 snapshot. [Official catalogue](https://open.canada.ca/data/en/dataset/e43be180-7511-4e6f-84d3-ad6c9f5c3e2b) · [Open Government Licence — British Columbia](https://www2.gov.bc.ca/gov/content/data/open-data/open-government-licence-bc). Contains information licensed under the Open Government Licence – British Columbia.

O conjunto Wine contém 178 observações de três cultivares; Wine Quality contém 6.497 observações e 5.318 grupos de perfis idênticos. O estudo sensorial inclui 251 participantes, dos quais 204 no subconjunto de suporte comum. O catálogo canadense registra preços anunciados, não transações. As evidências do mercado europeu permanecem privadas.

> [!CAUTION]
> Somente evidências agregadas são distribuídas. A identidade das fontes importadas manualmente e a unidade das embalagens permanecem sem confirmação; identificadores e comentários individuais não são publicados.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

A PCA descritiva padronizada e a classificação aninhada de cultivares (cinco folds externos agrupados e três internos) são seguidas pela previsão das notas 3–9 com cinco folds externos agrupados. A regressão Extra Trees arredondada da R3 é a referência; a R4 permanece exploratória. A análise sensorial utiliza testes de Friedman e Wilcoxon pareado com ajuste de Holm, estimativas agrupadas por participante e suporte comum. A análise de varejo utiliza regressão transversal do logaritmo do preço anunciado com covariância HC3 e especificações alternativas, incluindo sensibilidade ao saquê. Não há agregação entre fontes nem harmonização de preços.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

Python e pandas processam evidências agregadas, JupyterLab e IPython permitem a execução dos notebooks, e Plotly é utilizado nas figuras interativas nativas. NumPy e scikit-learn são tecnologias analíticas históricas; não há reajuste nos notebooks públicos.

---

<a id="results"></a>

### Resultados e Interpretação

| Indicador | Valor |
|---|---:|
| Acurácia da classificação de cultivares | 96,63% |
| Acurácia exata na previsão de qualidade (R3) | 57,90% |
| Erro de até um ponto | 96,29% |
| MAE ordinal | 0,4613 |
| Disposição média a pagar (EUR/750 mL) | 10,48 |
| Preço mediano registrado (CAD) | 75,00 |

O diagnóstico separado com folds aleatórios apresenta acurácia de 98,17% para perfis presentes no treino e 58,28% para ausentes; não constitui avaliação válida de generalização. Notas raras permanecem difíceis de prever. O preço mediano anunciado é CAD 75, não um preço por garrafa ou de transação; a disposição a pagar é uma medida distinta em EUR/750 mL.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
| --- | --- |
| [Notebook 01](./01_composition_quality.ipynb) | Composição e qualidade |
| [Notebook 02](./02_sensory_consumer.ipynb) | Análise sensorial e do consumidor |
| [Notebook 03](./03_wine_economics.ipynb) | Economia do vinho |
| [Notebook 04](./04_market_insights.ipynb) | Análise integrada de mercado |
| [tables](./outputs/tables/) | 20 tabelas analíticas |
| [figures](./outputs/figures/) | Nove figuras nativas por idioma |
| [Protocolo](./docs/scientific_protocol.md) | Protocolo científico e proveniência |
| [tests](./tests/) | Validação editorial |

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
wine_data_analysis/
├── 01_composition_quality.ipynb
├── 02_sensory_consumer.ipynb
├── 03_wine_economics.ipynb
├── 04_market_insights.ipynb
├── content/
├── docs/
├── outputs/
│   ├── figures/pt-BR/
│   ├── tables/
│   └── metrics.json
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Cortez et al. (2009) | [DOI](https://doi.org/10.1016/j.dss.2009.05.016) |
| Estatística | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Amostragem e Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/04_amostragem_e_experimentos.pdf) |
| Testes de Hipóteses | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/08_testes_de_hipoteses.pdf) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia Experimental | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Árvores e Ensembles | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Avaliação de Classificadores | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |


---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto.

```bash
cd projects/wine_data_analysis
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab
```

Selecione o kernel isolado e verifique `sys.executable`. Copie o projeto para fora do Git antes de executar os quatro notebooks; eles regeneram figuras em inglês a partir dos agregados distribuídos, sem reajuste ou checkout do Design System. O relatório utiliza as figuras salvas e traduções em português.

---

<a id="validation"></a>

### Testes e Validação

[Registros de validação](../../VALIDATION.md#wine-data-analysis-pt-br).

> [!CAUTION]
> A reutilização adaptativa dos folds externos impede validação externa independente. Não há suporte para inferência causal ou comparação direta entre mercados. Executores e snapshots científicos originais são privados; não há reprodução científica autônoma.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Ambiente Linux limpo: CPython 3.14.4, pip 26.2; as quatro dependências declaradas foram instaladas por wheels, incluindo JupyterLab 4.6.6, IPython 9.18.1, pandas 3.1.1 e Plotly 7.1.0. NumPy 2.5.5 foi resolvido transitivamente. `pip check` aprovado.

</details>

<details>
<summary><strong>Detalhes da validação técnica</strong></summary>

A regeneração histórica executou 34 células de código. Três testes editoriais passaram no ambiente limpo (0,617 s), verificando nove figuras por idioma, métricas salvas e integridade dos notebooks. Oito figuras são montadas no relatório; a variância da PCA é preservada separadamente. Nenhum modelo original foi reajustado. Foram observados oito avisos `Pandas4Warning` relativos a `float_precision` em três notebooks; a compatibilidade com pandas 4 exige validação numérica separada.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_editorial.py
```

</details>

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de enviar issues ou pull requests.

Para relatar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
