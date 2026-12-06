# Dossiê — Zapp Web V2 (com seções sobre Zapp Web V3 e Evolution_Api_Stack)

> Levantamento SOMENTE LEITURA em 06/12/2026. Legenda: **[REAL]** = implementado e ligado (rota + tela + dados);
> **[PARCIAL]** = existe mas incompleto, sem uso, mock ou sem integração; **[PLANEJADO]** = só em plano/doc/conversa.
> **NÃO VERIFICADO** = não consegui comprovar (motivo ao lado). Caminhos de código são relativos a `~/projetos/Zapp_Web_V2`
> salvo indicação. "contexto:" = branch gerada `origin/contexto` do mesmo repo (`docs/contexto/...`, gerada em 06/12 18:06 UTC
> sobre o HEAD `5c98993e0b`).

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Zapp Web V2 ("ZAPP-WEB / Pronto Talk Suite") — plataforma de atendimento por WhatsApp, e-mail e telefone | `README.md:1-54` |
| Repositório definitivo | `adm01-debug/Zapp_Web_V2` (público), clone `~/projetos/Zapp_Web_V2` | `AGENTS.md:52` |
| Versão definitiva | **V2** (decisão do dono: "WhatsApp via Evolution API / ZAPP WEB V2 — confirmado: V2, não V3") | `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md` |
| Último commit da `main` | `5c98993e0bd` 2026-12-06 "LGPD: o expurgo por prazo nunca rodou…" (#3702) | `git log -1 origin/main` |
| Produção (front) | `https://zapp-web-v2.vercel.app` (Vercel, projeto `zapp_web_v2`, team `juca1`). **Atenção:** `zappweb.app.br` serve a **V3**, não a V2 | `docs/agentes/vercel-deploy.md:7-12`; `AGENTS.md:73-74` |
| Supabase oficial | `tnnnlkbymytvtqngbbqh` (Supabase Cloud) | `AGENTS.md:63`; `supabase/config.toml` (`project_id`) |
| Bancos externos lidos | `pgxfvjmuubtbowutlide` = **SINGU V2** ("CRM"/"Gestão de Clientes", só leitura + RPC de interação); `doufsxqlfjyuvxuezpln` = **Promo Gifts V4** ("Catálogo", só leitura) | `AGENTS.md:64-66`; `Singu_V2/supabase/config.toml`, `Promo_Gifts_V4/supabase/config.toml` |
| WhatsApp | **Evolution GO** (`evoapicloud/evolution-go`) em VPS **Hostinger**, instância `PRINCIPAL` | `docs/agentes/evolution-go.md:5-12` |
| Departamento dono | **NÃO DEFINIDO** — o LEIA-ME do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)" | `\\192.168.1.200\Gestão\40 - SISTEMAS\Zapp Web\LEIA-ME.txt` |
| Quem usa | Papéis: admin, supervisor, agent (atendente). Medido em 03/11/2026: 4 admins, 3 supervisores, 4 agentes. Cargos reais (vendedor, SDR, compras…) **NÃO VERIFICADO** — o sistema não guarda cargo de negócio, só `profiles.job_title` livre | contexto: `regras/manual/regras.md` §2 |
| Tamanho | 1,0 milhão de linhas de código, 21 rotas de URL + 56 "vistas" internas, 94 edge functions, 228 tabelas, 1.200 migrations, 35 cron jobs, 3.020 arquivos de teste | contexto: `codigo/INDEX.md` ("Números") |

**Uso real (fato que muda prioridades):** em 02/12/2026 o banco mostrou **10.089 mensagens de clientes em 7 dias**, mas só
**3 mensagens enviadas pela tela do Zapp** na semana (637 respostas foram dadas no celular/WhatsApp e só **espelhadas**
no Zapp pelo webhook), **0 logins em 7 dias** e **0 atendentes online**. "O negócio está rodando no WhatsApp, não no Zapp."
Fonte: `docs/PRONTO_PRODUCAO.md:12-30`.

---

## 2. Papel no ecossistema e fronteiras

**Papel aprovado:** o Zapp Web V2 é o **canal de conversa com o cliente** (WhatsApp e e-mail; telefone VoIP em
construção). Recebe todas as mensagens do número oficial da empresa (via Evolution GO), organiza em conversas com dono
(atendente), fila, status e SLA, permite transferir, encerrar com motivo/resultado, mandar catálogo de produtos do
Promo Gifts, disparar campanhas em massa (Talk X e Multiplix) e mostra ao atendente a "ficha 360°" do cliente lida do
SINGU. No desenho aprovado pelo dono, o Promo Champions conecta o WhatsApp "via Evolution API / ZAPP WEB V2".

**O que NÃO é responsabilidade dele (fronteiras):**
- **Cadastro mestre de empresas/contatos** → SINGU (o Zapp só lê e grava interação lá; seus próprios `contacts` são
  "contatos de conversa", chaveados por telefone). Ver §6.2.
- **Catálogo de produtos/preços** → Promo Gifts V4 (o Zapp só lê para enviar cartão de produto).
- **Orçamento, pedido, etapa do pedido, comissão** → Promo Champions. O Zapp **não tem pedido**; a aba "Pedidos/Vendas"
  do inbox é o módulo `contact_purchases`/`payment_links` que o dono mandou **remover** (0 linhas).
  Evidência: contexto `regras/manual/regras.md` §8 ("Pagamentos … será removido").
- **Multiempresa**: decisão do dono — o Zapp é **single-tenant** (uma empresa só); não criar `company_id`
  (contexto `regras/manual/regras.md` §8).
- **Servidor do WhatsApp**: a Evolution GO roda fora do repo (VPS Hostinger); o Zapp só a chama pelas edges.

**Conflito de fato:** hoje **vários sistemas falam com o WhatsApp sem passar pelo Zapp** (Champions, Loggi, Lalamove, DP,
Sentinela, Singu — §6.4). E o Zapp **não tem API para outros sistemas mandarem mensagem** (a `public-api` responde 410;
o gateway está só em plano — §6.3).

---

## 3. Funcionalidades (exaustivo)

O app tem dois níveis de navegação: **rotas de URL** (`src/routes/AppRoutes.tsx`) e **vistas** abertas dentro da tela
principal `/` por `?view=<id>` (`src/pages/ViewRouter.tsx:46` `VIEW_MAP`; menu em `src/services/navigation.service.ts:54-160`).
O próprio repo classifica as 56 vistas: **45 "Full"** (tela + leitura de dados comprovada) e **11 "Partial"** (tela sem
busca de dados comprovada) — `FEATURE_REGISTRY.md:24-31`. Isso prova que a tela está ligada ao banco, **não que é usada**
(ver uso real no §1).

### 3.1 Rotas de URL (21) — `src/routes/AppRoutes.tsx`

