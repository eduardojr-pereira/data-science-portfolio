<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Credit Risk Modeling

*Modelagem preditiva, econometria e gestão de risco financeiro.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/learning_labs/credit_risk_modeling/reports/index.html"><strong>Explorar o projeto interativo</strong></a></p>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Implicações Econômicas](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation)<br>
[Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

| Tecnologia | Finalidade |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Execução da análise |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) | Dados e tabelas |
| ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Processamento numérico |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Validação, pré-processamento e calibração |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Figuras analíticas |
| statsmodels | Inferência econométrica |
| CatBoost · XGBoost · LightGBM | Comparação de classificadores boosting |
| IPython · ipykernel | Execução do notebook |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do Projeto

<a id="contents"></a>

| Recurso | Finalidade |
|---|---|
| [Notebook](./credit_risk_modeling.ipynb) | Investigação completa e outputs executados |
| [Dataset](./datasets/credit_card_default.xls) | XLS original da UCI, com nome normalizado |
| [Dependências](./requirements.txt) | Perfil analítico de referência |
| [Figuras salvas](./outputs/figures/) | 14 PNGs históricos preservados; as figuras atuais do notebook são outputs Plotly interativos |
| [Tabelas salvas](./outputs/tables/) | 20 tabelas CSV e proveniência da extração |
| [Especificações interativas](./content/charts/) | 14 especificações de gráficos derivadas das tabelas salvas |
| [Preparação dos gráficos](./prepare_charts.py) | Reconstruir dados dos gráficos sem treinar modelos |
| [Testes](./tests/test_saved_evidence.py) | Verificar notebook, dataset, figuras, tabelas e dados dos gráficos |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

Execute `python -B tests/test_saved_evidence.py` no diretório do projeto com o ambiente de referência ativo. Esse teste valida as evidências armazenadas sem executar células do notebook. Para conferir somente os dados dos gráficos, execute `python -B prepare_charts.py --check`. O produtor Plotly compartilhado combina os templates de gráficos com as tabelas do notebook ou os CSVs autenticados. O notebook exibe as figuras; o relatório consome as mesmas especificações. A apresentação requer o checkout correspondente de EP Brand Assets (defina `EP_BRAND_ROOT` se necessário). Defina `PLOTLY_CHART_OUTPUT` como novo diretório externo para exportar explicitamente os gráficos de uma execução completa do notebook.

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
credit_risk_modeling/
├── content/
│   ├── chart_templates.json
│   ├── charts/
│   │   ├── ablation.json
│   │   ├── capacity_tradeoff.json
│   │   ├── class_weights.json
│   │   ├── ensemble_differences.json
│   │   ├── initial_benchmark.json
│   │   ├── monthly_finances.json
│   │   ├── odds_ratios.json
│   │   ├── permutation_importance.json
│   │   ├── policy_costs.json
│   │   ├── rating_diagnostics.json
│   │   ├── reliability.json
│   │   ├── sensitivity.json
│   │   ├── status_rates.json
│   │   └── subgroup_gaps.json
│   └── project_content.html
├── datasets/
│   └── credit_card_default.xls
├── outputs/
│   ├── figures/
│   │   ├── ablation.png
│   │   ├── capacity_tradeoff.png
│   │   ├── class_weights.png
│   │   ├── ensemble_differences.png
│   │   ├── initial_benchmark.png
│   │   ├── monthly_finances.png
│   │   ├── odds_ratios.png
│   │   ├── permutation_importance.png
│   │   ├── policy_costs.png
│   │   ├── rating_diagnostics.png
│   │   ├── reliability.png
│   │   ├── sensitivity.png
│   │   ├── status_rates.png
│   │   └── subgroup_gaps.png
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
├── tests/
│   └── test_saved_evidence.py
├── credit_risk_modeling.ipynb
├── prepare_charts.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

| Controle | Evidência |
|---|---|
| Dados | 30.000 registros; nenhum nulo na origem; seis verificações de isolamento entre partições |
| Reprodução | Execução científica histórica: 48 células de código, 14 PNGs e 40 controles aprovados; outputs Plotly regenerados sem novo treinamento |
| Abrangência | Métricas selecionadas de benchmark inicial, ablação e econometria; tabelas e probabilidades dos experimentos posteriores; holdout reproduzido |
| Notebook | 134 células, 14 capítulos; sem outputs de erro |
| Limitação | Reprodução no ambiente local com os mesmos dados e partições; não validação externa |

Os hashes identificam o registro analítico de 06/12/2026, as entradas originais e o notebook distribuído. O registro analítico identifica a execução; o hash do notebook distribuído identifica o artefato do repositório.

| Artefato | SHA-256 |
|---|---|
| UCI ZIP | `56c885f84457f6680f8438f02bfcdac9579323d8a94465ee5f26e32baa727602` |
| XLS | `30c6be3abd8dcfd3e6096c828bad8c2f011238620f5369220bd60cfc82700933` |
| Notebook — registro analítico | `76c2f2119f24b3a7b15b80f038b229ae41c71d90e1af9bd5adee33378418cf09` |
| Notebook distribuído | `d64f9b8e9dfeed82bc60e36eaffc9c78af7b7e5a723c8344b24ee3f46943d7f6` |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

As licenças aplicam-se somente aos materiais sobre os quais o autor detém os direitos necessários. Código executável autoral: MIT; conteúdo editorial e analítico autoral: CC BY-NC 4.0. Dados e materiais de terceiros mantêm seus próprios termos. O XLS da UCI é distribuído sob CC BY 4.0, com atribuição a I.-C. Yeh e preservação do conteúdo original.

| Licença | Escopo |
|---|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#mit) | Código autoral |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0) | Conteúdo autoral |
| [![CC BY 4.0](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_4_0_data.svg)](https://creativecommons.org/licenses/by/4.0/) | [UCI — Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) |

[EP Brand identity](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#brand-identity).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="Logo EP" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="E-mail" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
