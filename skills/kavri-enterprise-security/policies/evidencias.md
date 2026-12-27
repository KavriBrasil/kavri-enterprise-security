# Avaliação offline e integração com o projeto

O pacote inclui uma CLI opcional em Python 3.10+ com biblioteca padrão. Execute na raiz da skill após revisar o código. Use diretório privado fora do repositório para a avaliação. Nunca faça commit desses registros. Em Windows substitua python3 por py -3 e use caminhos locais.

## Criar o plano

Execute o exemplo em Bash usando a revisão completa do **projeto avaliado**. A lista de módulos adicionais vem por último. Preserve perfil, revisão e ambiente em configuração revisada independente do arquivo de resultados.

```bash
umask 077
work=$(mktemp -d)
mkdir "$work/evidencias"
revision=$(git -C /caminho/do/projeto rev-parse HEAD)
python3 scripts/kavri.py plan --profile K3 --env ci --commit "$revision" --file "$work/avaliacao.json" --extra NEXT
```

O plano usa criação exclusiva, começa pendente e inclui um registro por ID do escopo. Os campos titulo, criterio, versao, perfil, extras, modulos, revisao, ambiente e chaves de testes são fixos. Preencha pareceres com referências internas às decisões do perfil. Não use links públicos para provas.

| Estado | Uso |
|---|---|
| documentado | Requisito definido |
| implementado | Alteração sem prova suficiente |
| verificado | Resultado conferido, aprovação final pendente |
| aprovado | Evidência revisada e aprovação humana registrada |
| pendente | Sem conclusão |
| falhou | Resultado divergente |
| excecao | Risco aceito com compensação e validade, exige decisão externa |
| na | Fora do escopo com justificativa e revisão documentadas |

Para cada controle aprovado, verificado, dispensado ou excepcional registre dono e revisor distintos, motivo, risco residual, medida, prazo de próxima revisão em AAAA-MM-DD e sha256 dos bytes finais do arquivo de evidência. Em exceção a medida é obrigatória. O grupo RISK é obrigatório. Uma aprovação não se transfere a outro commit.

## Gerar provas com o projeto

1. No job isolado do projeto, produza dados fictícios, duas empresas quando aplicável, papéis equivalentes aos de execução e casos positivos. Use testes de integração do próprio projeto. Interrompa a aprovação se setup, execução ou limpeza falhar. Em controle organizacional use ata revisada. Nunca envie dados de produção.
2. Grave um JSON UTF-8 por controle em `evidencias/KAVRI-GRUPO-001.json` junto do plano. Campos obrigatórios são id, revisao, ambiente, estado, data de execução, referencia interna à prova e testes. Exemplo estrutural abaixo, com revisão ilustrativa. A referência deve levar ao artefato real ou ata no destino privado.
3. Copie os resultados **observados** para testes no plano e no registro. O [contrato](../checklists/contracts.json) indica ID, nome e valores esperados. Uma lista como [403,404] admite um único número dentre os listados. Não derive resultados dos valores esperados. Controle sem contrato usa objeto vazio e ainda exige prova do critério da tabela.
4. Para teste individual fora da superfície use {"na":true} no lugar da observação e registre em dispensas o ID e a justificativa aprovada no arquivo de evidência. Exemplo possível é T06 em API sem contrato legado. T37 é obrigatório. Em K4 e K5 não se admite dispensa individual de T25, T26, T28 ou T36 quando o controle correspondente é aplicável. Em controle inteiro na ou excecao preserve cada teste vazio e documente a decisão.
5. Calcule o SHA-256 local do JSON final e preencha sha256 no plano. O arquivo de evidência fica limitado a 2 MB. Use referências a relatórios maiores e preserve a proveniência em armazenamento de acesso restrito.

```json
{
  "id": "KAVRI-AI-003",
  "revisao": "0123456789abcdef0123456789abcdef01234567",
  "ambiente": "ci",
  "data": "2026-12-27",
  "estado": "verificado",
  "referencia": "exemplo-ficticio-nao-usar",
  "testes": {"T27": {"aprovacao_reutilizada": false}}
}
```

```bash
python3 -c 'import hashlib,pathlib,sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())' "$work/evidencias/KAVRI-AI-003.json"
python3 scripts/kavri.py check --profile K3 --env ci --commit "$revision" --file "$work/avaliacao.json" --extra NEXT > "$work/relatorio.md"
```

## Decisão de entrega

Código 0 indica consistência documental do escopo informado. Qualquer saída diferente de zero bloqueia o processo automático. Consulte as pendências ou erros de entrada. Mantenha falhas dos testes originais como bloqueio independente. Complete o [parecer final](../templates/relatorio.md) e reveja dispensas separadamente. Exceções não liberam automaticamente. Reabra a avaliação em mudança de versão, papel, política, configuração ou ambiente.

O validador não executa requisições, autentica revisores, valida a veracidade de atas ou inspeciona a aplicação. Quem puder alterar prova e plano pode substituir ambos. Proteja o workflow e a configuração de escopo com revisão independente. Confirme a origem dos artefatos e restrinja leitura do relatório. A data de vencimento inclui o próprio dia no relógio do executor.
