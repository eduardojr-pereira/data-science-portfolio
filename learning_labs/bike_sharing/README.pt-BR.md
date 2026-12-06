<a id="readme-top"></a>

<p align="right"><a href="./README.md">Read in English</a></p>

<div align="center">

# Análise da Demanda por Bicicletas Compartilhadas

*Análise histórica da demanda diária e horária, comportamento dos usuários, validação temporal e insights operacionais interativos.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html"><strong>Explorar o projeto interativo</strong></a></p>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Insights Operacionais](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation)<br>
[Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

## Visão Geral

Este estudo analisa o sistema Capital Bikeshare (Washington, D.C., 2011–2012) para entender como a demanda varia ao longo do dia, do calendário e entre usuários ocasionais e registrados, e como esses padrões podem orientar hipóteses de planejamento operacional. A análise combina exploração de dados e estimação retrospectiva da demanda com validação cronológica.

| Indicador | Valor |
|---|---:|
| Total de aluguéis | 3.292.679 |
| Observações diárias | 731 |
| Registros horários | 17.379 |
| Período | 2011–2012 |
| Gráficos interativos | 16 |

O relatório vinculado no cabeçalho ainda corresponde à versão pública anterior; a integração canônica foi validada localmente e aguarda publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

<a id="technologies"></a>

## Metodologia

1. **Preparação dos dados:** conciliação das agregações diária e horária da UCI; verificação de integridade e da identidade `casual + registered = cnt`.
2. **Análise exploratória:** sazonalidade, clima, calendário, perfis horários e segmentos de usuários.
3. **Pré-processamento:** `Pipeline` e `ColumnTransformer` ajustados dentro de cada fold; componentes da variável-alvo excluídos das features.
4. **Validação cronológica:** 584 dias de desenvolvimento e 147 de teste; 13.891 registros horários de desenvolvimento e 3.488 de teste. Teste a partir de 07/08/2012; `TimeSeriesSplit(n_splits=4, gap=1)` apenas no desenvolvimento.
5. **Seleção de modelos:** comparação por RMSE médio de validação cruzada; avaliação do modelo selecionado no teste cronológico. A demonstração de ajuste por GridSearch é separada e não avalia estimadores ajustados no teste.
6. **Visualização:** resultados salvos e especificações de gráficos interativos, sem recalcular previsões para o relatório.

### Tecnologias utilizadas

| Tecnologia | Finalidade |
|:---:|---|
| ![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) | Análise e scripts |
| ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) ![NumPy](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/numpy.svg) | Validação e processamento numérico |
| ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg) | Pipelines, regressão e validação temporal |
| ![Matplotlib](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/matplotlib.svg) | Figuras PNG |
| ![Plotly](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/plotly.svg) | Visualizações interativas |
| ![JupyterLab](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/jupyterlab.svg) | Execução e inspeção do notebook |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

<a id="business-context"></a>

## Resultados e Insights Operacionais

### Demanda e decisões operacionais

| Evidência | Aplicação potencial |
|---|---|
| Crescimento de **64,4%** na média diária de 2011 para 2012 | Investigar capacidade em períodos de maior demanda. |
| Pico médio de **461,5** aluguéis entre 17h e 18h, nas horas registradas | Investigar janelas de redistribuição, sujeitas à validação por estação. |
| Perfis distintos de usuários ocasionais e registrados | Avaliar necessidades por horário e dia útil, relacionadas a lazer e deslocamento. |

### Avaliação dos modelos

| Indicador | Diário | Horário |
|---|---:|---:|
| Modelo selecionado | Polynomial ridge (degree 2) | Random forest |
| RMSE médio — CV | 1.427,13 | 102,65 |
| RMSE — teste | 2.101,41 | 121,83 |
| MAE — teste | 1.968,90 | 84,95 |
| R² — teste | −0,257 | 0,695 |
| Desvio-padrão amostral — RMSE da CV | 563,99 | 18,11 |
| Erro médio com sinal — teste | -1.826,16 | -74,73 |
| Melhor referência avaliada somente no treino — RMSE de teste | 2.529,18 | 144,89 |
| Redução relativa do RMSE frente à referência | 16,91% | 15,92% |

