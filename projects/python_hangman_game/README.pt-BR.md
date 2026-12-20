<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Jogo da Forca

*Processamento de Linguagem Natural e Probabilidade*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/index.html"><strong>Explorar o projeto interativo</strong></a></p>



<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Implicações Linguísticas](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation)<br>
[Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Um jogo de palavras bilíngue e uma comparação controlada de quatro estratégias probabilísticas de adivinhação.

Um jogo com limite de seis erros oferece um ambiente controlado para exploração lexical, probabilidade condicional e teoria da informação.

| Indicador | Valor |
|---|---:|
| Entradas lexicais | 211.868 |
| Entradas elegíveis | 211.456 |
| Partidas experimentais | 24.000 |
| Algoritmos | 4 |
| Estratos experimentais | 48 |
| Gráficos interativos | 7 |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

1. As listas de frequência do wordfreq 3.1.1 foram normalizadas e verificadas com dicionários ortográficos locais. O léxico retido tem 211.868 entradas; 211.456 são elegíveis para sorteio. A elegibilidade não garante adequação editorial. Inglês: 80.056 elegíveis (99,65%), 280 não elegíveis (0,35%). Português brasileiro: 131.400 elegíveis (99,90%), 132 não elegíveis (0,10%). A escala logarítmica torna ambos os grupos visíveis.
2. As contagens descrevem as entradas lexicais retidas, não a frequência de tokens em textos corridos. A presença conta cada letra uma vez por entrada; diacríticos são normalizados para comparação. As faixas Zipf descrevem frequência estimada no corpus.
3. Random sorteia letras não tentadas; Frequency ordena a presença global; Adaptive filtra por comprimento, posições reveladas e erros; Entropy maximiza informação esperada sobre padrões de revelação. Familiaridade lexical e dificuldade computacional são proxies distintos.
4. O experimento balanceado contém 24.000 partidas: 500 palavras por idioma e dificuldade, quatro estratégias e dois cenários. Closed inclui a resposta no vocabulário de referência; Unseen exclui todos os grupos normalizados selecionados. O tempo de decisão exclui inicialização, observação e E/S.
5. Utilizar comparações pareadas contra Random, intervalos de Wilson por estrato e evidências agregadas preservadas.

#### Tecnologias

`Python`

> Motor, processamento lexical e experimentos

`JavaScript`

> Jogo e estratégias no navegador

`HTML5`

> Composição do relatório

`CSS`

> Estilos responsivos do componente

`Plotly`

> Gráficos interativos do relatório

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências do notebook e instruções.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

### Resultados e Implicações Linguísticas

#### Desempenho experimental

| Estratégia | Conhecido | Desconhecido |
|---|---:|---:|
| Random | 0,47% | 0,47% |
| Frequency | 17,83% | 17,83% |
| Adaptive | 90,47% | 18,60% |
| Entropy | 90,00% | 17,73% |

Adaptive é a estratégia padrão por combinar vitórias observadas competitivas e menor tempo de decisão que Entropy nesta máquina. Conhecer o vocabulário é decisivo; a vantagem cai fortemente para palavras desconhecidas. Palavras raras podem ser mais fáceis para um algoritmo baseado em dicionário.

O benchmark é balanceado entre idiomas e níveis, e não ponderado pela prevalência lexical.

<details>
<summary><strong>Limitações e próximos passos</strong></summary>

A partição diagnóstica já havia sido inspecionada; não se trata de validação externa independente. Uma realização aleatória por palavra, possíveis parentes morfológicos entre partições, ausência de validação humana da dificuldade e tempos específicos da máquina. Não foi demonstrada superioridade estatística de Adaptive sobre Entropy.

A filtragem lexical é heurística; palavras inadequadas ou ambíguas podem permanecer.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do Projeto

As fontes, os vocabulários, o notebook científico e os resultados agregados estão incluídos. As evidências privadas de execução são preservadas separadamente.

| Recurso | Finalidade |
|---|---|
| [hangman.ipynb](./hangman.ipynb) | Análise científica |
| [hangman.py](./hangman.py) | Jogo no terminal |
| [benchmark.py](./benchmark.py) | Análise experimental |
| [outputs/tables/](./outputs/tables/) | Métricas agregadas e comparações pareadas |
| [content/](./content/) | Fontes do relatório e jogo interativo |
| [THIRD-PARTY-NOTICES.txt](./content/licenses/THIRD-PARTY-NOTICES.txt) | Avisos de terceiros |

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
python_hangman_game/
├── benchmark.py
├── content/
│   ├── game.css
│   ├── game.js
│   ├── licenses/
│   │   └── THIRD-PARTY-NOTICES.txt
│   ├── project_content.html
│   └── vocabulary/
│       ├── en.json
│       └── pt_br.json
├── engine.py
├── hangman.ipynb
├── hangman.py
├── outputs/
│   ├── figures/
│   │   ├── cost.json
│   │   ├── difficulty.json
│   │   ├── lengths.json
│   │   ├── presence.json
│   │   ├── pt-BR/
│   │   │   ├── cost.json
│   │   │   ├── difficulty.json
│   │   │   ├── lengths.json
│   │   │   ├── presence.json
│   │   │   ├── vocabulary.json
│   │   │   ├── wins.json
│   │   │   └── zipf.json
│   │   ├── vocabulary.json
│   │   ├── wins.json
│   │   └── zipf.json
│   └── tables/
│       ├── algorithm_evaluation.csv
│       └── paired_comparisons.csv
├── project.json
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── strategies.py
├── tests/
│   ├── test_hangman.py
│   └── test_web.py
├── translations.json
└── vocabulary.py
```

</details>

Os dois JSONs lexicais acompanham a licença dos dados e os avisos originais. O banco de resultados executado permanece separado.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

**Visualização científica.** O notebook produz autonomamente figuras Plotly nativas em inglês a partir dos seus insumos analíticos, em um diretório isolado. O relatório consome essas figuras e as traduções correspondentes em português brasileiro. Os PNGs históricos são preservados no arquivo de evidências original, não utilizados como insumos. O notebook não exige checkout do Design System. O notebook reproduz a análise lexical e os gráficos a partir dos vocabulários e agregados históricos; o banco de partidas individuais não foi localizado e não há repetição das partidas.

O motor de terminal utiliza módulos da biblioteca padrão Python. Para executar o notebook, instale as dependências fixadas em `requirements.txt` em um ambiente com kernel Jupyter. Os léxicos incluídos estão em `content/vocabulary/`; preserve a licença dos dados e os avisos originais.

```bash
python -B hangman.py --language pt-BR
python -B hangman.py --language pt-BR --vocabulary-dir content/vocabulary
```

O modo de dois jogadores funciona sem léxico. Os modos individual e computador precisam do vocabulário correspondente. Para o notebook, utilize o protocolo e os caminhos de evidências autorizados descritos nele; não repita o benchmark apenas para construir o site.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 8 células de código com evidências agregadas preservadas; não reproduziu independentemente os modelos ajustados ou experimentos originais. As 24.000 partidas históricas não foram repetidas individualmente. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

```bash
python -B -m unittest discover -s tests -p test_hangman.py
```

Validação registrada: 24 testes unitários, 12 casos diferenciais determinísticos Python/JavaScript, 13 grupos de testes em fixture privada no navegador, 24.000 partidas em 48 estratos, 36 contrastes pareados e 8 células de código do notebook executadas. Regressão integrada: 32/32 cenários Chromium; refinamentos visuais: 12/12 mais 12/12 cenários direcionados. Não se reivindica certificação integral de acessibilidade ou validação independente entre navegadores.

Status científico: PASS_WITH_LIMITATIONS. Não se reivindica validação humana ou externa independente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- Robyn Speer — [wordfreq 3.1.1](https://pypi.org/project/wordfreq/3.1.1/); [avisos e termos originais](./content/licenses/THIRD-PARTY-NOTICES.txt).
- [Claude E. Shannon — A Mathematical Theory of Communication (1948)](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x).
- SCOWL / EN-US; VERO / PT-BR — [avisos originais](./content/licenses/THIRD-PARTY-NOTICES.txt).

O NOTICE histórico preserva os créditos dos corpora de origem, OpenSubtitles e autores do SUBTLEX. Os dados SUBTLEX são disponibilizados gratuitamente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

As licenças se aplicam apenas ao material sobre o qual o autor detém os direitos necessários. O conteúdo editorial autoral independente não impõe restrições não comerciais aos dados CC BY-SA.

| Licença | Escopo |
|---|---|
| [![MIT](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit) | Código autoral |
| [![CC BY-NC 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg)](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0) | Conteúdo editorial autoral independente |
| [![CC BY-SA 4.0](https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_sa_4_0_data.svg)](https://creativecommons.org/licenses/by-sa/4.0/) | Dados wordfreq e adaptações lexicais; [licença e escopo](./content/licenses/THIRD-PARTY-NOTICES.txt) |
| [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0) | Código wordfreq |
| Termos de terceiros | [SCOWL / VERO](./content/licenses/THIRD-PARTY-NOTICES.txt) |

Os vocabulários adaptam dados do wordfreq 3.1.1 (Robyn Speer, 2022; CC BY-SA 4.0). Alterações: normalização Unicode, verificação ortográfica com SCOWL (EN-US) e VERO (PT-BR), filtragem e classificação de dificuldade e elegibilidade para sorteio. O código do wordfreq é Apache 2.0. Os dicionários mantêm seus direitos e avisos originais; não se concedem aqui direitos sobre materiais de terceiros. A MIT abrange somente código autoral; CC BY-NC 4.0 abrange somente conteúdo editorial autoral independente, não os dados lexicais nem suas adaptações CC BY-SA. Não se reivindica endosso ou confirmação dos autores dos dicionários. Consulte a licença dos dados e os avisos originais.

[Identidade EP Brand](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#brand-identity).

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
