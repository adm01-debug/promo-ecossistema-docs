# Dossiê — Brindes Sicoob V2 (portal de compras de brindes das cooperativas Sicoob)

> Gerado em 06/12/2026, somente leitura. Base: `~/projetos/Brindes_Sicoob_V2` em `origin/main` **3074f5435 (2026-12-06)**.
> Legenda: **[REAL]** implementado e ligado (rota + tela + dados) · **[PARCIAL]** existe mas incompleto, inerte ou sem uso real · **[PLANEJADO]** só em plano/doc/conversa.
> Sem evidência = **NÃO VERIFICADO**.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Brindes Sicoob V2 — "Portal corporativo de brindes" | `README.md:1-3` |
| Repositório definitivo | `adm01-debug/Brindes_Sicoob_V2` (público), branch `main` | `AGENTS.md` > "Fluxo Git" |
| Versões anteriores | `sicoob-gifts-hub` (dez/2025), `sicoob-gift-flow`, `Brindes_Sicoob_V1`, `open-insights` (protótipo de layout de 26/12/2025) | `~/Acervo-IA/sistemas/brindes-sicoob/LEIAME.md` (tabela "Versões"); servidor `40 - SISTEMAS\Brindes Sicoob\90 - Código - Versões Antigas\GitHub - Versões\` |
| Último commit da main | `3074f5435` 2026-12-06 | `git log -1 origin/main` |
| Produção (front) | `https://brindes-sicoob-v2.vercel.app` (Vercel, projeto `brindes-sicoob-v2`, team `juca1`); Vercel publica a `main` sem esperar o CI | `docs/agentes/servicos.md:5-18` |
| Supabase do portal | **`cfmzkthhgliqelozlmwu`** (Postgres 17.6) | `AGENTS.md` > "Banco"; `supabase/config.toml:1`; `inventario/estado/banco.json` |
| Bancos externos lidos | Catálogo do **Promo Gifts** `doufsxqlfjyuvxuezpln` (somente leitura imposta em código); CRM do **SINGU** `pgxfvjmuubtbowutlide` (via `crm-db-bridge`) | `AGENTS.md` > "Banco"; `~/projetos/Promo_Gifts_V4/AGENTS.md` (doufs… = banco do Gifts); `~/projetos/Singu_V2/AGENTS.md` (pgxf… = Supabase canônico do SINGU) |
| Stack | Vite 6 + React 18 + TS, Supabase (110 pastas de edge functions, 656 migrations), Tailwind/shadcn | `AGENTS.md` > "Stack e comandos" |
| Departamento dono | **NÃO VERIFICADO** — `LEIA-ME.txt` do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Pelo desenho, é ferramenta do **Comercial** (vendedor da carteira Sicoob) com usuários do lado do cliente (cooperativas) | `\\192.168.1.200\Gestão\40 - SISTEMAS\Brindes Sicoob\LEIA-ME.txt` |
| Quem usa | Lado Sicoob: Gerente de PA, Comprador PAC, Agente, Gestor Singular (`comprador_singular`), Gestor de Compras. Lado Promo: **vendedor** (comercial da carteira Sicoob), **supervisor** ("Gestão comercial Promo Brindes, acesso a todas as cooperativas"), **dev** | `src/lib/roles.ts:4-90`; `SICOOB_TESTING.md:27-31` |
| Estado de uso real | **Em construção, sem operação real.** Medido em 30/11: `quotes` 0 linhas, `orders` 0, `sicoob_orders` 14 (teste), `profiles` 14, `user_roles` 15; "cerca de 10 usuários" | `inventario/estado/banco.json` (medido_em 2026-11-30); `docs/audits/AUDITORIA_10_10_2026-11-28.md:38` |

Origem do código: o portal nasceu como **cópia do app do Promo Gifts** ("plataforma B2B dual-mode: Catálogo Geral + Especialização Sicoob") e herdou catálogo, simulador, kits, mockup IA, Magic Up, BI etc. (`docs/INVENTARIO_FUNCIONALIDADES_v2.md:1-20`; a allowlist de CORS ainda aceita `promogifts.com.br` — `docs/agentes/servicos.md:70-72`).

---

## 2. Papel no ecossistema

**O que é.** Um "e-commerce B2B de um cliente só": a loja/portal de compras de brindes da Promo para o **Sistema Sicoob**. O dono descreveu a dinâmica em 26/12/2025: *"cada gerente de cada agência (P.A., Posto de Atendimento) seleciona os itens… envia via adm do site ao seu gestor de compras, que alinha com eles os detalhes e, se achar válido, envia ao vendedor responsável pela carteira… o comprador atende várias filiais, coleta o pedido de todas e envia tudo de uma vez para o vendedor da nossa empresa"* (`~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-26_sicoob-premium_2834102b.md:31`). A cadeia planejada era **Gerente P.A. → Gestor Compras → Comprador Central → Vendedor** (mesma conversa, linha 185).

O código atual implementa essa cadeia **dentro do próprio portal**: catálogo (lido do banco do Promo Gifts), orçamento montado pelo vendedor e aprovado/assinado pelo cliente por link, conversão em **pedido Sicoob** com hierarquia Central → Singular → PA, **verba mensal do PA** (planejado/reservado/comprometido/consumido), **alçada de aprovação** com delegação e escalonamento à diretoria, **consolidação** de vários pedidos de PAs em um lote para o vendedor, e depois — também dentro do portal — arte (versões e aprovação), parcelas/pagamentos, nota fiscal anexada, envio/rastreio e recebimento.

**O que NÃO é responsabilidade dele (fronteiras).**
- Não é dono do catálogo nem do preço: produtos, variações, estoque, técnicas de gravação e preço vêm do **Promo Gifts** (`doufsxqlfjyuvxuezpln`), lido por `external-db-bridge`, e **o portal é proibido de escrever lá** (`supabase/functions/_shared/external-read-only.ts:19-21`, citado em `docs/agentes/regras-dominio.md:40-42`).
- Não é dono do cadastro de empresas/contatos: ao montar o orçamento, a empresa/contato do cliente é buscada no **CRM do SINGU** (`crm-db-bridge`, tabelas `companies`, `contacts`, `company_addresses`, `contact_emails`, `contact_phones`, `customers`, `suppliers`, `carriers` — `supabase/functions/crm-db-bridge/index.ts:267-270`; uso em `src/components/quotes/CompanyContactSelector.tsx:10`).
- **Hoje ele NÃO entrega o pedido a nenhum outro sistema da Promo** (Champions, Supply, Design, Finance, Fast, Estoki, Zapp). Não há uma linha de código que chame esses sistemas (busca por `champions|zapp|evolution|task.gifts|promo_gifts` em `supabase/functions` só acha texto de prompt/canais genéricos). Ou seja: pela arquitetura aprovada, o pedido deveria nascer/ser espelhado no **Promo Champions** (dono do pedido) — isso **não existe**.
- A única saída para o CRM antigo (Bitrix24 via n8n) foi **desligada em 28/11/2026** (ver §6).

---

## 3. Funcionalidades (por módulo)

### 3.1 Catálogo e produto — **[REAL]**, dados do Promo Gifts
- `/` (Index), `/produtos` e `/filtros` (FiltersPage): grade virtualizada, 3 layouts (grade/lista/tabela), filtros por categoria, material, cor, preço, fornecedor, técnica, público-alvo; seleção em lote para comparar ou orçar (`README.md` > "Módulos Principais" §1).
- `/produto/:id` (ProductDetail), `/novidades`, `/colecoes` e `/colecoes/:id`, `/favoritos`, `/comparar`, `/estoque` (StockDashboardPage), `/reposicao` (ReplenishmentsPage), `/tendencias`, `/inteligencia-comercial`, `/ferramentas/bi` e `/ferramentas/bi/comparar`, `/dropbox` (navegador de arquivos Dropbox).
- Aviso de **preço defasado**: `stale` após o limite (padrão 60 dias), `aging` na metade; preço sem data não avisa (`src/utils/price-freshness.ts:25,68-78,103-105`, citado em `docs/agentes/regras-dominio.md:45-53`). Tela de ajuste `/admin/validade-precos`.
- Compartilhamento público por token: coleção (`/colecao-publica/:token`, `/public/colecao/:token`), comparação, lista de favoritos, kit, dossiê de BI — com "reações" anônimas (edges `*-public-react`).