As melhores referências avaliadas exclusivamente no treino são a mediana diária e a média horária agrupada por hora e tipo de dia útil. As reduções de RMSE no holdout são retrospectivas, não nova validação independente. O erro com sinal é estimado menos observado; ambos os modelos subestimam em média. A dispersão amostral dos folds é descritiva, não intervalo de confiança.

Os erros absolutos têm unidades distintas (aluguéis por dia e por hora). O R² diário negativo indica desempenho inferior à constante igual à média do período de teste; houve subestimação sistemática no final de 2012. O Random Forest diário apresentado nas importâncias é ilustrativo, não o modelo selecionado. Consulte as [métricas diárias](./outputs/metrics.json) e [horárias](./outputs/hourly/metrics.json).

<details>
<summary><strong>Limitações e próximos passos</strong></summary>

- Estimação retrospectiva condicional com clima observado no mesmo período; não é previsão operacional validada nem inferência causal.
- O teste cronológico já foi inspecionado em revisão anterior; não é uma avaliação completamente independente entre versões. Os resultados antigos com outro particionamento e pré-processamento não são diretamente comparáveis.
- Há 76 dias incompletos e 165 horas sem registro; não foram imputadas como demanda zero.
- Não há dados de estação, rupturas de estoque, custos de redistribuição ou espera; decisões de operação são hipóteses, não impactos medidos.
- Priorizar dados independentes, variáveis disponíveis no momento da previsão e validação prospectiva, sem otimizar repetidamente no mesmo teste.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

<a id="contents"></a>

## Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Análises diária e horária |
| [Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html) | Exploração das evidências e resultados |
| [Datasets](./datasets/) | [Dados diários](./datasets/day.csv) e [horários](./datasets/hour.csv) da UCI |
| [Outputs](./outputs/) | Figuras, métricas e tabelas exportadas; comparações [diária](./outputs/tables/model_comparison.csv) e [horária](./outputs/hourly/tables/hourly_model_comparison.csv) |
| [Especificações dos gráficos](./content/charts/) | 16 especificações JSON |
| [Preparação dos gráficos](./prepare_charts.py) | Geração das especificações a partir dos resultados salvos |
| [Testes](./tests/) | Validação das especificações |
| [Análise](./requirements.txt) · [Validação](./requirements_validation.txt) · [Interativo](./requirements_interactive.txt) | Perfis de dependências Python |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<details>
<summary><strong>Estrutura de diretórios</strong></summary>

```text
bike_sharing/
├── content/
│   ├── charts/
│   │   ├── plot-composition.json
│   │   ├── plot-corr.json
│   │   ├── plot-cv.json
│   │   ├── plot-demand.json
│   │   ├── plot-holdout.json
│   │   ├── plot-hourly-cv.json
│   │   ├── plot-hourly-errors.json
│   │   ├── plot-hourly-heatmap.json
│   │   ├── plot-hourly-holdout.json
│   │   ├── plot-hourly-profile.json
│   │   ├── plot-hourly-workday.json
│   │   ├── plot-importance.json
│   │   ├── plot-residuals.json
│   │   ├── plot-seasonality.json
│   │   ├── plot-weather.json
│   │   └── plot-weekday.json
│   └── project_content.html
├── datasets/
│   ├── day.csv
│   └── hour.csv
├── outputs/
│   ├── figures/
│   │   ├── correlation_matrix.png
│   │   ├── cross_validation_comparison.png
│   │   ├── demand_patterns.png
│   │   ├── distributions.png
│   │   ├── holdout_predictions.png
│   │   ├── random_forest_importances.png
│   │   ├── random_forest_tree_excerpt.png
│   │   ├── rentals_by_weather.png
│   │   ├── rider_type_mix.png
│   │   └── weekday_and_season.png
│   ├── hourly/
│   │   ├── figures/
│   │   │   ├── hourly_holdout.png
│   │   │   ├── hourly_rider_segments.png
│   │   │   ├── weekday_hour_heatmap.png
│   │   │   └── workingday_hourly_profiles.png
│   │   ├── tables/
│   │   │   ├── hourly_holdout_predictions.csv
│   │   │   ├── hourly_model_comparison.csv
│   │   │   └── mean_rentals_by_hour.csv
│   │   └── metrics.json
│   ├── tables/
│   │   ├── holdout_predictions.csv
│   │   ├── model_comparison.csv
│   │   └── random_forest_feature_importance.csv
│   └── metrics.json
├── tests/
│   └── test_chart_specs.py
├── README.md
├── README.pt-BR.md
├── bike_sharing_analysis.ipynb
├── prepare_charts.py
├── project.json
├── requirements.txt
├── requirements_interactive.txt
├── requirements_validation.txt
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

<a id="usage"></a>

## Instalação e Configuração

Execute os passos em ordem. Se já possui o repositório completo, acesse o diretório do projeto; se usa Sparse Checkout, adicione `learning_labs/bike_sharing` a partir da raiz com `git sparse-checkout add learning_labs/bike_sharing`.

**1. Clonar apenas o projeto**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set learning_labs/bike_sharing
cd learning_labs/bike_sharing
```

