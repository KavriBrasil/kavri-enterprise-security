# Instalação — Kavri Enterprise Security

A skill segue o formato aberto **Agent Skills**: uma pasta com um
`SKILL.md` (frontmatter `name` + `description`, depois as instruções).
Na 2.0.0 a pasta tem também `references/`, `profiles/`, `policies/`,
`checklists/`, `templates/` e o CLI offline `scripts/kavri.py` —
**copie a pasta inteira**, nunca só o `SKILL.md`, senão os módulos
que ela manda ler não existem na instalação.
Ela vive em [`skills/kavri-enterprise-security/`](../skills/kavri-enterprise-security/SKILL.md)
neste repositório. Primeiro clone:

```bash
git clone https://github.com/KavriBrasil/kavri-enterprise-security.git
cd kavri-enterprise-security
```

> **Estado dos tutoriais:** os caminhos de Claude Code, Codex e Gemini
> CLI foram conferidos contra a documentação oficial em dezembro de
> 2026; Cursor e Copilot são adaptações do formato de regras de cada
> ferramenta — confira na sua versão. Achou divergência? Abra issue.
>
> **Leia antes de instalar.** Uma skill são instruções que o seu agente
> executa com as suas permissões. Abra o `SKILL.md`, confira o conteúdo
> e só então instale. O único executável é `scripts/kavri.py`
> (Python 3.10+, offline, sem rede): ele valida registros de
> evidência que você fornecer. Leia antes de rodar; a skill funciona
> sem ele, com revisão manual registrada.

---

## Claude Code

**Para todos os projetos** (pessoal):

```bash
mkdir -p ~/.claude/skills
cp -r skills/kavri-enterprise-security ~/.claude/skills/
```

**Só para um projeto** (compartilhada com o time, vai no Git):

```bash
mkdir -p .claude/skills
cp -r skills/kavri-enterprise-security .claude/skills/
```

Confira com `/skills` dentro do Claude Code (se a pasta acabou de ser
criada, rode `/reload-skills`). Para usar, peça:

> Aplique a skill kavri-enterprise-security neste sistema

## Codex

**Pessoal:**

```bash
mkdir -p ~/.codex/skills
cp -r skills/kavri-enterprise-security ~/.codex/skills/
```

**Por projeto:** copie para `.agents/skills/` na raiz do
repositório. Escolha **um** local — instalar em dois faz a skill
aparecer duplicada ou ser ignorada em silêncio. Confira com `/skills` e invoque pelo nome:

> $kavri-enterprise-security aplique neste sistema

## Gemini CLI

Este repositório já é uma extensão do Gemini CLI (manifesto
`gemini-extension.json` + contexto `GEMINI.md`):

```bash
gemini extensions install https://github.com/KavriBrasil/kavri-enterprise-security
```

Reinicie o Gemini CLI e confira com `/extensions list`. Para atualizar
depois: `gemini extensions update kavri-enterprise-security`.

Alternativa sem extensão: copie a pasta
`skills/kavri-enterprise-security/` para dentro do projeto e importe
no `GEMINI.md` com `@./kavri-enterprise-security/SKILL.md` — os
módulos de `references/` precisam estar junto, no mesmo caminho
relativo.

## Cursor

A skill 2.0.0 é uma pasta com módulos — a regra aponta para ela
dentro do projeto:

```bash
mkdir -p .cursor/rules
cp -r skills/kavri-enterprise-security .cursor/
```

Crie `.cursor/rules/kavri-enterprise-security.mdc` com:

```markdown
---
description: Segurança Zero Trust multi-tenant — aplique ao auditar ou endurecer este sistema
alwaysApply: false
---

Leia e siga `.cursor/kavri-enterprise-security/SKILL.md` integralmente,
incluindo os módulos de `references/` que ela selecionar para o
perfil do sistema. Audite primeiro, implemente em fases e prove cada
controle com evidência.
```

E peça no chat: *"use a regra kavri-enterprise-security neste sistema"*.
Confira se o `.gitignore` do projeto não ignora `.cursor/` inteiro —
se ignorar, libere a pasta da skill ou ela não viaja com o time.

## GitHub Copilot

Use instrução com escopo, para a skill não entrar em toda requisição
nem atropelar as instruções do seu time:

```bash
mkdir -p .github/instructions
cp -r skills/kavri-enterprise-security .github/
```

Crie `.github/instructions/kavri-enterprise-security.instructions.md`
apontando para a pasta (a skill 2.0.0 tem módulos, não é arquivo único):

```markdown
---
applyTo: "src/**"
description: Segurança Zero Trust multi-tenant
---

Leia e siga `.github/kavri-enterprise-security/SKILL.md`
integralmente, incluindo os módulos de `references/` selecionados
para o perfil do sistema.
```

O `applyTo` acima é exemplo para back-end em `src/` — ajuste para
as pastas reais do seu projeto; `"**"` faria a skill entrar em
toda requisição. Evite colar a skill inteira em `.github/muse-instructions.md`:
ela passaria a custar contexto em toda conversa do Copilot.

## Qualquer outra IA (chat, sem instalação)

1. Abra [`skills/kavri-enterprise-security/SKILL.md`](../skills/kavri-enterprise-security/SKILL.md)
2. Copie o conteúdo inteiro — e, quando o agente pedir um módulo,
   cole também o arquivo de `references/` correspondente (chat sem
   acesso a arquivos não lê a pasta sozinho)
3. Cole no início da conversa com a instrução:

> Aplique a skill abaixo neste sistema. Audite primeiro, reporte as
> lacunas, implemente em fases e prove cada controle com testes de
> intrusão antes de considerar pronto.
>
> [cole o SKILL.md aqui]

Funciona em ChatGPT, Claude, Gemini, Grok e qualquer modelo que leia
Markdown — a qualidade da execução depende do acesso que a IA tem ao
seu código.

## Windows (PowerShell)

Os comandos acima são bash (Linux/macOS). No PowerShell, o equivalente
da cópia pessoal do Claude Code é:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse skills\kavri-enterprise-security "$HOME\.claude\skills\"
```

Apague a pasta antiga antes de copiar a nova — `Copy-Item -Recurse`
sobre pasta existente aninha uma dentro da outra. Troque `.claude`
por `.codex` para o Codex. Os caminhos pessoais ficam
em `%USERPROFILE%\.claude\skills` e `%USERPROFILE%\.codex\skills`.

## Rota portável: AGENTS.md

Vários agentes leem `AGENTS.md` na raiz do projeto. Copiar o
`AGENTS.md` deste repositório + a pasta `skills/` para dentro do seu
projeto já deixa a skill encontrável por eles, sem instalação pessoal
(o `AGENTS.md` aponta para dentro de `skills/`, sem referência externa).

## Atualizar

```bash
cd kavri-enterprise-security && git pull
```

Depois repita o passo de cópia da sua ferramenta (ou
`gemini extensions update` no Gemini CLI). Apague a pasta antiga
antes de copiar a nova — copiar por cima deixa arquivo removido da
skill como resíduo silencioso. A versão atual está em
[`CHANGELOG.md`](../CHANGELOG.md); fixe uma tag se quiser
reprodutibilidade.

## Desinstalar

Apague a pasta `kavri-enterprise-security` do diretório de skills da
sua ferramenta, ou rode `gemini extensions uninstall
kavri-enterprise-security` no Gemini CLI.
