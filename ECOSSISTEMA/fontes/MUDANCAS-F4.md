# MUDANCAS-F4 — correções da revisão final (06/12/2026, ~23:45 UTC)

Arquivos editados (só estes): `capitulos/anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-TAREFAS-KANBAN-CALENDARIO.md`, `anexo-BITRIX24-AUTOMACOES-E-KANBANS.md`, `anexo-GESTAO-DE-ACESSOS.md`, `anexo-PLANO-REPLICACAO-BITRIX.md`, `anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md`, `anexo-ZAPP-CONTEXTO-CHAMPIONS-SINGU.md`, `08-BITRIX24-DE-PARA.md`, `08b-N8N-AUTOMACOES.md`, `validacao/REGRAS-PAGAMENTO-FORNECEDOR.md`.
Estado de PR conferido com `gh pr view` às 23:32 UTC. Tabelas conferidas por script (colunas iguais ao cabeçalho, pipes escapados): 0 tabela quebrada. Marcas fora das 5 oficiais nos 10 arquivos: 0.

## Achados

| Achado | Resultado | Onde / observação |
|---|---|---|
| R1-04 | APLICADO (parte minha) | PLANO RB-178: pagamento no dia 15 (DD-102) no texto e no critério "pedido no dia 14 e pagamento no dia 15; pedido de 35% recusado". 04/05 são de outro editor |
| R1-05 | APLICADO (parte minha) | TAREFAS regra 24: DD-48 decidida (2º 50% depois da triagem aprovada); "ainda está pendente" removido |
| R1-07 | APLICADO | AUTOMACAO Próximos passos 2: "Não corrigir o n8n `PIX - Validacao` (DD-90)…"; PLANO item 10 e §6 registram a correção |
| R1-10 | APLICADO (parte minha) | FALHAS 21/163/206/256 com "RESOLVIDO 06/12 22:09 UTC"; ZAPP Z-D1 decidida e aplicada, itens 209/245 feitos |
| R1-11 | APLICADO | BITRIX :10, :24 (DD-91, cartões de teste), :1284 e :1454 sem "a mais usada" |
| R1-12 | APLICADO, com a correção do coordenador | PLANO item 7 e §4: DEC-01..05 ✅ aprovadas; DEC-05 = só "O.S. fechada guardada no Promo Design"; **DD-11 (destino) separada e pendente**, travando RB-068 (flag do RB-068 e do RB-076 trocada de DEC-05 para DD-11) |
| R1-15 | APLICADO | FALHAS FA-49 e ação 18: "levar ao dono o teto do rodízio (DD-125)" em vez de "corrigir DD-41" |
| R1-17 | APLICADO (parte minha) | 08b:428 (herdeiro = `promo-tarefas`/Zapp; Task Gifts só pontos); ACESSOS matriz "Task Gifts · pontos" |
| R1-22 | APLICADO (parte minha) | 08b R-N3-05: "superada pela DD-41" |
| R1-23 | APLICADO | BITRIX :1518 [CONSTRUÍDO] teto 30% (DP #1042); :1985/:2047 "corrigido pela DP #1042, DD-118" |
| R1-25 | APLICADO | ACESSOS §5 (modelo de migration) e TAREFAS (`responsavel_id`): `tarefas_meu_colaborador_id()` devolve nulo para conta inativa/vencida (`promo-tarefas` README:51, sql:46, conferido em origin/main) |
| R1-31 | APLICADO | AUTOMACAO §5: item 1 condição cumprida pela DEC-04; item 5 pendente na DEC-19 |
| R2-01 | APLICADO (parte minha) | igual R1-05 |
| R2-02 | APLICADO | FALHAS 21, 64, 163 (gravidade "resolvida em 06/12"), 206, 256; alerta #3709/#3713 (migration 058) |
| R2-03 | APLICADO | ZAPP §5: resolvido + atenção #3709/#3713; Z-D1 ✅; item 1 dos Próximos passos retirado (entrou o alerta da 058 como 3º) |
| R2-06 | APLICADO (parte minha) | PLANO §0 item 7 e §4 (ver R1-12). Capa é de outro editor |
| R2-07 | APLICADO (parte minha) | AUTOMACAO :4 "47 eventos (1/1/15/2/28)" e riscos "28 de 47 a construir" |
| R2-09 | APLICADO (coerência, fora da lista do achado) | AUTOMACAO :491 e TAREFAS :334: Finance #750/#776; #770 fechada sem merge |
| R2-14 | APLICADO (parte minha) | ACESSOS :6, :233, :251 (**Risco:** por extenso); BITRIX :1552 "[CONSTRUÍDO, SEM TESTE] 1"; também PLANO "[CONSTRUÍDO com lacuna]" → [PARCIAL] |
| R2-15 | APLICADO (parte minha) | ACESSOS :173, :174, :176, :194, :408, :458 → "coordenadora financeira" (nota do cargo do Bitrix "Diretora - Financeiro"; DD-121) |
| R2-17 | APLICADO | PLANO §0 item 6 e nova §0.1 (tabela de execução); a #4523 já está **FECHADA** (23:23 UTC) com as 2 tags |
| R2-19 | APLICADO | FALHAS FA-36: `\|\| true` escapado (2×) |
| R2-21 | APLICADO | 08:126 "em 14 modelos (a V-25 dizia 13…)" |
| R2-27 | APLICADO | AUTOMACAO :4 e §5: 6 ondas absorvidas pelas ondas 0–8 do plano |
| R3-03 | APLICADO (parte minha) | AUTOMACAO §2.4 C5 → [PARCIAL] (motivo só na tela `OrderDetailModal.tsx:433`; função aceita sem motivo `lalamove-api/index.ts:1017`; taxa [A CONSTRUIR]); conferido no clone |
| R3-04 | APLICADO | AUTOMACAO :78 (testes `cancel-204.test.ts` e `priority-fee.test.ts` existem em origin/main) |
| R3-05 | APLICADO (parte minha) | TAREFAS :330 rota `/clientes/analise-credito` (`financeiroRoutes.tsx:175`, conferido) |
| R3-14 | APLICADO | AUTOMACAO :170 e :539 → `…tasks_notify_due_cron.sql:54` |
| R3-15 | APLICADO | AUTOMACAO :333 → `useAnalisesCredito.ts:146-175` |
| R3-16 | APLICADO | PLANO RB-142 → `executar-regua-cobranca/index.ts:253-260` + `whatsapp-ia-proativo/index.ts:678` (conferido) |
| R3-19 | APLICADO | TAREFAS :55 e PLANO RB-001 → `workItem.types.ts:1-77` |
| R4-10 | APLICADO só na fonte (parte minha) | BITRIX :1684 "dado cru não publicado, na pasta de trabalho…". Script `montar-v1.3.sh`: NÃO APLICADO (fora do meu escopo) |
| R4-13 | APLICADO no texto | BITRIX :2139 (caminhos legíveis, sem autenticação, risco aceito P12). Troca do host nos `fontes/bx2/ROBOS` publicados: NÃO APLICADO (é no `publicar-fontes.sh`, fora do escopo) |
| R4-14 | APLICADO | AUTOMACAO nova trava **K8** (+ estado [PARCIAL] na §2.4: kit de eventos POST assinado em `promo-tarefas/edge/_shared/promo-tarefas/eventos.ts:78-104`); FALHAS novo **FA-57**; PLANO §7 linha nova, RB-004 e §6 (C1–C6, K1–K8, O1–O7) |

## Pedidos do prompt (além dos achados)

- PLANO: DEC-01..05 aprovadas (DEC-05 corrigida pela mensagem do coordenador); RB-001/003/004 **feitos** com links (promo-tarefas #1/#2/#3; #4 vendor-sync); RB-005 DP #1045; RB-006 DP #1051; RB-007 em execução (worktree `rb007`, sem PR às 23:32); RB-008 Supply #865; RB-009 Finance #777; RB-010/016 Finance #772; RB-015 Singu #569; RB-034 Gifts #4537; RB-042 Champions #1081 — na §0.1 e no início de cada cartão. Singu #557 marcada como mesclada (22:25 UTC). Total "≈ 121,25".
- REGRAS-PAGAMENTO §D: `pix_accounts` existe no Singu (a leitura "nenhuma tabela" estava errada) → [PARCIAL]; DD-120; PRs #772/#865/#777/#569 em andamento; DD-121.
- 08b: vale — dia 14 pede, dia 15 paga (DD-102); teto 30% (DD-118); recomendação de "corrigir" fluxo 172 trocada por "sem conserto (DD-90)".
- ZAPP Z-D7: e-mail sai pela conta Gmail corporativa do vendedor integrada ao Zapp (DD-124, confirmar com o dono).

## Para o coordenador propagar (fora dos meus arquivos)

1. **FA-57** é novo: a Parte 9.8, o `indice-maquina.json` (FA 1..57) e o LEIA-PRIMEIRO precisam incluí-lo; FALHAS §2 já diz "total 57".
2. LEIA-PRIMEIRO:125 (R4-08) deve dizer **K1–K8** (não K1–K7), C1–C6, O1–O7.
3. RB-007 ainda sem PR: quando abrir, atualizar a §0.1 do plano.
