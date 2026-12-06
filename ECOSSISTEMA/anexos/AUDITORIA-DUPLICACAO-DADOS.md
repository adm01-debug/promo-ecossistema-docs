# Auditoria de duplicação de dados — esquema de banco de 25 sistemas (06/12/2026)

Base: decisão do dono de 06/12/2026 — **cada dado tem UM banco dono**:

| Dado-mestre | Dono | Quem só lê |
|---|---|---|
| Produtos, técnicas de gravação, áreas, preços de gravação | **Promo_Gifts_V4** | todos |
| Colaboradores da Promo, cargos, departamentos | **Departamento_Pessoal_V3** | Visão, Sentinela, Task Gifts (e todos) |
| Clientes, Fornecedores, Transportadoras (empresas e contatos, telefone/WhatsApp/e-mail) | **Singu_V2** | Promo Lux cadastra no Singu; Zapp e Hello leem telefones |
| Agentes de IA (prompts, treino, configuração) | **Fator_X_V2** | todos |
| Comunicação interna (humana ou automática) | **Zapp_Web_V2** | Fuxico lê o Gmail e entrega informação |
| Pedido (orçamento aprovado → pedido → status) | **Promo_Champions_V2.1** | todos |
| Sites de cliente | Promo_Brindes_V1, Brindes_Sicoob_V2, Promo_Brindes_Premium_V1 | — |

## 0. Método, legenda e limites

- **Somente leitura do código** (nenhum banco consultado). Fonte da lista de tabelas: `src/integrations/supabase/types.ts`
  (estado tipado do banco) de cada repo; local de criação: primeiro `CREATE TABLE` em `supabase/migrations/*.sql`.
  "Quem escreve": busca de `.from('<tabela>')` seguida de `insert/upsert/update/delete` em `src/`, `supabase/functions/`, `api/`.
- Scripts de apoio (reexecutáveis): `~/projetos/_tmp/claude/manual/ps/dup/` (`parse_types.py`, `classify.py`,
  `writers.py`, `cols.py`, `ids.py`, `trans.py`); saídas `types.json`, `classified.json`, `d_<Repo>.txt`, `ids.txt`.
- Abreviações de evidência, sempre dentro do repo da linha: **T:n** = `src/integrations/supabase/types.ts:n`;
  **M:arq:n** = `supabase/migrations/arq:n`; **F:caminho:n** = `supabase/functions/caminho:n`.
- Último commit da `main` lido: Gifts `801aba11a`, Champions `358f1da28b`, Zapp `5c98993e0bd`, Singu `62a2708b0`,
  Fator X `6ef380415`, Finance `1a48b2d38`, Supply `da92d3c8`, Estoki `9eb729a0`, Fast `36cbbec30`, Loggi `371dc216`,
  Lalamove `7cd7cf10`, Design `1246848a`, Lux `8713c4d9a`, Sales Machine `a46c962`, Multiplixe `6787e88`, Visão `dbef130ff`,
  Task Gifts `68b90332`, DP `debdb838d1`, People Hub `d9886ff` (08/11, parado), Sentinela `b1e900ce4`, Hello `d7106bf9`,
  Fuxico `d58d4d7b`, Sicoob `52cb668d7`, Promo Brindes `4aebd427`, Premium `330c7aa` (todos 2026-11/12).
- Volume auditado: 4.501 tabelas tipadas em 23 repos (Gifts 404, Champions 416, Singu 406, DP 378, Finance 273, Fator X 267,
  Sicoob 245, Task 234, Zapp 217, Sentinela 192, Visão 173, Hello 168, Supply 145, Fuxico 139, Fast 131, Loggi 126,
  People Hub 121, Lux 117, Estoki 95, Lalamove 83, Multiplixe 75, Design 45, Sales Machine 36) + esquemas SQL dos 2 sites.
- **Limites (NÃO VERIFICADO)**: (a) se cada tabela tem dados em produção — só o código foi lido; (b) `types.ts` pode estar
  defasado das migrations (tabelas tipadas sem `CREATE TABLE` no repo aparecem como "mig: —"); (c) contagem de edge
  functions que chamam IA exclui `_shared/` (é mínimo); (d) qual banco está atrás de segredos genéricos
  (`EXTERNAL_SUPABASE_URL`, `EXTERNAL_PROMOBRIND_URL`) quando o repo não documenta.

Legenda da matriz:
**D** = dono · **L** = lê do dono sem copiar (ponte/view) · **E** = espelho com chave do dono ·
**E~** = espelho parcial (chave opcional, SKU/texto ou só parte das telas) · **P** = cadastro paralelo DUPLICADO (digitado/gravado no próprio sistema, sem chave do dono) ·
**P-morto** = tabela paralela sem tela/escrita no código · **—** = não usa.

---

## 1. Matriz Dado-mestre × Sistema

