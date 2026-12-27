# Roteiro da atualização 2.0

Os oito ciclos organizam as entregas deste pacote. Ao adotar a skill em um produto, abra uma avaliação própria. Marque o ciclo do produto somente com evidência específica da sua versão.

| Ciclo | Entrega na skill | Saída exigida no projeto adotante |
|---|---|---|
| 1 · Consistência e instalação | Pacote autocontido, índice, perfis, contratos e migração | Cópia íntegra, perfil, inventário e lacunas registrados |
| 2 · Identidade e APIs | AUTH, API, IAM, FIN | Papéis, sessões, escopo e operações críticas validados |
| 3 · Agentes e desenvolvimento | AI, SUPPLY | Ferramentas limitadas, alterações revisadas e artefato rastreável |
| 4 · Infraestrutura e entrega | EDGE, COST, SUPPLY | Domínios, cotas, ambientes e autorização de deploy comprovados |
| 5 · Dados e documentos | PRIV, FILE | Ciclo de vida, exportações, descarte e acesso aos arquivos demonstrados |
| 6 · Tecnologias | MOBILE, WEB, NEXT, DB | Isolamento, sincronização, saída e cache verificados na stack aplicável |
| 7 · Operação | OBS, IR, DR | Alertas, decisões de incidente e restauração com metas medidas |
| 8 · Governança e evidência | RISK, CLI, matriz, testes e parecer | Riscos e dispensas revisados, relatório por commit e reavaliação agendada |

A análise RISK começa no primeiro ciclo e se repete no último. A numeração é de entrega do pacote. Na aplicação, proteja o banco e a autorização antes de disponibilizar qualquer operação.

## Migração e reversão

1. Preserve a versão anterior e eventuais adaptações locais fora do diretório de descoberta de skills. A base da atualização é [1.0.0](https://github.com/KavriBrasil/kavri-enterprise-security/tree/46cf84e003cfce36f06c7246264f9e57a0745c9d).
2. Instale a nova pasta completa sem sobrepor arquivos antigos. Troque regras que incorporavam apenas SKILL.md por referências ao pacote.
3. Compare T01–T24 com a implementação. T03 admite a política documentada da rota. T06 só se aplica a legado. T07 rejeita campos reservados. T14 verifica emissão e T26 cobre leitura revalidada. T17 exige alçada e reautenticação conforme o risco.
4. Refaça o inventário e gere uma avaliação nova. A CLI não importa aprovações anteriores.
5. Se precisar reverter, retire a pasta nova da descoberta e restaure a cópia anterior e seus ponteiros. Preserve evidências e reavalie os controles removidos. Essa troca não desfaz alterações de código, banco ou infraestrutura do produto.
