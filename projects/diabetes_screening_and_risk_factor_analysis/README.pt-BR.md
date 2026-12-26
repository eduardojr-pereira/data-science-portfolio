<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Triagem de Diabetes e Análise de Fatores de Risco

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Epidemiologia ponderada e classificação transversal*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html?lang=pt-BR"><strong>Explore o projeto interativo</strong></a></p>

---

<a id="data-sources"></a>

### Fontes de Dados

Learning Lab com NHANES 2021–2023: epidemiologia, classificação do diagnóstico autorrelatado e triagem de alterações glicêmicas sem diagnóstico conhecido. Estudo transversal, não previsão de incidência nem ferramenta clínica.

A fonte é o [NHANES de agosto de 2021 a agosto de 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023), do CDC/NCHS. São 11.933 participantes, 7.809 adultos e 2.938 no domínio de jejum. Os sete módulos são DEMO_L, DIQ_L, BMX_L, BPXO_L, SMQ_L, GHB_L e GLU_L, com arquivos XPORT e codebooks verificados. Os microdados permanecem privados conforme o [contrato de aquisição](../../data_acquisition/contract.md). Aplicam-se os [termos de uso do NCHS](https://www.cdc.gov/nchs/policy/data-user-agreement.html).

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

1. Autenticar sete XPORTs e sete codebooks, recuperar valores zero confirmados nos arquivos binários e unir por SEQN sem excluir linhas.
2. Estimar prevalências com pesos específicos, estratos e PSU; manter a base de pesos positivos para análise por domínio.
3. Ajustar regressões logísticas exploratórias por casos completos e covariância de Taylor.
4. Comparar B1 (idade, sexo, escolaridade, renda/pobreza, tabagismo) e B2 (mais IMC, cintura e pressão arterial), sem biomarcadores ou identificadores como preditores. Raça/etnia apenas na caracterização e avaliação por grupos.
5. Validação aninhada de 4/3 folds agrupados por PSU; Dummy, logística, Random Forest e HistGradientBoosting; ajuste de hiperparâmetros, calibração e limiar nos folds internos. Limiar experimental com alvo de sensibilidade de 80%.
6. Avaliar OOF ponderado, importância por permutação externa da logística, subgrupos e sensibilidade à exclusão de respostas limítrofes.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Inferência Estatística | [statsmodels](https://www.statsmodels.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para as instruções de ambiente.

---

<a id="results"></a>

### Resultados e Interpretação

Referência NCHS reproduzida na precisão publicada: 11,3% diagnosticado, 4,5% não diagnosticado e 15,8% total (n=2.938). B2 melhorou AP e AUC nas seis comparações não Dummy.

**MEC — Random Forest**

| Métrica | B1 | B2 |
| --- | ---: | ---: |
| AP | 0,2426 | 0,3257 |
| AUC | 0,7399 | 0,7939 |

**Jejum — Regressão logística**

| Métrica | B1 | B2 |
| --- | ---: | ---: |
| AP | 0,0883 | 0,1740 |
| AUC | 0,6700 | 0,7691 |

Na triagem de 2.529 participantes sem diagnóstico autorrelatado (156 flags), a logística B2 apresentou sensibilidade de 83,87%, especificidade de 57,84% e precisão de aproximadamente 9,6%. A especificidade nos adultos de 60+ foi de cerca de 21%. Não há superioridade estatística demonstrada nem vencedor definitivo.

<details>
<summary><strong>Limitações</strong></summary>

Transversal, sem incidência futura, validação clínica ou externa; baixa precisão e heterogeneidade de subgrupos. Inferência exploratória por casos completos, sem multiplicidade. IC logit-t e filtro de confiabilidade próprios, não equivalentes aos padrões oficiais NCHS. Estimativas de baixo peso suprimidas; bins esparsos omitidos; curvas em grade fixa, métricas AP/AUC nos scores OOF privados. Métricas preditivas não incluem IC de desenho; folds dependentes. Gestação desconhecida mantida. Sem reprodução central dos microdados.

</details>

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./diabetes_screening_and_risk_factor_analysis.ipynb) | Evidências agregadas |
| [Resultados](./outputs/tables/) | 13 tabelas analíticas |
| [Gráficos JSON](./outputs/figures/) | 11 figuras nativas e traduções |
| [Preparo](./prepare_data.py) | Reconstrução dos dados |
| [Análise](./diabetes_analysis.py) · [Desenho amostral](./survey_design.py) | Inferência e classificação |
| [Testes](./tests/test_saved_evidence.py) | Validação das evidências salvas |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo do relatório bilíngue |

O notebook produz figuras Plotly nativas em inglês a partir das evidências agregadas, sem treinar novamente. O relatório consome esses outputs e as traduções correspondentes em português.

<a id="contents"></a>

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
diabetes_screening_and_risk_factor_analysis/
├── content/
│   ├── charts/
│   └── project_content.html
├── diabetes_analysis.py
├── diabetes_screening_and_risk_factor_analysis.ipynb
├── outputs/
│   ├── figures/
│   │   ├── benchmark.json
│   │   ├── fasting_age_performance.json
│   │   ├── fasting_ap.json
│   │   ├── fasting_calibration.json
│   │   ├── fasting_importance.json
│   │   ├── fasting_pr.json
│   │   ├── fasting_roc.json
│   │   ├── mec_ap.json
│   │   ├── odds_ratios.json
│   │   ├── prevalence_age.json
│   │   ├── prevalence_bmi.json
│   │   └── pt-BR/
│   │       ├── benchmark.json
│   │       ├── fasting_age_performance.json
│   │       ├── fasting_ap.json
│   │       ├── fasting_calibration.json
│   │       ├── fasting_importance.json
│   │       ├── fasting_pr.json
│   │       ├── fasting_roc.json
│   │       ├── mec_ap.json
│   │       ├── odds_ratios.json
│   │       ├── prevalence_age.json
│   │       └── prevalence_bmi.json
│   └── tables/
│       ├── benchmark.csv
│       ├── calibration_bins.csv
│       ├── cohort_flow.csv
│       ├── curve_grid.csv
│       ├── fold_metrics.csv
│       ├── metrics.csv
│       ├── missing_features.csv
│       ├── odds_ratios.csv
│       ├── paired_deltas.csv
│       ├── permutation_importance.csv
│       ├── prevalence.csv
│       ├── subgroup_metrics.csv
│       └── survey_domains.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── survey_design.py
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

---

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| NCHS Data Brief 516 | [NCHS](https://www.cdc.gov/nchs/products/databriefs/db516.htm) |
| NHANES | [Diretrizes analíticas](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia de Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Regressão Logística | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/07_regressao_logistica.pdf) |
| Árvores e Ensembles | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Avaliação de Classificadores | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |
| Estatística | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/diabetes_screening_and_risk_factor_analysis
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab diabetes_screening_and_risk_factor_analysis.ipynb
```

Selecione o kernel do ambiente isolado e verifique `sys.executable`. Inspecione os resultados salvos sem executar o notebook no repositório.

#### 3. Reprodução científica isolada

O notebook não baixa dados nem treina modelos. Use uma cópia isolada e snapshots privados verificados conforme o contrato de aquisição. Não publique registros individuais.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export PYTHONPATH="$PORTFOLIO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
export DIABETES_SNAPSHOT_ROOT=/path/to/private/snapshots
```

Reprodução deliberada (treina os modelos; mantém resultados agregados em memória):

```python
import os
from prepare_data import reconstruct
from diabetes_analysis import analyze

frame, quality = reconstruct(os.environ['DIABETES_SNAPSHOT_ROOT'])
epidemiology, prediction = analyze(frame)
```

A execução original leu um CSV intermediário privado; diferenças de conversão numérica ou versões podem alterar resultados de uma nova execução. A reconstrução independente não foi executada nesta etapa.

---

<a id="validation"></a>

### Testes e Validação

Consulte os [registros de validação](../../VALIDATION.md#diabetes-screening-and-risk-factor-analysis-pt-br).

<details>
<summary><strong>Ambiente Registrado</strong></summary>

A instalação limpa das 13 dependências declaradas, incluindo JupyterLab 4.6.6, foi confirmada pelo mantenedor. As versões originais foram preservadas.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

Execução científica histórica: 20 configurações, 80 folds externos e seis testes sintéticos de desenho. A regeneração Plotly utilizou 11 células de código e evidências agregadas, sem reajuste. Sete testes de evidências salvas passaram na cópia isolada da baseline; isso não certifica a reprodução independente dos microdados.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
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
