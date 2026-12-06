# Dossiê — Promo Lux V2 ("LUX IA")

> Somente leitura. Levantado em 06/12/2026 a partir do repositório (main), docs do repo, acervo de IA e
> servidor de arquivos. Estado de produção (contagem de linhas, crons ativos) vem dos documentos de medição
> do próprio repo; **nenhuma consulta ao banco foi feita nesta análise**.
> Legenda: **[REAL]** implementado e ligado · **[PARCIAL]** existe mas incompleto/sem tráfego/sem integração ·
> **[PLANEJADO]** só em plano/doc/conversa.

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | Promo Lux V2 — no app aparece como **LUX IA** ("Sistema de Prospecção B2B Inteligente") | `README.md:1-3` |
| Repositório definitivo | `adm01-debug/Promo_Lux_V2` (público) — clone `~/projetos/Promo_Lux_V2` | `AGENTS.md` §Fluxo Git |
| Versões antigas | `lux-ia-insight-engine` (03/2026), `lux-ai-company-finder` (05/2026, bundle Lovable morto) | `~/Acervo-IA/sistemas/promo-lux/LEIAME.md` §Versões; `AGENTS.md` §Serviços |
| Último commit da main | `8713c4d9a` · 2026-12-06 | `git log -1 origin/main` |
| Produção | `https://promo-lux-v2.vercel.app` (Vercel `juca1/promo-lux-v2`, merge na main = deploy) | `README.md` §Deploy; `AGENTS.md` §Serviços |
| Supabase | `pttzwlbidamibjssqiqb` ("Promo Lux - V2") | `AGENTS.md` §Banco; `supabase/config.toml:1` |
| Porte | 544 arquivos TS/TSX em `src/` (70,7 mil linhas), 59–63 edge functions, 96 tabelas com RLS, ~281 migrations (362 arquivos hoje), 30–48 crons | `docs/ESTADO_ATUAL.md` §1; `inventario/estado/edges.json` (total 63); `inventario/estado/crons.json` (48 ativos declarados) |
| Departamento dono | **Comercial — coordenador comercial + time de inteligência comercial** (decisão RN-27). Servidor diz "(a preencher)" | plano `claude-planos-11` linha LX-01; `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Lux\LEIA-ME.txt` |
| Quem usa | Coordenador comercial e analistas de inteligência comercial (SDR no app: papel `sdr`). **Vendedor não acessa o Lux** (RN-27) | idem LX-01 |

## 2. Papel no ecossistema e fronteiras

**Papel.** O Lux é a fábrica de **base de empresas com perfil ideal (ICP)** da Promo Brindes. Ele raspa
empresas no Google Maps (e, em menor grau, sites, Instagram), enriquece com dados da Receita (CNPJá),
dá uma nota de aderência ao perfil ideal ("IPC Score", 0–100) e descobre os **decisores** (stakeholders)
de cada empresa via Lusha/Apollo/LeadContact (módulo "Oráculo"). Pela arquitetura aprovada, o Lux não
vende: **o que ele produz deve entrar no SINGU como empresa `NAO_ATIVADO` marcada como ICP e cair no
rodízio de carteira**, de onde o vendedor recebe a empresa; o vendedor, dentro do SINGU, só usa a busca de
stakeholders do Lux exposta por API (com cota) — plano LX-01 (`claude-planos-11-Singu_V2_e_Promo_Lux_V2.md` §11).

**Na prática hoje** o Lux é um app isolado: o único caminho de saída de lead que existe no código é o
**Oráculo → Bitrix24** (SPA 1328 "Stakeholders", funil 284), além de webhooks genéricos, API REST pública e
um sync HubSpot. **Não há nenhuma integração com SINGU nem com o Promo Champions** (grep de `singu|champions`
em `src/` e `supabase/functions/` só encontra testes e um tratador de erro: `src/lib/orgErrorHandler.ts`).

**NÃO é responsabilidade do Lux** (plano §0 "Papel"): orçamento (Gifts), pedido e cadência de follow-up
(Champions/Sales Machine), crédito (Finance), fornecedor (Supply), transportadora (Loggi), conversa
WhatsApp/e-mail com cliente (ZAPP). Cadastro mestre de empresa-cliente é do **SINGU** (D34) — o Lux alimenta.

