<div align="center">

# Análise da Demanda por Bicicletas Compartilhadas

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Análise histórica da demanda diária e horária, comportamento dos usuários, validação temporal e insights operacionais interativos.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="overview"></a>

### Visão Geral

Este estudo analisa o sistema Capital Bikeshare (Washington, D.C., 2011–2012) para entender como a demanda varia ao longo do dia, do calendário e entre usuários ocasionais e registrados, e como esses padrões podem orientar hipóteses de planejamento operacional. A análise combina exploração de dados e estimação retrospectiva da demanda com validação cronológica.

| Indicador | Valor |
|---|---:|
| Total de aluguéis | 3.292.679 |
| Observações diárias | 731 |
| Registros horários | 17.379 |
| Período | 2011–2012 |
| Gráficos interativos | 16 |

---

<a id="methodology"></a>

<a id="technologies"></a>


### Metodologia

1. **Preparação dos dados:** conciliação das agregações diária e horária da UCI; verificação de integridade e da identidade `casual + registered = cnt`.
2. **Análise exploratória:** sazonalidade, clima, calendário, perfis horários e segmentos de usuários.
3. **Pré-processamento:** `Pipeline` e `ColumnTransformer` ajustados dentro de cada fold; componentes da variável-alvo excluídos das features.
4. **Validação cronológica:** 584 dias de desenvolvimento e 147 de teste; 13.891 registros horários de desenvolvimento e 3.488 de teste. Teste a partir de 07/08/2012; `TimeSeriesSplit(n_splits=4, gap=1)` apenas no desenvolvimento.
5. **Seleção de modelos:** comparação por RMSE médio de validação cruzada; avaliação do modelo selecionado no teste cronológico. A demonstração de ajuste por GridSearch é separada e não avalia estimadores ajustados no teste.
6. **Visualização:** resultados salvos e especificações de gráficos interativos, sem recalcular previsões para o relatório.

#### Tecnologias utilizadas

`Python`

> Análise e scripts

`pandas` `NumPy`

> Validação e processamento numérico

`scikit-learn`

> Pipelines, regressão e validação temporal

`Plotly`

> Visualizações interativas

`JupyterLab`

> Execução e inspeção do notebook

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Insights Operacionais

#### Demanda e decisões operacionais

| Evidência | Aplicação potencial |
|---|---|
| Crescimento de **64,4%** na média diária de 2011 para 2012 | Investigar capacidade em períodos de maior demanda. |
| Pico médio de **461,5** aluguéis entre 17h e 18h, nas horas registradas | Investigar janelas de redistribuição, sujeitas à validação por estação. |
| Perfis distintos de usuários ocasionais e registrados | Avaliar necessidades por horário e dia útil, relacionadas a lazer e deslocamento. |

#### Avaliação dos modelos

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
- O teste cronológico já foi consultado repetidamente; é retrospectivo, não uma avaliação independente.
- Há 76 dias incompletos e 165 horas sem registro; não foram imputadas como demanda zero.
- Não há dados de estação, rupturas de estoque, custos de redistribuição ou espera; decisões de operação são hipóteses, não impactos medidos.
- Priorizar dados independentes, variáveis disponíveis no momento da previsão e validação prospectiva, sem otimizar repetidamente no mesmo teste.

</details>


#### Definições analíticas e representação cromática

São preservados os identificadores e definições dos 16 gráficos: seletor de usuários e intervalo de datas, médias mensais/anuais diárias, totais anuais por segmento, médias e contagens por clima/dia da semana, correlações de Pearson, médias e desvios-padrão da validação cruzada, testes cronológicos, resíduos observado menos estimado, 12 importâncias ilustrativas por impureza de Random Forest, perfis horários, médias por dia/hora, perfis por dia útil e MAE horário. Horas ausentes não são imputadas; previsões exportadas não são recalculadas. O modelo diário selecionado é Polynomial ridge, não o Random Forest ilustrativo. O heatmap horário usa código numérico localizado do dia da semana no hover (0=domingo); o contrato não traduz texto bidimensional por célula. Identificadores técnicos das variáveis em correlações e importâncias são preservados.

O relatório consome diretamente 15 das 16 figuras nativas do notebook; a matriz de correlação permanece nas evidências científicas e não é montada no website. Identificadores técnicos de variáveis permanecem inalterados.

