<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# Análise da Demanda por Bicicletas Compartilhadas

![Python](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/python.svg) ![pandas](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/pandas.svg) ![scikit-learn](https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/badges/technologies/scikit_learn.svg)

*Análise histórica da demanda diária e horária, comportamento dos usuários, validação temporal e insights operacionais interativos.*

</div>

<p align="center">
  <a href="../../README.pt-BR.md#selected-projects">Voltar aos Projetos Selecionados</a> &nbsp;·&nbsp; <a href="../../README.pt-BR.md">Início do Portfólio</a> &nbsp;·&nbsp; <a href="https://eduardojr-pereira.github.io/data-science-portfolio/">Vitrine interativa</a>
</p>

<p align="center">
  <a href="https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html"><strong>▶ Abrir relatório HTML interativo no navegador</strong></a>
</p>

<div align="center">

[Visão Geral](#overview) · [Contexto de Negócio](#business-context) · [Conteúdo](#contents) · [Tecnologias Utilizadas](#technologies) · [Instalação e Configuração](#installation) · [Testes e Validação](#validation)
[Instruções de Uso](#usage) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

## Visão Geral

**Problema de negócio:** Como a demanda por bicicletas varia ao longo do dia, do calendário e entre segmentos de usuários, e como esses padrões podem orientar decisões operacionais? O estudo analisa o Capital Bikeshare (Washington, D.C., 2011–2012) com **731 observações diárias e 17.379 registros horários** provenientes da mesma base UCI.

**Situação no portfólio:** Publicado como Projeto Selecionado no repositório GitHub. O relatório HTML interativo vinculado pertence à versão publicada anterior; a migração canônica local foi implementada e validada em builds e testes de navegador; a publicação coordenada permanece pendente. As bases diária e horária foram conciliadas, e uma versão anterior do notebook de 57 células foi executada sem erros. A reexecução integral após a remoção da dependência legada de geração do relatório ainda precisa ser verificada; a publicação não significa que essa reexecução ocorreu.

**Evidências dos modelos:** O modelo diário Polynomial ridge (degree 2) apresentou R² **-0.257** no teste cronológico, enquanto o modelo horário Random forest obteve R² **0.695**. Os erros RMSE/MAE têm unidades diferentes (aluguéis por dia versus por hora) e não podem ser comparados diretamente.

**Limite do estudo:** Os modelos utilizam informações meteorológicas observadas no mesmo dia ou na mesma hora. Trata-se de **estimação retrospectiva condicional da demanda**, não de previsão operacional validada nem de inferência causal. A reutilização de um período de teste já inspecionado limita as alegações de generalização independente.

**Knowledge Base:** [Machine Learning](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) · [Data Analysis & Visualization](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/02_data_analysis_visualization).


**Responsabilidade — `project.json` `showcase`:** seleciona os três identificadores de gráficos existentes e duas métricas derivadas dos outputs; as legendas e rótulos das métricas pertencem a `translations.json`. **Limites:** sem duplicação de imagens, resultados salvos, conteúdo institucional ou lógica de execução. A variação da média diária normaliza os totais anuais por 365 e 366 dias; a média no pico seleciona `hr=17`, coluna `cnt`, no CSV horário salvo. Sem retreinamento ou regeneração de gráficos. A composição local foi validada; a publicação coordenada permanece pendente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="business-context"></a>

## Contexto de Negócio e Insights Operacionais

| Pergunta de negócio | Evidência e aplicação possível |
|---|---|
| Em qual horário a demanda se concentra? | O maior número médio de aluguéis por hora registrada ocorre entre **17:00 e 18:00**, com média de **461.5** aluguéis nas observações daquele horário. Isso pode orientar hipóteses sobre janelas de redistribuição, exigindo validação por estação. |
| Como a demanda mudou? | A média diária cresceu **64.4%** entre 2011 e 2012. Decisões de capacidade ancoradas só no primeiro ano podem subestimar volumes futuros; a comparação é descritiva, não causal. |
| Os segmentos de usuários se comportam igualmente? | As análises diária e horária distinguem usuários ocasionais e registrados. Os padrões por horário e dia útil ajudam a investigar necessidades associadas a deslocamento e lazer. |
| Os modelos podem ser usados em produção? | **Ainda não.** Diário: RMSE 2,101.4, MAE 1,968.9, R² -0.257. Horário: RMSE 121.8, MAE 84.9, R² 0.695. O clima observado no mesmo período e a reutilização do teste limitam essa aplicação. |

**Limitações para decisões:** A base não identifica estações individuais, rupturas de estoque, custos de redistribuição ou tempos de espera. Recomendações de escala e distribuição são hipóteses, não impactos comprovados. Horas sem registro não foram automaticamente imputadas como demanda zero.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contents"></a>

## Conteúdo

### Arquivos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Notebook único das análises diária e horária |
| [Relatório HTML interativo](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html) | Painel Plotly publicado anteriormente, com gráficos diários e horários e ressalvas |
| [Dados diários](./datasets/day.csv) | Arquivo UCI original (731 dias) |
| [Dados horários](./datasets/hour.csv) | Arquivo UCI original (17.379 registros) |
| [Dependências](./requirements.txt) | Bibliotecas Python utilizadas |
| [Métricas diárias](./outputs/metrics.json) | Resultados e metodologia diária |
| [Métricas horárias](./outputs/hourly/metrics.json) | Resultados e metodologia horária |
| [Comparação horária](./outputs/hourly/tables/hourly_model_comparison.csv) | Validação cruzada cronológica |
| [Comparação diária](./outputs/tables/model_comparison.csv) | Validação cruzada cronológica |

### Estrutura de Diretórios

<details>
<summary><strong>Árvore do repositório</strong></summary>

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
└── translations.json
```

</details>

Os dois arquivos UCI são usados e foram reconciliados. Checkpoints do Jupyter, backups locais e arquivos redundantes não devem ser publicados. O Plotly estava incorporado ao relatório publicado anteriormente; a identidade visual externa pode precisar de conexão.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

## Tecnologias Utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3 | Análise executável |
| pandas / NumPy | Validação dos dados e processamento numérico |
| scikit-learn | Validação temporal, pipelines e regressão |
| Matplotlib | Gráficos PNG reprodutíveis |
| Plotly | Visualizações interativas em HTML no relatório publicado anteriormente |
| JupyterLab | Execução e inspeção do notebook |

O projeto não depende de frameworks de aprendizado de máquina ou painéis externos desnecessários.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

## Instalação e Configuração

Execute os comandos **dentro do diretório do projeto**, utilizando um ambiente Python ativo de sua escolha. O JupyterLab é uma dependência separada para execução do notebook:

```bash
python -m pip install -r requirements.txt
python -m pip install jupyterlab
python -m pip check
jupyter lab
```

Abra `bike_sharing_analysis.ipynb` e utilize **Restart Kernel → Run All Cells** quando uma nova execução for necessária. O notebook também consegue localizar seus arquivos quando executado a partir da raiz do repositório. A análise dispensa internet, embora a instalação das dependências possa exigir conexão.

A execução controlada foi realizada com **Python 3.13.5, pandas 2.2.3, scikit-learn 1.8.0, Matplotlib 3.10.8 e Plotly 6.5.2**. A compatibilidade com seu Python 3.14 local ainda precisa ser confirmada.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

## Testes e Validação

| Verificação | Resultado registrado |
|---|---|
| Integridade dos dados | 731 registros diários + 17.379 horários (2011–2012); sem nulos ou duplicações data/hora; totais conciliados |
| Identidade da variável-alvo | `casual + registered = cnt` em todas as linhas |
| Hash do arquivo original | SHA-256 `a6bcf826782d3c0fbfdcbeead17cd0884185a0dafe8ff10cd48a874ee7ba18be` |
| Divisão treino/teste | 584 dias para desenvolvimento / 147 para teste cronológico |
| Seleção de modelos | `TimeSeriesSplit(n_splits=4)` em cada conjunto de desenvolvimento |
| Validação horária | 13.891 registros de treino; 3.488 de teste cronológico; Random Forest R² 0,695 |
| Pré-processamento | `Pipeline` com `ColumnTransformer` ajustado em cada fold |
| Melhor validação | **Polynomial ridge (degree 2)**, RMSE médio **1,431.31** |
| Teste final | RMSE **2,101.41**, MAE **1,968.90**, R² **-0.257** |
| Execução do notebook | Versão anterior: 57 células, 25 de código sem erros. Nova execução pendente após a remoção da dependência legada de geração do HTML |
| Relatório HTML | Versão publicada anterior gerada a partir dos resultados analíticos; migração canônica local implementada e validada em builds e testes de navegador; publicação coordenada pendente |
| Execução local | Execução histórica concluída em ambiente Python local; versão exata do Python a conferir separadamente |

**Ressalva entre versões:** O mesmo conjunto cronológico de teste já havia sido examinado no piloto v1. Embora a seleção de modelos nesta versão use apenas a validação no desenvolvimento, esse período não constitui mais um teste completamente inédito entre revisões. É necessária validação externa futura.

**Interpretação:** R² negativo no teste indica desempenho inferior à previsão constante igual à média do próprio período de teste. O resultado foi preservado sem ajustes orientados pelo mesmo conjunto de teste. Os números do notebook histórico não são comparáveis, pois o particionamento e o pré-processamento foram alterados.

### Preparação e validação dos gráficos

`prepare_charts.py` lê os datasets diários e horários, previsões exportadas, métricas e tabelas de modelos existentes. Gera 16 especificações JSON para build em `content/charts/` e o dicionário de traduções dos gráficos. A metadata `project.json` (schema v2) declara os gráficos e os recursos autorizados; `translations.json` também contém os textos do relatório. Uma regeneração intencional deve usar um diretório externo novo, comparar as chaves e reconciliar os textos, sem sobrescrever o dicionário atual. Não executa o notebook, não treina modelos, não gera páginas e não publica datasets brutos ou notebooks. A infraestrutura de apresentação pertence ao EP Brand Assets.

<details>
<summary><strong>Definições analíticas e representação cromática</strong></summary>

São preservados os identificadores e definições dos 16 gráficos: seletor de usuários e intervalo de datas, médias mensais/anuais diárias, totais anuais por segmento, médias e contagens por clima/dia da semana, correlações de Pearson, médias e desvios-padrão da validação cruzada, testes cronológicos, resíduos observado menos estimado, 12 importâncias ilustrativas por impureza de Random Forest, perfis horários, médias por dia/hora, perfis por dia útil e MAE horário. Horas ausentes não são imputadas; previsões exportadas não são recalculadas. O modelo diário selecionado é Polynomial ridge, não o Random Forest ilustrativo. O heatmap horário usa código numérico localizado do dia da semana no hover (0=domingo); o contrato não traduz texto bidimensional por célula. Identificadores de variáveis em correlações e importâncias são preservados; rótulos de exibição são localizados.

| Paleta | Aplicações |
|---|---|
| EP Muted Pastel | 7 gráficos categóricos |
| Nuuk | 6 gráficos: clima (códigos 1–4), RMSE de CV diário e horário, importância, heatmap horário e MAE horário |
| Vik | 2 gráficos: correlação e resíduos com limites simétricos centrados em zero |
| VikO | 1 gráfico: dia da semana (0–6, domínio periódico 0–7) |

O texto da validação cruzada permanece no hover, não sobre as barras; o modelo diário selecionado conserva a indicação por padrão. As especificações preservam coordenadas, barras de erro, traduções e outputs originais. Consulte o [Sistema Cromático](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/docs/colormaps.pt-BR.md).

</details>

<details>
<summary><strong>Reproduzir a preparação e a validação</strong></summary>

A partir do diretório do projeto, no ambiente Python existente, utilize um diretório de saída novo:

```bash
python -B prepare_charts.py --output "$HOME/Downloads/bike-charts-candidate"
python -B tests/test_chart_specs.py --project . \
  --prepared "$HOME/Downloads/bike-charts-candidate" \
  --brand /path/to/ep-brand-assets
```

A suíte compara as 16 figuras aos CSVs existentes, verifica as métricas de teste com tolerância de 0,001 (arredondamento das previsões exportadas) e valida as especificações pelo adaptador canônico e pelo schema Plotly Python. Os builds e testes de navegador integrados foram aprovados; não equivalem à reexecução integral do notebook.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage"></a>

## Instruções de Uso

1. Percorra o notebook único: EDA e modelos diários, padrões horários e avaliação independente dos modelos horários.
2. Consulte os CSVs gerados e `outputs/metrics.json` para verificar as métricas.
3. [Abra o relatório HTML interativo publicado](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/index.html) no navegador. Ele pertence à versão publicada anterior; o repositório não inclui um relatório HTML local. O visualizador de código do GitHub não executa o relatório como uma aplicação web.
4. Leia as limitações antes de divulgar métricas no portfólio ou currículo.

### Conclusões Práticas

A demanda média diária cresceu **64.4%** em 2012 e apresenta variação relevante ao longo do dia. Os dados permitem **investigar** janelas de operação, distribuição de oferta e diferenças entre segmentos, mas não medem a qualidade do serviço em cada estação.

O Random Forest horário (Random forest) alcançou R² **0.695** no teste histórico; o modelo diário atingiu **-0.257** e subestimou sistematicamente o final de 2012. Esses resultados não são previsões operacionais. Etapas futuras devem priorizar dados independentes, variáveis disponíveis no momento da previsão e validação prospectiva—sem otimizar repetidamente contra o mesmo teste.


<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

## Referências

| Recurso | Link |
|---|---|
| Dataset original e atribuição | [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset) — Fanaee-T e Gama, DOI: 10.24432/C5W894 |
| Machine Learning | [Knowledge Base — Área 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Data Analysis & Visualization | [Knowledge Base — Área 02](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/02_data_analysis_visualization) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Regressão Linear | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) · [Cheat Sheet](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/cheat_sheets/cheat_sheet_regressao_linear.pdf) |
| Vazamento de dados e pipelines | [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) |
| Validação cronológica | [scikit-learn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) |

### Proveniência das evidências

Os três gráficos de Projetos Selecionados referenciam as especificações originais do relatório. Os 12 SVGs de estudos substituídos não são distribuídos pela implementação atual; a revisão de direitos desses arquivos permanece pendente. Os hashes e a proveniência histórica permanecem no [registro imutável do Git](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). Não há concessão de direitos decorrente dessa referência. Os dados e outputs analíticos originais permanecem preservados.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

## Licença

O **dataset** está atribuído a Fanaee-T e Gama pela UCI e atualmente é apresentado com licença **CC BY 4.0** ([detalhes da licença](https://creativecommons.org/licenses/by/4.0/)). A atribuição e o link de origem devem ser mantidos na redistribuição de `day.csv` e `hour.csv`.

O código autoral está sujeito à [licença MIT](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#mit) e o conteúdo editorial e analítico autoral à [CC BY-NC 4.0](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0), somente quando o autor detém os direitos necessários. Dados, bibliotecas, marcas e demais ativos de terceiros mantêm seus respectivos termos.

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