**2. Preparar um ambiente de referência isolado**

O interpretador de referência auditado é o CPython 3.14.4. Os três arquivos de requisitos fixam as dependências diretas e transitivas de seus respectivos perfis. Instale o pip de referência separadamente, antes das dependências do projeto.

Os comandos seguintes utilizam Linux/Bash e mantêm os ambientes virtuais fora do repositório de origem.

```bash
PROJECT="$(pwd -P)"
mkdir -p "$HOME/Downloads"
WORK=$(mktemp -d "$HOME/Downloads/bike-environment-XXXXXXXX")
python3.14 --version
python3.14 -m venv "$WORK/analysis"
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: pip==26.2
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: -r requirements.txt
"$WORK/analysis/bin/python" -m pip check
```

**3. Instalar o perfil interativo opcional**

```bash
"$WORK/analysis/bin/python" -m pip install --only-binary=:all: -r requirements_interactive.txt
"$WORK/analysis/bin/python" -m pip check
```

Esse perfil inclui os requisitos analíticos e acrescenta JupyterLab e ipykernel. O perfil de validação é separado e está documentado abaixo.

**4. Inspecionar o notebook**

```bash
"$WORK/analysis/bin/python" -m jupyterlab bike_sharing_analysis.ipynb
```

Inspecione os resultados armazenados sem executar as células. Qualquer futura reexecução analítica deverá utilizar uma cópia separada do projeto fora de repositórios Git; o notebook protege os outputs versionados ao bloquear a inicialização normal dentro de um repositório. A análise não exige internet após a instalação das dependências.

**Dependência cromática das figuras estáticas (execuções futuras autorizadas).** O notebook utiliza o `config/colormaps.json` canônico do EP no commit `6b90b2e665c25e4400a0b65025f01ec51d9a86f5` (SHA-256 `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`, Scientific Colour Maps 9.0.0). Informe o caminho local absoluto pela variável `EP_COLORMAPS_PATH` antes de iniciar o Jupyter; utilize um checkout nessa revisão exata e confira o HEAD. O notebook rejeita catálogo ausente ou divergente e não o baixa. O perfil estático Light usa o ciclo categórico EP, papéis de séries e estilos de linha consistentes, Nuuk para escalas sequenciais, Vik para divergência e VikO para codificações cíclicas. O consumidor interativo Plotly permanece independente. Os PNGs e outputs armazenados foram gerados com esse código na execução isolada registrada abaixo. Novas execuções devem permanecer fora do Git.

**Protocolo temporal comum.** A revisão executada utiliza a mesma divisão 80/20 por datas únicas e quatro folds expansivos com um dia de intervalo, dispersão amostral do RMSE dos folds (`ddof=1`), pré-processamento exclusivamente no treino e referências de média, mediana e médias por grupos de calendário (dia da semana no diário; hora e tipo de dia útil no horário; grupos ausentes usam a média do treino). As referências são reportadas separadamente dos candidatos predefinidos (preservado o candidato mediana diário). A seleção nunca utiliza o holdout; registrar RMSE, MAE, R² e viés com sinal. Combinações data-hora ausentes permanecem ausentes. Os detalhes da CV horária seguem o contrato JSON diário `candidate_cv` / `fold_rmse`; o CSV é um resumo. O holdout já consultado é retrospectivo, não validação independente nem evidência de previsão operacional.

