# 01 · Identidade, autenticação e sessões

**Responsável sugerido** — Identidade

**Referência temática** — ASVS V6–V10

Escolha a autoridade de identidade e mantenha uma matriz de ações por papel. Separe login, recuperação e autorização de uma operação. Uma sessão válida ainda exige vínculo atual com o recurso.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-AUTH-001 | Login e MFA | Exija MFA de administradores do produto e de quem publica ou lê produção. Prefira passkeys com verificação do usuário. Bloqueie senhas comprometidas sem transmiti-las em claro. Use provedor mantido ou Argon2id para senhas locais. | Registro sanitizado de inscrição, segundo fator exigido e recuperação sem redução de garantia. |
| KAVRI-AUTH-002 | Federação | No OAuth/OIDC use biblioteca mantida, Authorization Code com PKCE, state e nonce quando cabíveis, retorno exato, emissor, audiência e expiração verificados. Vincule por emissor e subject. Confirme mudanças de vínculo com autenticação recente. | Matriz por provedor incluindo Google, vinculação e cancelamento sem fusão automática por e-mail. |
| KAVRI-AUTH-003 | Sessões | Para cookies de sessão use Secure, HttpOnly, SameSite=Lax ou Strict quando compatível e escopo mínimo. Rotacione ao entrar e elevar privilégio. Defina expiração absoluta e ociosa. Liste dispositivos e permita encerramento remoto. | Linha do tempo de login, rotação, inatividade, encerramento e limite máximo de validade residual. |
| KAVRI-AUTH-004 | Recuperação | Use respostas neutras, códigos temporários de uso único, limites de tentativas e confirmação adicional para troca de e-mail ou MFA. Avise pelos canais anteriores. Revogue sessões afetadas após redefinição e mostre histórico de acesso. | Ensaio com contas fictícias comprova notificação, expiração e encerramento nos dispositivos. |
| KAVRI-AUTH-005 | Autorização atual | Negue por padrão. Revalide papel, empresa, ação e recurso no servidor. Em APIs privadas sem sessão retorne 401, sem permissão 403 ou 404 se o contrato ocultar o objeto. Revalide antes do efeito e em tarefas adiadas. | Tabela de resultados por operação e papel com casos permitidos e negados, inclusive após desligamento. |
| KAVRI-AUTH-006 | Reautenticação | Para exportar, excluir, abrir cofre ou alterar admin exija prova recente, curta, de uso único e vinculada a usuário, tenant, ação e objeto. K4/K5 e elevação exigem MFA. PIN local só como complemento limitado, com hash de senha, bloqueio e auditoria. | Registro de consumo único, expiração, vínculo e segundo fator quando obrigatório. |