| Sistema | Produtos / gravação | Colaboradores / cargos / dept. | Clientes (empresa + contato) | Fornecedores | Transportadoras | Agentes de IA | Comunicação interna / WhatsApp |
|---|---|---|---|---|---|---|---|
| **Promo_Gifts_V4** | **D** `products` T:32230; `product_variants` T:31030; `tecnicas_gravacao` T:42508; `personalization_techniques` M:20250103080000_complete_schema.sql:635; `tabela_preco_gravacao_oficial` T:42189 | **P** `profiles` (department, role, bitrix_id) T:34744 | **E~** lê Singu por `crm-db-bridge` (F:crm-db-bridge/query-policy.ts:1-11); `quotes.client_id` só se escolhido do CRM, senão digitado (src/components/quotes/ClientPicker.tsx:45-74); **P-morto** `enriched_contacts` T:6994 | **P** `suppliers` (42 col., cnpj, credenciais de API) T:41923, `supplier_branches` T:39383 | — | **P** 16 edges com IA própria; `ai_providers` T:1202, `ai_models` T:1136, `mockup_prompt_configs` T:14409 | in-app `notifications` T:15046 (sem WhatsApp) |
| **Promo_Champions_V2.1** | **P** `products` T:13547 (cadastro em src/hooks/useProducts.ts:98); `order_items` só `product_name` T:11832 | **P** `salespeople` T:17103 (src/components/vendedores/SalespersonForm.tsx:109); de-para `external_seller_map` T:8752 | **P** `clients` (cnpj opcional, único por e-mail) T:4343, M:20261001190000_dedupe_unique_constraints.sql:81; `accounts` T:349; `account_contacts` T:197 | **P** `suppliers` T:19474 (src/hooks/suppliers/useSupplierMutations.ts:22) | — | **P** 30 edges com IA; `ai_agent_runs` T:1057 | **P** WhatsApp direto: F:send-multichannel-message/index.ts:128 (Cloud API) e :151 (Evolution); `whatsapp_conversations` T:21751; `outbound_messages` T:12042 |
| **Zapp_Web_V2** | **P** `products` T:7096 (src/hooks/system/useSupabaseMutation.ts:32) + **L** F:promogifts-catalog/index.ts:438,514 | **P** `profiles` (department, job_title) T:7176; `departments` T:4304 | **P** `contacts` T:2494 (criado pelo webhook, M:20261014160000_ingest_inbound_message_reabre_conversa.sql) + **E** `crm_contact_links` T:3763 → Singu; **E** `multiplix_audience_members.singu_company_id/singu_contact_id` T:5999 | — | — | **P** `ai_providers.system_prompt` T:581; `knowledge_base_articles` T:5257; `copilot_*` | **D** `messages` T:5699; `team_conversations` T:10842; `team_messages` T:11063 |
| **Singu_V2** | **E~** `products` espelho do Gifts por SKU (F:sync-product-catalog/index.ts:1-5,190) | **P** `profiles` (job_title, bitrix_user_id) T:34552; `users` (cargo, departamento, is_vendedor) T:46468; `sales_team_members` T:38706 | **D** `companies` T:7339 (cnpj, is_customer/is_supplier/is_carrier); `contacts` T:15358 (phone, whatsapp, email, cargo); `company_phones` T:9102; `contact_phones` T:13948. Internos duplicados: `clients` T:6542 (P-morto), `customers` T:21008 | **D** `companies.is_supplier` (src/components/companies/CompaniesStatsBar.tsx:29) + `suppliers` T:43759 (sem tela) | **D** `companies.is_carrier` (CompaniesStatsBar.tsx:28) + `carriers` T:5532 (sem tela) | **P** 35 edges com IA; `ai_chat_threads` T:977; `knowledge_base_articles` T:29070 | **P** Evolution próprio: F:evolution-api/index.ts:73; F:evolution-webhook/messages.ts:102; F:smart-notify/index.ts:136; `whatsapp_instances` T:47431; `whatsapp_messages` T:47536; `sms_campaigns` T:40809 |
| **Fator_X_V2** | — (DataHub escreve no Gifts, ver Agentes) | `user_roles` T:14429 | **P** `crm_companies` T:5337, `crm_contacts` T:5404 (src/services/crmService.ts:392,408); **escreve direto no Singu/Gifts** via DataHub (F:datahub-query/index.ts:58,704,781,844,877,1230-1231) | `vendors` T:14666 (P-morto; domínio NÃO VERIFICADO) | — | **D** `agents` T:1331; `agent_configs` (system_prompt) T:124; `agent_versions` T:1155; `prompt_versions` T:10923; `knowledge_bases` T:8724 | **P** F:whatsapp-outbound/index.ts:192 (Cloud API) e :250 (Evolution); `openclaw_whatsapp_messages` T:10110 |
| **Promo_Finance_V2** | fiscal por produto `produto_cclasstrib_padrao` T:12610 (origem do produto_id NÃO VERIFICADO) | **P** `vendedores` T:17284 (src/hooks/useVendedores.ts:42); `profiles` T:12640 | **P** `clientes` (cpf_cnpj, limite_credito, bitrix_company_id) T:4130 (src/components/clientes/ClienteForm.tsx:144); `asaas_customers` T:2000 | **P** `fornecedores` T:7879 (src/components/fornecedores/FornecedorForm.tsx:149) | — | **P** 21 edges com IA | cobrança por WhatsApp `historico_cobranca_whatsapp` T:8875, `whatsapp_conversas` T:17756; canal de envio NÃO VERIFICADO |
| **Promo_Supply_V2** | **P** `produtos` T:4624 (sem escrita no código) + **E** `solicitacoes.pim_product_id/pim_variant_id` T:5782 | **P** `profiles` (department) T:4745 | — | **P** `fornecedores` (cnpj, saldo_comprometido) T:3116 (src/hooks/useFornecedores.ts:183) | **P-texto** `pedidos.transportadora` T:4326 | — | in-app `notifications` T:3858 |
| **Estoki_V2** | **E~** `produtos` espelho do Gifts por SKU (F:produtos-sync/index.ts:303; M:20261126130000_CAT_produtos-sync.sql:1-12) mas também editável localmente (src/services/productService.ts:77); **P** `products` T:3411 (TOTVS/ML) | **P** `profiles` (departamento) T:3652 | **P** `clientes` T:758 (src/pages/customers/CustomersPage.tsx:96) | **P** `suppliers` T:4929; `produtos.fornecedor_principal` texto | **P-texto** `shipments.carrier` T:4714 | **P** 8 edges com IA | in-app `notificacoes` T:2793 |
| **Fast_Gravacoes_V2** | **P** `techniques` T:5150 (src/components/settings/TechniqueManagement.tsx:51); `jobs.product` texto T:1569 | **P** `profiles` T:3534 (operador) | **P-texto** `jobs.client` T:1569 | — | **P** `shipping_providers` T:4329 | **P** 2 edges | `chat_messages` T:560 (IA); `tpm_notification_*` |
| **Loggi_Flow_V2** | — | **P** `profiles` (cargo) T:3216 | **P** `clientes` (cnpj) T:1218 (src/pages/Clientes.tsx:220; F:bitrix24-integration/index.ts:603) | **P** `fornecedores` T:2112 (src/pages/Fornecedores.tsx:211) | **P** `transportadoras` (cnpj, credenciais API) T:4987 (src/pages/Transportadoras.tsx:254) | **P** 3 edges | **P** Evolution direto F:evolution-whatsapp/index.ts:70; F:whatsapp-notification/index.ts:74 |
| **Lalamove_V2** | — | `user_roles` T:4038; `lalamove_orders.department` texto | **P** `contacts` (agenda de endereços) T:822; `lalamove_orders.customer_name/phone` | — | (motoristas `drivers` T:1310 = do app Lalamove, não é transportadora-cadastro) | 1 edge | **via Zapp** F:_shared/channels/zapp.ts, com fallback Evolution direto F:send-notification/index.ts:1268 |
| **Promo_Design_V2** | **P** `catalog_products` T:1073 (src/features/catalog/hooks/use-catalog.ts:139) + **L** src/lib/external-supabase.ts (Gifts); técnica = texto em `service_orders.technique`; de-para `integration_technique_map` (Design↔Fast, sem Gifts) T:1552 | — | **P** `clients` (document) T:1256 (src/features/clients/hooks/use-clients.ts:54); `client_contacts` T:1133 | — | — | 0 edges (IA de imagem por prompt em `magic_up_*`) | in-app `notifications` T:1815 |
| **Promo_Lux_V2** | — | `profiles` T:4216 | **P** `companies` (cnpj, place_id) T:1388 (src/components/lux/ScrapeResultsView.tsx:178); `stakeholders` T:5270; `lusha_contacts` (bitrix_contact_id) T:3066 — **não envia ao Singu** | — | — | **P** 6 edges | e-mail frio `email_accounts` T:2315, `campaign_messages` T:718 (externo) |
| **Sales_Machine_V1** | — | `user_roles` T:1719 | **E** `entity_map` (singu_id, lux_id, fuxico_id, fatorx_thread_id) T:972; **P** `lead_form_submissions` T:1277 | — | — | **E** `campaigns_orchestration.fatorx_agent_id` (único consumidor do Fator X) | canais externos (`channel_quotas` T:585) |
| **Multiplixe_V2** | — | **P** `profiles` (department) T:1336; `department_challenges` T:399 | — | — | — | 2 edges | in-app `notifications` T:996 |
| **Visao_V2** | — | **P** `profiles` (só nome) T:6472 — **não lê o DP** | — | — | — | 0 | **P** WhatsApp direto F:send-alert-notification/index.ts:228; `collab_notifications` T:2599 |
| **Task_Gifts_V2** | — | **P** `profiles` (cpf, hire_date, contract_type) T:7749; `departments` T:3605 (src/services/departmentsService.ts:48); `positions` T:7403 (src/services/positionsService.ts:140) — **não lê o DP** | — | — | — | **P** 6 edges | in-app `notifications` T:6598 |
| **Departamento_Pessoal_V3** | — | **D** `colaboradores` (cpf, cargo_id, departamento, bitrix_id) T:3840, M:002_colaboradores.sql:3; `departamentos` T:6355; `cargos` T:2895 — alimentados pelo Bitrix (F:sincronizar-bitrix/index.ts:139,166,217) | — | — | — | **P** 3 edges | **P** `comunicados` T:4533 (src/services/comunicacaoService.ts:19); WhatsApp direto F:_shared/outboundDelivery.ts:143; `whatsapp_config` T:21905 |
| **People_Hub_V2** | — | **P** RH completo: `profiles` (department, job_title, manager_id) T:4445; `departments` T:1066; `job_titles` T:2796; `employee_*` (11 tabelas) | — | — | — | 2 edges | in-app `notifications` T:3692 |
| **Sentinela_V2** | — | **P** `employees` (department, position) T:2472 (src/services/employeeService.ts:35); `departments` T:1707 — **não lê o DP** | — | — | — | 1 edge | **P** WhatsApp direto F:send-whatsapp/index.ts:36; `whatsapp_templates` T:8448 |
| **Hello_V3** | — | **P** `agents` (department) T:566; `bitrix_departments` T:804; `user_profiles` T:7073 | **P** `contacts` (external_id = ID do Bitrix, src/components/contacts/useBitrixSync.ts:37-43) T:2787; `accounts` T:113 — **não lê o Singu** | — | — | **P** 22 edges | **P** omnicanal próprio `conversations` T:2911, `email_tickets` T:3686 |
| **Fuxico_V2** | — | `user_roles` T:5020 | **P** `contact_scores` (e-mail) T:968 | — | — | 2 edges | e-mail (papel dele); `whatsapp_configs` T:5720 (uso NÃO VERIFICADO) |
| **Brindes_Sicoob_V2** | **L** catálogo do Gifts só leitura (AGENTS.md:110); sobras do fork: `product_groups` T:7319, `product_components` T:7116 | `profiles` = usuários da cooperativa (cliente), não colaborador | **P** `cooperativas` (cnpj, codigo) T:2601 (src/pages/admin/AdminSingularesPage.tsx:61); `bitrix_clients` T:1657; `quotes.client_*` snapshot + `singular_id` T:8404 | — | **P-texto** `sicoob_order_shipments.carrier_name` T:10480 | **P** 17 edges | in-app `notifications` T:5089 |
| **Promo_Brindes_V1** | **L** views `v_site_products_public` do Gifts (AGENTS.md:65); `quote_items.source_product_id` (site-supabase/supabase/migrations/20260908230000_create_site_lead_storage.sql:32-36) | — | **P-lead** `site_private.quote_requests` (:11), `contact_requests` (:51), `customer_profiles` (20260909180000_create_customer_quote_portal.sql:15) | — | — | — | WhatsApp Cloud API direto ao cliente api/_lib/notificationProviders.ts:158 |
| **Promo_Brindes_Premium_V1** | **E** `premium_catalog_items` replicado do Gifts (scripts/sync-site-catalog.mjs:130; M:20261126140000_premium_catalog_sync_state.sql:1-5) | — | **P-lead** `premium_briefings` M:20260922110900_create_premium_site_core.sql:30 | — | — | — | — |

