# 03 · Cadeia de desenvolvimento e entrega

**Responsável sugerido** — Engenharia de plataforma

**Referência temática** — SSDF PS.1–PS.3, PW.4, RV.1

Vincule commit revisado, build e artefato publicado. Mantenha o caminho de reversão no mesmo processo de revisão da entrega.

| ID | Controle | Requisito | Evidência mínima |
|---|---|---|---|
| KAVRI-SUPPLY-001 | Revisão | Proteja a principal com PR, verificações obrigatórias, aprovação independente e CODEOWNERS de autenticação, migrações, workflows e regras da skill. Restrinja exceções administrativas. | Exportação das regras ativas e PR de referência com revisão de responsável válido. |
| KAVRI-SUPPLY-002 | Dependências | Fixe versões e lockfile, registre origem e integridade, use instalação reproduzível e atualizações revisadas via Dependabot ou equivalente. Defina prazo e dono por severidade. | Build limpo reproduz dependências, alerta possui responsável e vencimento. |
| KAVRI-SUPPLY-003 | Análise | Execute detecção de segredos, análise estática e de dependências em alterações. Bloqueie riscos críticos pendentes. Ao confirmar segredo exposto revogue na origem e trate como incidente. | Resultados sanitizados dos três controles, política de bloqueio e registro de rotação. |
| KAVRI-SUPPLY-004 | CI isolada | Conceda leitura mínima ao token, fixe Actions externas por SHA completo, não entregue segredos ou executor persistente a PRs não confiáveis. Separe revisão de deploy e prefira identidade federada curta. | Mapa de permissões por job e log de PR sem acesso a ambientes protegidos. |
| KAVRI-SUPPLY-005 | Proveniência | Gere SBOM em SPDX ou CycloneDX por build, vincule ao digest do artefato, commit e executor. Confira a atestação antes de promover o mesmo artefato. | Inventário e comprovante de origem referem o mesmo digest da implantação. |
| KAVRI-SUPPLY-006 | Publicação | Separe desenvolvimento, preview e produção com chaves distintas. Exija aprovação para produção e ensaie regressão do aplicativo com migrações compatíveis e plano de restauração. | Reversão ensaiada, versão anterior íntegra e dados reconciliados. |
