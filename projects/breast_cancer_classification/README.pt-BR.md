<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Classificação de Câncer de Mama

*Classificação diagnóstica retrospectiva e validação aninhada*

</div>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Interpretação](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation) · [Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Este Learning Lab analisa medidas de núcleos celulares de imagens digitalizadas de punções aspirativas por agulha fina no dataset histórico WDBC. O objetivo é comparar classificadores binários e examinar discriminação, calibração e erros. Não é rastreamento populacional, previsão de risco futuro ou ferramenta clínica.

| Indicador | Valor |
|---|---:|
| Observações | 569 |
| Preditores | 30 |
| Benignos / malignos | 357 / 212 |
| Folds externos / internos | 5 / 4 |
| Gráficos / tabelas | 7 / 8 |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

1. Verificar hashes, dimensões, ausência de valores não finitos e perfis duplicados; excluir o identificador.
2. Fixar 30 atributos, semente 42 e limiar 0,5 antes da avaliação.
3. Comparar Dummy prior, regressão logística (C: 0,1; 1; 10), SVM RBF (C: 0,5; 2; 8; gamma: scale ou 0,01) e floresta aleatória (120 árvores, profundidade 4 ou ilimitada, folhas mínimas 1 ou 5).
4. Selecionar hiperparâmetros e família por AP média nos quatro folds internos, dentro de cada fold externo; excluir Dummy da seleção de família. Ajustar a escala exclusivamente no treino, com calibração sigmoide do SVM em três folds internos de cada ajuste.
5. Avaliar os cinco folds externos, probabilidades OOF, calibração em dez bins e importância por permutação nos testes externos apenas para interpretação.

<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução

`pandas`

> Tabelas

`NumPy`

> Processamento numérico

`scikit-learn`

> Modelos e validação

`Plotly`

> Visualização científica compartilhada

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

### Resultados e Interpretação

| Procedimento | AP média externa | AP OOF | ROC-AUC OOF | Acurácia OOF | Brier OOF |
|---|---:|---:|---:|---:|---:|
| Dummy | 0,372582 | 0,370324 | 0,495494 | 0,627417 | 0,233774 |
| Regressão logística | 0,995290 | 0,993783 | 0,995032 | 0,973638 | 0,023117 |
| SVM | 0,994465 | 0,994018 | 0,995283 | 0,975395 | 0,022094 |
| Floresta aleatória | 0,987552 | 0,985274 | 0,987613 | 0,952548 | 0,034693 |
| Seleção interna | 0,994465 | 0,994018 | 0,995283 | 0,975395 | 0,022094 |

SVM foi selecionado internamente nos cinco folds externos. No limiar fixo, foram 353 verdadeiros negativos, 4 falsos positivos, 10 falsos negativos e 202 verdadeiros positivos; sensibilidade 0,952830 e especificidade 0,988796. A regressão logística teve AP média externa ligeiramente superior. Não há teste de superioridade estatística. A AP é distinta da área trapezoidal sob a curva precision–recall; o desvio-padrão entre folds dependentes não é intervalo de confiança.

<details>
<summary><strong>Limitações</strong></summary>

Dataset único e histórico; sem holdout externo, validação clínica prospectiva, inferência causal ou modelo para implantação. A importância por permutação é sensível à correlação entre atributos. As curvas OOF combinam estimadores de folds diferentes. O limiar não é recomendado para decisões clínicas.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do Projeto

[Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/breast_cancer_classification/reports/index.html) · [Notebook](./breast_cancer_classification.ipynb) · [Tabelas](./outputs/tables/) · [Gráficos Plotly](./outputs/figures/)

O notebook produz figuras Plotly nativas; [prepare_data.py](./prepare_data.py) valida a origem e prepara os dados. O relatório consome as figuras públicas e as traduções correspondentes em português.

<a id="contents"></a>

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
breast_cancer_classification/
├── breast_cancer_classification.ipynb
├── content/
│   └── project_content.html
├── outputs/
│   ├── figures/
│   │   ├── calibration_curves.json
│   │   ├── class_distribution.json
│   │   ├── fold_comparison.json
│   │   ├── permutation_importance.json
│   │   ├── precision_recall_curves.json
│   │   ├── pt-BR/
│   │   │   ├── calibration_curves.json
│   │   │   ├── class_distribution.json
│   │   │   ├── fold_comparison.json
│   │   │   ├── permutation_importance.json
│   │   │   ├── precision_recall_curves.json
│   │   │   ├── roc_curves.json
│   │   │   └── selected_confusion.json
│   │   ├── roc_curves.json
│   │   └── selected_confusion.json
│   └── tables/
│       ├── calibration_bins.csv
│       ├── class_distribution.csv
│       ├── confusion_matrix.csv
│       ├── feature_summary.csv
│       ├── fold_metrics.csv
│       ├── inner_selection.csv
│       ├── metrics.csv
│       └── permutation_importance.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

Use um ambiente compatível com [requirements.txt](./requirements.txt). Python 3.14.4 e as versões de NumPy, pandas, scikit-learn, Plotly, nbformat, nbclient, IPython e ipykernel constam da execução; o pin auxiliar de jupyter-client foi confirmado no ambiente local de referência. Não é uma certificação de instalação limpa. A reprodução integral é deliberada e inclui treino: copie o projeto para fora do Git, use o checkout correspondente do Portfolio, configure as variáveis abaixo e execute todas as células a partir da cópia isolada. O dataset privado deve estar previamente preparado; o notebook não o baixa. O destino deve ser novo e externo ao Git.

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

O notebook verifica os dois arquivos em `$WDBC_DATA_ROOT/derived/breast_cancer_classification/1381857e116b14543240cf631e1d85480bebfb8fe884cc3a657c459c052c1e18/`. As revisões acima identificam a execução científica histórica, não o commit posterior de publicação. O conjunto bruto, a entrada analítica, as predições individuais, os membros dos folds e a proveniência original são preservados privadamente e não integram o repositório público.

#### Preparação e verificação da entrada analítica

Adquira separadamente os arquivos oficiais [wdbc.data](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.data) e [wdbc.names](https://archive.ics.uci.edu/ml/machine-learning-databases/breast-cancer-wisconsin/wdbc.names), conforme o [contrato compartilhado de aquisição](../../data_acquisition/contract.md). Use um diretório privado confiável fora do Git e do build público e confira os digests observados abaixo; são hashes dos snapshots registrados, não checksums fornecidos pela UCI. No diretório isolado do projeto que contém `prepare_data.py`, substitua os caminhos pelos arquivos locais existentes e execute a verificação offline a seguir. Ela reconstrói e confere o CSV analítico em memória, sem ajuste de modelos ou escrita de arquivos.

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

Para uma reexecução exata do notebook preservado, os arquivos originais e verificados `analytical.csv` e `provenance.json` precisam estar disponíveis no caminho derivado acima. Um novo recibo de proveniência pode diferir em datas e caminhos locais; não deve ser apresentado como original nem usado para contornar a verificação de hash do notebook. Leitores independentes podem verificar a transformação analítica e inspecionar os outputs salvos com o código público e os arquivos oficiais; esta publicação não fornece uma reexecução integral exata com proveniência recém-adquirida. Não execute a aquisição automaticamente no notebook ou durante o build do site.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 10 células de código em uma execução integral isolada do notebook. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

Execução original em 09/12/2026: 10 células de código, 2.845 predições OOF, 25 registros de avaliação por fold, sete figuras e 28 combinações de idioma/tema. A reconciliação independente dos artefatos salvos verificou 25 particionamentos, 550 valores de métricas/contagens e 41 bins de calibração, sem reajustar modelos. O aceite analítico limitou-se a essas verificações. O notebook publicado preserva todas as fontes, resultados numéricos, figuras e contagens de execução. As 375 ocorrências idênticas de FutureWarning do SVC em scikit-learn 1.9.1 foram condensadas em um aviso editorial que mantém a contagem e omite o caminho local privado. O original foi preservado privadamente. A remoção anunciada do parâmetro probability em 1.11 exige avaliação específica de compatibilidade e revalidação científica; o código de treino não foi alterado.

A validação de integração abrangeu sete figuras em dois idiomas, dois temas e viewports desktop/mobile do Chromium (56/56 apresentações), sem reajuste dos modelos. O site publicado passou na auditoria registrada de HTTP 200, tamanho e SHA-256 para 213/213 arquivos públicos. Essas verificações não certificam aceite visual humano, compatibilidade entre navegadores, validade clínica, instalação limpa ou reprodução científica integral independente.

Teste de evidência salva, sem treino ou rede:

```bash
python -B tests/test_saved_evidence.py
```

Hash do notebook executado original (privado): `916dfc5604d306bc1dd0e6067153b1c55a8affffc466b8c997ef7dd3da306051`.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- Wolberg, W., Mangasarian, O., Street, N., & Street, W. (1993). [Breast Cancer Wisconsin (Diagnostic)](https://doi.org/10.24432/C5DW2B) [Dataset]. UCI Machine Learning Repository.
- [UCI dataset 17](https://archive.ics.uci.edu/dataset/17/breast-cancer-wisconsin-diagnostic).
- [scikit-learn: nested cross-validation](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

O código e conteúdo autorais seguem as licenças institucionais do Portfolio, no escopo dos direitos do autor: MIT e CC BY-NC 4.0. O dataset WDBC original é [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); atribuição na seção Referências. Materiais de terceiros mantêm seus termos.

[Licenças do Portfolio](../../README.pt-BR.md#license)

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