### 3.2 Ferramentas de venda (herdadas do Promo Gifts) — **[REAL]** com IA via Lovable AI Gateway
- `/simulador` (wizard 4 etapas: Local → Grupo → Variação → Configuração) e `/simulador-precos`, `/busca-preco` — cálculo de personalização por faixa de quantidade (`README.md` §2).
- `/montar-kit` (KitBuilderPage), `/meus-kits`, templates de kit (`/admin/kit-templates`, `/admin/kit-templates/metricas`); orçamento de kit via edge `sicoob-kit-quote`, conferência de catálogo "tudo ou nada" (`supabase/functions/sicoob-kit-quote/catalog.ts:99-119`).
- `/mockup-generator` e `/mockups/historico` (mockup por IA, edge `generate-mockup`), `/magic-up` (peças publicitárias por IA), `/match` (ProductMatchPage), assistente "Flow" (`expert-chat`), agente de voz (ElevenLabs).
- Observação: estes mockups são **mockups de venda gerados por IA**, não a arte final de produção do Promo Design.

### 3.3 Orçamentos (vendedor) — **[REAL]** no código, **sem uso real** (0 orçamentos em 30/11)
- `/orcamentos`, `/orcamentos/lista`, `/orcamentos/kanban`, `/orcamentos/dashboard`, `/orcamentos/templates`, `/orcamentos/historico-aprovacoes`, `/meus-orcamentos`.
- `/orcamentos/novo` e `/orcamentos/:id/editar` (QuoteBuilderPage): escolhe empresa/contato no CRM do SINGU, itens do catálogo, personalização, markup de negociação, desconto, frete. O **servidor recalcula o total** (`save_quote_atomic`) e exige **atestado de preço** válido por 5 min (`quote-price-attestation`, guarda `guard_quote_price_attestation`) (`docs/audits/AUDITORIA_10_10_2026-11-28.md:301-302`).
- `/orcamentos/:id` e `/orcamentos/:id/visualizar` (QuoteViewPage): PDF, envio ao cliente. Botão **"Enviar ao cliente"**: marca `sent` e dispara e-mail `quote_sent` com o link público `/proposta/:token` (`src/pages/quote-view/QuoteBitrixSync.ts:1-46`). Até 28/11 este botão era "Sincronizar" com o Bitrix.
- `/carrinhos`, `/carrinhos/novo`, `/carrinhos/:cartId` (SellerCartsPage): "workspace de carrinhos do vendedor" — o carrinho é importado para o montador de orçamento (`src/hooks/quote/useQuoteInitialization.ts:370-371`).
- Aprovação de **desconto** acima da alçada do vendedor: tabela `discount_approval_requests`, tela `/admin/limites-desconto`; **alçada hoje desligada** para 100% dos vendedores (0 linhas em `seller_discount_limits`) e desconto em R$ fura a alçada (`docs/audits/AUDITORIA_10_10_2026-11-28.md:303-305`). **[PARCIAL]**
- Lembretes de follow-up de orçamento (cron/edge `quote-followup-reminders`).
- Recompra: pedido antigo vira orçamento novo (`sicoob-reorder`, `QuoteService.reorderFromOrder` em `src/hooks/quotes/useQuotes.ts:258-273`).

### 3.4 Aprovação do orçamento pelo cliente (link público) — **[REAL]**
- `/proposta/:token`, `/approve/:token`, `/public/orcamento/:token/aprovacao` (QuoteApprovalPage). O cliente vê a proposta **sem custos/margens** (`get_public_quote_approval`) e **aprova ou recusa com assinatura** (nome, documento, desenho da assinatura, IP, user agent) via edge `quote-approval` → RPC `submit_signed_quote_response` (`supabase/functions/quote-approval/index.ts:63-82`).

### 3.5 Pedidos Sicoob — **[REAL]** no código, 14 pedidos de teste
- `/sicoob/pedidos` (lista), `/sicoob/pedidos/kanban`, `/sicoob/pedidos/:id` (detalhe com abas de itens, aprovação, arte, financeiro, NF, envio, auditoria), `/sicoob/vendas` (SellerPanelPage), `/sicoob/logistica` (LogisticsReportPage).
- **Converter orçamento em pedido** (botão em `src/components/quotes/QuoteConvertToOrder.tsx`): RPC `convert_quote_to_sicoob_order` — só orçamento `approved`/`approved_singular`, só o vendedor dono ou admin/manager/supervisor/dev; resolve PA e cooperativa, revalida fórmula de preço `brl-v1`, cria `sicoob_orders` em `pending` e marca o orçamento `converted` (`supabase/migrations/20260922224500_convert_quote_to_sicoob_order.sql:78-254`).
- **Pedir aprovação** (`request_sicoob_order_approval`), **aprovar** (`approve_sicoob_order`: trava linhas, exige total igual ao submetido, resolve autoridade e delegação), **rejeitar**, **escalar à diretoria** (`escalated_to_board`) (`docs/audits/AUDITORIA_10_10_2026-11-28.md:302`; `supabase/migrations/20260912120000_sicoob_approval_policy_guards.sql`).
- **Arte do pedido**: versões em `sicoob_order_artwork_versions` (arquivo, SHA-256, status `pending/approved/rejected/revision`, feedback); upload via `sicoob-artwork-register`, decisão via RPC `decide_sicoob_order_artwork` pelo aprovador Sicoob (`supabase/migrations/20260912180000_sicoob_finance_artwork.sql`; `src/hooks/orders/extensions/useOrderPilotApprovals.ts:69`).
- **Financeiro do pedido**: parcelas em `sicoob_order_payments` (parcela, valor, vencimento, pago, estornado, `pending/paid/overdue/cancelled/refunded`), registro por RPC `record_sicoob_order_payment` e estorno `refund_sicoob_order_payment`; cron `sicoob-materialize-overdue-payments` (a cada hora) marca atraso. Quem pode: dev, supervisor, admin, manager, gestor_compras, comprador_singular (`sicoob_actor_can_manage_finance`, mesma migration). **Registro manual** — não há boleto, PIX, banco nem integração com Promo Finance.
- **Nota fiscal**: anexar PDF/XML em `sicoob_order_invoices` (número, chave de acesso, data, valor) via `add_sicoob_order_invoice` e `sicoob-document-ingest` (antivírus) — **upload manual**, não emite NF.
- **Envio**: `sicoob_order_shipments` (transportadora em texto livre, código de rastreio, previsão, foto do comprovante de entrega) — **sem integração com transportadora** (busca por Rodonaves/Melhor Envio/Frenet/Loggi/Lalamove/Correios não acha integração).
- **Recebimento por PA**: `sicoob_delivery_destinations`, `sicoob_delivery_allocations`, `sicoob_delivery_receipt_events`.
- SLA do pedido: cron `sicoob-refresh-order-sla` a cada 15 min; SLA fixo de 48 h corridas, sem feriados (`docs/audits/AUDITORIA_10_10_2026-11-28.md:308`).

