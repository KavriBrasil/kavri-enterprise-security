# 07 · Android, iOS e trabalho offline

**Responsável sugerido** — Engenharia mobile

**Referência temática** — MASVS STORAGE, AUTH, PLATFORM, NETWORK, PRIVACY

Modele perda do aparelho, troca de conta, uso sem rede e restauração. O servidor decide autorização mesmo quando o dispositivo oferece biometria.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-MOBILE-001 | Dados locais | Proteja chaves pelo Android Keystore ou iOS Keychain com política de acesso apropriada. Cifre documentos privados offline, isole contas, expire temporários e exclua arquivos sensíveis dos backups automáticos. | Inventário do armazenamento após troca de usuário e restauração em aparelho de teste. |
| KAVRI-MOBILE-002 | Acesso local | Ofereça biometria do sistema para abrir conteúdo privado com alternativa segura. Limite tempo offline por sensibilidade. No logout limpe sessões, caches e chaves de acesso, respeitando originais explicitamente guardados pelo titular. | Ensaio com duas contas separa originais, rascunhos e dados revogados. |
| KAVRI-MOBILE-003 | Interface | Solicite permissões sob demanda. Oculte conteúdo sensível em notificações e telas recentes, limite área de transferência e controle compartilhamento por URI temporária. | Capturas sintéticas sem conteúdo privado e recusa de permissão tratada. |
| KAVRI-MOBILE-004 | Integração | Use links verificados com destinos fechados. WebViews restringem navegação, scripts, acesso a arquivos e pontes nativas. Valide TLS e reautorize ações abertas por link. | Matriz por plataforma demonstra destino autorizado e confirmação da ação. |
| KAVRI-MOBILE-005 | Sincronização | Vincule fila a conta e versão do documento. Revalide sessão, vínculo e permissão ao reconectar. Resolva conflitos sem publicação automática ou ressurreição de exclusões. | Dois aparelhos fictícios preservam versões divergentes e respeitam exclusão. |
| KAVRI-MOBILE-006 | Distribuição | Proteja assinatura, separe builds de depuração, distribua por canal oficial e planeje atualização mínima segura com recuperação de dados e comunicação. | Origem e assinatura do build verificadas e migração local ensaiada. |