### 1.1 Como cada sistema identifica hoje cliente / produto / colaborador

| Sistema | Cliente | Produto | Colaborador / vendedor |
|---|---|---|---|
| Gifts | id da empresa do Singu **opcional** (`quotes.client_id`) + cópia em texto (`client_cnpj`, `client_name`, `client_email`, `client_phone`) T:36153 | id local (dono) + `bitrix_product_id` T:32230 | `profiles.id` (auth) + `bitrix_id` T:34744 |
| Champions | **id local; casamento por e-mail** (`upsert_client_from_quote`, M:20261001200000_atomic_quote_sync_rpc.sql:66-69; índice único `lower(email)` M:20261001190000_dedupe_unique_constraints.sql:81); `cnpj` opcional; Bitrix escreve (F:bitrix24-sync/index.ts:377) | **supõe `products.id` = id do Gifts**; o que não casa vira NULL (M:20261001200000_atomic_quote_sync_rpc.sql:176-185) | `salespeople.id` local; de-para por id/e-mail externo (`external_seller_map`) |
| Zapp | contato local por telefone; vínculo opcional ao Singu (`crm_contact_links.external_contact_id/external_company_id`) | id local (`products`) ou id do Gifts on-line (promogifts-catalog) | `profiles` local |
| Singu | dono (uuid) + `bitrix_company_id` / `bitrix_contact_id` / `cnpj` | **SKU** (upsert `onConflict: 'sku'`) | `profiles.bitrix_user_id`; `users` local |
| Fator X | `crm_companies.external_ref` (texto) | — | — |
| Finance | `clientes.id` local + `cpf_cnpj` + `bitrix_company_id`; análise de crédito por `cnpj` + `cliente_id` vindo do Champions (T:982) | — | `vendedores.id` local |
| Supply | — | `pim_product_id` (id do Gifts) nas solicitações; `produtos.id` local nos pedidos | `profiles` local |
| Estoki | `clientes.id` local | **SKU** do Gifts (`produtos.sku`) | `profiles` local |
| Fast | **texto livre** (`jobs.client`) | **texto livre** (`jobs.product`) + `techniques.id` local | `operator_id` (auth) |
| Loggi | `clientes.id` local (cnpj) | — | `profiles` local |
| Lalamove | texto (`customer_name/phone`) | — | — |
| Design | `clients.id` local (`document`); OS guarda nome/e-mail/telefone em texto | `product_sku` texto na OS; `catalog_products.id` local | auth |
| Lux | `companies.id` local (cnpj/place_id) | — | auth |
| Sales Machine | **`entity_map.singu_id`** (correto) | — | — |
| Hello | `contacts.external_id` = **ID do Bitrix** | — | `agents.id` local |
| DP | — | — | dono (`colaboradores.id`, cpf) + `bitrix_id` |
| Task / Sentinela / Visão / Multiplixe / People Hub | — | — | perfil local (auth/e-mail); **nenhum guarda id do DP** |
| Sicoob | `cooperativas.id` local (cnpj, codigo) + `singular_id` | id do Gifts (ponte só leitura) | usuários da cooperativa |
| Sites (Brindes/Premium) | e-mail do lead | id do Gifts | — |

**Achado transversal:** a chave universal *de fato* hoje é o **ID do Bitrix24** (`bitrix_company_id`, `bitrix_contact_id`,
`bitrix_product_id`, `bitrix_user_id`, `bitrix_id`, `bitrix_deal_id`) — presente em Singu, Gifts, Finance, DP, Hello,
Lux, Champions, Lalamove, Sicoob, Task (ver `~/projetos/_tmp/claude/manual/ps/dup/ids.txt`). Com a aposentadoria do Bitrix,
essa ponte some. Nenhum sistema usa `dp_colaborador_id`; só Zapp (Multiplix) e Sales Machine guardam id do Singu de forma
estável; nenhum sistema guarda id de técnica do Gifts.

---

## 2. Por dado-mestre: duplicações, gravidade e desenho-alvo

Gravidade: **CRÍTICA** = cadastro paralelo editável usado em dinheiro/fiscal/crédito, ou que reescreve o dono;
**ALTA** = cadastro paralelo editável sem chave do dono; **MÉDIA** = espelho sem chave estável (texto/SKU/e-mail) ou
duplicação interna; **BAIXA** = tabela sem tela/escrita, dado auxiliar ou notificação in-app.

### 2.1 Produtos e personalização (dono: Promo_Gifts_V4)

| # | Sistema.tabela | Campos-chave | Tipo | Quem escreve | Gravidade |
|---|---|---|---|---|---|
| P1 | Champions.`products` T:13547 (M:20251214012659_3118d383….sql:14) | name, sku, price, default_cost, stock_quantity | P | src/hooks/useProducts.ts:98,153,202 | **ALTA** — o sync de orçamento casa item por `products.id = product_id do Gifts`; sem cópia com mesmo id, item fica sem produto (M:20261001200000_atomic_quote_sync_rpc.sql:176-185) |
| P2 | Champions.`order_items` T:11832 | product_name, quantity, unit_price | texto, sem id | `fn_convert_quote_to_sale` M:20260710142606_502f6e24….sql:121-124 | **ALTA** — pedido perde o vínculo com o produto/variante/gravação |
| P3 | Fast.`techniques` T:5150 (M:20251212212803_e2782029….sql:2) | name, short_name, setup_time | P | src/components/settings/TechniqueManagement.tsx:51; src/features/jobs/services/techniquesService.ts:38 | **ALTA** — técnica de gravação é dado do Gifts |
| P4 | Fast.`jobs` T:1569 | product (texto), technique_id (local), client (texto) | texto | src/pages/NewJobPage.tsx:199 (+29 pontos) | **ALTA** |
| P5 | Design.`catalog_products` T:1073 (M:20260403181933_0b8fc6c8….sql:19) | sku, name, colors, material | P | src/features/catalog/hooks/use-catalog.ts:139 | **ALTA** (Design já lê o Gifts em src/lib/external-supabase.ts — a tabela local é redundante) |
| P6 | Design.`service_orders` T:2057 | product_name, product_sku, product_material, technique (texto) | snapshot texto | src/features/service-orders/hooks/use-service-orders.ts:264 | MÉDIA (snapshot é aceitável na OS, mas falta `gifts_variante_id`/`gifts_tecnica_id`) |
| P7 | Design.`integration_technique_map` T:1552 (M:20261125120000_integration_multi_destino.sql:94) | promo_technique ↔ fg_technique_id | de-para Design↔Fast | — | MÉDIA — de-para entre dois paralelos, o dono (Gifts) fica de fora |
| P8 | Zapp.`products` T:7096 (M:20251220144517_7c4129f8….sql:2) | sku, name, price, stock_quantity | P | src/hooks/system/useSupabaseMutation.ts:32 | MÉDIA (Zapp já tem leitura do Gifts em F:promogifts-catalog/index.ts:438) |
| P9 | Supply.`produtos` T:4624 (M:20251220181110_c3da115e….sql:27) | codigo, nome, ncm, fornecedor_preferencial_id | P (sem escrita no código; carga externa NÃO VERIFICADA) | — | MÉDIA (Supply já usa `pim_product_id` do Gifts nas solicitações T:5782) |
| P10 | Estoki.`produtos` T:3548 | sku, nome, estoque | E~ por SKU (F:produtos-sync/index.ts:303) **e** editável (src/services/productService.ts:77,88) | sync + tela | MÉDIA — espelho editável diverge do dono |
| P11 | Estoki.`products` T:3411 (M:20260522135907_d6535911….sql:4) | sku, totvs_product_id, ml_item_id, supplier_id | P | sem escrita no código | BAIXA (P-morto) |
| P12 | Singu.`products` T:34501 | sku, name, unit_price | E~ por SKU (F:sync-product-catalog/index.ts:190) | sync | BAIXA (padrão correto, falta `gifts_produto_id`) |
| P13 | Gifts interno: `tecnicas_gravacao` T:42508 × `personalization_techniques` T:16723 × `personalization_technique_mappings` T:16664 | codigo/nome × code/name | duplicação interna no dono | — | MÉDIA — dono precisa eleger UMA tabela de técnica antes de exportá-la |
| P14 | Sicoob `product_groups`/`product_components`/… T:7116-7319 | — | sobras do fork do Gifts (lê o catálogo real do Gifts, AGENTS.md:110) | — | BAIXA |
| P15 | Premium.`premium_catalog_items` (M:20260922110900_create_premium_site_core.sql:2) | id, sku, name + campos editoriais | E (replicação, scripts/sync-site-catalog.mjs:130-138) | script | OK (curadoria editorial própria é legítima) |
| P16 | Promo_Brindes_V1 | views `v_site_products_public` | L | — | OK (modelo a copiar) |

