# Dossiê — Promo_Brindes_V1 (site público Promo Brindes)

Levantado em 06/12/2026, somente leitura. Repo `~/projetos/Promo_Brindes_V1`, `origin/main` = `4aebd427` (2026-12-06).

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Site Promo Brindes (vitrine pública B2B de catálogo + pedido de orçamento) | `README.md:24` |
| Repo / versão | `adm01-debug/Promo_Brindes_V1` — V1 é a versão definitiva e única em produção do site público | `AGENTS.md` (Stack), acervo `sistemas/promo-brindes-site/LEIAME.md` |
| Último commit main | `4aebd427` 2026-12-06 | `git log -1 origin/main` |
| Produção | https://promo-brindes-v1.vercel.app (Vercel `juca1/promo-brindes-v1`). Sem domínio comercial próprio confirmado | `AGENTS.md` (Stack); **domínio final NÃO VERIFICADO** |
| Stack | React 19 + Vite + TypeScript; backend = funções serverless Vercel `api/*.ts`; **não há Supabase Edge Function** | `AGENTS.md`, `docs/agentes/mapa-repo.md:25` |
| Supabase (catálogo, só leitura) | `doufsxqlfjyuvxuezpln` — banco do **Promo_Gifts_V4**; lido pelas views `v_site_products_public` / `v_products_public` | `docs/agentes/banco.md:7-12` |
| Supabase (do site) | `xlzmclcjdncjfdrjxclt` — leads, orçamentos, área do cliente, fila de notificação (schemas `public` + `site_private`) | `docs/agentes/banco.md:7-12` |
| Departamento dono | Comercial (recebe os pedidos de orçamento) / Marketing (vitrine, SEO, conteúdo). Servidor: "DEPARTAMENTO QUE ATENDE: (a preencher)" | `\\192.168.1.200\Gestão\40 - SISTEMAS\Site Promo Brindes (Porto)\LEIA-ME.txt` |
| Quem usa | Visitante/comprador B2B (público); cliente cadastrado (Área do Cliente); operador comercial (back-office `/admin/*`, allowlist `commercial_operators`) | §5 |

## 2. Papel no ecossistema e fronteiras

O site é a **porta de entrada web** da Promo Brindes: o visitante pesquisa o catálogo (o mesmo catálogo do Promo Gifts V4, lido em tempo real e só leitura), monta uma **seleção** de produtos (com quantidade, cor, kits e prioridade principal/alternativa), preenche um **briefing** (empresa, contato, prazo, campanha, arquivos de referência) e envia. O pedido de orçamento ganha **protocolo**, fica gravado no banco próprio do site e o time comercial é avisado (hoje por **e-mail** para `adm01@promobrindes.com.br`). O comercial pode responder **dentro do próprio site** (back-office `/admin/orcamentos`: mudar estágio, publicar proposta em PDF, responder pedido de ajuste) e o cliente acompanha em **Área do Cliente** (`/minha-conta`).

**Não é responsabilidade dele (fronteiras):** não mostra preço, não cobra, não cria pedido/venda (`README.md:24`, `docs/agentes/regras-dominio.md` "O que o site é"); não escreve no catálogo nem no Promo Gifts (`docs/agentes/banco.md:13`); não cadastra cliente no SINGU/Champions; não cria orçamento no Promo Gifts; não envia nada ao Bitrix24. **Não existe integração de código com Promo Champions, Promo Gifts (escrita), SINGU, Promo Lux, Zapp Web, Bitrix24 ou n8n** — busca por `bitrix|champions|singu|zapp|evolution|n8n` em `api/ src/ shared/` não achou chamada a esses sistemas (só textos/comentários). A passagem do lead para o processo interno é **manual** (o vendedor lê o e-mail/back-office e recria no sistema interno).

## 3. Funcionalidades

### 3.1 Rotas do app (todas) — `src/App.tsx:135-156`; cada rota tem shell SSR/SEO em `vercel.json` (rewrites para `/api/site-page?page=…`)

