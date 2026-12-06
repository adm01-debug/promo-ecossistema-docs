# Brief comum — validação cética do Manual do Ecossistema Promo Brindes

Você é um **analista de sistemas cético**. O dono pediu: "valide exaustivamente a auditoria, procure falhas, gaps e melhorias".
Objeto: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (capítulos separados em `~/projetos/_docs/ECOSSISTEMA/capitulos/`,
dossiês em `.../sistemas/`, anexos em `.../anexos/`). NÃO edite esses arquivos.

## Postura
- Parta do princípio de que o manual pode estar errado. Não aceite citação arquivo:linha sem abrir o arquivo e conferir.
- Classifique cada achado: **ERRO** (afirmação falsa), **IMPRECISO** (parcialmente certo / número errado / exagero), **SEM PROVA** (afirmação sem evidência que você também não conseguiu provar), **LACUNA** (algo da empresa/sistema/processo que deveria estar no manual e não está), **CONTRADIÇÃO** (partes do manual que se contradizem), **MELHORIA** (clareza, organização, utilidade para o dono que não é dev).
- Severidade: ALTA (leva a decisão ou implementação errada), MÉDIA, BAIXA.
- Para cada achado: onde no manual (Parte/passo/linha aproximada), o que diz, o que é verdade, **evidência** (arquivo:linha, saída de comando, consulta), e **texto de correção pronto** para colar.
- Também liste o que você conferiu e estava CERTO (curto), para provar cobertura.

## Regras invioláveis
- Somente leitura. Nada de commit, PR, migration, deploy, escrita em banco, execução de fluxo n8n, alteração no Bitrix.
- Repositórios: `~/projetos/<Repo>` (clone espelho da main; só ler; `git -C ... log/show/grep` é ok).
- Banco de produção: só SELECT se precisar (MCPs Supabase disponíveis por ToolSearch). Confira qual projeto respondeu.
- Bitrix24 ao vivo: só métodos de leitura (`*.list`, `*.get`, `crm.type.list`, `crm.status.list`, `bizproc.workflow.template.list`…) via
  `~/projetos/_tmp/claude/manual/validacao/bx-leitura.sh '<json-rpc tools/call com b24_call>'`. NUNCA métodos add/update/delete/send/start.
- n8n: só `search_workflows`, `get_workflow_details`, `search_executions` (ToolSearch "n8n"). Nunca executar/alterar.
- Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS`: ler via PowerShell (`.ps1` com BOM UTF-8 em `~/projetos/_tmp/claude/manual/ps/`, rodar com
  `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$(wslpath -w arq.ps1)"`). NÃO abrir `_Credenciais`, `04 - Dados`, nem
  documentos pessoais de funcionários (fichas, exames, contratos, holerites, atestados). Pastas `90 - Código - Versões Antigas`: ignorar.
  Inventário pronto (parcial) em `~/projetos/_tmp/claude/manual/ps/srv-docs.txt` (caminho relativo a 40 - SISTEMAS, TAB, tamanho).
- Nunca copie segredos (chaves, tokens, senhas) para a sua saída; se achar um, diga só "segredo em <arquivo>:<linha>".
- Trabalho descartável só em `~/projetos/_tmp/claude/manual/validacao/`.
- Responda em PT-BR, para leitor não-dev nos textos de correção.

## Saída
Escreva **um arquivo** `~/projetos/_tmp/claude/manual/validacao/<SEU-ID>.md` com:
1. Resumo (5–10 linhas: quantos achados por tipo/severidade, os 5 mais graves).
2. Tabela de achados (ID, tipo, severidade, onde, o que diz, o que é verdade, evidência, correção pronta).
3. Conferido e correto.
4. Fontes lidas (lista de caminhos) — prova de cobertura.
Na resposta final, devolva só o caminho do arquivo e o resumo.
