<a id="english"></a>

<div align="center">

# Security Policy

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*How to report security concerns and help protect the integrity of this repository.*

</div>

---

### Scope

This policy covers the portfolio website, interactive applications, project notebooks, published artifacts, workflow configuration, and dependencies maintained in this repository.

Report security issues that affect this repository. For issues in third-party software, report them to the upstream maintainer as well, where appropriate. Ordinary bugs and academic or analytical corrections are not security vulnerabilities.

---

### Safe Usage

Review code, dependencies and data acquisition instructions before execution. Use isolated environments and do not expose credentials or sensitive data in notebooks, reports or artifacts.

---

<a id="reporting-a-vulnerability"></a>

### Reporting Vulnerabilities

Use GitHub's [private vulnerability reporting](https://github.com/eduardojr-pereira/data-science-portfolio/security/advisories/new) feature to submit a report privately.

Include, where applicable:

- The affected component, file, version, or commit.
- A description of the vulnerability and its potential impact.
- Reproduction steps using a safe, controlled environment.
- A CWE classification and any relevant evidence, with sensitive information removed.

Do not post vulnerabilities, credentials, personal data, or exploit details in public issues, discussions, or pull requests.

---

### Vulnerability Management

CodeQL and Dependabot support the review of code and dependencies. Findings are assessed according to impact, affected components and available remediation, including workflows and Design System integration.

Dependabot proposes Python version updates monthly, with at most one open Python version-update pull request per repository. Compatible updates for the same dependency are grouped across configured directories when supported. Security updates are handled separately. Review proposed changes in pull requests and validate compatibility and reproducibility before merging; do not merge automatically.

---

### Responsible Disclosure

Avoid accessing, modifying, or disclosing other people's data or disrupting services. Do not test against systems without authorization. Share only the minimum evidence needed to demonstrate the issue. Coordinate any public disclosure with the maintainer through the private report.

Reports are reviewed on a best-effort basis. Confirmed issues are assessed according to their impact and available remediation options. This policy does not establish a guaranteed response time or a bug bounty program.

---

<a id="portugues"></a>

<div align="center">

# Política de Segurança

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/data-science-portfolio/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*Como comunicar problemas de segurança e contribuir para a proteção e a integridade deste repositório.*

</div>

---

### Escopo

Esta política cobre o website, aplicações interativas, notebooks, artefatos publicados, workflows e dependências mantidas neste repositório. Relate problemas de terceiros também ao mantenedor original quando pertinente. Erros comuns e correções acadêmicas não são vulnerabilidades.

---

### Uso Seguro

Revise o código, as dependências e as instruções de aquisição de dados antes da execução. Use ambientes isolados e não exponha credenciais ou dados sensíveis em notebooks, relatórios ou artefatos.

---

### Relato de Vulnerabilidades

Use o [relato privado do GitHub](https://github.com/eduardojr-pereira/data-science-portfolio/security/advisories/new). Informe componente, versão ou commit, impacto, reprodução segura, classificação CWE quando aplicável e evidências sem dados sensíveis. Não publique vulnerabilidades, credenciais, dados pessoais ou detalhes de exploração em issues, discussões ou pull requests.

---

### Gestão de Vulnerabilidades

CodeQL e Dependabot apoiam a revisão do código e das dependências. Os achados são avaliados conforme impacto, componentes afetados e opções de correção, incluindo workflows e integração com o Design System.

O Dependabot propõe atualizações de versões de dependências Python mensalmente, com no máximo um pull request aberto de atualização de versão Python por repositório. Atualizações compatíveis da mesma dependência são agrupadas entre os diretórios configurados quando houver suporte. As atualizações de segurança são tratadas separadamente. Revise as alterações propostas em pull requests e valide a compatibilidade e a reprodutibilidade antes do merge; não faça merge automático.

---

### Divulgação Responsável

Não acesse, modifique ou divulgue dados alheios nem interrompa serviços. Não teste sistemas sem autorização. Compartilhe apenas a evidência mínima e coordene a divulgação com o mantenedor pelo relato privado. Relatos são avaliados conforme impacto e opções de correção, sem garantia de prazo ou programa de recompensas.