### 3.6 Estrutura Sicoob, verba e governança — **[REAL]**
- Lado cooperativa: `/dashboard-pa`, `/pa/verba` (carteira de verba do PA), `/gestor` (painel do gestor), `/gestor/aprovacoes`, `/gestor/delegacoes`, `/gestor/agregados` (**consolidação**: agrupa pedidos de vários PAs da Singular em um lote para o vendedor; `dispatch_sicoob_order_consolidation` exige destinos completos e move os pedidos para `logistic` — `supabase/migrations/20260927213000_sicoob_consolidation_concurrency.sql`), `/gestor/convites` (convida usuários; aceite em `/convite/:token`), `/gestor/verbas`, `/gestor/centros-custo` (rateio por centro de custo), `/gestor/alertas`, `/gestor/auditoria`, `/gestor/compras`, `/gestor/orcamentos`, `/relatorios/sicoob`, `/kpis/sicoob`, `/vendedor/dashboard`.
- **Verba do PA** é mensal: saldo livre = planejado − reservado − comprometido − consumido; validada por trigger no banco (`docs/agentes/regras-dominio.md:65-73`). Defeito conhecido: competência em UTC (pedido após 21h do último dia cai no mês seguinte) (`docs/audits/AUDITORIA_10_10_2026-11-28.md:307`).
- Cadastros (admin Promo): `/admin/sicoob`, `/admin/centrais`, `/admin/cooperativas`, `/admin/singulares`, `/admin/pas`, `/admin/verbas`, `/admin/sicoob/notificacoes` (reconciliação da fila de avisos de aprovação).

### 3.7 Administração, marketing e técnica — **[REAL]** (a maioria herdada)
- Admin: usuários (`/admin/usuarios`, `/admin/usuarios/promover`), papéis e permissões (`/admin/roles`, `/admin/permissoes`, `/admin/role-permissoes`), cadastros, categorias, qualidade do catálogo, CMS, newsletter e campanhas (atrás da flag `feature_marketing_newsletter` — `PENDENCIAS.md`, rechecagem 02/12), auditoria, business dashboard, vídeos de variantes, temas.
- Dev: conexões e credenciais (`/admin/conexoes`), banco externo, prompts de IA, consumo de IA, workflows, telemetria, performance, segurança (RLS, chaves MCP, migração de papéis, tentativas de login, rate limit, negações de RLS), QA (preflight, evidências de release, execuções), `/status`.

### 3.8 Todas as rotas (146, medidas por `scripts/inventario/gerar-rotas.mjs` em `inventario/estado/rotas.json`)

Guardas: `AdminRoute` = admin/supervisor; `DevRoute` = dev; `SicoobRoute` = papéis Sicoob; "login" = qualquer usuário autenticado.

**Grupo `App (src/App.tsx)`**

| Rota | Tela | Guarda | No menu |
|---|---|---|---|
| `*` | NotFound | pública | |
| `/` | Index (catálogo/início) | login | sim |
| `/403` | ForbiddenPage | pública | |
| `/admin/aprovacoes-desconto` | redireciona para `/admin/usuarios?tab=discounts` | AdminRoute | |
| `/admin/design-system/colors` | ColorDocumentationPage | AdminRoute | |
| `/admin/saude-testes` | TestDashboard | AdminRoute | |
| `/admin/temas` | AdminTemasPage | login | |
| `/clientes` | ClientsPage | login | |
| `/configuracoes` | MeuPerfilPage | login | |
| `/dashboard` | CustomizableDashboard | login | sim |
| `/notificacoes` | NotificationsPage | login | |
| `/pedidos` | OrdersPage (pedido "legado", tabela `orders`) | login | |
| `/pedidos/:id` | OrderDetailPage (legado) | login | |
| `/pedidos/:id/auditoria` | OrderAuditPage | login | |
| `/perfil` | MeuPerfilPage | login | |
| `/clientes/:id` (constante `CLIENT_DETAIL_ROUTE`) | ClientDetailPage | login | |

**Grupo `admin.ts`**

| Rota | Tela (src/pages) | Guarda | No menu |
|---|---|---|---|
| `/admin/auditoria` | admin/AdminAuditPage.tsx | AdminRoute | |
| `/admin/auditoria/evidencias` | admin/AuditEvidenceDashboard.tsx | AdminRoute | |
| `/admin/business` | admin/AdminBusinessDashboardPage.tsx | AdminRoute | |
| `/admin/cadastros` | admin/AdminCadastrosPage.tsx | AdminRoute | sim |
| `/admin/campanhas` | admin/AdminCampanhasPage.tsx | AdminRoute | sim |
| `/admin/categories` | admin/AdminCategoriesPage.tsx | AdminRoute | sim |
| `/admin/centrais` | admin/AdminCentraisPage.tsx | AdminRoute | sim |
| `/admin/cms` | admin/AdminCMSPage.tsx | AdminRoute | sim |
| `/admin/cooperativas` | admin/AdminCooperativasPage.tsx | AdminRoute | sim |
| `/admin/kit-templates` | admin/KitTemplatesAdminPage.tsx | AdminRoute | |
| `/admin/kit-templates/metricas` | admin/KitTemplatesMetricsPage.tsx | AdminRoute | |
| `/admin/limites-desconto` | admin/SellerDiscountLimitsAdminPage.tsx | AdminRoute | |
| `/admin/newsletter` | admin/AdminNewsletterPage.tsx | AdminRoute | sim |
| `/admin/pas` | admin/AdminPAsPage.tsx | AdminRoute | sim |
| `/admin/permissoes` | PermissionsPage.tsx | AdminRoute | |
| `/admin/qa/run/:id` | admin/qa/QARunDetailPage.tsx | AdminRoute | |
| `/admin/qualidade-catalogo` | admin/AdminQualidadeCatalogoPage.tsx | AdminRoute | sim |
| `/admin/role-permissoes` | RolePermissionsPage.tsx | AdminRoute | |
| `/admin/roles` | RolesPage.tsx | AdminRoute | |
| `/admin/sicoob` | admin/sicoob/SicoobManagementPage.tsx | AdminRoute | sim |
| `/admin/sicoob/notificacoes` | admin/sicoob/SicoobApprovalReconciliationPage.tsx | AdminRoute | sim |
| `/admin/singulares` | admin/AdminSingularesPage.tsx | AdminRoute | sim |
| `/admin/usuarios` | admin/AdminUsuariosPage.tsx | AdminRoute | sim |
| `/admin/usuarios/promover` | admin/AdminPromoverUsuarioPage.tsx | AdminRoute | |
| `/admin/verbas` | admin/AdminVerbasPage.tsx | AdminRoute | sim |
| `/admin/video-variantes` | admin/AdminVideoVariantsPage.tsx | AdminRoute | |

**Grupo `dev.ts`**

| Rota | Tela (src/pages) | Guarda | No menu |
|---|---|---|---|
| `/admin/auditoria-propriedade` | admin/OwnershipAuditAdminPage.tsx | DevRoute | |
| `/admin/conexoes` | admin/AdminConexoesPage.tsx | DevRoute | sim |
| `/admin/conexoes/status` | admin/AdminConexoesPage.tsx | DevRoute | |
| `/admin/consumo-ia` | admin/AdminAiUsagePage.tsx | DevRoute | |
| `/admin/external-db` | admin/AdminExternalDbPage.tsx | DevRoute | |
| `/admin/login-attempts` | admin/AdminLoginAttemptsPage.tsx | DevRoute | |
| `/admin/performance` | admin/AdminPerformancePage.tsx | DevRoute | |
| `/admin/prompts-ia` | admin/AdminPromptsIAPage.tsx | DevRoute | sim |
| `/admin/qa/preflight` | admin/qa/PreflightPage.tsx | DevRoute | sim |
| `/admin/qa/release-evidences` | admin/qa/ReleaseEvidencesPage.tsx | DevRoute | sim |
| `/admin/rate-limit` | RateLimitDashboardPage.tsx | DevRoute | |
| `/admin/rbac-rotas` | admin/AdminRbacRoutesPage.tsx | DevRoute | sim |
| `/admin/rls-denials` | admin/RlsDenialsAdminPage.tsx | DevRoute | |
| `/admin/seguranca` | admin/AdminSegurancaPage.tsx | DevRoute | sim |
| `/admin/seguranca-acesso` | admin/AdminSegurancaAcessoPage.tsx | DevRoute | sim |
| `/admin/seguranca/chaves` | admin/AdminSegurancaChavesPage.tsx | DevRoute | |
| `/admin/seguranca/migracao-papeis` | admin/AdminMigracaoPapeisPage.tsx | DevRoute | |
| `/admin/seguranca/rls` | admin/RLSAuditPage.tsx | DevRoute | sim |
| `/admin/telemetria` | admin/AdminTelemetriaPage.tsx | DevRoute | sim |
| `/admin/validade-precos` | admin/PriceFreshnessSettings.tsx | DevRoute | |
| `/admin/workflows` | admin/AdminWorkflowsPage.tsx | DevRoute | sim |
| `/external-db-test` | ExternalDatabaseTest.tsx | DevRoute | |
| `/sicoob/qa/preflight` | admin/qa/PreflightPage.tsx | DevRoute | |
| `/status` | SystemStatusPage.tsx | DevRoute | |

