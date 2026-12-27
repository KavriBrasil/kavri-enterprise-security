# 08 · Front-end, conteúdo e navegação

**Responsável sugerido** — Engenharia web

**Referência temática** — ASVS V1 e V3

Separe páginas públicas, privadas e prévias. Para cada dado identifique o contexto de saída e a política de cache do navegador, service worker e CDN.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-WEB-001 | Renderização | Codifique por contexto, prefira APIs de texto e sanitize HTML ou Markdown com biblioteca mantida e elementos permitidos. Restrinja esquemas de URLs e incorporação externa. | Renderização de conteúdo sintético permanece inerte nos contextos suportados. |
| KAVRI-WEB-002 | Cabeçalhos | Inicie CSP em relatório, reduza origens, adote nonce por resposta quando dinâmico e avance para aplicação após teste. Use frame-ancestors, X-Frame-Options DENY quando compatível, nosniff e Referrer-Policy strict-origin-when-cross-origin ou mais restritiva. | Cabeçalhos efetivos em páginas e erros, sem violações legítimas pendentes no modo aplicado. |
| KAVRI-WEB-003 | Terceiros | Inventarie scripts, finalidade, origem e atualizações. Remova scripts desnecessários, use integridade de subrecursos quando compatível e condicione analytics à política de privacidade. | Lista aprovada coincide com recursos carregados antes e depois da escolha do usuário. |
| KAVRI-WEB-004 | Persistência | Mantenha credenciais fora de URLs, analytics e armazenamento web persistente sempre que possível. Use no-store em respostas sensíveis e descarte estado de conta no logout inclusive caches offline. | Troca de usuário e navegação de volta não recuperam a sessão anterior. |
| KAVRI-WEB-005 | Erros e build | Separe módulos públicos e privados. Inspecione artefatos cliente e mapas de origem. Mostre mensagem genérica e código de correlação sem pilha, caminho interno ou segredo. | Build de teste mantém marcador privado fora do cliente e erros públicos omitem detalhes internos. |
