# 12 · Arquivos, documentos e downloads

**Responsável sugerido** — Equipe de documentos

**Referência temática** — ASVS V5 e V14

O original entra em quarentena. Apenas derivados aprovados avançam para uso. Aplique os mesmos controles a miniaturas, textos extraídos e pré-visualizações.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-FILE-001 | Entrada | Autorize por escopo, use identificador gerado e valide tamanho, extensão, tipo real e estrutura com analisador mantido. Aceite somente formatos previstos e imponha cotas. | Conjunto fictício classificado por tipo e tamanho, com recusa antes da publicação. |
| KAVRI-FILE-002 | Quarentena | Mantenha originais privados e isolados até validação antimalware. Falha do verificador mantém o item em quarentena. Não envie documentos privados para serviços não aprovados. | Transições de estado registradas e indisponibilidade simulada sem liberação. |
| KAVRI-FILE-003 | Processamento | Isole conversores sem rede e privilégios, limite CPU, memória, tempo, páginas, recursão e expansão total. Restrinja conteúdo incorporado e remova metadados dispensáveis dos derivados. | Orçamento respeitado em documentos sintéticos e arquivos intermediários removidos mesmo após erro. |
| KAVRI-FILE-004 | Entrega | Buckets de documentos são privados. Autorize emissão por tenant, papel e objeto. URL assinada curta é credencial transferível até expirar. Para L4 ou revogação imediata use gateway autenticado que revalida cada leitura sem expor URL direta. No Supabase não presuma revogação individual. | Emissão restrita, acesso direto privado negado, expiração observada e perda de vínculo interrompe gateway. |
| KAVRI-FILE-005 | Ciclo de vida | Use disposição de conteúdo segura, nosniff, cache privado adequado, registro de leitura sem URL e limpeza por prazo. Publique apenas cópia selecionada e aprovada com aviso de visibilidade e mecanismo de retirada. | Rastreio do original aos derivados, remoção das cópias controladas e expiração confirmada. |
