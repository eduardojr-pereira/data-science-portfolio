<a id="english"></a>

<div align="center">

# Architecture

<p align="center"><a href="#portugues">Ler em português</a></p>

*Components, integration and boundaries.*

</div>

---

### Repository Organization

| Component | Responsibility |
|---|---|
| `projects/` | Notebooks, code, evidence and documentation |
| `projects/_test_support.py` | Shared saved-evidence assertions used only by project tests |
| `config/registry.json` | Catalog and classification |
| `data_acquisition/` | Explicit acquisition and snapshot integrity |
| `.github/` | CI, pinned revision and publication |

### Integration and Publication

Design System supplies schemas and Builder. Its revision is pinned in [design-system.sha](./.github/design-system.sha). Each project has `project.json` and `translations.json`; Builder generates the site in isolation. CI checks schemas, saved evidence and source preservation. Publication is manual, with `publish=false` for review and explicit authorization before `publish=true`.

### Data and Presentation Flow

1. Explicit acquisition prepares source snapshots under the acquisition contract.
2. Project notebooks and scripts produce analytical evidence and saved outputs.
3. The registry selects published projects; project manifests declare notebooks and report resources, and translation files provide localized text.
4. The pinned Design System consumes these inputs to assemble the public site; CI checks the declared contracts before publication.

### Boundaries

The [acquisition contract](./data_acquisition/contract.md) does not authorize rights or perform analysis. The build does not download data or train models. See [validation](./VALIDATION.md#english).

---

<a id="portugues"></a>

<div align="center">

# Arquitetura

<p align="center"><a href="#english">Read in English</a></p>

*Componentes, integração e limites.*

</div>

---

### Organização do Repositório

| Componente | Responsabilidade |
|---|---|
| `projects/` | Notebooks, código, evidências e documentação |
| `projects/_test_support.py` | Verificações compartilhadas de evidências salvas, exclusivas dos testes dos projetos |
| `config/registry.json` | Catálogo e classificação |
| `data_acquisition/` | Aquisição explícita e integridade de snapshots |
| `.github/` | CI, revisão fixada e publicação |

### Integração e Publicação

O Design System fornece schemas e Builder. A revisão é fixada em [design-system.sha](./.github/design-system.sha). Cada projeto possui `project.json` e `translations.json`; o Builder gera o site isoladamente. O CI verifica schemas, evidências salvas e preservação das fontes. A publicação é manual, com `publish=false` para conferência e autorização explícita antes de `publish=true`.

### Fluxo de Dados e Apresentação

1. A aquisição explícita prepara snapshots conforme o contrato de aquisição.
2. Notebooks e scripts produzem evidências analíticas e resultados salvos.
3. O registry seleciona projetos publicados; os manifestos declaram notebooks e recursos dos relatórios, e os arquivos de tradução fornecem textos localizados.
4. O Design System fixado consome essas entradas para montar o site público; o CI verifica os contratos declarados antes da publicação.

### Limites

O [contrato de aquisição](./data_acquisition/contract.md) não autoriza direitos nem executa análise. O build não baixa dados ou treina modelos. Consulte [validação](./VALIDATION.md#portugues).
