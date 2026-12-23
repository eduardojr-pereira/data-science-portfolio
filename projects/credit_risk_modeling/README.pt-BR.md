<div align="center">

# Credit Risk Modeling

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Modelagem preditiva, econometria e gestão de risco financeiro.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/credit_risk_modeling/reports/index.html"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="overview"></a>

### Visão Geral

Estudo aplicado à inadimplência no mês seguinte de titulares de cartões de crédito em Taiwan, em 2005. A investigação combina econometria, classificação probabilística e análise econômica de decisões. A questão central é se a estimativa de risco pode subsidiar políticas de sinalização e priorização financeira sob custos e exposição hipotéticos, sem equiparar a classificação de inadimplência à previsão de perdas efetivas.

| Indicador | Valor |
|---|---:|
| Registros | 30.000 |
| Preditores financeiros originais | 19 |
| Holdout | 6.004 |
| Inadimplentes no holdout | 1.329 |
| Ajustes de validação cruzada | 405 |
| Figuras analíticas no notebook | 14 |

---

<a id="methodology"></a>

### Metodologia

1. **Dados e integridade:** verificar o XLS original, valores ausentes, códigos não documentados e perfis financeiros repetidos. Não excluir registros com alvos conflitantes em perfis iguais.
2. **Desenho experimental:** desenvolvimento (18.000), calibração (2.997), seleção de limiares (2.999) e holdout (6.004), isolados por grupos de perfis financeiros; cinco folds no desenvolvimento.
3. **Atributos:** 19 variáveis financeiras originais e atributos derivados; razão pagamento/faturas positivas indefinida em 602 registros de desenvolvimento, representada por zero no pré-processamento com indicador estrutural. Não houve comparação isolada de estratégias de imputação.
4. **Econometria e classificação:** GLM binomial com erros robustos por grupo; benchmarks, ablação, otimização limitada e ponderação de classes. Excluir sexo, idade, escolaridade e estado civil do treinamento.
5. **Seleção e decisão:** combinar dois CatBoost com pesos iguais, ajustar sigmoid na partição de calibração e selecionar limiares apenas na partição reservada para essa finalidade.
6. **Risco financeiro e governança:** simular EL = PD × LGD × EAD, avaliar capacidade operacional, importância por permutação agrupada e diferenças demográficas. Congelar decisões antes de avaliar o holdout.

<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução da análise

`pandas`

> Dados e tabelas

`NumPy`

> Processamento numérico

`scikit-learn`

> Validação, pré-processamento e calibração

`Plotly`

> Figuras analíticas

`statsmodels`

> Inferência econométrica

`CatBoost` `XGBoost` `LightGBM`

> Comparação de classificadores boosting

`IPython` `ipykernel`

> Execução do notebook

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Implicações Econômicas

#### Desempenho preditivo

| Métrica | CV de desenvolvimento¹ | Seleção de limiar | Holdout |
|---|---:|---:|---:|
| Average Precision | 0,559488 | 0,585994 | 0,574882 |
| ROC AUC | — | 0,798492 | 0,789218 |
| Brier Score | — | 0,129251 | 0,132300 |
| Log Loss | — | 0,414789 | 0,422728 |

¹ Média dos folds do ensemble antes da calibração. Não constitui comparação direta entre partições. O melhor classificador individual na CV obteve AP de 0,558396; a combinação apresentou ganho marginal e correlação de 0,995051 entre componentes. No holdout, o segundo componente isolado obteve AP de 0,575722. O ensemble foi mantido por ter sido selecionado antes da avaliação final. A calibração sigmoid elevou marginalmente Brier Score e Log Loss em relação ao ensemble bruto, apesar da PD média de 22,3251% frente a 22,1352% de defaults observados no holdout.

#### Decisão econômica (holdout)

| Política (custo FN:FP de 5:1) | Limiar | FN | FP | Recall | Custo total |
|---|---:|---:|---:|---:|---:|
| Convencional | 50% | 839 | 234 | 36,87% | 4.429 |
| Teórica | 16,67% | 314 | 1.700 | 76,37% | 3.270 |
| Empírica congelada | 18,0599% | 358 | 1.472 | 73,06% | 3.262 |

