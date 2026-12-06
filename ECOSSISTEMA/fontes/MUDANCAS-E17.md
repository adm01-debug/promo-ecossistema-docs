# MUDANÇAS — E17 (v1.3 do Manual, 06/12/2026)

Escopo: `capitulos/anexo-AUTOMACAO-POR-ETAPA.md`, `capitulos/anexo-TAREFAS-KANBAN-CALENDARIO.md`, `capitulos/08-BITRIX24-DE-PARA.md`, `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md`.
Fontes: `validacao/MUDANCAS-E12.md` §4 e §5; `validacao/bx2/VALIDACAO-TELAS.md` (V-nn); `validacao/bx2/ROBOS/ROBOS-RESUMO.md`; `validacao/n8n/N8N-N3.md` #219; `gh pr view` DP #1042 (MERGED 2026-12-06 22:28 UTC), Finance #772 (OPEN), Finance #750 (OPEN); `git show`/`git grep` em `origin/main` de Departamento_Pessoal_V3 (7015b6d7c2) e Promo_Finance_V2 (7c57321d3).
Cópia dos 4 arquivos antes da edição: `~/projetos/_tmp/claude/e17/`.

## 1. Frases antigas corrigidas (MUDANCAS-E12 §4)

| Arquivo:linha (antes) | Antes | Agora | Origem |
|---|---|---|---|
| `anexo-AUTOMACAO-POR-ETAPA.md:364` (Design, "Aprovação coordenador") | "robô da 1114 (19 tarefas abertas)" | robô 1734 só move para a aprovação do coordenador; nenhum robô de Artes cria tarefa; as 19 tarefas de 11/2025 vieram de robô que não existe mais; a única tarefa de robô no CRM é "Executar Triagem" (1478) | V-04, V-05 |
| `anexo-AUTOMACAO-POR-ETAPA.md:445` ("Aguardando NF") | "robôs 1148/1238" | 1202/1242 pedem a NF ao n8n (1202 na URL de teste `webhook-test/nfe-bling`); 1206/1246 avisam 1506 e 1230; 1148/1238 só gravam "frete PRÓPRIO" e não criam boleto | V-21 |
| `anexo-AUTOMACAO-POR-ETAPA.md:501` ("NF emitida") | "robôs 1148/1238" | 1206/1246 (aviso de NF emitida); emissão 1202/1242; 1148/1238 só gravam frete | V-21 |
| `anexo-AUTOMACAO-POR-ETAPA.md:464` (Lalamove) | "os 11 robôs da corrida" | 16 etapas com robô: 11 no funil 730 + 5 no 876 | V-19 |
| `anexo-AUTOMACAO-POR-ETAPA.md:474` ("Validar chave") | "4764/4766, robô 2028" | robô 2028 (só após aprovação) → n8n "PIX - Validacao" (`pix-validar`) → o n8n inicia 4764 (chave nova) ou 4766 (bloqueada); nenhum robô chama 4764/4766 | V-13, V-37; N8N-N3 #219 |
| `anexo-AUTOMACAO-POR-ETAPA.md:45` (G6) — acréscimo | "21 chamadas" | 21 nos BizProc + 118 nos robôs de etapa (17 para URL de teste) | V-25, V-34 |
| `anexo-TAREFAS-KANBAN-CALENDARIO.md:365` | "Revisão de Layout" (robô da SPA 1114) | tarefa do desenho do dono; no Bitrix nenhum robô a cria; únicas atividades de robô: tarefa 1478 "Executar Triagem", aprovações 1270/1272, revisão 1534 | V-04, V-05, V-35 |
| `08-BITRIX24-DE-PARA.md:75` | tarefas de robô "ex.: Revisão de Layout, Confirmar o Recebimento, aprovação de pagamento" | só 4: 1478 "Executar Triagem", 1270/1272 aprovação, 1534 revisão; nenhum robô cria "Revisão de Layout" | V-05, V-35 |
| `08-BITRIX24-DE-PARA.md:140` (tabela 8.5) | robôs só pela API/tela de 27/11; 4 confirmados; Orçamento SEM PROVA | inventário das telas (abaixo); Orçamento confirmado (V-03); 1502 com 1530/1534/1538; Lalamove 16 etapas | V-03, V-19, V-20, V-24, V-27..V-35 |
| `anexo-PLANO-REPLICACAO-BITRIX.md:135` (RB-065) — acréscimo, mesma frase antiga | "Revisão de Layout" (robô da 1114) | desenho do dono; nenhum robô a cria no Bitrix | V-04, V-05 |

## 2. Números do resumo do cap. 08 atualizados (inventário das telas, 06/12/2026)

Aplicado na nota de fonte (l.9), em "Totais" (l.25), na chamada ao n8n (l.126), na linha da tabela 8.5 (l.140) e no resumo 8.6 (l.153 + bullet novo "Cadeias quebradas no 2º passo"):

