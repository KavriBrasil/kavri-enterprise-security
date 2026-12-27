# 17 · Arquitetura, ameaças e riscos

**Responsável sugerido** — Arquitetura e produto

**Referência temática** — CSF GV, ID.RA e SSDF PW.1

Antes do código, desenhe os fluxos e identifique o efeito indesejado em termos do negócio. Registre premissas e incertezas. Use templates/operacao.md.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-RISK-001 | Inventário | Liste ativos, dados L0–L4, ambientes, papéis, interfaces, terceiros, tarefas assíncronas, retenção e responsáveis. Registre nomes de segredos sem valores. | Cada ativo tem proprietário, classe, finalidade e destino. |
| KAVRI-RISK-002 | Fronteiras | Trace entrada, decisão de autorização, armazenamento, compartilhamento e descarte. Assinale a identidade usada em cada fronteira e onde a confiança muda. | Diagrama revisado inclui dispositivos, caches, integrações, backups e suporte. |
| KAVRI-RISK-003 | Prioridade | Classifique impacto e probabilidade de 1 a 3 com justificativa. Produto 1–2 baixo, 3–4 moderado, 6 alto e 9 crítico. Eleve impacto se houver dano relevante a pessoas. Não reduza risco por controle sem prova. | Registro antes e depois com justificativa, incerteza e ID de controle associado. |
| KAVRI-RISK-004 | Tratamento | Escolha eliminar, mitigar, transferir ou aceitar com responsável, data, medida compensatória e aprovação independente. Bloqueie risco crítico aberto e reavalie exceções vencidas. | Decisão registrada com prazo, revisor, efeito residual e próxima revisão. |
| KAVRI-RISK-005 | Mudança | Revise perfil e controles ao mudar dados, integração, privilégio, dependência ou ambiente. Registre escopo não avaliado e reexecute verificações afetadas. | Diferença entre versões identifica controles reabertos e novas evidências. |
