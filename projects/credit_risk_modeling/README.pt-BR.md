<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Modelagem de Risco de Crédito

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Modelagem preditiva, econometria e gestão de risco financeiro.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/credit_risk_modeling/reports/index.html?lang=pt-BR"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="data-sources"></a>

### Fontes de Dados

A base [Default of Credit Card Clients](https://doi.org/10.24432/C55S3H), de I.-C. Yeh (2016), disponibilizada pela UCI sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), contém 30.000 registros de Taiwan em 2005. O [XLS original](./datasets/credit_card_default.xls) mantém o conteúdo do arquivo de origem, com nome normalizado. São utilizados 19 preditores financeiros originais; o desfecho é a inadimplência no mês seguinte.

> [!CAUTION]
> Dados históricos de Taiwan, sem validação externa ou temporal.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

Estudo aplicado à inadimplência no mês seguinte de titulares de cartões de crédito em Taiwan, em 2005. A investigação combina econometria, classificação probabilística e análise econômica de decisões. A questão central é se a estimativa de risco pode subsidiar políticas de sinalização e priorização financeira sob custos e exposição hipotéticos, sem equiparar a classificação de inadimplência à previsão de perdas efetivas.

#### Metodologia

1. **Dados e integridade:** verificar o XLS original, valores ausentes, códigos não documentados e perfis financeiros repetidos. Não excluir registros com alvos conflitantes em perfis iguais.
2. **Desenho experimental:** desenvolvimento (18.000), calibração (2.997), seleção de limiares (2.999) e holdout (6.004), isolados por grupos de perfis financeiros; cinco folds no desenvolvimento.
3. **Atributos:** 19 variáveis financeiras originais e atributos derivados; razão pagamento/faturas positivas indefinida em 602 registros de desenvolvimento, representada por zero no pré-processamento com indicador estrutural. Não houve comparação isolada de estratégias de imputação.
4. **Econometria e classificação:** GLM binomial com erros robustos por grupo; benchmarks, ablação, otimização limitada e ponderação de classes. Excluir sexo, idade, escolaridade e estado civil do treinamento.
5. **Seleção e decisão:** combinar dois CatBoost com pesos iguais, ajustar sigmoid na partição de calibração e selecionar limiares apenas na partição reservada para essa finalidade.
6. **Risco financeiro e governança:** simular EL = PD × LGD × EAD (perda esperada, probabilidade de inadimplência, perda dado o default e exposição no default, respectivamente), avaliar capacidade operacional, importância por permutação agrupada e diferenças demográficas. Congelar decisões antes de avaliar o holdout.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/), [CatBoost](https://catboost.ai/), [XGBoost](https://xgboost.readthedocs.io/), [LightGBM](https://lightgbm.readthedocs.io/) |
| Econometria | [statsmodels](https://www.statsmodels.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para as instruções de ambiente.

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Interpretação

#### Desempenho preditivo

A CV de desenvolvimento¹ informa apenas a Average Precision (0,559488). Sel. indica a seleção do limiar e Teste indica o holdout.

AP = precisão média; AUC = área sob a curva ROC; Brier = escore de Brier; LL = perda logarítmica.

| Métrica | Sel. | Teste |
| --- | ---: | ---: |
| AP | 0,585994 | 0,574882 |
| AUC | 0,798492 | 0,789218 |
| Brier | 0,129251 | 0,132300 |
| LL | 0,414789 | 0,422728 |

¹ AP média do ensemble entre as partições, antes da calibração. Não constitui comparação direta entre partições. O melhor classificador individual na CV obteve AP de 0,558396; a combinação apresentou ganho marginal e correlação de 0,995051 entre os escores dos componentes. No holdout, o segundo componente isolado obteve AP de 0,575722. O ensemble foi mantido por ter sido selecionado antes da avaliação final. A calibração sigmoid elevou marginalmente Brier Score e Log Loss em relação ao ensemble bruto, apesar da PD média de 22,3251% frente a 22,1352% de defaults observados no holdout.

#### Decisão econômica (holdout)

**Decisões econômicas** — razão de custos FN:FP de 5:1. Base indica a política convencional.

T = política teórica. E = política empírica congelada.

| Regra | Limiar | Custo total |
| --- | ---: | ---: |
| Base | 50% | 4.429 |
| T | 16,67% | 3.270 |
| E | 18,0599% | 3.262 |

**Desempenho classificatório**

| Regra | FN / FP | Recall |
| --- | ---: | ---: |
| Base | 839 / 234 | 36,87% |
| T | 314 / 1.700 | 76,37% |
| E | 358 / 1.472 | 73,06% |

A redução de 26,35% refere-se a unidades hipotéticas de custo de classificação, não a perdas monetárias evitadas. O aumento dos falsos positivos e a sinalização de 40,69% da amostra exigem análise de capacidade e custos reais. Com custos iguais, a política empírica teve ligeira piora.

#### Risco de carteira (holdout)

CCF designa o fator de conversão de crédito assumido.

EL em milhões de NT$.

| Cenário | LGD / CCF | EL |
| --- | ---: | ---: |
| Favorável | 30% / 0% | 19,50 |
| Referência | 60% / 25% | 55,90 |
| Adverso | 90% / 50% | 109,20 |

No cenário de referência, a EAD aproximada totalizou NT$ 485,67 milhões; a proxy de perda condicionada aos defaults observados foi NT$ 54,66 milhões. Ambas dependem das hipóteses de exposição e severidade. Com capacidade de 600 contatos, ordenar por EL abrangeu NT$ 24,58 milhões dessa proxy, contra NT$ 18,39 milhões ao ordenar por PD (+33,65%), mas identificou menos inadimplentes (301 contra 432). Ordenar pela EL maximiza sua própria soma por construção; a comparação da proxy condicionada aos desfechos é mais informativa, porém não mede perdas efetivamente evitadas.


---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

<a id="contents"></a>

| Recurso | Finalidade |
|---|---|
| [Notebook](./credit_risk_modeling.ipynb) | Classificação de inadimplência e análise econômica de decisões |
| [Resultados](./outputs/tables/) | 20 tabelas CSV e proveniência da extração |
| [Gráficos JSON](./outputs/figures/) | 14 figuras JSON nativas em inglês e traduções em português |
| [Testes](./tests/) | Validação de evidências salvas |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
credit_risk_modeling/
├── content/
├── datasets/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── credit_risk_modeling.ipynb
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
└── translations.json
```

</details>

<a id="references"></a>

#### Referências

Os links do scikit-learn cobrem a estratificação por grupos com `StratifiedGroupKFold` e a calibração de probabilidades.

| Referência | Acesso |
|---|---|
| Yeh, I.-C., & Lien, C.-H. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications*, 36(2), 2473–2480. | [DOI](https://doi.org/10.1016/j.eswa.2007.12.020) |
| Partições por grupo e estrato | [Docs](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html) |
| Calibração de probabilidades | [Docs](https://scikit-learn.org/stable/modules/calibration.html) |
| statsmodels — Generalized linear models | [GLM](https://www.statsmodels.org/stable/glm.html) |
| Basel Committee on Banking Supervision — Basel Framework, CRE35 | [BIS](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/35/inforce/2019-12-15/published/2019-12-15) |
| IFRS Foundation — IFRIC Update, March 2022 (IFRS 9, paragraph 5.5.17) | [IFRS](https://www.ifrs.org/news-and-events/updates/ifric/2022/ifric-update-march-2022/) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia Experimental | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Árvores e Ensembles | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/09_arvores_ensembles.pdf) |
| Avaliação de Classificadores | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/10_avaliacao_classificadores.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/credit_risk_modeling
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab credit_risk_modeling.ipynb
```

Selecione o kernel do ambiente isolado e verifique `sys.executable`. Inspecione os resultados salvos sem executar o notebook no repositório.

<a id="usage"></a>

#### 3. Reprodução isolada

Para reproduzir em uma cópia separada, a partir do diretório que contém o notebook e `datasets/`, utilize:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1
python -m ipykernel install --user --name credit_risk_reproduction
python - <<'PYCODE'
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

### Testes e Validação

Consulte os [registros de validação](../../VALIDATION.md#credit-risk-modeling-pt-br).

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Linux x86-64; CPython 3.14.4; pip 26.2. A instalação limpa dos 65 requisitos fixados (64 versões históricas mais JupyterLab 4.6.6) foi aprovada exclusivamente com wheels, incluindo `pip check` e verificação da versão do JupyterLab. A instalação multiplataforma e uma nova execução científica integral não foram verificadas.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

Execução histórica: 48 células de código, 40 controles de reconciliação, 134 células no notebook e 14 figuras nativas (13 no relatório). Os três testes de evidências armazenadas passaram no ambiente limpo: fonte e notebook, 14 figuras reconstruídas e tabelas salvas. Não houve novo ajuste de modelos.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

<details>
<summary><strong>Limitações e próximos passos</strong></summary>

- Seleção repetida sobre os mesmos folds; ganhos pequenos não constituem prova de superioridade estatística.
- Ausência de LGD, EAD e eficácia de intervenções observadas; cenários de sensibilidade não são previsões macroeconômicas ou mensurações regulatórias de Basileia/IFRS 9.
- Importância por permutação concentrada no histórico de atrasos; associações econométricas e importância não demonstram causalidade.
- Diferenças de desempenho por idade, escolaridade e outros grupos; ausência de atributos demográficos no treinamento não garante equidade. Grupos pequenos não sustentam conclusões.
- Investigar estabilidade em novos dados, alternativas de imputação e calibração, e custos operacionais verificáveis antes de qualquer aplicação real.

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