| Rota | Tela | Para que serve | Status |
|---|---|---|---|
| `/` | `src/pages/Index.tsx` | Casca do app; abre a vista pedida em `?view=` (padrão: Chat) | [REAL] |
| `/auth` | `src/pages/Auth.tsx` | Login (e-mail/senha via edge `auth-login`, passkey `webauthn`) | [REAL] (sessões existem; 0 logins em 7 dias — `docs/PRONTO_PRODUCAO.md:47`) |
| `/auth/callback` | `src/pages/SSOCallback.tsx` | Retorno de login Google/SSO | [PARCIAL] NÃO VERIFICADO uso |
| `/2fa` | `src/pages/TwoFactorAuth.tsx` | Segundo fator | [PARCIAL] NÃO VERIFICADO |
| `/forgot-password`, `/reset-password`, `/verify-email` | páginas homônimas | Recuperar senha (pedido aprovado por admin — edge `approve-password-reset`), validar e-mail | [REAL] |
| `/access-denied` | `AccessDenied.tsx` | Tela de acesso negado | [REAL] |
| `/install` | `Install.tsx` | Instalar como app (PWA) | [REAL] |
| `/chat-popup/:contactId` | `ChatPopup.tsx` | Conversa de um contato em janela solta | [REAL] |
| `/queue/:id` | `QueueDetails.tsx` | Detalhe de uma fila (Talk-me: atendente "puxa" a próxima conversa — `talk_me_claim`) | [PARCIAL] — só 1 fila cadastrada, 0 linhas em `queue_positions` (`docs/PRONTO_PRODUCAO.md:51`) |
| `/queues/comparison` | `QueuesComparison.tsx` | Comparar filas | [REAL] tela; sem uso |
| `/sla`, `/sla/history` | `SLADashboard.tsx`, `SLAHistory.tsx` | Painel e histórico de SLA | [REAL] tela |
| `/multiplix` | redireciona para `/?view=multiplix` | Atalho do Multiplix | [REAL] |
| `/admin/roles` | `admin/RolesPage.tsx` | Papéis e permissões | [REAL] |
| `/admin/auditoria-contatos` | `admin/ContactAuditPage.tsx` | Auditoria de alterações em contatos | [REAL] |
| `/admin/protecao-contatos` | `admin/ContactProtectionPage.tsx` | Proteção de contatos (exclusão/mesclagem) | [REAL] |
| `/admin/rate-limit` | `admin/RateLimitDashboard.tsx` | Limites de requisição | [REAL] |
| `/admin/cache-previas` | `admin/LinkPreviewCachePage.tsx` | Cache de prévias de link | [REAL] |
| `/*` | `NotFound.tsx` | 404 | [REAL] |

Fonte: contexto `codigo/rotas.json` (`urls[].caminho`, `definida_em`).

### 3.2 Vistas internas (menu) — agrupadas como aparecem na barra lateral

Menu principal (`navigation.service.ts:56-66`): **Chat, Teams, Email, Contatos, Multiplix, Catálogo, Telefonia, Tarefas,
Conquistas, Dashboard**. Grupos: **Vendas & CRM**, **Automação & IA**, **Analytics**, **Conexões**, **Sistema**,
**Em Desenvolvimento** (`navigation.service.ts:71-148`). Papéis exigidos vêm de `roles: STAFF_ROLES` (admin+supervisor) ou
`ADMIN_ONLY` (`navigation.service.ts:46-47`).

#### A. Atendimento (núcleo)

