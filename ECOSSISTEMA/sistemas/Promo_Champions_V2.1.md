# Dossiê — Promo Champions V2.1 (CRM do vendedor)

> Levantado em 06/12/2026, somente leitura. Repo `~/projetos/Promo_Champions_V2.1`, `origin/main` = `358f1da28b` (2026-12-06,
> "fix: gravação de ligação para de vazar entre vendedores (#1075)").
> Legenda: **[REAL]** = implementado e ligado (rota + UI + dados/edge) · **[PARCIAL]** = existe mas incompleto, sem produtor,
> sem consumidor ou sem configuração provada · **[PLANEJADO]** = só em plano/doc/conversa · **NÃO VERIFICADO** = não consegui provar.
> Caminhos relativos ao repo, salvo indicação. Nenhum SQL foi executado; números de linhas de tabela vêm do inventário
> `inventario/estado/banco.json` (medido em 2026-11-12T14:07Z, antes das migrations de Supply/Crédito/Design) e de
> `docs/DECISOES_PENDENTES_DO_DONO.md` (medido em 02/12/2026).

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Champions V2.1 ("Sales Arena" / "Sales Performance Platform") | `README.md:1-3`, `docs/DOCUMENTACAO_SISTEMA.md:1` |
| Repositório definitivo | `adm01-debug/Promo_Champions_V2.1` (público), branch `main` | `AGENTS.md:51` (§6) |
| Versões anteriores | `Promo_Champions_V1` (05/2026), `promo-champions-v2` (05/2026, Lovable), "Sales Pro"/"SalesPro CRM" (03/2026) | `~/Acervo-IA/sistemas/promo-champions/LEIAME.md` (tabela de versões); servidor `90 - Código - Versões Antigas\Github - Versões\` |
| Último commit da main | `358f1da28b` 2026-12-06 | `git log -1 origin/main` |
| URL de produção | `https://promo-champions-v2-1.vercel.app` (Vercel, deploy automático no merge) | `docs/agentes/vercel-deploy.md:9`, `AGENTS.md` §5.10 |
| Supabase | `usyxfpqlsspldubptrdl` (canônico). O banco antigo `rapjswienfhkobhlamxb` **não** é mais deste repo | `AGENTS.md` §7; `docs/estado/IDENTIDADE_BANCO_2026-09-13.md` |
| Stack | Vite + React 18 + TS + Tailwind/shadcn + TanStack Query + React Router; Supabase (Postgres 17.6, RLS, Auth, Edge Deno); Vitest/Playwright | `AGENTS.md` §6, `banco.json` resumo |
| Tamanho | 186 `path=` em `src/routes/AppRoutes.tsx`; **179** edge functions com `index.ts`; **767** migrations; 405 tabelas `public`, 382 triggers, 32 crons (11/2026) | contagem `ls`/`grep`; `banco.json` resumo |
| Departamento dono | Comercial | servidor `40 - SISTEMAS\Promo Champions\LEIA-ME.txt` ("DEPARTAMENTO QUE ATENDE: Comercial") |
| Quem usa | Vendedor/Closer, SDR (pré-vendas), LDR, Gestor comercial (manager), Administrador; Financeiro só indiretamente (decisão de crédito entra por webhook) | enums `app_role` e `salesperson_role` (`src/integrations/supabase/types.ts`), servidor `01 - Ideias e Requisitos\Departamento - Comercial\{Closer,SDR,LDR}` |
| **Situação de uso** | **Sem operação real.** Em 02/12/2026: 957/957 vendas, 101/101 clientes, 124/124 contas e 574/575 cotações são massa de teste/demonstração; última atividade real 15/08/2026; 385 pedidos vêm do teste automatizado do CI | `docs/DECISOES_PENDENTES_DO_DONO.md:343-376` |

---

## 2. Papel no ecossistema e fronteiras

**Papel aprovado pelo dono:** Champions é o **centro e dono do pedido**: o vendedor envia o orçamento ao cliente, transforma
orçamento em pedido, acompanha a etapa do pedido, faz pós-venda e vê metas, ranking, comissão e histórico de vendas/pedidos;
os demais sistemas recebem dele e devolvem status (`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`).

**O que o código entrega hoje:** um CRM de vendas muito amplo (pipeline, cadências, discador, IA de coaching, BI por papel,
gamificação "Race Arena", comissões, metas, Customer Success) com **três fios de integração de negócio realmente
codificados**: (1) recebe orçamentos do Promo Gifts V4; (2) pedido da primeira venda → análise de crédito no Promo Finance →
decisão de volta; (3) item de pedido → Promo Supply (compra). Também recebe espelho de designs do Promo Design. O
"acompanhamento de etapas do pedido" existe como tela, mas **nenhum sistema devolve status de produção/entrega** (ver §4.4).

