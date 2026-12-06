# MUDANÇAS — E14 (v1.3, 06/12/2026) — `capitulos/04-DEPARTAMENTOS.md` e `capitulos/05-COLABORADORES.md`

Brief: `validacao/BRIEF-V1.3.md` (+ V1.1, V1.2). Cópias de antes da edição: `/tmp/claude-1000/s/781601068797/scratchpad/04-antes.md` e `05-antes.md` (scratchpad, descartável).

## 1. O que entrou na Parte 4 (`04-DEPARTAMENTOS.md`)

| # | Onde | O que mudou (1 linha) | Origem |
|---|---|---|---|
| 1 | Cabeçalho "Fontes" | + lista das fontes v1.3 e ponteiro para este registro | BRIEF-V1.3 |
| 2 | **Nova 4.0-A** (antes da 4.1) | Tabela T: time × sistema onde vê as tarefas (DD-88) × quadros e colunas × regras gatilho→tarefa × robôs (nº de linhas) × cartão RB de adoção × área do corte; placar dos robôs (122 linhas: 12/1/47/57/4; AUTO 80, GENTE 34, FÍSICO 8) e das 31 regras (0/1/13/17/0) | anexo-TAREFAS §0, §2.8, §3; anexo-AUTOMACAO §3.12; anexo-PLANO-REPLICACAO RB-001..224, §3 |
| 3 | 4.0-A | Regras comuns a todos os quadros: regra no sistema dono editada pelo coordenador; 2ª aprovação para robô sensível (DEC-19); travas na função; sistema não mexe no banco do outro; avisos pelo Zapp; Task Gifts só lê; tarefa vai ao cargo; tarefas avulsas (107) | anexo-AUTOMACAO §1–§2; anexo-TAREFAS §2.4–§2.7; VALIDACAO-TELAS V-52 |
| 4 | 4.0-A | O que o Bitrix tem de automação de verdade (246 etapas, 0 gatilhos, 54 BizProc apagados, 118 chamadas ao n8n, 17 de teste, só o 1478 cria tarefa; cartões das SPAs são de teste) | `validacao/bx2/VALIDACAO-TELAS.md` §1 |
| 5 | 4.0-A | Acessos: Bitrix hoje (3 papéis no CRM com membros; 20 de 23 seções sem papel; papéis de rascunho; Tarefas com 3 papéis e Colaborador que exporta; 8 processos e 4 listas; 9 departamentos sem chefe; contas a revisar) × proposta (Central de Acessos no DP V3, níveis 0/P/D/DS/A/T/NEG/+prazo, ações, admin parcial, exportar desligado, `promo-acessos`, 5 decisões do dono) | `validacao/bx2/ACESSOS-TELAS.md` §0–§4; anexo-GESTAO §2, §4, §6 |
| 6 | 4.0-A | n8n: placar 305 = 137 ativos / 117 desligados / 51 arquivados; "ERP escondido"; regra do que muda; riscos que atingem times | N8N-N5 §7; N8N-N1 §1; FA-27 |
| 7 | 4.0-A | Tabela "Execução já feita em 06/12" com estado conferido por `gh pr view`: promo-tarefas#1 (mergeada), Finance#772 (aberta), Supply#865 (aberta), DP#1042 (mergeada, vale 30 %), DP#1045 (aberta, feriados), Gifts#4529 (aberta), Champions#1079 (aberta), Finance#770 (fechada, incorporada à #750 aberta), Zapp#3714 (mergeada) | BRIEF-V1.3 "Execução já feita"; `gh pr view`/`gh pr list` em 06/12/2026 |
| 8 | 4.1 a 4.15 | **Bloco "v1.3 — trabalho no sistema"** em cada departamento, com sub-itens fixos: onde vê e faz as tarefas; robôs do quadro (coluna → robô → marca); tarefas que nascem para o time (nº da regra); acessos Bitrix hoje × proposta; ganho de trabalho manual; n8n hoje → o que muda; regras do Bitrix e correções | anexo-AUTOMACAO §3.1–§3.11 e §4; anexo-TAREFAS §3; ACESSOS-TELAS; anexo-GESTAO §4.10; N8N-N1..N5; MUDANCAS-E11 §5 |
| 9 | 4.1 | Inteligência de Dados fora da tabela da DD-88 → proposta Singu, decisão pendente; robôs de 1316/1320/1324 usam aplicativo removido | DD-88; VALIDACAO-TELAS §1 item 8 |
| 10 | 4.2 | Leads de ligação (473 de 474) não são clientes novos; telefonia cria lead para entrada e saída | RB3-02; VALIDACAO-TELAS V-43 |
| 11 | 4.3 | Teto do rodízio = **100 por semana por closer**; código 250 global, anel fixo, ligado por SQL direto → [DEFEITO] | FA-49 |
| 12 | 4.6 / 4.14 | "Só Compras e Logística pedem pagamento" + DP se o dono confirmar | MUDANCAS-E11 §5 (pergunta 10); DIV-G08, DIV-E04; DD-67; DEC-14 |
| 13 | 4.7 | Lalamove V2 [CONSTRUÍDO, SEM TESTE] → **[CONSTRUÍDO]** na corrida automática (240 arquivos de teste conferidos em `origin/main`); Loggi `homologada DEFAULT TRUE` → [DEFEITO] (conferido: `Loggi_Flow_V2/supabase/migrations/20251215123841_…sql:20`); corridas mínimas 70 × 100 × 50 e novato aprovado pelo código; formato do endereço | DIV-D11; DIV-D04; FA-50; perguntas 5 e 6 do E11; DEC-10, DEC-11 |
| 14 | 4.8 | Robôs 1530/1534/1538 da Entrada; alertas que iam a uma pessoa da TI passam aos papéis do Estoki | VALIDACAO-TELAS §1 item 6; anexo-AUTOMACAO §4 |
| 15 | 4.10 | RN-12 superada pela DD-39; Fast já tem agenda por máquina com teste (**[A CONSTRUIR] → [CONSTRUÍDO]**, arquivos conferidos em `origin/main`); `technical_sheets` existe com testes (FTPT **[A CONSTRUIR] → [PARCIAL]**); Fast com perda 5 % e reserva por técnica → [DEFEITO] | DIV-G06; DIV-B08; DIV-B11; FA-50 |
| 16 | 4.11 | Manuseio [CONSTRUÍDO, SEM TESTE] → **[CONSTRUÍDO]** com testes (4 arquivos conferidos em `origin/main`) | DIV-B09 |
| 17 | 4.13 | PRs: Finance #770 fechada sem merge e incorporada à #750; regra R-N1-01 (NF de venda depois da entrega; >3 dias = urgente); n8n da NF e da aprovação de pedidos (para em janeiro); contas Bling divergentes N1 × N2/N3 → DEC-03 | `gh pr view`; N8N-N1 §3; N8N-N1/N2 "Divergências" |
| 18 | 4.14 | Quadro Contas a Pagar com "mover = aprovar"; regras RB1-C10, RB1-C13, RB1-C09, RB1-C16, RB1-C01, RB3-04; teto do robô 1272 revogado; herdeiros contra o dono (DIV-C01, C02, C11); PR #772 e #865; FA-10 (folha fora do Finance; DP#1033 mergeada gera CNAB 400) | MUDANCAS-E11 §5 Parte 4; anexo-BITRIX24 §RB1/RB3/DIV; FA-10; `gh pr list` |
| 19 | 4.15 | DP: RB1-E01 (hora extra 55 % — pergunta 7), E02, E03, E04, E05, E06, E07, E08, E09, E13, E16; RB3-12; férias sem diretor (DIV-E01, conferido em `useFeriasAprovacao.ts`); vale 30 % [CONSTRUÍDO] (PR #1042, `limite.ts` conferido); n8n do vale com agenda solta e sem teto; Sentinela (LGPD). RH: RB1-E10, E14, E15. TI: RB1-E17; admin técnico sem dado de negócio; integrações como o Diretor; FA-55. Limpeza (pergunta 12; DIV-E08). **Marketing: a regra "180 dias" do disparo em massa marcada como superada pela ADR-007 "todos aptos"** | MUDANCAS-E11 §5 Parte 4; anexo-BITRIX24 §RB1; FA-46; FA-48; FA-55 |
| 20 | **Nova 4.16** | n8n por time: tabelas completas (fluxo, estado, o que faz hoje, herdeiro com marca e evidência, fonte com posição), regras novas e contradições por time, defeitos de segurança e dinheiro por time, divergências N1 × N2, placar N5 §7 — posições 1–170 (N1/N2) e 171–305 + arquivados (N3/N4/N5). Nenhum segredo copiado (busca por `http`, `sbp_`, `eyJ`, e-mail e telefone: 0) | `validacao/n8n/N8N-N1.md`…`N8N-N5.md`, lidos por dois agentes de apoio em 06/12/2026 |
| 21 | 4.16 | Códigos `D14`, `D26`, `D30`, `D31` soltos dos relatórios n8n trocados por `plano-Dnn` (8 ocorrências) | regra de numeração (BRIEF-V1.1 item 2) |

## 2. O que entrou na Parte 5 (`05-COLABORADORES.md`)

| # | Onde | O que mudou | Origem |
|---|---|---|---|
| 1 | Cabeçalho | + fontes v1.3 | BRIEF-V1.3 |
| 2 | **Nova 5.0** | Tabela por cargo (29 linhas): sistema · quadro (DD-88), tarefas que chegam sozinhas (regras), o que o robô faz, o que sobra, acesso no Bitrix hoje, proposta de acesso; tarefas delegadas (107) passam ao kanban do cargo | MUDANCAS-E11 §5 Parte 5; anexo-TAREFAS §3; anexo-AUTOMACAO §3–§4; ACESSOS-TELAS; anexo-GESTAO §2.2, §4.10 |
| 3 | 5.0 | Ganho por papel: ~158 → ~37 toques por pedido (−77 %), ~4 h por pedido; volume NÃO MEDIDO | anexo-AUTOMACAO §4 |
| 4 | 5.0 | Tipos de contrato (RB1-E12); proposta com remuneração variável do Task Gifts (RB1-E11; DIV-E05; pergunta 11); contas do Bitrix a decidir antes do corte | MUDANCAS-E11 §5 Parte 5; anexo-GESTAO §2.2, §6 |
| 5 | 5.2 Closer | teto 100/semana por closer; código 250 global [DEFEITO] | FA-49 |
| 6 | 5.6 Faturamento (Clarkson) | correção da trava PIX e da alçada na PR Finance #772 (aberta) | `gh pr view 772` |
| 7 | 5.4 Comprador | "Pedir pagamento" por OC na PR Supply #865 (aberta, RB-008) | `gh pr view 865` |
| 8 | 5.7 DP | teto de 30 % do vale [CONSTRUÍDO] (PR DP #1042 mergeada; antes 40 %) | `gh pr view 1042` |
| 9 | 5.7 TI | pessoa única na produção bancária, nos fluxos n8n e no QR (FA-55) | FA-55 |
| 10 | 5.10 Ausência e saída | estado [A CONSTRUIR]: ninguém ouve o desligamento; "revogar acessos" é caixa de marcar; 2 ex-colaboradores ativos no Bitrix | FA-07 |
| 11 | 5.13 | DP entre quem pede pagamento, se o dono confirmar | pergunta 10 do E11; DIV-G08, DIV-E04 |

## 3. Conferências feitas nesta edição (só leitura)

- `gh pr view/list` em 06/12/2026: promo-tarefas#1, Finance#770/#750/#772, Supply#865, DP#1042/#1045/#1033, Gifts#4529, Champions#1079, Zapp#3714.
- `git -C ~/projetos/<Repo> cat-file/grep origin/main` (fetch em 06/12/2026): Fast `CalendarTimeline.tsx`, `useSchedulingData.test.tsx`, `packagingService.test.ts`, `PackagingKioskPage.error.test.tsx`, `tests/e2e/packaging.spec.ts`, `technical_sheets` em migrations; Loggi `homologada BOOLEAN DEFAULT TRUE` (`20251215123841_…sql:20`); DP `useFeriasAprovacao.ts` (gestor → RH, sem diretor) e `adiantamento-salarial/limite.ts`; Lalamove 240 arquivos de teste.
- As demais evidências arquivo:linha vêm dos anexos e dos relatórios N8N/BX e **não foram reconferidas uma a uma**.

## 4. O que NÃO apliquei e por quê

| Achado | Motivo | Para onde vai |
|---|---|---|
| Registrar a DD-88 na Parte 10; numerar as 13 perguntas do E11; CONFLITO RN-18 × plano-D16; marcar RN-12 superada no glossário | Pertence à Parte 10 (E10); nos meus capítulos as perguntas aparecem como "pergunta n do E11" com o DEC-xx correspondente | `10-DECISOES-E-GLOSSARIO.md` |
| Corrigir a DD-41 ("100 por semana" → "por closer") e a DD-52 (b) | Parte 10 | `10-DECISOES-E-GLOSSARIO.md` (FA-49) |
| Regra "180 dias" do disparo em massa em `A-CATALOGO:631` e `02-FONTES:51` | Outros capítulos; aqui só marquei a 4.15 | A-CATALOGO e 02-FONTES (FA-46) |
| Itens do E11 para Partes 3, 6, 7, 8, 8-B, 9 (P03–P43, pontes no Bitrix, Hello, malha de eventos, placar de herança) | Outros capítulos | conforme `MUDANCAS-E11.md` §5 |
| Inteligência de Dados, Marketing, Importação e Manutenção sem quadro na DD-88 | Não decidido pelo dono; registrei como "decisão pendente — ver Parte 10.2" sem número | Parte 10.2 (E10 numera) |
| Possível lacuna de leitura de ~15 fluxos não arquivados entre "CALC – Vendas Mensais" e "cerebro-pendencias" (numeração N1 × N2) | NÃO VERIFICADO; citado na 4.16.1 "Divergências" | quem refizer a leitura n8n |
| `validacao/MUDANCAS-E12.md` (robôs das telas) | Não existia em 06/12/2026 durante esta edição | próxima versão |
| Hora extra "50 % fixo no DP V3" | Afirmação do E11/B1; arquivo exato não reconferido — marcado NÃO VERIFICADO | — |
| Conferir no DP V3 os tipos de contrato (RB1-E12) | Não conferido — NÃO VERIFICADO | — |
