# Perfis e superfície efetiva

Selecione o maior impacto aplicável por componente. Os perfis são internos e cumulativos. A seleção exata está em [catalog.json](catalog.json). Cada parecer exige referência a decisão revisada, identificada e datada no registro privado. O parecer de escopo documenta módulos omitidos e a justificativa de cada omissão.

| Perfil | Quando aplicar | Parecer adicional exigido |
|---|---|---|
| K1 | Conteúdo público e site institucional | Inventário, escopo e responsáveis |
| K2 | Conta autenticada ou API privada | Ciclo de sessões e revogação |
| K3 | SaaS multiempresa ou compartilhamento de documentos pessoais | Isolamento de dados, cache, tarefas e objetos |
| K4 | Saúde, dados altamente restritos ou IA com acesso sensível | Impacto, restauração e âncora externa da auditoria |
| K5 | Administração privilegiada e infraestrutura crítica | Alçadas independentes, emergência e retorno controlado |

K4 e K5 reforçam os mesmos módulos do K3 com requisitos e pareceres adicionais. Aplique autenticação reforçada nas ações críticas. Nenhum nível dispensa revisão de risco. Avalie também os acessos humanos ao repositório e às ferramentas de desenvolvimento, mesmo em sites estáticos.

## Inclusões por superfície

- Acrescente NEXT para Next.js, MOBILE para app instalado e FIN para movimentações, conciliação ou faturamento. Esses três módulos dependem do produto em qualquer nível.
- Acrescente DB quando houver persistência ou Supabase, FILE para uploads e exportações, API para serviços e AUTH para identidade. A seleção expande as dependências do catálogo. Em plataforma diferente documente equivalência.
- Em projeto misto, use a união das superfícies e o maior perfil ou relatórios separados por fronteira com revisão explícita das integrações.
- AI também cobre o agente de desenvolvimento. Sem IA em execução, justifique os itens específicos do produto. Um site sem coleta ainda deve verificar terceiros e logs.
- Exemplo de aplicativo de currículos com sincronização e anexos usa K3 + MOBILE. Aplicação clínica Next.js usa K4 + NEXT e inclui FIN se faturar. Administração de ambas usa K5.

## Classes de informação

| Classe | Exemplo | Tratamento mínimo |
|---|---|---|
| L0 | Página autorizada para publicação | Integridade, versão, revisão e retirada |
| L1 | Processo interno | Acesso da equipe e controle de alterações |
| L2 | Proposta comercial | Necessidade de acesso, cifragem e registro de compartilhamento |
| L3 | Currículo, CPF e contato | Minimização, isolamento, retenção, direitos e entrega controlada |
| L4 | Saúde, biometria, segredo de produção | Cofre quando pertinente, MFA, acesso individual revalidado e auditoria externa |

Aplique a classe mais alta do conjunto até separar os campos. Credenciais permanecem em cofre. A classe técnica não determina sozinha a base legal.