**Conflitos de fronteira visíveis no código:**
- O Lux tem um **"Pipeline (Deals)"** de vendas próprio (Lead → Qualificado → Proposta → Negociação →
  Ganho/Perdido) — sobrepõe o funil do Champions (dono do pedido). 6 negócios em produção (`docs/auditoria-planejado/00-RESUMO.md:188`).
- O Lux tem **Campanhas de e-mail outbound** próprias (Gmail/Outlook OAuth, sequência, tracking,
  A/B) — sobrepõe o Sales Machine (cadência, decisão D21 de portar para o Champions) e o ZAPP (envio).
- O Lux grava contatos direto no **Bitrix24**, que o dono decidiu aposentar (memória `ecossistema-sistemas.md`).

## 3. Funcionalidades exaustivas

O app é uma SPA de uma página principal (`/`) que troca de "view" pelo parâmetro `?view=` (registro em
`src/lib/viewRegistry.ts:9-33`; menu em `src/components/lux/layout/nav-items.ts:78-102`).

### 3.1 Rotas de URL (`src/App.tsx:180-283`)

| Rota | O que é | Status |
|---|---|---|
| `/login` | Login e-mail/senha | [REAL] |
| `/.lovable/oauth/consent` | Consentimento OAuth do Lovable (herança) | [PARCIAL] |
| `/reset-password` | Redefinir senha | [REAL] |
| `/invite/:token` | Aceitar convite para um workspace (organização) | [REAL] |
| `/` | Shell principal com as views abaixo | [REAL] |
| `/monitoring` | Status do sistema (filas, crons, DLQ, trilha de auditoria — `Monitoring.tsx:635`) | [REAL] |
| `/settings/cnpj` | Configuração do enriquecimento CNPJá | [REAL] (worker sem tráfego, ver §6) |
| `/admin/companies` | Admin: lista empresas de todas as orgs (exige papel admin) | [REAL] — achado de vazamento entre orgs aberto (`08-reverificacao-2026-12-05.md:31`) |
| `/survey/:token` | Pesquisa pública (NPS/feedback) | [PARCIAL] NÃO VERIFICADO o uso |
| `/status` | Página pública de status | [REAL] |
| `/privacidade` | Política de privacidade (LGPD) | [REAL] |
| `/lusha` | Atalho → `/?view=lusha` | [REAL] |
| `*` | 404 | [REAL] |

### 3.2 Views do menu (seções como aparecem na barra lateral)

