# Brief das subfatias do K4 — OPERAÇÃO (análise das conversas com IA, 06/12/2026)

Você é um analista cético. O dono da Promo Brindes (não é dev) pediu uma análise exaustiva de TODAS as conversas com agentes de IA para achar **falhas e lacunas da arquitetura de implementação do ecossistema de sistemas**. O acervo está em `~/Acervo-IA` (leia `~/Acervo-IA/LEIAME.md` só se precisar). Responda e escreva em PT-BR, para não-dev.

Sua fatia: o arquivo `~/projetos/_tmp/claude/manual/validacao/conversas/k4/fatia-<G>.tsv` (colunas: linha do índice, P=tema principal / O=tema secundário, principal, outros, tipo, provedor, tokens, data, caminho, resumo). O arquivo do item é `~/Acervo-IA/<caminho>`.

## Foco do K4 (OPERAÇÃO)
pedido → compra → pagamento ao fornecedor → recebimento/triagem → O.S./arte → gravação/primeira peça → manuseio → expedição/frete → entrega; ficha técnica Design↔Fast; integrações Supply↔Finance↔Estoki↔Fast↔Loggi↔Lalamove↔Task Gifts; APIs de fornecedores (XBZ, Asia, Stricker/SPOT, Só Marcas…) e de transportadoras (Rodonaves, Braspress, Total Express, Melhor Envio, Frenet, Loggi, Lalamove, Correios…); o que foi decidido e não construído.
Itens só de catálogo/preço de produto (vitrine, imagens, cores) sem efeito em compra/estoque/pedido: conte como "fora do foco K4" (não precisa ler), mas marque se tiver decisão de arquitetura ou falha de processo grave.

## Método obrigatório (duas camadas)
1. **Cobertura total pelo índice:** leia o resumo de TODAS as linhas do seu TSV (ex.: `cut -f1,2,5,7,8,10 fatia-<G>.tsv`, em blocos). Marque as que tratam de arquitetura / integração / decisão / falha / retrabalho / incidente / perda. Registre: itens na fatia, itens marcados.
2. **Leitura integral** dos marcados do tipo `conversa`, `sessao`, `doc-projeto`, `projeto`, `memoria`, `cartao`. Arquivo grande: leia em blocos com `sed -n` e `grep -n` para achar decisões ("decid", "não fazer", "regra", "erro", "falhou", "quebr", "perdi", "refaz", "PR #", "migration"…); se não couber, registre como "lido parcial" com motivo. `sessao-fabrica` / `subagente` / `rotina` / `notebooklm` / `artefato` / `doc-hermes`: leia integral só os que o resumo indica falha, recusa, incidente, perda ou decisão; o resto, conte "por padrão" (agrupe por padrão). Excluídos: `pessoal`, `teste-vazio`, jurídico pessoal (conte com motivo).

## Com o que comparar (estado atual)
- Manual v1.1: `~/projetos/_docs/ECOSSISTEMA/MANUAL-ECOSSISTEMA-PROMO-BRINDES.md` e edição v1.2: `~/projetos/_tmp/claude/manual/capitulos/` (principalmente `03-JORNADA-DO-PEDIDO.md`, `A-CATALOGO-DE-SISTEMAS.md`, `B-MATRIZ-DE-INTEGRACOES.md`, `09-ESTADO-REAL-E-PLANO.md`, `10-DECISOES-E-GLOSSARIO.md`, `anexo-FICHA-TECNICA-DESIGN-FAST.md`). Use `grep -n` — não leia inteiros.
- Validação já feita da operação: `~/projetos/_tmp/claude/manual/validacao/V2-OPERACAO.md` (não repita esses achados como novos; se a conversa confirma ou explica a causa de um deles, cite "confirma V2-OP-nn").
- Código: `~/projetos/<Repo>` (ex.: `Promo_Supply_V2`, `Promo_Design_V2`, `Fast_Gravacoes_V2`, `Estoki_V2`, `Loggi_Flow_V2`, `Lalamove_V2`, `Task_Gifts_V2`, `Promo_Finance_V2`, `Promo_Gifts_V4`). **Só leitura**: `git -C ~/projetos/<Repo> grep -n "<termo>" origin/main -- <pasta>` e `git -C … show origin/main:<arquivo>`. Não faça checkout, fetch, commit, nem escreva em repositório. Não rode SQL nem MCP.

## O que procurar
1. Decisões do dono que não chegaram ao código ou ao manual (o dono decidiu X; o sistema faz Y ou nada).
2. Contradições entre agentes/conversas (A × B; dono de dado duplicado; dois sistemas fazendo a mesma coisa).
3. Integrações prometidas e nunca feitas / feitas e quebradas (pontes, webhooks, eventos, IDs, segredos faltando, banco errado).
4. Falhas de processo: retrabalho, trabalho perdido, agente fora do lugar, PR nunca mergeada, migration fora do ledger, teste falso, "pronto" sem estar pronto, deploy quebrado, tokens desperdiçados, ferramenta que falhou (Lovable, Hermes, fábrica, modelos), ponto único de falha (VPS, MCP, credenciais).
5. Lacunas: processo da empresa que nenhum sistema cobre; pedido do dono que ninguém executou; risco de segurança/LGPD; operação (backup, monitoramento, suporte, treinamento, migração do Bitrix/planilhas, corte do Bitrix).
6. O que deu certo (padrões a manter), poucas linhas.
Decisão antiga superada por decisão mais nova do dono = "superada", não falha. Nenhum sistema está em produção: avalie construção, não uso.

## Regras
- Toda afirmação com evidência: caminho no Acervo + data; e `arquivo:linha` (ou `origin/main:arquivo:linha`) quando afirmar estado do código. Sem evidência = "NÃO VERIFICADO" + motivo.
- Nunca copie segredo (escreva só "segredo em <caminho>"). Pessoas: só nome + cargo, nada de dado pessoal.
- Não crie nenhum arquivo além da sua saída. Não altere nada fora dela.

## Saída
Escreva `~/projetos/_tmp/claude/manual/validacao/conversas/k4/PARCIAL-<G>.md` com:
1. Cobertura: itens na fatia / marcados / lidos integral / lidos parcial / por padrão (agrupados, com contagem) / fora do foco K4 / excluídos (motivo).
2. Achados em tabela, mais graves primeiro: `ID` (K4-<G>-nn) | tipo (FALHA/LACUNA/CONTRADIÇÃO/RISCO/PROCESSO) | gravidade (alta/média/baixa) | achado (1–2 linhas) | evidência (Acervo + data; código arquivo:linha) | efeito no negócio (1 linha) | recomendação executável (o que fazer, em qual sistema).
3. O que deu certo (até 5 linhas).
4. Lista dos itens marcados: linha do índice | caminho | status (integral/parcial/padrão).
Resposta final (ao terminar): caminho do arquivo + contagens + os 5 achados mais graves em 1 linha cada.