| Vista (menu) | Arquivo | O que faz / botões | Quem vê | Status |
|---|---|---|---|---|
| **Chat** (`inbox`) | `src/components/inbox/RealtimeInboxView.tsx` | Lista de conversas em tempo real com filtros (status, fila, tipo de contato, não lidas), painel de conversa com abas **Chat · Arquivos · IA · CRM · Vendas(orders) · Histórico · Tarefas · Notas** (`src/components/inbox/chat/ConversationTabs.tsx:12-27`). Ações: responder texto/áudio/mídia/figurinha/localização, respostas rápidas, **Transferir** (para atendente ou fila, RPC `transfer_conversation`), **Encerrar** (motivo + resultado, RPC `close_conversation_atomic`), reabrir, arquivar, atribuir, ações em lote, resumo/sugestão de resposta por IA, transcrição de áudio, enviar produto do catálogo | todos (agente vê só as suas/da fila) | Receber [REAL]; Enviar [REAL] (669 msgs de agente em 7 dias, mas só 3 pela tela); Transferir/Encerrar **[PARCIAL — QUEBRADO em produção]**: 0 `conversation_events`, 0 `conversation_closures`, 3.098 conversas sem `resolved_at` (`docs/PRONTO_PRODUCAO.md:47-50`) |
| **Teams** (`team-chat`) | `src/components/team-chat/TeamChatView.tsx` | Chat interno entre colaboradores, departamentos, convites, figurinhas, áudio | todos | [REAL] tela; uso NÃO VERIFICADO |
| **Email** (`email-chat`) | `src/components/email/EmailChatInbox.tsx` | Caixa de e-mail em formato de conversa ligada ao contato (Gmail) | todos | [REAL] código (edges `gmail-sync/send/webhook`); uso NÃO VERIFICADO |
| **Gmail** (`gmail`) | `src/components/gmail/GmailInboxView.tsx` | Cliente Gmail completo (Inbox, Enviados, Favoritos, Importantes, Não lidos, Rascunhos, Spam, Lixeira — `GmailLabelSidebar.tsx`) | admin/supervisor | [REAL] código |
| **Telefonia** (`voip`) | `src/components/calls/TelefoniaView.tsx` | Discador SIP, histórico de chamadas, gravação (via Bitrix24) | todos | [PARCIAL] — WhatsApp é "somente recebidas por desenho" e a gravação depende de `BITRIX_WEBHOOK_URL` não configurado (`docs/CAPACIDADES.md:22-30`) |
| **Tarefas** (`tasks`) | `src/components/tasks/TasksModule.tsx` | Tarefas ligadas à conversa (`conversation_tasks`), lembretes (cron `tasks-notify-due`) | todos | [REAL] |
| **Agendamentos** (`schedule`) | `src/components/schedule/ScheduleCalendarView.tsx` | Mensagem agendada para um contato (`scheduled_messages`, cron `dispatch-scheduled-messages` a cada minuto) | admin/supervisor | [REAL] |
| **Grupos** (`groups`) | `src/components/groups/GroupsView.tsx` | Grupos de WhatsApp da instância | admin/supervisor | [REAL] |
| **Filas** (`queues`) | `src/components/queues/QueuesView.tsx` | Criar fila, membros, método de distribuição (**Menos ocupado / Rodízio / Por habilidade** — `src/components/queues/queueDistribution.ts:1-20`), metas, fila de transbordo, "sticky" | admin (cria); supervisor (vê) | [PARCIAL] — rebalanceamento falhava 100% (PR #3476 aguardando DDL) (`docs/PRONTO_PRODUCAO.md:51`) |
| **SLA** (`sla`) | `src/components/queues/SLADashboard.tsx` | Prazos de primeira resposta por fila, alertas amarelo/vermelho | admin/supervisor | [PARCIAL] (ver §4.1) |
| **Carteira** (`wallet`) | `src/components/wallet/ClientWalletView.tsx` | Regras "este número/conexão → este atendente" (`client_wallet_rules`: agente, conexão, prioridade) | admin/supervisor | [REAL] tela; sem dado de carteira do SINGU (conflito §8) |
| **Supervisão** (`supervisao`) | `src/components/admin/SupervisaoView.tsx` | Monitorar atendentes, playbooks, treinamentos, copiloto do supervisor | admin/supervisor | [REAL] tela |
| **War Room** (`warroom`) | `src/components/dashboard/WarRoomDashboard.tsx` | Alertas operacionais ao vivo (queda de conexão, SLA) | admin/supervisor | [REAL] (64 alertas em 7 dias) |

#### B. Contatos e CRM

| Vista | Arquivo | O que faz | Status |
|---|---|---|---|
| **Contatos** (`contacts`) | `src/components/contacts/ContactsView.tsx` | Galeria/lista/tabela/kanban/**mapa** (Mapbox) de contatos; abas por tipo **cliente · fornecedor · transportadora · colaborador · prestador de serviço** (`src/components/contacts/contactTypeConfig.tsx`); ficha com abas (visão geral, conversas, negócios, arquivos); criar, editar, mesclar (`merge_contacts_atomic`), excluir (soft-delete), consentimento LGPD, campos personalizados, notas; puxa empresa/cargo do SINGU (`crm-integration` ações `companyNames`/`roleNames`) | [REAL] — 4.346 contatos, 224 criados em 7 dias (`docs/PRONTO_PRODUCAO.md:49`) |
| **CRM 360°** (`crm360`) | `src/components/crm360/CRM360ExplorerView.tsx` | Explorador do cliente com dados do SINGU (empresa, contatos, pedidos, RFM, interações) via `crm-integration` (RPCs `get_contact_360_by_phone`, `get_contact_intelligence_by_phone`, `get_contact_sidebar_by_phone`, `search_contacts_advanced`) | [REAL] leitura (só admin) |
| **Catálogo** (`catalog`) | `src/components/catalog/ExternalProductManagement.tsx` | Busca produtos/variações/categorias/fornecedores **no banco do Promo Gifts** (edge `promogifts-catalog`) e envia cartão do produto ao cliente; favoritos e estatística de envio (`catalog_send_events`) | [REAL] código; uso NÃO VERIFICADO |
| **Integrações** (`integrations`) | `src/components/integrations/IntegrationsHub.tsx` | Painel de integrações (Bitrix24, Gmail, etc.) | [PARCIAL] (classificada "Partial") |
| **Previsão Churn** (`churn`) | `src/components/ai/ChurnPredictionDashboard.tsx` | Risco de perda de cliente por IA | [REAL] código |
| **NPS** (`nps`) / CSAT | `src/components/nps/NPSDashboard.tsx` | Pesquisa de satisfação (cron `csat-reply-capture-tick` captura resposta) | [REAL] código |

#### C. Campanhas e disparo em massa

| Vista | Arquivo | O que faz | Status |
|---|---|---|---|
| **Campanhas** (`talkx`) — "Talk X" | `src/components/talkx/TalkXView.tsx` | Assistente de campanha (público por segmento/regras, template com variáveis e variantes A/B, mídia, links rastreados `talkx-link`, horário comercial, velocidade, recorrência), **Confirmar disparo** (só admin/supervisor), pausar/retomar/cancelar, acompanhamento por destinatário, opt-out ("sair/parar" → `revoked`), limite **500 envios/conexão/dia** | [REAL] motor (`talkx-send`, cron `talkx-scheduler-1min`) — volume real NÃO VERIFICADO |
| **Multiplix** (`multiplix`) | `src/components/multiplix/MultiplixView.tsx` | Disparo em massa para **empresas do SINGU** filtradas por papel (cliente/fornecedor/transportadora), ramo, UF, busca livre e "frase" ("fornecedores de embalagens de SP" — `src/lib/multiplix-frase.ts`); compõe, confirma, monitora | [PARCIAL] — MVP de texto; auditoria de 29/09: 11/200 etapas feitas, **0 disparos reais** (`docs/multiplix/AUDITORIA_IMPLEMENTACAO_MULTIPLIX_2026-09-29.md` §2) |
| **Templates WA** (`wa-templates`) | `src/components/catalog/WhatsAppTemplatesManager.tsx` | Modelos de mensagem | [REAL] tela |
| **WhatsApp Flows** (`wa-flows`) | `src/components/whatsapp-flows/WhatsAppFlowsBuilder.tsx` | Construtor de formulários interativos (padrão da API oficial Meta) | [PARCIAL] — sem API oficial Meta conectada (Evolution GO não oficial) NÃO VERIFICADO |
| **Chatbot** (`chatbot`) | `src/components/chatbot/ChatbotFlowsView.tsx` | Fluxos de robô; edge `chatbot-l1` responde no webhook | [REAL] código |
| **Automações** (`automations`) | `src/components/automations/AutomationsManager.tsx` | Regras automáticas | [PARCIAL] ("Partial") |

#### D. IA (copiloto)

Base de Conhecimento (`knowledge`, edge `ai-kb-ingest`), Classificador IA (`ticket-classifier`), Sentimento (`sentiment`,
"Partial"), Consumo IA (`ai-usage`), Retenção Copiloto (`copilot-retention`), Transcrições (`transcriptions`), e dentro do
chat: resumo, sugestão de resposta, reescrita, objeções, termômetro do lead, risco de perda, âncora de preço,
recomendação de produto, prazo (edges `ai-*`, `assistant-gateway`). O copiloto tem estágios de venda de brinde
(`copilot_sessions.sale_stage`: novo_contato, qualificando, apresentando, negociando, fechando, pós-venda, perdido —
contexto `regras/07-REGRAS-DE-NEGOCIO.md` E.1). **[PARCIAL]**: 77% das chamadas do copiloto falhavam por orçamento/circuito
antes da PR #3544 (`docs/PRONTO_PRODUCAO.md:34-36`). Voz ElevenLabs (TTS, troca de voz, efeitos) — edges `elevenlabs-*` [REAL] código.

#### E. Conexões, omnichannel e sistema

| Vista | O que faz | Status |
|---|---|---|
| **Conexões** (`connections`) | Conectar número por **QR Code** (Evolution GO), saúde, reconexão automática, horário comercial, mensagem de ausência/despedida | [REAL] — 1 conexão `connected`, checagem a cada 5 min (`docs/PRONTO_PRODUCAO.md:45`) |
| **Monitor Evolution** (`evolution-monitor`) | Painel da instância, webhooks, reenvio de falhas (`webhook-replay`) | [REAL] (admin) |
| **Omnichannel** / **Canais Omnichannel** (`omni-inbox`, `omnichannel`) | Inbox e configuração de Instagram/Telegram/Messenger/Webchat/e-mail (`channel_connections`, enum `channel_type`) | [PARCIAL] — 100% das mensagens e contatos são `whatsapp` (`docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md` §0) |
| **Relatórios** (`reports`) | Relatórios e envio agendado (`send-scheduled-report`) | [PARCIAL] ("Partial") |
| **Dashboard** | KPIs de atendimento, metas, conquistas | [REAL] |
| **Conquistas** (`achievements`) | Gamificação do atendente | [REAL] |
| **Equipe** (`agents`) | Convidar/criar atendente (`invite-user`, `create-user`) | [REAL] |
| **Segurança** (`security`) | Bloqueio de IP/país/cidade, passkeys, pedidos de troca de senha, sessões | [REAL] |
| **LGPD** (`privacy`) | Consentimento, anonimização | [PARCIAL] (ver §8) |
| **Admin**, **Auditoria**, **Telemetria BD**, **Diagnóstico**, **Migração Mídia**, **Gmail Webhook**, **Insights de Busca**, **Skins**, **Documentação**, **Configurações**, **Meta CAPI**, **Calendário** (Google, "Partial") | Administração técnica | [REAL]/[PARCIAL] conforme `FEATURE_REGISTRY.md` |

### 3.3 Edge functions (94) — `supabase/functions/*`

Quem chama cada uma: `ESTADO.md` (grupo A = front; B = outra edge; C = cron SQL; D = entrada externa no `config.toml`;
E = **órfã**, sem chamador no repo).

**WhatsApp / mensagens**
- `evolution-webhook` (D, sem JWT, HMAC/credencial) — recebe eventos da Evolution GO e grava mensagem/contato (`_shared/evolution-webhook-messages.ts`). [REAL]
- `evolution-api` (A) — proxy autenticado para a Evolution (conectar/QR com recriação automática de sessão, grupos, enviar). Exige usuário logado (401 sem JWT). [REAL]
- `evolution-sync` (A) — sincroniza instâncias. [REAL]
- `message-delivery` (A) — motor de envio: fila atômica `enqueue_outbound_message` → claim/lease → POST na Evolution → `complete/fail_outbound_message`. [REAL]
- `whatsapp-webhook` (D) — webhook da **API oficial Meta (Cloud API)** para `channel_connections`. [PARCIAL] NÃO VERIFICADO se há conexão Meta.
- `connection-health-check` (A+C, 5 min) — saúde, reconexão, alertas escalonados. [REAL]
- `webhook-diagnostic`, `webhook-replay` (A) — diagnóstico e reenvio de falhas. [REAL]
- `batch-fetch-avatars` (A+C, 1 h) — fotos de perfil. [REAL]
- `fetch-link-preview` (B), `migrate-media-storage` (A), `recover-message-media`/`recover-corrupted-audios` (E). 
- `health`, `status`, `metrics` (E — órfãs).
- `public-api` (D) — **desligada: responde `410 Public API is disabled`** (`supabase/functions/public-api/index.ts:7`).

**Integrações de negócio**
- `crm-integration` (A+C) — ponte com o **SINGU** (`EXTERNAL_SUPABASE_URL`, projeto `pgxfvjmuubtbowutlide`): leitura de 40 tabelas permitidas (empresas, contatos, vendedores, pedidos, produtos, fornecedores, transportadoras, deals, orçamentos…), mutação restrita de campos de `companies`/`contacts`, RPCs de 360°, e `processOutbox` (envia interações). `supabase/functions/_shared/crm-integration-contract.ts:9-34`. [REAL] leitura / **[PARCIAL] escrita parada** (§6.2)
- `multiplix-audience` (A) — ponte SINGU para o público do Multiplix (mesmos secrets do `crm-integration`; RPCs `multiplix_*` que **não estão versionadas em nenhum repo**). [PARCIAL]
- `multiplix-dispatch`, `multiplix-send` (A+C 2 min), `multiplix-voices` (E). [PARCIAL]
- `promogifts-catalog` (A) — lê `products`, `product_variants`, `categories`, `suppliers` do **Promo Gifts** (`PROMOGIFTS_SUPABASE_URL`). [REAL] código
- `bitrix-api` (A) — Bitrix24 REST: listar/criar/atualizar lead, contato, deal, atividade, chamada; `sync_contacts`, `push_contact`, `create_lead_from_conversation` (`supabase/functions/bitrix-api/index.ts:6-14`). [PARCIAL] (depende de `BITRIX_WEBHOOK_URL`; Bitrix será aposentado)
- `sync-call-records` (D), `get-call-recording` (A), `get-sip-password` (A) — telefonia. [PARCIAL]
- `external-db-proxy` (A) — lê `evolution_contacts`, `evolution_messages`, `media_quarantine` de um banco externo (legado do schema `evo` da V3). [PARCIAL]; `external-db-bridge` (E).
- `talkx-send` (A+C), `talkx-link` (D, rastreio de clique), `talkx-ai` (A), `talkx-scheduler`/`talkx-report`/`talkx-storage-purge` (E — chamados por SQL/cron de outro modo NÃO VERIFICADO).

**E-mail**: `gmail-oauth`, `gmail-sync`, `gmail-send`, `gmail-webhook` (D), `gmail-cron-sync` (C, 5 min) [REAL] código;
`send-email` (E, Resend), `searchbox-budget-alert` (C).

**IA**: `assistant-gateway`, `ai-proxy`, `ai-suggest-reply`, `ai-conversation-summary`, `ai-conversation-analysis`,
`ai-enhance-message`, `ai-transcribe-audio`, `ai-classify-tickets`, `ai-churn-analysis`, `ai-kb-ingest`, `ai-lead-temperature`,
`ai-loss-risk`, `ai-objection-handler`, `ai-price-anchor`, `ai-product-recommendation`, `ai-deadline-calculator`,
`ai-multimodal-analysis`, `ai-auto-tag` (B), `ai-jobs-worker` (C), `ai-usage-outbox-drain` (C), `automation-suggest-reply`,
`chatbot-l1`, `sentiment-alert`, `classify-sticker`/`classify-emoji`/`classify-audio-meme`, `copilot-live` (E),
`voice-agent`, `voice-changer`, `voice-copilot-action` (E), `elevenlabs-*` (8).

**Segurança/contas**: `auth-login`, `webauthn`, `create-user`, `invite-user`, `approve-password-reset`,
`revoke-auth-sessions`, `detect-new-device`, `get-mapbox-token`, `csp-report`, `cleanup-rate-limit-logs` (E),
`send-rate-limit-alert` (E), `send-scheduled-report` (A), `auto-close-conversations` (C), `elevenlabs-webhook` (D).

16 órfãs listadas em `ESTADO.md:139-158`.

### 3.4 Tabelas principais (228 no total) — contexto `codigo/banco.json`

| Entidade | Tabela | Campos-chave |
|---|---|---|
| Contato/conversa | `contacts` (47 col.) | `phone`, `name`, `company`, `job_title`, `contact_type` (cliente/fornecedor/transportadora/colaborador/prestador_servico), `conversation_status`, `assigned_to` (atendente dono), `queue_id`, `whatsapp_connection_id`, `consent_status`, `lead_score`, `risk_score`, `tags`, endereço + lat/long, `is_lid_legacy`, `deleted_at` |
| Mensagem | `messages` (44) | `contact_id`, `agent_id`, `sender`, `content`, `message_type`, mídia, `status`, `external_id`, campos de entrega (`delivery_claim_*`, `delivery_post_started_at`), `channel_type`, `transcription` |
| Fila | `queues` (14), `queue_members`, `queue_goals`, `queue_positions` | `distribution` (least_busy/round_robin/skill), `max_per_agent`, `overflow_queue_id`, `sticky_enabled` |
| Histórico de posse | `conversation_events` (transferências: de/para atendente e fila), `conversation_ownership`, `conversation_closures` (`close_reason`, `outcome`, `classification`) | |
| SLA | `conversation_sla`, `sla_configurations`, `sla_rules`, `sla_alert_events` | |
| Conexão | `whatsapp_connections` (25) | `instance_id`, `status`, `health_status`, `is_default`, reconexão automática |
| Ponte SINGU | `crm_contact_links` (`zapp_contact_id` ↔ `external_company_id`/`external_contact_id`), `crm_sync_outbox` (fila de interações) | |
| Campanhas | `talkx_campaigns` (79), `talkx_recipients`, `talkx_templates`, `talkx_segments`, `talkx_links`, `talkx_delivery_log`, `talkx_settings`; `multiplix_dispatches`, `multiplix_recipients`, `multiplix_delivery_items`; `campaigns` (legada) | |
| E-mail | `gmail_accounts`, `email_threads`, `email_messages`, `email_attachments`, `email_labels` | |
| Agenda/tarefas | `scheduled_messages`, `conversation_tasks` | |
| Equipe | `profiles` (`role`, `department_id`, `max_chats`, `can_download`), `user_roles`, `departments`, `agent_presence`, `agent_stats` | |
| Carteira | `client_wallet_rules` (agente ↔ conexão) | |
| Negócios | `sales_deals` (pipeline local: `stage_id`, `value`, `won_at`/`lost_at`) | uso pelo copiloto (`assistant-gateway`) |
| Catálogo | `catalog_favorites`, `catalog_send_events` | |

---

## 4. Ciclo de vida / estados

### 4.1 Conversa — `contacts.conversation_status` (contexto `regras/manual/regras.md` §4.1)
Estados: **open (Em atendimento) → waiting (Aguardando) → resolved (Encerrada) → archived (Arquivada)**.
- Transições: open → waiting/resolved/archived · waiting → open/resolved · resolved → open/archived · archived → open
  (`supabase/migrations/20260905090000_contacts_fsm_trigger.sql`). **waiting não pode ir direto para archived**
  (`20261113171300_conversation_status_regras_e_so_por_rpc.sql`).
- Quem muda: admin/supervisor em qualquer conversa; atendente só nas suas/da sua fila (`can_edit_contact`).
- **Cliente escreve em conversa encerrada/arquivada → reabre sozinha** com o mesmo atendente (sem dono → waiting)
  (`20261013210003_reabre_conversa_com_nova_mensagem.sql`). Decisão do dono: manter continuidade.
- **Encerrar**: botão "Encerrar" → diálogo com **motivo** (Resolvido, Sem resposta do cliente, Transferido para outro canal,
  Spam, Duplicado, Cliente resolveu sozinho, Outro) e **resultado** (Venda realizada, Lead qualificado, Suporte resolvido,
  Requer follow-up, Oportunidade perdida, Sem resultado) — `src/components/inbox/CloseConversationDialog.tsx:31-47`.
  O encerramento grava `conversation_closures` e enfileira a interação para o SINGU (`crm_sync_outbox`).
  **"Venda realizada" não gera pedido em lugar nenhum** (não há integração com Champions).
- **Fechamento automático**: por inatividade 24 h existe mas está **desligado** (`auto_close_config.is_enabled=false`);
  arquivar após 30 dias sem interação = **[PLANEJADO]** (sem job).
- **SLA de 1ª resposta** (decisão 03/11): amarelo 15 min, vermelho 30 min, só em horário comercial; push no vermelho;
  e-mail ao supervisor após 1 h; admin avisado com 3+ vermelhos na mesma fila — **[PARCIAL]** (alertas na tela existem;
  pausa fora do horário, push/e-mail e regra do admin pendentes).

### 4.2 Transferência — RPC `transfer_conversation(p_contact_id, p_to_agent_id, p_to_queue_id, p_note, p_expected_agent_id, p_expect_unassigned)`
Versão atual em `supabase/migrations/20261129161000_ia108_transfer_registra_posse.sql:15-27`: troca atendente e/ou fila,
grava evento em `conversation_events` e posse em `conversation_ownership`, com checagem otimista ("quem eu esperava que
fosse o dono"). Distribuição automática ao entrar contato novo: gatilhos `auto_assign_contact` e
`auto_assign_to_queue_agent` (contexto `regras/07…` D, linhas 742-743) + rebalanceamento `run_queue_rebalance` (cron 5 min,
**falhando** até a PR #3476). Método por fila: least_busy / round_robin / skill (`queueDistribution.ts`). O doc de abril
(`docs/DISTRIBUTION-FALLBACKS.md`) descreve "history → skillset → least_load → round_robin → manual" — é anterior e
**não bate integralmente** com o banco atual (NÃO VERIFICADO quais passos vivem no SQL).

### 4.3 Mensagem enviada (motor `message-delivery`)
`sending → sent → delivered → read` ou `failed`; `awaiting_manual` quando o POST saiu sem recibo (nunca reenvia para não
duplicar; `sweep_stuck_outbound_messages`). Com WhatsApp caído, o envio **falha** (`no_connected_whatsapp_connection`),
não há fila offline — decisão pendente do dono (contexto `regras/manual/regras.md` §8-9).

### 4.4 Conexão WhatsApp — três níveis
Nível 0 (queda rápida, só aviso amarelo na tela) → Nível 1 (reconexão esgotou ou celular desvinculado: push+e-mail
obrigatório a admin e supervisores; **só admin** escaneia QR) → Nível 2 (>1 h: aviso de hora em hora ao admin; campanhas
pausadas retomam ao voltar). Sonda a cada 5 min (`connection-health-check`). [REAL] (PR #2677).

### 4.5 Campanha Talk X — `talkx_campaigns.status`
`draft → scheduled → sending ⇄ paused → completed` ou `cancelled`. Ações `start/pause/cancel` em
`transition_talkx_campaign` (`supabase/migrations/20260930650000_talkx_v12_server_lifecycle_events.sql:49-110`);
`completed` automático quando não sobra destinatário (`complete_talkx_campaign_if_drained`). Destinatário:
`pending → sending → sent → delivered` / `failed` / `skipped` / `outcome_unknown` / `cancelled`. Primeiro disparo pede
confirmação e só admin/supervisor confirma; retomar é um clique (decisão 13/11).

### 4.6 Multiplix — `multiplix_dispatches.status`
`draft → scheduled → sending ⇄ paused → completed` / `failed` / `cancelled`; itens `pending → sending → sent → delivered →
read` / `failed` / `failed_transient` / `skipped` / `cancelled` / `outcome_unknown` (contexto `regras/07…` E.1).

### 4.7 Fila de sincronização com SINGU — `crm_sync_outbox.status`
`pending → processing → succeeded` ou `failed → dead_letter`. **Parada**: 474 itens nunca tentados (ver §6.2).

### 4.8 Outros
Tarefa (`conversation_tasks.status`, livre), mensagem agendada (`scheduled_messages.status`, livre), consentimento
`unknown/granted/revoked`, chamada (`calls.status`: ringing, answered, missed, busy, declined, cancelled, ended, failed),
convite de departamento (pending/accepted/expired/revoked).

---

## 5. Perfis e permissões

Enum `app_role`: **admin · supervisor · agent** (`src/lib/appRole.ts:13`; `special_agent` excluído por decisão de 03/11).
Single-tenant: RLS = papel + propriedade (`can_edit_contact` = dono da conversa ou membro da fila).

| Papel | Pode | Não pode |
|---|---|---|
| **admin** | Tudo; **só ele** cria/remove conexões WhatsApp (QR), filas, usuários e papéis, horário comercial, SLA, limites de campanha, automações, chatbot, templates, blacklist, provedores de IA, bloqueio de IP/país; único que apaga em massa | — |
| **supervisor** | Tudo do atendente + vê e intervém em **qualquer** conversa (reatribui, muda status, encerra), configura SLA/automações/relatórios, amplia visibilidade de atendente, **dispara campanhas** | criar/apagar conexão, fila, usuário; config global |
| **agent** (atendente) | Suas conversas e da sua fila; cria contato, envia mensagem, tarefas, agendamentos, **rascunho** de campanha; exportar/baixar só com a flag `can_download` | ver conversa alheia; apagar contato/mensagem; mudar config; disparar campanha |

Permissões nomeadas extras: `multiplix.dispatch.create` (`navigation.service.ts:51`), `send_messages` (exigida por
`enqueue_outbound_message`). Fonte: contexto `regras/manual/regras.md` §2; `regras/10-ACESSO-E-SEGURANCA.md`.
**Lacuna:** a RLS de `whatsapp_connections` é só admin/supervisor, então o atendente comum vê "Disponível para supervisores"
e não enxerga a saúde da própria linha (`docs/CAPACIDADES.md:47-56`).

---

## 6. Integrações

### 6.1 WhatsApp (Evolution GO) — [REAL]
- **Entrada:** Evolution GO (Hostinger) → POST no `evolution-webhook` → `ingest_inbound_message` → `messages`/`contacts`
  → tela em tempo real (Supabase Realtime). Prova: 10.089 mensagens em 7 dias (`docs/PRONTO_PRODUCAO.md:46`).
- **Saída:** tela → `enqueue_outbound_message` → `message-delivery` → Evolution `/send/*` com `EVOLUTION_INSTANCE_TOKEN`.
- Rotas GO↔v2 traduzidas em `supabase/functions/_shared/evolution-go-routes.ts`. Instância `PRINCIPAL`.
- Respostas dadas pelo **celular** também chegam (como "espelhadas") — é por isso que o histórico fica completo mesmo sem
  ninguém usar a tela.

### 6.2 SINGU (cadastro de clientes) — leitura [REAL], escrita **[PARCIAL — parada]**
- **Lê do SINGU** (`pgxfvjmuubtbowutlide`) pela edge `crm-integration`: ficha 360° por telefone, inteligência do contato,
  painel lateral, empresas por lote de telefones, busca avançada (vendedor, ramo, segmento RFM), nomes de empresas/cargos
  para o formulário, e público do Multiplix (`multiplix-audience`). Allowlist de 40 tabelas em
  `_shared/crm-integration-contract.ts:9-19`.
- **Escreve no SINGU**: (a) campos limitados de `companies` e `contacts` (`MUTABLE_FIELDS`, `crm-integration-contract.ts:23-34`);
  (b) **interação do atendimento** ao encerrar conversa: `conversation_closures` → `crm_sync_outbox` → cron
  `crm-sync-outbox` (2 min) → RPC externa `sync_interaction_from_zapp` (canal, direção, assunto, resumo, sentimento,
  nº de mensagens, atendente, id da conversa) — `supabase/functions/crm-integration/index.ts:55-85`.
- **Estado real (06/12/2026):** a fila está **parada**: 474 itens `pending` nunca tentados, o mais antigo de ~70 dias,
  porque faltam os segredos `crm_sync_outbox_url` e `crm_sync_outbox_cron_secret` no cofre; o cron roda e "sai sem
  fazer nada" (commit `1d57bbfdf48`, PR #3708). Ou seja: **nenhum atendimento do Zapp chega ao histórico do cliente no
  SINGU hoje.** Além disso, sem encerramento de conversa na tela, quase nada entra na fila.
- Vínculo contato Zapp ↔ SINGU: `crm_contact_links` por telefone normalizado.

### 6.3 Outros sistemas mandando mensagem ao cliente PELO Zapp — **NÃO EXISTE** ([PLANEJADO])
- `public-api` desligada (410). `evolution-api` e `message-delivery` exigem **usuário logado** do Zapp (401 sem JWT) e
  `enqueue_outbound_message` exige `auth.role()='authenticated'` + permissão `send_messages`.
- **Plano** "Gateway de Mensagens (WhatsApp + SMS SMSDev)", 102 etapas, 22/11/2026, PR #3318 (só documento):
  `POST /functions/v1/integration-send` com `x-zapp-key` + `Idempotency-Key`, canal `auto` (WhatsApp com SMS de reserva),
  contato encontrado/criado no Zapp, resposta do cliente cai na fila do departamento, e o sistema de origem recebe
  webhook assinado (HMAC) de cada status e resposta. **Primeiro cliente previsto: Promo Supply V2** (fornecedores e
  motoristas). Nenhuma edge `integration-*`/`sms-*` existe (`ls supabase/functions`).
  Fonte: `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md:1-80`; cópia no acervo
  `~/Acervo-IA/projetos-claude/Adm01/PROMO SUPPLY V2 - INTEGRAÇÃO - FORNECEDORES/docs/claude-PLANO_ZAPP_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`.
- **Lalamove V2** já tem um "canal Zapp" pronto do lado dele (`Lalamove_V2/supabase/functions/_shared/channels/zapp.ts`)
  que chama `${ZAPP_API_URL}/messages/send-text` e `/messages/send-media` e um `zapp-callback` — **endpoints que não
  existem no Zapp**. Sem `ZAPP_API_URL` o canal fica "ausente" e o Lalamove cai na Evolution direta (comentário do próprio
  arquivo, linhas 1-12). [PARCIAL do lado Lalamove / inexistente do lado Zapp]

### 6.4 Quem fala com o WhatsApp SEM passar pelo Zapp (realidade de 06/12)
| Sistema | Como | Evidência |
|---|---|---|
| Promo Champions V2.1 | edge `send-multichannel-message` chama Evolution `/message/sendText/{instance}` direto (também Twilio etc.) | `Promo_Champions_V2.1/supabase/functions/send-multichannel-message/index.ts:151-170` |
| Loggi Flow V2 | **notificação automática de status de entrega ao cliente**: gatilho `entregas_notify_client_status` → `notify-client-status` → `whatsapp-notification` → `evolution-whatsapp` (instância padrão `PRINCIPAL`) | `Loggi_Flow_V2/supabase/functions/notify-client-status/index.ts:1-8`; `evolution-whatsapp/index.ts:21-25,70-71` |
| Lalamove V2 | `send-notification` → Evolution direta (instância padrão `lalamove`) | `Lalamove_V2/supabase/functions/send-notification/index.ts:1270-1337` |
| Departamento Pessoal V3 | `whatsapp-send` / `distribuir-holerites` → Evolution com URL/chave por empresa | `Departamento_Pessoal_V3/supabase/functions/whatsapp-send/index.ts:9-12,106` |
| SINGU V2 | `evolution-api`, `evolution-bitrix-connector`, `smart-notify` | `Singu_V2/supabase/functions/evolution-api/index.ts` (+ demais) |
| Sentinela V2 | `send-whatsapp` | `Sentinela_V2/supabase/functions/send-whatsapp/index.ts` |
| Fator X V2 | serviço de saída com 4 provedores (Twilio/Meta/Z-API/Evolution) — agentes de IA | `Fator_X_V2/src/services/whatsappOutboundService.ts:2-22` |

Consequência: mensagens automáticas (ex.: status de entrega do Loggi) **só aparecem no Zapp se** saírem pelo mesmo número
`PRINCIPAL` e voltarem pelo webhook como mensagem "espelhada" — **NÃO VERIFICADO** (não confirmei se Loggi usa a mesma
URL/instância da Evolution GO do Zapp; só o nome padrão coincide). **Não existe notificação de status de pedido saindo
do Zapp** (grep por pedido/order_status em `src/` só acha copiloto, Talk X e a aba de "vendas" a ser removida).

### 6.5 Demais integrações
| Integração | Direção | Status | Evidência |
|---|---|---|---|
| **Promo Gifts V4** (catálogo) | Zapp lê produtos/variações/categorias/fornecedores e envia ao cliente | [REAL] código | `supabase/functions/promogifts-catalog/index.ts:379-383` |
| **Gmail** (e-mail do atendente) | OAuth, sincronização incremental (cron 5 min), envio, webhook push | [REAL] código; nº de contas NÃO VERIFICADO | edges `gmail-*` |
| **Bitrix24** | criar lead a partir da conversa, sync de contatos, chamadas/gravações | [PARCIAL] — falta `BITRIX_WEBHOOK_URL` para gravação; será aposentado | `bitrix-api/index.ts:6-14,120`; `docs/CAPACIDADES.md:22` |
| **Meta Cloud API** (WhatsApp oficial) | webhook `whatsapp-webhook` | [PARCIAL] NÃO VERIFICADO | `supabase/functions/whatsapp-webhook/index.ts` |
| **Meta CAPI** (conversões de anúncio) | vista `meta-capi` | [PARCIAL] (menu "Em Desenvolvimento") | `navigation.service.ts:146-150` |
| **ElevenLabs** (voz) | TTS/STT/efeitos/troca de voz | [REAL] código | edges `elevenlabs-*` |
| **Provedores de IA** (Gemini/GPT etc.) | copiloto, resumos, classificação | [REAL] com falhas de orçamento | `ai-proxy`, `ai_providers` |
| **Mapbox** | mapa de contatos | [REAL] | `get-mapbox-token`; servidor `03 - APIs e Integrações\MapBox - Api` |
| **SMS (SMSDev)** | reserva do WhatsApp | [PLANEJADO] | plano do gateway |
| **Champions / Finance / Supply / Design / Loggi** | nenhuma integração direta com o Zapp | — | grep `tnnnlkbymytvtqngbbqh|zapp` nesses repos = 0 (exceto Lalamove) |

---

## 7. Linha do tempo do Zapp no processo da empresa

| Etapa do fluxo | O Zapp entra? | Gatilho de entrada | Passos no Zapp | Quem | Saída |
|---|---|---|---|---|---|
| Prospecção / 1º contato | Sim | Cliente escreve no WhatsApp; ou campanha Talk X/Multiplix | Conversa nasce `waiting` → distribuída a atendente/fila → `open`; ficha 360° do SINGU ao lado | Vendedor/atendente; supervisor | Lead qualificado (só como "resultado" do encerramento) |
| Orçamento | Parcial | Cliente pede preço | Atendente manda **cartão de produto** do catálogo Promo Gifts; o orçamento em si é feito no Promo Gifts/Champions | Vendedor | Nenhuma ponte automática para Champions/Gifts |
| Aprovação / formalização | Não (hoje) | — | A formalização é por **e-mail** (fluxo aprovado); o Zapp tem módulo de e-mail Gmail, mas não registra "pedido aprovado" | — | — |
| Produção / compras / logística | Não | — | Avisos ao cliente saem **direto da Evolution** pelos sistemas Loggi/Lalamove, não pelo Zapp | — | — |
| Pós-venda / satisfação | Sim (parcial) | Encerramento da conversa | CSAT/NPS, tarefa de follow-up, interação enviada ao SINGU (**parada**) | Atendente/CS | Histórico no SINGU (não chega hoje) |
| Fornecedores e transportadoras | Sim (contatos tipados) | Compras/Logística conversam no mesmo número | Contato tipo fornecedor/transportadora; Multiplix para disparo a fornecedores | Compras, Logística | Gateway para Promo Supply **planejado** |

---

## 8. Planejado e não feito / lacunas / conflitos

1. **API de mensagens para outros sistemas** (gateway `integration-send` + SMS + webhooks de status) — [PLANEJADO], 102 etapas, 0 feitas.
2. **Fluxos críticos quebrados** (lista fechada `docs/PRONTO_PRODUCAO.md`): fluxo 5 (inbox: atribuição/transferência/
   fechamento — PR #3458 aguardando DDL) e fluxo 8 (filas — PR #3476 aguardando DDL); fluxos 1 e 7 sem prova E2E.
3. **Sincronização Zapp → SINGU parada** (segredos ausentes; decisão do dono).
4. **Equipe não usa a tela** (3 envios/semana pela tela): o valor do sistema depende de "um dia de atendimento caber na tela".
5. **LGPD**: exclusão definitiva de contato (art. 18) **pendente** (hoje soft-delete). **Conflito interno:** a regra do dono
   (03/11) diz "dados de atendimento não expiram", mas a migration `20261128190000_lgpd1_expurgo_por_prazo.sql:2,55-58`
   cria expurgo/anonimização de contatos e mensagens após **730 dias** e o último commit da main (#3702) faz esse expurgo
   rodar. Precisa de decisão do dono.
6. **Arquivamento automático após 30 dias** — pendente (sem job).
7. **SLA**: push/e-mail e pausa fora do horário pendentes; padrão `business_hours_only=true` em campanha pendente.
8. **Multiplix**: 11/200 etapas; RPCs no SINGU não versionadas em nenhum repo.
9. **Fila offline** quando o WhatsApp cai — decisão pendente (A falhar / B guardar).
10. **Módulo Pagamentos** (`payment_links`, `contact_purchases`, aba "Vendas" do inbox) — remoção decidida, ainda no código.
11. **Requisitos originais 2024** (planilha "Requisitos Faltantes Guilherme", contrato Zappweb): fixar conversa, busca em
    mensagens, notas privadas, encaminhar, figurinhas, reações, localização, respostas rápidas por fila, painel com 4
    contadores, chat interno, campanhas por carteira, supervisor com acesso total, integração Asaas. A maioria hoje existe
    no V2 (figurinhas, reações, notas, Teams, supervisor, Talk X); **Asaas e exportação para Excel não** (exportar foi
    proibido pela regra "nenhuma informação sai do sistema"). Fonte: `40 - SISTEMAS\Zapp Web\01 - Ideias e Requisitos\
    Zapp Web - material 2024\Execução Contrato\Requisitos Faltantes Guilherme.xlsx`.
12. **Desejos de 2023-24** (planilha "Zapp Web - Melhorias"): envio em massa por ramo, tag, vendedor, aniversário, cidade
    atendida por transportadora, ramo/produto de fornecedor — parcialmente coberto por Talk X/Multiplix.
13. **Conflitos de responsabilidade:**
    - **Carteira**: Zapp tem `client_wallet_rules` (atendente ↔ conexão) e reabre conversa com o "mesmo atendente"; o SINGU
      tem carteira por vendedor. Não há sincronização: a "carteira" do Zapp não lê a do SINGU.
    - **Contatos**: Zapp tem 4.346 contatos próprios (inclui fornecedor, transportadora, colaborador) criados por telefone;
      o SINGU é o cadastro mestre de empresas/contatos de cliente. Vínculo só por telefone (`crm_contact_links`).
    - **Negócios/pipeline**: `sales_deals` local no Zapp × pedido no Champions.
    - **WhatsApp**: Champions, Loggi, Lalamove, DP, Singu, Sentinela, Fator X enviam direto pela Evolution (§6.4).
    - **Dois "Zapp" em produção**: `zappweb.app.br` aponta para a V3, enquanto a definitiva é a V2 em `zapp-web-v2.vercel.app`.

---

## 9. Equivalente no Bitrix24 (e antes dele)

- **Bitrix24 Contact Center / Canais Abertos** (WhatsApp/telefone/e-mail atendidos dentro do CRM) e **Bitrix CRM Marketing**
  (disparos) → substituídos por Inbox + Filas + Talk X/Multiplix do Zapp. O próprio Zapp ainda tem ponte Bitrix
  (`bitrix-api`: `create_lead_from_conversation`, `sync_contacts`; telefonia com gravação do Bitrix).
- **Antes do Bitrix**: a "Principal Plataforma de Bate Papo" era o **Polichat** (planilha `Projeto Integração Whatsapp 2023 -
  Promo Brindes.xlsx`: Polichat = principal; Bitrix24 = "Ferramenta de Marketing / Plano B"). As etiquetas do Polichat
  classificavam fornecedores por técnica de gravação/fabricação (`Etiquetas - Polichat.xlsx`) — origem dos tipos de
  contato fornecedor/prestador do Zapp.
- Em 2024 houve **contrato de desenvolvimento "Zappweb"** com terceiro (pasta `Execução Contrato`: contrato e anexos
  assinados em 05/08/2024; conteúdo dos PDFs NÃO LIDO).

---

## 10. Zapp Web V3 — o que é e por que existe (seção curta)

| Item | Valor | Evidência |
|---|---|---|
| Repo | `adm01-debug/Zapp_Web_V3` (privado), clone `~/projetos/Zapp_Web_V3`; último commit `bf7c175dd` 2026-12-01 | `git log` |
| Produção | `https://zapp.atomicabr.com.br` (e `zappweb.app.br` serve a V3 segundo a V2) | `Zapp_Web_V3/CLAUDE.md` ("Produção"); `Zapp_Web_V2/docs/agentes/vercel-deploy.md:12` |
| Banco | Supabase **self-hosted** na VPS AtomicaBR (Docker Swarm, PG 15.8, schema `zapp` com 312 tabelas; dados WhatsApp no schema `evo`); `config.toml` aponta `uqysyzndkfiwfztbqvsl` (Lovable) | `Zapp_Web_V3/AGENTS.md:107-125`; memória `Ti01/areas/zapp-web-v3.md`; `Zapp_Web_V3/supabase/config.toml` |
| WhatsApp | Evolution API v2 (Baileys) instância `wpp2` no Swarm da AtomicaBR, ingestão por **RabbitMQ** (repo Evolution_Api_Stack) | `Zapp_Web_V3/DECOUPLING.md:1-60` |

**Por que existe:** nasceu em mai/2026 como linha paralela "self-hosted" do Zapp (V1 → V2 → V3 criados em 10, 18 e 20/05/2026
— `~/Acervo-IA/sistemas/zapp-web/LEIAME.md`, tabela de repositórios), com redesign do chat, schema `zapp` e infraestrutura
própria na VPS. A V2 recebeu depois as funções da V3 por "auditorias de paridade" (memórias de 12-13/10: paridade de
docs/UI da V3 → cartões na V2). **Relação hoje:** a V2 é a definitiva (decisão do dono); a V3 segue no ar e recebendo
manutenção (commit de 01/12), com número/instância de WhatsApp e banco **diferentes** dos da V2. **NÃO VERIFICADO:** se as
duas atendem o mesmo número de WhatsApp e se a V3 tem usuários ativos. Recomendação de manual: tratar V3 como legado em
desligamento e apontar `zappweb.app.br` para a V2 (pendência listada em `vercel-deploy.md:44-46`, item 4).

---

## 11. Evolution_Api_Stack — infraestrutura de WhatsApp (seção curta; repo NÃO deve ser alterado)

| Item | Valor | Evidência |
|---|---|---|
| Repo | `adm01-debug/evolution-stack` (clone `~/projetos/Evolution_Api_Stack`), último commit `0127c55` 2026-11-30 | `git log` |
| Ordem do dono | **Não trabalhar nele** (nem commit/branch/PR) — só ler | `~/.claude/projects/-mnt-c-Users-Joaquim-Ataides/memory/nao-trabalhar-evolution-api-stack.md` |
| O que é | Infra pura da Evolution API v2 (Baileys): servidor (stack 25), PostgreSQL 14 (stack 20), **RabbitMQ** (exchange `evolution`, filas `wpp2.*`), consumer Python (stack 113, 2 réplicas) que faz POST assinado (HMAC) para a edge `evolution-webhook` do Supabase self-hosted, watchdogs, purge, backup pgBackRest, observabilidade (Grafana/Loki/Prometheus), Redis | `Evolution_Api_Stack/AGENTS.md` §1.1; `stacks/*.yml` |
| Regras de projeto | webhook direto **desabilitado** — RabbitMQ é o caminho único; filtros de reação/edição no consumer são de propósito | `AGENTS.md` §1.2 |
| Quem consome | **Zapp Web V3** (fronteira em `docs/BOUNDARY-zapp.md`: gateway com 12 verbos — sendText, sendMedia, sendSticker, connectionState, QR, restart, fetchInstances, findGroups, whatsappNumbers, foto de perfil) | `docs/BOUNDARY-zapp.md:1-40` |
| Relação com a V2 | **Nenhuma direta.** A V2 usa outra Evolution: **Evolution GO** na VPS **Hostinger**, instância `PRINCIPAL`, que posta direto no `evolution-webhook` (a GO não assina HMAC; a edge usa credencial alternativa) | `Zapp_Web_V2/docs/agentes/evolution-go.md:5-12`; `Zapp_Web_V2/supabase/functions/evolution-webhook/index.ts:124-160` |

Ou seja, há **duas infraestruturas de WhatsApp** em paralelo: Evolution v2/Baileys+RabbitMQ (AtomicaBR, para V3) e
Evolution GO (Hostinger, para V2 — e, pelo nome da instância, provavelmente Loggi). Análises da Evolution no servidor:
`40 - SISTEMAS\Zapp Web\03 - APIs e Integrações\Evolution - Api\Evolution_API_Analise_Completa.md` (mar/2026, não lido por
inteiro).

---

## 12. Fontes consultadas

- Repo Zapp_Web_V2 (`origin/main` `5c98993e0bd`): `AGENTS.md`, `ESTADO.md`, `FEATURE_REGISTRY.md`, `README.md`,
  `docs/PRONTO_PRODUCAO.md`, `docs/CAPACIDADES.md`, `docs/DISTRIBUTION-FALLBACKS.md`, `docs/agentes/{regras-dominio,evolution-go,vercel-deploy}.md`,
  `docs/integracoes/PLANO_GATEWAY_MENSAGENS_SMS_102_ETAPAS.md`, `docs/multiplix/{ARQUITETURA,AUDITORIA_IMPLEMENTACAO_MULTIPLIX_2026-09-29}.md`,
  `src/services/navigation.service.ts`, `src/pages/ViewRouter.tsx`, `src/components/inbox/CloseConversationDialog.tsx`,
  `src/components/inbox/chat/ConversationTabs.tsx`, `src/components/queues/queueDistribution.ts`,
  `src/components/contacts/contactTypeConfig.tsx`, `src/lib/multiplix-frase.ts`,
  `supabase/functions/{public-api,crm-integration,_shared/crm-integration-contract.ts,multiplix-audience,promogifts-catalog,bitrix-api,external-db-proxy,whatsapp-webhook,evolution-webhook}/…`,
  migrations `20261129161000_ia108_transfer_registra_posse.sql`, `20260930650000_talkx_v12_server_lifecycle_events.sql`,
  `20261128190000_lgpd1_expurgo_por_prazo.sql`; commit `1d57bbfdf48` (#3708).
- Branch gerada `origin/contexto` (`e3bbc5f29dc`): `docs/contexto/00-INDEX.md`, `codigo/{INDEX.md,rotas.json,edge-functions.json,banco.json}`,
  `regras/{07-REGRAS-DE-NEGOCIO.md,manual/regras.md}`.
- Outros repos (grep pontual): `Lalamove_V2/supabase/functions/_shared/channels/zapp.ts`, `…/send-notification/index.ts`;
  `Loggi_Flow_V2/supabase/functions/{notify-client-status,evolution-whatsapp}/index.ts`;
  `Promo_Champions_V2.1/supabase/functions/send-multichannel-message/index.ts`; `Departamento_Pessoal_V3/supabase/functions/whatsapp-send/index.ts`;
  `Fator_X_V2/src/services/whatsappOutboundService.ts`; `*/supabase/config.toml` (IDs de projeto).
- Zapp_Web_V3: `AGENTS.md`, `CLAUDE.md`, `DECOUPLING.md`, `ESTADO.md`. Evolution_Api_Stack: `AGENTS.md`, `docs/BOUNDARY-zapp.md`, `stacks/`.
- Acervo: `~/Acervo-IA/sistemas/zapp-web/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`;
  `~/Acervo-IA/memorias-claude/{Ti10,Ti01}/areas/zapp-web-v2.md`, `Ti01/areas/zapp-web-v3.md`; busca `buscar "integration-send"`.
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Zapp Web\` — `LEIA-ME.txt`; `01 - Ideias e Requisitos\Zapp Web - material 2024\`
  (`Zapp Web - 1.xlsx`, `Zapp Web - Melhorias.xlsx`, `Modelagem - ZappWeb.xlsx`, `Projeto Integração Whatsapp 2023 - Promo Brindes.xlsx`,
  `Etiquetas - Polichat.xlsx`, `Provedor Oficial Whatsapp BSB.xlsx`, `Execução Contrato\Requisitos Faltantes Guilherme.xlsx`);
  listagem de `03 - APIs e Integrações` (Evolution, Google Auth, MapBox). `02 - Planos e Análises` está **vazia**.
  Não abertos: `04 - Dados`, `_Credenciais`, arquivos de credencial em `03`, PDFs do contrato.
