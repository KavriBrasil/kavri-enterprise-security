# 09 · Next.js e fronteiras de execução

**Responsável sugerido** — Equipe Next.js

**Referência temática** — ASVS V3, V4, V8, V13

Identifique a versão instalada, runtime, roteador e modos de renderização. Registre regras por rota e verifique a documentação correspondente antes de alterar configuração.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-NEXT-001 | Acesso a dados | Centralize autorização em camada de dados exclusiva do servidor. Server Components entregam somente DTOs mínimos aos Client Components. Não serialize entidades inteiras em props ou payloads de navegação. | Contrato de dados renderizados por papel exclui colunas privadas. |
| KAVRI-NEXT-002 | Ações | Trate Server Actions e Route Handlers como entradas públicas. Execute autenticação, autorização, validação e controle de origem dentro da operação. Middleware ou proxy só antecipam verificações. | Matriz da mesma regra em cada ponto de entrada e autorização próxima da gravação. |
| KAVRI-NEXT-003 | Cache | Escolha explicitamente renderização e cache por rota. Não compartilhe estado privado entre requisições. Invalide tags e rotas ao mudar acesso ou retirar publicação, incluindo CDN. | Duas sessões sintéticas e uma retirada de publicação mostram versões corretas. |
| KAVRI-NEXT-004 | Ambiente | Reserve NEXT_PUBLIC_ a valores públicos. Impeça imports privados no cliente. Separe chaves de preview, proteja prévias e remova detalhes internos de falhas em produção. | Inventário de variáveis por classe, sem valores, e build inspecionado. |
| KAVRI-NEXT-005 | Manutenção | Monitore avisos do framework e dependências de renderização, aplique correções e valide build, navegação, CSP, autenticação e restauração da versão anterior. | Registro de versão, compatibilidade e aprovação do build. |