| Rota | Tela | O que faz / ações | Status |
|---|---|---|---|
| `/` | Home | Busca com autocompletar (`SearchAutocomplete`), "Campaign Finder" (descobrir por ocasião/campanha), vitrines de produtos, formulário de conversa (`ConversationForm`) | [REAL] `src/pages/HomePage.tsx` |
| `/catalogo` | Catálogo | Busca por nome/SKU (`sku.ilike`, `src/lib/catalog.ts:305`), painel de filtros (`CatalogFilterPanel`), comparação de produtos (`CatalogComparisonTray`), paginação, retorno preservando filtros (`src/lib/catalogReturn.ts`) | [REAL] |
| `/catalogos` | Biblioteca de catálogos/coleções | Coleções editoriais compartilháveis (`?colecao=`), dados em `src/lib/catalogLibrary` | [REAL] `src/pages/CatalogsPage.tsx:195` |
| `/montar-kit` | Montar kit | Monta kit (N kits × itens por kit), entra na seleção como grupo de kit | [REAL] `src/lib/kitBuilder.ts`; persistência de kit no banco: migrations `20260922160000_preserve_kit_composition.sql` e seguintes |
| `/datas-comemorativas` | Calendário de datas comemorativas | Datas por ano, favoritos de ocasião (logado), leva a briefing de campanha | [REAL] `src/lib/commemorativeDates.ts`, `customer_occasion_favorites` (migration `20260923130000`) |
| `/produto/:identifier` | Ficha do produto | Galeria, descrição, limites (quantidade mínima), aplicações, produtos relacionados (`catalogRanking`), "Adicionar à seleção" com quantidade/cor | [REAL] `src/pages/ProductPage.tsx`; SSR em `api/product-page.ts` |
| `/orcamento` | Seleção + briefing ("carrinho de orçamento") | Revisar itens (qtd ≥ mínimo, cor, prioridade principal/alternativa), briefing (contato, empresa, cidade, prazo, campanha, observações, anexos de referência), aceite de privacidade, opt-in de cópia por WhatsApp; botão **Enviar** → `POST /api/quote-requests`; alternativa "enviar por e-mail" (mailto) | [REAL] `src/pages/QuotePage.tsx`, `src/lib/quoteRequest.ts:25-49` |
| `/orcamento/enviado/:protocol` | Confirmação | Mostra protocolo e próximos passos | [REAL] |
| `/selecoes/compartilhada` | Seleção compartilhada | Abre seleção por link revogável/expirável (`api/shared-selections.ts`) | [REAL]; flag `VITE_PERSISTENT_SHARED_SELECTIONS_ENABLED` presente em produção (vercel env ls) |
| `/ideias/:topic` | Landing de ideia/segmento | Página editorial por tema com produtos | [REAL] `src/lib/ideaLandings.ts` |
| `/sobre` | Sobre | Institucional | [REAL] |
| `/contato` | Contato | Formulário de contato → `POST /api/contact-requests` (ou mailto) | [REAL] `src/lib/contactRequest.ts` |
| `/privacidade` | Política de privacidade (LGPD) | Aviso versionado (`shared/privacyNotice`) | [REAL] |
| `/entrar` | Login Área do Cliente | Código por e-mail (OTP), senha, cadastro, "esqueci a senha" (Supabase Auth do banco do site) | [REAL] `src/pages/CustomerLoginPage.tsx:87-127` |
| `/auth/confirm` | Confirmação de link | Valida link e vincula histórico (`claim_my_quote_requests`) | [REAL] |
| `/definir-senha` | Definir senha | — | [REAL] |
| `/minha-conta` | Meus orçamentos | Lista orçamentos, seleções salvas (arquivar/excluir), favoritos de ocasião, direitos LGPD (exportar, corrigir, excluir meus dados) | [REAL] `src/lib/customerAccount.ts`, `customerSelections.ts` |
| `/minha-conta/orcamentos/:id` | Detalhe do orçamento | Linha do tempo de status, proposta publicada (PDF via `api/customer-proposals.ts`), **pedir ajuste**, repetir seleção, anexos | [REAL] `src/pages/CustomerQuotePage.tsx`; ajuste depende de `VITE_CUSTOMER_ADJUSTMENTS_ENABLED` (presente em produção) |
| `/admin/orcamentos` | Back-office "Fila de orçamentos" | Fila por estágio com busca e paginação; detalhe: **Estágio do atendimento** (mudar status), Itens solicitados, **Publicar proposta** (PDF no Storage), **Ajustes pedidos pelo cliente → Registrar resposta**, Linha do tempo, Auditoria; painel da fila de notificações (**Reprocessar**, **Cortar backlog**) | [REAL] `src/pages/BackofficePage.tsx:114-609`, RPCs em `src/lib/commercialBackoffice.ts`; acesso só a quem está em `site_private.commercial_operators` |
| `/admin/contatos` | Back-office "Contatos do site" | Lista e muda estágio de mensagens de contato | [REAL] `src/pages/ContactBackofficePage.tsx`, migration `20261201120719_add_contact_backoffice_rpcs.sql` |
| `*` | 404 | — | [REAL] |

