<a id="readme-top"></a>

<div align="center">

# Mercado de Trabalho e Modelagem de Rendimentos

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Econometria de amostras complexas e predição de rendimentos por grupos*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/labor_market_and_wage_modeling/reports/index.html?lang=pt-BR"><strong>Explore o projeto interativo</strong></a></p>

---

<a id="overview"></a>

<a id="data-sources"></a>

### Fontes de Dados

PNAD Contínua 2026T3: estimativas ponderadas, modelos de Mincer, decomposição por sexo e avaliação fixa por UPA. Estudo exploratório, não destinado à definição de salários.

Fonte: [IBGE — PNAD Contínua](https://www.ibge.gov.br/estatisticas/sociais/trabalho/9173-pesquisa-nacional-por-amostra-de-domicilios-continua-trimestral.html). A referência oficial do trimestre é [IBGE 2026T3](https://ftp.ibge.gov.br/Trabalho_e_Rendimento/Pesquisa_Nacional_por_Amostra_de_Domicilios_continua/Trimestral/Comentarios_Sinteticos/2026_3_trimestre/pnadc_202603_trimestre_comentarios_sinteticos_Brasil.pdf). O adaptador fixa seis recursos por SHA-256: microdados, layout SAS, dicionário, deflatores, guia de deflatores e chaves. Os 27 fatores habituais são 1,0 neste trimestre, sem extrapolação histórica. Registros brutos e documentação de origem não são redistribuídos.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

533.366 registros únicos; 238.460 pessoas ocupadas com 14 anos ou mais, renda habitual positiva, 1–120 horas semanais e covariáveis completas. Renda de todos os trabalhos, 52/12 semanas por mês e 27 deflatores Habitual verificados. 200 pesos replicados calibrados; covariância centrada na estimativa completa, escala 1/199. Oito indicadores oficiais coincidem no arredondamento publicado.

Modelos ponderados de Mincer e sua versão ampliada para o logaritmo da renda. Escolaridade limitada a 16+; experiência potencial = max(idade − escolaridade − 6, 0). Controles ampliados: sexo, residência urbana, região e posição na ocupação (VD4009). Associações estimadas, não retornos causais. Excluir os 21 trabalhadores familiares auxiliares altera coeficientes comuns em no máximo 0,00005223 unidades logarítmicas; seu coeficiente não é destacado.

UPA: unidade primária de amostragem. A experiência entra no modelo em décadas e seu quadrado.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

Python é utilizado para execução, JupyterLab para inspeção do notebook, NumPy para mínimos quadrados ponderados e inferência numérica, pandas para tabelas e Plotly para figuras científicas.

---

<a id="results"></a>

### Resultados e Interpretação

Média ponderada de R$22,60/hora e mediana de R$13,85/hora. Percentis descritivos: sete erros-padrão replicados são zero na distribuição discreta, não evidência de certeza. Comparações de empregados são proxies de carteira/vínculo estatutário, não taxa oficial de informalidade de todos os ocupados.

Oaxaca–Blinder em dois componentes sobre a média ponderada do log da renda, com referências masculina e feminina e covariáveis centrais. Diferença entre médias ponderadas do log do rendimento de 0,07038; composição negativa e estrutura positiva. A parcela não explicada não mede diretamente discriminação.

Partição fixa por UPA: 190.298 observações para desenvolvimento e 48.162 para teste reservado (holdout), sem sobreposição de domicílios. RMSE ponderado do logaritmo da renda: 0,7981 constante, 0,6912 Mincer, 0,6447 ampliado. Holdout previamente consultado; sem novo teste intocado, ajuste de hiperparâmetros ou validação preditiva temporal/externa.

Oito indicadores oficiais coincidem no arredondamento, três covariâncias do piloto foram reproduzidas independentemente e a sensibilidade da categoria rara é mínima nos coeficientes comuns.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./labor_market_and_wage_modeling.ipynb) | Análise agregada preservada |
| [Tabelas](./outputs/tables/) | 14 tabelas analíticas |
| [Gráficos](./outputs/figures/) | 7 figuras nativas e traduções em português |
| [Preparo](./prepare_data.py) | Reconstrução privada |
| [Salários](./wage_analysis.py) | Econometria ponderada |
| [Testes](./tests/) | Evidências salvas e testes sintéticos |
| [Metadados](./project.json) · [Traduções](./translations.json) · [content](./content/project_content.html) | Contratos e conteúdo bilíngue |

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
labor_market_and_wage_modeling/
├── content/
├── outputs/
│   ├── figures/
│   │   └── pt-BR/
│   └── tables/
├── tests/
├── labor_market_and_wage_modeling.ipynb
├── prepare_data.py
├── wage_analysis.py
├── project.json
├── translations.json
├── requirements.txt
├── README.md
└── README.pt-BR.md
```

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| PNADcIBGE | [Código R](https://rdrr.io/cran/PNADcIBGE/src/R/pnadc_design.R) |
| survey | [survey](https://rdrr.io/cran/survey/src/R/surveyrep.R) |
| Estatística | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia de Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| Regressão Linear | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/12_regressao_linear.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/labor_market_and_wage_modeling
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab labor_market_and_wage_modeling.ipynb
```

Selecione o kernel correspondente ao ambiente isolado e verifique `sys.executable`.

#### 3. Reprodução isolada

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

Execute o notebook em uma cópia isolada fora do Git. A regeneração de figuras não reajusta os modelos. Os pacotes R citados são referências metodológicas, não dependências de execução.

---

<a id="validation"></a>

### Testes e Validação

[Registros de validação](../../VALIDATION.md#labor-market-and-wage-modeling-pt-br).

> [!CAUTION]
> Transversal, condicionado à ocupação e à renda válida; sem identificação causal, equivalência externa em R, regressão quantílica ou validação temporal. Intervalos normais exploratórios e sem ajuste por comparações múltiplas; quantis sem intervalos inferenciais.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Cinco versões originais preservadas; JupyterLab 4.6.6 acrescentado. A instalação limpa em Linux com Python 3.14.4 e pip 26.2 foi homologada: seis dependências declaradas e `pip check` sem conflitos.

</details>

<details>
<summary><strong>Detalhes da validação técnica</strong></summary>

Regeneração histórica: 22 células; sete figuras preservadas, seis montadas no relatório. Os nove testes de evidências salvas e casos sintéticos passaram no ambiente limpo. Isso não equivale à reprodução dos modelos.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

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