**Desenho-alvo — Produtos**
1. Gifts publica **uma API/visão de leitura** (já existe `v_site_products_public` / `v_products_public` usada pelo site)
   com `gifts_produto_id`, `gifts_variante_id` (SKU), `gifts_tecnica_id`, `gifts_area_id`, preço de gravação por faixa.
2. Consumidores guardam **só a chave** (`gifts_produto_id`, `gifts_variante_id`, `gifts_tecnica_id`) + *snapshot* de
   nome/preço no documento transacional (orçamento/pedido/OS/ordem de gravação), nunca um cadastro editável.
3. Quem precisa de lista local (Estoki para WMS, Singu para sugestão de oferta) mantém **espelho somente leitura**
   sincronizado por evento/cursor (padrão do `produtos-sync` do Estoki), com escrita bloqueada fora da sincronização.
4. Técnica: Fast e Design passam a usar `gifts_tecnica_id`; o atributo operacional do Fast (tempo de setup, limiares)
   fica numa tabela-satélite `fast_parametros_tecnica(gifts_tecnica_id, setup_time, …)` — sem nome próprio de técnica.

### 2.2 Colaboradores, cargos e departamentos (dono: Departamento_Pessoal_V3)

| # | Sistema.tabela | Campos-chave | Tipo | Quem escreve | Gravidade |
|---|---|---|---|---|---|
| C1 | Champions.`salespeople` T:17103 (M:20251212201120_b81a2517….sql:2) | name, email, role, commission_rate, squad_id | P | src/components/vendedores/SalespersonForm.tsx:109; F:ranking-api/index.ts:155 | **CRÍTICA** — base de comissão e ranking sem chave do DP |
| C2 | Finance.`vendedores` T:17284 | nome, email, telefone, meta_mensal | P | src/hooks/useVendedores.ts:42 | **ALTA** — inadimplência por vendedor (src/hooks/useInadimplenciaSegmentada.ts:172) |
| C3 | Singu.`users` T:46468 (M:20260110000000_baseline_tabelas_base.sql:987) | name, email, cargo, departamento, is_vendedor, is_sdr | P | src/hooks/useRodizioEquipe.ts:74 | **ALTA** — rodízio de leads por vendedor |
| C4 | Singu.`profiles` T:34552; `sales_team_members` T:38706 | job_title, bitrix_user_id / role, territories | P | — | MÉDIA |
| C5 | Task Gifts.`profiles` T:7749; `departments` T:3605; `positions` T:7403; `team_members` T:9604 | cpf, hire_date, contract_type; dept; cargo | P | src/services/departmentsService.ts:48; src/services/positionsService.ts:140 | **ALTA** — CPF e admissão digitados fora do DP |
| C6 | Sentinela.`employees` T:2472 (M:20251218135239_766c5e24….sql:2); `departments` T:1707 | name, email, department, position, hire_date | P | src/services/employeeService.ts:35; src/hooks/useDepartments.ts:45 | **ALTA** |
| C7 | People_Hub.`profiles` T:4445; `departments` T:1066; `job_titles` T:2796; `employee_dependents` (cpf) T:1392; +10 `employee_*` | RH completo | P | — | **ALTA** (sistema inteiro concorre com o DP; commit parado desde 08/11) |
| C8 | Hello.`agents` T:566; `bitrix_departments` T:804 | name, email, department, extension | P / espelho do Bitrix | src/hooks/useExtensionsAdmin.ts:77 | MÉDIA |
| C9 | Zapp.`profiles` T:7176; `departments` T:4304 | department, job_title, phone | P | src/components/admin/useAdminData.ts:347 | MÉDIA (departamento do Zapp também é fila de atendimento — manter fila, ligar ao `dp_departamento_id`) |
| C10 | Gifts.`profiles` T:34744; Supply.`profiles` T:4745; Estoki.`profiles` T:3652; Loggi.`profiles` (cargo) T:3216; Multiplixe.`profiles` T:1336; Visão.`profiles` T:6472 | department/cargo/nome | P (perfil de login com cargo) | telas de perfil | BAIXA a MÉDIA |
| C11 | DP (dono) alimentado pelo Bitrix: F:sincronizar-bitrix/index.ts:139 (departamentos), :166 (colaboradores), :217-218 (cargos) | `bitrix_id` T:3840 | — | — | **ALTA** (risco: dono depende do Bitrix que será aposentado) |
| C12 | Empresas do grupo (CNPJs da própria Promo): DP.`empresas` T:7501; Finance.`empresas` T:6424 | cnpj, razão social, regime | duplicação sem dono definido | — | MÉDIA — **decisão do dono pendente** |

Leitura do DP por outros sistemas: **nenhuma**. O id do projeto DP (`frjbfeamybqsejlvmqbl`) só aparece no próprio repo
do DP (busca em `src/`, `supabase/functions/`, `api/`, `scripts/`, `supabase/migrations/` dos 25 repos). A decisão
"Visão, Sentinela e Task Gifts leem pessoas do DP V3" **não está implementada**.

**Desenho-alvo — Colaboradores**
1. DP expõe API (edge function) de leitura: `colaborador(dp_colaborador_id, nome, e-mail corporativo, cargo, departamento,
   gestor, status, data de admissão)` + eventos `colaborador.admitido/alterado/desligado`. Nunca CPF/salário para fora.
2. Cada sistema guarda `dp_colaborador_id` no perfil de login (ligação login ↔ pessoa) e os atributos *do próprio
   domínio* (comissão, squad, ramal, fila, XP) em tabela-satélite. Cargo/departamento vêm do DP (espelho só leitura).
3. Tirar o DP da dependência do Bitrix antes de aposentá-lo (o `sincronizar-bitrix` passa a ser carga única).

### 2.3 Clientes — empresas e contatos (dono: Singu_V2)

