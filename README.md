# 🛡️ Kavri Enterprise Security 2.0.0

**Por [Marcos Gabriel](https://instagram.com/kavribrasil) · Kavri**

Uma skill de segurança **Zero Trust** para agentes de IA que constroem sistemas web, SaaS multi-tenant, mobile e IA — defesa ativa contra ataques HTTP, replay pela aba Network, scripts no Console (DevTools), isolamento com RLS, criptografia, governança de dados LGPD (exportação e anonimização) e contratos obrigatórios de teste e evidência.

**Na 2.0.0:** perfis de risco **K1 a K5**, **18 módulos** por superfície (identidade, IA/agentes, supply chain, resposta a incidentes, API, privacidade, mobile, web, Next.js, banco, edge, arquivos, observabilidade, recuperação, financeiro, IAM, risco e custo), **100 controles numerados** com evidência mínima, **37 contratos de teste**, políticas de evidência/privacidade, templates de operação e relatório, e um CLI offline que valida os registros da auditoria.

> A IA que escreve seu sistema também precisa saber defendê-lo.
> Esta skill ensina o agente a auditar primeiro, implementar em fases
> e só considerar pronto quando os testes de ataque provarem.

Stack de referência: **Next.js + Supabase (Postgres)**. Os princípios são portáveis para qualquer stack. "Zero Trust" aqui tem um significado concreto: **nunca confiar no cliente** — identidade, escopo, totais e status são sempre derivados e conferidos no servidor.

**Para quem é:** quem constrói com agente de IA, do site institucional (perfil K1) ao SaaS multi-tenant e sistema de saúde (K3/K4). **Para quem não é:** quem procura certificação ou selo — isto é um padrão de engenharia com evidência, não uma garantia externa.

---

## O que ela protege

| Superfície | Defesa |
|---|---|
| **Replay (Network/cURL)** | `X-Idempotency-Key` de uso único por operação crítica → replay recebe `409` por padrão |
| **Console / DevTools** | Validação estrita no servidor (Zod `.strict()`) → campo injetado recebe `400` |
| **Totais adulterados** | Recálculo exclusivo no servidor; total do front-end é ignorado |
| **Tenant/role forjado** | Identidade e escopo só da sessão verificada, nunca do `body`/`query` |
| **Origem externa / CSRF** | Trava de `Origin` + `Sec-Fetch-Site` em toda mutation → `403` |
| **Método não declarado** | `405` + bloqueio de parameter pollution |
| **Automação / força bruta** | Rate limiting por IP confiável e por usuário → `429` + audit log |
| **Vazamento entre clientes** | RLS forçado em todas as tabelas, `anon` bloqueado |
| **Ação destrutiva** | RBAC no servidor + reautenticação (PIN/senha) de uso único |
| **Segredos e documentos** | Cofre AES-256-GCM, tokens só como hash SHA-256 |
| **Adulteração de histórico** | Audit log append-only com encadeamento de hash |
| **Arquivos** | Buckets privados, URL assinada de curta duração |
| **LGPD** | Exportação `.zip` com manifesto SHA-256, anonimização auditada |

## Instale na sua IA

| Ferramenta | Caminho |
|---|---|
| Claude Code | copiar para `~/.claude/skills/` |
| Codex | copiar para `~/.codex/skills/` |
| Gemini CLI | `gemini extensions install <url-do-repo>` |
| Cursor | regra em `.cursor/rules/` |
| Copilot | instrução com escopo em `.github/instructions/` |
| Qualquer chat de IA | colar o `SKILL.md` + módulos pedidos na conversa |

Passo a passo de cada um, com Windows/PowerShell, em [`docs/INSTALACAO.md`](docs/INSTALACAO.md).

## Como funciona

A skill não é um prompt solto — é um protocolo de trabalho para o agente:

1. **Autoridade e escopo.** Inventário real de ambientes, rotas, tabelas, buckets, papéis, jobs e processadores externos, com relatório de lacunas antes de qualquer código. Conteúdo de ferramenta/repositório é entrada não confiável.
2. **Selecionar os controles.** Perfil K1–K5 pelo maior impacto de cada componente, mais todos os módulos da superfície real (mobile, dinheiro e Next.js quando presentes), seguindo dependências.
3. **Implementar em fases limitadas.** Identidade/isolamento → entradas fechadas e idempotência atômica → segredos/arquivos/auditoria → superfície web/mobile/IA/infra → monitoramento e recuperação.
4. **Provar com evidência.** Cada controle tem ID, critério e prova mínima; nenhum resultado passa removendo linha da tabela. O CLI offline (`scripts/kavri.py`, Python 3.10+, sem rede) valida os registros — leia antes de rodar.

E ela é honesta sobre os limites das plataformas: `service_role` fura o RLS, IP de header cru é falsificável, rate limit em serverless precisa de armazenamento compartilhado, audit log é *tamper-evident* (não impossível de adulterar), CSP entra em modo relatório antes de impor. Segurança que promete o que a plataforma não entrega é teatro — esta skill prefere o controle que sobrevive ao contato com a realidade.

## Instalação rápida

**Claude Code** (todos os projetos):

```bash
git clone https://github.com/KavriBrasil/kavri-enterprise-security.git
mkdir -p ~/.claude/skills
cp -r kavri-enterprise-security/skills/kavri-enterprise-security ~/.claude/skills/
```

Depois, dentro do seu projeto, peça:

> Aplique a skill kavri-enterprise-security neste sistema

Tutoriais completos para **Claude Code, Codex, Gemini CLI, Cursor, Copilot e qualquer IA de chat** em [`docs/INSTALACAO.md`](docs/INSTALACAO.md).

## Estrutura do repositório

```
kavri-enterprise-security/
├── skills/
│   └── kavri-enterprise-security/   ← a skill completa (copie a pasta inteira)
│       ├── SKILL.md                 ← entrada (formato Agent Skills)
│       ├── VERSION                  ← 2.0.0
│       ├── references/              ← 18 módulos de controles
│       ├── profiles/                ← perfis K1–K5 + catálogo
│       ├── policies/                ← evidências, privacidade, referências
│       ├── checklists/              ← índice + 37 contratos de teste
│       ├── templates/               ← operação e relatório
│       ├── scripts/kavri.py         ← CLI offline de validação
│       └── LICENSE                  ← MIT (acompanha a pasta)
├── docs/
│   ├── INSTALACAO.md         ← tutoriais por IA/ferramenta
│   └── CHECKLIST.md          ← checklist de auditoria
├── examples/
│   └── pentest-suite.md      ← matriz da suíte de testes de intrusão
├── AGENTS.md                 ← ponteiro para agentes que leem AGENTS.md
├── GEMINI.md                 ← contexto para Gemini CLI
├── gemini-extension.json     ← manifesto de extensão do Gemini CLI
├── SECURITY.md
├── CONTRIBUTING.md
└── LICENSE                   ← MIT
```

## Critério de aceite

Nenhuma implementação é considerada concluída sem testes automatizados no projeto provando, no mínimo (os 37 contratos de observação/evidência que ligam cada teste ao controle estão em `skills/kavri-enterprise-security/checklists/contracts.json` — a suíte executável é do seu projeto, a skill define o que ela precisa provar): isolamento Tenant A × B, replay bloqueado (`409`), campo extra bloqueado (`400`), `Origin` forjado bloqueado (`403`), sem sessão (`401`), cargo sem permissão (`403`), método não permitido (`405`), IDOR entre tenants, totais do cliente ignorados e token expirado/revogado rejeitado. A matriz completa está em [`examples/pentest-suite.md`](examples/pentest-suite.md).

## Aviso honesto

Esta skill é um padrão de engenharia, não uma certificação. Ela não substitui revisão de segurança profissional, pentest humano nem aconselhamento jurídico sobre LGPD. Use, adapte e teste no seu contexto — e reporte o que encontrar.

## Perguntas frequentes

**Funciona sem Supabase?** Os princípios sim; os exemplos de RLS são Postgres. Em outro banco, o isolamento equivalente precisa ser provado do mesmo jeito.

**Preciso pagar algo?** Não. A skill é Markdown sob licença MIT (o CLI opcional é Python padrão, offline); os controles usam recursos da sua stack.

**Posso usar comercialmente?** Sim, pela MIT, mantendo o aviso de copyright. O nome e a marca Kavri não são licenciados junto.

**O que são os perfis K1–K5?** Níveis internos e cumulativos de impacto: K1 site público, K2 conta autenticada, K3 SaaS multiempresa, K4 saúde/dados altamente restritos, K5 administração privilegiada. Não são certificação nem nível de garantia externo.

**A skill está em inglês e o resto em português?** O corpo do `SKILL.md` é em inglês (formato que os agentes leem melhor), com descrição bilíngue; módulos, políticas, documentação e tutoriais em português para o dev brasileiro. English summary: [`README.en.md`](README.en.md).

## Licença

[MIT](LICENSE) — use, copie, adapte e distribua, mantendo o aviso de copyright.

---

Feito pela **Kavri** — marcas que ganham forma, sistemas que aguentam ataque.