### 3.2 Funções serverless (`api/*.ts`) — não há Supabase Edge Functions

| Função | O que faz | Agenda (vercel.json) |
|---|---|---|
| `quote-requests` | Recebe o pedido de orçamento (validação, rate limit, idempotência por `client_request_id`, consentimento), grava em `site_private.quote_requests/quote_items`, enfileira notificações | — |
| `contact-requests` | Recebe mensagem de contato (mesma regra em `api/_lib/leadHandler.ts`) | — |
| `notifications` | Consome a fila `notification_deliveries` (lote 10, 5 tentativas, lease 10 min): e-mail de confirmação ao cliente (Resend) e WhatsApp (Cloud API Meta) | a cada 15 min |
| `commercial-alerts` | Entrega o **alerta ao time comercial** de cada orçamento/contato/ajuste: webhook `COMMERCIAL_TEAM_WEBHOOK_URL` se existir, senão e-mail (Resend) para `COMMERCIAL_TEAM_ALERT_EMAIL` (padrão `adm01@promobrindes.com.br`) | a cada 5 min |
| `notification-events-resend` | Webhook de entrega/devolução do Resend (assinatura Svix) | — |
| `notification-events-whatsapp` | Webhook de status da Meta (X-Hub-Signature-256) | — |
| `customer-proposals` | Entrega ao cliente o PDF de proposta publicado pelo comercial (URL assinada do Storage) | — |
| `briefing-assets` | Upload/validação de arquivos de referência do briefing (assinatura de arquivo, sem PDF) | — |
| `shared-selections` | Cria/abre/revoga seleção compartilhada | — |
| `product-page`, `site-page`, `not-found` | Shell HTML com SEO/metadados por rota | — |
| `sitemap` | `sitemap.xml` a partir do catálogo canônico | — |
| `retention` | Apaga dados vencidos (retenção 24 meses, inclusive Storage) | diário 03:00 UTC |
| `cron-watchdog` | Alerta quando algum cron atrasa/falha | a cada 30 min |
| `health` | Verifica se o deploy aponta para o banco certo | — |

Evidência: `vercel.json:7-30`, `docs/agentes/regras-dominio.md`, `api/_lib/commercialTeamAlerts.ts:1-40`.

### 3.3 Tabelas principais (banco do site `xlzmclcjdncjfdrjxclt`, schema `site_private`)

