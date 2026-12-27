# 🛡️ Kavri Enterprise Security 2.0

**Por [Marcos Gabriel](https://instagram.com/kavribrasil) · [Kavri](https://kavri.site)** · [English](README.en.md) · [Licença MIT](LICENSE)

Padrão de engenharia defensiva para agentes de IA. A skill orienta o agente a identificar o que o projeto precisa proteger, implementar controles por fase e entregar um parecer com evidências e limitações.

**18 módulos · 100 controles · 5 perfis · 37 contratos de verificação · 8 ciclos**

[Instalar](docs/INSTALACAO.md) · [Ler a skill](skills/kavri-enterprise-security/SKILL.md) · [Explorar controles](skills/kavri-enterprise-security/checklists/index.md) · [Migrar da 1.0](docs/ROADMAP.md)

## Primeiro uso

Instale a pasta inteira e peça ao agente:

> Aplique kavri-enterprise-security em modo de análise. Mostre o inventário, as fronteiras de confiança, o perfil, os módulos selecionados, as lacunas por ID e a evidência necessária. Preserve os dados privados. Mantenha os itens sem prova como pendentes.

Em modo de implementação, autorize o escopo das mudanças. Peça que o agente preserve as funções existentes, verifique as operações permitidas e negadas e registre como reverter cada fase.

## O que entra na avaliação

| Área | Módulos | Decisão prática |
|---|---|---|
| Acesso | AUTH, IAM, API | Quem pode executar a operação sobre aquele recurso agora? |
| Dados | DB, PRIV, FILE | Como isolar uma empresa, entregar documentos e respeitar a retenção? |
| Produto | WEB, NEXT, MOBILE | O que permanece no navegador, cache ou aparelho após trocar de conta? |
| Automação | AI, SUPPLY, RISK | Quem autorizou a ferramenta, a mudança e o artefato entregue? |
| Operação | EDGE, OBS, COST | Como controlar exposição, telemetria e consumo de recursos? |
| Continuidade | IR, DR, FIN | Como recuperar o serviço e reconciliar os efeitos sem duplicidade? |

Next.js e Supabase são a stack de referência. Outras tecnologias exigem evidências equivalentes. O servidor valida identidade, escopo, permissões e resultados. O navegador e o modelo de IA nunca determinam sozinhos a autorização.

## Como verificar a distribuição

Na raiz deste repositório, com Python 3.10 ou superior, execute:

```bash
python3 -I -B -m unittest discover -s tests -v
python3 -I -B tools/package.py
```

O primeiro comando verifica a distribuição e o validador com dados sintéticos. O segundo gera um ZIP instalável determinístico e seu SHA-256. O uso da documentação dispensa Python.

## Como verificar um produto

Use os [perfis K1–K5](skills/kavri-enterprise-security/profiles/README.md), o [checklist](docs/CHECKLIST.md) e a [matriz](examples/pentest-suite.md). A [CLI offline](skills/kavri-enterprise-security/policies/evidencias.md) gera o plano e confere os arquivos fornecidos pela equipe. Os testes do aplicativo, regras de acesso do provedor e decisões humanas precisam de validação independente.

O pacote não certifica conformidade, não instala controles automaticamente nos produtos e não substitui revisão especializada ou jurídica. Consulte o [mapa de referências](skills/kavri-enterprise-security/policies/referencias.md), a [política de segurança](SECURITY.md) e o [histórico](CHANGELOG.md).
