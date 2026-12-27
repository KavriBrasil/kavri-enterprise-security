# Changelog

## 2.0.0 — 2026-12-27
- Skill reestruturada em sistema de controles: perfis de risco
  K1–K5, 18 módulos por superfície (identidade, IA/agentes, supply
  chain, incidentes, API, privacidade, mobile, web, Next.js, banco,
  edge, arquivos, observabilidade, recuperação, financeiro, IAM,
  risco, custo), 100 controles numerados com evidência mínima e
  37 contratos de teste ligados aos IDs.
- Políticas de evidência/privacidade/referências, templates de
  operação e relatório, classes de informação L0–L4.
- CLI offline `scripts/kavri.py` (Python 3.10+, sem rede) para gerar
  o plano de auditoria por perfil e validar registros de evidência.
- Instalação passa a exigir a pasta inteira da skill, não só o
  `SKILL.md`.

## 1.0.0 — 2026-12-26
- Primeira versão pública: skill Zero Trust multi-tenant (defesa
  HTTP/replay/console, RLS forçado, cofre AES-256-GCM, audit log com
  cadeia de hash, exportação/anonimização LGPD, cabeçalhos e suíte
  obrigatória de testes de intrusão).
- Tutoriais de instalação: Claude Code, Codex, Gemini CLI, Cursor,
  Copilot, AGENTS.md e chat genérico.