- `quote_requests` — pedido de orçamento: `status`, `contact_name`, `company`, `email`, `phone`, `city`, `desired_deadline`, `notes`, `page_url`, `source='site-promo-brindes'`, `request_metadata` (campanha/briefing), `retention_until` (24 meses), `customer_user_id` (`migrations/20260908230000_create_site_lead_storage.sql:11-30`).
- `quote_items` — itens: `source_product_id` (id do produto no catálogo Gifts), `product_slug`, `product_name_snapshot`, `sku_snapshot`, `quantity`, `minimum_quantity_snapshot`, cor, grupo de decisão, kit (`:32-49` + migrations de kit).
- `contact_requests`, `consent_receipts` (LGPD), `notification_deliveries` (outbox), `notification_provider_events`, `rate_limit_buckets`.
- `customer_profiles`, `quote_request_events` (linha do tempo), `proposal_documents` (PDF da proposta), `quote_adjustment_requests` (ajustes pedidos pelo cliente), `customer_selections`, `shared_selections`, `customer_briefing_assets`, `customer_occasion_favorites`.
- `commercial_operators` (allowlist do back-office), `commercial_audit_log`, `admin_audit_log`, `pii_read_audit_log`, `subject_right_requests`, `erased_customer_identities`, `cron_heartbeats`, `status_transitions`.

Catálogo: lido das views `v_site_products_public` (principal) e `v_products_public` (reserva) no projeto do Gifts (`docs/agentes/banco.md:22-30`, `api/sitemap.ts`).

## 4. Ciclo de vida / estados

**Pedido de orçamento (`quote_requests.status`)** — máquina de estados por trigger (`migrations/20260916100000_…state_machine.sql:104-125`):

`new` (enviado pelo site) → `triaged` (triado) → `in_progress` (em atendimento) → `quoted` (proposta enviada) → `closed`. Também `new/triaged/in_progress → spam|closed`; `quoted → in_progress` (renegociação). `closed` e `spam` são terminais. Quem muda: operador comercial no back-office (`update_site_quote_status`), com auditoria em `commercial_audit_log`.

**Contato (`contact_requests.status`)**: `new → triaged → in_progress → closed`, ou `spam`.

**Notificação (`notification_deliveries.status`)**: `pending → processing → sent | failed → (retentativa) | cancelled`; após 5 tentativas = esgotado (`migrations/20260916110000_…lease_and_backoff.sql:50`).

**Proposta**: comercial publica PDF (`publish_site_quote_proposal`, exige objeto no Storage — migration `20261201113132`) → cliente vê em `/minha-conta/orcamentos/:id` → cliente pode **pedir ajuste** (`request_my_quote_adjustment`) → comercial **registra resposta** (`reply_site_quote_adjustment`). Aceite/aprovação formal da proposta pelo site: **não existe** (o site não cria pedido).

## 5. Perfis e permissões

- **Visitante anônimo**: navega, monta seleção (armazenada no navegador), envia orçamento/contato (rate limit no banco).
- **Cliente autenticado** (Supabase Auth do banco do site): vê só os próprios orçamentos (RLS + RPCs `get_my_*`), seleções, favoritos, direitos LGPD.
- **Operador comercial**: usuário presente e ativo em `site_private.commercial_operators`; só `service_role` cadastra (`migrations/20261122030000_add_commercial_backoffice_rpcs.sql:35-50`). Não há papéis distintos (vendedor × gestor) — **allowlist única**.

## 6. Integrações

### Entradas
| De | O quê | Meio | Status |
|---|---|---|---|
| Promo Gifts V4 (Supabase `doufsxqlfjyuvxuezpln`) | Catálogo de produtos (nome, SKU, imagens, cores, mínimo, categorias); sem preço/custo | Leitura direta com chave publishable nas views públicas; contrato vigiado diariamente (`catalog-contract.yml`) | [REAL] `docs/agentes/banco.md:22-30` |
| Visitante | Pedido de orçamento, contato, anexos | `POST /api/quote-requests`, `/api/contact-requests`, `/api/briefing-assets` | [REAL] |
| Resend / Meta | Eventos de entrega das mensagens | Webhooks assinados | [REAL no código]; WhatsApp sem credencial em produção (ver abaixo) |

