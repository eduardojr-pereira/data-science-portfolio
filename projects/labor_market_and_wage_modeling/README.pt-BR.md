<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Mercado de Trabalho e Modelagem de Rendimentos

*Econometria de Amostras Complexas e Predição de Rendimentos por Grupos*

</div>

<div align="center">

[Visão geral](#overview) · [Metodologia](#methodology) · [Resultados e interpretação](#results) · [Recursos do projeto](#resources) · [Configuração e instalação](#installation) · [Testes e validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão geral

PNAD Contínua 2026T3: estimativas ponderadas, modelos de Mincer, decomposição por sexo e avaliação fixa por UPA. Estudo exploratório, não destinado à definição de salários.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

533.366 registros únicos; 238.460 ocupados com 14+ anos, renda habitual positiva, 1–120 horas semanais e covariáveis completas. Renda de todos os trabalhos, 52/12 semanas por mês e 27 deflatores Habitual verificados. 200 pesos replicados calibrados; covariância centrada na estimativa completa, escala 1/199. Oito indicadores oficiais coincidem no arredondamento publicado.

Modelos ponderados de Mincer e ampliado para log da renda. Escolaridade limitada a 16+; experiência potencial = max(idade − escolaridade − 6, 0). Controles ampliados: sexo, residência urbana, região e posição na ocupação (VD4009). Associações estimadas, não retornos causais. Excluir os 21 trabalhadores familiares auxiliares altera coeficientes comuns em no máximo 0,00005223 unidade log; seu coeficiente não é destacado.


<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução

`pandas`

> Tabelas

`NumPy`

> Econometria numérica

`Plotly`

> Visualização compartilhada

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

### Resultados e interpretação

Média ponderada de R$22,60/hora e mediana de R$13,85/hora. Percentis descritivos: sete erros-padrão replicados são zero na distribuição discreta, não evidência de certeza. Comparações de empregados são proxies de carteira/vínculo estatutário, não taxa oficial de informalidade de todos os ocupados.

Oaxaca–Blinder em dois componentes sobre a média ponderada do log da renda, com referências masculina e feminina e covariáveis centrais. Diferença log de 0,07038; composição negativa e estrutura positiva. A parcela não explicada não mede diretamente discriminação.

Partição fixa por UPA: 190.298 desenvolvimento e 48.162 holdout, sem sobreposição de domicílios. RMSE ponderado log: 0,7981 constante, 0,6912 Mincer, 0,6447 ampliado. Holdout previamente consultado; sem novo teste intocado, ajuste de hiperparâmetros ou validação preditiva temporal/externa.

Oito indicadores oficiais coincidem no arredondamento, três covariâncias do piloto foram reproduzidas independentemente e a sensibilidade da categoria rara é mínima nos coeficientes comuns.

Transversal, condicionado à ocupação e à renda válida; sem identificação causal, equivalência externa em R, regressão quantílica ou validação temporal. Intervalos normais exploratórios e sem ajuste por comparações múltiplas; quantis sem intervalos inferenciais.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do projeto

[Notebook](./labor_market_and_wage_modeling.ipynb) · [CSV](./outputs/tables/) · [Plotly](./outputs/figures/)

O notebook produz figuras Plotly nativas em inglês a partir das evidências agregadas, sem treinar novamente; o relatório consome esses outputs.

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
labor_market_and_wage_modeling/
├── content/
│   ├── charts/
│   └── project_content.html
├── labor_market_and_wage_modeling.ipynb
├── outputs/
│   ├── figures/
│   │   ├── decomposition.json
│   │   ├── employee_proxy.json
│   │   ├── hourly_means.json
│   │   ├── model_rmse.json
│   │   ├── pt-BR/
│   │   │   ├── decomposition.json
│   │   │   ├── employee_proxy.json
│   │   │   ├── hourly_means.json
│   │   │   ├── model_rmse.json
│   │   │   ├── quantiles.json
│   │   │   ├── sample_flow.json
│   │   │   └── schooling.json
│   │   ├── quantiles.json
│   │   ├── sample_flow.json
│   │   └── schooling.json
│   └── tables/
│       ├── coefficients.csv
│       ├── contrasts.csv
│       ├── covariance_reproduction.csv
│       ├── domain_diagnostics.csv
│       ├── hourly_means.csv
│       ├── model_metrics.csv
│       ├── oaxaca_blinder.csv
│       ├── official_benchmark.csv
│       ├── partitions.csv
│       ├── position_support.csv
│       ├── quantiles.csv
│       ├── rare_position_sensitivity.csv
│       ├── sample_flow.csv
│       └── schooling_heterogeneity.csv
├── prepare_data.py
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
├── translations.json
└── wage_analysis.py
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Configuração e instalação

Use um ambiente compatível com [requirements.txt](./requirements.txt). O notebook lê evidências agregadas sem ajuste de modelos. A reprodução científica privada é deliberada, exige seis snapshots fixados e usa a fundação compartilhada. O adaptador portátil ainda não foi executado integralmente.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export PYTHONPATH="$PORTFOLIO_ROOT${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1
```

```python
from prepare_data import reconstruct
from wage_analysis import analyze
a, weights, factors = reconstruct("/path/to/private/snapshots", "/path/to/new/private/stage")
results = analyze(a, weights, factors)
```

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e validação

**Proveniência da execução.** A regeneração Plotly registrada executou 22 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

Oito indicadores oficiais coincidem no arredondamento, três covariâncias do piloto foram reproduzidas independentemente e a sensibilidade da categoria rara é mínima nos coeficientes comuns.

```bash
python -B tests/test_saved_evidence.py
```

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- [IBGE — PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/9173-pesquisa-nacional-por-amostra-de-domicilios-continua-trimestral.html)
- [IBGE 2026T3](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Comentarios_Sinteticos/2026_3_trimestre/pnadc_202603_trimestre_comentarios_sinteticos_Brasil.pdf)
- [PNADcIBGE](https://rdrr.io/cran/PNADcIBGE/src/R/pnadc_design.R)
- [survey](https://rdrr.io/cran/survey/src/R/surveyrep.R)
- [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base)

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

[Licenças do portfólio](../../README.pt-BR.md#license). Atribuição: IBGE. Sem redistribuição de registros brutos ou documentação de origem; consultar licenças do portfólio.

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
