# 11 · Infraestrutura, DNS, redes e e-mail

**Responsável sugerido** — Infraestrutura

**Referência temática** — CIS 4, 9, 12 e CSF PR.IR

Registre somente ativos autorizados a partir do inventário interno. Diferencie serviço público, preview e serviço interno. O endereço de um painel nunca concede acesso.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-EDGE-001 | Domínios | Registre titular, responsável, renovação, contatos redundantes e bloqueio de transferência. Exija MFA no registrador e DNS, audite alterações e revise serviços abandonados. | Calendário de renovação, responsáveis e trilha de mudança aprovada. |
| KAVRI-EDGE-002 | DNS e TLS | Avalie DNSSEC com cadeia validada, CAA compatível com emissores e renovação monitorada. Redirecione para HTTPS e expanda HSTS gradualmente, sem preload ou subdomínios antes de validar cobertura. | Registro de renovação ensaiada e cobertura por nome antes de ampliar HSTS. |
| KAVRI-EDGE-003 | Rede | Restrinja entrada por firewall, proteja origem atrás da borda e use acesso privado autenticado para administração. Em VPS de bots prefira túnel autenticado sem entrada pública. Isole homologação e produção. | Diagrama aprovado de fluxos, identidade e regras efetivas por ambiente. |
| KAVRI-EDGE-004 | Disponibilidade | Aplique proteção contra indisponibilidade, limites de tráfego e automação compatíveis com acessibilidade. Restrinja confiança em cabeçalhos ao proxy de origem comprovada. | Métricas de capacidade, continuidade e política documentada para falha da borda. |
| KAVRI-EDGE-005 | E-mail e retirada | Inventarie remetentes, alinhe SPF e DKIM e avance DMARC após revisar relatórios. Ao retirar serviço remova apontamentos e vínculos, revogue credenciais e só então libere recursos. | Relatório de entrega autenticada e ata de desativação sem dependência residual. |
