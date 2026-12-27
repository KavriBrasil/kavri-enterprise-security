# Checklist de auditoria — Kavri Enterprise Security

Use antes de declarar qualquer sistema "seguro". Marque só o que foi
**provado por teste**, não o que foi lido no código.

> Na 2.0.0 este checklist rápido convive com o sistema formal da
> skill: perfis K1–K5, 100 controles numerados em
> `skills/kavri-enterprise-security/references/` e 37 contratos em
> `checklists/contracts.json`. Para auditoria de verdade, use o
> perfil e os módulos da skill; este arquivo é o resumo de bolso.

## Identidade e isolamento
- [ ] RLS habilitado e forçado em todas as tabelas
- [ ] Papel `anon` bloqueado em tabelas privadas
- [ ] Tenant A não lê/escreve nada do Tenant B (teste com papéis reais)
- [ ] Caminhos com chave privilegiada (`service_role`) travam tenant no código
- [ ] RBAC aplicado no servidor, não só escondendo botão
- [ ] `tenant_id`/`role` nunca lidos do body/query

## Mutations
- [ ] Idempotency-Key em operação crítica/financeira/destrutiva; replay → 409
- [ ] Validação estrita no servidor; campo extra → 400
- [ ] Totais/impostos/saldos recalculados no servidor
- [ ] Origin/Sec-Fetch-Site validados em POST/PUT/PATCH/DELETE → 403 externo
- [ ] Método não declarado → 405
- [ ] Rate limit login/MFA/PIN/tokens/mutations → 429, IP de fonte confiável, armazenamento compartilhado

## Segredos, cofre e auditoria
- [ ] Dados sensíveis cifrados AES-256-GCM, chave fora do banco, versão/rotação
- [ ] Tokens externos só como hash SHA-256, exibidos uma vez, com escopo/expiração/revogação
- [ ] Audit log append-only com cadeia de hash (autor, ação, IP, hora, hash do registro)
- [ ] Buckets privados; download só via URL assinada curta após RBAC+tenant
- [ ] Reautenticação de uso único para ação destrutiva/exportação sensível

## LGPD
- [ ] Exportação completa do tenant em .zip + manifesto-sha256.json (admin + PIN)
- [ ] Anonimização/exclusão auditada, dupla confirmação, travas de retenção legal nomeadas

## Borda e observabilidade
- [ ] CSP (relatório primeiro), HSTS, nosniff, X-Frame-Options DENY, Referrer-Policy
- [ ] Logs sem senha/token/CPF completo/payload bruto
- [ ] /api/health sem versão de framework/infra
- [ ] MFA em toda conta que faz deploy ou lê produção
- [ ] Backup cifrado, fora do provedor principal, restauração testada

## Prova
- [ ] Suíte de intrusão verde em CI (ver examples/pentest-suite.md)
- [ ] Risco residual relatado: o que é imposto, o que é só detectado, exceções e motivos
