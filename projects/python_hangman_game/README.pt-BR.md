<a id="readme-top"></a>

<div align="center">

# Jogo da Forca

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Processamento de linguagem natural e probabilidade*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/python_hangman_game/reports/index.html?lang=pt-BR"><strong>Explorar o projeto interativo</strong></a></p>

<a id="overview"></a>

---

<a id="data-sources"></a>

### Fontes de Dados

Um jogo de palavras bilíngue e uma comparação controlada de quatro estratégias probabilísticas de adivinhação. A fonte lexical é o [wordfreq 3.1.1](https://pypi.org/project/wordfreq/3.1.1/) (Robyn Speer, 2022), verificada com SCOWL (EN-US) e VERO (PT-BR). Os vocabulários adaptados são distribuídos em `content/vocabulary/` sob CC BY-SA 4.0, com os [avisos originais](./content/licenses/THIRD-PARTY-NOTICES.txt).

Das 211.868 entradas retidas, 211.456 são elegíveis para sorteio: 80.056 em inglês (99,65%) e 131.400 em português brasileiro (99,90%). As 280 e 132 entradas restantes, respectivamente, são inelegíveis. As contagens descrevem entradas lexicais, não frequências de tokens em textos corridos.

> [!CAUTION]
> A filtragem lexical é heurística; a elegibilidade não garante adequação editorial. Palavras inadequadas ou ambíguas podem permanecer.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

O jogo permite seis erros distintos. Tentativas repetidas ou inválidas não consomem chances. A implementação de terminal separa estado do jogo, vocabulário e estratégias; a implementação no navegador oferece uma versão interativa.

1. A contagem de presença considera cada letra uma vez por entrada; os diacríticos são normalizados para comparação. As faixas Zipf descrevem frequência estimada no corpus.
2. Random sorteia letras não tentadas; Frequency ordena a presença global; Adaptive filtra por comprimento, posições reveladas e erros; Entropy maximiza informação esperada sobre padrões de revelação. Familiaridade lexical e dificuldade computacional são proxies distintos.
3. O experimento balanceado contém 24.000 partidas: 500 palavras por idioma e dificuldade, quatro estratégias e dois cenários. Closed inclui a resposta no vocabulário de referência; Unseen exclui todos os grupos normalizados selecionados. O tempo de decisão exclui inicialização, observação e E/S.
4. A análise utiliza comparações pareadas contra Random, intervalos de Wilson por estrato e evidências agregadas preservadas.

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |
| Interface web | [JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript), [HTML](https://developer.mozilla.org/en-US/docs/Web/HTML), [CSS](https://developer.mozilla.org/en-US/docs/Web/CSS) |

Python é utilizado no motor do jogo, no processamento lexical e nos experimentos. JupyterLab e IPython compõem o ambiente do notebook, Plotly é utilizado nas figuras científicas, JavaScript no jogo e nas estratégias no navegador, e HTML e CSS na composição do relatório e nos estilos responsivos.

---

<a id="results"></a>

### Resultados e Interpretação

#### Desempenho experimental

Sim e Não indicam se a palavra-alvo pertence ao vocabulário de referência (Closed e Unseen, respectivamente). Freq. = Frequency.

| Regra | Sim | Não |
| --- | ---: | ---: |
| Random | 0,47% | 0,47% |
| Freq. | 17,83% | 17,83% |
| Adaptive | 90,47% | 18,60% |
| Entropy | 90,00% | 17,73% |

Adaptive é a estratégia padrão por combinar vitórias observadas competitivas e menor tempo de decisão que Entropy nesta máquina. Conhecer o vocabulário é decisivo; a vantagem cai fortemente para palavras desconhecidas. Palavras raras podem ser mais fáceis para um algoritmo baseado em dicionário.

O benchmark é balanceado entre idiomas e níveis, e não ponderado pela prevalência lexical.


Não foi demonstrada superioridade estatística de Adaptive sobre Entropy.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./hangman.ipynb) | Análise lexical e visualização dos agregados históricos |
| [Jogo no terminal](./hangman.py) · [Motor](./engine.py) · [Estratégias](./strategies.py) | Regras e algoritmos de adivinhação |
| [Carregador](./vocabulary.py) · [Léxicos](./content/vocabulary/) | Dados lexicais e elegibilidade |
| [Benchmark](./benchmark.py) · [Tabelas](./outputs/tables/) | Protocolo experimental e resultados agregados |
| [Figuras](./outputs/figures/) | Sete figuras nativas e traduções em português |
| [Testes](./tests/) | Validação funcional e no navegador |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/) | Relatório bilíngue e jogo no navegador |

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
python_hangman_game/
├── README.md / README.pt-BR.md
├── hangman.ipynb / hangman.py
├── engine.py / strategies.py / vocabulary.py / benchmark.py
├── content/ (jogo, vocabulários, avisos)
├── outputs/ (figuras, tabelas)
├── tests/
├── project.json / translations.json
└── requirements.txt
```

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Shannon (1948), A Mathematical Theory of Communication | [DOI](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x) |
| Processamento de Linguagem Natural | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/06_natural_language_processing) |
| Fundamentos de PLN | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/06_natural_language_processing/reference_materials/01_fundamentos_pln.pdf) |
| Tokenização e Normalização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/06_natural_language_processing/reference_materials/03_tokenizacao_normalizacao.pdf) |
| Estatística | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/03_statistics) |
| Amostragem e Experimentos | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/04_amostragem_e_experimentos.pdf) |
| Fundamentos de Probabilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/05_fundamentos_de_probabilidade.pdf) |
| Inferência e Intervalos de Confiança | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/07_inferencia_e_intervalos_de_confianca.pdf) |
| Testes de Hipóteses | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/03_statistics/reference_materials/08_testes_de_hipoteses.pdf) |

---

<a id="installation"></a>

<a id="usage"></a>

### Instalação e Configuração

Siga os passos 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto.

```bash
cd projects/python_hangman_game
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab hangman.ipynb
```

Selecione o kernel isolado e verifique `sys.executable`.

#### 3. Jogue e reproduza a análise

```bash
python -B hangman.py --language pt-BR
python -B hangman.py --language pt-BR --vocabulary-dir content/vocabulary
```

O jogo no terminal utiliza a biblioteca padrão. O modo de dois jogadores dispensa léxico; os modos individual e computador exigem o vocabulário correspondente. Execute o notebook em cópia isolada com os léxicos incluídos e tabelas agregadas salvas. Ele regenera figuras Plotly nativas em inglês; as traduções em português são preservadas separadamente. Não é necessário checkout do Design System nem repetir o benchmark para executar o notebook. Para o site, siga o [contrato do builder](https://github.com/eduardojr-pereira/design-system/blob/main/docs/builder.md#portugues).

---

<a id="validation"></a>

### Testes e Validação

[Registros de validação](../../VALIDATION.md#python-hangman-game-pt-br).

> [!CAUTION]
> A partição diagnóstica já havia sido inspecionada. Uma realização aleatória por palavra, possíveis parentes morfológicos entre partições, ausência de validação humana da dificuldade e tempos específicos da máquina limitam a interpretação. O banco histórico de partidas individuais não foi localizado; as 24.000 partidas não foram repetidas. Não se reivindica validação externa independente nem certificação integral de acessibilidade.

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Ambiente limpo Linux: Python 3.14.4, pip 26.2, três dependências declaradas, JupyterLab 4.6.6 e `pip check` aprovado. Os 26 testes Python passaram em 4,368 s.

</details>

<details>
<summary><strong>Detalhes da validação técnica</strong></summary>

A evidência histórica inclui 24 testes unitários, 12 casos diferenciais determinísticos Python/JavaScript, 13 grupos de testes no navegador e oito células executadas. A baseline atual passou em 26 testes Python, incluindo contratos das figuras e dos agregados salvos. Os resultados históricos no navegador não constituem nova validação no navegador.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B -m unittest discover -s tests -p test_hangman.py
```

</details>

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Os dados lexicais adaptados do wordfreq 3.1.1 permanecem sob [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); o código do wordfreq é Apache 2.0. As adaptações incluem normalização Unicode, verificação ortográfica, filtragem e classificação de dificuldade e elegibilidade. SCOWL e VERO mantêm seus termos originais. Os [avisos de terceiros](./content/licenses/THIRD-PARTY-NOTICES.txt) preservam créditos dos corpora, incluindo OpenSubtitles e SUBTLEX. Não se reivindica endosso. A licença editorial não impõe restrições não comerciais aos dados CC BY-SA.

Materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para detalhes.

---

<a id="contributions"></a>

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de enviar issues ou pull requests.

Para relatar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
