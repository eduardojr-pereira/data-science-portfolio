<a id="readme-top"></a>

<div align="center">

# Classificação de Espécies de Iris

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Uma introdução à ciência de dados e ao aprendizado de máquina*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/iris_species_classification/reports/index.html?lang=pt-BR"><strong>Explore o projeto interativo</strong></a></p>

---

<a id="overview"></a>

<a id="data-sources"></a>

### Fontes de Dados

O laboratório utiliza a variante do conjunto Iris distribuída pelo [scikit-learn (`load_iris`)](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html). A referência original é Fisher, R. A. (1988), [Iris](https://doi.org/10.24432/C56C76), UCI Machine Learning Repository, sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). A análise utiliza a variante distribuída, não uma nova aquisição da UCI. São 150 observações, 149 perfis distintos e três espécies, com quatro medidas de sépalas e pétalas. O notebook integra exploração, classificação, PCA, agrupamento e exercícios guiados.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

1. Verificar dimensões, valores ausentes e perfis idênticos.
2. Agrupar perfis repetidos antes da separação estratificada e dos cinco folds de desenvolvimento.
3. Explorar as observações de treinamento; ajustar pré-processamento dentro dos folds.
4. Comparar sete classificadores supervisionados pelo F1 macro médio, com desempate fixo.
5. Reajustar o modelo selecionado nas 120 observações de desenvolvimento e avaliá-lo nas 30 observações reservadas.
6. Ajustar PCA e K-Means somente no treinamento.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |
| Interface web | [JavaScript](https://developer.mozilla.org/docs/Web/JavaScript), [HTML](https://developer.mozilla.org/docs/Web/HTML), [CSS](https://developer.mozilla.org/docs/Web/CSS) |

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para as instruções de ambiente.

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Interpretação

Dev. = desenvolvimento.

| Métrica | Valor |
|---|---:|
| Classificador selecionado | Regressão logística |
| F1 macro médio no conjunto de dev. | 0,974967 |
| Acurácia no teste | 0,900000 |
| F1 macro no teste | 0,899749 |
| Variância explicada pelos dois primeiros componentes da PCA | 95,9895% |
| Maior índice silhouette | 0,570962 (K=2) |

Regressão logística e SVM empatam no F1 macro de desenvolvimento; a ordem predefinida resolve o empate. O classificador selecionado acerta 27 das 30 observações reservadas. Dois grupos maximizam o silhouette examinado; três grupos são apresentados para fins didáticos.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./iris_species_classification.ipynb) | Análise e exercícios guiados |
| [Tabelas](./outputs/tables/) | 13 tabelas analíticas |
| [Gráficos](./outputs/figures/) | 15 figuras nativas e traduções |
| [Testes](./tests/) | Validação de evidências, gráficos e navegador |
| [Laboratório Interativo](./content/) | Inferência no navegador e conteúdo |
| [Metadados](./project.json) · [Traduções](./translations.json) | Contratos e traduções do relatório |

<a id="contents"></a>

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
iris_species_classification/
├── content/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── iris_species_classification.ipynb
├── project.json
├── translations.json
├── requirements.txt
├── README.md
└── README.pt-BR.md
```

</details>

O Laboratório Interativo executa a regressão logística congelada inteiramente no navegador. O StandardScaler e os coeficientes multinomiais são exportados do reajuste somente no treino; as probabilidades estimadas não são calibradas independentemente.

O relatório utiliza o builder canônico EP e o adaptador Plotly compartilhado. O notebook é responsável pelos exports analíticos; o relatório não treina modelos.

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Cuidados metodológicos (scikit-learn) | [Docs](https://scikit-learn.org/stable/common_pitfalls.html) |
| Scientific Colour Maps | [Site oficial](https://www.fabiocrameri.ch/colourmaps/) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia de Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Regressão Logística | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Máquinas de Vetores de Suporte | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/08_svm.pdf) |
| Árvores e Ensembles | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Avaliação de Classificadores | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| K-Means e Agrupamento Hierárquico | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/15_kmeans_hierarquico.pdf) |
| DBSCAN e Avaliação de Agrupamento | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/16_dbscan_avaliacao.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

Os guias técnicos da Knowledge Base estão em português.

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/iris_species_classification
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab iris_species_classification.ipynb
```

Selecione o kernel correspondente ao ambiente isolado e verifique `sys.executable`.

#### 3. Reprodução científica isolada

O notebook produz autonomamente figuras Plotly nativas em inglês a partir dos seus insumos analíticos, em um diretório isolado. O relatório consome essas figuras e as traduções correspondentes em português brasileiro. Os PNGs históricos são preservados no arquivo de evidências original, não utilizados como insumos. O notebook não exige checkout do Design System.

Utilize um ambiente Python compatível existente ou configure intencionalmente um conforme `requirements.txt`. Copie o projeto para fora do Git, abra o notebook no diretório isolado e selecione **Restart Kernel → Run All Cells**. Não é necessário baixar o conjunto de dados.

A execução registrada utiliza Python 3.14.4. As versões das bibliotecas constam de `requirements.txt`. A reexecução grava em `outputs/` na cópia isolada. O builder constitui etapa de validação separada; a publicação requer aceite.

Compare os resultados antes de substituir qualquer arquivo versionado. Para o site, siga o [contrato do builder](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md#portugues).

---

<a id="validation"></a>

### Testes e Validação

[Registros de validação](../../VALIDATION.md#iris-species-classification-pt-br).

> [!CAUTION]
> O conjunto histórico é pequeno e o teste reservado já foi examinado; não constitui validação externa independente. As probabilidades não foram calibradas independentemente.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

A execução histórica utilizou Python 3.14.4. As nove versões originais foram preservadas e JupyterLab 4.6.6 foi acrescentado. A instalação limpa em Linux com Python 3.14.4 e pip 26.2 foi homologada: dez dependências declaradas e `pip check` sem conflitos.

</details>

<details>
<summary><strong>Detalhes da validação técnica</strong></summary>

Regeneração histórica: 23 células. Nesta revisão, 3 testes de evidências e 5 testes de gráficos passaram sem reajuste. O contrato declara oito figuras montadas no relatório e 15 figuras científicas preservadas por idioma; a interface integrada não foi revalidada.

</details>

<details>
<summary><strong>Reproduza a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
python -B tests/test_chart_specs.py
```

</details>

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