A redução de 26,35% refere-se a unidades hipotéticas de custo de classificação, não a perdas monetárias evitadas. O aumento dos falsos positivos e a sinalização de 40,69% da amostra exigem análise de capacidade e custos reais. Com custos iguais, a política empírica teve ligeira piora.

#### Risco de carteira (holdout)

| Cenário | LGD | CCF | EL (NT$ milhões) |
|---|---:|---:|---:|
| Favorável | 30% | 0% | 19,50 |
| Referência | 60% | 25% | 55,90 |
| Adverso | 90% | 50% | 109,20 |

No cenário de referência, a EAD aproximada totalizou NT$ 485,67 milhões; a proxy de perda condicionada aos defaults observados foi NT$ 54,66 milhões. Ambas dependem das hipóteses de exposição e severidade. Com capacidade de 600 contatos, ordenar por EL abrangeu NT$ 24,58 milhões dessa proxy, contra NT$ 18,39 milhões ao ordenar por PD (+33,65%), mas identificou menos inadimplentes (301 contra 432). Ordenar pela EL maximiza sua própria soma por construção; a comparação da proxy condicionada aos desfechos é mais informativa, porém não mede perdas efetivamente evitadas.

<details>
<summary><strong>Limitações e próximos passos</strong></summary>

- Dados históricos de Taiwan; não houve validação externa ou temporal.
- Seleção repetida sobre os mesmos folds; ganhos pequenos não constituem prova de superioridade estatística.
- Ausência de LGD, EAD e eficácia de intervenções observadas; cenários de sensibilidade não são previsões macroeconômicas ou mensurações regulatórias de Basileia/IFRS 9.
- Importância por permutação concentrada no histórico de atrasos; associações econométricas e importância não demonstram causalidade.
- Diferenças de desempenho por idade, escolaridade e outros grupos; ausência de atributos demográficos no treinamento não garante equidade. Grupos pequenos não sustentam conclusões.
- Investigar estabilidade em novos dados, alternativas de imputação e calibração, e custos operacionais verificáveis antes de qualquer aplicação real.

</details>

---

<a id="resources"></a>

### Recursos do Projeto

<a id="contents"></a>

| Recurso | Finalidade |
|---|---|
| [Notebook](./credit_risk_modeling.ipynb) | Investigação completa e outputs executados |
| [Dataset](./datasets/credit_card_default.xls) | XLS original da UCI, com nome normalizado |
| [Dependências](./requirements.txt) | Perfil analítico de referência |
| [Tabelas salvas](./outputs/tables/) | 20 tabelas CSV e proveniência da extração |
| [Especificações interativas](./outputs/figures/) | 14 figuras nativas em inglês e traduções em português |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |


<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
credit_risk_modeling/
├── content/
│   └── project_content.html
├── credit_risk_modeling.ipynb
├── datasets/
│   └── credit_card_default.xls
├── outputs/
│   ├── figures/
│   │   ├── ablation.json
│   │   ├── capacity_tradeoff.json
│   │   ├── class_weights.json
│   │   ├── ensemble_differences.json
│   │   ├── initial_benchmark.json
│   │   ├── monthly_finances.json
│   │   ├── odds_ratios.json
│   │   ├── permutation_importance.json
│   │   ├── policy_costs.json
│   │   ├── pt-BR/
│   │   │   ├── ablation.json
│   │   │   ├── capacity_tradeoff.json
│   │   │   ├── class_weights.json
│   │   │   ├── ensemble_differences.json
│   │   │   ├── initial_benchmark.json
│   │   │   ├── monthly_finances.json
│   │   │   ├── odds_ratios.json
│   │   │   ├── permutation_importance.json
│   │   │   ├── policy_costs.json
│   │   │   ├── rating_diagnostics.json
│   │   │   ├── reliability.json
│   │   │   ├── sensitivity.json
│   │   │   ├── status_rates.json
│   │   │   └── subgroup_gaps.json
│   │   ├── rating_diagnostics.json
│   │   ├── reliability.json
│   │   ├── sensitivity.json
│   │   ├── status_rates.json
│   │   └── subgroup_gaps.json
│   └── tables/
│       ├── ablation.csv
│       ├── class_weights.csv
│       ├── development_class_distribution.csv
│       ├── ensemble_comparison.csv
│       ├── ensemble_differences.csv
│       ├── extraction_manifest.json
│       ├── holdout_capacity.csv
│       ├── holdout_metrics.csv
│       ├── holdout_policy_costs.csv
│       ├── holdout_ratings.csv
│       ├── holdout_reliability.csv
│       ├── holdout_scenarios.csv
│       ├── holdout_sensitivity.csv
│       ├── holdout_subgroup_gaps.csv
│       ├── initial_feature_comparison.csv
│       ├── monthly_finances.csv
│       ├── odds_ratios.csv
│       ├── partitions.csv
│       ├── permutation_importance.csv
│       ├── status_rates.csv
│       └── threshold_subgroup_gaps.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

