<a id="english"></a>

<div align="center">

# Contribution Guidelines

<p align="center"><a href="#portugues">Ler em português</a></p>

*Setup, collaboration and responsible publication.*

</div>

---

### Scope

Contributions to code, documentation and analytical evidence are welcome.

<a id="setup"></a>

### Setup and Installation

#### 1. Get the project files

```bash
git clone https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
```

#### 2. Prepare the virtual environment

Create an isolated environment per project outside the repository. Follow the individual README and requirements.

#### 3. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Run from the selected project directory with the environment active. Additional profiles are project-specific.

#### 4. Start JupyterLab and verify the kernel

When the profile includes JupyterLab, select the matching environment kernel. See [validation](./VALIDATION.md#english).

### Contribution Workflow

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

Use `gh issue create`, `gh pr create` and `gh pr checks` within the authorized workflow.

### Documentation Standards

Preserve sources, attribution, methods and limitations. Centralize tests in VALIDATION.md.

### Publication Guidelines

Do not publish private microdata, credentials or materials without rights. See [architecture](./ARCHITECTURE.md#english), [license](./LICENSE.md#english) and [security](./SECURITY.md#english).

---

<a id="portugues"></a>

<div align="center">

# Diretrizes de Contribuição

<p align="center"><a href="#english">Read in English</a></p>

*Instalação, colaboração e publicação responsável.*

</div>

---

### Escopo

Contribuições ao código, documentação e evidências analíticas são bem-vindas.

<a id="setup-pt-br"></a>

### Instalação e Configuração

#### 1. Obter os arquivos

```bash
git clone https://github.com/eduardojr-pereira/data-science-portfolio.git
cd data-science-portfolio
```

#### 2. Preparar o ambiente virtual

Crie um ambiente isolado por projeto, fora do repositório. Consulte os requisitos e instruções do README individual.

#### 3. Instalar dependências e verificar o ambiente

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Execute no diretório do projeto escolhido, com o ambiente ativo. Perfis adicionais são específicos do projeto.

#### 4. Iniciar JupyterLab e verificar o kernel

Quando o perfil incluir JupyterLab, selecione o kernel correspondente ao ambiente. Consulte [validação](./VALIDATION.md#portugues).

### Fluxo de Contribuição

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

Use `gh issue create`, `gh pr create` e `gh pr checks` conforme o fluxo autorizado.

### Padrões de Documentação

Preserve fontes, atribuições, metodologia e limitações. Centralize testes em VALIDATION.md.

### Diretrizes de Publicação

Não publique microdados privados, credenciais ou materiais sem direitos. Consulte [arquitetura](./ARCHITECTURE.md#portugues), [licença](./LICENSE.md#portugues) e [segurança](./SECURITY.md#portugues).