### Saídas
| Para | O quê | Meio | Status |
|---|---|---|---|
| Time comercial | Alerta de novo orçamento/contato/ajuste | E-mail via Resend para `adm01@promobrindes.com.br` (padrão); webhook HTTPS opcional | [REAL por e-mail]: produção tem `RESEND_API_KEY` e `SITE_EMAIL_FROM` e **não** tem `COMMERCIAL_TEAM_WEBHOOK_URL` nem `COMMERCIAL_TEAM_ALERT_EMAIL` (`vercel env ls production`, 06/12/2026) → cai no e-mail padrão `api/_lib/commercialTeamAlerts.ts:22-32` |
| Cliente | Confirmação de recebimento com protocolo | E-mail (Resend) | [REAL] |
| Cliente | Cópia por WhatsApp (template `confirmacao_orcamento_promo_brindes`) | WhatsApp Cloud API oficial da Meta (**não** Evolution/Zapp) | [PARCIAL] código pronto; `WHATSAPP_*` **ausentes** em produção (vercel env ls) → canal desligado |
| Cliente | Link WhatsApp/telefone de atendimento | `wa.me` com número comercial | [REAL] `src/components/Layout.tsx:194,288` |
| Promo Champions / SINGU / Promo Gifts / Zapp / Bitrix24 | — | — | **Inexistente** (nenhum código). O lead não vira cliente/orçamento nos sistemas internos automaticamente |
| Vercel Analytics / Speed Insights | Funil (`trackFunnelEvent`) | SDK | [REAL] `src/App.tsx:2-3` |

## 7. Linha do tempo dentro do processo da empresa

1. **Descoberta (Marketing/visitante)** — cliente chega por busca/anúncio/link, navega catálogo, datas comemorativas, ideias, kits.
2. **Seleção + briefing (visitante)** — monta seleção em `/orcamento`, preenche briefing, envia. Gatilho: botão Enviar → protocolo.
3. **Registro e aviso (sistema)** — grava em `quote_requests` (`new`); e-mail de confirmação ao cliente; e-mail de alerta para `adm01@promobrindes.com.br` (cron 5 min).
4. **Triagem comercial (Comercial/vendedor)** — abre `/admin/orcamentos`, muda para `triaged`/`in_progress`. **Daqui em diante, o orçamento real é feito fora do site** — no fluxo aprovado, no Promo Gifts V4 (gerar orçamento) e Champions (dono do pedido); hoje esta passagem é **manual** (redigitar).
5. **Proposta (Comercial)** — opcional: publica PDF da proposta no site (`quoted`) para o cliente ver na Área do Cliente; cliente pode pedir ajuste; comercial responde.
6. **Saída** — `closed` (ganho ou perdido, sem distinção) ou `spam`. A aprovação do orçamento, análise de crédito, pedido e OS seguem nos sistemas internos (Champions/Finance/Design), sem retorno de status ao site.

## 8. Planejado e não feito / lacunas