| Seção | Item do menu (view) | O que faz / botões | Status |
|---|---|---|---|
| Principal | **Dashboard** (`dashboard`) | KPIs (empresas, qualificadas, conversão), desempenho semanal, feed de atividades, ações rápidas (nova raspagem, novo workflow, abrir IA), funil de enriquecimento | [REAL] (`docs/FUNCIONALIDADES.md` §2.1) |
| Principal | **Analytics** | Abas Conversão e Enriquecimento; export PDF; relatórios agendados por e-mail (`send-scheduled-reports`) | [REAL] |
| Prospecção | **Configurar IPC** (`icp`) | Define o perfil ideal: setores, locais, faixa de funcionários, faturamento, presença online e **peso de cada critério** (sliders); várias configurações, uma ativa | [REAL] (`ICPConfigView`; regra em §4.3) |
| Prospecção | **Empresas** (`companies`) | Tabela com filtro (setor, local, score, enriquecida, favorita), busca, criar/editar/apagar (lixeira), detalhe em modal (horários, avaliações do Google), **Exportar CSV**, favoritar, atualização em tempo real | [REAL] |
| Prospecção | **Sinais de Intenção** (`intent`) | Sinais por empresa (visita, download, abertura de e-mail, adoção de tecnologia), força baixa/média/alta | [PARCIAL] — só `technographics-detect` grava sinais; tabela sem fonte contínua |
| Prospecção | **Stakeholders** (`stakeholders`) | Decisores por empresa (cargo, departamento, senioridade, e-mail, telefone, LinkedIn, confiança, tags) | [PARCIAL] — criar/editar stakeholder não existe no front (`00-RESUMO.md` item 51: "0 insert/update em src/") |
| Prospecção | **Oráculo** (`lusha`) | Busca de decisores: digita empresa + departamentos → busca na Lusha (painel por cookie) e Apollo → lista contatos → **Revelar / Enriquecer todos** (LeadContact: e-mail/telefone) → **Enviar ao Bitrix** | [PARCIAL] — fluxo inteiro existe; atrás da flag `oracle_v2`; `lusha_contacts` = 12 linhas, nenhum push ao Bitrix comprovado (`docs/estado/04-integracoes.md` §4 item 12) |
| Vendas | **Pipeline (Deals)** (`deals`) | Kanban de negócios arrastável; etapas configuráveis; motivo de perda obrigatório; não reabre negócio fechado (`src/lib/deal-stages.ts`); tarefas e atividades por negócio (`DealTasksPanel`, `DealDetailDrawer`) | [REAL] mas fora do papel (ver §2) |
| Automação | **Workflows** | Pipelines raspar → enriquecer → pontuar → notificar; histórico de execuções; motor `workflow-engine` | [REAL] (deploy do `workflow-engine` com erro 500 interno do Supabase — `ESTADO_ATUAL.md` §R4) |
| Automação | **Google Maps** (`gmaps`) | Cria job de raspagem (termo, local, limite), acompanha status, cancela | [REAL] — cron com ~25 mil execuções, mas `scrape_results` = 0 (resultado bruto não é guardado) |
| Automação | **Resultados Raspagem** | Lista o que a raspagem trouxe; exporta CSV por job (`export-scrape-job`) | [PARCIAL] |
| Automação | **Mapa de Empresas** (`map`) | Mapa (Leaflet) com marcadores por score, cluster, filtro por raio | [REAL] |
| Automação | **Campanhas** | Sequência de e-mails multi-etapa, destinatários, A/B com vencedor estatístico, métricas (enviados/abertos/respondidos/reuniões), envio pelo Gmail/Outlook do usuário | [PARCIAL] — `email_accounts` = 0: nunca houve caixa conectada, logo nenhum envio real (`docs/estado/04-integracoes.md` §3 itens 5–6) |
| Automação | **Lista de Supressão** | E-mails que não podem receber (descadastro, bounce) | [REAL] |
| Automação | **Agente IA** | Chat (Gemini 2.5 Flash via Lovable AI Gateway) com contexto do banco | [PARCIAL] — `agent_chat_messages` = 0 |
| Automação | **Automações (Tempo Real)** | Painel ao vivo das filas/automações | [REAL] |
| Sistema | **Workspaces** (`organizations`) | Organizações (multi-tenant), membros, convites | [REAL] |
| Sistema | **API & Webhooks** (`integrations`) | Chaves da API pública, webhooks de saída, HubSpot, proxies | [REAL] código / [PARCIAL] uso (`api_keys` = 0; 1 webhook, 63 entregas) |
| Sistema | **Violações de Org** | Alertas de tentativa de acesso entre organizações (admin) | [REAL] |
| Sistema | **RLS Discovery** | Diagnóstico de políticas de acesso | [REAL] |
| Sistema | **Status do Sistema** (`monitoring`) | Saúde de filas, SLA, circuit breakers | [REAL] |
| Sistema | **Configurações** | Perfil, tema, preferências de notificação, tour | [REAL] |
| Sistema | **Lixeira** | Restaurar registros apagados (expurgo em 30 dias) | [REAL] |

### 3.3 Edge functions (`supabase/functions/*`, 63 no inventário — `inventario/estado/edges.json`)

Captação e enriquecimento:
- `gmaps-proxy` — cria/consulta/cancela job no raspador Google Maps (`gmaps.atomicabr.com.br`, provedor Omkar) e salva empresas com IPC Score.
- `gmaps-places-search` — alternativa via Google Places API oficial; **desligada** (flag `use_places_api_new = false`).
- `scrape-queue-worker` — consome a fila de raspagem com circuit breaker.
- `web-scrape-enqueue` / `web-scrape-worker` / `web-scrape-status` / `web-scrape-extract` — raspa uma URL (site da empresa) e extrai campos com IA (Gemini, saída estruturada).
- `web-dlq-replay` — reprocessa falhas do motor web.
- `cnpj-enrich` — enriquece empresa pelo CNPJ na CNPJá (valida dígitos); `cnpj-enrich-worker` — fila a cada 2 min; `cnpj-settings-status` — status da chave/limite.
- `technographics-detect` — lê o HTML do site e registra tecnologias usadas como sinal de intenção.
- `instagram-enqueue` / `instagram-worker` / `instagram-worker-health` / `instagram-dlq-replay` / `instagram-connection-status` — coleta de Instagram (HikerAPI/BrightData/Apify); cron ativo, fila vazia.
- `lusha-search` / `lusha-reveal` / `lusha-decision-makers` / `lusha-cookie-health` — Lusha (API e painel por cookie), cota diária por usuário.
- `oracle-cookies-preflight` / `oracle-search-decisors` / `oracle-enrich-contact` / `oracle-push-bitrix` — Oráculo v2 (substitui o fluxo n8n: Lusha painel + LeadContact + Bitrix24) (`docs/ORACLE_V2.md`).
- `vault-cookie-health` — saúde dos cookies guardados no cofre self-hosted (`supabase.atomicabr.com.br`).

