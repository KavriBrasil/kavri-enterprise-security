# Kavri Enterprise Security 2.0

A defensive engineering skill for AI coding agents. It covers 18 modules, 100 internal controls, five cumulative risk profiles and 37 evidence contracts. Next.js and Supabase are reference implementations. Profiles are internal conventions.

Copy the entire [skill folder](skills/kavri-enterprise-security) into the agent's skills directory. Read [SKILL.md](skills/kavri-enterprise-security/SKILL.md) and its selected references together. The coordinator is in English and the reference tables are in Portuguese. Ask for the report in your language.

Run `python3 -I -B -m unittest discover -s tests -v` at repository root for the offline package tests. Run `python3 -I -B tools/package.py` to build the installable archive. The optional CLI checks supplied records. Application teams provide their own authorized integration tests, evidence and independent review. This project makes no certification or legal compliance claim.

[Installation](docs/INSTALACAO.md) · [Control index](skills/kavri-enterprise-security/checklists/index.md) · [Migration](docs/ROADMAP.md) · [MIT](LICENSE)