- **Ponte lead → sistemas internos inexistente**: nada cria empresa/contato no SINGU, oportunidade no Champions ou orçamento no Gifts. O webhook comercial (`COMMERCIAL_TEAM_WEBHOOK_URL`) é o ponto previsto para isso, mas não está configurado.
- **Status do site não volta dos sistemas internos**: se o pedido avança no Champions, a Área do Cliente não sabe (estados param em `quoted`/`closed`). Conflito potencial: Champions (dono do pedido) × back-office do site (que tem fila, estágio e proposta próprios).
- **Distinção ganho/perdido**: `closed` único; sem motivo de perda.
- **WhatsApp**: implementado via Meta Cloud API, não via Zapp Web V2/Evolution (fora do padrão do ecossistema), e desligado em produção.
- **Requisitos antigos do servidor ("Projeto Promo Portal", 2023-2024)**: previam um portal completo — CMS de produtos, carrinho por pedido com desconto e cálculo de preço (produto + gravação + margem), cadastro de clientes PF/PJ, proposta em PDF por e-mail/WhatsApp, prazo de entrega, faturamento/pagamento, tarefas de Compras, Gravação, Artes (fechamento de arquivo e aprovação), Logística e Expedição (`\\192.168.1.200\Gestão\40 - SISTEMAS\Site Promo Brindes (Porto)\01 - Ideias e Requisitos\Requisitos Portal\Req.txt` e `Descrição requisitos.txt`). Esse escopo **não** é do site atual — foi distribuído entre Gifts, Champions, Supply, Design etc. O site só cumpre: busca/filtro, variações de cor, quantidade mínima, kits, páginas por segmento, SEO/sitemap, proposta compartilhada (PDF publicado), notificação de orçamento por e-mail.
- **Versão WordPress/Porto** (`~/projetos/promo-site-porto`, set/2026): foi a primeira tentativa (WordPress + WooCommerce + tema Porto, espelho do catálogo Gold) — acervo `conversas/codex-local/WSL/2026-09/2026-09-08_adaptar-porto-para-vitrine-de-brind_dce8626b.md:74,607`. Hoje a pasta local tem só diretórios vazios de montagem Docker (0 arquivos). O LEIA-ME do servidor ainda aponta para ela como "código vivo" — **desatualizado**; o código vivo é `Promo_Brindes_V1`.
- Domínio comercial definitivo (promobrindes.com.br?) — **NÃO VERIFICADO**.

## 9. Equivalente no Bitrix24

Sem integração. Pelo processo antigo, lead de site entraria como **Lead/Negócio do funil Comercial (orçamento)** no Bitrix24 — **NÃO VERIFICADO** (nenhuma referência no código nem nos docs do repo). O back-office `/admin/orcamentos` cumpre hoje, isoladamente, o papel de "caixa de entrada de leads do site".

## 10. Fontes consultadas

- `~/projetos/Promo_Brindes_V1/`: `AGENTS.md`, `README.md`, `PENDENCIAS.md`, `docs/agentes/mapa-repo.md`, `docs/agentes/regras-dominio.md`, `docs/agentes/banco.md`, `src/App.tsx`, `src/pages/*.tsx`, `src/lib/quoteRequest.ts`, `src/lib/catalog.ts`, `src/lib/commercialBackoffice.ts`, `src/lib/customerAccount.ts`, `src/components/Layout.tsx`, `ConversationForm.tsx`, `api/*.ts`, `api/_lib/commercialTeamAlerts.ts`, `vercel.json`, `.env.example` (só nomes de variáveis), `site-supabase/supabase/migrations/*.sql`.
- `vercel env ls production --scope juca1` (só nomes de variáveis, 06/12/2026).
- `~/projetos/_docs/Promo_Brindes_V1/MAPA-INTEGRACAO.md`.
- Acervo: `~/Acervo-IA/sistemas/promo-brindes-site/LEIAME.md`, `memorias-claude/Adm01/areas/promo-brindes-v1.md`, conversa Codex 2026-09-08 (Porto).
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Site Promo Brindes (Porto)\` — `LEIA-ME.txt`, `01 - Ideias e Requisitos\Requisitos Portal\Req.txt`, `Descrição requisitos.txt`; `02 - Planos e Análises` e `03 - APIs e Integrações` vazias; `90 - Código - Versões Antigas\Temas` (zips Porto 7.8.3 e Metronic). Não lidos: vídeos `.mkv` de análise (2023), `Passo a Passo do Pedido no Site.xlsx`, `Ordem-de-Servico 01.docx`, `Fast Gravações - Processos.xlsx`, BPMN `Comercial - Orçamento à cotação.bpmn` (cópia falhou/fora do foco).