---

<a id="installation"></a>

### Instalação e Configuração

<a id="usage"></a>

Em uma cópia isolada do diretório do projeto, com CPython 3.14.4 no Linux, execute os comandos abaixo. O ambiente deve ficar fora do repositório. O perfil de dependências registra o ambiente verificado localmente; não constitui registro integral imutável do ambiente da execução analítica. Instalação limpa em outras plataformas não foi validada.

```bash
python3.14 -m venv "$HOME/credit-risk-env"
PY="$HOME/credit-risk-env/bin/python"
"$PY" -m pip install --only-binary=:all: -r requirements.txt
"$PY" -m pip check
```

Para reproduzir em uma cópia separada, a partir do diretório que contém o notebook e `datasets/`, utilize:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
"$PY" -m ipykernel install --user --name credit_risk_reproduction
"$PY" - <<'PYCODE'
from pathlib import Path
import nbformat
from nbclient import NotebookClient

notebook = nbformat.read("credit_risk_modeling.ipynb", as_version=4)
NotebookClient(
    notebook, kernel_name="credit_risk_reproduction", timeout=3600,
    resources={"metadata": {"path": str(Path.cwd())}},
).execute()
nbformat.write(notebook, "credit_risk_modeling_reproduced.ipynb")
PYCODE
```

A execução completa inclui 405 ajustes de CV, ajustes finais e avaliação já congelada. Não utilizar o holdout para nova seleção. Os outputs existentes podem ser inspecionados sem reexecução.

---

<a id="validation"></a>

[Registros de validação](../../VALIDATION.md#credit-risk-modeling-pt-br).

---

<a id="references"></a>

### Referências

- [Yeh, I.-C. (2016). *Default of Credit Card Clients* [Dataset]. UCI Machine Learning Repository.](https://doi.org/10.24432/C55S3H)
- [Yeh, I.-C., & Lien, C.-H. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*, 36(2), 2473–2480.](https://doi.org/10.1016/j.eswa.2007.12.020)
- [scikit-learn — StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html)
- [scikit-learn — Probability calibration](https://scikit-learn.org/stable/modules/calibration.html)
- [statsmodels — Generalized linear models](https://www.statsmodels.org/stable/glm.html)
- [Basel Committee on Banking Supervision — Basel Framework, CRE35](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/35/inforce/2019-12-15/published/2019-12-15)
- [IFRS Foundation — IFRIC Update, March 2022 (IFRS 9, paragraph 5.5.17)](https://www.ifrs.org/news-and-events/updates/ifric/2022/ifric-update-march-2022/)

---

<a id="license"></a>

### Licença

As licenças aplicam-se somente aos materiais sobre os quais o autor detém os direitos necessários. Código executável autoral: MIT; conteúdo editorial e analítico autoral: CC BY-NC 4.0. Dados e materiais de terceiros mantêm seus próprios termos. O XLS da UCI é distribuído sob CC BY 4.0, com atribuição a I.-C. Yeh e preservação do conteúdo original.

| Licença | Escopo |
|---|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit) | Código autoral |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0) | Conteúdo autoral |
| [![CC BY 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_4_0_data.svg)](https://creativecommons.org/licenses/by/4.0/) | [UCI — Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) |

[EP Brand identity](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#brand-identity).
