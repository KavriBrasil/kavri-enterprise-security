# 13 · Auditoria, alertas e Sentry

**Responsável sugerido** — Operações

**Referência temática** — ASVS V16 e CSF DE

Diferencie registros de auditoria, diagnóstico e métricas. Cada destino tem acesso e prazo próprios. Auditar uma recusa não deve revelar o conteúdo recusado.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-OBS-001 | Telemetria | Use lista de campos permitidos antes do envio. Remova senhas, cookies, tokens, URLs assinadas, CPF, texto clínico, anexos e payloads brutos de eventos, breadcrumbs e traces. Desative replay por padrão e valide mascaramento antes de habilitar. | Eventos fictícios inspecionados no destino sem marcadores privados nem corpo original. |
| KAVRI-OBS-002 | Auditoria | Grave em audit_logs apenas ator e tenant opacos, ação, horário UTC, resultado, correlação e referência de integridade. Minimize IP conforme finalidade. Restrinja INSERT, revogue UPDATE, DELETE e TRUNCATE, acrescente gatilho contra edição. | Conta da aplicação registra eventos autorizados sem permissão de alterar histórico. |
| KAVRI-OBS-003 | Integridade | Serialize gravações por cadeia, use representação canônica e hash SHA-256 com anterior. Ancore resumos fora do banco em K4/K5. A cadeia auxilia detecção, administradores privilegiados ainda exigem supervisão. | Conferência periódica com âncora independente e escritores concorrentes sem bifurcação. |
| KAVRI-OBS-004 | Detecção | Alerte por gravidade sobre mudança administrativa, exportações, falhas de autorização e indisponibilidade. Defina responsável, janela, limiar, escalonamento e limite de ingestão. Saúde pública informa só estado básico. | Alerta sintético chega ao responsável, agrupa duplicações e endpoint de saúde omite versões. |
| KAVRI-OBS-005 | Retenção | Restrinja acesso ao Sentry e logs por equipe com MFA. Registre consultas privilegiadas, aplique descarte programado e preserve evidência legal separada. | Revisão de acessos e confirmação de expurgo sintético no prazo. |
