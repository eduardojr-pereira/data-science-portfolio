<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Triagem de Diabetes e Análise de Fatores de Risco

*Epidemiologia ponderada e classificação transversal*

</div>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Interpretação](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation) · [Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 11 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

Execução científica em 10/12/2026: 20 configurações, 80 folds externos, seis testes sintéticos de desenho, benchmark com três estimativas e erros-padrão na precisão publicada. Evidências agregadas reconciliadas antes da apresentação. O teste abaixo não treina nem acessa a rede.

```bash
python -B tests/test_saved_evidence.py
```

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- CDC/NCHS: [NHANES August 2021–August 2023](https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2021-2023).
- [NCHS Data Brief 516](https://www.cdc.gov/nchs/products/databriefs/db516.htm).
- [NHANES analytic guidelines](https://wwwn.cdc.gov/nchs/nhanes/analyticguidelines.aspx).
- [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

[Licenças do portfólio](../../README.pt-BR.md#license). Aplicam-se os [termos de uso do NCHS](https://www.cdc.gov/nchs/policy/data-user-agreement.html) aos dados NHANES; atribuição ao CDC/NCHS. Não há licença local duplicada nem reclassificação dos direitos de terceiros.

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
