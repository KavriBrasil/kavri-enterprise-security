# Instalação da versão 2.0

Use uma revisão conhecida do repositório ou descompacte o ZIP gerado por tools/package.py. A unidade de instalação é a pasta kavri-enterprise-security que contém SKILL.md, VERSION, LICENSE, scripts, referências, políticas, perfis, modelos e checklists. Revise o código antes de executar. O agente pode ler os documentos sem instalar dependências.

## Cópia completa

Na raiz da versão 2.0 use Bash. Defina destino conforme o cliente. A cópia para se já existir uma instalação. Guarde a anterior fora das pastas de descoberta antes de migrar.

```bash
origem=skills/kavri-enterprise-security
destino="$HOME/.agents/skills"
test -f "$origem/profiles/catalog.json" && mkdir -p "$destino" &&
  test ! -e "$destino/kavri-enterprise-security" &&
  cp -R "$origem" "$destino/"
```

PowerShell para a mesma operação:

```powershell
$origem = "skills/kavri-enterprise-security"
$destino = Join-Path $HOME ".agents/skills"
if (!(Test-Path "$origem/profiles/catalog.json")) { throw "Origem incompleta" }
if (Test-Path "$destino/kavri-enterprise-security") { throw "Preserve a versão anterior" }
New-Item -ItemType Directory -Force -Path $destino | Out-Null
Copy-Item -Recurse -Path $origem -Destination $destino
```

| Cliente | Destino pessoal ou no projeto |
|---|---|
| Codex | ~/.agents/skills ou .agents/skills na raiz do projeto |
| Claude Code | ~/.claude/skills ou .claude/skills na raiz do projeto |
| AGENTS.md | skills/ na raiz do projeto e ponteiro incorporado às regras existentes |
| Gemini CLI | Extensão do repositório completo com gemini-extension.json e GEMINI.md ou ponteiro no GEMINI.md do projeto |
| Cursor | skills/ e regra em .cursor/rules/kavri-enterprise-security.mdc |
| GitHub Copilot | skills/ e instrução em .github/instructions/kavri-enterprise-security.instructions.md |

Para Gemini CLI com suporte a extensão local execute `gemini extensions install .` na raiz revisada do repositório. Confira o pacote em `gemini extensions list`. O ZIP da skill isolada usa a opção de ponteiro.

## Ponteiro portátil

Adicione o texto abaixo às instruções existentes do projeto. Ajuste o caminho se mover a pasta. Em Cursor use o primeiro cabeçalho antes do texto. Em Copilot use o segundo, limitando o padrão aos arquivos pertinentes.

```markdown
---
description: Revisão defensiva com Kavri Enterprise Security
alwaysApply: false
---
```

```markdown
---
applyTo: "**"
---
```

> Ao aplicar Kavri Enterprise Security, leia skills/kavri-enterprise-security/SKILL.md. Resolva as referências a partir da pasta do arquivo, leia os módulos selecionados e indique qualquer recurso indisponível. Entregue o parecer conforme templates/relatorio.md.

Em chat sem acesso a arquivos, forneça o conteúdo do coordenador, catálogo, perfis, políticas, contratos, modelos e módulos pertinentes. Se a ferramenta não conseguir ler tudo, registre a limitação. Nunca envie documentos reais ou segredos para demonstrar o funcionamento.

## Conferência e atualização

Reinicie o cliente e solicite uma análise fictícia K3 + MOBILE. Confira se ele identifica a versão 2.0.0, inclui FILE e DB, localiza KAVRI-MOBILE-005 e T29 e mantém o resultado pendente. A suíte do repositório valida a cópia em diretório isolado. A descoberta nativa depende da versão do cliente e deve ser confirmada nele.

Para atualizar ou desfazer, siga a [migração](ROADMAP.md). Para desinstalar retire somente a pasta instalada e seus ponteiros ou desinstale a extensão pelo cliente, mantendo os relatórios privados.
