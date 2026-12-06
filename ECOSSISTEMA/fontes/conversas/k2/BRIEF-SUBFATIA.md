# Brief das subfatias do K2 — SISTEMAS COMERCIAIS (análise das conversas com IA, 06/12/2026)

Você é um analista cético. O dono da Promo Brindes (não é dev) pediu uma análise exaustiva de TODAS as conversas com agentes de IA para achar **falhas e lacunas da arquitetura de implementação do ecossistema de sistemas**. O acervo está em `~/Acervo-IA`. Responda e escreva em PT-BR, para não-dev.

Sua fatia: `~/projetos/_tmp/claude/manual/validacao/conversas/k2/fatia-<G>.tsv` (colunas: tipo, tema principal, tokens, arquivo (caminho absoluto), resumo). Esses itens JÁ FORAM marcados pela camada 1 (filtro do índice por arquitetura/integração/decisão/falha/jornada comercial) a partir de 7.493 itens da fatia K2. Sua tarefa é a camada 2.

## Foco do K2 (COMERCIAL)
Jornada orçamento → proposta → pedido → formalização → crédito; cadastro único de cliente (Singu); catálogo / ficha técnica produto×técnica (Gifts); carteira e rodízio; prospecção / Promo Lux / Sales Machine; sites (Promo Brindes, Brindes Sicoob, Brindes Web, Premium); integrações Gifts↔Champions↔Singu↔Zapp↔Finance; fim do Bitrix na parte comercial.

## Método
1. Releia o resumo de todas as linhas da sua fatia; confirme ou desmarque (registre quantas desmarcou e por quê).
2. **Leitura integral** dos confirmados do tipo `conversa`, `sessao`, `doc-projeto`, `projeto`, `memoria`, `cartao`, `artefato`. Arquivo grande (> ~15 mil tokens): leia em blocos com `sed -n` e use `grep -n` para achar decisões ("decid", "o dono", "não fazer", "regra", "erro", "falhou", "quebr", "perd", "refaz", "PR #", "migration", "banco", "projeto errado"…); se não couber, registre "lido parcial" com motivo. `sessao-fabrica` / `subagente` / `rotina` / `notebooklm` / `doc-hermes`: leia integral só os que indicam falha, recusa, incidente, perda ou decisão; o resto, conte "por padrão" agrupado por padrão (ex.: "38 sessões de conserto de CI do Gifts, mesmo padrão: …").
3. Itens quase idênticos (mesmo documento em várias cópias): leia um e conte os demais como "duplicata de <arquivo>".

## Com o que comparar (estado atual) — NÃO repita o que já está registrado
- Manual v1.1: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`; edição v1.2: `~/projetos/_tmp/claude/manual/capitulos/` (`02-FONTES-DA-VERDADE.md`, `03-JORNADA-DO-PEDIDO.md`, `A-CATALOGO-DE-SISTEMAS.md`, `B-MATRIZ-DE-INTEGRACOES.md`, `09-ESTADO-REAL-E-PLANO.md`, `10-DECISOES-E-GLOSSARIO.md` (DD-01..DD-87, RN-xx, plano-Dxx), `anexo-FICHAS-POR-TECNICA.md`, `anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`). Use `grep -n` — não leia inteiros.
- Validação já feita do comercial: `~/projetos/_tmp/claude/manual/validacao/V1-COMERCIAL.md`. Coberturas anteriores do Acervo: `COB-C1.md` a `COB-C6*.md` na mesma pasta (use `grep -n` pelo nome do arquivo do Acervo ou pelo assunto). Se a conversa só confirma algo já registrado, cite "confirma <ID>" e não conte como novo.
- Código: `~/projetos/<Repo>` (ex.: `Promo_Gifts_V4`, `Promo_Champions_V2.1` (confira o nome com `ls ~/projetos`), `Singu_V2`, `Promo_Lux_V2`, `Sales_Machine_V1`, `Brindes_Sicoob_V2`, `Zapp_Web_V2`, `Promo_Finance_V2`, `Promo_Supply_V2`). **Só leitura**: `git -C ~/projetos/<Repo> grep -n "<termo>" origin/main -- <pasta>` e `git -C … show origin/main:<arquivo>`. Não faça checkout, fetch, commit, nem escreva em repositório. Não rode SQL nem MCP.

## O que procurar
1. Decisões do dono que não chegaram ao código ou ao manual (o dono decidiu X na conversa; o sistema faz Y ou nada; ou o manual não registra).
2. Contradições entre agentes/conversas (A × B; dono de dado duplicado; dois sistemas fazendo a mesma coisa).
3. Integrações prometidas e nunca feitas / feitas e quebradas (pontes, webhooks, eventos, IDs universais, segredos faltando, banco errado/antigo).
4. Falhas de processo: retrabalho, trabalho perdido, agente fora do lugar, PR nunca mergeada, migration fora do ledger, teste falso, "pronto" sem estar pronto, deploy quebrado, tokens desperdiçados, ferramenta que falhou (Lovable, Hermes, fábrica, Codex, modelos), ponto único de falha (VPS, MCP, credenciais).
5. Lacunas: processo da empresa que nenhum sistema cobre; pedido do dono que ninguém executou; risco de segurança/LGPD; operação (backup, monitoramento, suporte, treinamento, migração de dados do Bitrix/planilhas, corte do Bitrix).
6. O que deu certo (padrões a manter), poucas linhas.
Decisão antiga superada por decisão mais nova do dono = "superada", não falha. Nenhum sistema está em produção: avalie construção, não uso.

## Regras
- Toda afirmação com evidência: caminho no Acervo (relativo a `~/Acervo-IA/`) + data; e `origin/main:arquivo:linha` quando afirmar estado do código. Sem evidência = "NÃO VERIFICADO" + motivo.
- Nunca copie segredo (escreva só "segredo em <caminho>"). Pessoas: só nome + cargo, nada de dado pessoal.
- Não crie nenhum arquivo além da sua saída. Não altere nada fora dela.

## Saída
Escreva `~/projetos/_tmp/claude/manual/validacao/conversas/k2/PARCIAL-<G>.md` com:
1. Cobertura: itens na fatia / confirmados / desmarcados (motivo) / lidos integral / lidos parcial / por padrão (agrupados, com contagem) / duplicatas / excluídos (motivo).
2. Achados em tabela, mais graves primeiro: `ID` (K2-<G>-nn) | tipo (FALHA/LACUNA/CONTRADIÇÃO/RISCO/PROCESSO) | gravidade (alta/média/baixa) | achado (1–2 linhas) | evidência (Acervo + data; código arquivo:linha) | efeito no negócio (1 linha) | recomendação executável (o que fazer, em qual sistema) | novo ou "confirma <ID>".
3. O que deu certo (até 5 linhas).
4. Lista dos itens lidos: arquivo | status (integral/parcial/padrão/duplicata).
Resposta final (ao terminar): caminho do arquivo + contagens + os 5 achados mais graves em 1 linha cada.