| Paleta | Aplicações |
|---|---|
| EP Muted Pastel | 7 gráficos categóricos |
| Nuuk | 6 gráficos: clima (códigos 1–4), RMSE de CV diário e horário, importância, heatmap horário e MAE horário |
| Vik | 2 gráficos: correlação e resíduos com limites simétricos centrados em zero |
| VikO | 1 gráfico: dia da semana (0–6, domínio periódico 0–7) |

O texto da validação cruzada permanece no hover, não sobre as barras; o modelo diário selecionado conserva a indicação por padrão. As especificações preservam coordenadas, barras de erro, traduções e outputs originais.

#### Integração com a vitrine

`project.json` seleciona três gráficos originais e duas métricas derivadas; `translations.json` possui rótulos e legendas. A variação diária normaliza totais anuais por 365 e 366 dias; a média no pico usa `hr=17`, coluna `cnt`, no CSV horário. Não duplica resultados, imagens ou conteúdo institucional. A infraestrutura de apresentação pertence ao Design System.

---

<a id="resources"></a>

<a id="contents"></a>

### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Análises diária e horária |
| [Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html) | Exploração das evidências e resultados |
| [Datasets](./datasets/) | [Dados diários](./datasets/day.csv) e [horários](./datasets/hour.csv) da UCI |
| [Outputs](./outputs/) | Figuras, métricas e tabelas exportadas; comparações [diária](./outputs/tables/model_comparison.csv) e [horária](./outputs/hourly/tables/hourly_model_comparison.csv) |
| [Especificações dos gráficos](./outputs/figures/) | 16 figuras JSON nativas em inglês e traduções em português |
| [Testes](./tests/) | Validação das especificações |
| [Análise](./requirements.txt) · [Validação](./requirements_validation.txt) · [Interativo](./requirements_interactive.txt) | Perfis de dependências Python |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
bike_sharing/
├── bike_sharing_analysis.ipynb
├── content/
│   └── project_content.html
├── datasets/
│   ├── day.csv
│   └── hour.csv
├── outputs/
│   ├── figures/
│   │   ├── plot_composition.json
│   │   ├── plot_corr.json
│   │   ├── plot_cv.json
│   │   ├── plot_demand.json
│   │   ├── plot_holdout.json
│   │   ├── plot_hourly_cv.json
│   │   ├── plot_hourly_errors.json
│   │   ├── plot_hourly_heatmap.json
│   │   ├── plot_hourly_holdout.json
│   │   ├── plot_hourly_profile.json
│   │   ├── plot_hourly_workday.json
│   │   ├── plot_importance.json
│   │   ├── plot_residuals.json
│   │   ├── plot_seasonality.json
│   │   ├── plot_weather.json
│   │   ├── plot_weekday.json
│   │   └── pt-BR/
│   │       ├── plot_composition.json
│   │       ├── plot_corr.json
│   │       ├── plot_cv.json
│   │       ├── plot_demand.json
│   │       ├── plot_holdout.json
│   │       ├── plot_hourly_cv.json
│   │       ├── plot_hourly_errors.json
│   │       ├── plot_hourly_heatmap.json
│   │       ├── plot_hourly_holdout.json
│   │       ├── plot_hourly_profile.json
│   │       ├── plot_hourly_workday.json
│   │       ├── plot_importance.json
│   │       ├── plot_residuals.json
│   │       ├── plot_seasonality.json
│   │       ├── plot_weather.json
│   │       └── plot_weekday.json
│   ├── hourly/
│   │   ├── figures/
│   │   ├── metrics.json
│   │   └── tables/
│   │       ├── hourly_holdout_predictions.csv
│   │       ├── hourly_model_comparison.csv
│   │       └── mean_rentals_by_hour.csv
│   ├── metrics.json
│   └── tables/
│       ├── holdout_predictions.csv
│       ├── model_comparison.csv
│       └── random_forest_feature_importance.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── requirements_interactive.txt
├── requirements_validation.txt
├── tests/
│   └── test_chart_specs.py
└── translations.json
```

</details>

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

**Visualização científica.** O notebook produz autonomamente figuras Plotly nativas em inglês a partir dos seus insumos analíticos, em um diretório isolado. O relatório consome essas figuras e as traduções correspondentes em português brasileiro. Os PNGs históricos são preservados no arquivo de evidências original, não utilizados como insumos. O notebook não exige checkout do Design System.

Execute os passos em ordem. Se já possui o repositório completo, acesse o diretório do projeto; se usa Sparse Checkout, adicione `projects/bike_sharing` a partir da raiz com `git sparse-checkout add projects/bike_sharing`.

**1. Clonar apenas o projeto**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set projects/bike_sharing
cd projects/bike_sharing
```

