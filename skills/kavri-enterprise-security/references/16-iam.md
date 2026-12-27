# 16 · Governança de pessoas e privilégios

**Responsável sugerido** — Gestão de acessos

**Referência temática** — CIS 5–6 e CSF PR.AA

Mantenha uma identidade por pessoa e por serviço. Diferencie administrador da plataforma, suporte, operador de tenant e titular do documento.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-IAM-001 | Admissão | Atribua menor privilégio com autorização do gestor, escopo, justificativa e vencimento de terceiros. Proíba contas compartilhadas e exija MFA para acesso privilegiado. | Registro de concessão com identidade individual, recursos e prazo. |
| KAVRI-IAM-002 | Movimentação | Revise funções incompatíveis, retire acessos anteriores ao trocar papel e recertifique permissões periodicamente com donos dos recursos. | Comparação antes e depois da mudança e decisões da revisão. |
| KAVRI-IAM-003 | Suporte | Eleve privilégios por tempo limitado com aprovação independente, escopo de tenant, ticket, aviso quando cabível e trilha de ações. Restrinja exportação por padrão. | Ticket sintético expira e encerra acessos derivados. |
| KAVRI-IAM-004 | Desligamento | Revogue sessões, chaves, grupos, dispositivos e conectores. Transfira propriedade, revise credenciais delegadas e confirme encerramento em todos os provedores. | Lista de desligamento conciliada com sistemas de destino. |
| KAVRI-IAM-005 | Emergência | Proteja acesso emergencial independente do login comum, controle custódia, gere alertas imediatos, revise cada uso e renove credenciais após exercício. | Ata de simulação registra ativação, alerta, encerramento e revisão independente. |