| # | Sistema.tabela | Campos-chave | Tipo | Quem escreve | Gravidade |
|---|---|---|---|---|---|
| K1 | Champions.`clients` T:4343 (M:20251214012659_3118d383….sql:2) | name, company, cnpj, email (único), phone, ramo_atividade | P | src/services/clientService.ts:98,136; F:bitrix24-sync/index.ts:377; RPC `upsert_client_from_quote` | **CRÍTICA** — cliente do pedido identificado por e-mail; o id do Singu que chega do Gifts (`quotes_inbound.client_id` T:14745) não é guardado em `clients` |
| K2 | Champions.`accounts` T:349; `account_contacts` T:197; `deal_stakeholders` T:7244 | name, domain / name, email, phone, department | P | src/hooks/abm/useAccounts.ts:178,260 | ALTA |
| K3 | Finance.`clientes` T:4130 (M:001_create_tables.sql:16) | razao_social, cpf_cnpj, limite_credito, score, bitrix_company_id | P | src/components/clientes/ClienteForm.tsx:144 (+11) | **CRÍTICA** — limite de crédito e cobrança sobre cadastro paralelo |
| K4 | Finance.`asaas_customers` T:2000; `analises_credito` T:982 | cpf_cnpj / cnpj, cliente_nome, cliente_email | espelho do gateway / snapshot | — | MÉDIA |
| K5 | Loggi.`clientes` T:1218 (M:20251215123841_69fdc13e….sql:75) | cnpj, razao_social, endereço, horário de entrega | P | src/pages/Clientes.tsx:220; F:bitrix24-integration/index.ts:603 | ALTA (endereço de entrega é dado do Singu `company_addresses` T:8257) |
| K6 | Estoki.`clientes` T:758 | cpf_cnpj, nome, telefone | P | src/pages/customers/CustomersPage.tsx:96 | ALTA |
| K7 | Design.`clients` T:1256; `client_contacts` T:1133 | document, name, email, phone, role | P | src/features/clients/hooks/use-clients.ts:54; use-client-contacts.ts:64 | ALTA |
| K8 | Lux.`companies` T:1388; `stakeholders` T:5270; `lusha_contacts` T:3066 | cnpj, place_id, phone / email, department / bitrix_contact_id | P (captação) — **não chega ao Singu** (nenhuma referência ao Singu no app Lux) | src/components/lux/ScrapeResultsView.tsx:178 (+32) | **ALTA** — decisão "Lux cadastra no Singu" não implementada; o Singu só puxa enriquecimento via n8n (Singu F:lux-trigger/index.ts:124; F:lux-webhook/index.ts:130) |
| K9 | Zapp.`contacts` T:2494 | name, phone, email, company, job_title | P (criado pelo webhook) + E~ `crm_contact_links` → Singu | RPC `ingest_inbound_message`; src/components/contacts/useContactsCRUD.ts:143 | ALTA — telefone deveria vir do Singu; hoje o elo é opcional |
| K10 | Hello.`contacts` T:2787; `accounts` T:113 | name, phone, email, company / external_id = Bitrix | P / espelho do Bitrix | src/hooks/useContacts.ts:185; src/components/contacts/useBitrixSync.ts:43 | ALTA — decisão "Hello lê telefones do Singu" não implementada |
| K11 | Fator X.`crm_companies` T:5337; `crm_contacts` T:5404 | name, domain / email, phone, external_ref | P | src/services/crmService.ts:392,408; F:crm-enrich/index.ts:442 | ALTA |
| K12 | Fator X DataHub grava **dentro do Singu e do Gifts** (insert/update/delete) | — | escrita fora do dono | F:datahub-query/index.ts:704,781,844,877 (cliente externo em :58; mapa de projetos :1230-1231) | **CRÍTICA** — viola "nunca editar fora do dono" |
| K13 | Sicoob.`cooperativas` T:2601; `bitrix_clients` T:1657 | cnpj, codigo, nome, phone / bitrix_id | P | src/pages/admin/AdminSingularesPage.tsx:61; src/pages/admin/sicoob/tabs/CooperativasTab.tsx:78 | ALTA (Singu já tem `companies.numero_cooperativa_singular` e `singular_id` T:7339) |
| K14 | Gifts.`quotes` T:36153 | client_id (Singu, opcional), client_cnpj/name/email/phone (texto) | E~ | src/components/quotes/ClientPicker.tsx:66-71 | MÉDIA — permite orçamento para cliente digitado sem cadastro no Singu |
| K15 | Gifts.`enriched_contacts` T:6994 | linkedin, e-mails, telefones, bitrix24_contact_id | P-morto (0 escritas, 0 leituras) | — | BAIXA |
| K16 | Lalamove.`contacts` T:822 | name, phone_e164, address | P (agenda de endereços) | — | MÉDIA |
| K17 | Fast.`jobs.client`; Design.`service_orders.client_*`; Lalamove.`lalamove_orders.customer_*` | texto | snapshot sem chave | — | MÉDIA |
| K18 | Sales Machine.`lead_form_submissions` T:1277; Promo_Brindes_V1 `quote_requests`/`contact_requests`/`customer_profiles`; Premium `premium_briefings` | e-mail, telefone, empresa | lead de entrada (legítimo) | formulário público | MÉDIA — falta o passo "lead → Singu" com retorno de `singu_empresa_id` |
| K19 | Fuxico.`contact_scores` T:968 | email, score | P | — | BAIXA |
| K20 | Singu interno: `clients` T:6542 (0 escritas/leituras), `customers` T:21008, `abm_accounts` T:71, `workspace_accounts` T:48141 ao lado de `companies` | — | duplicação interna no dono | — | MÉDIA — o dono precisa de UMA entidade empresa (+ papel cliente) |

**Desenho-alvo — Clientes**
1. Singu é a única tela de cadastro/edição de empresa e contato (telefone, WhatsApp, e-mail, endereço de entrega).
   Expõe API de leitura e busca (por CNPJ, telefone, e-mail) e uma API de **criação mínima** para captadores (Lux, sites,
   Zapp quando chega número novo) que devolve `singu_empresa_id` / `singu_contato_id`.
2. Todo documento transacional guarda `singu_empresa_id` + `singu_contato_id` + *snapshot* (razão social, CNPJ, contato)
   do momento. Nenhum sistema mantém tabela "clientes" editável.
3. Atributos do próprio domínio ficam em satélite com a chave do Singu: limite de crédito/score (Finance), horário e
   restrições de entrega (Loggi → ou o Singu acolhe `company_addresses.restricoes`), padrão de marca (Design), saúde da
   conta (Hello/Champions).
4. Zapp e Hello: número de WhatsApp desconhecido → consulta Singu por telefone → se não existir, cria contato mínimo no
   Singu e grava o vínculo (o `crm_contact_links` do Zapp já é esse vínculo — tornar obrigatório).

### 2.4 Fornecedores (dono: Singu_V2)

| # | Sistema.tabela | Campos-chave | Tipo | Quem escreve | Gravidade |
|---|---|---|---|---|---|
| F1 | Gifts.`suppliers` T:41923 (M:20250102000000_gifts_production.sql:16); `supplier_branches` T:39383 + ~25 tabelas `supplier_*` de integração de catálogo | name, cnpj, code, contato, prazo, **api_credentials, api_base_url, sync_*** | P | sem escrita no app (carga/seed; NÃO VERIFICADO) | **ALTA** — conflito de dono: o Gifts usa o fornecedor como fonte de catálogo (XBZ, SPOT, Asia, Só Marcas) |
| F2 | Supply.`fornecedores` T:3116 (M:20250102000000_compras_production.sql:39) | cnpj, razão social, condições de pagamento, limite_credito, saldo_comprometido, avaliacao | P | src/hooks/useFornecedores.ts:183,237,295 | **CRÍTICA** — base dos pedidos de compra |
| F3 | Finance.`fornecedores` T:7879 (M:001_create_tables.sql:47) | cnpj_cpf, razão social, contato | P | src/components/fornecedores/FornecedorForm.tsx:149 | **CRÍTICA** — base de contas a pagar (`contas_pagar.fornecedor_id` T:4685) |
| F4 | Champions.`suppliers` T:19474; `supplier_orders` T:19283; `supplier_products` T:19344 | cnpj, name / order_number | P (pedido sem escrita no código) | src/hooks/suppliers/useSupplierMutations.ts:22 | MÉDIA (fora do papel do Champions) |
| F5 | Loggi.`fornecedores` T:2112 | cnpj, endereço de coleta, contato | P | src/pages/Fornecedores.tsx:211 | ALTA (endereço de coleta) |
| F6 | Estoki.`suppliers` T:4929; `produtos.fornecedor_principal` (texto) | name, email, lead_time_days | P | sem escrita no app | MÉDIA |
| F7 | Singu (dono): `companies.is_supplier` + `suppliers` T:43759 (homologação, score, prazos) | — | dono, mas `suppliers` sem tela/escrita no código | — | **ALTA** — o dono ainda não tem a tela de fornecedor |
| F8 | Fator X.`vendors` T:14666 | name, risco | P-morto (domínio NÃO VERIFICADO: pode ser fornecedor de TI) | — | BAIXA |

**Desenho-alvo — Fornecedores**
1. Singu = cadastro (CNPJ, razão social, contatos, endereço de coleta, dados bancários, homologação) via `companies`
   com papel `is_supplier` e satélite `suppliers`.
2. Gifts mantém **somente a configuração de integração de catálogo** numa satélite `gifts_fornecedor_catalogo
   (singu_empresa_id, api_type, api_base_url, credencial-ref, sync_*)`; o nome/CNPJ/contato vêm do Singu.
3. Supply guarda `singu_fornecedor_id` (= `singu_empresa_id` com papel fornecedor) e os atributos de compra
   (saldo comprometido, avaliação de compra); Finance guarda `singu_fornecedor_id` em contas a pagar.

### 2.5 Transportadoras (dono: Singu_V2)

| # | Sistema.tabela | Campos-chave | Tipo | Quem escreve | Gravidade |
|---|---|---|---|---|---|
| R1 | Loggi.`transportadoras` T:4987 (M:20251215123841_69fdc13e….sql:8); `transportadora_rotas` T:4919; `carrier_rankings` T:1138 | cnpj, razão social, **credentials**, regioes_atendidas, url_rastreamento, score | P | src/pages/Transportadoras.tsx:254 (+5) | **ALTA** — cadastro completo fora do Singu; credenciais de API são legítimas no Loggi |
| R2 | Fast.`shipping_providers` T:4329 | name, contact_info | P | — | MÉDIA |
| R3 | Supply `pedidos.transportadora`, `xbz_pedidos.transportadora_nome`; Estoki `shipments.carrier`; Sicoob `sicoob_order_shipments.carrier_name`, `order_logistics.carrier_name` | texto | sem chave | — | MÉDIA |
| R4 | Singu (dono): `companies.is_carrier` + `carriers` T:5532 (+ `carrier_scores`, `carrier_homologations`) | — | dono, `carriers` sem tela/escrita no código | — | **ALTA** — dono sem tela de transportadora |

