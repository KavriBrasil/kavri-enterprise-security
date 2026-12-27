# 15 · Integridade financeira e regras de negócio

**Responsável sugerido** — Engenharia e controladoria

**Referência temática** — ASVS V2 e API6

Modele estados e transições antes da interface. Exemplo de venda com captura única segue de criada para autorizada e liquidada. Cancelamento antes da liquidação e estorno depois seguem políticas distintas.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-FIN-001 | Valores | Use decimal fixo ou unidades mínimas por moeda. Recalcule totais, saldo, desconto, impostos e status exclusivamente no servidor com política versionada de arredondamento. | Casos de borda contábeis reconcilam itens, total e moeda. |
| KAVRI-FIN-002 | Estados | Declare origem, destino, ator e pré-condições. Verifique a versão e o estado na transação, imponha limites e dupla aprovação independente conforme a alçada. | Tabela de transições permitidas e recusadas inclusive em disputa concorrente. |
| KAVRI-FIN-003 | Livro de movimentos | Preserve lançamentos imutáveis, contrapartidas e referência ao documento. Faça correções compensatórias e controle estornos parciais acumulados. | Soma por moeda e período confere e estornos não excedem a liquidação. |
| KAVRI-FIN-004 | Processamento | Vincule intenção idempotente ao efeito. Grave evento de saída na transação, deduplique consumo e reconcilie com o provedor antes de repetir operação incerta. | Interrupção simulada entre confirmação e resposta termina com um único efeito contábil. |
| KAVRI-FIN-005 | Conciliação | Compare periodicamente provedor, livro e extrato. Isole diferenças, registre resolução e peça aprovação independente de ajustes materiais. | Fechamento sintético identifica diferença, responsável e ajuste auditado. |