**Grupo `products.ts`**

| Rota | Tela (src/pages) | Guarda | No menu |
|---|---|---|---|
| `/colecoes` | CollectionsPage.tsx | login | sim |
| `/colecoes/:id` | CollectionDetailPage.tsx | login | |
| `/comparar` | ComparePage.tsx | login | sim |
| `/dropbox` | DropboxBrowserPage.tsx | login | |
| `/estoque` | StockDashboardPage.tsx | login | sim |
| `/favoritos` | FavoritesPage.tsx | login | sim |
| `/ferramentas/bi` | BusinessIntelligencePage.tsx | login | sim |
| `/ferramentas/bi/comparar` | ClientComparatorPage.tsx | login | |
| `/filtros` | FiltersPage.tsx | login | sim |
| `/inteligencia-comercial` | CommercialIntelligencePage.tsx | login | sim |
| `/meus-kits` | KitLibraryPage.tsx | login | |
| `/mockups/historico` | MockupHistoryPage.tsx | login | |
| `/novidades` | NoveltiesPage.tsx | login | sim |
| `/produto/:id` | ProductDetail.tsx | login | |
| `/produtos` | FiltersPage.tsx | login | |
| `/reposicao` | ReplenishmentsPage.tsx | login | sim |
| `/tendencias` | TrendsPage.tsx | login | sim |

**Grupo `public.ts`** (sem login)

| Rota | Tela (src/pages) | Observação |
|---|---|---|
| `/approve/:token` | QuoteApprovalPage.tsx | aprovação do orçamento pelo cliente |
| `/proposta/:token` | QuoteApprovalPage.tsx | link enviado no e-mail `quote_sent` |
| `/public/orcamento/:token/aprovacao` | QuoteApprovalPage.tsx | alias |
| `/colecao-publica/:token`, `/public/colecao/:token` | PublicCollectionPage.tsx | coleção compartilhada |
| `/comparar-publica/:token`, `/public/comparativo/:token` | PublicComparisonPage.tsx | comparação compartilhada |
| `/dossie/:token`, `/public/dossie/:token` | PublicDossierPage.tsx | dossiê de BI |
| `/kit/:token`, `/public/kit/:token` | PublicKitViewPage.tsx | kit compartilhado |
| `/lista-publica/:token`, `/public/favoritos/:token` | PublicFavoriteListPage.tsx | favoritos compartilhados |
| `/convite/:token` | sicoob/SicoobInvitationAcceptPage.tsx | aceite de convite de usuário Sicoob |
| `/demonstracao` | sicoob/DemoPortalPage.tsx | só dev ou `VITE_ENABLE_DEMO_PAGES=true` |
| `/loja-demo` | sicoob/StorefrontDemoPage.tsx | idem |
| `/login` | Auth.tsx | |
| `/reset-password` | ResetPassword.tsx | |
| `/sso/callback` | SSOCallbackPage.tsx | |
| `/verificacao` | VerificationPage.tsx | |

**Grupo `quotes.ts`**

| Rota | Tela (src/pages) | Guarda | No menu |
|---|---|---|---|
| `/carrinhos` | SellerCartsPage.tsx | login | sim |
| `/carrinhos/:cartId` | SellerCartsPage.tsx | login | |
| `/carrinhos/novo` | SellerCartsPage.tsx | login | |
| `/meus-orcamentos` | MeusOrcamentos.tsx | login | sim |
| `/orcamentos` | QuotesListPage.tsx | login | |
| `/orcamentos/:id` | QuoteViewPage.tsx | login | |
| `/orcamentos/:id/editar` | QuoteBuilderPage.tsx | login | |
| `/orcamentos/:id/visualizar` | QuoteViewPage.tsx | login | |
| `/orcamentos/dashboard` | QuotesDashboardPage.tsx | login | |
| `/orcamentos/historico-aprovacoes` | quotes/QuoteApprovalHistoryPage.tsx | login | |
| `/orcamentos/kanban` | QuotesKanbanPage.tsx | login | |
| `/orcamentos/lista` | QuotesListPage.tsx | login | |
| `/orcamentos/novo` | QuoteBuilderPage.tsx | login | sim |
| `/orcamentos/templates` | QuoteTemplatesPage.tsx | login | |

**Grupo `sicoob-rbac.ts`** (todas com `SicoobRoute`)

| Rota | Tela (src/pages) | No menu |
|---|---|---|
| `/dashboard-pa` | sicoob/PADashboardPage.tsx | sim |
| `/gestor` | sicoob/GestorDashboardPage.tsx | sim |
| `/gestor/agregados` | sicoob/GestorConsolidatedOrdersPage.tsx | sim |
| `/gestor/alertas` | sicoob/GestorAlertsPage.tsx | sim |
| `/gestor/aprovacoes` | sicoob/GestorApprovalsPage.tsx | sim |
| `/gestor/auditoria` | sicoob/GestorAuditPage.tsx | |
| `/gestor/centros-custo` | sicoob/admin/CostCentersPage.tsx | sim |
| `/gestor/compras` | GestorCompras.tsx | |
| `/gestor/convites` | sicoob/SicoobInvitationsPage.tsx | sim |
| `/gestor/delegacoes` | sicoob/GestorDelegationsPage.tsx | sim |
| `/gestor/verbas` | sicoob/GestorBudgetsPage.tsx | sim |
| `/kpis/sicoob` | sicoob/reports/SicoobKpiPage.tsx | sim |
| `/pa/verba` | sicoob/PAWalletPage.tsx | |
| `/relatorios/sicoob` | sicoob/reports/SicoobReportsPage.tsx | sim |
| `/vendedor/dashboard` | sicoob/vendedor/SellerDashboardPage.tsx | sim |

**Grupo `sicoob.ts`** (todas com `SicoobRoute`)

| Rota | Tela (src/pages) | No menu |
|---|---|---|
| `/gestor/orcamentos` | GestorOrcamentos.tsx | sim |
| `/sicoob/logistica` | sicoob/LogisticsReportPage.tsx | sim |
| `/sicoob/pedidos` | sicoob/orders/OrdersPage.tsx | sim |
| `/sicoob/pedidos/:id` | sicoob/orders/OrderDetailPage.tsx | |
| `/sicoob/pedidos/kanban` | sicoob/orders/OrdersKanbanPage.tsx | sim |
| `/sicoob/vendas` | sicoob/orders/SellerPanelPage.tsx | |

**Grupo `tools.ts`**

