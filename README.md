# 🛡️ Kavri Enterprise Security 2.0.0

**Por [Marcos Gabriel](https://instagram.com/kavribrasil) · [Kavri](https://kavri.site)** · [English](README.en.md) · [MIT](LICENSE)

Uma skill de segurança para agentes de IA que trabalham com sites, SaaS multiempresa, aplicativos móveis e sistemas de IA. Ela ajuda a responder três perguntas antes de uma entrega. **Quais dados estão em risco? Quem pode agir sobre eles? Qual evidência demonstra que a proteção funciona?**

| Módulos | Controles com ID | Contratos de verificação | Perfis de risco | Ciclos de adoção |
|:---:|:---:|:---:|:---:|:---:|
| **18** | **100** | **37** | **K1–K5** | **8** |

[Instalação](#instalação) · [Perfis](#perfis-de-risco) · [Roadmap de adoção](#roadmap-de-adoção) · [Roadmap dos módulos](#roadmap-dos-módulos) · [CLI offline](#cli-offline) · [Critérios de aceite](#critérios-de-aceite)

## Primeiro uso

> Aplique kavri-enterprise-security em modo de análise. Identifique os dados, as fronteiras de confiança e o perfil de cada componente. Mostre quais módulos selecionou e por quê. Para cada lacuna, informe o ID do controle, o risco e a evidência necessária. Não altere o projeto nem publique dados.

O agente começa pelo [coordenador](skills/kavri-enterprise-security/SKILL.md), lê os módulos aplicáveis e registra as lacunas antes de propor mudanças. Para implementar, delimite o escopo autorizado, preserve uma forma de reversão e peça verificações por fase em ambiente isolado com dados fictícios.

A referência técnica é **Next.js + Supabase (PostgreSQL)**. Em outras stacks, demonstre o mesmo isolamento com os recursos disponíveis. A regra central de Zero Trust é que o servidor confirme identidade, vínculo, permissões, valores e transições de estado a cada operação relevante.

## Instalação

Copie a **pasta completa** `skills/kavri-enterprise-security`. O arquivo `SKILL.md` depende do catálogo, dos módulos e das políticas incluídos nela. Revise as instruções e o script antes de usá-los.

Exemplo de primeira instalação no Claude Code, em Bash. O comando de cópia preserva instalações existentes.

```bash
git clone https://github.com/KavriBrasil/kavri-enterprise-security.git
cd kavri-enterprise-security
destino="$HOME/.claude/skills"
mkdir -p "$destino"
if [ ! -e "$destino/kavri-enterprise-security" ]; then
  cp -R skills/kavri-enterprise-security "$destino/"
fi
```

| Cliente | Integração |
|---|---|
| Claude Code | Pasta completa em `~/.claude/skills/` ou `.claude/skills/` no projeto |
| Codex | Pasta completa em `.agents/skills/` no projeto |
| Gemini CLI | Extensão pelo repositório com [manifesto](gemini-extension.json) e [GEMINI.md](GEMINI.md) |
| Cursor e GitHub Copilot | Regra ou instrução com acesso à pasta completa |
| Outros agentes | Integre o [ponteiro AGENTS.md](AGENTS.md) às instruções existentes |
| Chat sem arquivos locais | Forneça o coordenador, o catálogo, os módulos selecionados, as políticas, os contratos e os modelos. Registre o que o cliente não conseguiu ler |

Consulte o [guia de instalação por ferramenta e PowerShell](docs/INSTALACAO.md). Na migração da 1.0, preserve a pasta antiga fora do diretório de descoberta, instale a nova em uma pasta limpa e refaça a avaliação. Para reverter, restaure a pasta e os ponteiros anteriores. Essa troca não desfaz alterações no aplicativo.

## Perfis de risco

Escolha o maior impacto aplicável a cada componente. Os pareceres se acumulam. A coluna de controles mostra o plano inicial, antes dos módulos adicionais e da análise de aplicabilidade.

| Perfil | Uso típico | Módulos | Controles | Parecer adicional |
|---|---|---:|---:|---|
| **K1** | Site público | 11 | 58 | Escopo, ativos, responsáveis e exclusões |
| **K2** | Conta autenticada ou API privada | 14 | 79 | Sessões e revogação |
| **K3** | SaaS multiempresa ou documentos pessoais compartilhados | 15 | 84 | Isolamento de dados, objetos, tarefas e cache |
| **K4** | Saúde, dados altamente restritos ou IA com acesso sensível | 15 | 84 | Impacto, restauração e auditoria externa |
| **K5** | Administração privilegiada e infraestrutura crítica | 15 | 84 | Alçadas, emergência e retorno controlado |

K3, K4 e K5 compartilham a mesma base de módulos. O rigor muda nos pareceres, na reautenticação e nas verificações obrigatórias. Acrescente **NEXT**, **MOBILE** e **FIN** sempre que a tecnologia ou operação existir, inclusive em perfis altos. A CLI também inclui as dependências declaradas no [catálogo](skills/kavri-enterprise-security/profiles/catalog.json).

| Exemplo de adoção | Plano | Controles selecionados |
|---|---|---:|
| Aplicativo de currículos com sincronização | K3 + MOBILE | 90 |
| Sistema clínico em Next.js com faturamento | K4 + NEXT + FIN | 94 |
| Administração com web, mobile e operações financeiras | K5 + NEXT + MOBILE + FIN | 100 |

Classifique os dados separadamente. **L0** indica conteúdo público, **L1** uso interno, **L2** informação confidencial, **L3** dados pessoais e **L4** dados altamente restritos. Confira os [critérios e tratamentos por classe](skills/kavri-enterprise-security/profiles/README.md).

## Roadmap de adoção

Os oito ciclos organizam o trabalho em um produto. Cada etapa termina com uma decisão verificável. A equipe começa a avaliar risco no ciclo 1 e revisita essa decisão no ciclo 8. Antecipe os controles de banco e autorização antes de expor operações.

| Ciclo | Trabalho | Módulos envolvidos | Critério para avançar |
|---|---|---|---|
| **01 · Escopo e instalação** | Confirmar a versão, mapear ativos, dados, ambientes e terceiros | RISK, AI | Inventário revisado, perfil escolhido e lacunas iniciais registradas |
| **02 · Identidade e APIs** | Delimitar quem pode acessar, alterar, aprovar ou cancelar | AUTH, API, IAM, FIN, DB | Operações permitidas funcionam e as recusadas não alteram dados |
| **03 · Agentes e desenvolvimento** | Limitar ferramentas e revisar a origem do software | AI, SUPPLY | Ações sensíveis têm autorização e o artefato remete ao código revisado |
| **04 · Infraestrutura e entrega** | Separar ambientes, proteger domínios e definir cotas | EDGE, COST, SUPPLY | Equipe comprova renovação, limites e reversão da implantação |
| **05 · Dados e documentos** | Controlar coleta, processamento, exportação e descarte | PRIV, FILE | Uma solicitação fictícia percorre o ciclo de vida com escopo e retenção verificados |
| **06 · Aplicações e banco** | Conferir renderização, cache, acesso offline e políticas por papel | MOBILE, WEB, NEXT, DB | Troca de conta ou empresa preserva o isolamento em todas as camadas aplicáveis |
| **07 · Operação e continuidade** | Ensaiar alerta, resposta a incidente e recuperação | OBS, IR, DR | Responsável recebe o alerta e documenta a restauração frente às metas |
| **08 · Parecer e reavaliação** | Consolidar evidências, riscos residuais e exceções | RISK e todos os módulos selecionados | Parecer vinculado ao commit, com responsáveis, prazos e próxima revisão |

## Roadmap dos módulos

Cada link abre a tabela normativa do módulo. Siga a sequência **definir → implementar → demonstrar**. A última coluna associa os cenários T01–T37 aos módulos. Os demais critérios de cada tabela também precisam de evidência.

### Identidade e entrega de software

| Módulo | Definir | Implementar | Demonstrar | Contratos |
|---|---|---|---|---|
| [01 · AUTH](skills/kavri-enterprise-security/references/01-auth.md) · Identidade e sessões | Mapear login, MFA e recuperação | Rotacionar sessões e revalidar ações críticas | Sessão encerrada perde acesso crítico, inclusive em outro dispositivo | T09, T10, T25 |
| [02 · AI](skills/kavri-enterprise-security/references/02-ai.md) · Agentes de IA e MCP | Listar ferramentas, dados e destinos autorizados | Isolar conteúdo externo e vincular aprovação à ação | Mudar o destinatário invalida a autorização anterior | T27 |
| [03 · SUPPLY](skills/kavri-enterprise-security/references/03-supply.md) · Cadeia de desenvolvimento | Identificar responsáveis, dependências e origem do build | Limitar permissões da CI, revisar mudanças e gerar inventário de componentes | Job de revisão externa opera sem segredos nem escrita | T33 |
| [04 · IR](skills/kavri-enterprise-security/references/04-ir.md) · Resposta a incidentes | Definir responsáveis e níveis SEV-1 a SEV-4 | Conter, preservar evidências e avaliar comunicações | Simulação registra decisão, prazo, retorno e ações corretivas | T34 |
| [05 · API](skills/kavri-enterprise-security/references/05-api.md) · APIs e integrações | Inventariar rotas, contratos e efeitos | Validar entrada e saída, escopo, origem, cotas, webhooks e idempotência | Entregas concorrentes produzem um único efeito e os dados ficam no escopo autorizado | T01, T03, T04, T05, T06, T07, T08, T11, T12, T13, T18, T20, T21, T23 |
| [06 · PRIV](skills/kavri-enterprise-security/references/06-priv.md) · Privacidade e LGPD | Relacionar finalidade, base legal, fornecedor e retenção | Separar direitos do titular da exportação administrativa | Exportação sem alçada ou reautenticação é negada e auditada | T17 |

### Aplicações, dados e infraestrutura

| Módulo | Definir | Implementar | Demonstrar | Contratos |
|---|---|---|---|---|
| [07 · MOBILE](skills/kavri-enterprise-security/references/07-mobile.md) · Android e iOS | Mapear dados locais, permissões e operações offline | Proteger chaves, separar contas e reconciliar versões | Reconexão não republica documento retirado | T29 |
| [08 · WEB](skills/kavri-enterprise-security/references/08-web.md) · Front-end | Identificar contextos de saída, scripts e caches | Sanitizar conteúdo, aplicar CSP gradualmente e limpar estado privado | Conteúdo fica inerte e o pacote público exclui marcadores privados | T19, T24 |
| [09 · NEXT](skills/kavri-enterprise-security/references/09-next.md) · Next.js | Mapear componentes, ações e rotas | Autorizar junto aos dados e entregar só os campos necessários | Nova sessão não recebe dados privados da conta anterior | T30 |
| [10 · DB](skills/kavri-enterprise-security/references/10-db.md) · PostgreSQL e Supabase | Inventariar tabelas, funções, papéis e canais | Aplicar RLS, restringir privilégios e revisar Storage e Realtime | Papéis reais operam no próprio escopo e não alteram o de outra empresa | T02 |
| [11 · EDGE](skills/kavri-enterprise-security/references/11-edge.md) · Infraestrutura e DNS | Inventariar domínios, certificados e responsáveis | Proteger origem, administração, TLS e autenticação de e-mail | Renovação ensaiada cobre os nomes previstos | T35 |
| [12 · FILE](skills/kavri-enterprise-security/references/12-file.md) · Arquivos e documentos | Definir formatos, classes e limites | Isolar conversão, aplicar quarentena e controlar a entrega | Arquivo inválido permanece bloqueado e leitura restrita exige vínculo atual | T14, T15, T22, T26 |

### Operação e governança

| Módulo | Definir | Implementar | Demonstrar | Contratos |
|---|---|---|---|---|
| [13 · OBS](skills/kavri-enterprise-security/references/13-obs.md) · Auditoria e Sentry | Separar diagnóstico, auditoria e métricas | Mascarar dados, restringir alterações e monitorar eventos | Conta da aplicação não edita, apaga nem trunca o histórico | T16 |
| [14 · DR](skills/kavri-enterprise-security/references/14-dr.md) · Continuidade e recuperação | Definir perda máxima de dados (RPO) e tempo de retorno (RTO) | Manter cópias independentes e restaurar em isolamento | Metas medidas e integridade confirmada incluindo arquivos e chaves | T28 |
| [15 · FIN](skills/kavri-enterprise-security/references/15-fin.md) · Integridade financeira | Modelar valores, estados e alçadas | Recalcular no servidor, deduplicar e conciliar | Interrupção seguida de retomada gera um único efeito contábil | T31 |
| [16 · IAM](skills/kavri-enterprise-security/references/16-iam.md) · Governança de acessos | Atribuir identidade individual e definir privilégios | Revisar mudanças de cargo, suporte temporário e desligamentos | Desligamento encerra acessos em todos os provedores | T36 |
| [17 · RISK](skills/kavri-enterprise-security/references/17-risk.md) · Arquitetura e riscos | Traçar fluxos e fronteiras de confiança | Classificar impacto e probabilidade, atribuir medidas e prazos | Revisão registra riscos residuais sem críticos abertos nem exceções vencidas | T37 |
| [18 · COST](skills/kavri-enterprise-security/references/18-cost.md) · Custos e disponibilidade | Definir unidade de consumo e teto por organização | Reservar orçamento, limitar filas e priorizar funções essenciais | Reservas simultâneas respeitam o teto | T32 |

[Índice dos 100 controles](skills/kavri-enterprise-security/checklists/index.md) · [Contratos em JSON](skills/kavri-enterprise-security/checklists/contracts.json) · [Matriz de regressão](examples/pentest-suite.md)

## CLI offline

A [CLI em Python](skills/kavri-enterprise-security/scripts/kavri.py) gera um plano e confere os registros da avaliação sem acessar a rede. Use Python 3.10 ou superior. Para consultar a documentação, não é preciso instalar Python.

### 1. Gerar o plano

Na raiz deste repositório, em Bash, ajuste o caminho do **projeto avaliado**. O exemplo usa o perfil K3 com aplicativo móvel. Guarde o diretório privado da avaliação fora do Git.

```bash
umask 077
projeto="/caminho/do/projeto"
revisao=$(git -C "$projeto" rev-parse HEAD)
cli="skills/kavri-enterprise-security/scripts/kavri.py"
pasta=$(mktemp -d)
mkdir "$pasta/evidencias"
printf 'Diretório da avaliação: %s\n' "$pasta"
python3 -I -B "$cli" plan --profile K3 --env ci --commit "$revisao" \
  --file "$pasta/avaliacao.json" --extra MOBILE
```

O plano começa com **90 controles pendentes**. O comando preserva um plano existente. Para uma nova revisão, crie outra avaliação.

### 2. Reunir as evidências

Execute os testes autorizados do produto em ambiente isolado, com dados fictícios, papéis equivalentes aos reais e casos permitidos e negados. Registre os resultados observados. Use a [política de evidências](skills/kavri-enterprise-security/policies/evidencias.md) para preencher o plano, os pareceres, os arquivos por controle e os respectivos hashes SHA-256.

Por exemplo, o controle **KAVRI-MOBILE-005** inclui o contrato **T29**. A equipe precisa demonstrar que um aparelho que volta a ficar online não republica um documento removido. O resultado observado deve remeter à execução correspondente.

### 3. Conferir o relatório

Na mesma sessão, mantenha o perfil, o ambiente, a revisão e os módulos do plano original.

```bash
python3 -I -B "$cli" check --profile K3 --env ci --commit "$revisao" \
  --file "$pasta/avaliacao.json" --extra MOBILE > "$pasta/relatorio.md"
```

O código de saída `0` indica consistência dos registros apresentados. Qualquer outro valor bloqueia a aprovação automática. Sem evidências, o resultado esperado é **Pendente**. Em CI, preserve o código de saída do comando. O relatório pode conter informações internas e deve permanecer restrito.

## Critérios de aceite

| Situação | Decisão esperada |
|---|---|
| Campo adicional ou identidade reservada no corpo de uma API de contrato fechado | Rejeitar com `400`. Em contrato legado explícito, descartar valores calculados pelo cliente e recalcular no servidor |
| Operação crítica repetida | Produzir um efeito. Retornar `409` por padrão ou o resultado original reautorizado, conforme o contrato. Corpo diferente com a mesma chave recebe `409` ou `422` |
| API privada sem sessão ou sem autorização | Exigir `401` sem sessão e `403` sem permissão, admitindo `404` para ocultar o objeto conforme o contrato |
| Operação de navegador com cookies e origem externa | Recusar com `403`. Validar integrações de serviço separadamente |
| Método indevido ou cota atingida | Exigir `405` com `Allow` ou `429` com `Retry-After`, respectivamente |
| Uso de papel privilegiado no banco | Conferir escopo no servidor e revisar separadamente caminhos com `service_role`, que pode ignorar RLS |
| Documento privado | Distinguir autorização para emitir a URL de autorização para ler o objeto. Para L4 ou revogação imediata, revalidar cada leitura por gateway autenticado |

A avaliação distingue `documentado`, `implementado`, `verificado`, `aprovado`, `pendente`, `falhou`, `excecao` e `na`. Uma exceção precisa de medida compensatória e decisão externa. Toda dispensa exige justificativa. A revisão de risco é obrigatória. Em K4 e K5, quando o controle se aplica, T25, T26, T28 e T36 exigem observação.

**Limite da avaliação.** A CLI não executa os testes da aplicação, autentica revisores ou comprova a veracidade de uma ata. Preserve a origem das evidências e faça revisão independente. Os perfis são convenções internas. A skill não concede certificação nem substitui avaliação jurídica ou de segurança profissional.

## Documentação e manutenção

| Recurso | Quando usar |
|---|---|
| [Checklist de adoção](docs/CHECKLIST.md) e [registro operacional](skills/kavri-enterprise-security/templates/operacao.md) | Inventariar ativos, tratamento de dados, riscos, incidentes e restaurações |
| [Política de privacidade](skills/kavri-enterprise-security/policies/privacidade.md) | Planejar atendimento ao titular e avaliar incidentes com dados pessoais |
| [Modelo de parecer](skills/kavri-enterprise-security/templates/relatorio.md) | Consolidar escopo, evidências, riscos residuais, responsáveis e prazos |
| [Mapa de referências](skills/kavri-enterprise-security/policies/referencias.md) | Relacionar módulos a OWASP, NIST, CIS, ISO e LGPD |
| [Histórico](CHANGELOG.md) e [contribuições](CONTRIBUTING.md) | Revisar mudanças e propor melhorias |
| [Política de segurança](SECURITY.md) | Comunicar problemas da skill por canal privado |

## Perguntas frequentes

**Funciona sem Supabase?** Sim. A equipe deve demonstrar isolamento equivalente na tecnologia usada, incluindo leituras, escritas, arquivos e tarefas em segundo plano.

**Os 37 contratos cobrem todos os 100 controles?** Cada contrato especifica uma observação vinculada a um controle. Outros requisitos, como revisão de fornecedores e autorização humana, exigem registros próprios. Consulte a evidência mínima em cada módulo.

**Posso usar comercialmente?** Sim, sob a [licença MIT](LICENSE), preservando o aviso de direitos autorais e a licença. A licença não concede direitos sobre a marca Kavri. A infraestrutura e os serviços escolhidos podem ter custos próprios.

**Em que idioma está a skill?** O coordenador usa inglês com descrição bilíngue. As tabelas, políticas e instruções de adoção estão em português. O agente pode apresentar o parecer no idioma solicitado.