**2. Preparar um ambiente de referência isolado**

O interpretador de referência é o CPython 3.14.4. Os três arquivos de requisitos fixam as dependências diretas e transitivas de seus respectivos perfis. Instale o pip de referência separadamente, antes das dependências do projeto.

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

O notebook também produz uma ilustração da árvore do estimador ajustado para uso interno; 15 das 16 figuras nativas alimentam o relatório; a matriz de correlação permanece como evidência do notebook.

**Protocolo temporal comum.** O protocolo utiliza uma divisão 80/20 por datas únicas e quatro folds expansivos com um dia de intervalo, dispersão amostral do RMSE dos folds (`ddof=1`), pré-processamento exclusivamente no treino e referências de média, mediana e médias por grupos de calendário (dia da semana no diário; hora e tipo de dia útil no horário; grupos ausentes usam a média do treino). As referências são reportadas separadamente dos candidatos predefinidos (preservado o candidato mediana diário). A seleção nunca utiliza o holdout; registrar RMSE, MAE, R² e viés com sinal. Combinações data-hora ausentes permanecem ausentes. Os detalhes da CV horária seguem o contrato JSON diário `candidate_cv` / `fold_rmse`; o CSV é um resumo. O holdout já consultado é retrospectivo, não validação independente nem evidência de previsão operacional.

Para gerar o site completo, siga o [contrato do builder](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.pt-BR.md) com o checkout integral do Portfolio.

---

<a id="validation"></a>

[Registros de validação](../../VALIDATION.md#bike-sharing-pt-br).

---

<a id="references"></a>

### Referências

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

As três referências de gráficos da vitrine apontam para as especificações do relatório. Os 12 SVGs de estudos com direitos de redistribuição pendentes não são distribuídos. Seus hashes e sua proveniência estão documentados no [registro imutável do Git](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). Não há concessão de direitos decorrente dessa referência. Os dados e outputs analíticos originais permanecem preservados.

</details>

---

<a id="license"></a>

### Licença

Estas licenças se aplicam somente aos materiais sobre os quais o autor detém os direitos necessários; código e conteúdo editorial podem estar sujeitos a licenças distintas.

Arquivos de conteúdo misto seguem a licença aplicável a cada parte: código executável autoral sob MIT e conteúdo editorial autoral sob CC BY-NC 4.0, quando o autor detém os direitos necessários. Materiais de terceiros mantêm seus respectivos termos. Os ativos da identidade visual EP estão sujeitos aos [termos da identidade visual](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#brand-identity).

Os arquivos CSV distribuídos da UCI não foram modificados, conforme verificação de 01/12/2026. Sua licença CC BY 4.0 é independente da licença aplicável ao conteúdo autoral do projeto.

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts autorais, código dos notebooks, testes e implementação dos relatórios.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Conteúdo editorial e analítico</strong> | READMEs, explicações, estudos de caso, narrativas dos relatórios e conteúdo visual autoral.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://creativecommons.org/licenses/by/4.0/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_4_0_data.svg" alt="CC BY 4.0"></a></td>
<td valign="middle"><strong>Dados UCI</strong> | Hadi Fanaee-T (2013), dataset UCI; preservar atribuição e <a href="https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset">fonte original</a> ao redistribuir day.csv e hour.csv.</td>
</tr>
<tr>
<td align="center" valign="middle">Termos de terceiros</td>
<td valign="middle"><strong>Conteúdo externo</strong> | Datasets, imagens, marcas e outros recursos; aplicam-se os respectivos termos de uso.</td>
</tr>
</table>

> [!WARNING]
> Dados de terceiros, bibliotecas e componentes do EP Brand mantêm seus respectivos termos de licença. Verifique a procedência, os direitos de redistribuição e os avisos aplicáveis antes de publicar novos projetos ou dados.
