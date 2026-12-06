# MUDANCAS-E13 — v1.3: jornada (Parte 3) e estado real / plano (Parte 9) (06/12/2026)

Editor E13. Arquivos editados: **só** `capitulos/03-JORNADA-DO-PEDIDO.md` e `capitulos/09-ESTADO-REAL-E-PLANO.md`. Cópias de antes:
`validacao/e13/03-antes-E13.md` e `validacao/e13/09-antes-E13.md`.

## 0. Como foi feito (reprodutível)

Seis extrações por passo, somente leitura, em `validacao/e13/` (publicáveis em `fontes/`):

| Arquivo | Insumo | Conteúdo |
|---|---|---|
| `n8n-A.md` | `validacao/n8n/N8N-N1.md`, `N8N-N2.md` | 170 fluxos: 103 na jornada, 67 fora; achados gerais |
| `n8n-B.md` | `N8N-N3.md`, `N8N-N4.md`, `N8N-N5.md` | 160 fluxos: 87 na jornada, 73 fora; totais do n8n (305 = 137/117/51) |
| `bitrix-robos.md` | `bx2/ROBOS/*.md`, `bx2/VALIDACAO-TELAS.md` | robôs por passo (241 modelos/robôs simples na jornada); 22 correções gerais; V-01..V-52 |
| `automacao-tarefas.md` | `anexo-AUTOMACAO-POR-ETAPA.md`, `anexo-TAREFAS-KANBAN-CALENDARIO.md` | robô por coluna, travas, tarefa, time, sistema e Zapp por passo; transversais; 6 divergências |
| `plano-rb.md` | `anexo-PLANO-REPLICACAO-BITRIX.md` | RB por passo (150 em passos + 74 sem passo = 224), ondas, 48 lotes, DEC-01..19, corte, prova |
| `falhas-fa.md` | `anexo-FALHAS-E-LACUNAS-DA-ARQUITETURA.md` | FA por passo (36) + transversais (20) = 56; os 15 mais graves |

A seção 3.11 é gerada por `validacao/e13/gera_311.py` (cabeça fixa em `secao-3.11-cabeca.md`; 3.12 a partir de `MUDANCAS-E11.md`).
PRs conferidas com `gh pr view`/`gh pr list` em 06/12/2026 à noite. Código conferido em `origin/main` do Fast (6 arquivos).

## 1. Aplicado em `03-JORNADA-DO-PEDIDO.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| Fase 1, prazos | "retorno do orçamento ao cliente em 4/24/48 h (BizProc 4852)" → prazo para o orçamento **sair da fila (ser montado)**; 4852 manual, nenhum robô o chama; não é follow-up; pergunta ao dono (DEC-06) | E11 Parte 3 P07; RB2-06, RB1-A01, DIV-A13; `ROBOS-RESUMO.md` §2 item 2; BX-B2 D-07 |
| P31 HOJE | "fila só por técnica — estúdio, máquina e capacidade [A CONSTRUIR]" → ordem com máquina e calendário por máquina [CONSTRUÍDO] (`CalendarTimeline.tsx:263`, `useSchedulingData.test.tsx`, conferidos); 50 postos/15 tipos, reserva e capacidade [A CONSTRUIR] | E11 Parte 3 P31; DIV-B08; RB3-10, RB1-B08 |
| P32 HOJE | "o Fast tem só o cadastro básico" → `technical_sheets` [CONSTRUÍDO] com testes (conferidos); parâmetros estruturados [A CONSTRUIR] | E11 Parte 3 P32–P33; DIV-B11 |
| P33 HOJE | tarefa de embalagem "[CONSTRUÍDO, SEM TESTE]" → [CONSTRUÍDO] (4 arquivos de teste conferidos) | E11 Parte 3 P32–P33; DIV-B09 |
| Antes da 3.0 | aviso "Novo na v1.3" apontando 3.11 e 3.12 | — |
| **3.11 (nova)** | Mapa por passo P01..P45 + P32b com 6 cabeçalhos fixos: fluxos n8n (tabela com id, ativo, o que faz, defeito, herdeiro, RB, fonte — 190 linhas), robôs do Bitrix na tela (151 linhas), robôs-alvo e travas (269), tarefas DD-88 com time/sistema/Zapp (57), cartões RB (150 distintos), FA (36 distintos); 3.11.0 com 15 achados do Bitrix (B-01..B-15), 19 padrões do n8n (N-01..N-19) e o motor/divergências do alvo | N8N-N1..N5; bx2/ROBOS; VALIDACAO-TELAS; anexos de automação, tarefas, replicação e falhas |
| **3.12 (nova)** | Tabela "PARA OUTROS CAPÍTULOS — Parte 3" do E11 inteira (P03–P05 … P27/P41/P43), com aviso de que RB1-/RB2-/RB3- são regras do Bitrix e não cartões RB-nnn | `MUDANCAS-E11.md` §5 |