O ambiente de referência foi resolvido e verificado no Linux. Seus requisitos foram conferidos contra os pacotes instalados e auditados por meio de dry-runs offline. As 25 células de código foram executadas com sucesso no ambiente Linux auditado em 2026-12-05; a instalação limpa em um novo ambiente ainda não foi comprovada. Em 06/12/2026 os três perfis de dependências foram alinhados ao ambiente instalado auditado; `pip check` e três dry-runs offline passaram. Esses testes não comprovam instalação limpa nem ausência de vulnerabilidades.

O ambiente exato de geração dos resultados históricos anteriores não foi integralmente estabelecido. A execução atual está documentada separadamente abaixo. Para gerar o site completo, siga o [contrato do builder](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/builder.pt-BR.md) com o checkout integral do Portfolio.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

## Testes e Validação

| Verificação | Evidência registrada |
|---|---|
| Integridade dos dados | Sem nulos ou duplicações data/hora; totais conciliados e identidade da variável-alvo verificada |
| `day.csv` original | SHA-256 `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be` |
| `hour.csv` original | SHA-256 `e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f` |
| ZIP da UCI recuperado em 2026-12-01 (UTC) | SHA-256 `b70182d0d0508e9abbb79306ce5c0cec34869000f8220175ac83d11dbe845401` |
| Verificação da origem | Os dois CSVs versionados são idênticos, byte a byte, aos arquivos da distribuição recuperada da UCI. |
| Integridade dos resultados analíticos | Os 22 outputs atuais (14 PNG, 6 CSV e 2 JSON) foram verificados por SHA-256 contra o manifesto da execução isolada. Os resultados anteriores permanecem na revisão Git histórica `8f4cb75`. |
| Cadeia de evidências | O notebook documenta o fluxo analítico e as exportações; `prepare_charts.py` lê os datasets e outputs CSV/JSON selecionados para preparar as 16 especificações de gráficos. `project.json` declara os recursos do relatório e as referências da vitrine. |
| Limitação da proveniência | A execução atual demonstra reprodutibilidade local desse protocolo, não o ambiente exato dos outputs históricos anteriores nem desempenho em holdout independente. |
| Notebook | 57 células, incluindo 25 de código, todas executadas sem erros. Outputs armazenados preservados da execução autenticada; apenas markdown reconciliado posteriormente. |
| Relatório | Build integrado e testes de navegador aprovados localmente; não equivalem à reexecução do notebook |

### Execução analítica registrada

Concluída em cópia isolada em 2026-12-05 (UTC), 25 células de código, 22 exports; RMSE, MAE e R² históricos do holdout reproduzidos exatamente nos dois modelos. Posteriormente o markdown do notebook foi reconciliado, sem alterar código nem outputs armazenados.

Python 3.14.4; numpy 2.5.4, pandas 3.1.1, scikit-learn 1.9.1, matplotlib 3.11.2, cycler 0.12.1, nbformat 5.11.1, nbclient 0.11.0, jupyter-client 8.10.0, ipykernel 7.4.0, joblib 1.6.0.

- EP SHA: `6b90b2e665c25e4400a0b65025f01ec51d9a86f5`
- Catálogo EP SHA-256: `ebdc1b3bf3b8c519da4b28f345effbd233594a1ec8501abf97b2d885db92e71c`
- Notebook-fonte SHA-256: `02907dcc0a26a48ad34ede3d078c92f5e43d5803d5672bab7c29891cc766cfaa`
- Notebook executado antes da reconciliação de markdown SHA-256: `73d0ed6ae7223027a48dd38e0641f788cdfc555e166436259ce77b7d5c950b38`
- Manifesto original da execução SHA-256: `5e22499609bcb60bcc8f46833b647dfbdf8a996cbe4adcc168d4cc04698d5805`

### Preparação e validação dos gráficos

A partir do diretório do projeto e com o ambiente ativo, prepare uma cópia externa das especificações. O script lê dados, previsões exportadas, métricas e tabelas existentes; não treina modelos nem publica dados. `project.json` (schema v3) declara os recursos autorizados; `translations.json` é a fonte canônica de todos os textos bilíngues, inclusive dos gráficos. O gerador resolve as chaves existentes, rejeita mensagens ausentes ou inválidas e exporta uma cópia completa do dicionário somente no diretório candidato.