**Desenho-alvo — Transportadoras:** Singu cadastra (`companies.is_carrier` + `carriers`); Loggi guarda
`singu_transportadora_id` + satélite operacional (credenciais, rotas, ranking, SLA); demais sistemas guardam
`singu_transportadora_id` e nome em snapshot.

### 2.6 Agentes de IA (dono: Fator_X_V2)

Referências ao Fator X (`qdlnzopxrlsoljcrcmzv` ou `FATORX_*`) fora do próprio repo: **só Sales_Machine_V1**
(`campaigns_orchestration.fatorx_agent_id`, `contact_touchpoints.fatorx_thread_id` T:829). Todos os demais chamam o
modelo de IA direto, com prompt no código da edge function.

| Sistema | Edges que chamam IA direto (mínimo, sem `_shared`) | Tabelas de configuração de IA paralelas | Gravidade |
|---|---|---|---|
| Singu | 35 | `ai_chat_threads` T:977, `ai_chat_messages` T:929, `knowledge_base_articles` T:29070, `embedding_configs` T:25242 | ALTA |
| Champions | 30 | `ai_agent_runs` T:1057, `ai_agent_actions` T:1012, `personal_assistant_*` T:12447 | ALTA |
| Hello | 22 | `bot_conversations` T:897, `queue_audio_prompts` T:5315 | ALTA |
| Finance | 21 | `expert_conversations` T:7053 | ALTA |
| Sicoob | 17 | `mockup_prompt_configs` T:4748 | MÉDIA |
| Gifts | 16 | `ai_providers` T:1202, `ai_models` T:1136, `ai_function_routing` T:1079, `mockup_prompt_configs` T:14409 | ALTA (roteador de modelos próprio) |
| Zapp | 2 (+ `ai-proxy`) | `ai_providers.system_prompt` T:581 (tela src/components/settings/ai-providers/useAIProviders.ts:94), `knowledge_base_articles` T:5257, `copilot_*` | ALTA (prompt editável fora do Fator X) |
| Estoki 8 · Lux 6 · Task 6 · Loggi 3 · DP 3 · Fast 2 · Fuxico 2 · Multiplixe 2 · People Hub 2 · Lalamove 1 · Sentinela 1 | — | — | MÉDIA |
| Design | 0 em edge; prompts de imagem em `magic_up_styles.prompt` | — | BAIXA |

**Desenho-alvo — Agentes de IA:** Fator X expõe "executar agente" (`fatorx_agente_id` + entrada) e "ler configuração";
cada sistema guarda apenas `fatorx_agente_id` por função (ex.: "resumo de conversa", "análise de crédito"). Prompt,
modelo, versão, base de conhecimento e avaliação só no Fator X (`agents`, `agent_configs`, `agent_versions`,
`prompt_versions`, `knowledge_bases`). Logs de uso podem ficar locais (são dado transacional do sistema).

### 2.7 Comunicação interna e canais de mensagem (dono: Zapp_Web_V2)

| # | Sistema | O quê | Evidência | Gravidade |
|---|---|---|---|---|
| Z1 | Singu | Evolution próprio (instâncias, recebimento, envio, importação de WhatsApp) | F:evolution-api/index.ts:73; F:evolution-webhook/messages.ts:102; F:whatsapp-import/index.ts:130; F:smart-notify/index.ts:136; `whatsapp_instances` T:47431 | **ALTA** — segundo WhatsApp com o cliente |
| Z2 | Champions | envio multicanal direto (WhatsApp Cloud API + Evolution) e telefonia Twilio | F:send-multichannel-message/index.ts:128,151; F:twilio-click-to-call; `whatsapp_conversations` T:21751; `outbound_messages` T:12042 | **ALTA** |
| Z3 | Fator X | WhatsApp próprio (OpenClaw) e Slack | F:whatsapp-outbound/index.ts:192,250; `openclaw_whatsapp_instances` T:10058 | ALTA |
| Z4 | DP | comunicados internos + WhatsApp direto ao colaborador | `comunicados` T:4533 (src/services/comunicacaoService.ts:19); F:_shared/outboundDelivery.ts:143; `whatsapp_mensagens_logs` T:21958 | **ALTA** — comunicação interna fora do Zapp |
| Z5 | Sentinela | WhatsApp direto | F:send-whatsapp/index.ts:36; `whatsapp_templates` T:8448 | ALTA |
| Z6 | Visão | alerta por WhatsApp direto | F:send-alert-notification/index.ts:228 | MÉDIA |
| Z7 | Loggi | WhatsApp direto por Evolution | F:evolution-whatsapp/index.ts:70; F:whatsapp-notification/index.ts:74 | ALTA |
| Z8 | Lalamove | **usa o Zapp** (F:_shared/channels/zapp.ts) mas mantém fallback Evolution direto | F:send-notification/index.ts:1268 | BAIXA (modelo quase certo) |
| Z9 | Hello | omnicanal próprio (conversas, e-mail-ticket, sussurro) | `conversations` T:2911; `email_tickets` T:3686; `whisper_messages` T:7777 | ALTA — sobreposição com Zapp (decisão de fronteira pendente: telefonia × WhatsApp) |
| Z10 | Finance | cobrança por WhatsApp e conversas próprias | `historico_cobranca_whatsapp` T:8875; `whatsapp_conversas` T:17756; F:whatsapp-ia-proativo (canal de envio NÃO VERIFICADO) | MÉDIA |
| Z11 | Promo_Brindes_V1 | WhatsApp Cloud API direto ao cliente do site | api/_lib/notificationProviders.ts:158 | MÉDIA |
| Z12 | Fuxico | `whatsapp_configs` T:5720 | uso NÃO VERIFICADO | BAIXA |
| Z13 | Notificações in-app ("sino") em quase todos (Gifts, Supply, Estoki, Task, Multiplixe, People Hub, Design, Sicoob, Visão `collab_notifications`) | tabelas `notifications` | — | BAIXA (aceitável como UI; o *envio* externo é que deve ir pelo Zapp) |

**Desenho-alvo — Comunicação:** Zapp expõe API de envio (WhatsApp/e-mail, por `singu_contato_id` ou por
`dp_colaborador_id` para mensagem interna) e devolve `zapp_mensagem_id`/`zapp_conversa_id`; nenhum outro sistema guarda
credencial de Evolution/Cloud API. O padrão já existe no Lalamove (`channels/zapp.ts`). Comunicados do DP viram
mensagens do Zapp para grupos por `dp_departamento_id`.

---

## 3. Dados transacionais e seu dono