Qualificação e IA:
- `lead-score-ai` — nota de stakeholder com Gemini (achado: lê colunas inexistentes, ignora sinais e deals — `08-reverificacao-2026-12-05.md:39`).
- `conversation-intel` — sentimento/objeções de textos de venda (achado: lê `deals.company_name` inexistente → 404).
- `ai-agent` — chat do Agente IA.

Campanhas e e-mail:
- `campaign-enqueue-recipients` — coloca contatos elegíveis da campanha na fila.
- `campaign-dispatch` — motor de envio (Gmail/Outlook), cron a cada 10 min.
- `email-oauth-connect` / `-callback` / `-disconnect` — conectar caixa Gmail/Outlook.
- `email-poll-replies` — busca respostas a cada 5 min.
- `email-verify` — valida e-mail (formato, MX, descartável, conta de função).
- `deliverability-check` — SPF/DKIM/DMARC do domínio remetente.
- `track-open` / `track-click` — pixel de abertura e redirecionamento de clique.

Integrações de saída:
- `webhook-dispatcher` — entrega webhooks assinados (HMAC) com retry.
- `public-api` — API REST com `X-API-Key` (`/me`, `/companies`, `/deals`, `/stakeholders`, `/events`).
- `hubspot-sync` — envia empresas (não deals, apesar do cabeçalho) ao HubSpot (`00-RESUMO.md:117`).
- `scim` — provisionamento de usuários SCIM 2.0.
- `mcp`, `mcp-query` — servidores MCP para agentes de IA (gerado pelo Lovable / SQL somente leitura).

Operação e segurança: `admin-list-companies`, `auth-rate-limit`, `health`, `error-report`,
`system-recovery-status`, `pg-net-watchdog`, `circuit-breaker-alerts`, `dlq-alerts`, `reaper-alerts`,
`sla-alerts`, `sla-auto-tune`, `retry-policy-tuner`, `org-violation-alerts`, `purge-soft-deleted`,
`prune-job-exports`, `send-scheduled-reports`, `qa-ingest-run`, `rls-tests`.

### 3.4 Tabelas principais (de `src/integrations/supabase/types.ts`)

| Tabela | Para quê | Campos-chave |
|---|---|---|
| `companies` | Empresa prospectada | `name`, `cnpj`, `sector`, `location`, `phone`, `email`, `website`, `instagram_url`, `linkedin_url`, `rating`, `review_count`, `employees`, `revenue`, `ipc_score`, `enriched`, `source`, `place_id`, `lat/lng`, `starred`, `organization_id`, `deleted_at` |
| `stakeholders` | Decisor da empresa | `company_id`, `full_name`, `role`, `department`, `seniority`, `email`, `phone`, `linkedin_url`, `confidence_score`, `last_contacted_at`, `source` |
| `lusha_contacts` | Contato descoberto pelo Oráculo | `full_name`, `job_title`, `department_pt/en`, `seniority`, `linkedin_public_id`, `email`/`phone_formatted` (+ fonte), `enrichment_status`, `bitrix_contact_id`, `bitrix_card_id`, `stakeholder_id`, `session_id` |
| `lusha_search_sessions` | Cada busca no Oráculo | totais encontrados/enriquecidos/enviados ao Bitrix |
| `ipc_config` | Perfil ideal | `criteria` (JSON com critérios e pesos), `is_active` |
| `intent_signals` | Sinal de intenção | `company_id`, `type`, `signal`, `strength`, `details` |
| `scrape_jobs` / `scrape_results` | Raspagem Google Maps | status do job / resultado bruto (vazio) |
| `workflows` / `workflow_runs` | Automação | status, métricas |
| `deals`, `deal_stages`, `deal_activities`, `deal_tasks`, `deal_predictions` | Funil de vendas próprio | `stage_id`, `value`, `closed_at`, `lost_reason_id` |
| `campaigns`, `campaign_recipients`, `email_accounts`, `email_suppressions` | E-mail outbound | sequência, A/B, status por destinatário, caixa remetente |
| `cnpj_enrich_queue/cache/rate_state` | Enriquecimento Receita | (0 linhas — `docs/estado/04-integracoes.md` §3 item 8) |
| `instagram_scrape_*`, `web_scrape_*` | Filas de raspagem | status de fila |
| `organizations`, `organization_members`, `organization_invites`, `role_permissions` (210 linhas) | Multi-tenant e permissões | `role` |
| `webhooks`, `webhook_deliveries`, `api_keys`, `api_request_logs`, `org_integrations` | Integrações de saída | |
| `audit_logs`, `notifications`, `feature_flags`, `circuit_breakers`, `qa_*` | Operação | |

