# Brief comum — leitura de cobertura das fontes que o manual ainda não leu

O dono exige que TODO o planejamento seja lido e aproveitado. O manual v1.1 (`~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`)
admite em `anexos/COBERTURA-DAS-FONTES.md` o que não foi lido. Sua fatia está no seu prompt. Leia **tudo** da sua fatia (cada arquivo),
não por amostra. Se um arquivo for grande e repetitivo (planilha de dados, manual de API de terceiro), leia o suficiente para classificar
e registre "lido: estrutura/cabeçalho" com o motivo.

## O que procurar
Tudo que o manual deveria ter e não tem, ou que contradiz o manual: processos, etapas, prazos, responsáveis/cargos, regras de negócio,
documentos e aprovações, status, exceções, indicadores/metas, decisões do dono, papéis de sistemas/ferramentas, integrações previstas.
Compare com o manual (grep nos arquivos de `~/projetos/_docs/ECOSSISTEMA/`). Regras do dono de 25–26/11
(`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md` §4, §7, §7.3) e
decisões DD da Parte 10 valem mais que documento antigo: se o documento antigo diverge, registre como "divergência histórica", não como erro.
Critério do dono: nenhum sistema está em produção; não trate falta de uso como falha.

## Regras
- Somente leitura em tudo. Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS`: PowerShell com `.ps1` em UTF-8 com BOM, em
  `~/projetos/_tmp/claude/manual/ps/`, rodando `powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$(wslpath -w arq.ps1)"`.
  Copie para `~/projetos/_tmp/claude/manual/validacao/srv/<SEU-ID>/` antes de converter (conversores: `~/projetos/_tmp/claude/manual/ps/bitrix-docx2txt.py`,
  `bitrix-xlsx2txt.py`; PDF: `pdftotext` se houver). Inventário: `~/projetos/_tmp/claude/manual/ps/srv-docs.txt` (caminho relativo, TAB, tamanho).
- NUNCA abrir `_Credenciais`, `04 - Dados`, documentos pessoais (fichas, exames, contratos, holerites, atestados, currículos, provas de candidatos,
  listas com religião/time/dados sensíveis). Planilhas com dados de clientes: leia só cabeçalho/estrutura.
- Nunca copie segredo; se achar, diga só "segredo em <arquivo>".
- Nada de dado pessoal na saída além de nome e cargo.
- Trabalho descartável só em `~/projetos/_tmp/claude/manual/validacao/`.
- PT-BR, texto de correção para leitor não-dev.

## Saída: `~/projetos/_tmp/claude/manual/validacao/COB-<SEU-ID>.md`
1. Resumo (quantos arquivos na fatia, lidos integralmente, lidos por estrutura, excluídos com motivo; os 5 achados mais importantes).
2. Achados: ID, tipo (LACUNA/CONTRADIÇÃO/DIVERGÊNCIA HISTÓRICA/MELHORIA), onde entra no manual (Parte, passo P, departamento, cargo, DD),
   o que o documento diz (com caminho exato), texto pronto para colar.
3. **Lista completa dos arquivos da fatia** com a situação de cada um (lido integralmente / lido por estrutura / excluído + motivo) — é a prova de cobertura.
Resposta final: só o caminho e o resumo.
