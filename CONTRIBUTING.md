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

<a id="setup"></a>

### Setup and Installation

Use a virtual environment and check the requirements for your project. Each project has its own `requirements.txt`; the repository root has none. Consult the project-specific instructions before installation.

#### 1. Get the project files (Git 2.26 or later)

**First download — full clone (Iris example).**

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

</details>

#### 3. Install dependencies and verify the environment

Run from the project directory with the environment active. Consult the individual README for additional profiles and data acquisition requirements.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

#### 4. Start JupyterLab and verify the kernel

When needed, install a version of JupyterLab compatible with the environment. Start from the project directory and check `sys.executable` in the selected kernel. See the [validation records](./VALIDATION.md#english).

```bash
python -m jupyterlab
```

---

### Contribution Workflow

Before proposing a change, review existing [issues](https://github.com/eduardojr-pereira/data-science-portfolio/issues) and [pull requests](https://github.com/eduardojr-pereira/data-science-portfolio/pulls) to avoid duplication. To report vulnerabilities, follow the [Security Policy](./SECURITY.md#english).

#### Issues

| Type | Required information |
|---|---|
| Bug | Revision, environment and reproduction |
| Scientific correction | Evidence, source and impact |
| Enhancement | Objective and scope |

#### Pull Requests

| Item | Guidance |
|---|---|
| Scope | Focused changes |
| Evidence | Tests and limitations |
| Documentation | EN/PT-BR equivalence |

#### GitHub CLI

Contributions can also be submitted from the terminal using the [GitHub CLI](https://cli.github.com/).

```bash
gh issue create --title "Title" --body "Description"
gh pr create --base main --title "Title" --body "Description"
```

---

### Documentation Standards

Preserve sources, attribution, methods and limitations. Centralize tests in VALIDATION.md.

---

### Publication Guidelines

Do not publish private microdata, credentials or materials without rights. See [architecture](./ARCHITECTURE.md#english), [license](./LICENSE.md#english) and [security](./SECURITY.md#english).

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

<a id="setup-pt-br"></a>

### Instalação e Configuração

Use um ambiente virtual e confira as dependências do projeto escolhido. Cada projeto tem seu próprio `requirements.txt`; esse arquivo não existe na raiz. Consulte as instruções específicas antes de instalar.

#### 1. Obtenha os arquivos do projeto (Git 2.26 ou posterior)

**Primeiro download — clone completo (exemplo Iris).**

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

</details>

#### 3. Instale as dependências e verifique o ambiente

Execute na pasta do projeto com o ambiente ativo. Consulte os perfis adicionais e os requisitos de aquisição de dados no README individual.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

#### 4. Inicie o JupyterLab e confira o kernel

Quando necessário, instale JupyterLab em versão compatível com o ambiente. Inicie na pasta do projeto e confira `sys.executable` no kernel selecionado. Consulte os [registros de validação](./VALIDATION.md#portugues).

```bash
python -m jupyterlab
```

---

### Fluxo de Contribuição

Antes de propor uma alteração, consulte as [issues](https://github.com/eduardojr-pereira/data-science-portfolio/issues) e os [pull requests](https://github.com/eduardojr-pereira/data-science-portfolio/pulls) existentes para evitar duplicações. Para comunicar vulnerabilidades, siga a [Política de Segurança](./SECURITY.md#portugues).

#### Issues

| Tipo | Informação necessária |
|---|---|
| Erro | Revisão, ambiente e reprodução |
| Correção científica | Evidência, fonte e impacto |
| Melhoria | Objetivo e escopo |

#### Pull Requests

| Item | Orientação |
|---|---|
| Escopo | Alterações focadas |
| Evidência | Testes e limitações |
| Documentação | Equivalência EN/PT-BR |

#### GitHub CLI

As contribuições também podem ser realizadas pelo terminal, utilizando o [GitHub CLI](https://cli.github.com/).

```bash
gh issue create --title "Title" --body "Description"
gh pr create --base main --title "Title" --body "Description"
```

---

### Padrões de Documentação

Preserve fontes, atribuições, metodologia e limitações. Centralize testes em VALIDATION.md.

---

### Diretrizes de Publicação

Não publique microdados privados, credenciais ou materiais sem direitos. Consulte [arquitetura](./ARCHITECTURE.md#portugues), [licença](./LICENSE.md#portugues) e [segurança](./SECURITY.md#portugues).