Dado real em produção é pequeno: `companies` = 5, `scrape_jobs` = 1, `lusha_contacts` = 12 (medição de
16/08 confirmada em 05/12 para as integrações — `docs/estado/04-integracoes.md` §2–§4). 63,8% das tabelas vazias
(`ESTADO_ATUAL.md` §8). **O Lux ainda não é a fonte real de leads da empresa.**

## 4. Ciclo de vida / estados

### 4.1 Raspagem (`scrape_job_status`)
`pending → running → working → completed | failed | cancelled`
(`supabase/migrations/20261128233000_campaigns_status_enum_verificacao.sql:42`). Gatilho: usuário cria job
na tela Google Maps ou um Workflow; cron `gmaps-proxy` sincroniza.

### 4.2 Filas (scrape, web, Instagram, CNPJ)
`queued → processing → succeeded | dead` (web também `failed`) (`baseline_drift_schema_logico.sql:85-100`).
Reaper devolve tarefa presa; DLQ com replay manual.

### 4.3 Qualificação — IPC Score (nota do perfil ideal)
Fórmula única em `supabase/functions/_shared/domain/ipc/scoring.ts` (regra em `docs/agentes/regras-dominio.md:35-56`):
- **50 pontos de aderência** ao perfil ideal, repartidos entre critérios (setor, local, funcionários,
  faturamento, presença online) **na proporção dos pesos** definidos na tela Configurar IPC;
- **50 pontos de sinais de contato**: e-mail 15, telefone 10, site 10, avaliação Google 15 (≥4,5) ou 10 (≥4,0);
- **Lead qualificado = nota ≥ 60** (`src/components/lux/company-filters-utils.ts`, etapa 099).
- Raspagem do Google Maps não traz funcionários nem faturamento → essas fatias ficam zeradas para empresa raspada.

### 4.4 Contato do Oráculo (`lusha_contacts.enrichment_status`)
`pending_enrichment → enriching → enriched | not_found | empty | error_* → pushing_bitrix → sent_to_bitrix | bitrix_duplicate | error_bitrix`
(CHECK em `baseline_drift_schema_logico.sql:267`; fluxo em `docs/ORACLE_V2.md` §Fluxo). Quem age: analista de
inteligência clica "Revelar/Enriquecer todos" e "Enviar ao Bitrix". No Bitrix o card anda em
`DT1328_284`: VERIFICANDO_DUPLICADOS → CADASTRANDO → CADASTRADO ou DUPLICADO
(`supabase/functions/_shared/bitrix-client.ts:8-16`).

### 4.5 Negócio (Pipeline Deals)
Etapas padrão criadas por usuário: **Lead (10%) → Qualificado (25%) → Proposta (50%) → Negociação (75%) → Ganho (100%) / Perdido (0%)**
(`supabase/migrations/20260422202642_*.sql:123-129`). Tipos `open | won | lost`; sair de etapa fechada é
bloqueado (`src/lib/deal-stages.ts`).

### 4.6 Campanha e workflow
`campaign_status`: `draft → active → paused → completed → archived`; `workflow_status`: `draft, active, paused, completed, failed, running`
(`20261128233000_*.sql:30-36`).

## 5. Perfis e permissões