**Preparar e validar em ambiente separado**

O perfil de validação inclui as bibliotecas necessárias ao gerador de gráficos, Plotly, validação JSON Schema e as dependências Python testadas da EP. Não exige o ambiente analitico completo.

Execute os comandos a partir do diretório do projeto. Defina `EP_VALIDATION_COMMIT` com o SHA completo da revisão EP aprovada e compatível com a revisão atual do Portfolio, conforme o registro da integração. O SHA histórico da execução científica acima autentica o catálogo cromático e não substitui o pin de integração. O aceite integrado permanece uma verificação separada. Os comandos de instalação abaixo são um procedimento de reprodução; a instalação limpa ainda não foi comprovada neste ciclo.

```bash
set -euo pipefail
: "${EP_VALIDATION_COMMIT:?Set the approved full EP commit SHA}"
[[ "$EP_VALIDATION_COMMIT" =~ ^[0-9a-f]{40}$ ]]
PROJECT="$(pwd -P)"
mkdir -p "$HOME/Downloads"
WORK=$(mktemp -d "$HOME/Downloads/bike-validation-XXXXXXXX")
python3.14 -m venv "$WORK/validation"
PY="$WORK/validation/bin/python"
"$PY" -m pip install --only-binary=:all: pip==26.2
"$PY" -m pip install --only-binary=:all: -r requirements_validation.txt
"$PY" -m pip check

git clone --no-checkout https://github.com/eduardojr-pereira/ep-brand-assets.git "$WORK/ep-brand-assets"
git -C "$WORK/ep-brand-assets" checkout --detach "$EP_VALIDATION_COMMIT"
test "$(git -C "$WORK/ep-brand-assets" rev-parse HEAD)" = "$EP_VALIDATION_COMMIT"

"$PY" -I -B prepare_charts.py --project "$PROJECT" --output "$WORK/charts-candidate"
"$PY" -I -B tests/test_chart_specs.py --project "$PROJECT" --prepared "$WORK/charts-candidate" --brand "$WORK/ep-brand-assets"
```

Os 25 testes comparam as 16 especificações interativas regeneradas com as versionadas, validam o adaptador canônico e o Plotly e conferem o protocolo temporal comum, folds, médias, desvio-padrão amostral, seleção, cobertura do holdout, referências calculadas apenas no treino e métricas incluindo viés (tolerância de 0,001 nas métricas recalculadas a partir dos CSVs arredondados). Os candidatos permanecem fora do repositório de origem. A suíte verifica também a igualdade integral do dicionário candidato com o original; nenhuma tradução autoral é regenerada.

<details>
<summary><strong>Definições analíticas e representação cromática</strong></summary>

São preservados os identificadores e definições dos 16 gráficos: seletor de usuários e intervalo de datas, médias mensais/anuais diárias, totais anuais por segmento, médias e contagens por clima/dia da semana, correlações de Pearson, médias e desvios-padrão da validação cruzada, testes cronológicos, resíduos observado menos estimado, 12 importâncias ilustrativas por impureza de Random Forest, perfis horários, médias por dia/hora, perfis por dia útil e MAE horário. Horas ausentes não são imputadas; previsões exportadas não são recalculadas. O modelo diário selecionado é Polynomial ridge, não o Random Forest ilustrativo. O heatmap horário usa código numérico localizado do dia da semana no hover (0=domingo); o contrato não traduz texto bidimensional por célula. Identificadores técnicos das variáveis em correlações e importâncias são preservados.

As figuras estáticas e os gráficos interativos são evidências complementares, não reproduções individuais. O notebook utiliza uma matriz de correlação com oito variáveis, boxplots dos folds de validação cruzada, até 15 importâncias de variáveis, médias mensais combinadas, proporções totais por segmento e até 168 registros iniciais do holdout horário. O relatório utiliza sete variáveis de correlação, médias e desvios-padrão da CV, 12 importâncias, médias mensais por ano, totais anuais por segmento e os 3.488 registros do holdout horário. Os identificadores técnicos das variáveis nos gráficos de correlação e importância permanecem inalterados.

