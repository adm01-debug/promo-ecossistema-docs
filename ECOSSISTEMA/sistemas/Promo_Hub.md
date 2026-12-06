# Dossiê — Promo Hub (PROMO-HUB / Promo_Hub_V1)

> Levantamento somente leitura em 2026-12-06. Sistema **sem repositório ativo** e **sem uso em produção**.
> Existem duas coisas diferentes com o nome "Promo Hub": (A) o monorepo PROMO-HUB de dez/2025 (abandonado) e
> (B) um protótipo Lovable "PromoHub V2 – Central de Operações 360°" de set/2026 (só tela com dados falsos).

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Hub / PROMO-HUB / "Unified Business Suite" | `ARCHITECTURE.md:1` (cópia no servidor) |
| Repositório (A) | `adm01-debug/PROMO-HUB` (privado), criado 2025-12-15; último commit de código 2026-01-19 (série de commits "rm"); depois só `AGENTS.md`/`.hermes.md` em 2026-08-18 (`6abf3456`) | `gh api repos/adm01-debug/PROMO-HUB/commits` |
| Clone local | **não existe** em `~/projetos` | `ls ~/projetos` |
| Protótipo (B) | `Promo_Hub_V1` (Lovable, template `tanstack_start_ts_2026-05-12`, arquivos de 2026-09-08) | servidor `90 - Código - Versões Antigas\Projetos Lovable\Promo_Hub_V1\Promo_Hub_V1.zip` → `.lovable/project.json` |
| URL de produção | nenhuma encontrada — NÃO VERIFICADO | — |
| Supabase | (A) Lovable Cloud próprio (id não anotado); (B) nenhum — protótipo sem banco | `CONSOLIDATION_PLAN.md` §2; `src/components/OrderKanban.tsx:70-104` (mock) |
| Departamento dono | "(a preencher)" | servidor `40 - SISTEMAS\Promo Hub\LEIA-ME.txt` |
| Quem usa | ninguém (não há uso real) | — |

Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Hub\`: `01 - Ideias e Requisitos`, `02 - Planos e Análises`,
`03 - APIs e Integrações` estão **vazias**; só há `LEIA-ME.txt` e `90 - Código - Versões Antigas` (cópia do
`PROMO-HUB-main` e do `Promo_Hub_V1`).

## 2. Papel no ecossistema

**(A) PROMO-HUB (dez/2025)** foi a primeira tentativa de juntar todos os sistemas departamentais num único app
("monorepo") com gamificação em tudo: 12 módulos em `apps/` — Task Gifts (`/tasks`), SalesPro CRM (`/sales`),
Finance Hub (`/finance`), Fast Gravações (`/gravacoes`), Gifts Store (`/store`), Zapp Web (`/zapp`), Loggi Flow
(`/loggi`), HR-DP (`/hr-dp`), My Place (`/my-place`), Estoki (`/estoki`), Match (`/match`) e Bitrix24 Action
(`PROMO_HUB_INVENTORY_COMPLETE.md:52-67`). A decisão posterior foi **abandonar o monorepo** e desenvolver cada
sistema em repositório próprio ("The monorepo approach was abandoned due to integration complexity; development moved
to standalone repositories" — `~/Acervo-IA/memorias-claude/Ti01/projects/GITHUB - PROMO BRINDES/overview.md`).
Ficou pendente migrar ~18.349 linhas de melhorias do monorepo para os repositórios individuais, principalmente Zapp Web
(mesma memória, "On the horizon").

**(B) Promo_Hub_V1 (set/2026)** é um protótipo visual de **painel central de pedidos** ("Central de Operações 360°"):
um kanban onde cada pedido passaria pelos sistemas na ordem Champions → Finance → Supply/Estoki → Fast Grava → Loggi
Flow → Concluído (`src/types/order.ts:29-36`). Os dados são **gerados aleatoriamente** e os cartões andam sozinhos
por temporizador (`src/components/OrderKanban.tsx:70-104, 144-178`). Não há banco nem integração.

**O que NÃO é responsabilidade dele:** hoje, nada. Pela arquitetura aprovada, o acompanhamento de etapa do pedido é do
**Promo Champions V2.1** (dono do pedido); um "hub" de acompanhamento separado conflitaria com esse papel.

## 3. Funcionalidades

### (A) PROMO-HUB — rotas documentadas (dez/2025) — todas [PARCIAL/ABANDONADO]
Fonte: `PROMO_HUB_INVENTORY_COMPLETE.md:659-741` (cópia em `~/projetos/_tmp/claude/manual/ps/copias/hub/`).

| Grupo | Rotas |
|---|---|
| Núcleo | `/`, `/auth`, `/profile`, `/settings`, `/not-found` |
| Módulos | `/tasks`, `/sales`, `/finance`, `/gravacoes`, `/gravacoes/new-job`, `/store`, `/loggi`, `/zapp/*`, `/hr` |
| Gamificação | `/achievements`, `/shop`, `/duels`, `/quiz`, `/trails`, `/trails/:id`, `/mentorship`, `/social`, `/stats`, `/events/:id` |
| Gestão | `/admin`, `/manager`, `/executive`, `/bi`, `/bi-executive`, `/analytics`, `/reports`, `/audit`, `/access-management`, `/quest-builder`, `/quiz-admin`, `/shop-admin` |
| Zapp (17) | `/zapp`, `/zapp/conversas`, `/zapp/contatos` (reais no protótipo); `/zapp/templates`, `/automacoes`, `/campanhas`, `/respostas-rapidas`, `/atendentes`, `/filas`, `/tags`, `/horarios`, `/relatorios`, `/bi`, `/bitrix24`, `/webhooks`, `/configuracoes`, `/logs` = **placeholder** |
| Outros | `/bitrix24`, `/attendance`, `/onboarding` |

Edge functions documentadas (42) — `PROMO_HUB_INVENTORY_COMPLETE.md:329-394`: IA (`ai-insights-generator`,
`analise-preditiva`, `anomaly-detection`, `churn-risk-predictor`, `deal-probability`, `expert-agent`, `lead-scoring`,
`ml-predictions`, `next-best-action`, `predictive-revenue`, `smart-recommendations`, `time-series-forecast`,
`user-segmentation`); WhatsApp (`evolution-api`, `evolution-webhook`, `zapp-assistant`, `conversation-analytics`);
integrações (`bitrix24-integration`, `bitrix24-oauth`, `bitrix24-sync`, `elevenlabs-stt`, `elevenlabs-tts`); alertas
(`access-denied-alerts`, `activity-goal-alerts`, `check-lead-sla`, `detect-at-risk-deals`, `gerar-alertas`,
`kpi-alerts`, `sdr-consecutive-alerts`, `send-alert-notifications`); operacionais (`auto-reassign-inactive`,
`create-operator`, `create-stagnant-tasks`, `executar-relatorios`, `finance-assistant`, `finance-coaching`,
`finance-predictions`, `logistics-assistant`, `route-optimization`, `sales-assistant-chat`, `salesperson-coaching`,
`technical-assistant`, `update-operator`). Banco: 122 tabelas, 64 migrations (`:396-551`, `:858-873`).

### (B) Promo_Hub_V1 — protótipo [PARCIAL: só tela, dados falsos]
| Rota | O que faz | Status |
|---|---|---|
| `/` (`src/routes/index.tsx`) | Cabeçalho "PromoHub V2 – Central de Operações 360°", KPIs fixos ("R$ 84.320,00", "2 atrasados"…) (`index.tsx:18-23`), busca, filtros Todos/Urgentes/Atrasados, central de notificações, kanban de pedidos com arrastar-e-soltar, modal de detalhe com histórico | [PARCIAL] mock |

Entidade `Order` (`src/types/order.ts:3-21`): cliente, nº do pedido, data, valor, status, `systemSource` (ex.
"PROMO CHAMPIONS V2"), prioridade, previsão de entrega, responsável, histórico (status, data, usuário, nota).

## 4. Ciclo de vida (só no protótipo B)
`pending` "Aguardando — Novos pedidos do Promo Champions" → `finance` "Validação Promo Finance" → `supply` "Promo Supply
/ Estoki" → `production` "Fast Grava / Personalização" → `logistics` "Loggi Flow V2" → `done` "Pedido entregue ao
cliente" (`src/types/order.ts:1, 29-36`). Transição: arrastar o cartão ou temporizador aleatório
(`OrderKanban.tsx:144-178, 217-236`). **Não há etapa de Design/OS** nesse desenho.

## 5. Perfis
(A) Admin / Manager / Salesperson com RLS (README do PROMO-HUB, tabela "Segurança"). (B) nenhum login.

## 6. Integrações
| Integração | Status | Evidência |
|---|---|---|
| Bitrix24 (OAuth, sync) — monorepo | [PARCIAL/abandonado] | `ARCHITECTURE.md` (estrutura `src/integrations/bitrix24/`), inventário `:574-582` |
| Evolution API (WhatsApp) — monorepo | [PARCIAL/abandonado] | inventário `:584-603` (`useEvolutionAPI.ts`) |
| ElevenLabs (voz) | [PARCIAL/abandonado] | inventário `:356-363` |
| Champions/Finance/Supply/Estoki/Fast/Loggi — protótipo B | [PLANEJADO] só rótulos | `OrderKanban.tsx:71` (lista fixa de nomes de sistemas) |

## 7. Linha do tempo no processo
Não participa de nenhuma etapa real. O protótipo B desenha a ideia de uma **torre de controle** do pedido após o
fechamento no Champions, passando por Financeiro → Compras/Estoque → Produção → Logística.

## 8. Planejado e não feito / conflitos
- Migrar as melhorias do monorepo para os repos individuais (~18.349 linhas, principalmente Zapp) — NÃO VERIFICADO
  se foi feito.
- O protótipo B **conflita** com o papel do Promo Champions (acompanhar a etapa do pedido é do Champions) e **omite**
  Design (fechamento de OS) e Logística de entrada/triagem do fluxo aprovado.
- Pastas `01/02/03` do servidor vazias: não há requisito escrito.

## 9. Equivalente no Bitrix24
Nenhum específico. O kanban do protótipo B lembra o funil de Negócios/Pedidos do Bitrix — NÃO VERIFICADO.

## 10. Fontes
- Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Hub\` (`LEIA-ME.txt`, `90 - Código - Versões Antigas\PROMO-HUB-main\PROMO-HUB-main\{README,ARCHITECTURE,CONSOLIDATION_PLAN,PROMO_HUB_INVENTORY_COMPLETE,AGENTS}.md`, `Projetos Lovable\Promo_Hub_V1\Promo_Hub_V1.zip`) — cópias em `~/projetos/_tmp/claude/manual/ps/copias/hub/`.
- GitHub `adm01-debug/PROMO-HUB` (metadados e últimos commits via `gh api`).
- `~/Acervo-IA/memorias-claude/Ti01/projects/GITHUB - PROMO BRINDES/overview.md`; conversas claude/Ti01 de 2025-12-16 (TASK GIFTS, STORE, DP, ESTOKI, MATCH, SALES PRO, MY PLACE, FINANCE HUB).
