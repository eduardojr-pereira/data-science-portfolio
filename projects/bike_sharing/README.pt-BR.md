<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Análise da Demanda por Bicicletas Compartilhadas

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Análise retrospectiva da demanda por bicicletas compartilhadas, do comportamento dos usuários e de modelos de regressão com validação temporal a partir de registros históricos diários e horários do Capital Bikeshare.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/bike_sharing/reports/index.html?lang=pt-BR"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="data-sources"></a>

### Fontes de Dados

O estudo utiliza o [conjunto de dados Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset), compilado por Hadi Fanaee-T (2013) e publicado pelo UCI Machine Learning Repository ([DOI: 10.24432/C5W894](https://doi.org/10.24432/C5W894)). Abrange os aluguéis de bicicletas em Washington, D.C., durante 2011 e 2012, com 3.292.679 aluguéis, 731 observações diárias e 17.379 registros horários.

Os dois arquivos complementares, [`day.csv`](./datasets/day.csv) e [`hour.csv`](./datasets/hour.csv), contêm variáveis de calendário e meteorológicas, incluindo estação do ano, condição de dia útil, temperatura, umidade e velocidade do vento. As contagens distinguem usuários ocasionais e registrados; sua soma corresponde ao total (`cnt`). Os registros horários permitem analisar a demanda intradiária, enquanto os agregados diários permitem comparações entre datas e estações.

Em 1º de dezembro de 2026, verificou-se que ambos os CSVs distribuídos eram idênticos, byte a byte, aos arquivos da UCI. O conjunto de dados é licenciado sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); preserve a atribuição e a fonte original ao redistribuí-lo. Consulte a [licença institucional](../../LICENSE.md#portugues) para informações adicionais.

> [!CAUTION]
> Há 76 dias incompletos e 165 horas sem registro; horas ausentes não são imputadas como demanda zero. Não há registros de disponibilidade por estação, indisponibilidade de bicicletas, custos de redistribuição ou tempos de espera. As aplicações operacionais são, portanto, hipóteses, não impactos medidos.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

A análise concilia as agregações diária e horária da UCI e verifica a integridade dos registros, incluindo a identidade `casual + registered = cnt`. A exploração caracteriza sazonalidade, condições meteorológicas, calendário, perfis horários e diferenças entre usuários ocasionais e registrados.

A modelagem utiliza `Pipeline` e `ColumnTransformer`, ajustados em cada partição de treino, excluindo os componentes da variável-alvo das variáveis explicativas. O desenvolvimento compreende 584 dias e 13.891 registros horários; o conjunto de teste cronológico (holdout), iniciado em 07/08/2012, compreende 147 dias e 3.488 registros horários. A validação cruzada (CV) compara o RMSE médio em `TimeSeriesSplit(n_splits=4, gap=1)` exclusivamente no desenvolvimento. A demonstração separada de GridSearch não avalia os estimadores ajustados no teste. O relatório utiliza resultados salvos, sem recalcular previsões.

<details>
<summary><strong>Protocolo de avaliação temporal</strong></summary>

O protocolo utiliza uma divisão 80/20 por datas únicas e quatro partições temporais expansivas com um dia de intervalo, dispersão amostral do RMSE das partições (`ddof=1`), pré-processamento exclusivamente no treino e referências de média, mediana e médias por grupos de calendário (dia da semana no diário; hora e tipo de dia útil no horário; grupos ausentes usam a média do treino). As referências são reportadas separadamente dos candidatos predefinidos (preservado o candidato mediana diário). A seleção nunca utiliza o conjunto de teste. A avaliação registra RMSE, MAE, R² e viés com sinal. Os detalhes da CV horária seguem o contrato JSON diário `candidate_cv` / `fold_rmse`; o CSV é um resumo.

</details>

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para orientações sobre o ambiente.

---

<a id="results"></a>

<a id="business-context"></a>

### Resultados e Interpretação

#### Demanda e decisões operacionais

| Evidência | Aplicação potencial |
|---|---|
| Crescimento de **64,4%** na média diária de 2011 para 2012 | Investigar capacidade em períodos de maior demanda. |
| Pico médio de **461,5** aluguéis entre 17h e 18h, nas horas registradas | Investigar janelas de redistribuição, sujeitas à validação por estação. |
| Perfis distintos de usuários ocasionais e registrados | Avaliar necessidades por horário e dia útil, relacionadas a lazer e deslocamento. |

#### Avaliação dos modelos

**Modelo selecionado** — diário: Regressão ridge polinomial (grau 2). Horário: Floresta aleatória.

A referência foi a melhor entre as avaliadas apenas no treino.

DP = desvio-padrão.

| Indicador | Diário | Horário |
| --- | ---: | ---: |
| RMSE médio — CV | 1.427,13 | 102,65 |
| RMSE — teste | 2.101,41 | 121,83 |
| MAE — teste | 1.968,90 | 84,95 |
| R² — teste | −0,257 | 0,695 |
| DP amostral — RMSE da CV | 563,99 | 18,11 |
| Erro médio com sinal — teste | -1.826,16 | -74,73 |
| RMSE da referência — teste | 2.529,18 | 144,89 |
| Redução relativa do RMSE frente à referência | 16,91% | 15,92% |

As melhores referências avaliadas exclusivamente no treino são a mediana diária e a média horária agrupada por hora e tipo de dia útil. As reduções de RMSE no teste são retrospectivas, não nova validação independente. O erro com sinal é estimado menos observado; ambos os modelos subestimam em média. A dispersão amostral das partições é descritiva, não intervalo de confiança.

Os erros absolutos têm unidades distintas (aluguéis por dia e por hora). O R² diário negativo indica desempenho inferior à constante igual à média do período de teste; houve subestimação sistemática no final de 2012. O Random Forest diário apresentado nas importâncias é ilustrativo, não o modelo selecionado. Consulte as [métricas diárias](./outputs/metrics.json) e [horárias](./outputs/hourly/metrics.json).

---

<a id="resources"></a>

<a id="contents"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./bike_sharing_analysis.ipynb) | Análises diária e horária |
| [Resultados exportados](./outputs/) | Figuras, métricas e tabelas exportadas; comparações [diária](./outputs/tables/model_comparison.csv) e [horária](./outputs/hourly/tables/hourly_model_comparison.csv) |
| [Especificações dos gráficos](./outputs/figures/) | 16 figuras JSON nativas em inglês e traduções em português |
| [Testes](./tests/) | Validação das especificações |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
bike_sharing/
├── bike_sharing_analysis.ipynb
├── content/
├── datasets/
├── outputs/
│   ├── figures/
│   ├── hourly/
│   ├── metrics.json
│   └── tables/
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Especificações de visualização e integração</strong></summary>

São preservados os identificadores e definições dos 16 gráficos: seletor de usuários e intervalo de datas, médias mensais/anuais diárias, totais anuais por segmento, médias e contagens por clima/dia da semana, correlações de Pearson, médias e desvios-padrão da validação cruzada, testes cronológicos, resíduos observado menos estimado, 12 importâncias ilustrativas por impureza de Random Forest, perfis horários, médias por dia/hora, perfis por dia útil e MAE horário. O mapa de calor horário usa código numérico localizado do dia da semana na informação exibida ao passar o cursor (0=domingo); o contrato não traduz texto bidimensional por célula. Identificadores técnicos das variáveis em correlações e importâncias são preservados.

O relatório consome diretamente 15 das 16 figuras nativas do notebook; a matriz de correlação permanece nas evidências científicas e não é montada no website.

| Paleta | Aplicações |
|---|---|
| EP Muted Pastel | 7 gráficos categóricos |
| Nuuk | 6 gráficos: clima (códigos 1–4), RMSE de CV diário e horário, importância, mapa de calor horário e MAE horário |
| Vik | 2 gráficos: correlação e resíduos com limites simétricos centrados em zero |
| VikO | 1 gráfico: dia da semana (0–6, domínio periódico 0–7) |

O texto da validação cruzada permanece na informação exibida ao passar o cursor, não sobre as barras; o modelo diário selecionado conserva a indicação por textura. As especificações preservam coordenadas, barras de erro, traduções e resultados exportados originais.

**Integração com a vitrine**

`project.json` seleciona três gráficos originais e duas métricas derivadas; `translations.json` possui rótulos e legendas. A variação diária normaliza totais anuais por 365 e 366 dias; a média no pico usa `hr=17`, coluna `cnt`, no CSV horário. Não duplica resultados, imagens ou conteúdo institucional. A infraestrutura de apresentação pertence ao Design System.

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Fanaee-T, H.; Gama, J. (2014). *Event labeling combining ensemble detectors and background knowledge*. Progress in Artificial Intelligence, 2, 113–127. | [DOI: 10.1007/s13748-013-0040-3](https://doi.org/10.1007/s13748-013-0040-3). |
| Machine Learning | [Knowledge Base — Área 05](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Data Analysis & Visualization | [Knowledge Base — Área 02](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/02_data_analysis_visualization) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Regressão Linear | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) |
| Vazamento de dados e pipelines | [scikit-learn common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) |
| Validação cronológica | [scikit-learn TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) |

<details>
<summary><strong>Proveniência das evidências</strong></summary>

As três referências de gráficos da vitrine apontam para as especificações do relatório. Os 12 SVGs de estudos com direitos de redistribuição pendentes não são distribuídos. Seus hashes e sua proveniência estão documentados no [registro imutável do Git](https://github.com/eduardojr-pereira/data-science-portfolio/blob/57860c8260603b1fa9207e16c6facb2d7cd67e86/selected_projects/bike_sharing/docs/selected-evidence-provenance.md). Não há concessão de direitos decorrente dessa referência. Os dados e resultados analíticos originais permanecem preservados.

</details>

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando a pasta deste projeto. Na raiz de uma cópia que contém o projeto:

```bash
cd projects/bike_sharing
```

#### 1. Instale as dependências e verifique o ambiente

Utilize um ambiente isolado fora do repositório. O conjunto consolidado de dependências tem como referência CPython 3.14.4 e pip 26.2.

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab bike_sharing_analysis.ipynb
```

Selecione o kernel do ambiente ativo e confira `sys.executable`. Inspecione os resultados armazenados sem executar células no repositório. Para reprodução analítica, copie o projeto para fora de repositórios Git; a inicialização do notebook protege os resultados versionados. Após instalar as dependências, a análise não exige internet nem checkout do Design System.

Para gerar o site completo, utilize um checkout integral e siga o [contrato de construção do site](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.pt-BR.md).

---

<a id="validation"></a>

### Testes e Validação

Consulte os [resultados, ambientes registrados e limites da validação](../../VALIDATION.md#bike-sharing-pt-br) deste projeto. Os detalhes técnicos e os procedimentos de reprodução permanecem abaixo.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Python 3.14.4 · NumPy 2.5.4 · pandas 3.1.1 · scikit-learn 1.9.1 · Matplotlib 3.11.2 · cycler 0.12.1 · nbformat 5.11.1 · nbclient 0.11.0 · jupyter-client 8.10.0 · ipykernel 7.4.0 · joblib 1.6.0.

Essas versões documentam o ambiente registrado; não constituem requisitos exatos de instalação nem uma lista completa de dependências.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A execução analítica isolada registrada executou 25 células de código e verificou 22 arquivos exportados. Os 23 testes de evidências salvas abrangem as 16 figuras nativas nos dois idiomas, divisões cronológicas, referências exclusivas do treino e métricas. Em 23/12/2026, as 99 dependências com versões fixadas passaram pela instalação limpa e pelo `pip check` em Linux (CPython 3.14.4, pip 26.2), e os 23 testes de evidências armazenadas foram aprovados. O notebook distribuído preserva metadados de execução anteriores; não constitui uma transcrição integral da regeneração posterior das figuras.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Após instalar as dependências conforme a seção anterior, na pasta do projeto:

```bash
python -m pip check
python -B tests/test_chart_specs.py --project .
```

Essas verificações leem evidências salvas sem ajustar modelos. Para reproduzir o notebook, utilize uma cópia isolada e o kernel apropriado, depois selecione **Restart Kernel → Run All Cells**. Inspecione as asserções, figuras e arquivos exportados. O Matplotlib estava presente no ambiente histórico, mas não é importado diretamente pelo notebook atual. A reprodução integral do notebook no ambiente consolidado ainda não foi verificada.

</details>

> [!CAUTION]
> O conjunto de teste cronológico já foi consultado repetidamente. As estimativas utilizam clima observado no mesmo período e não comprovam previsão prospectiva independente nem efeitos causais. Priorize dados independentes, variáveis disponíveis no momento da previsão e validação prospectiva. A validação das dependências não comprova compatibilidade multiplataforma nem ausência de vulnerabilidades.

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
