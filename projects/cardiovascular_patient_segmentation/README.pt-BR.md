<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Segmentação de Pacientes Cardiovasculares

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

*Segmentação exploratória de coortes cardiovasculares históricas com agrupamento de dados mistos, análise de sensibilidade a dados ausentes e avaliação de estabilidade por reamostragem.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/projects/cardiovascular_patient_segmentation/reports/index.html?lang=pt-BR"><strong>Explorar o projeto interativo</strong></a></p>

---

<a id="data-sources"></a>

### Fontes de Dados

O estudo utiliza o conjunto [Heart Disease](https://archive.ics.uci.edu/dataset/45/heart+disease), publicado por Janosi, A., Steinbrunn, W., Pfisterer, M. e Detrano, R. (1989) no UCI Machine Learning Repository ([DOI: 10.24432/C52P4X](https://doi.org/10.24432/C52P4X)), sob a licença [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). As coortes históricas incluem Cleveland (303), Hungary (294), Switzerland (123) e VA Long Beach (200), totalizando 920 registros, 13 atributos preditores e 1.932 células ausentes.

O cenário A multicêntrico mantém 920 registros, oito atributos e 234 células ausentes; B, conservador, mantém 920 registros, quatro atributos e duas células ausentes; C restringe-se a Cleveland, com 303 registros, 13 atributos e seis células ausentes. Os dados individuais permanecem privados conforme o [contrato compartilhado de aquisição](../../data_acquisition/contract.md).

> [!CAUTION]
> A cobertura varia entre centros e a gravidade ordinal conjunta não é comparável devido à discrepância em Hungary. O estudo explora similaridade, não diagnóstico, rastreamento populacional ou risco futuro.

---

<a id="methodology"></a>

### Metodologia e Tecnologias

#### Metodologia

A análise compara métodos de agrupamento para dados mistos. O índice de Rand ajustado (ARI) mede a concordância entre partições, corrigida pelo acaso; a silhueta avalia coesão e separação dos grupos.

A dissimilaridade de Gower permite comparar atributos numéricos e categóricos. K-Medoids representa grupos por observações reais; a ligação média constrói uma hierarquia de grupos. K-Means fornece uma referência euclidiana e DBSCAN explora regiões densas e ruído.

<details>
<summary><strong>Protocolo de agrupamento e estabilidade</strong></summary>

1. Harmonizar quatro centros, preservando proveniência, ausências e duplicados. Excluir centro, identificadores e desfecho do ajuste.
2. Selecionar atributos por cobertura mínima por centro (70% / 90%) ou referência Cleveland.
3. Comparar K-Medoids e ligação média com Gower, K-Means euclidiano com imputação/escala/one-hot ajustadas localmente e nove políticas de raio DBSCAN. Exigir pelo menos três atributos não constantes conjuntamente observados em Gower.
4. Avaliar k=2–6, dez inicializações com sementes para métodos estocásticos e 30 subamostras de aproximadamente 80% de grupos, estratificadas por centro, com reajuste do pré-processamento; A/B compartilham partições.
5. Selecionar apenas K-Medoids A com convergência, silhouette positiva, menor grupo ≥5%, 30 ARIs válidos e mediana ≥0,60; maximizar silhouette, depois estabilidade e menor k. Caracterizar desfecho e centro somente após a seleção.

</details>

<a id="technologies"></a>

#### Tecnologias

| Categoria | Tecnologias |
|---|---|
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/), [SciPy](https://docs.scipy.org/doc/scipy/), [threadpoolctl](https://github.com/joblib/threadpoolctl) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização de Dados | [Plotly](https://plotly.com/python/) |

As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para as instruções de ambiente.

---

<a id="results"></a>

### Resultados e Interpretação

Apenas k = 2 e k = 5 foram elegíveis. A solução selecionada está em negrito.

| k | Silhouette Gower | ARI mediano |
| --- | ---: | ---: |
| 2 | 0,294050 | 0,683653 |
| 3 | 0,245455 | 0,589122 |
| 4 | 0,283949 | 0,248636 |
| **5** | **0,296362** | **0,634921** |
| 6 | 0,300536 | 0,585397 |

A solução de cinco grupos convergiu; o menor contém 128/920 registros (13,91%). Dois grupos também atendem aos critérios; a pequena diferença de silhouette não demonstra superioridade. Para k=5, o ARI varia de 0,227400 a 1,000000 (Q1 0,555415; Q3 0,719545).

A idade é a mediana. A última coluna mostra a fração positiva observada em cada grupo.

| Grupo (n) | Idade | Positivos (%) |
| --- | ---: | ---: |
| 1 (276) | 54 | 80,43% |
| 2 (218) | 49 | 28,90% |
| 3 (128) | 58 | 75,00% |
| 4 (142) | 58 | 76,76% |
| 5 (156) | 52,5 | 12,18% |

V de Cramér: centro 0,3774; desfecho binário observado 0,5672. São associações descritivas, não riscos individuais ou efeitos causais. ARI de sensibilidade: B 0,7020; C 0,2356; casos completos 0,2740; imputação conjunta 0,2532; colapso de duplicados 0,5592. Concordância com referência conjunta nas linhas do centro excluído: Cleveland 0,3025, Hungary 0,3748, Switzerland 0,8822, VA Long Beach 0,1070.

A concordância varia substancialmente conforme a cobertura, o tratamento de ausências e o centro excluído. A seleção de cinco grupos atende ao protocolo, mas não estabelece cinco grupos naturais ou clinicamente validados.

---

<a id="resources"></a>

### Recursos e Referências

#### Recursos do Projeto

| Recurso | Finalidade |
|---|---|
| [Notebook](./cardiovascular_patient_segmentation.ipynb) | Agrupamento de dados mistos e avaliação de estabilidade |
| [Resultados](./outputs/tables/) | Seis tabelas analíticas |
| [Gráficos JSON](./outputs/figures/) | 9 figuras JSON nativas em inglês e traduções em português |
| [Preparo](./prepare_data.py) | Validação e transformação da fonte |
| [Código analítico](./cardio_analysis.py) · [Versão pública](./public_outputs.py) | Agrupamento e exportação minimizada |
| [Testes](./tests/) | Validação das evidências armazenadas |
| [Metadados](./project.json) · [Traduções](./translations.json) · [Conteúdo](./content/project_content.html) | Contratos e conteúdo bilíngue do relatório |

<a id="contents"></a>

<details>
<summary><strong>Estrutura do Projeto</strong></summary>

```text
cardiovascular_patient_segmentation/
├── cardio_analysis.py
├── cardiovascular_patient_segmentation.ipynb
├── content/
├── outputs/
│   ├── figures/
│   └── tables/
├── prepare_data.py
├── project.json
├── public_outputs.py
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
└── translations.json
```

</details>

<details>
<summary><strong>Especificações de visualização e integração</strong></summary>

Nove figuras Plotly e seis tabelas são preservadas; quatro figuras integram o relatório. O script [public_outputs.py](./public_outputs.py) deriva a versão pública minimizada de evidências privadas salvas, sem reajuste.

</details>

<a id="references"></a>

#### Referências

| Referência | Acesso |
|---|---|
| Agrupamento (scikit-learn) | [Docs](https://scikit-learn.org/stable/modules/clustering.html) |
| Scientific Colour Maps | [Site oficial](https://www.fabiocrameri.ch/colourmaps/) |
| Aprendizado de Máquina | [Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning) |
| Metodologia Experimental | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/03_metodologia_experimentos.pdf) |
| Preparação de Dados e Pipelines | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/04_preparacao_pipelines.pdf) |
| Validação e Otimização | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/11_validacao_otimizacao.pdf) |
| K-Means e Agrupamento Hierárquico | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/15_kmeans_hierarquico.pdf) |
| DBSCAN e Avaliação de Agrupamento | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/16_dbscan_avaliacao.pdf) |
| Interpretabilidade e Reprodutibilidade | [Guia Técnico](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/main/05_machine_learning/reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../../CONTRIBUTING.md#setup-pt-br), utilizando o diretório deste projeto. A partir da raiz do repositório, acesse o diretório do projeto:

```bash
cd projects/cardiovascular_patient_segmentation
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: pip==26.2
python -m pip install --only-binary=:all: -r requirements.txt
python -m pip check
```

#### 2. Inicie o JupyterLab e verifique o kernel

```bash
python -m jupyterlab cardiovascular_patient_segmentation.ipynb
```

Selecione o kernel do ambiente isolado e verifique `sys.executable`. Inspecione os resultados salvos sem executar o notebook no repositório.

#### 3. Prepare a reexecução privada

Use uma cópia isolada fora do Git e os arquivos derivados privados originais verificados. Uma nova aquisição pode gerar proveniência diferente; a reprodução integral com novo snapshot não foi certificada. Consulte [prepare_data.py](./prepare_data.py). Não publique a exportação privada.

<details>
<summary><strong>Proveniência histórica e verificação dos dados</strong></summary>

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export CARDIO_DERIVED_ROOT=/path/to/verified/private/derived-version
export CARDIO_OUTPUT_ROOT=/path/to/new/private/export
export CARDIO_PYTHON="$(command -v python)"
```

```bash
python -B public_outputs.py /path/to/private/export /path/to/new/external/view
```

O notebook verifica os hashes e tamanhos de `features.csv`, `observations.csv`, `provenance.json` e `quality.json` no diretório `CARDIO_DERIVED_ROOT`. O diretório de saída deve ser novo, externo ao projeto e fora de qualquer checkout Git; o kernel deve corresponder a `CARDIO_PYTHON`. Execute a cópia isolada somente após essas verificações. O comando de exportação pública acima utiliza evidências privadas já produzidas, sem reajuste. Não contorne os controles de integridade.

</details>

---

<a id="validation"></a>

### Testes e Validação

Consulte os [resultados da validação, ambientes registrados e limitações](../../VALIDATION.md#cardiovascular-patient-segmentation-pt-br).

<details>
<summary><strong>Ambiente Registrado</strong></summary>

Ambiente de referência registrado: Python 3.14.4. As versões declaradas constam em [`requirements.txt`](./requirements.txt). Instalação limpa posterior: Linux x86-64, CPython 3.14.4, pip 26.2 e as 12 dependências declaradas, incluindo JupyterLab 4.6.6. As versões declaradas não constituem uma lista completa das dependências transitivas.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

- Portfolio: `e6d66e6235b117418101cea974e7f261a12ae5cb`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- UCI ZIP SHA-256: `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc`
- SHA-256 do notebook original executado: `0d38f68f81546f44654a983391f08557f420d4236567630a929d3fd8f4ef2cdf`

A evidência histórica inclui 12 células de código e 38/38 hashes de artefatos reconciliados. Consulte o registro institucional para a proveniência e os limites da execução.

**Validação em ambiente limpo.** Instalação exclusivamente por wheels e `pip check` sem conflitos. O teste de evidências salvas verificou 78 métricas, 2.159 ARIs válidos, seleção, cinco resumos de grupos, nove arrays de gráficos, seis tabelas e estrutura do notebook, sem reajuste. Não houve nova execução integral.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python -m pip check
python -B tests/test_saved_evidence.py
```

</details>

> [!CAUTION]
> Gower por pares possivelmente não métrico, reamostragens dependentes, limiares heurísticos, otimização local de medoids e ausência de validação externa ou clínica. Um ARI DBSCAN de C foi indefinido. A exclusão de sexo foi bloqueada pelo controle de sobreposição. O PCA privado reteve apenas 226/920 registros (24,57%); foi omitido, assim como tabelas finas de grupo × centro e perfis, para evitar interpretação enganosa e exposição de células pequenas. Nenhuma previsão individual ou dado de paciente é divulgado.

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../../LICENSE.md#mit-pt-br), e o conteúdo editorial original sob a [CC BY-NC 4.0](../../LICENSE.md#cc-by-nc-4-0-pt-br), no âmbito dos direitos do autor.

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../../SECURITY.md#portugues).