| Rota | Tela (src/pages) | Guarda | No menu |
|---|---|---|---|
| `/ajuda` | HelpCenterPage.tsx | login | |
| `/busca-preco` | AdvancedPriceSearchPage.tsx | login | sim |
| `/instalar` | PWAInstallPage.tsx | login | |
| `/magic-up` | MagicUp.tsx | login | sim |
| `/match` | ProductMatchPage.tsx | login | sim |
| `/mockup-generator` | MockupGenerator.tsx | login | sim |
| `/montar-kit` | KitBuilderPage.tsx | login | sim |
| `/simulador` | SimuladorWizard.tsx | login | sim |
| `/simulador-precos` | PriceSimulatorPage.tsx | login | sim |

> `docs/ROUTES.md` (gerado) está desatualizado: faltam `/gestor/alertas`, `/gestor/centros-custo`, `/gestor/verbas`, `/orcamentos/historico-aprovacoes`, `/admin/centrais`, `/admin/qualidade-catalogo` e outros que o `rotas.json` traz.

### 3.9 Edge functions (110 pastas; 95 publicáveis pelo workflow; fonte: `supabase/functions/_shared/edge-authz-manifest.ts`)

| Função | Categoria de acesso | O que faz |
|---|---|---|
| `admin-audit-hook` | authenticated | Registra eventos de auditoria do usuário logado |
| `ai-recommendations` | authenticated | Recomendações de produtos por IA |
| `analyze-logo-colors` | public | Extrai paleta de cores de um logo |
| `auth-integrity-check` | dev | Diagnóstico de autenticação |
| `bi-copilot` | authenticated | Copiloto de BI |
| `bi-share-dossier` | public | Dossiê de BI compartilhado por token |
| `bitrix-sync` | supervisor | Sync com Bitrix24 (empresas/deals). **Sem chamador** (`AUDITORIA_10_10…:628`) |
| `block-ip-temporarily` | supervisor | Bloqueio temporário de IP |
| `categories-api` | public | Categorias do catálogo |
| `cleanup-notifications` | service | pg_cron: apaga notificações antigas lidas |
| `cleanup-novelties` | public | Inerte (410) |
| `cnpj-lookup` | public | Consulta CNPJ na API CNPJa |
| `collections-public-react` / `comparisons-public-react` / `favorites-public-react` | public | Reações anônimas em itens compartilhados |
| `collections-watcher` / `favorites-watcher` / `comparison-price-watcher` | service | pg_cron: avisa queda de preço |
| `commemorative-dates` | public | Calendário de datas comemorativas |
| `comparison-ai-advisor` | authenticated | Conselheiro IA na comparação |
| `connection-tester`, `connections-auto-test`, `connections-health-check`, `connections-hub-audit` | dev/service | Testes e saúde das conexões externas |
| `crm-db-bridge` | scoped | Ponte para o CRM externo do **SINGU** (`companies`, `contacts`, endereços, e-mails, telefones, `customers`, `suppliers`, `carriers`) |
| `detect-new-device` | authenticated | Registra dispositivo novo no login |
| `dispatch-notification-queue` | service | Despacha fila de notificações (canais app, e-mail, WhatsApp por preferência) |
| `dropbox-list` | public | Lista arquivos curados do Dropbox |
| `e2e-auth-test`, `e2e-cleanup` | dev/scoped | Apoio a testes E2E (não publicados) |
| `elevenlabs-scribe-token`, `elevenlabs-tts`, `voice-agent` | authenticated | Voz (ElevenLabs) |
| `error-monitor` | supervisor | Monitor de erros |
| `expert-chat` | authenticated | Assistente IA "Flow" |
| `external-connections-sync` | supervisor | Sincroniza credenciais externas |
| `external-db-bridge` | authenticated | Ponte **somente leitura** para o catálogo do **Promo Gifts** |
| `external-db-inspect` | dev | Inspeção do catálogo externo |
| `force-global-logout` | authenticated | Logout global do próprio usuário |
| `full-op-diagnostics`, `get-app-logs`, `qa-block-monitor`, `system-healthcheck`, `migration-health-check` | dev | Diagnóstico técnico |
| `generate-ad-image`, `generate-ad-prompt`, `magic-up-score` | authenticated | Magic Up (peças publicitárias por IA) |
| `generate-mockup` | authenticated | Mockup por IA (Gemini via Lovable AI) |
| `generate-mockup-nanobanana` | authenticated | Stub 410 (consolidado em `generate-mockup`) |
| `generate-product-seo` | authenticated | Texto SEO de produto |
| `get-visitor-info` | public | Geo/IP do visitante |
| `github-credentials-test`, `github-fix-config` | dev | Ferramentas dev via GitHub |
| `health-check` | public | Liveness |
| `image-proxy` | public | Proxy de imagens externas |
| `kit-ai-builder`, `kit-identity-suggest` | authenticated | Kit por IA / identidade visual sugerida |
| `kit-public-view` | public | Kit por token |
| `log-login-attempt` | public | Telemetria de login |
| `manage-users` | supervisor | Gestão de usuários |
| `market-intelligence-insights`, `trends-insights` | authenticated | Insights de mercado/BI |
| `materials-api` | public | Materiais do catálogo |
| `mcp-keys-issue/-revoke/-rotate/-update`, `mcp-server` | dev/scoped | Servidor MCP próprio e chaves |
| `migrate-helper` | public | Desativada (410) |
| `monthly-health-report`, `process-batch-export`, `process-queue`, `process-scheduled-reports`, `send-scheduled-reports`, `send-digest` | service | Workers de relatório/exportação/fila |
| `ownership-audit`, `ownership-repair` | service/supervisor | Auditoria/reparo de registros órfãos |
| `product-webhook` | public | Inerte (410) — webhook antigo do ERP |
| `quote-approval` | public | Cliente aprova/recusa e assina o orçamento por token |
| `quote-followup-reminders` | service | Lembretes de follow-up de orçamento |
| `quote-price-attestation` | authenticated | Revalida preço no catálogo antes de salvar orçamento |
| `quote-public-view` | public | Inerte (410) |
| `quote-sync` | public | **Desativada em 28/11/2026** (410): enviava orçamento ao CRM externo/n8n/SalesPro (`supabase/functions/quote-sync/index.ts:12-16`) |
| `rate-limit-check` | public | Consulta de rate limit |
| `rls-audit`, `rls-integration-tests`, `rls-matrix-export` | dev | Auditoria de RLS |
| `secrets-manager` | dev | Gestão de segredos |
| `secure-upload` | authenticated | Upload com antivírus VirusTotal |
| `semantic-search`, `visual-search` | public | Busca semântica e por imagem |
| `send-notification` | service | Disparo interno de notificação |
| `send-transactional-email` | authenticated | E-mail (Resend): `quote_sent`, `quote_approved`, `quote_rejected`, `order_created`, `sicoob_order_status_change` (`send-transactional-email/resolve.ts:49-50`) |
| `sicoob-approval-notifications` | service | Worker da fila de avisos de aprovação (e-mail Resend ou Slack) |
| `sicoob-approval-reconciliation` | supervisor | Reconciliação de avisos de aprovação falhos |
| `sicoob-artwork-register` | authenticated | Registra versão de arte do pedido |
| `sicoob-document-ingest` | authenticated | Inspeciona, escaneia e promove documentos do pedido |
| `sicoob-kit-quote` | authenticated | Orçamento de kit |
| `sicoob-reorder` | authenticated | Recompra (pedido → novo orçamento) |
| `sicoob-seed`, `sicoob-seed-qa`, `sicoob-seed-debug` | dev | Cria topologia de teste Central/Singular/PA |
| `step-up-verify`, `validate-access` | authenticated | MFA step-up e validação de acesso |
| `sync-quote-bitrix` | authenticated | Enviava o orçamento ao Bitrix24 via n8n; **sem chamador desde 28/11** (`src/pages/quote-view/QuoteBitrixSync.ts:3-4`) |
| `tests` | — | Smoke tests |
| `verify-email` | authenticated | Inerte (410) |
| `webhook-dispatcher` | scoped | Envia eventos para webhooks de saída cadastrados (`outbound_webhooks`), com HMAC e retentativa |
| `webhook-inbound` | scoped | Recebe webhooks externos por `?slug=` com HMAC e grava em `inbound_webhook_events` |