**Não é responsabilidade dele (fronteiras declaradas):**
- Cadastro/enriquecimento de empresas e contatos → SINGU / Promo Lux ("melhorias de cadastro de empresas não podem ir para o
  repositório do promo-champions", `ecossistema-sistemas.md`).
- Catálogo, gravações, preço e montagem do orçamento → Promo Gifts V4.
- Criação de arte/mockup e fechamento de OS → Promo Design.
- Compra/fornecedor → Promo Supply; crédito, boleto, NF, cobrança → Promo Finance; estoque físico → Estoki; frete/entrega →
  Loggi/Lalamove; WhatsApp → Zapp Web V2 (decisão do dono).

**Conflitos de responsabilidade visíveis no código (sobreposições):**
- Champions tem **CPQ próprio** ("Novo CPQ" / "Configurar Proposta (CPQ)") que cria cotação com itens a partir da tabela local
  `products` (17 linhas) — `src/pages/Orcamentos.tsx:190-192,277-282`; `src/hooks/useQuotes.ts:165-171`. Sobrepõe o Gifts.
- Telas `/produtos`, `/fornecedores`, `/comparador-precos`, `/estoque`, `/evolucao-precos`, `/inteligencia-compras` com tabelas
  locais (`products`, `suppliers`, `supplier_products`, `inventory_levels`, `stock_movements`) — sobrepõem Gifts, Supply e Estoki
  (`src/pages/Estoque.tsx` usa `useInventoryLevels`/`useStockMovements` → `src/hooks/useInventory.ts:31`).
- WhatsApp enviado **direto pela Evolution API (instância `wpp2` na VPS)**, não pelo Zapp Web V2 (§6).
- Bitrix24: o agendamento de hora em hora foi **retirado** na `main` em 05/12/2026; funções, rota e tabelas continuam no projeto (§6.7; C7, v1.5).

**O que sai e o que fica (plano 01, CH-40 a CH-46, 26/11/2026) (C7, v1.5; C7-A-01):** saem do Champions o catálogo e o preço de produtos (vão para o Gifts), fornecedores, previsão de demanda e inteligência de compras (Supply; cadastro de fornecedor no Singu, D34), o estoque e os 3 gatilhos que mexem em estoque a cada venda (`tr_manage_stock`, `tr_handle_stock_on_sale`, `tr_update_product_stock` → Estoki), ICP, pontuação e fonte de leads, deduplicação e enriquecimento (Singu/Lux) e a tela do Bitrix24. **Ficam** no Champions, por serem histórico de venda: curva ABC de clientes, ranking de produtos mais vendidos, mapa de clientes, territórios, comissão, metas, ranking e gamificação. **Como retirar:** primeiro a tela sai do menu; os dados ficam só para leitura; apagar só depois de 30 dias sem uso e com OK do dono. **[A CONSTRUIR]** — em 07/12/2026 todas essas telas ainda estão no menu (`src/components/layout/sidebar/sidebarMenuData.ts`) e o gatilho `tr_manage_stock` continua no `supabase/schema.sql` (fonte: `fontes/C7-A.md`).

---

## 3. Funcionalidades exaustivas

### 3.1 Todas as rotas (`src/routes/AppRoutes.tsx`)
Guardas: `<Manager>` = admin ou gestor; `<Admin>` = só admin (`src/routes/routeAccess.ts:1-10`). Sem guarda = qualquer
usuário logado (inclui vendedor). Estado: **[REAL]** = página ligada a dados; quando a tabela de apoio tinha 0 linhas em 11/2026
marco **[PARCIAL]** (nunca usado / sem produtor).

**Públicas / fora do layout**
| Rota | Tela | O que faz | Estado |
|---|---|---|---|
| `/auth` (l.222) | Auth | Login (e-mail/senha; WebAuthn/passkey via `webauthn`; MFA) | [REAL] |
| `/reset-password` (l.223) | ResetPassword | Troca de senha (`send-password-reset`) | [REAL] |
| `/embed/report/:token` (l.226) | EmbedReport | Relatório embutido por token público (`report-embed-public`) | [REAL] |
| `/race-arena/tv` (l.229) | RaceArenaTV | Telão da corrida de vendas | [REAL] |
| `/race-arena/spectator/:seasonId` (l.239) | RaceSpectator | Modo espectador da temporada | [REAL] |

**Dashboards**
| Rota | Tela | O que faz | Estado |
|---|---|---|---|
| `/` → `/dashboard/visao-geral` (l.253) | — | Redireciona | [REAL] |
| `/dashboard`, `/dashboard/:section` (l.256-257) | Index | Painel principal por seção | [REAL] |
| `/sdr` (l.260) | SDRDashboard | Painel do SDR | [REAL] |
| `/closer` (l.261) | CloserDashboard | Painel do Closer | [REAL] |
| `/dashboard-custom` (l.262) | DashboardCustom | Painel montável | [REAL] |
| `/vendedor/:id` (l.263) | VendedorDashboard | Painel individual do vendedor | [REAL] |
| `/docs` (l.265) | Docs | Documentação interna | [REAL] |

**Operação de venda (CRM core)**
| Rota | Tela | O que faz | Estado |
|---|---|---|---|
| `/vendas` (l.268) | Vendas | Lista de negócios/vendas (`sales`) | [REAL] (dados de teste) |
| `/clientes` (l.269) | Clientes | Carteira de clientes, previsões, ICP | [REAL] |
| `/produtos` (l.270) | Produtos | Catálogo local (`products`, 17 linhas) | [PARCIAL] — sobrepõe Gifts |
| `/pipeline` (l.271) | Pipeline | Kanban de negócios (colunas §4.3) | [REAL] |
| `/kanban-clientes` (l.272) | KanbanClientes | Kanban de clientes | [REAL] |
| `/mapa-clientes` (l.273) | MapaClientes | Mapa (Leaflet, `geocode-proxy`) | [REAL] |
| `/calendario` (l.274), `/agenda` (l.441) | Calendario, Agenda | Agenda de atividades | [REAL] |
| `/portfolio` (l.275, Manager) | Portfolio | Carteira por vendedor, roteamento | [REAL] |
| `/atividades` (l.285) | Atividades | Ligações, e-mails, reuniões, WhatsApp (`activities`, 2.229 linhas) | [REAL] |
| `/tarefas` (l.291) | Tarefas | Tarefas (`tasks`, 1.554) | [REAL] |
| `/orcamentos` (l.415) | Orcamentos | **Orçamentos**: lista, filtro por status, "Novo CPQ", Enviar, Aprovar, Rejeitar, Excluir, PDF, Converter em venda (§7) | [REAL] |
| `/assinatura-digital` (l.416, Manager) | AssinaturaDigital | Assinatura de documentos | NÃO VERIFICADO (provedor não identificado) |
| `/fornecedores` (l.424, Manager) | Fornecedores | Fornecedores locais (`suppliers`, 6) | [PARCIAL] — papel do Supply |
| `/comparador-precos` (l.432, Manager) | ComparadorPrecos | Histórico/alerta de preço por fornecedor | [PARCIAL] |
| `/acompanhamento-pedidos` (l.1167) | AcompanhamentoPedidos | Lista de pedidos com status e selo de crédito | [PARCIAL] (§4.4) |
| `/acompanhamento-pedidos/:id` (l.1175) | AcompanhamentoPedidoDetalhe | Linha do tempo do pedido (`order_status_events`), itens, crédito | [PARCIAL] |
| `/meus-pedidos` → `/acompanhamento-pedidos` (l.1146); `/meus-pedidos/:id` (l.1150) | OrderDetailPage | Detalhe do pedido | [PARCIAL] |
| `/vendas/:id` → `/vendas` (l.1160); `/contas/:id` (l.1164) | LegacyAccountRedirect | Redirecionamentos legados | [REAL] |
| `/aprovacoes` (l.524) | ApprovalWorkflows | Fluxos de aprovação genéricos (`approval_workflows/requests/decisions`, 0 linhas) | [PARCIAL] |
| `/estoque` (l.918, Manager) | Estoque | Níveis e movimentos de estoque locais | [PARCIAL] — papel do Estoki |
| `/territorios` (l.917) | Territorios | Territórios (42) | [REAL] |
| `/deduplicacao` (l.927, Manager) | Deduplication | Deduplicar clientes | [REAL] |
| `/importar-exportar` (l.935, Manager) | ImportExport | Importação/exportação | [REAL] (atenção à regra "nenhuma informação sai do sistema") |
| `/bitrix24`, `/bitrix24/*` → `/admin/conexoes` (l.955-961) | — | Antigo módulo Bitrix | redirecionado |

**Prospecção, cadências e engajamento**
| Rota | Tela | Estado |
|---|---|---|
| `/cadencias` (l.286) Cadencias; `/cadencias-orcamentos` (l.287) QuoteCadencias (cadência `quote_followup`) | Cadências de prospecção e de follow-up de orçamento | [PARCIAL] — `cadences`=0, `prospect_cadences`=0, `cadence_steps`=0 |
| `/icp` (l.292, Manager), `/fonte-leads` (l.300, Manager), `/playbooks` (l.308, Manager) | Perfil de cliente ideal, fontes de lead, playbooks | [REAL]/[PARCIAL] |
| `/follow-up` (l.316) FollowUpInteligente; `/follow-up/audit` (l.317, Manager) | Follow-up inteligente e auditoria | [PARCIAL] — `follow_up_*` = 0 linhas |
| `/sequences` (l.325) | Sequências multicanal | [PARCIAL] — `sequences`=0 |
| `/engagement/bulk-composer` (l.326), `/engagement/send-time` (l.330), `/engagement/email-scoring` (l.334) | E-mail em massa com IA, melhor horário, score | [REAL] código / sem uso |
| `/engagement/abm` (l.338), `/engagement/abm/:accountId` (l.342), `/abm` (l.388) | Account-based | [REAL] |
| `/engagement/dialer` (l.346) PowerDialer | Discador (Twilio) | [PARCIAL] — `call_recordings`=0 |
| `/lead-scoring` (l.347), `/lead-routing` (l.555, Manager), `/sla-tracking` (l.547, Manager) | Score, roteamento, SLA de lead | [REAL] código |
| `/multichannel` (l.348) | Canais (WhatsApp/SMS) e credenciais por vendedor | [PARCIAL] — `channel_credentials`=0, `outbound_messages`=0 |
| `/email-tracking` (l.349), `/relatorios-email` (l.656), `/analytics/emails` (l.657, Manager) | Rastreio de e-mail | [REAL] código |
| `/automacoes` (l.350), `/workflow-builder` (l.389, Manager), `/automacao-inteligente` (l.397, Manager), `/workflows` (l.563, Manager), `/gatilhos-inatividade` (l.947, Manager) | Automações | [PARCIAL]; **[DEFEITO] (C7, v1.5):** `/automacoes` grava regras em `workflow_rules` que nenhuma rotina lê (só a tela, `src/hooks/useWorkflowRules.ts:123-208`); ver §8 item 16 |
| `/conversational-intelligence` (+`/gravacoes`, `/insights`) (l.351-359), `/momentos-criticos` (l.363) | Gravação/transcrição/análise de chamadas | [PARCIAL] — sem gravações |
| `/coaching-inteligente` (l.405, Manager), `/competencias` (l.797) | Coaching IA, competências | [REAL] código |

**Comissão, metas, premiação, gamificação**
| Rota | Tela | Estado |
|---|---|---|
| `/comissoes` (l.440) | Minhas comissões (`useMyCommissions`, `src/hooks/useCommissions.ts:33-52`) | [REAL] (944 linhas de teste) |
| `/admin/comissoes` (l.442, Manager), `/admin/regras-comissao` (l.450, Manager) | Gestão e regras de comissão (`commission_rules` = 0 → usa taxa do vendedor) | [REAL]/[PARCIAL] |
| `/admin/premiacoes` (l.458), `/admin/premiacoes/auditoria` (l.466) (Manager), `/minhas-premiacoes` (l.522) | Premiações | [PARCIAL] — `commission_bonus*`=0 |
| `/metas` (l.900, Manager) `useGoalsDashboard`; `/metas-atividades` (l.908) | Meta mensal de faturamento (`sales_goals`: `salesperson_id, month, goal_amount`) e metas de atividade (`activity_goals`) | [REAL] |
| `/admin/comercial` (l.1071, Manager) | Abas Metas, Pontuação, Comissões, Aprovações (`commercial_approval_requests` tipo goal/scoring_rule/commission), Histórico | [REAL] |
| `/ranking` (l.800) RankingCompetitivo; `/admin/ranking-api` (l.1047, Admin) | Ranking (`ranking-api`, `notify-ranking-position`) | [REAL] |
| `/gamificacao/badges` (l.801), `/perfil-gamer` (l.805), `/arena` (l.806), `/desafios` (l.875), `/desafios-diarios` (l.876), `/victory-feed` (l.880), `/team-activity` (l.889), `/competitive-seasons` (l.881, Manager) | Badges, perfil, desafios, feed de vitórias | [REAL]/[PARCIAL] (várias tabelas 0) |
| `/race-arena` (l.823), `/race-arena/closer` (l.831, Manager), `/race-arena/sdr` (l.841, Manager), `/race-arena/garage` (l.851), `/race-arena/career` (l.859), `/admin/race-arena` (l.867, Admin) | Corrida de vendas (temporadas, carros, power-ups) | [REAL] (`race_seasons`=3) |
| `/vendedores` (l.892, Manager), `/times` (l.909, Manager) | Cadastro de vendedores (21) e times (3) | [REAL] |

**BI, relatórios e previsão** (todas [REAL] em código, com dados de teste)
`/analytics` (l.573, Manager) e subpáginas `/analytics/abc` (l.581), `/closing-time` (l.589), `/deal-velocity` (l.597),
`/evolution` (l.605), `/objections` (l.613), `/win-loss` (l.621) (todas Manager); `/relatorios` (l.629, Manager);
`/bi-vendedor` (l.637), `/bi-sdr` (l.638), `/bi-closer` (l.639), `/bi-gestor` (l.640, Manager); `/relatorio-atividades`
(l.648, Manager); `/relatorios-executivos` (l.665, Manager); `/relatorios-agendados` (l.673, Manager); `/relatorios-custom`,
`/relatorios-custom/:id` (l.681-682); `/roi` (l.686, Manager); `/forecast` (l.694, Manager); `/previsao-demanda` (l.702,
Manager); `/inteligencia-preditiva` (l.710); `/inteligencia-compras` (l.714); `/deal-intelligence` (l.718);
`/win-loss-intelligence` (l.719); `/revops` (l.723, Manager); `/inteligencia` (l.731); `/funil` (l.732); `/ferramentas/bi`
(l.733, Manager); `/relatorios/vendas` (l.741); `/top-produtos` (l.749); `/evolucao-precos` (l.750, Manager);
`/metricas-categoria` (l.758); `/benchmarking` (l.759); `/relatorios/funil` (l.807, Manager); `/relatorios/cohort` (l.815,
Manager); `/revenue-intelligence` (l.364), `/revenue-forecast` (l.372), `/revenue-forecast-v2` (l.380) (Manager);
`/pricing-intelligence` (l.773, Manager); `/territory-optimization` (l.781, Manager); `/sales-enablement` (l.769);
`/usage-analytics` (l.1079, Admin).

**Pós-venda / Customer Success**
| Rota | Tela | Estado |
|---|---|---|
| `/nps` (l.926) | Pesquisas NPS (`nps_surveys`=250) — criar/responder | [REAL] (teste) |
| `/health-score` (l.760) | Saúde do cliente | [REAL] |
| `/customer-success` (l.761, Manager), `/customer-success-360` (l.789, Manager) | Hub e visão 360 (lê `orders`, tickets, NPS) | [REAL] |
| `/onboarding-tracking` (l.943) | Jornadas de onboarding (`onboarding_journeys`=100) | [REAL] |
| `/admin/alertas-churn` (l.490), `/admin/alertas-churn/historico` (l.498) (Manager) | Alertas de churn | [REAL] |

**IA / assistentes / busca**: `/assistente` (l.965), `/meu-assistente` (l.966), `/perguntar` (l.967, NLQ), `/busca-inteligente`
(l.968), `/busca` (l.969, semântica), `/agentes` (l.970), `/notificacoes` (l.971), `/configuracoes` (l.972) — [REAL] código.

**Administração e integrações**
| Rota | Tela | O que faz |
|---|---|---|
| `/admin` (l.975, Admin) | AdminDashboard | Painel admin |
| `/admin/conexoes` (l.983, Admin) | AdminConexoesPage | Abas Bancos de Dados, n8n, MCP, Webhooks (`src/pages/admin/AdminConexoesPage.tsx:103-106`) |
| `/admin/v4-callbacks` (l.991, Admin) | AdminV4CallbacksPage | Fila de retorno de status ao Promo Gifts V4: KPIs, reprocessar, resetar, arquivar, "Executar dispatcher" |
| `/admin/analise-credito` (l.999, Admin) | AdminCreditAnalysisPage | Fila da análise de crédito (pedidos `aguardando_credito` + estado da `credit_outbox`), só leitura (`src/hooks/admin/useCreditAnalysis.ts:1-13`) |
| `/admin/quote-sync-inbound` (l.1007, Admin) | AdminQuoteSyncInboundPage | Log de entrada de orçamentos + aba "Espelho PromoGifts" (`quotes_inbound`) (`AdminQuoteSyncInboundPage.tsx:149,279`) |
| `/admin/design-inbound` (l.1015, Admin) | AdminDesignInboundPage | Designs recebidos do Promo Design (`designs_inbound`) |
| `/admin/quote-conversions` (l.1023, Admin) | AdminQuoteConversionsPage | Auditoria orçamento→venda (`quote_conversion_audit`, 216) |
| `/admin/platform-slo` (l.1031), `/admin/web-vitals` (l.1039), `/admin/telemetria` (l.1055, Manager), `/admin/saude-secrets` (l.1063) | Observabilidade |
| `/admin/tarefas` (l.1103), `/admin/fila-tarefas-automaticas` (l.474, Manager), `/admin/regras-inatividade` (l.482, Manager) | Tarefas automáticas |
| `/webhooks` (l.525, Manager), `/admin/webhooks-dead-letters` (l.1111), `/admin/webhooks-timeline` (l.1119), `/admin/webhooks-alert-history` (l.1127), `/admin/webhooks-alert-settings` (l.1135) | Webhooks de saída genéricos e de win/loss |
| `/audit-logs` (l.539, Admin), `/seguranca` (l.1095, Admin), `/feature-flags` (l.1087, Admin) | Auditoria, segurança, flags |
| `/admin/supressao-emails` (l.506), `/admin/solicitacoes-titular` (l.514) (Manager) | Opt-out de e-mail, LGPD |
| `/acesso-negado` (l.1185), `*` (l.1186) | Erro/404 |

### 3.2 Edge functions (179, `supabase/functions/*/index.ts`)
Legenda de gatilho: **UI** = chamada pelo front (`supabase.functions.invoke`); **cron** = agendada; **hook** = webhook externo;
**int** = chamada por outra function/trigger.

**Integração de negócio (o que importa para o fluxo pedido-a-entrega)**
| Function | Gatilho | O que faz |
|---|---|---|
| `receive-quote-sync` | hook | Recebe orçamento do Promo Gifts: fluxo "V4 legado" (sem header `x-webhook-event`, secret `QUOTE_SYNC_WEBHOOK_SECRET`) → upsert em `quotes`; fluxo "PromoGifts" (com `x-webhook-event`, HMAC `PROMOGIFTS_WEBHOOK_SECRET`) → upsert em `quotes_inbound` (`index.ts:1-17`) |
| `receive-quote-webhook` | hook | Recebe orçamento completo (itens, personalizações, PDF base64) com `QUOTE_SYNC_API_KEY`; chama RPC `sync_quote_from_webhook` (cliente+cotação+itens+venda numa transação) e guarda PDF no bucket privado `quote-pdfs` (`index.ts:7-69,211-311`) |
| `notify-v4-quote-status` | cron 5 min | Devolve ao Gifts V4 a mudança de status da cotação (fila `v4_callback_dead_letters`, `x-api-key`, 5 tentativas) — secrets `V4_CALLBACK_URL/API_KEY` (`index.ts:8-9`) |
| `check-v4-callback-alerts` | cron 5 min | Alerta de fila de callback V4 parada |
| `notify-quote-conversion` | UI | Notifica conversão orçamento→venda (Slack + webhook genérico opcional) e grava auditoria (`index.ts:1-21`) |
| `send-quote-to-client` | UI (botão Enviar) | Envia a proposta por e-mail (`send-transactional-email`) e/ou WhatsApp (`send-multichannel-message`), com link assinado do PDF; marca cotação `sent` e registra interação (`index.ts:60,206-270`) |
| `check-quote-expiration` | cron diário 08:00 | Avisa cotações `sent` a vencer em 3 dias e marca vencidas como `expired` (`index.ts:49-103`) |
| `credit-dispatch` | cron 1 min | Entrega `credit_outbox` ao Promo Finance (`credito-solicitacao`, HMAC) (`index.ts:1-31`) |
| `receive-credit-decision` | hook | Recebe `credito.decidido` do Finance e aplica `aplicar_decisao_credito` (`index.ts:1-7,123`) |
| `supply-dispatch` | cron 1 min | Entrega `supply_outbox` ao Promo Supply (`receive-os-sync`, HMAC) (`index.ts:1-25`) |
| `receive-design-sync` | hook | Recebe `design.created/updated` do Promo Design → `designs_inbound` (`index.ts:1-11`) |
| `send-multichannel-message` | int/UI | WhatsApp/SMS por credencial do vendedor: Twilio, Meta Cloud, **Evolution (instância wpp2 na VPS)**, Z-API (`index.ts:143-171,309-377`) |
| `whatsapp-inbound-webhook` | hook | Respostas e acks da Evolution → `outbound_messages`, `inbound_reply_events`, pausa sequência (`index.ts:20-30,359-506`) |
| `send-transactional-email` | int | E-mail via Resend (`RESEND_API_KEY`, remetente `BULK_EMAIL_FROM`) (`index.ts:234-273`) |
| `bitrix24-oauth`, `bitrix24-sync` | UI (cron horário retirado em 05/12/2026, §6.7; C7, v1.5) | OAuth e sync bidirecional Bitrix24: `sync-companies-from/to-bitrix`, `sync-deals-from/to-bitrix`, `sync-all` (`bitrix24-sync/index.ts:1102-1114`) |
| `helpdesk-sync` | UI/cron diário | Importa tickets do Zendesk/Intercom/Freshdesk → `support_tickets` (`index.ts:184-244`) |
| `external-db-bridge` | UI | Leitura em um "banco externo" Supabase (`EXTERNAL_SUPABASE_URL`) com allowlist de tabelas (`activities, clients, icp_data, notifications, products, quotes, sales, salespeople, tasks`) (`index.ts:95-165,282`) — qual banco: **NÃO VERIFICADO** |
| `dispatch-webhook`, `webhook-outbox-drain` | UI/cron | Webhooks genéricos de saída (deal.*, client.created, task.completed, approval.*) via `webhook_outbox` |
| `winloss-webhook-dispatcher`, `-drain`, `-replay`, `-replay-batch`, `-timeline`, `-health-monitor`, `run-retry-tests`, `stress-test-contracts` | cron/UI | Webhook de ganho/perda para assinantes (`winloss_webhook_subscriptions`=1) |
| `test-integration-connection` | UI | Testa conexão de integração (reusa status do `bitrix24-oauth`) |

**CRM / pipeline / leads**: `deal-probability` (probabilidade por negócio), `calibrate-win-probability` (calibra por estágio),
`recompute-stage-baselines` (baseline de tempo por estágio), `detect-stuck-deals` (negócios parados), `detect-at-risk-deals`
(risco IA), `detect-winloss-at-risk`, `deal-risk-digest` (resumo diário 08h), `analyze-pipeline-coverage`,
`analyze-stage-conversion`, `analyze-win-loss`, `mine-win-loss-patterns`, `calculate-deal-health`,
`calculate-committee-coverage` (cobertura do comitê de compra), `extract-deal-stakeholders`, `pipeline-pulse-aggregator`,
`lead-scoring`, `check-lead-sla` (SLA de lead, 15 min), `enrich-lead` (enriquecimento — sem fonte real, ver comentário l.1),
`dialer-queue-builder` (fila do discador), `territory-optimization`, `behavioral-analysis`, `auto-reassign-inactive`
(reatribui carteira inativa), `create-stagnant-tasks` (tarefas para negócio parado), `generate-urgent-client-tasks` (tarefas
para cliente urgente), `predictive-intelligence`, `predictive-scoring-explain`, `predict-deal-velocity`,
`predict-quota-attainment` (previsão de bater meta), `pricing-intelligence`, `revenue-intelligence`, `revops-hub`,
`automation-suggestions`, `next-best-action`.

**Cadências / sequências / e-mail**: `auto-enroll-cadence`, `sequence-runner` (5 min), `sequence-enroll`, `sequence-ab-promote`,
`sequence-record-reply`, `process-cadence-tasks` (5 min), `execute-workflow`, `workflow-executor`, `email-bulk-send`,
`email-bulk-retry` (15 min), `email-composer-bulk`, `ai-email-composer`, `inbound-email-webhook` (eventos de e-mail),
`email-engagement-scorer`, `engagement-score-recompute`, `account-engagement-aggregator`, `email-unsubscribe`,
`process-scheduled-sends`, `schedule-optimal-send`, `send-time-optimizer`, `campaign-health-alert` (30 min).

**Voz / conversa**: `twilio-click-to-call`, `twilio-call-twiml`, `twilio-call-status`, `elevenlabs-stt`, `elevenlabs-tts`,
`elevenlabs-voice`, `process-call-recording-ingest` (1 min), `transcribe-call-recording`, `diarize-call-recording`,
`summarize-call-recording`, `analyze-call`, `analyze-conversation`, `analyze-conversation-metrics`,
`conversational-intelligence`, `analyze-objection-handling`, `analyze-question-quality`, `analyze-sentiment-timeline`,
`detect-critical-moments`, `detect-competitor-mentions`, `extract-committee-from-call`.

**Coaching / IA / forecast**: `analyze-skill-gaps`, `coaching-intelligence`, `coaching-session-prep`,
`coaching-impact-summary`, `salesperson-coaching`, `generate-loss-coaching`, `extract-coaching-actions`,
`detect-coaching-opportunities`, `generate-coaching-actions`, `aggregate-coaching-scorecard`, `ai-agent-orchestrator`,
`ai-copilot` (órfã, sem chamador — `docs/agentes/mapa-do-sistema.md`), `personal-assistant-stream`, `sales-assistant-chat`,
`nlq-query` (perguntas em linguagem natural), `semantic-search`, `semantic-search-universal`, `semantic-index-entity`,
`semantic-reindex-batch`, `semantic-coverage`, `visual-search`, `revenue-forecast-ai`, `generate-revenue-forecast`,
`snapshot-forecast`, `compute-forecast-accuracy`, `forecast-narrative`, `demand-forecast`, `purchase-intelligence-forecast`,
`generate-executive-briefing`.

**Gamificação**: `race-commentary`, `start-race-season`, `rotate-daily-challenges` (diário), `collect-race-powerup`,
`process-race-event`, `broadcast-sale-notification` (anuncia venda), `ranking-api`, `notify-ranking-position`,
`challenge-expiration-alerts`, `activity-goal-alerts`, `sdr-consecutive-alerts`.

**Customer Success / pós-venda**: `customer-success-360`, `customer-success-hub`, `renewal-automation`, `expansion-detector`,
`csat-ces-trigger` (pesquisa CSAT/CES), `qbr-generator`, `qbr-scheduler`, `onboarding-launcher`,
`detect-client-churn-alerts` (hora em hora), `send-churn-alert-email`.

**Notificação / segurança / ops**: `send-push-notification`, `push-subscribe`, `send-alert-notifications`, `new-device-alert`,
`access-denied-alerts`, `send-password-reset`, `mfa-sms-code`, `webauthn`, `notify-critical-pattern`, `cron-failure-alerter`,
`edge-retry-threshold-alert`, `wal-health-alert`, `webvitals-regression-alert`, `log-web-vitals`, `get-client-ip`,
`geocode-proxy`, `health`, `secrets-health`, `simulate-load`, `admin-conversion-trail`, `report-builder-execute`,
`report-embed-public`, `scheduled-report-trigger`, `scheduled-reports-runner`, `export-winloss-pdf`.

### 3.3 Tabelas principais (entidades)
| Tabela | Campos-chave | Linhas (11/2026) |
|---|---|---|
| `quotes` (cotação) | `status`, `quote_number`, `external_quote_id` (id no Gifts), `external_seller_id`, `client_*`, `items` (jsonb), `total_value`, `subtotal`, `discount_*`, `valid_until`, `sent_at/approved_at/rejected_at`, `pdf_url`, `sale_id`, `source`, `sync_status`, `version` (trava otimista), `deleted_at` (`types.ts:14528-14572`) | 474 (575 em 02/12) |
| `quote_items` | produto, quantidade, preço unitário, `product_id` | 1.057 |
| `quotes_inbound` (espelho Gifts) | `quote_id` (UUID no Gifts), `quote_number`, `status`, `client_id`, `client_name`, `total`, `seller_email`, `last_event`, `event_at`, `raw_payload` (`20260706211719_…sql:2-19`) | 154 |
| `sales` (negócio/venda) | `status` (§4.2), `deal_status` (gerada), `amount`, `client_id`, `salesperson_id`, `closer_id`, `sdr_id`, `category` (inclui `brindes`), `source` (`gift_store`, `quote_conversion`, Bitrix…) | 957 |
| `orders` (pedido) | `order_number` (`PED-…` ou `ORC-AAAAMMDD-NNNNNNNN`), `status`, `credit_status`, `credit_limit_approved`, `credit_max_installments`, `credit_notes`, `credit_decided_at`, `quote_id`, `client_id`, `salesperson_id`, `subtotal/shipping/total`, `metadata` (`types.ts`, orders Row) | 336 |
| `order_items` | `product_name`, `quantity`, `unit_price` | 617 |
| `order_status_events` | linha do tempo (`status`, `description`) | 348 |
| `credit_outbox` / `supply_outbox` / `webhook_outbox` / `winloss_*_outbox` | filas de saída (status `pending→processing→delivered|dead`) | criadas após 11/2026 |
| `designs_inbound` | `design_id`, `name`, `product_name/sku`, `thumbnail_url`, `seller_email` (`20261125150000_designs_inbound.sql:6-22`) | criada após 11/2026 |
| `v4_callback_dead_letters` | fila de retorno ao Gifts (`external_quote_id`, `event_type`, `payload`, `next_retry_at`) | 2 |
| `quote_sync_inbound_log`, `quote_sync_logs`, `webhook_inbound_dedupe` | logs/deduplicação de entrada | 364 / **0** / 0 |
| `external_seller_map` | vendedor do Gifts → `salespeople` (por `external_id` / e-mail) | 1 |
| `clients` (+`cnpj` desde 28/11), `accounts`, `icp_data` (`bitrix_id`) | cliente | 101 / 124 |
| `salespeople` | `role` (sdr/closer/hybrid), `commission_rate`, `auth_user_id`, `squad_id`, `score_total` | 21 |
| `commissions` | `base_amount`, `percentage`, `commission_amount`, `sdr_commission_amount`, `is_first_sale`, `status`, `approved_*`, `paid_*` | 944 |
| `sales_goals`, `activity_goals`, `progressive_goals` | metas (mês/valor; atividades por canal; metas progressivas com XP) | 12 / 9 |
| `nps_surveys`, `csat_ces_surveys`, `support_tickets`, `onboarding_journeys`, `renewals` | pós-venda | 250 / 108 / 146 / 100 / 100 |
| `channel_credentials`, `outbound_messages`, `inbound_reply_events` | canais WhatsApp/SMS | 0 / 0 |
| `status_transitions` | máquina de estados de `sales` e `commissions` (`20261001213000_status_transitions_state_machine.sql:1-44`) | — |

---

## 4. Ciclo de vida / estados

### 4.1 Cotação — `quotes.status` (texto livre, **sem CHECK no banco**)
Não há constraint de status em `quotes` (criada em `20260224122543_…sql:9` como `TEXT NOT NULL DEFAULT 'draft'`; nenhuma
migration adiciona CHECK). Vocabulário efetivamente usado:

| Status | Rótulo na tela | Quem grava |
|---|---|---|
| `draft` | Rascunho | CPQ local; mapeamento do webhook (`draft`) |
| `sent` | Enviado | botão **Enviar** (`send-quote-to-client/index.ts:261-262`); webhook (`sent`/`pending`) |
| `approved` | Aprovado | botão **Aprovar** (`QuoteCard.tsx:178-191`); webhook (`approved`/`accepted`) |
| `rejected` | Rejeitado | botão **Rejeitar** (`QuoteCard.tsx:206`); webhook (`rejected`/`declined`/`cancelled`) |
| `expired` | Expirado | cron `check-quote-expiration` (`index.ts:101-103`); webhook |
| `accepted`, `won` | — (não exibidos) | aceitos pela conversão (`fn_convert_quote_to_sale`) mas não produzidos pela UI |
| `converted` | — (botão vira "Convertido em venda") | `fn_convert_quote_to_sale` (`20261208450000_…sql:140-141`) |

Rótulos: `src/hooks/useQuotes.ts:80-86` (só 5 status). Mapeamento do webhook: `receive-quote-webhook/index.ts:46-58`.
Status vindos do fluxo "V4 legado" de `receive-quote-sync` são gravados **crus** (coluna `status` copiada do payload).

`quotes_inbound.status` (espelho PromoGifts): texto livre, o que o Gifts mandar (`receive-quote-sync/index.ts:267`).

### 4.2 Negócio/venda — `sales.status` (CHECK `sales_status_check`)
Domínio: `completed, pending, cancelled, lead, qualified, proposal, negotiation, closed, prospecting, won, lost`
(`20260224142333_…sql:9-10`). Grupos canônicos: ganho = `completed|won|closed`; perdido = `lost|cancelled`; aberto =
`lead|prospecting|qualified|proposal|negotiation|pending` (`supabase/functions/_shared/sale-statuses.ts`). `deal_status`
(enum `pending|qualified|proposal|negotiation|completed|lost`) virou coluna gerada a partir de `status`
(`20261001220100_sales_status_canonico.sql:44-58`). Transições validadas por `status_transitions` (cancelled é terminal;
won/completed só saem para closed/cancelled; lost/closed podem reabrir) (`20261001213000_…sql:24-33`).

Sincronização cotação → venda (trigger `sync_quote_to_sale_status`, `20260718000001_…sql:35-39`):
`draft→lead`, `sent→proposal`, **`approved→closed`**, `rejected→cancelled`, `expired→cancelled`
(não rebaixa venda já `won/completed/cancelled`, l.30). Confirmado no front: `src/hooks/useQuotes.ts:218-252`.
Pelo webhook do Gifts o mapeamento é outro: `approved→won`, `rejected→lost`, `expired→closed`
(`receive-quote-webhook/index.ts:60-69`). Conversão manual grava venda nova `won` (`20261208450000_…sql:88-90`).

### 4.3 Colunas do Kanban do Pipeline (`src/hooks/usePipeline.ts:22-59`)
1. `lead` — **Ativação (SDR)** (10%) → 2. `qualified` — Qualificado (25%) → 3. `proposal` — Proposta (50%) →
4. `negotiation` — Negociação (75%) → 5. `won` — Venda Concluída (100%) · 6. `lost` — Perdido · 7. `closed` — **Arquivado**.
Probabilidades reais vêm de `stage_probabilities` (fração 0-1) (`PipelineBoard.tsx:125`).

### 4.4 Pedido — `orders.status` (CHECK) e `orders.credit_status` (CHECK)
`orders.status`: `pending, confirmed, preparing, shipped, delivered, cancelled` (`20260422151947_…sql:6`). Na tela
(`src/components/orders/orderHelpers.ts:12-27`): **Criado → Confirmado → Em preparação → Enviado → Entregue** (+ Cancelado).
Cada mudança grava linha em `order_status_events` por trigger (`20260422151947_…sql:58-96`).

| Transição | Quem dispara | Evidência |
|---|---|---|
| (nasce) `pending`, nº `PED-<nº cotação>` | trigger `convert_quote_to_order` quando a cotação **muda para** `approved` e já tem `quote_items` | `20260718000005_…sql:29-57,71-100` |
| (nasce ou é promovido) `confirmed`, nº `ORC-AAAAMMDD-NNNNNNNN` | botão **Converter em venda** → RPC `fn_convert_quote_to_sale` (aceita cotação `accepted/approved/won`; reusa pedido do trigger e o promove a `confirmed`) | `20261208450000_…sql:65-66,100-121`; `QuoteDetailDialog.tsx:158-169` |
| `preparing` / `shipped` / `delivered` | **ninguém**: nenhuma edge function, trigger ou tela grava esses status (só admin via UPDATE direto, policy `Admin update orders`) | busca em `src/` e `supabase/` (só leituras em `useOrder.ts`, `useOrderTracking.ts:6-7,80-104`, `customer-success-360`) |
| `cancelled` | idem — sem tela | idem |

`orders.credit_status` (separado do status operacional): `nao_aplicavel, aguardando_credito, aprovado, reprovado`
(`20261128130000_analise_credito_primeira_venda.sql:25-35`). Rótulos: "Aguardando crédito", "Crédito aprovado",
"Crédito reprovado" (`orderHelpers.ts:60-75`).
- Trigger `trg_order_marca_primeira_venda` (BEFORE INSERT): pedido nasce `aguardando_credito` se o cliente não tem pedido
  anterior liberado (ou se não há cliente vinculado) (l.76-108).
- Trigger `trg_credit_enqueue_from_order` (AFTER INSERT): enfileira `credito.solicitado` em `credit_outbox` com pedido, valor,
  cliente (nome, empresa, e-mail, telefone, CNPJ) e e-mail do vendedor (l.113-162).
- Finance responde → `aplicar_decisao_credito`: `aprovado` grava limite/parcelas, evento `credito_aprovado` na linha do tempo e
  libera os itens para o Supply; `reprovado` só marca e grava evento — **o vendedor decide** (não cancela sozinho) (l.300-380).

### 4.5 Filas de integração
`credit_outbox.status` / `supply_outbox.status`: `pending → processing → delivered`, ou `dead` após 5 tentativas com backoff
exponencial (`20261128130000_…sql:56-57,256-290`). `v4_callback_dead_letters`: pending/retry/exhausted/arquivado
(painel `/admin/v4-callbacks`; `docs/RUNBOOK.md:179-205`).

### 4.6 Comissão — `commissions.status`
`pending, approved, paid, cancelled` (`20260416170135_…sql:55`); transições pela RPC `transition_commission_status`.
Geração: trigger `private.handle_sale_commissions` quando a venda vira `completed` ou `won` (closer + SDR de ativação,
regra: do vendedor > categoria > faixa de valor > global) (`20261013130000_comissao_regras_e_split_sdr.sql:1-35`).
**Atenção:** venda que vira `closed` (aprovação pelo botão "Aprovar") **não** dispara comissão; só a conversão (`won`).

### 4.7 Outros enums do banco (`types.ts` Enums)
`activity_type` (call, email, meeting, linkedin, whatsapp, other, note); `activity_outcome` (11 valores); `cadence_type`
(prospecting, quote_followup); `forecast_category` (commit, best_case, pipeline, omitted, closed); `renewal_status` (upcoming,
at_risk, renewed, churned, lost); `onboarding_status`; `expansion_opp_status`; `support_ticket_status` (open, pending, resolved,
closed); `task_status` (pending, in_progress, completed, cancelled); `sales_league` (bronze, silver, gold, diamond);
`integration_kind` (database, bitrix24, n8n, mcp, webhook, other). `commercial_approval_requests.status`
(pending/approved/rejected) para metas, regras de pontuação e comissão (`20260508113718_…sql:30-35`).

---

## 5. Perfis e permissões
- `app_role`: **admin**, **manager** (gestor), **salesperson** (padrão no cadastro); papéis em `user_roles`, checados por
  `has_role()`/`is_admin_or_manager()` (`docs/decisions/ADR-001-rbac-three-roles.md`). `user_roles` = 11 linhas.
- `salesperson_role` (função comercial do vendedor): **sdr**, **closer**, **hybrid** — define painéis (`/sdr`, `/closer`,
  BI por papel, Race Arena SDR/Closer) e o split de comissão SDR/closer.
- Rotas: `<Admin>` só admin; `<Manager>` admin ou gestor; demais = todo logado (`src/routes/routeAccess.ts`).
- RLS: vendedor vê as próprias cotações (`created_by = get_current_salesperson_id()`) e gestor/admin vê tudo
  (`20260224122543_…sql:24-46`); `quotes_inbound` e `designs_inbound` legíveis por admin/gestor ou pelo dono do `seller_email`;
  `orders`: dono (`user_id`) ou admin; só **admin** atualiza pedido (`20260422151947_…sql:41-43`).
- Não existe papel "Financeiro", "Compras" ou "Design" no Champions: esses departamentos agem nos próprios sistemas e só
  devolvem dados por webhook.

---

## 6. Integrações

### 6.1 Promo Gifts V4 → Champions (orçamento) — **a ligação exata**
Há **três portas de entrada** no lado Champions, todas webhooks públicos (`verify_jwt = false`, `supabase/config.toml:58-71`):

| # | Porta | Autenticação | Grava | Cria venda/pedido? | Estado |
|---|---|---|---|---|---|
| A | `receive-quote-sync` **com** header `x-webhook-event` ("fluxo PromoGifts") | HMAC `x-webhook-signature` com `PROMOGIFTS_WEBHOOK_SECRET`; dedupe por `x-correlation-key` | `quotes_inbound` (resumo: nº, status, cliente, total, e-mail do vendedor) + log `quote_sync_inbound_log` (`receive-quote-sync/index.ts:9-14,264-282`) | **Não.** É só espelho, visível em `/admin/quote-sync-inbound` → aba "Espelho PromoGifts"; trigger só normaliza e auto-mapeia o vendedor por e-mail em `external_seller_map` (`20260707102536_…sql:13-50`) | [PARCIAL] — 154 linhas em 11/2026 |
| B | `receive-quote-sync` **sem** `x-webhook-event` ("fluxo V4 legado") | HMAC com `QUOTE_SYNC_WEBHOOK_SECRET` | upsert em `quotes` por `external_quote_id` (título, cliente, vendedor, total, status cru, itens jsonb, `pdf_url`) (`index.ts:3-7,113-149`) | Não cria venda; status `approved` dispara o trigger de pedido **só se houver `quote_items`** (este fluxo não grava `quote_items`) | [PARCIAL] — emissor atual NÃO VERIFICADO |
| C | `receive-quote-webhook` | header com `QUOTE_SYNC_API_KEY` | RPC `sync_quote_from_webhook`: cria/atualiza cliente (`upsert_client_from_quote`), cotação, `quote_items`, **venda em `sales` (categoria `brindes`, source `gift_store`)** e guarda o PDF (`index.ts:186-311`; `20261001200000_atomic_quote_sync_rpc.sql:65-78,185-210`) | Venda sim; pedido só via trigger/botão | [PARCIAL] — `quote_sync_logs` = **0** linhas em 11/2026: nunca recebeu nada |

Vendedor do Gifts → vendedor do Champions: `external_seller_map` (`external_source='gift_store'` no fluxo C; e-mail no fluxo A).
Contraprova no Gifts (fora do meu escopo, só para fechar a ponta): a função `quote-sync-promo-champions` do Gifts **aponta
para o banco antigo** `rapjswienfhkobhlamxb` (`~/projetos/Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts:1-16`)
e o trigger `fn_notify_champions_on_quote_status` do Gifts usa a URL guardada no Vault `CHAMPIONS_RECEIVE_QUOTE_SYNC_URL`
(`~/projetos/Promo_Gifts_V4/supabase/migrations/20260710113150_fn_notify_champions_on_quote_status.sql:39,76`) — valor atual
**NÃO VERIFICADO**. Nenhum arquivo do Gifts chama `receive-quote-webhook`.

**Saída Champions → Gifts (status de volta):** trigger `trg_enqueue_v4_callback` em `quotes` (AFTER UPDATE OF status)
enfileira `quote_status_changed` quando uma cotação **com `external_quote_id`** muda para `approved|rejected|expired|sent`
(`20260706160203_…sql:284-328`); cron `notify-v4-quote-status` (5 min) POSTa em `V4_CALLBACK_URL` com `x-api-key`; receptor no
Gifts = `receive-crm-callback`. `converted` **não** gera callback. Cotações que só existem em `quotes_inbound` nunca geram
callback. Estado [PARCIAL]: secrets configurados NÃO VERIFICADO; 2 dead letters pendentes em 11/2026 (`banco.json` alertas).

### 6.2 Promo Finance (análise de crédito da 1ª venda) — [REAL em código, ponta a ponta nos dois repos; operação NÃO VERIFICADA]
- Saída: `credit_outbox` → `credit-dispatch` (cron `* * * * *`, `20261128130000_…sql:464-470`) → POST HMAC em
  `https://bwwbeyolnnzppeuhgkcd.supabase.co/functions/v1/credito-solicitacao` (`credit-dispatch/index.ts:30-31`; secret
  `PROMO_FINANCE_CREDITO_WEBHOOK_SECRET`). A função existe no Finance (`~/projetos/Promo_Finance_V2/supabase/functions/credito-solicitacao`).
- Entrada: Finance (`credito-analise`) devolve `credito.decidido` em `receive-credit-decision`
  (`~/projetos/Promo_Finance_V2/supabase/functions/credito-analise/index.ts:7,33`) → `aplicar_decisao_credito`.
- Regra resgatada do Bitrix24 "SPA 2006" (`20261128130000_…sql:1`). Só cobre **primeira venda**; cliente recorrente não passa
  pelo Financeiro no Champions.
- O que **não** existe: boleto, NF, cobrança, autorização de pagamento a fornecedor, status financeiro do pedido voltando ao
  Champions. NF-e está como decisão pendente do dono (provedor + certificado A1) (`docs/DECISOES_PENDENTES_DO_DONO.md:121-127`).

### 6.3 Promo Supply (compra) — [REAL em código; sem retorno]
- Trigger `trg_supply_enqueue_from_order_item` (AFTER INSERT em `order_items`) cria um evento `pedido.criado` **por item**
  (`os_id` = id do item, `os_number` = nº do pedido, produto, quantidade, empresa, e-mail do vendedor) — represado enquanto o
  pedido estiver `aguardando_credito` (`20261126090000_champions_supply_outbox.sql:1-6,87-89`; `20261128130000_…sql:166-208`).
- `supply-dispatch` (cron 1 min) → POST HMAC em `https://lmypcdfsrgfftzhxawao.supabase.co/functions/v1/receive-os-sync`
  (`supply-dispatch/index.ts:24-25`); o Supply aceita `source = promo_champions` (`~/projetos/Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts:58-66`).
- **Sem volta:** nenhum endpoint no Champions recebe status de compra/produção do Supply. O comentário da migration afirma
  "o Design para na fase 1 (mockup/orçamento). Quando o orçamento vira pedido no Champions, é o Champions que aciona o Supply"
  (`20261126090000_…sql:3-5`) — ou seja, **a OS vai para o Supply, não para o Design**.

### 6.4 Promo Design — [PARCIAL, só entrada]
- Entrada: `receive-design-sync` (HMAC `DESIGN_SYNC_WEBHOOK_SECRET`) → `designs_inbound`, para o vendedor ver que há arte
  aprovada para um produto (`20261125150000_designs_inbound.sql:1-5`). Emissor existe no Design:
  `~/projetos/Promo_Design_V2/supabase/functions/integration-dispatcher/adapters/champions.ts:4`.
- Tela só para admin (`/admin/design-inbound`); não há vínculo design ↔ cotação/pedido (só `product_sku`/`seller_email`).
- **Não existe saída Champions → Design** (pedido de arte, fechamento de OS). [PLANEJADO pelo dono]

### 6.5 WhatsApp / Zapp Web V2 / Evolution — [PARCIAL]
- Envio: `send-multichannel-message` escolhe o provedor pela credencial do vendedor em `channel_credentials` (Twilio, Meta
  Cloud, Evolution, Z-API). Evolution = **instância `wpp2` na VPS**, URL/chave/instância em secrets `EVOLUTION_API_*`
  (`send-multichannel-message/index.ts:143-171,309-377`). Resposta: `whatsapp-inbound-webhook` (Evolution
  `messages.upsert/update`).
- **Não passa pelo Zapp Web V2**: nenhum arquivo cita Zapp (busca `zapp` em `src/`, `supabase/` = 0). Se `wpp2` é a mesma
  instância do Zapp Web V2: **NÃO VERIFICADO**. Nenhuma referência ao Champions no repo `Zapp_Web_V2`.
- Em 11/2026 `channel_credentials` = 0 e `outbound_messages` = 0 → o botão "Enviar" por WhatsApp responde `no_credentials`.

### 6.6 E-mail — [REAL em código]
Resend (`send-transactional-email/index.ts:234-273`) para proposta, alertas, churn, relatórios; e-mail em massa
(`email-bulk-send`, opt-out obrigatório); eventos de abertura/clique por `inbound-email-webhook`. Gmail: não usado.
**Aprovação do pedido pelo cliente por e-mail: não existe** — a aprovação é o clique do vendedor em "Aprovar" ou o status
vindo do Gifts.

**Pendência do dono — remetente do e-mail (C7, v1.5; C7-A-03; DD-126):** todo e-mail do Champions (proposta ao cliente, cadência, alertas, churn, relatórios) passa pela `send-transactional-email`, que exige o remetente configurado (`BULK_EMAIL_FROM`; alertas: `ALERT_FROM_EMAIL`). Sem ele a função responde 503 `email_provider_not_configured` e nada sai (`send-transactional-email/index.ts:235-239`; a proposta usa a mesma função, `send-quote-to-client/index.ts:218`). A chave da Resend já existe; falta o dono escolher o remetente e verificar o domínio na Resend (`PENDENCIAS.md` do repositório, 01/12/2026). Também pendentes, pela mesma fonte: canal Slack dos alertas de saúde do banco e chave de IA do briefing executivo e do helpdesk. Estado dos segredos em produção: NÃO VERIFICADO.

### 6.7 Bitrix24 — [DESLIGADO no agendamento; funções e tabelas mantidas] (C7, v1.5; C7-A-02)
Na `main` desde 05/12/2026 (`supabase/migrations/20261209013000_bitrix24_sai_do_cron.sql`, commit `c3120913e3`), o job `bitrix24-sync-hourly` foi desagendado e a função saiu da lista de rotinas permitidas; em produção o job já era recusado (`internal_edge_job_not_allowed`). Segundo o `PENDENCIAS.md` do repositório (01/12), faltavam as credenciais do Bitrix e o CRM não recebia venda nova desde 06/10. As funções `bitrix24-sync`/`bitrix24-oauth` (empresas Bitrix ↔ `clients`/`icp_data`, negócios ↔ `sales`, `bitrix24-sync/index.ts:333-923,1102-1114`), a tela `/bitrix24` (rota em `AppRoutes.tsx:956`, fora do menu), os tokens OAuth no banco e as tabelas continuam no projeto até a remoção ser decidida pelo dono (plano CH-40). Aplicação da migration em produção: NÃO VERIFICADO.

### 6.8 Demais sistemas do ecossistema
| Sistema | Situação | Evidência |
|---|---|---|
| SINGU | [PLANEJADO] — só variáveis de template de cadência (`singu_lead_name`, `singu_last_purchase`…) e um item de "plano de melhoria" | `src/components/sales/cadence/CadenceTemplateManager.tsx:64-69`; `src/components/competitive/ImprovementPlan.tsx:32-34` |
| Promo Lux | inexistente (0 referências) | busca `promo.?lux` |
| Estoki | inexistente; Champions tem estoque próprio local | busca `estoki` = 0; `src/hooks/useInventory.ts:31` |
| Fast Gravações | inexistente | busca = 0 |
| Loggi / Lalamove / Melhor Envio / Rodonaves | inexistentes (frete/entrega não chegam ao Champions) | busca = 0 (os acertos de "loggi" são a palavra "logging") |
| Helpdesk (Zendesk/Intercom/Freshdesk) | [PARCIAL] — `support_tickets` 146 linhas (teste) | `helpdesk-sync/index.ts:184-195` |
| Banco externo genérico | [PARCIAL] `external-db-bridge` (somente leitura, allowlist) — destino NÃO VERIFICADO | `external-db-bridge/index.ts:282-283` |
| Twilio / ElevenLabs | [PARCIAL] código pronto, sem gravações | §3.2 |
| IA (Lovable AI Gateway / OpenRouter) | [REAL] código; **[DEFEITO] frente à plano-D22 (C7, v1.5; C7-A-05):** chama o OpenRouter direto (`_shared/ai-gateway.ts:1-11`), não o `llm-gateway` do Fator X; pela D22, com o Fator X fora o pedido vai para a fila (`ai_jobs`) e o sistema segue sem IA | `forecast-narrative`, `nlq-query` (comentários l.1); `docs/DEPLOYMENT.md:80` |
| Slack | [PARCIAL] aviso de conversão se `SLACK_WEBHOOK_URL` existir | `notify-quote-conversion/index.ts:265-266` |
| n8n | só aparece como tipo de conexão no painel | `AdminConexoesPage.tsx:104` |

---

## 7. Linha do tempo do Champions no processo da empresa

| # | Etapa do negócio | O que acontece no Champions (tela → botão → efeito) | Quem age | Estado |
|---|---|---|---|---|
| 1 | Prospecção / qualificação | SDR trabalha leads em `/sdr`, `/pipeline` (coluna "Ativação (SDR)" → "Qualificado"), `/atividades`, cadências, discador | SDR / LDR | [REAL] código, [PARCIAL] cadências/discador sem dado |
| 2 | Orçamento é montado | **No Gifts** (fora do Champions). Ao salvar/mudar status, o Gifts avisa o Champions (§6.1). Alternativa local: `/orcamentos` → **Novo CPQ** | Vendedor | [PARCIAL] — o fluxo ativo (A) só gera espelho admin |
| 3 | Orçamento aparece para o vendedor | Só cotações em `quotes` aparecem em `/orcamentos` (fluxos B/C ou CPQ local). Espelho A fica em `/admin/quote-sync-inbound` (admin) | Vendedor / Admin | [PARCIAL] |
| 4 | Envio ao cliente | Card da cotação → **Enviar** → `send-quote-to-client` (e-mail Resend + WhatsApp Evolution, link assinado do PDF válido por 30 dias (`send-quote-to-client/index.ts:168`)) → status `sent`, pipeline `proposal` | Vendedor | [REAL] e-mail; [PARCIAL] WhatsApp sem credencial |
| 5 | Follow-up | Cron diário avisa vencimento em 3 dias e expira (`expired` → venda `cancelled`); cadência `quote_followup` em `/cadencias-orcamentos`; `/follow-up` | Vendedor / sistema | [PARCIAL] — 0 cadências |
| 6 | Cliente aprova | Vendedor clica **Aprovar** (status `approved`, venda `closed`, trigger tenta criar pedido `PED-` se houver itens); ou o Gifts manda `approved` | Vendedor | [REAL] botão; **não há aprovação por e-mail do cliente** |
| 7 | Orçamento vira pedido | Detalhe da cotação → **Converter em venda** (`fn_convert_quote_to_sale`): venda `won`, pedido `confirmed` `ORC-…`, itens copiados, cotação `converted`, auditoria + aviso Slack | Vendedor | [REAL] |
| 8 | Análise de crédito (1ª venda) | Pedido nasce `aguardando_credito` → fila → Finance analisa → volta `aprovado` (limite/parcelas) ou `reprovado`; fila visível em `/admin/analise-credito`; selo no pedido | Financeiro (no Finance) | [REAL] código nos dois lados; operação NÃO VERIFICADA |
| 9 | Pedido formalizado por e-mail | **Não existe** no Champions | — | [PLANEJADO] (dono) |
| 10 | Compras + OS | Cada item do pedido liberado vai ao Supply (`pedido.criado`); Design não recebe nada | Compras (no Supply) | [REAL] ida; sem volta |
| 11 | Produção, gravação, estoque, faturamento, frete, entrega | Tela `/acompanhamento-pedidos` mostra Criado→Confirmado→Em preparação→Enviado→Entregue, mas **nenhum sistema atualiza** além de Confirmado e dos eventos de crédito | — | [PARCIAL] |
| 12 | Comissão | Venda `won`/`completed` gera comissão (closer + SDR); `/comissoes`, `/admin/comissoes` (aprovar/pagar) | Vendedor / Gestor | [REAL] código |
| 13 | Metas, ranking, gamificação | `/metas`, `/ranking`, `/race-arena`, desafios, ligas semanais (crons seg 00:00-00:05) | Vendedor / Gestor | [REAL] |
| 14 | Pós-venda | `/nps`, `/customer-success(-360)`, `/onboarding-tracking`, renovações, expansão, QBR, alertas de churn | Vendedor / CS | [REAL] código (dados de teste) |

---

## 8. Planejado e ainda não feito / lacunas
1. **O orçamento que o Gifts realmente envia (fluxo A) não vira nada operável**: fica em `quotes_inbound` (espelho só para
   admin) e não cria cotação, venda nem pedido. O fluxo que cria venda (C, `receive-quote-webhook`) nunca recebeu chamada
   (`quote_sync_logs` = 0) e não há emissor no Gifts. Decisão de arquitetura pendente: qual porta é a oficial.
2. **Gifts aponta para o banco antigo do Champions** (`rapjswienfhkobhlamxb`) na função `quote-sync-promo-champions`; o Vault
   do trigger não foi conferido.
3. **Etapas do pedido não voltam de nenhum sistema**: sem webhook de Supply (compra/produção), Design (OS), Fast (gravação),
   Estoki (triagem/estoque), Finance (faturamento/boleto/NF/pagamento) nem Loggi/Lalamove (frete/entrega). `preparing`,
   `shipped`, `delivered`, `cancelled` não têm produtor. O dono quer "acompanhar em que etapa o pedido está" — falta o contrato
   de status de volta e as etapas reais (triagem, gravação, manuseio, faturamento, expedição) no enum.
4. **Design não recebe a OS** do Champions (só manda designs para o Champions). A regra "material fabricado: Design fecha OS
   antes da compra" não está modelada; hoje o Champions manda tudo direto ao Supply.
5. **Formalização do pedido por e-mail** e **aprovação do cliente** registrada não existem.
6. **Crédito só para a 1ª venda**; cliente recorrente com restrição não passa pelo Financeiro. Reprovado não tem fluxo
   (vendedor decide fora do sistema).
7. **Conflito de mapeamento cotação→venda**: aprovar pelo botão deixa a venda `closed` (coluna "Arquivado" no Kanban) e **sem
   comissão**; só "Converter em venda" gera `won` + comissão. Pelo webhook, `approved` vira `won`. Três caminhos, três
   resultados. A cotação que chega já `approved` na primeira vez não gera pedido pelo trigger (itens ainda não gravados no
   momento do INSERT — `20260718000005_…sql:52-57` + ordem da RPC `20261001200000_…sql:90-160`); depende do botão.
8. **WhatsApp fora do Zapp Web V2**: o dono decidiu Zapp Web V2; o código fala direto com a Evolution `wpp2`. Nenhuma credencial
   de canal cadastrada.
9. **Bitrix24:** o agendamento horário saiu da `main` em 05/12/2026; funções, rota e tabelas ficam até o dono decidir a remoção (§6.7; C7, v1.5).
10. **SINGU / Promo Lux**: nenhuma integração (cadastro de cliente continua local + Bitrix).
11. **Sobreposições** a resolver: CPQ/produtos/fornecedores/estoque locais vs Gifts/Supply/Estoki.
12. **Sistema sem uso real**: 100% dos dados são de teste; o dono precisa marcar a data de estreia para a purga
    (`DECISOES_PENDENTES_DO_DONO.md:393-404`).
13. Webhooks genéricos e win/loss só ganharam produtor (outbox) em 12/2026 — antes nenhum evento de negócio saía
    (`20261208530000_webhook_outbox_generico.sql:1-18`, `20261201234500_winloss_webhook_outbox.sql:1-15`).
14. Crons de Customer Success (renovação, expansão, QBR, CSAT/CES) só foram agendados em 12/2026
    (`20261208460000_crons_customer_success.sql:1-10`).
15. Documentos `docs/estado/*` e `ESTADO_ATUAL.md` são declarados **obsoletos** (medidos no banco errado) — não usar.
16. **Configurações sem efeito (C7, v1.5; C7-A-04, conferido em 07/12/2026):** a tela `/automacoes` grava regras em `workflow_rules` que nenhuma rotina lê (só a própria tela, `src/hooks/useWorkflowRules.ts:123-208`), e os limites de contato por vendedor (ligações e mensagens por dia, intervalo mínimo; `src/components/cadences/ContactRulesDialog.tsx`, `src/components/sales/cadence/ContactFrequencyRules.tsx`) ficam gravados sem que a cadência os respeite (`max_calls_per_day` em `supabase/functions` = 0). O gestor configura e nada acontece. Pelo plano (CH-50/CH-52), essas telas saem do menu com aviso "em migração" até o porte do Sales Machine (plano-D21) trazer os limites por número do vendedor. **[DEFEITO]**. Melhorou: o `workflow-executor` de `/workflows` hoje grava de verdade (`supabase/functions/workflow-executor/index.ts:146-160`).

---

## 9. Equivalente no Bitrix24
- **CRM Orçamentos** (pipeline de 14 etapas: Solicitações-Orçamento (DRAFT) → Fazendo-Orçamento (SENT) → Solicitação/Revisão/
  Correção de Layout → Gerar/Revisar PDF → Enviar Orçamento + Arte (n8n envia por WhatsApp/e-mail) → Orçamento Enviado →
  Negociação → Follow Up → Aprovado / Perdemos) — servidor `02 - Planos e Análises\MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md`
  §3 e `CRM_ORCAMENTOS_HEFLO.docx`. No Champions isso virou: status de `quotes` (5 valores) + pipeline de `sales` + botão
  Enviar; as etapas de layout/arte ficaram fora (Design).
- **Negócios (deals) e Empresas** do CRM Bitrix → `sales` e `clients`/`icp_data` (sync ativo, §6.7).
- **SPA 2006 — Análise de crédito** → `orders.credit_status` + Finance (`20261128130000_…sql:1`).
- **SPA Follow Up** (venda morna) → `/follow-up` e cadência `quote_followup` (sem dado).
- Pipeline "Pedidos" (imagens em `02 - Planos e Análises\00 - Pipeline - Visão Geral - Pedidos\`) → `/acompanhamento-pedidos`
  (incompleto, §4.4).

---

## 10. Fontes consultadas
- Repo: `AGENTS.md`, `README.md`, `docs/agentes/mapa-do-sistema.md`, `docs/agentes/vercel-deploy.md`, `docs/RUNBOOK.md:179-240`,
  `docs/decisions/ADR-001`, `ADR-005`, `docs/DECISOES_PENDENTES_DO_DONO.md`, `docs/estado/*` (só cabeçalhos — obsoletos),
  `inventario/estado/banco.json` (2026-11-12), `src/routes/AppRoutes.tsx`, `src/routes/routeAccess.ts`,
  `src/integrations/supabase/types.ts`, `src/hooks/useQuotes.ts`, `src/hooks/usePipeline.ts`, `src/hooks/orders/*`,
  `src/hooks/admin/useCreditAnalysis.ts`, `src/hooks/useCommissions.ts`, `src/components/quotes/*`,
  `src/components/orders/orderHelpers.ts`, `src/pages/Orcamentos.tsx`, `src/pages/admin/*`, `supabase/config.toml`,
  `supabase/functions/{receive-quote-sync,receive-quote-webhook,notify-v4-quote-status,notify-quote-conversion,send-quote-to-client,check-quote-expiration,credit-dispatch,receive-credit-decision,supply-dispatch,receive-design-sync,send-multichannel-message,whatsapp-inbound-webhook,send-transactional-email,bitrix24-sync,helpdesk-sync,external-db-bridge,_shared/sale-statuses.ts}`,
  migrations `20260224122543`, `20260224142333`, `20260416170135`, `20260422151947`, `20260508113718`, `20260706160203`,
  `20260706211719`, `20260707102536`, `20260708133041`, `20260718000001`, `20260718000005`, `20261001200000`, `20261001213000`,
  `20261001220100`, `20261013130000`, `20261112224500`, `20261125150000`, `20261126090000`, `20261128130000`, `20261201234500`,
  `20261208450000`, `20261208460000`, `20261208530000`.
- Outros repos (só para confirmar a outra ponta): `Promo_Gifts_V4/supabase/functions/quote-sync-promo-champions/index.ts`,
  `Promo_Gifts_V4/supabase/migrations/20260710113150_fn_notify_champions_on_quote_status.sql`,
  `Promo_Finance_V2/supabase/functions/credito-analise/index.ts`, `Promo_Supply_V2/supabase/functions/receive-os-sync/mapping.ts`,
  `Promo_Design_V2/supabase/functions/integration-dispatcher/adapters/champions.ts`; busca sem acerto em Zapp_Web_V2, Singu_V2,
  Promo_Lux_V2, Estoki_V2, Fast_Gravacoes_V2, Loggi_Flow_V2, Lalamove_V2.
- Acervo: `~/Acervo-IA/sistemas/promo-champions/LEIAME.md`, `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`,
  conversa `~/Acervo-IA/conversas/claude/Adm01/2026-07/2026-07-09_integracao-entre-promo-gifts-v4-e-promo-champions-v2_52247d80.md` (resumo);
  `~/projetos/_docs/Promo_Champions_V2.1/MAPA-INTEGRACAO.md`.
- Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Champions\`: `LEIA-ME.txt`, listagem de `01 - Ideias e Requisitos`,
  `02 - Planos e Análises` (`MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md`, `INVENTARIO_COMPLETO_SISTEMA.md`, `CRM_ORCAMENTOS_HEFLO.docx`),
  `03 - APIs e Integrações`, `Comercial\` (listagem; `00 - Política Comercial - Gestão de Clientes\Regulamento Vendedores - Política de Vendas - .docx`:
  pedido só com estoque no fornecedor; prazo menor que o padrão só com autorização de Compras/Logística/Diretor).
  Scripts: `~/projetos/_tmp/claude/manual/ps/champ-{ls,2,3}.ps1`; cópias em `~/projetos/_tmp/claude/manual/ps/copias/champ/`.
