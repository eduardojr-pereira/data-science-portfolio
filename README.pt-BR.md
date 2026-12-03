<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# Portfólio de Ciência de Dados

*Economia, Ciência de Dados e Analytics aplicados a problemas de negócio.*

</div>

<p align="center"><a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><strong>Explorar o portfólio interativo</strong></a></p>

<div align="center">

[Visão Geral](#overview) · [Projetos](#projects) · [Estrutura de Diretórios](#directory-structure)<br>
[Repositórios Relacionados](#related-repositories) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

## Visão Geral

Este portfólio reúne projetos de Ciência de Dados e Analytics que conectam minha formação em Ciências Econômicas (UFV) e pós-graduação em Ciência de Dados (PUC) à resolução de problemas práticos. É o complemento aplicado da Base de Conhecimento em Ciência de Dados.

Os projetos são organizados conforme sua finalidade e maturidade. A documentação está disponível em inglês e português brasileiro. As experiências interativas vinculadas pertencem à versão publicada anterior; a integração canônica local foi implementada e validada em builds e testes de navegador; a publicação coordenada no GitHub Pages permanece pendente. A infraestrutura de build usa um checkout isolado e imutável do EP Brand; nenhuma cópia da biblioteca ou site gerado é mantido neste repositório. Cada projeto documenta suas dependências, metodologia, validação e limitações; não há um ambiente Python único para todo o repositório. Novos trabalhos são revisados quanto à autoria, procedência e direitos dos dados, informações sensíveis, reprodutibilidade e documentação antes da inclusão.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="projects"></a>

## Projetos

Explore o portfólio por meio de três coleções de projetos, organizadas conforme sua finalidade, profundidade técnica e maturidade.

- [**Projetos Selecionados**](#selected-projects) — Estudos de caso aplicados a problemas reais de negócio e análise de dados.
- [**Laboratórios de Aprendizado**](#learning-labs) — Projetos práticos voltados ao desenvolvimento de competências técnicas e à implementação de soluções.
- [**Experimentos Independentes**](#independent-experiments) — Investigações exploratórias e abordagens experimentais.

<a id="selected-projects"></a>

### Projetos Selecionados

| Projeto | Área e tecnologias | Recursos |
|---|---|---|
| **Bike Sharing — Demanda e Análise Operacional** | Análise de demanda · Regressão e avaliação de modelos · Python, pandas, scikit-learn, Plotly | [Documentação](./selected_projects/bike_sharing/README.pt-BR.md) · [Código-fonte](./selected_projects/bike_sharing/) · [Demonstração online](https://eduardojr-pereira.github.io/data-science-portfolio/selected_projects/bike_sharing/reports/) |

O estudo analisa padrões históricos de demanda diária e horária, segmentos de usuários e avaliação temporal de modelos.

> [!CAUTION]
> Os resultados são retrospectivos, não previsões validadas para uso em produção. As limitações de reexecução do notebook estão documentadas no README do projeto.

<a id="learning-labs"></a>

### Laboratórios de Aprendizado

Nenhum laboratório foi publicado nesta coleção até o momento.

<a id="independent-experiments"></a>

### Experimentos Independentes

Nenhum experimento foi publicado nesta coleção até o momento.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="directory-structure"></a>

## Estrutura de Diretórios

<details>
<summary><strong>Árvore do repositório</strong></summary>

```text
data-science-portfolio/
├── .github/
│   └── workflows/
│       └── pages.yml
├── config/
│   ├── projects.json
│   └── site-plan.json
├── independent_experiments/
│   └── .gitkeep
├── learning_labs/
│   └── .gitkeep
├── selected_projects/
│   └── bike_sharing/
│       ├── content/
│       │   ├── charts/
│       │   │   ├── plot-composition.json
│       │   │   ├── plot-corr.json
│       │   │   ├── plot-cv.json
│       │   │   ├── plot-demand.json
│       │   │   ├── plot-holdout.json
│       │   │   ├── plot-hourly-cv.json
│       │   │   ├── plot-hourly-errors.json
│       │   │   ├── plot-hourly-heatmap.json
│       │   │   ├── plot-hourly-holdout.json
│       │   │   ├── plot-hourly-profile.json
│       │   │   ├── plot-hourly-workday.json
│       │   │   ├── plot-importance.json
│       │   │   ├── plot-residuals.json
│       │   │   ├── plot-seasonality.json
│       │   │   ├── plot-weather.json
│       │   │   └── plot-weekday.json
│       │   └── project_content.html
│       ├── datasets/
│       │   ├── day.csv
│       │   └── hour.csv
│       ├── outputs/
│       │   ├── figures/
│       │   │   ├── correlation_matrix.png
│       │   │   ├── cross_validation_comparison.png
│       │   │   ├── demand_patterns.png
│       │   │   ├── distributions.png
│       │   │   ├── holdout_predictions.png
│       │   │   ├── random_forest_importances.png
│       │   │   ├── random_forest_tree_excerpt.png
│       │   │   ├── rentals_by_weather.png
│       │   │   ├── rider_type_mix.png
│       │   │   └── weekday_and_season.png
│       │   ├── hourly/
│       │   │   ├── figures/
│       │   │   │   ├── hourly_holdout.png
│       │   │   │   ├── hourly_rider_segments.png
│       │   │   │   ├── weekday_hour_heatmap.png
│       │   │   │   └── workingday_hourly_profiles.png
│       │   │   ├── tables/
│       │   │   │   ├── hourly_holdout_predictions.csv
│       │   │   │   ├── hourly_model_comparison.csv
│       │   │   │   └── mean_rentals_by_hour.csv
│       │   │   └── metrics.json
│       │   ├── tables/
│       │   │   ├── holdout_predictions.csv
│       │   │   ├── model_comparison.csv
│       │   │   └── random_forest_feature_importance.csv
│       │   └── metrics.json
│       ├── tests/
│       │   └── test_chart_specs.py
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── bike_sharing_analysis.ipynb
│       ├── prepare_charts.py
│       ├── project.json
│       ├── requirements.txt
│       ├── requirements_interactive.txt
│       ├── requirements_validation.txt
│       └── translations.json
├── .gitignore
├── LICENSE-CODE.txt
├── README.md
└── README.pt-BR.md
```

</details>

Cada projeto possui documentação e estrutura próprias. **Responsabilidade — `config/site-plan.json`:** seleciona rotas de publicação, projetos com relatório e conteúdo institucional. **Limites:** não contém textos institucionais, mídias ou lógica de execução. O EP Brand é a fonte institucional canônica. Projetos Selecionados consome diretamente metadados, especificações originais de gráficos e outputs salvos dos projetos registrados. O conteúdo institucional pertence ao EP Brand; o Portfolio não possui diretório separado de evidências da Landing.

- `config/` — Contém o registro ordenado de projetos (`projects.json`); os arquivos individuais `project.json` definem metadados bilíngues e referências à documentação e aos notebooks existentes.
- A infraestrutura compartilhada de apresentação e a composição do site pertencem ao EP Brand Assets. A integração local foi implementada e validada; a publicação coordenada permanece pendente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="related-repositories"></a>

## Repositórios Relacionados

| Repositório | Finalidade |
|---|---|
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Notebooks de estudo, guias e materiais de referência técnica |
| [EP Brand Assets](https://github.com/eduardojr-pereira/ep-brand-assets) | Identidade visual, componentes compartilhados e infraestrutura de apresentação |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

## Licença

Estas licenças se aplicam somente aos materiais sobre os quais o autor detém os direitos necessários; código e conteúdo editorial podem estar sujeitos a licenças distintas.

Arquivos de conteúdo misto seguem a licença aplicável a cada parte: código executável autoral sob MIT e conteúdo editorial autoral sob CC BY-NC 4.0, quando o autor detém os direitos necessários. Materiais de terceiros mantêm seus respectivos termos. Os ativos da identidade visual EP estão sujeitos aos [termos da identidade visual](https://github.com/eduardojr-pereira/ep-brand-assets/blob/main/LICENSE.pt-BR.md#brand-identity).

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
