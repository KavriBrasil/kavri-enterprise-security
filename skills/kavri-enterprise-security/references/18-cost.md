# 18 · Custos, capacidade e disponibilidade

**Responsável sugerido** — Plataforma e finanças

**Referência temática** — API4 e CSF PR.IR

Defina a unidade cobrada e reserve orçamento antes de iniciar tarefas dispendiosas. Libere a reserva uma única vez e reconcilie o consumo real.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-COST-001 | Orçamento | Distribua limites diários e mensais por organização, usuário e serviço para SMS, e-mail, IA, imagens, PDFs e armazenamento. Separe teto financeiro de limite técnico. | Tabela de custo unitário e cotas coerente com o orçamento aprovado. |
| KAVRI-COST-002 | Contadores | Use reserva atômica compartilhada e deduplicada, libere saldo não usado após fechamento e reconcilie custos tardios. Defina comportamento durante indisponibilidade do contador. | Duas tarefas simultâneas respeitam saldo e uma repetição não consome duas reservas. |
| KAVRI-COST-003 | Filas | Estabeleça concorrência, duração, tamanho e tentativas limitadas com espera progressiva. Isole filas por prioridade e encaminhe falhas persistentes para revisão. | Fila sintética estabiliza sem repetição infinita ou bloqueio entre tenants. |
| KAVRI-COST-004 | Degradação | Pause geração opcional e integrações caras ao chegar ao teto. Preserve autenticação, privacidade e dados existentes com capacidade reservada e alternativa de leitura segura. | Simulação de teto mantém funções essenciais e comunica indisponibilidade. |
| KAVRI-COST-005 | Alertas | Defina limiares, projeção, responsável e canal alternativo. Compare métricas internas à fatura e documente retomada autorizada sem disparar toda a fila. | Alerta de exercício, conciliação e retomada gradual com custos medidos. |
