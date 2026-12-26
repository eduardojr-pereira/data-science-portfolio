<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Classificação de Câncer de Mama

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Análise retrospectiva da classificação diagnóstica do câncer de mama a partir de medidas de núcleos celulares, aprendizado supervisionado, validação cruzada aninhada e calibração de probabilidades.*

</div>


<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/breast_cancer_classification/reports/index.html?lang=pt-BR"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="data-sources"></a>

### Fontes de Dados

O estudo utiliza o [conjunto Breast Cancer Wisconsin (Diagnostic) (WDBC)](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic), publicado por Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993) no UCI Machine Learning Repository ([DOI: 10.24432/C5DW2B](https://doi.org/10.24432/C5DW2B)). Contém 569 observações, sendo 357 casos benignos e 212 malignos, e 30 preditores derivados de medidas de núcleos celulares em imagens digitalizadas de punções aspirativas por agulha fina.

Os arquivos oficiais são [`wdbc.data`](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data) e [`wdbc.names`](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.names). O conjunto é licenciado sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dados brutos, entradas analíticas, predições individuais, membros das partições e proveniência original são mantidos privadamente conforme o [contrato compartilhado de aquisição](../../data_acquisition/contract.md).

> [!CAUTION]
> Este conjunto histórico único permite estudar classificação diagnóstica retrospectiva, não rastreamento populacional ou previsão de risco futuro.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

A análise compara classificadores binários quanto à discriminação, calibração e erros de classificação. A verificação da fonte e a preparação dos atributos precedem a validação cruzada aninhada. A seleção de hiperparâmetros e famílias ocorre exclusivamente nas partições internas, enquanto as externas estimam o desempenho em observações excluídas do ajuste.

<details>
<summary><strong>Protocolo de validação aninhada</strong></summary>

1. Foram verificados hashes, dimensões, valores não finitos e perfis duplicados; o identificador foi excluído.
2. Os 30 atributos, a semente 42 e o limiar 0,5 foram definidos antes da avaliação.
3. A comparação incluiu o Dummy baseado nas proporções das classes, regressão logística (C: 0,1; 1; 10), máquina de vetores de suporte (SVM) com função de base radial (RBF) (C: 0,5; 2; 8; gamma: scale ou 0,01) e floresta aleatória (120 árvores, profundidade 4 ou ilimitada, folhas mínimas 1 ou 5).
4. Os hiperparâmetros e a família foram selecionados pela precisão média (average precision, AP) em quatro partições internas de cada partição externa; o Dummy foi excluído da seleção de família. A escala foi ajustada exclusivamente no treino, com calibração sigmoide do SVM em três partições internas de cada ajuste.
5. A avaliação utilizou cinco partições externas, probabilidades fora da amostra (out-of-fold, OOF), dez intervalos de calibração e importância por permutação nos testes externos apenas para interpretação.

</details>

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

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para as instruções de ambiente.

---

<a id="results"></a>

### Resultados e Interpretação

Logística = regressão logística. Floresta = floresta aleatória. Seleção = procedimento escolhido na etapa interna.

| Método | AP média externa | AP OOF |
| --- | ---: | ---: |
| Dummy | 0,372582 | 0,370324 |
| Logística | 0,995290 | 0,993783 |
| SVM | 0,994465 | 0,994018 |
| Floresta | 0,987552 | 0,985274 |
| Seleção | 0,994465 | 0,994018 |

| Método | ROC AUC OOF | Acurácia OOF |
| --- | ---: | ---: |
| Dummy | 0,495494 | 0,627417 |
| Logística | 0,995032 | 0,973638 |
| SVM | 0,995283 | 0,975395 |
| Floresta | 0,987613 | 0,952548 |
| Seleção | 0,995283 | 0,975395 |

| Método | Brier OOF |
| --- | ---: |
| Dummy | 0,233774 |
| Logística | 0,023117 |
| SVM | 0,022094 |
| Floresta | 0,034693 |
| Seleção | 0,022094 |

SVM foi selecionado internamente nos cinco partições externos. No limiar fixo, foram 353 verdadeiros negativos, 4 falsos positivos, 10 falsos negativos e 202 verdadeiros positivos; sensibilidade 0,952830 e especificidade 0,988796. A regressão logística teve AP média externa ligeiramente superior. Não há teste de superioridade estatística. A AP é distinta da área trapezoidal sob a curva precision–recall; o desvio-padrão entre partições dependentes não é intervalo de confiança.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./breast_cancer_classification.ipynb) | Classificação diagnóstica e calibração de probabilidades |
| [Resultados exportados](./outputs/tables/) | Oito tabelas analíticas |
| [Especificações dos gráficos](./outputs/figures/) | 7 figuras JSON nativas em inglês e traduções em português |
| [Preparação dos dados](./prepare_data.py) | Validação e transformação da fonte |
| [Testes](./tests/) | Validação das evidências armazenadas |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<a id="contents"></a>

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
breast_cancer_classification/
├── breast_cancer_classification.ipynb
├── content/
├── outputs/
│   ├── figures/
│   └── tables/
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Especificações de visualização e integração</strong></summary>

O relatório bilíngue integra sete figuras Plotly nativas e suas traduções em português. As figuras e as tabelas analíticas são mantidas como evidências armazenadas; a integração não exige novo ajuste dos modelos. Os contratos de publicação, os rótulos bilíngues e o conteúdo editorial são mantidos nos respectivos recursos indicados acima.

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Validação cruzada aninhada | [scikit-learn — validação cruzada aninhada](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html) |
| Scientific Colour Maps | [Site oficial](https://www.fabiocrameri.ch/colourmaps/) |
| Aprendizado de Máquina | [Knowledge Base — Área 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia de Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Regressão Logística | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Máquinas de Vetores de Suporte | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/08_svm.pdf) |
| Árvores e Ensembles | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Avaliação de Classificadores | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

Os guias técnicos da Knowledge Base estão em português.

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/breast_cancer_classification
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab breast_cancer_classification.ipynb
```

Selecione o kernel correspondente ao ambiente isolado e verifique `sys.executable`. Inspecione os resultados armazenados sem executar o notebook no repositório. A execução integral exige uma cópia fora do Git, o checkout correspondente do Portfolio, dados privados verificados e um novo diretório externo de saída.

#### 3. Prepare e verifique a entrada analítica

<details>
<summary><strong>Proveniência histórica da execução e verificação da entrada</strong></summary>

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export WDBC_DATA_ROOT="$HOME/.local/share/data-science-portfolio"
export WDBC_OUTPUT_ROOT=/path/to/new/external/output
```

Revisões de execução:

- Portfolio: `d68587c35bada410bd4beac05c471c2ff017dbff`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- Versão derivada: `1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18`
- `analytical.csv` SHA-256: `7c351d3266a59443aacecf4a9b372ed31ed29a24a8b68de2cd0e20f15feb07f6`
- `provenance.json` SHA-256: `65f4179668918c9fc1b53ac579ec720660d08923717d924511bdcf922ecc033a`

O notebook verifica os dois arquivos em `$WDBC_DATA_ROOT/derived/breast_cancer_classification/1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18/`. As revisões acima identificam a execução científica histórica, não o commit posterior de publicação.

Adquira separadamente os dois arquivos oficiais indicados em [Fontes de Dados](#data-sources), conforme o contrato de aquisição. Use um diretório privado confiável fora do Git e do build público e confira os hashes observados abaixo; são hashes dos snapshots registrados, não checksums fornecidos pela UCI. No diretório isolado do projeto que contém `prepare_data.py`, substitua os caminhos pelos arquivos locais existentes e execute a verificação offline a seguir. Ela reconstrói e confere o CSV analítico em memória, sem ajuste de modelos ou escrita de arquivos.

```bash
python -B - /path/to/wdbc.data /path/to/wdbc.names <<'PY'
import sys
from hashlib import sha256
from pathlib import Path
from prepare_data import validate

raw, names = (Path(p).read_bytes() for p in sys.argv[1:])
assert sha256(raw).hexdigest() == 'd606af411f3e5be8a317a5a8b652b425aaf0ff38ca683d5327ffff94c3695f4a'
assert sha256(names).hexdigest() == '840e04e3f20f8a5b326892f3b9cbc01c4cd6f7e6c597630b701ef6c0ac79f5ef'
analytical, quality = validate(raw, names)
assert sha256(analytical).hexdigest() == '7c351d3266a59443aacecf4a9b372ed31ed29a24a8b68de2cd0e20f15feb07f6'
print(quality)
PY
```

Para uma reexecução exata do notebook preservado, os arquivos originais e verificados `analytical.csv` e `provenance.json` precisam estar disponíveis no caminho derivado acima. Um novo recibo de proveniência pode diferir em datas e caminhos locais; não deve ser apresentado como original nem usado para contornar a verificação de hash do notebook. Leitores independentes podem verificar a transformação analítica e inspecionar os resultados armazenados com o código público e os arquivos oficiais; esta publicação não fornece uma reexecução integral exata com proveniência recém-adquirida. Não execute a aquisição automaticamente no notebook ou durante o build do site.

</details>

---

<a id="validation"></a>

### Testes e Validação

Consulte os [resultados, ambientes registrados e limites da validação](../../VALIDATION.md#breast-cancer-classification-pt-br). Os detalhes técnicos e procedimentos de reprodução permanecem abaixo.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

**Execução histórica:** Python 3.14.4; NumPy 2.5.4; pandas 3.1.1; scikit-learn 1.9.1; Plotly 7.1.0; nbformat 5.11.1; nbclient 0.11.0; IPython 9.18.1; ipykernel 7.4.0.

**Ambiente local de referência:** jupyter-client 8.10.0.

**Instalação limpa posterior:** CPython 3.14.4, pip 26.2 e as dez dependências declaradas, incluindo JupyterLab 4.6.6. Essas versões não constituem uma lista completa de dependências transitivas.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

**Proveniência da execução.** A regeneração Plotly registrada executou 10 células de código em uma execução integral isolada do notebook. O notebook distribuído preserva o estado anterior à regeneração dos resultados e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

**Execução original.** Em 09/12/2026: 10 células de código, 2.845 predições OOF, 25 registros de avaliação por partição, sete figuras e 28 combinações de idioma/tema.

**Reconciliação das evidências.** A reconciliação independente dos artefatos salvos verificou 25 particionamentos, 550 valores de métricas/contagens e 41 intervalos de calibração, sem reajustar modelos. O aceite analítico limitou-se a essas verificações. O notebook publicado preserva todas as fontes, resultados numéricos, figuras e contagens de execução.

**Aviso de compatibilidade.** As 375 ocorrências idênticas de FutureWarning do SVC em scikit-learn 1.9.1 foram condensadas em um aviso editorial que mantém a contagem e omite o caminho local privado. O original foi preservado privadamente. A remoção anunciada do parâmetro probability em 1.11 exige avaliação específica de compatibilidade e revalidação científica; o código de treino não foi alterado.

**Validação de integração.** A validação abrangeu sete figuras em dois idiomas, dois temas e áreas de visualização em computadores e dispositivos móveis do Chromium (56/56 apresentações), sem reajuste dos modelos. O site publicado passou na auditoria registrada de HTTP 200, tamanho e SHA-256 para 213/213 arquivos públicos. Essas verificações não certificam aceite visual humano, compatibilidade entre navegadores, validade clínica, instalação limpa ou reprodução científica integral independente.

**Validação do ambiente limpo.** Um ambiente virtual Linux separado, com CPython 3.14.4 e pip 26.2, instalou as dez dependências declaradas utilizando distribuições binárias, incluindo JupyterLab 4.6.6. As dez verificações de versões e importações foram aprovadas, o `pip check` não identificou conflitos e os dois testes de evidências armazenadas foram aprovados. O repositório permaneceu inalterado.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

No diretório do projeto, verifique as dependências e evidências armazenadas sem ajustar modelos ou acessar a rede:

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

> [!CAUTION]
> Não há conjunto de teste externo independente, validação clínica prospectiva, inferência causal ou modelo para implantação. A importância por permutação é sensível à correlação entre atributos; as curvas OOF combinam estimadores de partições distintas. O limiar não é recomendado para decisões clínicas. A instalação limpa não comprova compatibilidade multiplataforma, ausência de vulnerabilidades ou reprodução científica integral independente.

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
