<div align="center">

# Triagem de Diabetes e Análise de Fatores de Risco

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Epidemiologia ponderada e classificação transversal*

</div>

---

<a id="overview"></a>

### Visão Geral

Learning Lab com NHANES 2021–2023: epidemiologia, classificação do diagnóstico autorrelatado e triagem de alterações glicêmicas sem diagnóstico conhecido. Estudo transversal, não previsão de incidência nem ferramenta clínica.

| Indicador | Valor |
|---|---:|
| NHANES | 11,933 |
| Adultos | 7,809 |
| Domínio de jejum | 2,938 |
| Configurações | 20 |
| Gráficos / tabelas | 11 / 13 |

---

<a id="methodology"></a>

### Metodologia

1. Autenticar sete XPORTs e sete codebooks, recuperar zeros binários e unir por SEQN sem excluir linhas.
2. Estimar prevalências com pesos específicos, estratos e PSU; manter a base de pesos positivos para análise por domínio.
3. Ajustar regressões logísticas exploratórias por casos completos e covariância de Taylor.
4. Comparar B1 (idade, sexo, escolaridade, renda/pobreza, tabagismo) e B2 (mais IMC, cintura e pressão arterial), sem biomarcadores ou identificadores como preditores. Raça/etnia apenas na caracterização e avaliação por grupos.
5. Validação aninhada de 4/3 folds agrupados por PSU; Dummy, logística, Random Forest e HistGradientBoosting; ajuste de hiperparâmetros, calibração e limiar nos folds internos. Limiar experimental com alvo de sensibilidade de 80%.
6. Avaliar OOF ponderado, importância por permutação externa da logística, subgrupos e sensibilidade à exclusão de borderline.

<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução

`pandas`

> Tabelas

`NumPy`

> Processamento numérico

`scikit-learn`

> Modelagem

`Plotly`

> Visualização compartilhada

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

SciPy e statsmodels apoiam a inferência amostral.

---

<a id="results"></a>

### Resultados e Interpretação

Referência NCHS reproduzida na precisão publicada: 11,3% diagnosticado, 4,5% não diagnosticado e 15,8% total (n=2.938). B2 melhorou AP e AUC nas seis comparações não Dummy.

| Coorte / modelo | AP B1 | AP B2 | AUC B1 | AUC B2 |
|---|---:|---:|---:|---:|
| MEC / Random Forest | 0.2426 | 0.3257 | 0.7399 | 0.7939 |
| Jejum / Logistic | 0.0883 | 0.1740 | 0.6700 | 0.7691 |

Na triagem de 2.529 participantes sem diagnóstico autorrelatado (156 flags), a logística B2 apresentou sensibilidade de 83,87%, especificidade de 57,84% e precisão de aproximadamente 9,6%. A especificidade nos adultos de 60+ foi de cerca de 21%. Não há superioridade estatística demonstrada nem vencedor definitivo.

<details>
<summary><strong>Limitações</strong></summary>

Transversal, sem incidência futura, validação clínica ou externa; baixa precisão e heterogeneidade de subgrupos. Inferência exploratória por casos completos, sem multiplicidade. IC logit-t e filtro de confiabilidade próprios, não equivalentes aos padrões oficiais NCHS. Estimativas de baixo peso suprimidas; bins esparsos omitidos; curvas em grade fixa, métricas AP/AUC nos scores OOF privados. Métricas preditivas não incluem IC de desenho; folds dependentes. Gestação desconhecida mantida. Sem reprodução central dos microdados.

</details>

---

<a id="resources"></a>

### Recursos do Projeto

[Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/diabetes_screening_and_risk_factor_analysis/reports/index.html) · [Notebook](./diabetes_screening_and_risk_factor_analysis.ipynb) · [Tabelas](./outputs/tables/) · [Gráficos Plotly](./outputs/figures/)

O notebook produz figuras Plotly nativas em inglês a partir das evidências agregadas, sem treinar novamente. O relatório consome esses outputs e as traduções correspondentes em português.

<a id="contents"></a>

<details>
<summary><strong>Árvore do projeto</strong></summary>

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

<a id="installation"></a>

### Instalação e Configuração

Utilize ambiente compatível com [requirements.txt](./requirements.txt). O notebook de evidências não baixa dados nem treina. Para reprodução científica independente, execute explicitamente em cópia isolada, usando snapshots verificados conforme o [contrato compartilhado](../../data_acquisition/contract.md). A origem, os hashes e a reconstrução estão em `prepare_data.py`. Não publique registros ou resultados individuais. As versões originais constam dos requisitos; não há certificação de instalação limpa ou reprodução binária.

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

O run original leu um CSV intermediário privado; diferenças de conversão numérica ou versões podem alterar resultados de uma nova execução. A reconstrução independente não foi executada nesta etapa.

---

<a id="validation"></a>

[Registros de validação](../../VALIDATION.md#diabetes-screening-and-risk-factor-analysis-pt-br).

---

<a id="references"></a>

### Referências

- CDC/NCHS: [NHANES August 2021–August 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023).
- [NCHS Data Brief 516](https://www.cdc.gov/nchs/products/databriefs/db516.htm).
- [NHANES analytic guidelines](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx).
- [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base).

---

<a id="license"></a>

### Licença

[Licenças do portfólio](../../README.pt-BR.md#license). Aplicam-se os [termos de uso do NCHS](https://www.cdc.gov/nchs/policy/data-user-agreement.html) aos dados NHANES; atribuição ao CDC/NCHS. Não há licença local duplicada nem reclassificação dos direitos de terceiros.
