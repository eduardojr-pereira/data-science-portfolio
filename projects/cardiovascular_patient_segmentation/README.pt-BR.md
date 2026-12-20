<a id="readme-top"></a>

<p align="center"><a href="../../README.pt-BR.md#projects">← Projetos</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Segmentação de Pacientes Cardiovasculares

*Segmentação multicêntrica exploratória e estabilidade*

</div>

<div align="center">

[Visão Geral](#overview) · [Metodologia](#methodology) · [Resultados e Interpretação](#results) · [Recursos do Projeto](#resources) · [Instalação e Configuração](#installation) · [Testes e Validação](#validation) · [Referências](#references) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Coortes históricas UCI Heart Disease (Cleveland 303, Hungary 294, Switzerland 123, VA Long Beach 200). Os 920 registros são preservados; 13 atributos e 1.932 células ausentes. Este Learning Lab explora similaridade, não diagnóstico, rastreamento populacional ou risco futuro.

| Cenário | Registros | Atributos | Células ausentes |
|---|---:|---:|---:|
| A — multicêntrico | 920 | 8 | 234 |
| B — conservador | 920 | 4 | 2 |
| C — Cleveland | 303 | 13 | 6 |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="methodology"></a>

### Metodologia

1. Harmonizar quatro centros, preservando proveniência, ausências e duplicados. Excluir centro, identificadores e desfecho do ajuste.
2. Selecionar atributos por cobertura mínima por centro (70% / 90%) ou referência Cleveland.
3. Comparar K-Medoids e ligação média com Gower, K-Means euclidiano com imputação/escala/one-hot ajustadas localmente e nove políticas de raio DBSCAN. Exigir pelo menos três atributos não constantes conjuntamente observados em Gower.
4. Avaliar k=2–6, dez inicializações com sementes para métodos estocásticos e 30 subamostras de aproximadamente 80% de grupos, estratificadas por centro, com reajuste do pré-processamento; A/B compartilham partições.
5. Selecionar apenas K-Medoids A com convergência, silhouette positiva, menor grupo ≥5%, 30 ARIs válidos e mediana ≥0,60; maximizar silhouette, depois estabilidade e menor k. Caracterizar desfecho e centro somente após a seleção.

<a id="technologies"></a>

#### Tecnologias

`Python`

> Execução

`pandas`

> Tabelas

`NumPy`

> Processamento numérico

`scikit-learn`

> Modelos e validação

`Plotly`

> Visualização científica compartilhada

> [!NOTE]
> Consulte [requirements.txt](./requirements.txt) e [Instalação e Configuração](#installation) para as dependências e instruções específicas do projeto.

SciPy e Jupyter: agrupamento hierárquico e notebook; versões em [requirements](./requirements.txt).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="results"></a>

### Resultados e Interpretação

| k | Silhouette Gower | ARI mediano | Elegível |
|---:|---:|---:|:---:|
| 2 | 0,294050 | 0,683653 | Sim |
| 3 | 0,245455 | 0,589122 | Não |
| 4 | 0,283949 | 0,248636 | Não |
| **5** | **0,296362** | **0,634921** | Selecionado |
| 6 | 0,300536 | 0,585397 | Não |

A solução de cinco grupos convergiu; o menor contém 128/920 registros (13,91%). Dois grupos também atendem aos critérios; a pequena diferença de silhouette não demonstra superioridade. Para k=5, o ARI varia de 0,227400 a 1,000000 (Q1 0,555415; Q3 0,719545).

| Grupo | Registros | Idade mediana | Fração positiva observada |
|---:|---:|---:|---:|
| 1 | 276 | 54 | 80,43% |
| 2 | 218 | 49 | 28,90% |
| 3 | 128 | 58 | 75,00% |
| 4 | 142 | 58 | 76,76% |
| 5 | 156 | 52,5 | 12,18% |

V de Cramér: centro 0,3774; desfecho binário observado 0,5672. São associações descritivas, não riscos individuais ou efeitos causais. ARI de sensibilidade: B 0,7020; C 0,2356; casos completos 0,2740; imputação conjunta 0,2532; colapso de duplicados 0,5592. Concordância com referência conjunta nas linhas do centro excluído: Cleveland 0,3025, Hungary 0,3748, Switzerland 0,8822, VA Long Beach 0,1070.

<details>
<summary><strong>Limitações</strong></summary>

Cobertura desigual por centro, Gower por pares possivelmente não métrico, gravidade ordinal conjunta não comparável (discrepância Hungary), reamostragens dependentes, limiares heurísticos, otimização local de medoids e ausência de validação externa ou clínica. Um ARI DBSCAN de C foi indefinido. A exclusão de sexo foi bloqueada pelo controle de sobreposição. O PCA privado reteve apenas 226/920 registros (24,57%); foi omitido, assim como tabelas finas de grupo × centro e perfis, para evitar interpretação enganosa e exposição de células pequenas. Nenhuma previsão individual ou dado de paciente é divulgado.

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="resources"></a>

### Recursos do Projeto

[Relatório interativo](https://eduardojr-pereira.github.io/data-science-portfolio/projects/cardiovascular_patient_segmentation/reports/index.html) · [Notebook](./cardiovascular_patient_segmentation.ipynb) · [Tabelas](./outputs/tables/) · [Gráficos Plotly](./outputs/figures/)

O notebook produz figuras Plotly nativas; [public_outputs.py](./public_outputs.py) deriva a versão minimizada de evidências privadas salvas, sem ajuste. São mantidos nove dos onze gráficos e seis tabelas. O relatório consome as figuras autorizadas e as traduções em português.

<a id="contents"></a>

<details>
<summary><strong>Árvore do projeto</strong></summary>

```text
cardiovascular_patient_segmentation/
├── cardio_analysis.py
├── cardiovascular_patient_segmentation.ipynb
├── content/
│   └── project_content.html
├── outputs/
│   ├── figures/
│   │   ├── center_coverage.json
│   │   ├── dbscan_noise.json
│   │   ├── hierarchical_dendrogram.json
│   │   ├── kmeans_objective.json
│   │   ├── kmedoids_objective.json
│   │   ├── median_ari_euclidean.json
│   │   ├── median_ari_gower.json
│   │   ├── pt-BR/
│   │   │   ├── center_coverage.json
│   │   │   ├── dbscan_noise.json
│   │   │   ├── hierarchical_dendrogram.json
│   │   │   ├── kmeans_objective.json
│   │   │   ├── kmedoids_objective.json
│   │   │   ├── median_ari_euclidean.json
│   │   │   ├── median_ari_gower.json
│   │   │   ├── silhouette_euclidean.json
│   │   │   └── silhouette_gower.json
│   │   ├── silhouette_euclidean.json
│   │   └── silhouette_gower.json
│   └── tables/
│       ├── associations.csv
│       ├── cluster_summary.csv
│       ├── coverage.csv
│       ├── model_metrics.csv
│       ├── sensitivity.csv
│       └── stability_summary.csv
├── prepare_data.py
├── project.json
├── public_outputs.py
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── tests/
│   └── test_saved_evidence.py
└── translations.json
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

Utilize o ambiente registrado Python 3.14.4 e [requirements](./requirements.txt); não se certificou instalação limpa. O [contrato compartilhado de aquisição](../../data_acquisition/contract.md) e [prepare_data.py](./prepare_data.py) descrevem a fonte oficial e a harmonização. O notebook não adquire dados nem instala pacotes automaticamente. Os arquivos privados derivados exatos (incluindo proveniência e qualidade) têm hashes fixados no notebook e não são distribuídos. Uma nova aquisição pode gerar proveniência diferente; a reprodução integral com snapshot novo não foi certificada. Para uma reexecução integral deliberada, use cópia isolada fora do Git e checkouts correspondentes; o notebook ajusta modelos e grava exportação privada completa. Não publique essa exportação. O segundo comando deriva a versão minimizada de evidências salvas sem ajuste; o terceiro verifica a evidência pública salva.

```bash
export PORTFOLIO_ROOT=/path/to/data-science-portfolio
export CARDIO_DERIVED_ROOT=/path/to/verified/private/derived-version
export CARDIO_OUTPUT_ROOT=/path/to/new/private/export
export CARDIO_PYTHON="$(command -v python)"
```

```bash
python -B public_outputs.py /path/to/private/export /path/to/new/external/view
```

```bash
python -B tests/test_saved_evidence.py
```

Pins da execução original:

- Portfolio: `e6d66e6235b117418101cea974e7f261a12ae5cb`
- EP: `c53eddf3f98fb11c5bdbe3c1604198516b8a4f06`
- UCI ZIP SHA-256: `b17cd273da9ce1caa4710fce80227ea454d4dbf9fcbc8e6a9121672751563adc`
- Original executed notebook SHA-256: `0d38f68f81546f44654a983391f08557f420d4236567630a929d3fd8f4ef2cdf`

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

**Proveniência da execução.** A regeneração Plotly registrada executou 12 células de código em uma execução integral isolada do notebook. O notebook distribuído preserva o estado anterior à regeneração dos outputs e metadados de execução, inclusive contadores ausentes quando aplicável; não constitui uma transcrição completa dessa execução posterior. As figuras foram regeneradas separadamente.

Execução local original: 28 células (12 código), 72 configurações mais seis referências k=1, 90 subamostras, 51.432 atribuições, 2.160 registros de reamostragem (2.159 ARIs válidos), 11 gráficos e 44 combinações idioma/tema. Reconciliação central: 38/38 hashes de artefatos, todos os registros ARI salvos, 11/11 vínculos MIME e 10/10 gráficos deriváveis das tabelas; geometria do dendrograma, dados brutos, medianas e reajuste integral não reproduzidos independentemente. Sensibilidade B/C recalculada pelas partições salvas; demais confrontadas com recibo. O candidato à publicação preserva a evidência numérica; células de exibição e Markdown explicativo foram editados editorialmente, não reexecutados. Nove outputs MIME e specs mantidos sem alteração; uma nova exibição agregada deriva de tabelas salvas. Não se alega aceite visual em navegador, reprodução integral independente ou validade clínica. O kernel original alertou sobre TCP sem criptografia; exposição efetiva não determinada. Evidências privadas preservadas.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

- Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). [Heart Disease](https://doi.org/10.24432/C52P4X) [Dataset]. UCI Machine Learning Repository.
- [UCI dataset documentation](https://archive.ics.uci.edu/dataset/45/heart+disease).
- [scikit-learn: clustering](https://scikit-learn.org/stable/modules/clustering.html).
- [Data Science Knowledge Base — Machine Learning](https://github.com/eduardojr-pereira/data-science-knowledge-base/tree/main/05_machine_learning).
- [Scientific Colour Maps](https://www.fabiocrameri.ch/colourmaps/).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

Código e conteúdo editorial originais seguem as licenças institucionais do portfólio no âmbito dos direitos do autor: MIT e CC BY-NC 4.0. O dataset UCI Heart Disease possui [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), com atribuição acima. Materiais de terceiros mantêm seus termos. [Licenças do portfólio](../../README.pt-BR.md#license).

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