### 3.10 Tabelas principais (244 em `public`, medido em 30/11 — `inventario/estado/banco.json`)

- **Orçamento**: `quotes` (status, seller_id, client_*, `bitrix_*` legado, pa_id), `quote_items`, `quote_item_personalizations`, `quote_history`, `quote_comments`, `quote_templates`, `quote_approval_tokens`, `quote_approval_evidence_keys`, `quote_save_idempotency`, `discount_approval_requests`, `seller_discount_limits`, `seller_carts`/`seller_cart_items`, `follow_up_reminders`.
- **Pedido Sicoob**: `sicoob_orders` (order_number, cooperative_id, pa_id, created_by, status, valores separados de mercadoria/personalização/markup/desconto/frete, `pricing_formula_version`, `source_quote_id` + `source_quote_snapshot`, `requires_artwork`, endereço, rastreio, aprovador — `src/types/sicoob/orders.ts:52-80`), `sicoob_order_items`, `sicoob_order_item_logs`, `sicoob_order_history`, `sicoob_order_artwork_versions`, `sicoob_order_payments`, `sicoob_order_invoices`, `sicoob_order_shipments`, `sicoob_delivery_destinations`/`_allocations`/`_receipt_events`, `sicoob_approval_requests`/`_policies`/`_delegations`/`_deliveries`, `order_consolidations` (singular, **vendedor_id** "que recebe o pedido consolidado", status `draft/pending_seller/in_production/sent` — `supabase/migrations/20260503000002_sicoob_consolidation_logic.sql`), `order_consolidation_orders`, `sicoob_reorder_requests`, `sicoob_kit_quote_requests`.
- **Pedido "legado"** (herdado do Promo Gifts): `orders`, `order_items`, `order_logistics`, `order_logistics_tracking`, `order_payments`, `order_invoices`, `order_pilot_approvals` (aprovação de piloto/mockup), `order_audit_events`, `order_comments` — 0 linhas.
- **Estrutura Sicoob**: `sicoob_centrais` (7 linhas), `cooperativas`, `singulares`, `pontos_atendimento`/`postos_atendimento`, `cooperativas_parceiras`, `pa_singularidades`, `cost_centers`, `pa_budgets` (6), `pa_budget_entries`, `pa_budget_allocations`, `cooperativa_budgets`, `pa_category_thresholds`, `sicoob_invitations`.
- **Usuários**: `profiles` (14), `user_roles` (15 — fonte de verdade do papel), `organizations`, `organization_members`.
- **Bitrix (a remover)**: `bitrix_clients`, `bitrix_deals`, `bitrix_sync_logs` — 0 linhas.

---

## 4. Ciclo de vida / estados

### 4.1 Orçamento (`quotes.status`)
Valores: `draft`, `pending`, `pending_approval` (desconto acima da alçada), `pending_singular_approval`, `approved_singular`, `rejected_singular`, `sent`, `viewed`, `approved`, `rejected`, `revision`, `expired`, `converted` (`src/hooks/quotes/quoteTypes.ts:73`; `src/types/quote.ts:4`).

| Transição | Gatilho | Quem |
|---|---|---|
| `draft` → `sent` | Botão "Enviar ao cliente" (grava status, depois e-mail `quote_sent` com `/proposta/:token`) | Vendedor Promo |
| `sent` → `viewed` → `approved`/`rejected` | Cliente abre o link e assina | Contato do cliente (cooperativa) |
| `approved`/`approved_singular` → `converted` | Botão "Converter em pedido" (`convert_quote_to_sicoob_order`) | Vendedor dono do orçamento, ou supervisor/admin/dev |
| → `expired` | Validade vencida (gravada em 00:00 UTC — link para de aceitar às 21h do dia; `AUDITORIA_10_10…:307`) | Automático |

### 4.2 Pedido Sicoob (`sicoob_orders.status`) — máquina igual no TS e no SQL
`src/types/sicoob/orders.ts:3-43` (e trigger `validate_order_status_transition`):

| De | Para | Gatilho / RPC | Quem |
|---|---|---|---|
| `draft` | `pending`, `cancelled` | criação/edição de itens (só em `draft`) | criador |
| `pending` | `waiting_approval`, `cancelled` | `request_sicoob_order_approval` | Gerente PA / comprador |
| `waiting_approval` | `confirmed`, `rejected`, `escalated_to_board`, `cancelled` | `approve_sicoob_order` / `reject_sicoob_order` (verba do PA + alçada + delegação) | Gestor Singular / Gestor de Compras (aprovador conforme alçada) |
| `escalated_to_board` | `confirmed`, `rejected`, `cancelled` | idem | "Alçada superior (Diretoria)" |
| `confirmed` | `in_production`, `logistic`, `cancelled` | `transition_sicoob_order_status`; ou `dispatch_sicoob_order_consolidation` (lote → `logistic`) | Operação (supervisor/vendedor Promo) — **NÃO VERIFICADO quem opera na prática** |
| `logistic` ("Logística (legado)") | `completed`, `cancelled` | idem | idem |
| `in_production` → `in_separation` → `in_transit` → `delivered` → `completed` | `transition_sicoob_order_status` (não pode ser usada para estados de aprovação — `20260912120000_sicoob_approval_policy_guards.sql`) | Operação Promo |
| `rejected` | `draft`, `pending` | reabrir | criador |

Colunas do kanban `/sicoob/pedidos/kanban`: os mesmos status (rótulos de `ORDER_STATUS_CONFIG`). Cada mudança gera linha em `sicoob_order_history` e `order_audit_events` e e-mail `sicoob_order_status_change` (`src/services/OrderService.ts:420-428`).

### 4.3 Subentidades
- Arte: `pending` → `approved` / `rejected` / `revision` (feedback ≥ 10 caracteres).
- Parcela: `pending` → `paid` / `overdue` (cron horário) / `cancelled` / `refunded` (com motivo e autor).
- Envio: `pending` → `in_transit` → `delivered` (+ foto de comprovante).
- Consolidação: `draft` → `pending_seller` → (`dispatch`) → pedidos em `logistic`; status `in_production`/`sent` previstos na tabela.

---

## 5. Perfis e permissões

Hierarquia oficial: **`dev > gestor_compras > comprador_singular > gerente_pa > comprador_pac > agente`**; `vendedor` e `supervisor` por contexto; `admin`/`manager` são aliases legados de `supervisor` (`src/lib/roles.ts:1-36`; `docs/agentes/regras-dominio.md:8-15`).

| Papel | Rótulo na tela | Lado | O que faz |
|---|---|---|---|
| `agente` | Agente | Sicoob | Usuário básico do PA (navega, monta pedido) — escopo exato **NÃO VERIFICADO** |
| `comprador_pac` | Comprador PAC | Sicoob | "Responsável por compras e orçamentos do PA" |
| `gerente_pa` | Gerente PA | Sicoob | Pedidos do próprio PA; verba do PA |
| `comprador_singular` | **Gestor Singular** (rótulo engana) | Sicoob | Pedidos de todos os PAs da Singular; aprova; consolida; financeiro |
| `gestor_compras` | Gestor de Compras | Sicoob | Aprovação de alçada e visão gerencial ("usuário Central" no seed) |
| `vendedor` | Vendedor | **Promo** | Monta orçamento, envia ao cliente, converte em pedido; recebe a consolidação |
| `supervisor` | Supervisor | **Promo** | "Gestão comercial Promo Brindes, acesso a todas as cooperativas"; aprova descontos; opera pedidos |
| `dev` | Desenvolvedor | Promo/TI | Acesso técnico total |

