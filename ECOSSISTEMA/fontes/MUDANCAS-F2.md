# MUDANCAS-F2 — correções da revisão final (06/12/2026)

Editor: F2. Arquivos: `capitulos/02-FONTES-DA-VERDADE.md`, `04-DEPARTAMENTOS.md`, `05-COLABORADORES.md`, `A-CATALOGO-DE-SISTEMAS.md`, `B-MATRIZ-DE-INTEGRACOES.md`.
Estados de PR conferidos com `gh pr view` em 06/12/2026 (noite): promo-tarefas #1–#4 MERGED (22:39/22:49/22:55/22:58 UTC); Finance #777, #772, #768, #750, #776 OPEN; Finance #770 CLOSED 20:10 UTC; Zapp #3714 MERGED 22:09 UTC; Zapp #3709 e #3713 OPEN; Gifts #4523 CLOSED 23:23 UTC; Gifts #4529 OPEN; Champions #1079 OPEN; DP #1045 e #1038 OPEN; Supply #865 OPEN; Singu #561 OPEN. `promo-tarefas` origin/main `6090035`, VERSION 0.3.1.

## Achados dos relatórios

| Achado | Resultado | Onde |
|---|---|---|
| R1-02 | APLICADO (parte do catálogo) | A:780 — alerta da #3709 e #3713: a 058 religaria `lgpd-purge-talkx-dados` e `lgpd-purge-voice-logs`; DD-101, não mesclar. 09 e LEIA-PRIMEIRO são de outro editor |
| R1-04 | APLICADO | 04 vale (dia 14 pede, dia 15 paga, DD-102; quem valida = coordenadora financeira); 05:129; 04:493 "dia 14 pedido, dia 15 pagamento"; 05:57. RB-178 é de outro editor |
| R1-05 / R2-01 | APLICADO | 04:297, 494, 513; 05:96, 157; A:1344 — DD-48 decidida (2º 50% depois da triagem aprovada no Estoki) |
| R1-08 | NÃO APLICADO (10.2 é do cap. 10) | complemento nos meus arquivos: P11 (`QUOTE_SYNC_API_KEY`, `external_seller_map`) em 04 tabela de PRs, A:238, B:623 |
| R1-09 | APLICADO (complemento) | a #4523 já está FECHADA (23:23 UTC, tags `arquivo/2026-12-06/claude-fix-champions-url-261206-1830` e `…/pr4523-head-final`): 04 tabela de PRs, A:238, B:623 |
| R1-10 | APLICADO | 02:22, 02:82, A:662, A:756, B:607 — "(PR em andamento)" → #3714 mesclada 22:09 UTC e aplicada (0 rotinas `lgpd-*`, prazos 36.500 dias). Linhas do 03 e anexos: outros editores |
| R1-15 | APLICADO (complemento) | 04:234 — não corrigir a DD-41 por conta própria; recomendação 100 por semana por closer, o dono confirma na 10.3; B:612 idem |
| R1-16 / R2-15 | APLICADO | Danila = coordenadora financeira, Clarkson = analista financeiro, com o cargo do Bitrix entre parênteses: 05:18, 57, 120, 129, 234; 04:122, 124, 289, 465, 473, 493, 501, 514 (2×), 545, 1067 |
| R1-17 | APLICADO | 04:527 (RH "Task Gifts · pontos"), 04:536 e 05:56 (lista semanal → mini módulo do sistema do time + "Minhas tarefas" do Zapp, DD-88), 05:74 |
| R1-18 | APLICADO | A:702 — "180 dias" riscado: recusado pelo dono, "todos aptos" (ADR-007, FA-46), revogado nunca recebe (DD-93 c). 04:530/549: JÁ ESTAVA |
| R1-22 | APLICADO | A:393 "rodízio dos ex-clientes (DD-41)"; 04:1136 R-N3-05 "superada pela DD-41" |
| R1-25 | APLICADO | A ficha promo-tarefas: `tarefas_meu_colaborador_id()` (README:51, sql:46) |
| R1-30 | NÃO APLICADO | só no 03 (fora do meu escopo) |
| R2-07 | APLICADO | B:561 "47 avisos" (B:621-623 JÁ ESTAVA com 47) |
| R2-08 | APLICADO | A:2980 "228 cartões"; 04:5 "RB-001..228"; fichas do catálogo ganharam RB-225 (Loggi), RB-226/227 (DP), RB-228 (Finance) com contagem por onda e DDL |
| R2-09 | APLICADO | A:186, 1649, 1670, 1704; B:20, 153, 583; 04:143, 477 — #770 fechada; #750 (`receber-venda-aprovada`) × #776 (`receber-venda`), escolher uma antes de mesclar |
| R2-10 | APLICADO | 02:37; 04:80 e tabela de PRs; A:64, ficha promo-tarefas (PR #3, #4, versão 0.3.1) e 12 linhas "PR #1 e #2" → "#1 a #4" |
| R2-13 | NÃO APLICADO | é do `montar-v1.3.sh` |
| R2-14 | APLICADO | 04:946 "[DEFEITO] (se o nó for alcançado)"; 04:985 "[DEFEITO] (provável — NÃO VERIFICADO em execução)" |
| R2-22 | APLICADO | 04:118 "robô 1202 da SPA 1474 NF" |
| R4-07 | JÁ ESTAVA | B já dizia 47; o erro é do LEIA-PRIMEIRO |
| R4-10 | APLICADO (texto) | 05:5 e 04:5 sem caminho `validacao/bx/…` publicável; ajuste do script `fix()` é de outro editor |
| R4-11 | APLICADO | 05:5 "cópia crua só na pasta de trabalho, não publicada (dado pessoal)"; 04:5 idem |
| R4-26 | NÃO APLICADO | a correção é a regra do LEIA-PRIMEIRO; os e-mails funcionais de A e B ficam |
| R3-01 | APLICADO | B:728 Fator X `bitrix24-webhook` → [PARCIAL] (`:302-345`) |
| R3-02 | APLICADO | A:819 barra de chamada ativa → [CONSTRUÍDO] (`Hello_V3/…/ActiveCallBar.tsx:58-60`) |
| R3-05 | APLICADO | 05:119 `/credito` → `/clientes/analise-credito` |
| R3-07 | APLICADO | A:718, 2591, 2593 (linhas do `datahub-query`) |
| R3-08 | APLICADO | B:117 |
| R3-09 | APLICADO | B:366 |
| R3-10 | APLICADO | A:593, B:201 |
| R3-11 | APLICADO | A:1285 "alerta de conflito, não impede" |
| R3-13 | APLICADO | A:291 |
| R3-17 | APLICADO | B:729 `:1-16,70-83` |
| R3-18 | APLICADO | A:157, A:873 (repositório explícito) |
| R3-20 | APLICADO | A:2466 `Brindes_Sicoob_V2/…:484-485` |

## Resoluções do coordenador

| Item | Resultado | Onde |
|---|---|---|
| DEC-01..05 aprovadas | APLICADO | DEC-03 (04:485 Bling 3 contas); DEC-04 resolve DD-27 (02:16, 04:470, 04:481, 05:39, 05:67, 05:120, 05:148, A:115); DEC-05 resolve DD-11 (A:93, A:1028, A:1037, B:172, 05:88). DEC-01/02 JÁ ESTAVAM |
| DD-120 | APLICADO | 02:17 "(06/12/2026, DD-120, …)" |
| DD-101 / limpeza 730 / 058 | APLICADO | 02:22, 04 tabela de PRs (#3714 + alerta #3709/#3713), A:780 |
| DD-102 | APLICADO | 04:493, 04:501, 05:57, 05:129 |
| Finance #777 (RB-009) | APLICADO | 04 tabela de PRs; A ficha Finance |
| DD-90 (não consertar legado) | APLICADO | 04:740 Graph Sync — "Corrigir" → requisito do herdeiro |
| DD-91 (contagens provam uso) | JÁ ESTAVA | nada nos 5 arquivos (04:118 já diz "cartões de teste"; "mais usado" em 04:349/651 é de execuções do n8n) |
| Totais 47 / 228 / 171 | APLICADO | ver R2-07 e R2-08 |