| Paleta | Aplicações |
|---|---|
| EP Muted Pastel | 7 gráficos categóricos |
| Nuuk | 6 gráficos: clima (códigos 1–4), RMSE de CV diário e horário, importância, heatmap horário e MAE horário |
| Vik | 2 gráficos: correlação e resíduos com limites simétricos centrados em zero |
| VikO | 1 gráfico: dia da semana (0–6, domínio periódico 0–7) |

O texto da validação cruzada permanece no hover, não sobre as barras; o modelo diário selecionado conserva a indicação por padrão. As especificações preservam coordenadas, barras de erro, traduções e outputs originais. Consulte o [Sistema Cromático](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/colormaps.pt-BR.md).

</details>

<details>
<summary><strong>Integração com a vitrine</strong></summary>

`project.json` seleciona três gráficos originais e duas métricas derivadas; `translations.json` possui rótulos e legendas. A variação diária normaliza totais anuais por 365 e 366 dias; a média no pico usa `hr=17`, coluna `cnt`, no CSV horário. Não duplica resultados, imagens ou conteúdo institucional. A infraestrutura de apresentação pertence ao EP Brand Assets.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

## Referências

| Recurso | Link |
|---|---|
| Dataset original e atribuição | Fanaee-T, H. (2013). [Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) [Dataset]. UCI Machine Learning Repository. [DOI: 10.24432/C5W894](https://doi.org/10.24432/C5W894). |
| Artigo científico associado | Fanaee-T, H.; Gama, J. (2014). *Event labeling combining ensemble detectors and background knowledge*. Progress in Artificial Intelligence, 2, 113–127. [DOI: 10.1007/s13748-013-0040-3](https://doi.org/10.1007/s13748-013-0040-3). |
| Machine Learning | [Knowledge Base — Área 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Data Analysis & Visualization | [Knowledge Base — Área 02](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/02_data_analysis_visualization) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Regressão Linear | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) |
| Vazamento de dados e pipelines | [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) |
| Validação cronológica | [scikit-learn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) |

<details>
<summary><strong>Proveniência das evidências</strong></summary>

Os três gráficos de Projetos Selecionados referenciam as especificações originais do relatório. Os 12 SVGs de estudos substituídos não são distribuídos pela implementação atual; a revisão de direitos desses arquivos permanece pendente. Os hashes e a proveniência histórica permanecem no [registro imutável do Git](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). Não há concessão de direitos decorrente dessa referência. Os dados e outputs analíticos originais permanecem preservados.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

## Licença

Estas licenças se aplicam somente aos materiais sobre os quais o autor detém os direitos necessários; código e conteúdo editorial podem estar sujeitos a licenças distintas.

Arquivos de conteúdo misto seguem a licença aplicável a cada parte: código executável autoral sob MIT e conteúdo editorial autoral sob CC BY-NC 4.0, quando o autor detém os direitos necessários. Materiais de terceiros mantêm seus respectivos termos. Os ativos da identidade visual EP estão sujeitos aos [termos da identidade visual](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#brand-identity).

Os arquivos CSV distribuídos da UCI não foram modificados, conforme verificação de 01/12/2026. Sua licença CC BY 4.0 é independente da licença aplicável ao conteúdo autoral do projeto.

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts autorais, código dos notebooks, testes e implementação dos relatórios.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Conteúdo editorial e analítico</strong> | READMEs, explicações, estudos de caso, narrativas dos relatórios e conteúdo visual autoral.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/licenses/cc_by_4_0_data.svg" alt="CC BY 4.0"></a></td>
<td valign="middle"><strong>Dados UCI</strong> | Hadi Fanaee-T (2013), dataset UCI; preservar atribuição e <a href="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset">fonte original</a> ao redistribuir day.csv e hour.csv.</td>
</tr>
<tr>
<td align="center" valign="middle">Termos de terceiros</td>
<td valign="middle"><strong>Conteúdo externo</strong> | Datasets, imagens, marcas e outros recursos; aplicam-se os respectivos termos de uso.</td>
</tr>
</table>

> [!WARNING]
> Dados de terceiros, bibliotecas e componentes do EP Brand mantêm seus respectivos termos de licença. Verifique a procedência, os direitos de redistribuição e os avisos aplicáveis antes de publicar novos projetos ou dados.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="Logo EP" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="E-mail" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
