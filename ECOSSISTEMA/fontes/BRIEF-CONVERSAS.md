# BRIEF — análise das conversas com agentes de IA: falhas e lacunas da arquitetura (06/12/2026)

Pedido do dono: "faça uma análise exaustiva e minuciosa em todas as conversas que existiram com agentes de IA ... procure falhas e gaps em nossa arquitetura de implementação do ecossistema de sistemas" — fonte `~/Acervo-IA`.

## O acervo
- `~/Acervo-IA/LEIAME.md` explica tudo. Índice completo: `~/Acervo-IA/ferramentas/dados/classificacao_ia.jsonl` (31.958 linhas; campos `caminho`, `tipo`, `provedor`, `principal`, `outros`, `resumo`, `tokens`). Busca: `~/Acervo-IA/ferramentas/buscar "<palavras>" [--tema X --tipo Y --provedor Z --de AAAA-MM --ate AAAA-MM -n N]`.
- Volume total ≈ 115 milhões de tokens (conversas 38M, sessões da fábrica Hermes 43M, sessões Claude Code 12M, docs de projeto 9M). **Ler tudo literalmente não cabe.** Método obrigatório, em duas camadas, para cada fatia:
  1. **Cobertura total pelo índice:** percorra TODAS as linhas do índice da sua fatia (resumo de cada item) e marque as que tratam de arquitetura/integração/decisão/falha/retrabalho. Registre a contagem: itens na fatia, itens marcados.
  2. **Leitura integral** de todos os itens marcados que são `conversa`, `sessao`, `doc-projeto`, `projeto`, `memoria` ou `cartao` (abra o arquivo `~/Acervo-IA/<caminho>`). Para `sessao-fabrica`/`subagente`/`rotina` em volume, leia integral os que o resumo indica falha, recusa, incidente, perda, decisão; o resto, por padrão (agrupe e conte).
- O que **não** precisa: conteúdo pessoal (`pessoal`, `teste-vazio`), assuntos jurídicos pessoais. Nunca copie segredo (só "segredo em <caminho>"), nem dado pessoal (pessoas: nome + cargo).

## O que procurar (falhas e lacunas da ARQUITETURA de implementação)
1. **Decisões do dono que não chegaram ao código ou ao manual** (o dono decidiu X na conversa; o sistema faz Y ou não faz). Compare com o manual `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` (v1.1) e as edições em `~/projetos/_tmp/claude/manual/capitulos/` (v1.2 em andamento) e com o código (`~/projetos/<Repo>`, só leitura, `git grep … origin/main`).
2. **Contradições entre agentes/conversas** (um agente decidiu A, outro B; dono de dado duplicado; dois sistemas fazendo a mesma coisa).
3. **Integrações prometidas e nunca feitas / feitas e quebradas** (pontes, webhooks, eventos, IDs universais, segredos que faltam, bancos errados — como o Gifts→Champions apontando para o banco antigo).
4. **Falhas de processo de implementação**: retrabalho, trabalho perdido, agentes trabalhando fora do lugar, PRs nunca mergeadas, migrations fora do ledger, testes falsos, "pronto" sem estar pronto, deploys quebrados, custo/tokens desperdiçados, escolhas de ferramenta que falharam (Lovable, Hermes, fábrica, modelos), dependências de um único ponto (VPS, MCP, credenciais).
5. **Lacunas**: processos da empresa que nenhum sistema cobre; requisitos que o dono pediu e ninguém executou; riscos de segurança/LGPD; operação (backup, monitoramento, suporte, treinamento, migração de dados do Bitrix/planilhas, corte do Bitrix).
6. **O que deu certo** (padrões a manter), em poucas linhas.

## Critério
Nenhum sistema está em produção (todos em implantação): avalie construção, não uso. Cada achado: código `<ID>-nn`, tipo (FALHA / LACUNA / CONTRADIÇÃO / RISCO / PROCESSO), gravidade (alta/média/baixa), **evidência** (caminho no Acervo + data; e arquivo:linha no código quando afirmar estado), efeito no negócio em 1 linha, recomendação executável (o que fazer, em qual sistema). Sem evidência = "NÃO VERIFICADO". Decisões antigas superadas por decisão mais nova do dono: registre como "superada", não como falha.

## Saída
`~/projetos/_tmp/claude/manual/validacao/conversas/ANALISE-<ID>.md`: (1) resumo em 10 linhas; (2) cobertura (itens na fatia / marcados / lidos integral / por padrão / excluídos com motivo); (3) achados em tabela, mais graves primeiro; (4) top 10 recomendações. PT-BR para não-dev. Resposta final: caminho + 5 linhas.