- `app_role`: `admin`, `sdr`, `viewer` (+ `moderator` numa migration intermediária) — `baseline_drift_schema_logico.sql:42-46`.
- Papel por organização em `organization_members.role` (`admin`, `sdr`, …); escrita em empresas/stakeholders/deals/campanhas/workflows exige `sdr` ou `admin`; apagar exige `admin` (`20260422204526_*.sql:65`).
- Permissão fina em `role_permissions` (210 linhas) com `PermissionGate` na UI (33 pontos — `ESTADO_ATUAL.md` §10).
- Multi-tenant obrigatório: toda leitura/escrita pelo wrapper `withOrg` (`docs/agentes/regras-dominio.md` §Multi-tenant).
- **Planejado**: login Google Workspace e papéis provisionados pelo DP V3 (D36/DP-08); acesso só do coordenador comercial e do time de inteligência (LX-01).

## 6. Integrações

### 6.1 Externas (fontes de lead e enriquecimento)

| Integração | Uso | Status | Evidência |
|---|---|---|---|
| Google Maps via raspador próprio (Omkar, `gmaps.atomicabr.com.br`) | Captar empresas por termo + cidade | [PARCIAL] — cron com 24.919 sucessos, mas `scrape_results` = 0 e só 5 empresas | `docs/agentes/servicos-externos.md` tabela |
| Google Places API (New) | Alternativa oficial | [PARCIAL] desligada por flag | idem |
| CNPJá (Receita Federal) | Dados cadastrais por CNPJ | [PARCIAL] — worker roda (12.460 execuções) sem nunca enriquecer (filas = 0) | `docs/estado/04-integracoes.md` §3 item 8 |
| Lusha (API + painel por cookie) | Decisores por empresa/departamento | [PARCIAL] — única fonte externa com dado real (12 contatos); log de crédito não grava | idem item 7; `docs/LUSHA-INTEGRATION.md` |
| LeadContact (cookie) | E-mail e telefone do decisor | [PARCIAL] — usado no Oráculo (`oracle-enrich-contact`) | `docs/ORACLE_V2.md` |
| Apollo.io | Busca de decisores (complemento) | [PARCIAL] — só chamado pelo Oráculo; cache vazio | `servicos-externos.md` |
| LinkedIn | Perfil público do decisor (via Lusha/BrightData) | [PARCIAL] — sem conector próprio; `docs/pesquisa-oss-linkedin-enrichment.md` é pesquisa | |
| Instagram (HikerAPI, Apify, BrightData) | Coleta de perfis | [PARCIAL] — cron ativo, fila vazia, Apify não configurado | `docs/estado/04-integracoes.md` §4 |
| Sites (raspagem web + IA) | Extrair dados do site da empresa | [PARCIAL] | `web-scrape-*` |
| Lovable AI Gateway (Gemini 2.5 Flash) | Agente IA, extração, lead-score-ai, conversation-intel | [PARCIAL] — sem conversa persistida | `docs/estado/04-integracoes.md` §3 item 3 |
| Gmail / Outlook (OAuth) | Enviar e ler respostas das campanhas | [PARCIAL] — 0 caixas conectadas | idem itens 5–6 |
| Mapbox / Leaflet | Mapa de empresas | [REAL] mapa; estudo Mapbox só no servidor | `\\...\Promo Lux\03 - APIs e Integrações\MapBox - Api\` |
| PhantomBuster | Raspagem LinkedIn | [PLANEJADO] — só estudo | `\\...\Promo Lux\03 - APIs e Integrações\Phantombuster - Api\` |

### 6.2 Com outros sistemas da empresa

| Direção | Com | O quê / meio | Status | Evidência |
|---|---|---|---|---|
| SAÍDA | **Bitrix24** (SPA 1328 Stakeholders, funil 284) | Contato + card "Cadastrado/Duplicado" por webhook REST | [PARCIAL] — código e UI prontos, nenhum push comprovado; vai ser desligado (onda 3) | `oracle-push-bitrix/index.ts`; `_shared/bitrix-client.ts:8-16`; plano 11 §3 |
| SAÍDA | **SINGU** | Empresa ICP como `NAO_ATIVADO` no anel do rodízio; API de stakeholders para o vendedor | **[PLANEJADO]** (LX-01, E11-163..171 "não iniciado") — **não existe nenhum código** | plano 11 §11 LX-01; `claude-planos-execucao-E11.md` tabela de progresso |
| SAÍDA | **Promo Champions** | Nada direto; o Champions recebe a empresa via SINGU | [PLANEJADO] | plano 11 §1 SI-03 |
| SAÍDA | **Sales Machine** | O Sales Machine lê empresas do Lux pela `public-api` e recebe eventos por webhook | [PARCIAL] — **incompatível como está**: Sales Machine chama `public-api?resource=companies` com `Authorization: Bearer`, o Lux exige header `X-API-Key` e caminho `/public-api/companies` (`public-api/index.ts:272-282`); o webhook do Lux assina em `X-Webhook-Signature` e manda `{event,data}`, o Sales Machine espera `x-signature` e `{event_type,payload}` (`Sales_Machine_V1/src/routes/api/public/webhooks/lux.ts:5-8,22`; `webhook-dispatcher/index.ts:234`). Além disso `api_keys` = 0 | |
| SAÍDA | HubSpot | Empresas | [PARCIAL] (sem cron, só empresas) | `00-RESUMO.md:117` |
| SAÍDA | Qualquer sistema (webhook genérico, Zapier por `/events`) | `companies.insert`, `deals.update` etc. | [REAL] código; 1 webhook cadastrado | `docs/webhooks.md` |
| ENTRADA | — | Nenhum sistema da empresa envia dados ao Lux hoje | — | |

**Atenção a homônimo:** o SINGU tem funções `lux-trigger` / `lux-webhook` ("Lux Intelligence") que chamam um
**fluxo n8n** (`N8N_LUX_WEBHOOK_URL`) para enriquecer contato/empresa e recebem o retorno — **não chamam o
app Promo_Lux_V2** (`Singu_V2/supabase/functions/lux-trigger/index.ts:124,158`). "Lux" no SINGU = automação n8n.

## 7. Linha do tempo do Lux no processo da empresa

Etapa: **antes do orçamento** — prospecção/geração de base ICP (topo do funil).

1. **Gatilho de entrada:** coordenador comercial define o perfil ideal (tela Configurar IPC) e pede uma
   captação (job Google Maps por segmento + cidade, ou Workflow agendado). *Quem:* inteligência comercial.
2. Raspagem cria empresas → enriquecimento CNPJá (Receita) e site → **IPC Score** calculado na hora.
3. Empresas com nota ≥ 60 = qualificadas. Analista abre o **Oráculo**, escolhe departamentos-alvo
   (Compras, Marketing, RH…), busca decisores (Lusha/Apollo), revela e-mail/telefone (LeadContact).
4. **Gatilho de saída HOJE:** "Enviar ao Bitrix" → contato + card no SPA Stakeholders do Bitrix.
   **Gatilho de saída PLANEJADO:** empresa vai ao SINGU como `NAO_ATIVADO`+ICP → rodízio entrega a um
   closer/SDR → vendedor prospecta (cadência no Champions, mensagens via ZAPP) → orçamento no Gifts →
   pedido no Champions.
5. Em paralelo (fora do desenho aprovado) o Lux permite campanha de e-mail e funil de negócios próprios.

## 8. Planejado e não feito / lacunas

- **LX-01 inteiro (não iniciado):** Lux → SINGU (empresa ICP no rodízio), API de stakeholders dentro da
  ficha do SINGU com cota por vendedor e log, painel "Minha IA" de cota de tokens (RN-28) —
  `claude-planos-execucao-E11.md` (E11-163..171).
- **SI-03:** ICP, lead scoring, fonte de leads e dedupe saem do Champions e vivem no SINGU/Lux — não feito.
- **SI-11:** prospecção B2B/lookalikes da Lusha via cookie "não é integração estável — avaliar API oficial ou abandonar" (plano 11 §2). O Oráculo depende exatamente de cookies (Lusha, LeadContact, LinkedIn) renovados num cofre.
- **SI-19/SI-20:** absorver SPA 1316 Empresas (3.415 itens, funis CNPJá/Instagram/LinkedIn/Agente IA) e SPA 1328 Stakeholders (1.464 itens) — o desenho do Bitrix é exatamente o pipeline do Lux; plano manda importar no SINGU.
- **Fila de cadência e envio:** e-mail da campanha nunca enviou (0 caixas); Sales Machine e Champions disputam esse papel.
- **Dados que não persistem:** `scrape_results` = 0, CNPJ worker sem efeito, chat IA sem histórico, crédito Lusha sem log.
- **Bitrix:** `oracle-push-bitrix` contraria a decisão de excluir o Bitrix — desligar depois de SI-09/SI-10.
- **Fornecedores:** o servidor tem planos de raspar **fornecedores** (Facebook, Google Maps) e **produtos de sites de fornecedores** com cadastro no Bitrix (`\\...\Promo Lux\02 - Planos e Análises\01 - …Facebook.xlsx`, `04 - …Google Maps.xlsx`, `20 - …Produtos - Site - Fornecedores.xlsx`) — nenhum código no Lux; pelo D34, fornecedor = SINGU/Supply e produto = Gifts.
- **Exportação:** existem "Exportar CSV" (Empresas, Resultados de raspagem) e export PDF — conflita com a regra do dono "nenhuma informação sai do sistema" (registrar para decisão; não remover sem ordem).
- **Segurança aberta:** `admin-list-companies` lista empresas de todas as organizações para admin de qualquer org (`08-reverificacao-2026-12-05.md:31`).
- **Auditoria P14 (SI-18)** e LGPD de titular (SI-16): não iniciados.

## 9. Equivalente no Bitrix24

- **SPA 1316 "Empresas (Clientes)"** — funis 278 Cadastro|Empresas|CNPJá, 828 Raspagem|Instagram,
  862 Raspagem|LinkedIn, 832 Agente IA (3.415 itens) → é o papel de captação/enriquecimento do Lux.
- **SPA 1328 "Stakeholders (Empresas)"** — funil 284 Stakeholders|LinkedIn (1.464 itens), 856 Instagram,
  870 Agente IA → é o Oráculo (o Lux ainda grava **nele**).
- SPA 1816 (colaboradores de concorrentes/fornecedores) e 1820/1824 (concorrentes): vazios, opção futura.
Fonte: `claude-planos-11-Singu_V2_e_Promo_Lux_V2.md` §12 (SI-19..SI-23).
- n8n que o Lux substitui: "Captação de lead - Linkedin", "Prospecção B2B - Principal/Sub-Workflow Perfis",
  "Refesh Cookie Lusha", "Lusha Company Lookalikes" (plano 11 §2 SI-11, §3).

## 10. Fontes consultadas

- Repo `~/projetos/Promo_Lux_V2`: `AGENTS.md`, `README.md`, `docs/ESTADO_ATUAL.md`, `docs/FUNCIONALIDADES.md`,
  `docs/ORACLE_V2.md`, `docs/webhooks.md`, `docs/agentes/servicos-externos.md`, `docs/agentes/regras-dominio.md`,
  `docs/estado/04-integracoes.md`, `docs/auditoria-planejado/00-RESUMO.md`, `08-reverificacao-2026-12-05.md`,
  `inventario/estado/edges.json`, `inventario/estado/crons.json`, `src/App.tsx`, `src/lib/viewRegistry.ts`,
  `src/components/lux/layout/nav-items.ts`, `src/lib/deal-stages.ts`, `src/integrations/supabase/types.ts`,
  `supabase/functions/*/index.ts` (cabeçalhos), `supabase/functions/_shared/domain/ipc/scoring.ts`,
  `supabase/functions/_shared/bitrix-client.ts`, `supabase/functions/public-api/index.ts`,
  `supabase/migrations/20260422202642_*.sql`, `20261124070000_baseline_drift_schema_logico.sql`, `20261128233000_*.sql`.
- Repos vizinhos: `~/projetos/Sales_Machine_V1/src/integrations/external/lux.server.ts`,
  `src/routes/api/public/webhooks/lux.ts`; `~/projetos/Singu_V2/supabase/functions/lux-trigger/index.ts`, `lux-webhook/index.ts`.
- Acervo: `~/Acervo-IA/sistemas/promo-lux/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`;
  `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-11-Singu_V2_e_Promo_Lux_V2.md`,
  `claude-planos-execucao-E11.md`, `claude-planos-16-Sistemas_na_VPS.md`; busca `buscar "ICP" --tema prospeccao`.
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Lux\` (LEIA-ME, `02 - Planos e Análises\*.xlsx`,
  listagem de `03 - APIs e Integrações\` — Apify, Chrome MCP, LeadContact, Lusha, MapBox, Phantombuster,
  Renovar Cookies). `01 - Ideias e Requisitos` está vazia. Arquivos de credenciais não foram abertos.