- **Não existe papel de nível Central** — "a Central é apenas organização" (`SICOOB_TESTING.md:30`).
- Escopo do vendedor é **gate de CI**: toda consulta a `quotes`, `orders`, `discount_approval_requests` precisa filtrar por `seller_id` (`scripts/check-seller-scope.mjs`, `docs/agentes/regras-dominio.md:25-32`).
- Financeiro/NF/envio do pedido: dev, supervisor, admin, manager, ou gestor_compras/comprador_singular do mesmo escopo, ou o criador (`sicoob_actor_can_manage_fulfillment` / `_finance` em `supabase/migrations/20260912180000_sicoob_finance_artwork.sql` e `20260927193000_sicoob_cross_cooperative_rls.sql`).
- RLS: 243–244 tabelas, 0 sem RLS (`PENDENCIAS.md`, rechecagem 01/12).

---

## 6. Integrações

### Entradas
| O quê | De onde | Meio | Status | Evidência |
|---|---|---|---|---|
| Produtos, variações, estoque, técnicas de personalização, preço, validade do preço | **Promo Gifts** (`doufsxqlfjyuvxuezpln`) | edge `external-db-bridge` (somente leitura, cache 10 min) + cron keepalive a cada 4 min | **[REAL]** | `docs/agentes/servicos.md:83`; `docs/agentes/regras-dominio.md:34-43`; `inventario/estado/banco.json` (job `external-db-bridge-keepalive`) |
| Empresas e contatos do cliente (para o orçamento) | **SINGU** (`pgxfvjmuubtbowutlide`) | edge `crm-db-bridge` | **[REAL]** (leitura); a ponte aceita insert/update — uso de escrita **NÃO VERIFICADO** | `crm-db-bridge/index.ts:267-270,468`; `src/components/quotes/CompanyContactSelector.tsx:10` |
| Dados de CNPJ | CNPJa | edge `cnpj-lookup` | **[REAL]** | `docs/agentes/servicos.md:86` |
| Aprovação assinada do orçamento | Cliente (navegador) | edge `quote-approval` | **[REAL]** | §3.4 |
| Webhooks externos genéricos | qualquer emissor cadastrado | `webhook-inbound` + `inbound_webhook_endpoints` | **[PARCIAL]** — infraestrutura sem emissor conhecido | `webhook-inbound/index.ts:1-3` |
| Webhook do ERP de produtos | — | `product-webhook` | inerte (410) | manifest |

### Saídas
| O quê | Para onde | Meio | Status | Evidência |
|---|---|---|---|---|
| Proposta (link), aprovação/recusa, criação e mudança de status do pedido | Cliente e usuários (e-mail) | `send-transactional-email` → **Resend** | **[REAL]** no código; produção depende do segredo `RESEND_API_KEY` (**NÃO VERIFICADO**) | `send-transactional-email/resolve.ts:49-50,194-219`; `docs/agentes/servicos.md:84` |
| Avisos de aprovação (fila/outbox) | Aprovadores | e-mail (Resend) ou Slack; workers por cron a cada minuto | **[REAL]** (42.985 despachos do worker registrados) | `sicoob-approval-notifications/index.ts:19`; `_shared/approval-delivery.ts:59-62`; `banco.json` |
| Notificação WhatsApp | usuário | canal `whatsapp` na fila de notificações | **[PARCIAL]** — o canal existe na preferência; o envio real (Zapp/Evolution) **não foi encontrado** | `dispatch-notification-queue/notification-channels.ts:6,26` |
| Orçamento para o CRM | **Bitrix24** via n8n (`N8N_QUOTE_WEBHOOK_URL`) | `sync-quote-bitrix` | **DESLIGADO em 28/11/2026** (botão trocado por "Enviar ao cliente") | `src/pages/quote-view/QuoteBitrixSync.ts:1-46`; `AUDITORIA_10_10_2026-11-28.md:621-659` |
| Orçamento para CRM externo/SalesPro | Supabase CRM + n8n/SalesPro | `quote-sync` | **DESATIVADA** (410) | `quote-sync/index.ts:12-16` |
| Empresas/deals | Bitrix24 | `bitrix-sync` | **sem chamador** (código morto aguardando remoção) | `AUDITORIA_10_10_2026-11-28.md:628` |
| Eventos de negócio | qualquer destino cadastrado | `webhook-dispatcher` (HMAC, retentativa) | **[PARCIAL]** — infraestrutura; nenhum destino de outro sistema Promo encontrado | `webhook-dispatcher/index.ts:1-5` |
| Pedido para **Champions / Supply / Design / Finance / Fast / Estoki / Logística** | — | — | **NÃO EXISTE** (nem planejado no plano de 100 etapas) | busca sem resultado; `~/projetos/_docs/Brindes_Sicoob_V2/Plano_de_Implementacao/2026-09-11/etapas.csv` |