| Documento | Dono (proposto/decidido) | Tabela do dono | Onde aparece duplicado | Chave de ligação hoje | Gravidade |
|---|---|---|---|---|---|
| **Orçamento** | Gifts gera; Champions acompanha | Gifts `quotes` T:36153, `quote_items` T:35257 | Champions `quotes` T:14528 + `quotes_inbound` T:14745 (**E** por `external_quote_id`, F:receive-quote-webhook/index.ts:211); Singu `proposals` T:34703 (P); Sicoob `quotes` T:8404 (linha de negócio própria); Lux `deals` T:2038; sites `quote_requests`/`premium_briefings` (pedido de orçamento) | `external_quote_id` ✔ | MÉDIA |
| **Pedido** | **Champions** | `orders` T:11901 criado por `fn_convert_quote_to_sale` (M:20260710142606_502f6e24….sql:106-113); `sales` T:16440 | Gifts `orders` T:15618 (37 col., status de pagamento/entrega; só `rls-audit` escreve) e `quotes.converted_to_order_id` T:36174; Estoki `orders` T:3078 (pedido de venda local, F:create-sales-order/index.ts:60); Sicoob `sicoob_orders` T:10543 e `orders` T:6008; pipelines paralelos: Singu `deals` T:22328/`sales` T:37935, Zapp `sales_deals` T:7814, Fator X `crm_deals` T:5470, Hello `deals` T:3333, Lux `deals` | nenhuma chave `champions_pedido_id` fora do Champions; Singu `customer_purchases.origem_pedido_id` T:19497 (✔ padrão certo); Lalamove `internal_order_id` (origem NÃO VERIFICADA) e `bitrix24_deal_id` | **CRÍTICA** |
| **Análise de crédito** | Finance | `analises_credito` T:982 | Champions `orders.credit_status/credit_limit_approved/credit_max_installments` T:11901 (espelho de status ✔) | `correlation_key`, `pedido_numero`, `referencia_externa` (texto) | MÉDIA |
| **OS (arte/mockup)** | Design | `service_orders` T:2057 | Champions `designs_inbound` T:7512 (espelho por `design_id`) | **OS não guarda o pedido do Champions**; Supply usa `solicitacoes.external_ref = os_id` (F:receive-os-sync/mapping.ts:15) ✔; Fast `jobs.external_ref` (F:erp-api/index.ts:233; valor = os_id NÃO VERIFICADO) | **ALTA** |
| **Pedido de compra** | Supply | `pedidos` T:4326, `pedido_itens` T:4224, `cotacoes` T:1744, `solicitacoes` T:5782 | Finance `pedidos_compra` T:11890 (src/components/compras/PedidoCompraForm.tsx:98); Estoki `purchase_orders` T:3682 (F:create-purchase-order/index.ts:35); Champions `supplier_orders` T:19283 (sem escrita) | nenhuma (`fornecedor_id` local em cada um) | **ALTA** |
| **Título financeiro** (receber/pagar/boleto) | Finance | `contas_receber` T:4873, `contas_pagar` T:4685, `boletos` T:3400 | Sicoob `sicoob_order_payments` T:10405, `order_payments`, `sicoob_order_invoices` T:10236 | `contas_receber.bitrix_deal_id` (**liga ao pedido pelo Bitrix**); `cliente_id` local | **CRÍTICA** |
| **NF** | Finance | `notas_fiscais` T:10524, `nfe_recebidas` T:10381 | Estoki `nfe_documents` T:2677; Supply `fiscal_documents` T:2873; Loggi `entregas.nf_remessa`, `coletas.nf_fornecedor` (texto); Sicoob `sicoob_order_invoices` | `cliente_cnpj` texto; chave de acesso | ALTA |
| **Recebimento / triagem** | Estoki | `receivings` T:4023, `receiving_items` T:3953, `eventos_triagem` T:1407 | Supply `receiving_checklists` T:5170 (`pedido_id` do Supply); Loggi `coletas.qtd_recebida/data_recebimento` T:1275 | `purchase_order_id` aponta para a cópia local do Estoki, não para o Supply | ALTA |
| **Ordem de gravação** | Fast | `jobs` T:1569, `production_lots` T:3481 | — (Design OS traz técnica/área) | `order_number` texto; `external_ref` | MÉDIA |
| **Coleta / entrega** | Loggi (+ Lalamove para motoboy) | `coletas` T:1275, `entregas` T:1929; Lalamove `lalamove_orders` T:1890 | Estoki `shipments` T:4714 e `romaneios` T:4450; Fast `shipments` T:4257; Sicoob `sicoob_order_shipments` T:10480, `order_logistics` T:5673 | `entregas` sem pedido (só `nf_remessa`, `cliente_id` local) | ALTA |
| **Ticket / conversa** | Zapp | `messages` T:5699, conversas, `team_*` | Champions `support_tickets` T:19601, `cs_tickets` T:6045, `whatsapp_conversations`; Singu `support_tickets` T:43985, `whatsapp_messages`, `interactions` T:28486; Hello `conversations`, `email_tickets`; Fator X `openclaw_whatsapp_messages`; Finance `whatsapp_conversas` | Singu `connector_log.zapp_message_id`; Zapp `crm_sync_outbox` → Singu (espelho por evento ✔) | ALTA |

---

## 4. Identificadores universais propostos

Regra: coluna `uuid` (ou `text` quando o dono usa texto), **nula até o backfill**, com índice; nunca FK física entre
bancos (são projetos Supabase diferentes) — é **chave estrangeira lógica**, validada pela API do dono.

| Identificador | Dono / origem | Já existe (nome atual) | Falta em |
|---|---|---|---|
| `singu_empresa_id` | Singu `companies.id` | Zapp `crm_contact_links.external_company_id` T:3763, `multiplix_audience_members.singu_company_id` T:5999; Sales Machine `entity_map.singu_id` T:972; Gifts `quotes.client_id` (opcional, T:36153); Champions `quotes_inbound.client_id` T:14745 (recebido, não propagado) | Champions `clients`, `orders`, `sales`, `quotes`; Finance `clientes`, `contas_receber`, `analises_credito`, `notas_fiscais`; Loggi `clientes`, `entregas`; Estoki `clientes`, `orders`; Design `clients`, `service_orders`; Fast `jobs`; Lalamove `lalamove_orders`; Lux `companies`; Hello `contacts`/`accounts`; Fator X `crm_companies`; Sicoob `cooperativas`; sites (`quote_requests`, `premium_briefings`) |
| `singu_contato_id` | Singu `contacts.id` | Zapp `crm_contact_links.external_contact_id`, `multiplix_*.singu_contact_id`; Gifts `quotes.contact_id` (origem NÃO VERIFICADA) | Zapp `contacts`; Hello `contacts`; Champions `account_contacts`, `quotes`; Design `client_contacts`; Lux `stakeholders`; Finance `clientes.contato` (texto) |
| `singu_fornecedor_id` (= `singu_empresa_id` com `is_supplier`) | Singu | — | Gifts `suppliers`; Supply `fornecedores`, `pedidos`, `cotacoes`; Finance `fornecedores`, `contas_pagar`, `pedidos_compra`; Loggi `fornecedores`, `coletas`; Estoki `suppliers`, `purchase_orders`; Champions `suppliers` |
| `singu_transportadora_id` (= `singu_empresa_id` com `is_carrier`) | Singu | — | Loggi `transportadoras`, `coletas`, `entregas`, `cotacoes_frete`; Fast `shipping_providers`; Estoki `shipments`; Supply `pedidos`; Sicoob `sicoob_order_shipments` |
| `gifts_produto_id` | Gifts `products.id` | Supply `solicitacoes.pim_product_id` T:5782; Promo_Brindes_V1 `quote_items.source_product_id`; Premium `premium_catalog_items.id` (=id do Gifts NÃO VERIFICADO); Champions (implícito: exige `products.id` igual) | Champions `products`, `order_items`, `quote_items`; Design `catalog_products`, `service_orders`; Fast `jobs`; Zapp `products`, `catalog_send_events`; Estoki `produtos`; Singu `products`; Finance `produto_cclasstrib_padrao` |
| `gifts_variante_id` / SKU | Gifts `product_variants` | Supply `pim_variant_id`; Estoki `produtos.sku`, Singu `products.sku` (por SKU); Design `service_orders.product_sku` (texto) | Champions `order_items`; Fast `jobs`; Estoki `orders`/`receiving_items`; Loggi |
| `gifts_tecnica_id` | Gifts (após unificar `tecnicas_gravacao` × `personalization_techniques`) | **nenhum** | Fast `techniques`/`jobs.technique_id`; Design `service_orders.technique`, `integration_technique_map`; Champions `quote_items`/`order_items` |
| `gifts_orcamento_id` | Gifts `quotes.id` | Champions `quotes.external_quote_id` T:14528, `quotes_inbound.quote_id` | Champions `orders` (tem `quote_id` local), Finance `analises_credito` |
| `champions_pedido_id` | Champions `orders.id` | Singu `customer_purchases.origem_pedido_id` (genérico) | Design `service_orders`; Supply `solicitacoes`, `pedidos`; Finance `contas_receber` (usa `bitrix_deal_id`), `analises_credito` (texto), `notas_fiscais`; Estoki `orders`, `receivings`; Fast `jobs`; Loggi `entregas`; Lalamove `lalamove_orders`; Sicoob `sicoob_orders`; Gifts `orders`/`quotes.converted_to_order_id` |
| `design_os_id` | Design `service_orders.id` | Supply `solicitacoes.external_ref` (F:receive-os-sync/mapping.ts:15); Fast `jobs.external_ref` (NÃO VERIFICADO); Champions `designs_inbound.design_id` | Estoki (triagem por OS) |
| `supply_pedido_compra_id` | Supply `pedidos.id` | Supply `receiving_checklists.pedido_id` (interno) | Finance `contas_pagar`, `pedidos_compra`; Estoki `receivings.purchase_order_id` (aponta à cópia local); Loggi `coletas` |
| `finance_titulo_id` / `finance_nf_id` | Finance | — | Champions `orders` (status de faturamento); Loggi `entregas.nf_remessa` (texto); Estoki `nfe_documents` |
| `loggi_entrega_id` / `loggi_coleta_id` | Loggi | — | Champions (status do pedido), Estoki `shipments`/`romaneios`, Fast `shipments` |
| `fast_ordem_gravacao_id` | Fast `jobs.id` | — | Design OS, Estoki, Champions |
| `dp_colaborador_id` | DP `colaboradores.id` | **nenhum** (pontes atuais: `bitrix_user_id` Singu T:34552; `bitrix_id` Gifts T:34744 e DP T:3840; Champions `external_seller_map` por e-mail T:8752) | `profiles`/perfil de login de **todos** os sistemas; Champions `salespeople`; Finance `vendedores`; Singu `users`, `sales_team_members`; Task `profiles`; Sentinela `employees`; Visão `profiles`; Hello `agents`; People Hub `profiles`; Zapp `profiles` |
| `dp_departamento_id` / `dp_cargo_id` | DP `departamentos` / `cargos` | nenhum | Zapp `departments`; Task `departments`/`positions`; Sentinela `departments`; People Hub `departments`/`job_titles`; Hello `bitrix_departments`; Multiplixe `department_challenges` |
| `fatorx_agente_id` | Fator X `agents.id` | Sales Machine `campaigns_orchestration.fatorx_agent_id` | toda edge function que chama IA (seção 2.6); Zapp `ai_providers`; Gifts `ai_function_routing` |
| `zapp_contato_id` / `zapp_conversa_id` / `zapp_mensagem_id` | Zapp | Zapp `crm_contact_links.zapp_contact_id`; Singu `connector_log.zapp_message_id` | Champions (interações), Hello, Finance (cobrança), DP (comunicados), Lalamove (notificações) |
| *(transitório)* `bitrix_*` | Bitrix24 (a aposentar) | Singu, Gifts, Finance, DP, Hello, Lux, Champions, Lalamove, Sicoob, Task | usar **só** como chave de reconciliação no backfill (onda 1) e depois congelar |