- 457 telas de automação abertas (458 funis na lista; 456 pela API) — V-29.
- 246 etapas com automação em 107 funis (230 modelos com 1.620 ações, 13 desligadas, + 16 etapas com robôs simples); 350 funis sem nada — VALIDACAO-TELAS item 1; ROBOS-RESUMO l.20.
- 0 gatilhos (`TRIGGERS = []` nas 457) — V-28.
- 118 chamadas ao n8n nos robôs (80 `n8n.atomicabr…/webhook`, 21 `webhook.atomicabr…/webhook`, 17 `webhook-test`) + 21 nos BizProc — V-25, V-34.
- 54 BizProc apagados ainda chamados (181 chamadas em 61 modelos) — VALIDACAO-TELAS item 3, V-33.
- 73 BizProc manuais do CRM: 6 iniciados por outro BizProc, 2 (4764/4766) pelo n8n, 65 só se alguém clicar; nenhum robô chama BizProc "(Claude)" — V-31; N8N-N3 #219.
- Expedição Entradas: 1530, 1534, 1538 (corrige "de Expedição Entradas em diante nenhum robô passa o cartão adiante"; também 2400 e 3056/2376/3278/4312) — V-20, V-22.
- 6 robôs de aplicativo removido não rodam (1550, 1806, 1316, 1320 ×2, 1324) — V-24.

## 3. Plano de replicação: 4 cartões novos e totais

| Cartão | Onda · faixa | Tam. | DDL | Origem |
|---|---|---|---|---|
| RB-225 LO — modal sugerido pelo fornecedor (robô 2440 → Loggi) | Onda 4 · linha logo depois do RB-084; na faixa LO depois do 089 (depende de RB-083, 084, 089) | P | sim | MUDANCAS-E12 §5; V-12 |
| RB-226 DP — aprovação do vale só com papel Financeiro (RN-15) | Onda 7 · DP 178 → 226 → 227 | P | sim | DP PR #1042 "Divergências vistas"; DD-118 (a); `DP:src/pages/DescontosPage.tsx:118-130` |
| RB-227 DP — índice único colaborador+competência em `adiantamentos_salariais` (migration, chama o dono) | Onda 7 | P | sim | DP PR #1042; DD-118 (b); `DP:supabase/functions/adiantamento-salarial/index.ts:112-125` |
| RB-228 FI — ligar `TransferenciaPixDialog` à trava da #772 + telas de chave PIX e de papéis de alçada, depois da #750 | Onda 1 · FI 016 → 228 → 017 | M | não (migration é a da #772) | Finance PR #772 "Não verificado"; `FI:src/components/asaas/TransferenciaPixDialog.tsx:38-53` |

Totais (recontados por script sobre as linhas `| RB-`): **224 → 228 cartões; ≈ 120 → ≈ 121,25 unidades; DDL 168 → 171**. Onda 1: 19 → 20 (11,50 → 12,00); Onda 4: 42 → 43 (25,25 → 25,50; DDL 40 → 41); Onda 7: 34 → 36 (15,25 → 15,75; DDL 30 → 32); % da Onda 3 reajustado 15% → 14%. Lotes de migration (~48) não mudam: LO na Onda 4 e DP na Onda 7 já tinham lote.

Também atualizados no plano: resumo §0 itens 1, 4, 5, 6 (PRs DP #1042, Finance #772 e #750), 9; faixas das Ondas 1, 4 e 7; corte por área (§3: Logística +225, Financeiro +228, RH/DP +226/227); §5 tabela e "contra 171 PRs"; §9 linha "Acréscimos da v1.3". Notas de andamento: RB-010 e RB-016 ("em andamento: Finance #772"), RB-178 ("teto 30% feito pela DP #1042").

## 4. Não aplicado / pendências

- **Divergência achada (não resolvida, só registrada em RB-016 e RB-228):** a Finance PR #772 guarda a chave PIX do fornecedor no Finance (`fornecedor_chaves_pix`), enquanto o RB-015 do plano (e a fonte da verdade "fornecedor = Singu") põe a chave na ficha do Singu. Decide o coordenador/dono antes do merge da #772.
- "Vale 30% já em produção": a PR #1042 está MERGED (gh); o deploy da edge não foi conferido por E17 — NÃO VERIFICADO (mesma ressalva da DD-118).
- Papel exigido hoje pela policy de UPDATE de `adiantamentos_salariais`: NÃO VERIFICADO (a tela atualiza direto; RB-226 cobre).
- `08-BITRIX24-DE-PARA.md:15` (diagrama) mantém "Orçamento 'Revisão de Layout'": é nome de etapa do Orçamento, não tarefa de robô — correto.

## 5. Próximos passos

1. Decidir onde fica o cadastro da chave PIX do fornecedor (Finance pela #772 × Singu pelo RB-015) antes de mergear a #772 — dono/coordenador · `capitulos/anexo-PLANO-REPLICACAO-BITRIX.md` RB-015/016/228.
2. Conferir o deploy da edge `adiantamento-salarial` do DP com o teto 30% (log ou chamada de teste) e marcar a DD-118 como verificada · `capitulos/10-DECISOES-E-GLOSSARIO.md` DD-118.
3. Levar os números das telas (246/107/457, 1.620 ações, 54 apagados, 65 manuais) aos demais capítulos que ainda citam "20 robôs em 14 funis" ou "21 chamadas ao n8n" — `grep -rn "20 robôs\|21 chamadas" capitulos/`.
