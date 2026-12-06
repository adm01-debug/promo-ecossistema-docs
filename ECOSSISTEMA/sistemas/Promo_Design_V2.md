# Dossiê — Promo Design V2 (Artes: criação de mockup/arte e fechamento de O.S.)

> Escrito em 06/12/2026, somente leitura. Legenda: **[REAL]** implementado e ligado (rota + UI + dados) ·
> **[PARCIAL]** existe mas incompleto/sem integração/sem uso comprovado · **[PLANEJADO]** só em plano/doc.
> Caminhos de código relativos a `~/projetos/Promo_Design_V2/` salvo indicação.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Design V2 ("Sistema de Criação para Times de Arte") | `README.md:1-3` |
| Repositório definitivo | `adm01-debug/Promo_Design_V2` (privado segundo AGENTS; o acervo o lista como público) | `AGENTS.md:24-27`; `~/Acervo-IA/sistemas/promo-design/LEIAME.md` |
| Versões antigas (não usar) | `adm01-debug/promo-design` (arquivado, parado desde 04/2026), `artful-ace`, `artful-mock-lab` (cópias de 08/2026); cópias zip no servidor `90 - Código - Versões Antigas` | acervo LEIAME; servidor |
| Último commit da main | `1246848a` — 2026-12-05 ("fix(edge): alinhar o zod residual de 3 functions…", #256) | `git log -1 origin/main` |
| Produção (front) | `https://promo-design-v2.vercel.app` (Vercel, SPA; merge em `main` = deploy) | `supabase/functions/mockup-approval/index.ts:17`; `docs/prod-readiness.md:63` |
| Supabase | `fygxlswpkjtjpcefjfty` (saiu do Lovable Cloud para conta própria em 08–09/2026) | `mockup-approval/index.ts:20`; `docs/pendencias/PND-10-webhooks-erp.md` §Estado; memórias Ti01 "migration-status" |
| Banco externo lido | `doufsxqlfjyuvxuezpln` = catálogo do **Promo Gifts V4** (somente leitura) | `src/lib/external-supabase-types.ts:1-8`; `vercel.json` (CSP) |
| Stack | React 18 + TS + Vite, TanStack Query, Zustand, shadcn, Supabase (Postgres/Auth/Storage/Realtime/Edge Deno), jsPDF, framer-motion | `ARCHITECTURE.md` §1 |
| Departamento dono | **Artes** (Criação/Design e Fechamento de O.S.) | servidor `40 - SISTEMAS\Promo Design\LEIA-ME.txt` ("DEPARTAMENTO QUE ATENDE: Artes") |
| Quem usa | Coordenador(a) de Artes, Designers (criação), Arte-finalista/fechamento de O.S.; vendedores só recebem o link público/via Champions | POPs `POPs_PROMO_BRINDES_Orcamentos_Artes.docx`; papéis em `src/features/organization/pages/OrganizationPage.tsx:48-53` |
| Tamanho | 858 arquivos, 11 features, 7 páginas raiz, 12 edge functions, ~192 migrations | `git ls-files`; `ls supabase/migrations` |

---

## 2. Papel no ecossistema e fronteiras

**Papel (decisão do dono):** o Design tem **duas etapas** — (1) **criação**: mockup/layout da arte junto do orçamento,
antes do pedido (entrada do Gifts V4/vendedor; o mockup aprovado volta ao orçamento no Gifts/Champions); (2)
**fechamento de O.S. de produção**: com o pedido aprovado, o Design fecha a Ordem de Serviço com a especificação de
gravação (técnica, área, cores, quantidade, arquivo final) e a entrega a quem grava. Material **liso**: compra e O.S.
em paralelo; material **fabricado** (ex. boné): O.S. fechada antes da compra.
(`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md:15-17`; plano `claude-planos-05-Promo_Design_V2.md` §0)

**O que o app é hoje, de fato:** um estúdio de criação muito completo (Mockup Studio, DAM de arquivos/logos, guia de
marca por cliente, IA para remover fundo/gerar imagens/vídeos) + um cadastro simples de O.S. (uma O.S. = um produto) com
máquina de estados de 7 status que, ao chegar em **Pronta**, envia um "job" ao **Fast Gravações**. Ele **não recebe
nada** de Champions, Gifts ou Supply: tudo nasce dentro do Design por digitação ou a partir de um mockup.

**Fronteiras (o que NÃO é dele):**
- Não gera o mockup automático da proposta comercial — isso é do Gifts V4 (`Promo_Gifts_V4/supabase/functions/generate-mockup`, `mockup-assistant`). (plano 05 §6)
- Não grava (Fast Gravações), não compra (Supply), não fatura (Finance), não fala com o cliente por WhatsApp/e-mail (Zapp). Não há nenhuma integração de envio (Evolution/Resend/SMTP) no código — `grep` em `supabase/functions` e `src` só acha um link `wa.me` de compartilhamento manual de imagem do Magic Up (`src/features/magic-up/components/DownloadMenu.tsx:85`).
- **Não aciona mais o Supply**: decisão registrada em `docs/pendencias/PND-10-webhooks-erp.md` ("O Promo_Supply_V2 não recebe nada do Design: a compra nasce no Promo Champions") e aplicada em `supabase/migrations/20261203160000_os_integracao_so_fast_gravacoes.sql`.
- Cadastro de clientes próprio (`/clients`, "CRM compartilhado da organização") **sobrepõe** SINGU/Champions — não é sincronizado com eles (ver §8).

---

## 3. Funcionalidades (exaustivo)

### 3.1 Todas as rotas (`src/App.tsx:102-264`)

Públicas (sem login):

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/auth` | Login / cadastro / OAuth | e-mail+senha, "lembrar neste dispositivo" (sessão em `sessionStorage` por padrão) | [REAL] `src/pages/Auth.tsx`; `src/integrations/supabase/session-storage.ts` |
| `/reset-password` | Redefinir senha | — | [REAL] |
| `/mockup/approve/:token` | **Aprovação do cliente** | cliente abre o link, vê o mockup (snapshot mais recente do rascunho), clica Aprovar/Rejeitar com observação | [REAL] `features/mockup/pages/ClientApprovalPage.tsx`; edge `mockup-approval` |
| `/brand/public/:token` | Guia de marca público | link temporário do manual de marca do cliente | [REAL] `features/dam/pages/BrandSharePublicPage.tsx`; edge `brand-share` |

Protegidas (layout com menu lateral, `ProtectedRoute` + `AppLayout`):

| Módulo | Rota | Tela / ação principal | Status |
|---|---|---|---|
| Dashboard | `/` | Painel do dia: métricas, widgets, atalhos para O.S. recentes (`/mockup/service-order?edit=`) | [REAL] `src/pages/Dashboard.tsx:173` |
| | `/dashboard/widgets` | Mostrar/ocultar/reordenar widgets | [REAL] |
| | `/dashboard/analytics` | Custo/chamadas/tokens de IA, dias ativos, top modelos | [REAL] (dados só existem se a IA rodar — ver §6) |
| Mockup Studio | `/mockup` → `/mockup/new` | **Novo mockup (3 passos)**: escolher produto (catálogo do Gifts), área de gravação, subir logo | [REAL] `features/mockup/pages/MockupNew.tsx` |
| | `/mockup/drafts` | Rascunhos salvos (`mockup_drafts`) | [REAL] |
| | `/mockup/templates` (alias `/templates`) | Templates de mockup (flag `is_template` no `editor_state`) — usar/clonar/excluir | [REAL] |
| | `/mockup/compare` | Comparador A/B de rascunhos + tabela de diferenças | [REAL] |
| | `/mockup/history` | Histórico de mockups | [REAL] |
| | `/mockup/editor` (alias `/editor`) | **Editor multi-vista** (canvas, mesh warp, undo/redo, "aprovar vista" por vista, remover fundo e sugerir posição por IA, exportar PDF/PNG). Botões-chave: **"Aprovação do cliente"** (gera link público e "Copiar"), **"Gerar Ordem de Serviço"** (abre a O.S. pré-preenchida) | [REAL] `features/mockup/pages/MockupEditor.tsx:511-562,1068-1110`; `features/mockup/components/MockupRightPanel.tsx:550-566` |
| Ordens de Serviço | `/mockup/service-order` (`?edit=<id>` para editar) | **Formulário da O.S.**: seções "Informações da OS", "Dados do Cliente", "Dados do Produto", "Especificações de Gravação", "Produção", "Mockup Aprovado", "Observações Técnicas"; upload da arte (Storage privado `art-uploads`, URL assinada), "Arte Final gerada", vincular arte do DAM, imprimir/gerar PDF | [REAL] `features/service-orders/pages/ServiceOrder.tsx` |
| | `/mockup/service-orders` | **Lista de O.S.**: filtros, paginação servidor, botões de próximo status (via `getNextStatuses`), cancelar, PDF em lote | [REAL] `ServiceOrderList.tsx:121-152,483` |
| | `/mockup/service-dashboard` | Gráficos por status, técnica e tendência | [REAL] `ServiceOrderDashboard.tsx` |
| Catálogo | `/catalog` | CRUD de produtos **locais** (`catalog_products`, `product_categories`) com filtros e LQIP | [REAL] `features/catalog/hooks/use-catalog.ts:91-183` |
| Clientes | `/clients` | Cadastro de clientes da organização (nome, empresa, documento, contato, endereço, tags) | [REAL] (CRM paralelo — ver §8) |
| | `/clients/:clientId/brand` | **Guia de marca do cliente** (cores, fontes, restrições); "inferir com IA" a partir de logo/site | [REAL] / IA [PARCIAL] |
| | `/clients/:clientId/brand/history` | Versões do guia de marca, diff A/B, restaurar | [REAL] |
| DAM (biblioteca de arquivos) | `/dam` | Biblioteca de logos/artes/fotos/mockups com versões, tags, buscas salvas, prévia rápida, busca por texto (OCR) | [REAL] (OCR depende de IA) |
| | `/dam/collections` | Coleções/pastas hierárquicas | [REAL] |
| | `/dam/trash` | Lixeira com restaurar/excluir em lote | [REAL] |
| | `/dam/preview` | Prévia de arquivo | [REAL] |
| Magic Up (IA de imagem) | `/magicup` → `/magicup/generate` | Gerar variações publicitárias de produto | [PARCIAL] — sem `OPENROUTER_API_KEY` em produção (PND-10 §"Bloqueio do dono") |
| | `/magicup/prompts`, `/magicup/history`, `/magicup/favorites`, `/magicup/styles`, `/magicup/jobs` | Galeria de prompts, histórico (10 registros de ago/2026), favoritos, estilos por organização, fila de lote | [REAL] telas / geração [PARCIAL] |
| Video Studio | `/video` → `/video/new`; `/video/moodboard`, `/video/photodump`, `/video/cinema`, `/video/inspiration` (alias `/video/gallery`), `/video/characters`, `/video/history` | Vídeos promocionais (moodboard, cinema mode, personagens persistidos por organização) | [PARCIAL] — geração depende de `OPENROUTER_API_KEY` |
| Integrações | `/integrations` | Abas "Champions, Supply e Fast Gravações" (fila `integration_queue`, Reprocessar, mapa de técnicas editável) e fila legada de webhook de O.S. | [REAL] `features/integrations/pages/IntegrationsPage.tsx:28` |
| Organização | `/organization` | Membros, convites, papéis, política de MFA por papel, cota/uso de IA | [REAL] |
| Auditoria | `/audit`, `/audit/event/:eventId` | Log de auditoria com filtros salvos e alertas | [REAL] |
| Outros | `/settings` (configurações + diagnóstico + MFA TOTP), `/docs` (documentação de arquitetura dentro do app), `*` (404) | — | [REAL] |

Componentes globais: menu lateral, paleta de comandos (⌘K), painel de notificações (polling 15 s), tour de onboarding,
atalhos de teclado, indicador de latência (`docs/FEATURES.md` §1).

### 3.2 Edge functions (`supabase/functions/*`)

| Function | O que faz | Auth | Status |
|---|---|---|---|
| `mockup-approval` | GET por token → snapshot do mockup; POST `{token,status,note}` → decisão do cliente; POST `{action:"create"}` → cria link (só usuário logado) | token público / JWT | [REAL] (`config.toml`: `verify_jwt=false`) |
| `brand-share` | Mesma lógica para o guia de marca | token / JWT | [REAL] |
| `mockup-ai` | `remove-bg` e `suggest-placement` (IA) para o editor | JWT + rate limit | [PARCIAL] sem chave OpenRouter devolve "IA não configurada" (`mockup-ai/index.ts:83-86` citado em PND-10) |
| `asset-ocr` | OCR de imagens do DAM para busca | JWT + rate limit | [PARCIAL] (IA) |
| `brand-guidelines-infer` | Propõe guia de marca a partir de logo/imagens (não grava) | JWT | [PARCIAL] (IA) |
| `magic-up-jobs` | Cria e processa lotes de geração de imagem | JWT | [PARCIAL] (IA) |
| `video-generate` | Fila de geração de vídeo (enqueue/status/cancel) | JWT | [PARCIAL] (IA) |
| `integration-dispatcher` | Drena `integration_queue` a cada minuto; adapters `fast_gravacoes` (POST `/jobs`), `champions` (`receive-design-sync`), `supply` (`receive-os-sync`, hoje sem eventos) | `x-cron-secret` | [REAL] |
| `os-webhook-dispatcher` | Fila **legada** `os_webhook_queue` → URL de ERP genérico com HMAC | `x-cron-secret`/service role | [PARCIAL] auto-desligada: `ERP_WEBHOOK_URL` não existe (responde `disabled:true`) |
| `external-db-bridge` | Ponte para sistema externo: ações `sync_order`, `fetch_inventory`, `update_status` sobre `catalog_products`, `service_orders`, `audit_logs`, com JWT e RLS | JWT | [PARCIAL] — existe, mas nenhum sistema da casa chama (nenhum repo referencia; `contract.ts:9-10`) |
| `admin-maintenance` | Rotinas de manutenção (vacuum, snapshots, falhas) para o painel de Organização | service role | [REAL] |
| `cleanup-expired-data` | Expurgo de dados vencidos (cron diário) | service role | [REAL] |

`_shared/`: `cors.ts` (allowlist), `ai.ts` (OpenRouter), `bitrix.ts` (cliente Bitrix24 com circuit breaker — usado só
pelo dispatcher legado), `logger.ts`, `request-id.ts`, `db-error.ts`.

Crons (`supabase/migrations/*`): `integration-dispatcher-every-minute`, `os-webhook-dispatcher-every-minute`,
`cleanup-expired-data-daily`, `ensure_audit_log_partitions`, alertas de banco (locks, conexões, idle, replicação,
SLO) e `capture-table-size-snapshot-weekly`.

### 3.3 Tabelas principais (entidades)

| Tabela | Para quê | Campos-chave |
|---|---|---|
| `service_orders` | **Ordem de Serviço** (1 produto por O.S.) | `os_number` (UNIQUE por usuário), `status`, `client_name/company/email/phone` (texto livre), `product_name/sku/material/colors`, `technique`, `area_name/width/height/shape`, `art_file`, `art_asset_id` (DAM), `art_colors`, `art_dpi`, `mockup_image_url`, `quantity`, `qtd_compra`, `qtd_liberada`, `delivery_date`, `aprovar_primeira_peca`, `faz_parte_kit`, `identificacao_caixa`, `material_evento`, `gravacao_detalhe`, `observations`, `lock_version`, `organization_id`, `user_id`. **Não tem** nº do pedido, id do item, nº do orçamento, id do cliente (`src/integrations/supabase/types.ts`, bloco `service_orders`) |
| `status_audit_log` | Histórico de status da O.S. (trigger `trg_log_status_change`) | `service_order_id`, `old_status`, `new_status`, `changed_at` |
| `notifications` | Avisos internos (triggers `notify_os_created`, `notify_os_status_change`) | `os_number`, `event_type`, `old/new_status`, `read` |
| `mockup_drafts` | Rascunhos/templates de mockup | `name`, `product_name`, `product_sku`, `thumbnail_url`, `editor_state` (JSON), `user_id`, `organization_id` |
| `approval_tokens` | Links públicos de aprovação do cliente | `token`, `mockup_id`, `client_name`, `status` (pending/approved/rejected/expired), `decision_note`, `expires_at` (7 dias), `decided_at` (`migrations/20261121110000_approval_tokens.sql:15-28`) |
| `assets` (+ versões, `dam_collections`, `dam_collection_assets`, `dam_saved_searches`) | DAM | `asset_type` (logo/art/photo/mockup/document/other), versões, OCR |
| `clients`, `client_contacts`, `client_design_patterns` | Clientes locais e padrões de design por cliente | `name`, `company`, `document`, `email`, `phone`, endereço, `tags` |
| `brand_guidelines` (+ `_history`, `_infer_history`), `brand_share_tokens` | Guia de marca | cores, fontes, restrições |
| `catalog_products`, `product_categories` | Catálogo local (fallback) | `name`, `sku`, `material`, `colors`, `category_id` |
| `magicup_history`, `magic_up_jobs`, `magic_up_styles`, `videos`, `character_profiles`, `ai_usage_log` | IA | prompts, status de job, custo |
| `integration_queue` | Fila de saída multi-destino | `entity` (service_order/design), `entity_id`, `event`, `destination` (champions/fast_gravacoes/supply), `status` (pending/delivered/failed/dead/skipped), `attempts` (morre após 8) (`migrations/20261125120000_integration_multi_destino.sql:29-37`) |
| `integration_technique_map` | De/para de técnica escrita na O.S. → técnica do Fast (27 chaves) | editável em `/integrations` (`20261127020000_mapa_tecnicas_editavel.sql`) |
| `os_webhook_queue` | Fila legada para "ERP" | eventos `os.created/updated/status_changed/deleted` (`20261121095000_os_erp_webhooks.sql:13-29`) |
| `organizations`, `organization_members`, `organization_invites`, `audit_log` (particionada), `audit_*` | Multi-empresa, papéis, auditoria | `mfa_required_roles` |

Leitura externa (somente leitura, chave anônima): `product_variants`, `products`, `categories`, `print_area_techniques`
do catálogo do Gifts V4 (`src/features/mockup/hooks/use-products.ts:122-497`; cai para `catalog_products` local se falhar — `:175-232`).

---

## 4. Ciclo de vida / estados

### 4.1 Ordem de Serviço (`service_orders.status`)

Fonte única: `STATUS_TRANSITIONS` em `src/features/service-orders/hooks/use-service-orders.ts:38-46`; o banco só
valida o domínio (`CHECK` em `migrations/20261127193000_hardening_rls_filas_e_status_transitions.sql:27`), **não** a
transição.

| Ordem | Status (rótulo na tela) | Vai para | Quem age | Efeito automático |
|---|---|---|---|---|
| 1 | `aberta` (Aberta) | aprovada, cancelada | designer/arte-finalista ao salvar | notificação "OS criada"; evento legado `os.created` |
| 2 | `aprovada` (Aprovada) | em_producao, cancelada | usuário clica na lista | — (não há quem "aprove" de fora; é clique manual) |
| 3 | `em_producao` (Em Produção) | pronta, cancelada | idem | — |
| 4 | `pronta` (Pronta) | entregue | idem | **enfileira `os.closed` → Fast Gravações** (cria job "queue" lá) (`migrations/20261203160000_os_integracao_so_fast_gravacoes.sql:27-29`) |
| 5 | `entregue` (Entregue) | concluida | idem | **enfileira `os.completed` → Fast Gravações** (`:30-32`) |
| 6 | `concluida` (Concluída) | — | idem | — |
| — | `cancelada` (Cancelada) | aberta (reabrir) | idem | — |

Observação: o significado de "Pronta = O.S. fechada" é implícito no gatilho; não há estado de "aguardando aprovação de
Compras", "correção" ou "arquivo enviado ao fornecedor/gravadora" como havia no Bitrix (ver §9).

### 4.2 Aprovação do cliente (`approval_tokens.status`)

`pending` → `approved` | `rejected` (decisão única, pelo cliente no link) · `pending` → `expired` (após 7 dias, calculado
na leitura). A decisão **só grava a linha** (`decide_approval`, `20261121110000_approval_tokens.sql:140-161`): não muda
o mockup, não cria O.S., não notifica ninguém, não avisa o Champions.

### 4.3 Fila de integração (`integration_queue.status`)

`pending` → `delivered` | `failed` (retry com backoff) → `dead` (8 tentativas) · `skipped` (técnica sem mapa, quantidade
ausente, destino sem credencial, 401 de gateway) — "Reprocessar" em `/integrations`.

### 4.4 Mockup de criação

Não há estados no app (rascunho → template → link de aprovação). "Aprovar vista" no editor é um marcador por vista
(`approvedViews`, `MockupEditor.tsx:141,425-433`), não um fluxo de aprovação da coordenação.

---

## 5. Perfis e permissões

Enum `app_role`: `owner`, `admin`, `designer`, `approver` ("Aprova artes e orçamentos"), `viewer`
(`src/integrations/supabase/types.ts:2796`; `migrations/20260421115646_*.sql:3`; `OrganizationPage.tsx:48-53`;
`MfaPolicyPanel.tsx:18`). Observação: `ARCHITECTURE.md` §3 diz que só existem owner/admin/viewer — **divergente** do schema.

- Escrita em dados de negócio: policies com `has_any_role(owner, admin, designer)`; administração (membros, política
  de IA/MFA, manutenção): `owner, admin` (contagem das policies nas migrations).
- `approver` existe no enum e na tela, mas **nenhuma policy/tela usa o papel para aprovar algo** (NÃO VERIFICADO em
  todas as policies; nenhuma ocorrência em `src` além das listas de papéis).
- Isolamento por organização (`is_member_of(organization_id)`); rascunhos de mockup por autor (`auth.uid() = user_id`).
- MFA obrigatório por papel configurável (`organizations.mfa_required_roles`, `20261204100000_mfa_obrigatorio_por_papel.sql`).
- Não existem papéis "coordenação de artes" nem "compras" (planejados DE-09/DE-17).

---

## 6. Integrações

### 6.1 Entradas

| Recebe o quê | De onde | Meio | Status | Evidência |
|---|---|---|---|---|
| Catálogo de produtos, variações, áreas e técnicas de gravação | Promo Gifts V4 (`doufsxqlfjyuvxuezpln`) | leitura direta REST com chave anônima | [REAL] | `src/lib/external-supabase.ts`; `use-products.ts:122` |
| Decisão do cliente sobre o mockup | Cliente final (link público) | edge `mockup-approval` | [REAL] (manual: o designer copia o link e envia por fora) | `MockupEditor.tsx:1068-1110` ("Link criado! Envie ao cliente…") |
| **Item do pedido / pedido aprovado do Champions** (para abrir a O.S. de fechamento) | Champions | — | **[PLANEJADO]** DE-02 (`receive-order-item`/`integration-inbound`); não existe | `grep order_item_id/receive-order-item` = 0 |
| **Pedido de layout / briefing do orçamento** (O.S. de criação) | Gifts V4 / Champions | — | **[PLANEJADO]** DE-08 | idem |
| Correção pedida pelo vendedor | Champions/Gifts | — | **[PLANEJADO]** DE-12 | — |
| Aprovação da O.S. por Compras (`os.aprovada_compras`) | Supply | — | **[PLANEJADO]** DE-17 | — |
| Confirmação "arquivo recebido" | Fast/Supply | — | **[PLANEJADO]** DE-05 | — |
| `pedido.cancelado` / `pedido.alterado` | Champions | — | **[PLANEJADO]** DE-21/DE-22 | — |
| Ponte genérica `external-db-bridge` | "sistemas externos" | edge com JWT | [PARCIAL] (ninguém chama) | `supabase/functions/external-db-bridge/contract.ts:9-10` |

### 6.2 Saídas

| Envia o quê | Para quem | Gatilho | Meio | Status | Evidência |
|---|---|---|---|---|---|
| **Job de gravação** (`os.closed`): `order_number` = nº da O.S., cliente (texto), produto, quantidade, `technique_id` (pelo mapa), `priority: "high"` fixo, `scheduled_date` = data de entrega, `external_ref` = id da O.S., `notes` (SKU, material, observações). **Sem arquivo de arte, sem nº do pedido** | **Fast Gravações V2** (`erp-api POST /jobs`, projeto `uoujzvpecohinketylud`) | O.S. vai para **Pronta** | `integration_queue` + `integration-dispatcher` (x-api-key + anon JWT) | [REAL] — prova ponta a ponta 24/11 (job criado `technique_id=sublimacao`) | `integration-dispatcher/adapters/fast_gravacoes.ts:55-75`; PND-10 §Estado |
| `os.completed` | Fast Gravações | O.S. vai para **Entregue** | idem (idempotente por `external_ref`) | [REAL] | migration `20261203160000:30-32` |
| **Design criado/alterado** (`design.created`/`design.updated`): `design_id`, nome, produto, SKU, thumbnail, e-mail do dono | **Promo Champions V2.1** (`receive-design-sync` → tabela `designs_inbound`, tela `/admin/design-inbound` "Designs Recebidos") | INSERT/UPDATE relevante em `mockup_drafts` | HMAC `x-webhook-signature` | [REAL] (1 entrega comprovada em 03/12; sem vínculo com orçamento/cliente) | `20261125120000:233-342`; `adapters/champions.ts`; PND-10 §"Estado real" |
| O.S. fechada para compra | Promo Supply V2 (`receive-os-sync`) | — | adapter `supply.ts` ainda no código | **Desligado** desde 24/11/03-12: nenhum gatilho enfileira `supply`; pendentes viraram `skipped` | `20261203160000:44-50`; PND-10 item 4 |
| Todos os eventos de O.S. (criada/editada/status/excluída) | "ERP genérico" (`ERP_WEBHOOK_URL`) | qualquer mudança em `service_orders` | `os_webhook_queue` + `os-webhook-dispatcher` | [PARCIAL] — URL não configurada, dispatcher responde `disabled` a cada minuto | PND-10 §Fluxo legado |
| Mudanças para o Bitrix24 | Bitrix | — | `_shared/bitrix.ts` (circuit breaker) | Sem uso direto além do dispatcher legado; o que hoje escreve no Bitrix são n8n "Artes - Fechamento Concluído → Bitrix24" e "Artes - Notificar Bitrix24 Novo Pedido" da VPS (fora deste repo) | plano 05 §4; doc 16 §10.2 |

### 6.3 Integrações externas

| Externa | Uso | Status |
|---|---|---|
| OpenRouter (IA de imagem/vídeo/OCR/remoção de fundo) | `_shared/ai.ts:17-19` | [PARCIAL] — `OPENROUTER_API_KEY` ausente em produção (bloqueio do dono, PND-10) |
| Sentry | `main.tsx:9-14` | [PARCIAL] só com `VITE_SENTRY_DSN` (NÃO VERIFICADO na Vercel) |
| Evolution/Zapp, Gmail/Resend, Bling, bancos, transportadoras, fornecedores (XBZ, Stricker/SPOT, Asia, Só Marcas) | — | **Nenhuma** (não existe no código) |
| Gotenberg (PDF da O.S. na VPS) | — | [PLANEJADO] (plano 05 §11, DE-19+); hoje PDF é gerado no navegador com jsPDF (`features/service-orders/lib/ServiceOrderPdf.ts`) |
| Fator X (sugestões de IA) | — | [PLANEJADO] (plano 05 §10, D22) |

---

## 7. Linha do tempo do sistema no processo da empresa

### 7.1 Como o processo funciona HOJE (Bitrix24 + VPS), segundo os POPs e o mapeamento

Fonte: `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Design\02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx`
e `MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md.pdf` (29/11/2025).

**Etapa 1 — Criação de layout (pré-venda, dentro do orçamento)**
1. *Vendedor* (CRM Orçamentos, EntityTypeId 7) monta o orçamento: empresa, contato, prioridade, produtos, técnicas,
   **BRIEFING - LAYOUT - CRIAÇÃO**, **ARQUIVO - LOGO**; move para **SOLICITAÇÃO - LAYOUT**.
2. *Robô Bitrix*: espelha o card para a SPA **ARTES - CRIAÇÃO** (EntityTypeId 1114, pipeline 52 Coordenação) e cria
   **chat em grupo** Vendedor + Coordenador.
3. *Coordenador de Artes*: confere briefing/logo, escolhe **DESIGN - RESPONSÁVEL**, move para **FILA - CRIAÇÃO - LAYOUTS**
   (normal) ou **PRIORIDADES - CRIAÇÃO - LAYOUT** (alta); designer entra no chat; card sincroniza com pipeline 56 Designer.
4. *Designer*: **EM CRIAÇÃO - LAYOUT** → 1 PDF por produto no campo **ARTES - MOCK UP** → **APROVAÇÃO - COORDENADOR**.
5. *Coordenador*: aprova (**APROVADO - COORDENADOR** → automático **LAYOUT - ENVIADO - VENDEDOR**, PDFs espelhados ao
   orçamento, que vai para **REVISÃO - LAYOUT**) ou reprova com **MOTIVO - CORREÇÃO LAYOUT** (**CORREÇÃO - LAYOUT**).
6. *Vendedor* revisa; se precisar, devolve à correção com motivo (volta ao mesmo designer); se OK, **GERAR - PDF -
   ORÇAMENTO** (n8n gera a proposta) → escolhe canal **WhatsApp / Email / WhatsApp + Email** → n8n envia proposta +
   mockups ao cliente. **Ou seja, hoje a "aprovação da arte pelo cliente" acontece pelo vendedor, junto com a proposta,
   via WhatsApp/e-mail disparados por n8n a partir do Bitrix — não pelo Design.**

**Etapa 2 — Fechamento de O.S. (pós-venda)**
7. Orçamento aprovado → CRM Negócios → **NEGÓCIO/PEDIDO - DESAGRUPADO** → **ENVIAR - PEDIDO - COMPRAS** (C30:WON): robô
   "teletransporta" **cada item** para dois lugares: SPA **GESTÃO - COMPRAS** (1186) e SPA **FECHAMENTO - O.S**
   (EntityTypeId 1118, pipeline 54).
8. *Arte-finalista/fechamento*: **FILA - FECHAMENTO - PEDIDOS - APROVADOS → FILA DIÁRIO / FILA URGENTE → REALIZANDO -
   FECHAMENTO → (CORREÇÃO - FECHAMENTO) → FECHAMENTO - EM APROVAÇÃO - COMPRAS → FECHAMENTO - APROVADO - COMPRAS →
   FECHAMENTO - OS. FINALIZADO → ARQUIVO - ENVIADO - FORNECEDOR/GRAV** (+ PENDÊNCIAS). Compras aprova a ficha técnica
   antes de finalizar; o arquivo vai ao **fornecedor** (gravação terceirizada/fabricado) ou à **gravação interna**.
9. Em paralelo existe na VPS o app `fechamento-artes` (`artes.fechamentos`, 373 linhas, um fechamento por
   `ordem_compra_id`, status + motivo de pendência + 1 arquivo) com triggers que avisam o Bitrix via n8n
   (`claude-planos-16-Sistemas_na_VPS.md` linhas 185 e 208).

### 7.2 Onde o Promo Design V2 entra HOJE (código)

| Passo | Gatilho de entrada | Passos internos | Quem executa | Saída |
|---|---|---|---|---|
| Criação de mockup | **Manual**: designer abre `/mockup/new`, escolhe o produto no catálogo do Gifts e sobe o logo (o briefing chega por fora — Bitrix/chat) | edita no `/mockup/editor`, usa DAM/guia de marca, IA (se configurada) | Designer | (a) rascunho em `mockup_drafts` → **evento `design.created/updated` ao Champions** ("Designs Recebidos", sem vínculo com orçamento); (b) opcional: **link de aprovação** copiado e enviado ao cliente por fora; decisão fica só no Design |
| Abertura da O.S. | **Manual**: botão "Gerar Ordem de Serviço" no editor (pré-preenche produto, SKU, material, cores, técnica, área, cores da arte) ou "Nova" na lista | preenche cliente, quantidade, qtd. compra/liberada, kit, caixa, 1ª peça, arte final, data de entrega; PDF | Arte-finalista / designer | O.S. `aberta` (evento legado sem destino) |
| Fechamento | **Manual**: cliques na lista Aberta → Aprovada → Em Produção → **Pronta** | — | idem | **job no Fast Gravações** (`os.closed`), sem arquivo e sem nº do pedido |
| Encerramento | **Manual**: Pronta → **Entregue** → Concluída | — | idem | `os.completed` ao Fast |

Uso real em produção é **baixo / NÃO VERIFICADO hoje**: PND-10 registra 20 O.S. no banco (varredura de encoding,
24/11), `mockup_drafts` vazia em produção na mesma data, 1 evento entregue ao Champions e 4 eventos na fila do Fast
(auditoria 28/11 item 1.6). O processo operacional continua no Bitrix + `fechamento-artes` da VPS.

### 7.3 Linha do tempo-alvo (planos aprovados, ainda não construída)

Gifts V4 abre "O.S. de criação de layout" (DE-08) → fila da coordenação (DE-10) → designer → **aprovação da
coordenação** (DE-11) → mockup volta ao Gifts/Champions → correção pelo vendedor com motivo e rodadas sem limite
(DE-12) → SLA 8 h úteis com alertas 4 h/8 h (DE-13) → orçamento aprovado/perdido fecha a O.S. de criação (DE-14) →
Champions envia `pedido.item.criado` (DE-02) → O.S. de fechamento com `order_id`/`order_item_id`/`quote_number`
(DE-01) → fila Programado/Urgente/Diário (DE-16) → especificação obrigatória validada pela ficha técnica do Gifts
(DE-07/DE-18) → **aprovação de Compras via evento do Supply** (DE-17) → destino por tipo (DE-19) com arquivo como URL
assinada + sha256 (DE-04) → confirmação de recebimento (DE-05) → status de volta ao Champions a cada passo (DE-03).

---

## 8. Planejado e não feito / lacunas / conflitos

Do plano `claude-planos-05-Promo_Design_V2.md` (DE-01 a DE-24, 26–27/11/2026) **nenhum item de integração de entrada,
fila de coordenação, SLA ou aprovação de Compras existe no código** (`grep` por `order_item_id`, `quote_number`,
`coordenac`, `receive-order-item`, `integration-inbound`, `aprovada_compras` = 0 resultados em `src` e `supabase`).

Lacunas que mudam o desenho do fluxo:
1. **O Design não recebe nada de ninguém** — nem briefing do Gifts/Champions (DE-02/DE-08), nem pedido aprovado. Toda
   O.S. é digitada; cliente é texto livre; não há nº do pedido/item/orçamento na O.S. (DE-01).
2. **Aprovação do cliente sem retorno**: o link público grava aprovado/rejeitado só no Design; Champions/Gifts/vendedor
   não ficam sabendo; o envio do link é manual (copiar e colar), não pelo Zapp. No processo real quem envia arte ao
   cliente é o **vendedor** junto da proposta (n8n WhatsApp/e-mail) — os planos mantêm o vendedor como ponte
   (RN-23/D38), o que torna o link público do Design um caminho paralelo não previsto no fluxo-alvo.
3. **Aprovação da coordenação inexistente** (era o coração de Artes no Bitrix; DE-11). Papel `approver` existe mas não
   é usado; papéis "coordenação" e "designer" como regra de distribuição não existem (DE-09/DE-10).
4. **Conflito Supply × Design** — o código (PND-10, migrations de 24/11 e 03/12) decidiu: "O.S. fechada tem UM destino,
   o Fast; o Supply nasce no Champions". O plano 05 v4 (DE-17/DE-19) manda: terceirizada/fabricado → Supply, interna →
   Fast, e **aprovação de Compras obrigatória antes de finalizar**. Hoje toda O.S. "Pronta" vira job no Fast, inclusive
   O.S. de gravação terceirizada ou de produto fabricado (o Fast não distingue) — o risco inverso do apontado em F-06.
   Precisa decisão do dono.
5. **Arquivo final não segue com a O.S.** — o payload ao Fast não leva arte, mockup nem cores (DE-04); `priority` sempre
   "high"; data de despacho não vem do Champions (DE-06).
6. **Estados do fechamento do Bitrix não existem**: filas Diário/Urgente, Correção, Em aprovação Compras, Aprovado
   Compras, Arquivo enviado ao fornecedor/gravadora, Pendências (DE-16/DE-20). A máquina atual (aberta→…→concluída) é
   genérica e "Aprovada/Em Produção/Entregue" descrevem a produção do Fast, não o trabalho de Artes.
7. **O.S. por produto, não por item de pedido; sem sub-itens por produto na criação** (DE-15) e sem consumo de
   `pedido.cancelado`/`pedido.alterado` (DE-21/DE-22).
8. **Sobreposições**: `/clients` (CRM local) duplica SINGU/Champions; `/catalog` (catálogo local) duplica Gifts V4;
   Gifts tem `generate-mockup`/`mockup-assistant` (mockup automático) — fronteira definida no plano, mas o Design
   também gera mockup com IA (Magic Up/mockup-ai).
9. **Toda a IA está parada** por falta de `OPENROUTER_API_KEY` (Magic Up, vídeo, OCR, remover fundo, inferir guia).
   Planejado: passar sugestões por Fator X e painel "Minha IA" com cota por designer (RN-28).
10. Pendências técnicas do dono: `ERP_WEBHOOK_URL/SECRET` (dispatcher legado — provavelmente deve ser desligado, pois
    "não existe ERP genérico"), rotação do `service_role` exposto em chat, HIBP exige plano Pro, DLQ de integração
    (`docs/pendencias/_auditoria-implementacao-2026-11-28.md` §4.1 e §6).
11. Login Google Workspace e provisionamento de acesso por `acesso.provisionar` (S-13, D36) — não existe.
12. Trilha de auditoria P14 para o Ledger (DE-23) — existe `audit_log` local, sem lote para Ledger.

Divergências de documentação a corrigir no próprio repo (registradas aqui, não corrigidas): `ARCHITECTURE.md` §3 lista
3 papéis (são 5); PND-10 e `20261124111500` dizem que `concluida` "nunca existiu" mas ela existe no `CHECK` e nas
transições (auditoria 28/11 §7 item 8).

---

## 9. Equivalente no Bitrix24

| Bitrix24 | Substituto no Design V2 | Situação |
|---|---|---|
| SPA **ARTES - CRIAÇÃO** (EntityTypeId 1114) — pipeline 52 Coordenação (AGUARDANDO - FILA - CRIAÇÃO, FILA - CRIAÇÃO - LAYOUTS, PRIORIDADES - CRIAÇÃO - LAYOUT, EM CRIAÇÃO - LAYOUT, CORREÇÃO - LAYOUT, APROVAÇÃO - COORDENADOR, APROVADO - COORDENADOR, LAYOUT - ENVIADO - VENDEDOR, FINALIZADO - ARQUIVADO) e pipeline 56 Designer; robôs 522, 754, 764, 1734, 1786, 1716, 756 | Mockup Studio + (planejado) O.S. de criação com fila | **Não substituído** — só a ferramenta de criação existe |
| SPA 2284 mockup card por item do orçamento | (planejado DE-15) | Não existe |
| SPA **FECHAMENTO - O.S (ARTES)** (EntityTypeId 1118) — pipeline 54 (12 etapas, ver §7.1), 1268 Visão 360º, 1462 Histórico; funil 1998 cat 1460; robôs 1810, 3078, 1458 | `service_orders` + lista/dashboard de O.S. | **Parcial** — cadastro e PDF existem; filas, aprovação de Compras, envio de arquivo ao fornecedor não |
| SPA 2042 "Ficha Técnica Artes Fechamento" (vazia, não configurada) | — | Não migrar (plano 05 DE-24) |
| App VPS `fechamento-artes` (`artes.fechamentos`) + n8n "Artes - Fechamento Concluído → Bitrix24", "Artes - Notificar Bitrix24 Novo Pedido" (`/artes-novo-pedido`, sem auth), "Sincronizar Data Limite de Despacho", "Adicionar Tiragem" | Design V2 (DE-02/DE-16..18) | Ainda em uso; a desligar quando o Design receber o item do Champions |
| Trello (designação de designers), servidor `SERVIDOR-ULTRA → Artes → Enviar para Clientes - Aprovação` (arquivos aprovados), Heflo (BPMN) | DAM + fila (planejada) | DAM existe; fila não |

---

## 10. Fontes consultadas

Repositório (`~/projetos/Promo_Design_V2`, main `1246848a`):
- `AGENTS.md`, `README.md`, `ARCHITECTURE.md`, `docs/FEATURES.md`, `docs/prod-readiness.md`
- `docs/pendencias/PND-10-webhooks-erp.md`, `docs/pendencias/_auditoria-implementacao-2026-11-28.md`
- `src/App.tsx`; `src/features/service-orders/hooks/use-service-orders.ts`; `src/features/service-orders/pages/ServiceOrder.tsx`, `ServiceOrderList.tsx`; `src/features/mockup/pages/MockupEditor.tsx`; `src/features/mockup/components/MockupRightPanel.tsx`; `src/features/mockup/hooks/use-products.ts`; `src/lib/external-supabase-types.ts`; `src/features/integrations/*`; `src/features/organization/*`; `src/integrations/supabase/types.ts`; `src/features/catalog/hooks/use-catalog.ts`; `src/features/clients/pages/ClientsPage.tsx`
- `supabase/functions/*` (headers de todas), `integration-dispatcher/adapters/{fast_gravacoes,champions,supply}.ts`, `external-db-bridge/contract.ts`, `mockup-approval/index.ts`, `supabase/config.toml`
- `supabase/migrations/20261121095000_os_erp_webhooks.sql`, `20261121110000_approval_tokens.sql`, `20261124111500_integracao_os_so_fast_gravacoes.sql`, `20261125120000_integration_multi_destino.sql`, `20261127020000_mapa_tecnicas_editavel.sql`, `20261127193000_hardening_rls_filas_e_status_transitions.sql`, `20261203160000_os_integracao_so_fast_gravacoes.sql`, `20260421115646_*.sql`
- Cruzamento: `~/projetos/Promo_Champions_V2.1/supabase/functions/receive-design-sync/`, `~/projetos/Promo_Supply_V2/supabase/functions/receive-os-sync/`, `~/projetos/Promo_Gifts_V4/supabase/functions/` (generate-mockup, mockup-assistant)

Acervo:
- `~/Acervo-IA/sistemas/promo-design/LEIAME.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-05-Promo_Design_V2.md`, `claude-planos-15-Validacao_Simulacao.md`, `claude-planos-16-Sistemas_na_VPS.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`
- Artefato "Artes · Criação e Fechamento de O.S. — regras de negócio" (`~/Acervo-IA/artefatos-claude/Ti01/artifacts/23dd1737-…`): pasta vazia no acervo — **não lido**

Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Design\` (listado com `ps/design-ls.ps1`, `ps/design-ls2.ps1`; cópias em `ps/copias/design/`):
- `LEIA-ME.txt`
- `01 - Ideias e Requisitos\Processo - Criação - Arte\files\00_LEIA_PRIMEIRO.md`, `documentacao_processos_artes_completa.md` (BPMN de criação de propostas, aprovações e redesenho de logotipo; SLAs sugeridos)
- `01 - Ideias e Requisitos\Departamento - Artes\…\00 - Pipeline - Artes - Criação - Coordenação.xlsx`, `…Criação - Design.xlsx`, `Pipeline - Artes - Fechamento de Arquivos.xlsx`
- `02 - Planos e Análises\POPs_PROMO_BRINDES_Orcamentos_Artes.docx`, `MAPEAMENTO_COMPLETO_ORCAMENTOS_ARTES.md.pdf`, `WorkFlow - Artes - Fechamento - Ordem de Serviço.xlsx` (AGUARDANDO FECHAMENTO, FILA DIÁRIO, ARQUIVO FECHADO - O.S CRIADA, PENDÊNCIA - INCONSISTÊNCIA NA VENDA, PAUSADO A PEDIDO DO COMPRAS/GESTOR, PAUSADO A PEDIDO DO VENDEDOR, AGUARDANDO APROVAÇÃO)
- `03 - APIs e Integrações` (vazia); `Marketing\` = arquivo histórico de peças gráficas (banners, fontes, gabaritos de cartão, 2015–2025; sem documento de sistema); `90 - Código - Versões Antigas` (zips de promo-design, artful-mock-lab, Promo_Design_V2, Lovable original)
- Não abertos: `processo_criacao_artes.pdf`, `processos_artes.pdf` (32 MB), `Portal_Promo_Doc_BPMN.pdf`, `Automação - Orçamento - Artes*.xlsx`, BPMN `.bpmn`, imagens; `04 - Dados` e `_Credenciais` (proibidos)

NÃO VERIFICADO neste dossiê: estado atual do banco de produção (contagens de O.S./mockups/fila — só o que os docs de 24/11–03/12 registram); variáveis da Vercel (Sentry, `APP_BASE_URL`); se a equipe de Artes usa o app no dia a dia; conteúdo do artefato "regras de negócio" (pasta vazia); se o `fechamento-artes` da VPS segue ativo hoje.