---

## 5. Plano de eliminação da duplicação, em ondas, sem perder dados

Princípios: nada é apagado (regra do dono — só arquivar/renomear após comparar conteúdo); toda mudança de banco como
migration em PR; produção só leitura até o merge; cada onda reversível.

### Onda 0 — Decisões e contratos (sem tocar em dados)
1. Decisões pendentes do dono: (a) fornecedor de catálogo — cadastro no Singu + integração no Gifts (proposto em 2.4);
   (b) dono das **empresas do grupo** (CNPJs da Promo: DP `empresas` × Finance `empresas`); (c) fronteira Hello × Zapp
   (telefonia/omnicanal); (d) futuro do People_Hub_V2 (RH paralelo ao DP); (e) Sicoob e sites: pedido entra no Champions?
2. Donos sem tela: Singu precisa de tela de **fornecedor** e **transportadora** (`suppliers`/`carriers` sem escrita no
   código) antes de receber os cadastros dos outros. Gifts elege **uma** tabela de técnica. Singu elege **uma** entidade
   de empresa (retirar `clients`, `customers` paralelos internos).
3. Contrato de APIs de leitura (edge functions) por dono: Singu (empresa/contato/fornecedor/transportadora, busca por
   CNPJ/telefone/e-mail, criação mínima), Gifts (produto/variante/técnica/preço de gravação — base: views do site),
   DP (colaborador/cargo/departamento, sem dado sensível), Fator X (executar agente), Zapp (enviar mensagem), Champions
   (pedido/status). Eventos de mudança (outbox → webhook) no padrão já usado pelo Zapp (`crm_sync_outbox` T:3821) e pelo
   Design (`integration-dispatcher`).
4. Tirar a dependência do Bitrix no próprio dono: DP (`sincronizar-bitrix`) e Singu (`bitrix24-webhook`) passam a ser
   carga histórica; o `bitrix_*` fica só como ponte de reconciliação.

### Onda 1 — Guardar a chave do dono (migrations aditivas)
- Adicionar as colunas da seção 4 (nulas) nas tabelas paralelas e transacionais, com índice.
- Backfill por de-para em tabela de reconciliação por sistema (`<sistema>_dedup_dono(tabela, id_local, id_dono, metodo,
  confianca, revisado_por)`): ordem de casamento **CNPJ normalizado → `bitrix_*` → e-mail → telefone normalizado → SKU**;
  não casou = fila de revisão humana (nenhum registro é descartado).
- Prioridade (por risco ao dinheiro): Finance `clientes`/`fornecedores`; Champions `clients`/`salespeople`/`products`;
  Supply `fornecedores`; Loggi `clientes`/`fornecedores`/`transportadoras`.

### Onda 2 — Migrar o que só existe no paralelo para o dono
- Registros sem par no dono são **criados no dono pela API** (Singu, DP, Gifts) e o id volta para o paralelo.
- Atributos que só o paralelo tinha e que são do dono (endereço de entrega, horário, contato de coleta, CPF/admissão
  digitados no Task/Sentinela) vão para o dono; atributos do domínio local ficam em satélite com a chave.
- Lux: ligar "salvar empresa captada" à criação mínima no Singu; sites e Sales Machine: lead confirmado → Singu.
- Propagar `champions_pedido_id` para Design OS, Supply, Finance, Estoki, Fast, Loggi, Lalamove (no evento de pedido
  criado já existente para Finance/Supply/Design).

### Onda 3 — Trocar a leitura
- Telas de lista/seleção passam a ler do dono (API ou espelho somente leitura sincronizado por evento); formulários de
  cadastro paralelos viram "selecionar do Singu/DP/Gifts" + botão "abrir no dono".
- Champions: `sync_quote_from_webhook` grava `singu_empresa_id` e `gifts_produto_id`/`gifts_variante_id` em vez de casar
  por e-mail/`products.id`.
- Fator X DataHub: troca escrita direta (F:datahub-query/index.ts:704,781,844,877) por chamada à API do dono.
- WhatsApp: Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, Finance, sites → API de envio do Zapp (modelo
  Lalamove `channels/zapp.ts`); remover fallback Evolution do Lalamove.
- IA: cada edge que chama modelo direto passa a chamar o Fator X com `fatorx_agente_id` (começar pelas de maior volume:
  Singu 35, Champions 30, Hello 22, Finance 21).

### Onda 4 — Bloquear escrita fora do dono
- Trigger/RLS nas tabelas paralelas: insert/update só pelo papel de sincronização; espelho vira somente leitura.
- Monitor de divergência (contagem e amostra paralelo × dono) por 30 dias.

### Onda 5 — Arquivar
- Após conferir conteúdo (não só histórico) e 30 dias sem divergência: renomear tabela paralela para `_arquivo_<data>_…`
  com tag de backup; nunca `DROP` sem aval do dono (regra "proibido excluir").

---

## 6. Maiores achados (resumo)

1. Chave universal de fato = **ID do Bitrix** em 10 sistemas; nenhum `dp_colaborador_id`, quase nenhum `singu_*_id`.
2. **Champions** (dono do pedido) identifica cliente por **e-mail** e produto por **id local** que precisa coincidir com o do
   Gifts; o id do Singu chega no webhook e é descartado.
3. **Finance** decide crédito e cobra sobre `clientes`/`fornecedores` próprios e liga título ao pedido por `bitrix_deal_id`.
4. Fornecedor tem **6 cadastros** (Gifts, Supply, Finance, Champions, Loggi, Estoki) e o dono (Singu) não tem tela de
   fornecedor nem de transportadora.
5. **Nenhum** sistema lê o DP; Task, Sentinela, People Hub, Champions, Finance, Singu mantêm pessoas/cargos/departamentos próprios.
6. **Fator X DataHub escreve direto** nos bancos do Singu e do Gifts.
7. Fator X é usado como dono de agentes só pelo Sales Machine; ≥ 179 edge functions fora do Fator X chamam IA com prompt próprio (contagem sem `_shared/`).
8. **8 sistemas** mandam WhatsApp sem passar pelo Zapp (Singu, Champions, Fator X, DP, Sentinela, Visão, Loggi, site).
9. Lux não cadastra no Singu; Hello não lê telefones do Singu (usa Bitrix).
10. OS do Design não guarda o pedido do Champions; pedido de compra existe em Supply, Finance e Estoki.

## 7. Fontes consultadas

- `~/projetos/<Repo>/src/integrations/supabase/types.ts` e `~/projetos/<Repo>/supabase/migrations/*.sql` dos 23 repos com
  Supabase; `~/projetos/Promo_Brindes_V1/site-supabase/supabase/migrations/*.sql`; `~/projetos/Promo_Brindes_Premium_V1/supabase/migrations/*.sql`.
- `supabase/config.toml` (project_id) de cada repo; `AGENTS.md` de Gifts (linhas 23-24), Champions (74), Sicoob (110-111),
  Promo_Brindes_V1 (63-68).
- Código citado em `src/`, `supabase/functions/`, `api/`, `scripts/` (linhas na própria tabela).
- Dossiês anteriores: `~/projetos/_tmp/claude/manual/dossies/Zapp_Web_V2.md:183` (projeto do Singu na ponte do Zapp),
  `Promo_Champions_V2.1.md:213`.
- Artefatos da análise: `~/projetos/_tmp/claude/manual/ps/dup/` (listas completas por repo em `d_<Repo>.txt`, ids em `ids.txt`).