### Externas
| Serviço | Uso | Status |
|---|---|---|
| Lovable AI Gateway (Gemini/GPT) | 17 funções de IA (mockup, busca semântica/visual, recomendações, Flow, BI, kits) | **[REAL]** (`docs/agentes/servicos.md:78`) |
| ElevenLabs | voz | **[REAL]** |
| Resend | e-mail | **[REAL]** no código |
| CNPJa | CNPJ | **[REAL]** |
| VirusTotal + scanner Sicoob | antivírus de upload | **[REAL]**/**[PARCIAL]** (scanner Sicoob depende de terceiro — `PENDENCIAS.md` 02/12: "8 dependem de terceiros (antivírus…)") |
| Dropbox | navegar arquivos | **[REAL]** |
| Cloudflare (DNS/WAF, Stream), Sentry | infraestrutura | Sentry "desligado no build" (`AUDITORIA_10_10…:58`) |
| Bitrix24, n8n/SalesPro | CRM antigo | **em desligamento** |
| Bling, Sefaz/NF-e, bancos/boleto/PIX, XBZ/Stricker/SPOT/Asia/Só Marcas, Rodonaves/Loggi/Lalamove/Melhor Envio, Evolution/Zapp | — | **não há integração** (busca sem resultado) |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

Fluxo **como o código foi construído** (sem operação real ainda):

1. **Seleção no PA** — Gerente de PA / Comprador PAC navega no catálogo (produtos do Promo Gifts), favorita, compara, usa simulador/kit. *Gatilho de entrada:* usuário Sicoob convidado (`/gestor/convites` → `/convite/:token`).
2. **Orçamento** — o **vendedor Promo** da carteira Sicoob monta o orçamento (`/orcamentos/novo`, empresa/contato vindos do SINGU), com preço atestado no catálogo; envia ao cliente (e-mail com `/proposta/:token`).
3. **Aceite do cliente** — o responsável da cooperativa aprova e **assina eletronicamente** o orçamento no link.
4. **Pedido** — vendedor (ou supervisor) converte o orçamento aprovado em **pedido Sicoob** (`pending`), amarrado a PA e cooperativa.
5. **Aprovação interna Sicoob** — pedido vai a `waiting_approval`; Gestor Singular / Gestor de Compras aprova conforme **verba mensal do PA** e **alçada** (com delegação; acima da alçada → diretoria). Avisos por e-mail/Slack.
6. **Consolidação** — o Gestor Singular agrupa pedidos de vários PAs em um lote (`/gestor/agregados`), distribui destinos de entrega por PA e **despacha ao vendedor** (lote `pending_seller` → pedidos `logistic`).
7. **Execução (dentro do portal)** — arte do pedido (versões e aprovação pelo aprovador Sicoob), status `in_production → in_separation → in_transit → delivered → completed`, parcelas e pagamentos registrados à mão, NF anexada (PDF/XML), envio com transportadora e rastreio digitados, foto de comprovante, recebimento por PA.
8. **Pós-venda** — recompra (`sicoob-reorder`) gera novo orçamento a partir de pedido antigo; relatórios e KPIs Sicoob.

**Onde ele encaixa no fluxo oficial da empresa** (Champions centro): o portal cobre **captação do pedido do cliente Sicoob** (equivalente ao orçamento → aprovação → pedido formalizado). A partir do passo 6 ("despacha ao vendedor"), no fluxo oficial o pedido deveria entrar no **Promo Champions** (pedido), passar por **Financeiro** (análise de crédito, boleto/NF no Promo Finance), **Compras + Design** (OS), Logística/Estoque/Gravação (Fast) e Expedição. **Nada disso está ligado**: o portal duplica localmente arte, pagamento, NF e envio, como registro manual, sem passar por esses sistemas. *Gatilho de saída real hoje:* nenhum — o vendedor teria de redigitar o pedido no Champions/Gifts.

---

## 8. Planejado e não feito / lacunas / conflitos

1. **Sem ponte com o Promo Champions (dono do pedido)** — nem no código nem no plano de 100 etapas. Decisão aberta na auditoria de 28/11: "O orçamento enviado vai para outro CRM (via n8n) ou para nenhum? Recomendação: nenhum por enquanto" (`docs/audits/AUDITORIA_10_10_2026-11-28.md:649-650`). **Conflito de responsabilidade** com Champions (pedido/etapas), Promo Finance (pagamentos, NF, cobrança), Promo Design (arte/aprovação), Logística/transportadoras (envio, rastreio).
2. **Duas máquinas de pedido** no mesmo app: `orders` (legado do Promo Gifts, `/pedidos`) e `sicoob_orders` (`/sicoob/pedidos`); a primeira está vazia mas ativa nas rotas.
3. **Orçamento usa o mesmo motor do Promo Gifts** (cópia): conflito com o papel do Gifts de "gerar o orçamento". Não há sincronia entre os dois — orçamento Sicoob não aparece no Gifts nem no Champions.
4. **Regras de negócio com defeito conhecido** (auditoria 28/11): alçada de desconto desligada para todos; desconto em R$ fura a alçada; **PDF mostra total diferente do gravado** (ignora markup); fuso UTC na verba e na validade; SLA 48 h corridas sem feriados (`AUDITORIA_10_10_2026-11-28.md:301-321`).
5. **Desligamento do Bitrix incompleto**: passos 2–11 do plano (desativar n8n, apagar edges `bitrix-sync`, `sync-quote-bitrix`, `quote-sync`, remover tabelas/colunas `bitrix_*`, revogar segredos) dependem do dono (`AUDITORIA_10_10_2026-11-28.md:636-648`). `sync-quote-bitrix` ainda tem mapa fixo e-mail → ID de vendedor no Bitrix (`sync-quote-bitrix/index.ts:10-19`).
6. **Plano de 100 etapas × 10 subetapas** (11/09/2026): "As 1.000 subetapas de implementação permanecem pendentes"; prevê piloto com compras reais e expansão para segunda cooperativa (E091, E096) (`~/projetos/_docs/Brindes_Sicoob_V2/Plano_de_Implementacao/2026-09-11/README.md`).
7. **Sem homologação Supabase**, E2E autenticado não roda, 64 edges publicadas fora da allowlist de deploy (medido 02/12), Sentry desligado (`PENDENCIAS.md` rechecagens 01–02/12; `AUDITORIA_10_10…:39-44`).
8. Canal **WhatsApp** existe na preferência de notificação, sem envio real encontrado (seria papel do Zapp Web V2).
9. Referências de mercado guardadas para o desenho (benchmark): Br Supply / Supply Manager, Shopcoopera, Oceano B2B, portal de compras SAPORE, Manual do Fornecedor Sicoob Centro (regras de cotação e preferência a cooperados) — `\\192.168.1.200\Gestão\40 - SISTEMAS\Brindes Sicoob\01 - Ideias e Requisitos\Portal Sicoob\` (planilha `Portal de Compras - Sicoob.xlsx`, pasta `Br Supply`). **[PLANEJADO]** como inspiração; nenhuma integração com esses portais.
10. Pasta `manual/` de regras do dono está vazia (`AUDITORIA_10_10…:310`).

---

## 9. Equivalente no Bitrix24

- Hoje: o único elo era o botão "Sincronizar" → `sync-quote-bitrix` → n8n → **negócio (deal) no Bitrix24** com produtos do orçamento e vendedor mapeado por e-mail; exigia `bitrix_company_id` da empresa no CRM (`AUDITORIA_10_10_2026-11-28.md:623`; `sync-quote-bitrix/index.ts:10-19,245-452`). `bitrix-sync` lia empresas/deals. Ou seja, o portal substitui o **funil de Negócios (deals) do Bitrix para a carteira Sicoob** na fase de orçamento/pedido. Funil/SPA específico — **NÃO VERIFICADO** (o código não cita `CATEGORY_ID` nem SPA).

---

## 10. Fontes consultadas

- Repo: `~/projetos/Brindes_Sicoob_V2/AGENTS.md`, `README.md`, `PENDENCIAS.md`, `SICOOB_TESTING.md`, `docs/agentes/{regras-dominio,servicos}.md`, `docs/ROUTES.md`, `docs/EDGE_FUNCTIONS.md`, `docs/MODULES.md`, `docs/INVENTARIO_FUNCIONALIDADES_v2.md`, `docs/SCOPE_ALIGNMENT.md`, `docs/order-workflow.md`, `docs/audits/AUDITORIA_10_10_2026-11-28.md`, `inventario/estado/{rotas,banco}.json`, `src/App.tsx`, `src/routes/config/*.ts`, `src/lib/roles.ts`, `src/types/sicoob/orders.ts`, `src/types/quote.ts`, `src/hooks/quotes/{quoteTypes,useQuotes}.ts`, `src/services/OrderService.ts`, `src/pages/quote-view/QuoteBitrixSync.ts`, `supabase/functions/{quote-sync,sync-quote-bitrix,bitrix-sync,quote-approval,crm-db-bridge,webhook-dispatcher,webhook-inbound,send-transactional-email,sicoob-approval-notifications,dispatch-notification-queue}/`, `supabase/functions/_shared/edge-authz-manifest.ts`, migrations `20260922224500_convert_quote_to_sicoob_order.sql`, `20260912120000_sicoob_approval_policy_guards.sql`, `20260912180000_sicoob_finance_artwork.sql`, `20260912090000_sicoob_fulfillment.sql`, `20260927213000_sicoob_consolidation_concurrency.sql`, `20260927193000_sicoob_cross_cooperative_rls.sql`, `20260503000002_sicoob_consolidation_logic.sql`.
- Docs extras: `~/projetos/_docs/Brindes_Sicoob_V2/MAPA-INTEGRACAO.md`, `Plano_de_Implementacao/2026-09-11/{README.md,etapas.csv}`, `Docs/Manual-do-Fornecedor-SICOOB-Centro-1.pdf`.
- Acervo: `~/Acervo-IA/sistemas/brindes-sicoob/LEIAME.md`; `~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-26_sicoob-premium_2834102b.md` (linhas 12, 31, 185); busca `buscar "pedido" --tema brindes-sicoob`.
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Brindes Sicoob\` (`LEIA-ME.txt`, `01 - Ideias e Requisitos\Portal Sicoob\Portal de Compras - Sicoob.xlsx`, `Opcoes_Brindes_Campanha_SICOOB_Dia_da_Secretaria.pdf`, listagem de `Br Supply\` e `90 - Código - Versões Antigas\`). `04 - Dados` e `_Credenciais` não abertos.
- Cruzamento de IDs: `~/projetos/Promo_Gifts_V4/AGENTS.md`, `~/projetos/Singu_V2/AGENTS.md`.