Marcas dos passos (índice da 3.0): **nenhuma mudou** (só partes de P31, P32, P33).

## 2. Aplicado em `09-ESTADO-REAL-E-PLANO.md`

| Trecho | Antes → depois (1 linha) | Origem |
|---|---|---|
| 9.1 "Em andamento" | Finance #770 aberta; expurgo "PR não localizada (NÃO VERIFICADO)" → #770 fechada e incorporada à #750, #776 aberta; expurgo desligado e aplicado (#3714) | `gh pr view` 06/12 |
| 9.1 (novos itens) | executado em 06/12; plano novo = replicação (224 RB, ondas 0–8, 48 lotes, DEC-01..05); legado lido (305 fluxos; 457 funis) | BRIEF-V1.3; plano-rb; ROBOS-RESUMO |
| 9.2 | + recontagem v1.3 (nenhuma marca muda; P10/P23/P02 com PRs; partes P31/P32/P33 → [CONSTRUÍDO]) + placar de herança do Bitrix (254 linhas 31/7/118/65/33; 38 regras 9/4/10/13/0 +2) | E11 Parte 9; anexo Bitrix §7.1 |
| 9.3 C1, C6 | + correção em PR (Gifts #4529, RB-033; Supply #865, RB-008) | `gh pr view` |
| 9.4 | tabela de ondas 0–5 → **ondas 0–8 do plano de replicação** (cartões, com migration, sistemas, o que destrava, conexões C-nn, onda da v1.2, estimativa); 48 lotes por sistema; DEC-01..05 aprovadas + DEC-06..19 pendentes; corte por área; antes de desligar o Bitrix (E11); cartões de prova; legado → requisito; o que não se constrói; tabela antiga guardada para rastreio | anexo de replicação §0, §2–§8; BRIEF-EXECUCAO; E11 Parte 9 |
| 9.4 "Espinha de eventos" | DP "Onda 5" → Onda 0 (RB-006) | plano-rb |
| 9.4.1 | Expurgo → [CONSTRUÍDO] desligado e aplicado; Carteira + Singu #557/#561; Pagamento a fornecedor + Finance #772 e Supply #865 + divergência chave PIX no Finance × Singu | `gh pr view`; corpo das PRs |
| 9.5 Zapp | expurgo "em andamento" → desligado e aplicado | #3714 |
| 9.6 | nota sobre "Onda 0/0.5"; linha do expurgo → resolvido + vigiar #3709; + 4 linhas: senhas SIP pelo MCP do Bitrix, `PIX - Validacao` sem filtro, 118 webhooks em robôs (12 de teste ativos), chave Lalamove em 9 fluxos e receptores que aprovam tudo | E11 Parte 9; N8N-N3/N4; ROBOS-RESUMO |
| **9.7 (nova)** | 12 linhas de PR com link, estado, CI e o que falta | `gh pr view` 06/12 |
| **9.8 (nova)** | os 15 FA mais graves com horizonte, "só o dono" e estado hoje (FA-45 resolvido) + resumo dos 41 restantes e do que deu certo | anexo de falhas §1, §4–§6 |

## 3. Não aplicado (e por quê)

- **E11 "PARA OUTROS CAPÍTULOS" das Partes 2, 4, 5, 6, 7, 8-B e 10**: não são capítulos do E13.
- **Para a Parte 10 (decisões/glossário)** — divergências achadas nesta edição: (a) DEC-05 aprovada "O.S. fechada guardada no Design" × recomendação do anexo "interna → Fast; externa e fabricado → Supply" (compatíveis se o Design guarda e envia; confirmar no RB-068); (b) Finance #772 guarda a chave PIX no Finance × RB-015/DD-43 (ficha do fornecedor no Singu); (c) evento Lux → Singu com dois nomes (`empresa.icp_captada` × `empresa.icp_encontrada`); (d) regra 30 marcada P39→P42 × robô da NF de venda em P40; (e) alçada escrita "analista **ou** coordenadora até R$ 5.000" em `anexo-AUTOMACAO-POR-ETAPA.md:198` × "analista; acima só coordenadora" (DD-43); (f) "19 decisões travam 45 cartões" × 46 contados.
- **Para o `anexo-PLANO-REPLICACAO-BITRIX.md`** (não é do E13): §9 põe o N2-163 (Normalizador do Singu) na faixa de NF; 43 fluxos sem cartão (18 do N1/N2 e 25 do N3–N5, 15 da premiação de vendas P44) — falta cartão ou decisão "não construir"; a comissão (P44) não tem robô nem regra numerada; o P32b não tem regra de tarefa.
- **Para o `08b-N8N-AUTOMACOES.md`**: os 19 padrões N-01..N-19 da 3.11.0 e a lacuna de numeração N1×N2 (posições 71–85, lidas no N5).
- **Para o anexo do Bitrix**: achado novo da leitura de tela — bloco «TIPO DE ENTREGA» desligado no robô 736 pode impedir a criação de Itens 2054/Planejamento 1452 no ganho (NÃO VERIFICADO em execução); robô 1844 com +2%; defeitos 4074/1846/2208/2016/1206.
- Nomes de pessoas além de nome + cargo dos relatórios-fonte (lista de responsáveis do Bitrix) não foram copiados para os capítulos fora do que as extrações já traziam com cargo.
- Contagem de robôs por passo na 3.11 é por **linha** (uma linha pode agrupar vários modelos de etapa, ex.: P32 = 10 linhas para 86 modelos); o total por modelo está em `bitrix-robos.md`.
- FA-53 (WhatsApp parado) não foi reconferido nesta edição (NÃO VERIFICADO); aplicação em produção das migrations da Singu #557 e deploy da edge do DP #1042: NÃO VERIFICADO.

## 4. Verificação

- Seção 3.11 e 9.x: busca por `https?://` fora dos links do GitHub, `atomicabr`, `sbp_`, `eyJ…`, caminhos de webhook: 0 ocorrências de segredo (os ids de fluxo n8n são identificadores, não credenciais).
- Busca por código de decisão solto (`D-nn`/`Dnn`) nas partes novas: só códigos de achado já existentes (ex.: `COB-C3 D06`, `RB1-D06`), nenhum de decisão.
- Cobertura: 224/224 RB (150 em passos + 74 na Parte 9 por onda/lote/corte); 56/56 FA (36 em passos + 15 graves na 9.8 + resumo dos restantes); 190 linhas de fluxo n8n em passos, os de fora da jornada listados nas extrações.
- Evidências novas conferidas em `origin/main` (Fast_Gravacoes_V2, 06/12/2026): `src/components/calendar/CalendarTimeline.tsx:263`, `src/features/jobs/hooks/useSchedulingData.test.tsx`, `src/features/packaging/services/packagingService.test.ts`, `src/features/packaging/types/packaging.schema.test.ts`, `src/pages/PackagingKioskPage.error.test.tsx`, `tests/e2e/packaging.spec.ts`, `src/hooks/technical-sheets/useTechnicalSheetVersions.test.tsx`, migration `20251213164630_…sql` (cita `technical_sheets`).
