# 05 · APIs, integrações e operações HTTP

**Responsável sugerido** — Equipe de serviços

**Referência temática** — ASVS V2, V4 e API1–API10

Documente os contratos antes de mudar clientes. Separe rotas de navegador com cookies, chamadas de serviço e webhooks. Aplique o contrato inclusive a tarefas internas.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-API-001 | Inventário | Liste versão, dono, esquema de entrada e saída, identidade, efeitos, limites e data de retirada em OpenAPI ou equivalente. Remova rotas antigas somente após migração monitorada. | Comparação entre inventário e rotas publicadas com consumidores identificados. |
| KAVRI-API-002 | Contrato fechado | Valide corpo, caminho, cabeçalhos relevantes e query no servidor com Zod estrito ou equivalente. Rejeite campos extras, parâmetros escalares repetidos e URLs malformadas com 400. Tenant e papel vêm do vínculo verificado. Campo calculado em contrato legado declarado é descartado e recalculado. | Contratos novos recusam campos reservados e legados produzem o mesmo resultado canônico. |
| KAVRI-API-003 | Autorização por objeto | Confira empresa, ação e propriedades permitidas em leituras, escritas, listas, exportações e resolvers. Use consultas parametrizadas e lista fechada de colunas para ordenação. A referência na URL apenas localiza o recurso. | Respostas mínimas por papel e consulta com parâmetros separados do texto SQL. |
| KAVRI-API-004 | Navegador | Em mutações com cookies exija Origin exata, valide Sec-Fetch-Site e token CSRF conforme arquitetura. Recuse origem ausente ou externa com 403 nessas rotas. CORS com credenciais usa origens exatas e Vary Origin. Preserve OPTIONS e HEAD legítimos. Métodos indevidos recebem 405 e Allow. | Tabela por método e origem inclui preflight legítimo e nenhum efeito em leitura. |
| KAVRI-API-005 | Idempotência | Exija X-Idempotency-Key de alta entropia por intenção crítica. Restrição única por tenant, usuário, operação e chave, hash do corpo canônico e transação atômica. Registre validade e estado em andamento. Repetição idêntica recebe 409 por padrão ou resultado original se o contrato assim definir e reautorizar. Corpo diferente recebe 409 ou 422. | Duas entregas concorrentes geram um efeito, inclusive na recuperação após interrupção. |
| KAVRI-API-006 | Limitação | Aplique cotas compartilhadas por usuário, tenant e IP de proxy confiável em login, MFA, PIN, tokens e mutações. Confie no IP da borda só com origem restrita. Retorne 429 com Retry-After e agregue auditoria de recusas. | Contadores consistentes em duas instâncias, origem do IP documentada e registro limitado. |
| KAVRI-API-007 | Integrações | Use identidade de serviço limitada, TLS verificado, assinatura oficial de webhooks sobre bytes originais, janela temporal e deduplicação persistente por evento. Valide resposta externa e limite destino, protocolo, endereço resolvido e redirecionamentos por política de saída. | Evento sintético aceito uma vez, política de destinos aplicada em cada etapa e timeout registrado. |
| KAVRI-API-008 | Recursos | Defina limites de corpo, resposta, paginação, duração e concorrência. Em GraphQL limite profundidade, custo, lotes e autorização por campo com orçamento global. | Contrato publica limites e carga sintética respeita o orçamento sem resposta parcial indevida. |
| KAVRI-API-009 | Credenciais | Tokens opacos aleatórios de alta entropia emitidos pela aplicação aparecem uma vez. Guarde hash SHA-256, compare em tempo constante e controle escopo, expiração e revogação. Credenciais que precisam ser recuperadas usam cofre. | Relatório contém só identificadores e comprova revogação e expiração. |
