<a id="english"></a>

<div align="center">

# Contribution Guidelines

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*How to contribute to this repository while maintaining technical quality, reproducibility and academic integrity.*

</div>

---

### Scope

Contributions to documentation, code and reproducibility are welcome. Respect the analytical objectives, original references and [applicable licenses](./LICENSE.md#english).

---

<a id="development-environment"></a>
<a id="setup"></a>

### Setup and Installation

Use a virtual environment and check the requirements for your project. Each project has its own `requirements.txt`; the repository root has none. Consult the project-specific instructions before installation.

Repository-wide CI uses an environment separate from the scientific dependencies. From a complete checkout, use a virtual environment outside the source repositories and install [`.github/validation/requirements.txt`](./.github/validation/requirements.txt) together with the build manifest of the Design System revision identified by [`.github/design-system.sha`](./.github/design-system.sha). Follow the [CI workflow](./.github/workflows/ci.yml) for revision verification, installation and `pip check`.

Already in your project directory? Skip to step 2. Otherwise, choose an option below.

#### 1. Get the project files (Git 2.26 or later)

**First download — full clone (Iris example).** Run outside any existing copy.

```bash
git clone https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
cd projects/iris_species_classification
```

**First download — selective clone.** History is limited to the latest commit; shared infrastructure may require additional directories.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set projects/iris_species_classification
cd projects/iris_species_classification
```

**Existing sparse checkout.** Add the project from the root without removing existing selections.

```bash
git sparse-checkout add projects/iris_species_classification
cd projects/iris_species_classification
```

**Existing full clone.** Open the project directory in your existing copy. Do not clone again.

When required by the project README, add shared resources from the sparse checkout root. For repository-wide validation or website construction, prefer a full clone.

```bash
git sparse-checkout add config data_acquisition
```

[Architecture](./ARCHITECTURE.md#english)

#### 2. Prepare the virtual environment

Use an interpreter compatible with the project. CI uses Python 3.14.4, which does not establish a universal minimum version. Create the environment outside the repository.

**Linux / macOS**

```bash
python3 --version
python3 -m venv "$HOME/.venvs/portfolio-iris"
source "$HOME/.venvs/portfolio-iris/bin/activate"
```

<details>
<summary><strong>Windows PowerShell alternative</strong></summary>

```powershell
py --version
py -m venv "$HOME/.venvs/portfolio-iris"
& "$HOME/.venvs/portfolio-iris/Scripts/Activate.ps1"
```

If activation is blocked, keep the global policy unchanged and use the environment interpreter directly. These commands do not establish Windows or macOS compatibility.

If activation fails, run the following commands from the project directory. Start JupyterLab only if installed.

```powershell
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m pip install -r requirements.txt
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m pip check
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m jupyterlab
```

</details>

#### 3. Install dependencies and verify the environment

Run from the project directory with the environment active. Consult the individual README for additional profiles and data acquisition requirements.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Bike Sharing includes analytical, interactive and saved-evidence validation dependencies in its `requirements.txt`. Follow its README for local checks; repository-wide CI uses the institutional environment described above.

#### 4. Start JupyterLab and verify the kernel

When needed, install a version of JupyterLab compatible with the environment. Start from the project directory and check `sys.executable` in the selected kernel. See the [validation records](./VALIDATION.md#english).

```bash
python -m jupyterlab
```

Before reproducing results, follow the project README and use an isolated copy outside Git when execution may regenerate tracked files. Notebook execution, saved-evidence validation and website construction are distinct procedures.

---

### Contribution Workflow

Before proposing a change, review existing [issues](https://github.com/eduardojr-pereira/data-science-portfolio/issues) and [pull requests](https://github.com/eduardojr-pereira/data-science-portfolio/pulls) to avoid duplication. To report vulnerabilities, follow the [Security Policy](./SECURITY.md#english).

#### Issues

Use descriptive titles and provide enough information to understand, assess and, where applicable, reproduce the issue.

Recommended structure:

| Field | Content |
|---|---|
| Context | Background and materials involved. |
| Description | Problem or proposed improvement. |
| Expected behavior | Expected behavior or outcome. |
| Additional information | Relevant environment details, evidence and references, where applicable. |

For scientific or methodological corrections, identify the supporting evidence, original sources and potential impact on the analytical results.

#### Pull Requests

Create a dedicated branch, keep changes within the proposed scope and review the diff before committing. Stage only the intended files using explicit paths and use descriptive commit messages.

Recommended structure:

| Field | Content |
|---|---|
| Summary | Purpose and motivation of the contribution. |
| Changes | Main changes introduced. |
| Validation | Checks performed, results and any limitations. |

Link the pull request to the corresponding issue when applicable.

#### GitHub CLI

Contributions can also be submitted from the terminal using the [GitHub CLI](https://cli.github.com/).

To open an issue:

```bash
gh issue create --title "Title" --body "Description"
```

To open a pull request from a published branch:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Follow the recommended structures above when writing the respective descriptions.

---

### Documentation Standards

Maintain the organization of projects, consistency between English and Brazilian Portuguese versions, and accuracy of technical terminology.

Preserve academic references, attribution, data sources, analytical methods and methodological limitations.

Distinguish verified results from historical results, conceptual examples and procedures not yet executed.

Avoid unnecessary duplication of analytical content and documentation.

Document validation results and limitations in [VALIDATION.md](./VALIDATION.md#english).

---

### Publication Guidelines

Notebook results and analytical reports should be published with respect for data usage rights, information privacy, analytical integrity and reproducibility.

Before adding new datasets or results to the repository, check:

- Data sources and permissions for use and redistribution.
- The absence of improperly disclosed personal or sensitive information.
- The relevance and reproducibility of the results.
- The absence of credentials and restricted microdata.

The rules in `.gitignore` do not apply to files already tracked by Git; tracked materials must also be reviewed for publication.

> [!CAUTION]
> The presence of a file in the repository does not establish permission to publish it.

Information about data sources and redistribution limitations is documented in the corresponding projects.

Consult the [architecture](./ARCHITECTURE.md#english), [applicable licenses](./LICENSE.md#english) and [Security Policy](./SECURITY.md#english).

---

<a id="portugues"></a>

<div align="center">

# Diretrizes de Contribuição

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*Como contribuir para este repositório preservando a qualidade técnica, a reprodutibilidade e a integridade acadêmica.*

</div>

---

### Escopo

Contribuições à documentação, ao código e à reprodutibilidade são bem-vindas. Respeite os objetivos analíticos, as referências originais e as [licenças aplicáveis](./LICENSE.md#portugues).

---

<a id="ambiente-de-desenvolvimento"></a>
<a id="setup-pt-br"></a>

### Instalação e Configuração

Use um ambiente virtual e confira as dependências do projeto escolhido. Cada projeto tem seu próprio `requirements.txt`; esse arquivo não existe na raiz. Consulte as instruções específicas antes de instalar.

A CI transversal utiliza um ambiente independente das dependências científicas. A partir de um checkout completo, utilize um ambiente virtual fora dos repositórios-fonte e instale [`.github/validation/requirements.txt`](./.github/validation/requirements.txt) junto com o manifesto de build da revisão do Design System indicada por [`.github/design-system.sha`](./.github/design-system.sha). Siga o [workflow de CI](./.github/workflows/ci.yml) para a verificação das revisões, instalação e `pip check`.

Já está na pasta do projeto? Vá direto para a etapa 2. Caso contrário, escolha uma opção abaixo.

#### 1. Obtenha os arquivos do projeto (Git 2.26 ou posterior)

**Primeiro download — clone completo (exemplo Iris).** Execute fora de qualquer cópia existente.

```bash
git clone https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
cd projects/iris_species_classification
```

**Primeiro download — clone seletivo.** O histórico é limitado ao último commit; a infraestrutura compartilhada pode exigir outros diretórios.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
git sparse-checkout set projects/iris_species_classification
cd projects/iris_species_classification
```

**Sparse checkout existente.** Na raiz, adicione o projeto sem remover os anteriores.

```bash
git sparse-checkout add projects/iris_species_classification
cd projects/iris_species_classification
```

**Clone completo existente.** Abra a pasta do projeto na cópia local. Não clone novamente.

Quando indicado pelo README do projeto, adicione os recursos compartilhados a partir da raiz do clone seletivo. Para validar o repositório inteiro ou construir o website, prefira um clone completo.

```bash
git sparse-checkout add config data_acquisition
```

[Arquitetura](./ARCHITECTURE.md#portugues)

#### 2. Prepare o ambiente virtual

Use um interpretador compatível com o projeto. O CI utiliza Python 3.14.4, o que não estabelece uma versão mínima universal. Crie o ambiente fora do repositório.

**Linux / macOS**

```bash
python3 --version
python3 -m venv "$HOME/.venvs/portfolio-iris"
source "$HOME/.venvs/portfolio-iris/bin/activate"
```

<details>
<summary><strong>Alternativa no Windows PowerShell</strong></summary>

```powershell
py --version
py -m venv "$HOME/.venvs/portfolio-iris"
& "$HOME/.venvs/portfolio-iris/Scripts/Activate.ps1"
```

Se a ativação for bloqueada, mantenha a política global e utilize diretamente o interpretador do ambiente. Estes comandos não comprovam compatibilidade com Windows ou macOS.

Se a ativação falhar, execute os comandos abaixo na pasta do projeto. Inicie o JupyterLab apenas se instalado.

```powershell
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m pip install -r requirements.txt
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m pip check
& "$HOME/.venvs/portfolio-iris/Scripts/python.exe" -m jupyterlab
```

</details>

#### 3. Instale as dependências e verifique o ambiente

Execute na pasta do projeto com o ambiente ativo. Consulte os perfis adicionais e os requisitos de aquisição de dados no README individual.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

O Bike Sharing reúne dependências analíticas, interativas e de validação de evidências salvas em seu `requirements.txt`. Siga o README correspondente para as verificações locais; a CI transversal utiliza o ambiente institucional descrito acima.

#### 4. Inicie o JupyterLab e confira o kernel

Quando necessário, instale JupyterLab em versão compatível com o ambiente. Inicie na pasta do projeto e confira `sys.executable` no kernel selecionado. Consulte os [registros de validação](./VALIDATION.md#portugues).

```bash
python -m jupyterlab
```

Antes de reproduzir resultados, siga o README do projeto e utilize uma cópia isolada fora do Git quando a execução puder regenerar arquivos rastreados. A execução de notebooks, a validação de evidências armazenadas e a construção do website são procedimentos distintos.

---

### Fluxo de Contribuição

Antes de propor uma alteração, consulte as [issues](https://github.com/eduardojr-pereira/data-science-portfolio/issues) e os [pull requests](https://github.com/eduardojr-pereira/data-science-portfolio/pulls) existentes para evitar duplicações. Para comunicar vulnerabilidades, siga a [Política de Segurança](./SECURITY.md#portugues).

#### Issues

Utilize títulos objetivos e forneça informações suficientes para compreender, avaliar e, quando aplicável, reproduzir o problema.

Estrutura recomendada:

| Campo | Conteúdo |
|---|---|
| Context | Contexto e materiais envolvidos. |
| Description | Descrição do problema ou da melhoria proposta. |
| Expected behavior | Comportamento ou resultado esperado. |
| Additional information | Ambiente, evidências e referências relevantes, quando aplicável. |

Para correções científicas ou metodológicas, identifique as evidências, as fontes originais e o possível impacto sobre os resultados analíticos.

#### Pull Requests

Crie uma branch dedicada, mantenha as alterações restritas ao escopo proposto e revise as diferenças antes de registrar commits. Adicione apenas os arquivos pretendidos, utilizando caminhos explícitos, e empregue mensagens de commit descritivas.

Estrutura recomendada:

| Campo | Conteúdo |
|---|---|
| Summary | Objetivo e motivação da contribuição. |
| Changes | Principais alterações realizadas. |
| Validation | Verificações executadas, resultados e eventuais limitações. |

Quando aplicável, vincule o pull request à issue correspondente.

#### GitHub CLI

As contribuições também podem ser realizadas pelo terminal, utilizando o [GitHub CLI](https://cli.github.com/).

Para abrir uma issue:

```bash
gh issue create --title "Title" --body "Description"
```

Para abrir um pull request a partir de uma branch publicada:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Utilize as estruturas recomendadas acima no corpo das respectivas contribuições.

---

### Padrões de Documentação

Mantenha a organização dos projetos, a consistência entre as versões em inglês e português brasileiro e a precisão da terminologia técnica.

Preserve as referências acadêmicas, as atribuições, as fontes de dados, os métodos analíticos e as limitações metodológicas.

Diferencie resultados efetivamente verificados de resultados históricos, exemplos conceituais e procedimentos ainda não executados.

Evite duplicações desnecessárias de conteúdo analítico e documentação.

Documente os resultados e as limitações da validação em [VALIDATION.md](./VALIDATION.md#portugues).

---

### Diretrizes de Publicação

A publicação de resultados dos notebooks e relatórios analíticos deve respeitar os direitos de uso dos dados, preservar a privacidade das informações e garantir a integridade e a reprodutibilidade das análises.

Antes de incluir novos datasets ou resultados no repositório, verifique:

- A origem dos dados e as permissões de uso e redistribuição.
- A ausência de exposição indevida de informações pessoais ou sensíveis.
- A relevância e a reprodutibilidade dos resultados.
- A ausência de credenciais e microdados de acesso restrito.

As regras do `.gitignore` não se aplicam a arquivos já rastreados pelo Git, que também devem ser avaliados antes da publicação.

> [!CAUTION]
> A presença de um arquivo no repositório não comprova que sua publicação esteja autorizada.

As informações sobre a origem dos dados e as limitações de redistribuição estão documentadas nos respectivos projetos.

Consulte a [arquitetura](./ARCHITECTURE.md#portugues), as [licenças aplicáveis](./LICENSE.md#portugues) e a [Política de Segurança](./SECURITY.md#portugues).
