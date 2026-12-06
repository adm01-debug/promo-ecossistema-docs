# Dossiê — Fuxico V2 (rastreador de e-mail do vendedor)

> Levantamento somente-leitura em 06/12/2026. Referências `arquivo:linha` relativas a `~/projetos/Fuxico_V2`
> (clone espelho da `main`), salvo indicação. Banco de produção **não foi consultado** (regra do brief): estado de
> dados/runtime é **NÃO VERIFICADO**.
> Legenda: **[REAL]** implementado e ligado · **[PARCIAL]** existe mas incompleto, simulado ou sem consumidor ·
> **[PLANEJADO]** só em plano/doc/conversa.

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | **Fuxico V2** — "FUXICO — Email Tracking System"; rodapé "FUXICO by Promo Brindes" | `README.md:1`; `docs/agentes/regras-dominio.md` |
| O que é, em uma frase | **Rastreador de e-mails enviados pelo vendedor no Gmail**: avisa quando o cliente abriu, clicou num link, abriu um documento ou encaminhou o e-mail | `docs/agentes/regras-dominio.md` ("Rastreamento e analytics de e-mail para vendas/CRM") |
| **NÃO é** | Comunicação interna, chat entre colaboradores, mural, intranet. Nenhuma tela ou tabela de mensagens entre funcionários existe (as 139 tabelas são de rastreio, campanhas, segurança e integrações) | `src/integrations/supabase/types.ts`; rotas §3 |
| Repositório | `adm01-debug/Fuxico_V2`, branch `main`. Antecessor `adm01-debug/fuxico` (arquivado em 04/2026) | `~/Acervo-IA/sistemas/fuxico/LEIAME.md` (tabela de versões; lá consta "ativo, público" — a visibilidade atual é **NÃO VERIFICADA**) |
| Último commit da main | `d58d4d7b` — 2026-12-05 — "chore(types): regenerate Supabase types" | `git -C ~/projetos/Fuxico_V2 log -1 origin/main` |
| Tamanho | 20 rotas (10 públicas + 9 protegidas + `*`), **38 abas** dentro do `/dashboard`, **52 edge functions**, 230 migrations, 139 tabelas no `types.ts` (inclui partições), extensão Chrome com 10 chamadas ao backend | `src/App.tsx:86-169`; `src/components/dashboard/DashboardLayout.tsx:76-113`; `ls supabase/functions`; `chrome-extension/` |
| URL de produção | `https://fuxico-v2.vercel.app` (Vercel, projeto `fuxico-v2`) | `docs/agentes/` (deploy); `chrome-extension/config.js:14` (DASHBOARD_URL) |
| Projeto Supabase | **`xmyvefffgltlrobazrmg`** (oficial, "RESOLVIDO" na doc). Refs antigos `blopallcxuotfutblkoe` e `npjfwzzapbtcguoupozd` estão mortos | `docs/agentes/banco.md`; `chrome-extension/config.js:10`; `public/_redirects:6-7`; `index.html:51-52`. O `AGENTS.md` ainda tem texto desatualizado sobre o ref |
| Stack | Vite + React + TS, Supabase (Edge Deno, pg_cron, MV), extensão Chrome Manifest V3 injetada em `mail.google.com` | `chrome-extension/manifest.json:2-4,20,35,47` |
| Departamento dono | **Não definido**: `LEIA-ME.txt` do servidor diz "(a preencher)". Pelo uso, é ferramenta do **Comercial** (vendedores que prospectam/fazem follow-up por e-mail) | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fuxico\LEIA-ME.txt` |
| Quem usa (cargos) | Papéis do sistema: **`admin`** e **`user`** (vendedor). Mapeamento cargo→papel inexistente | enum `app_role` em `types.ts` |
| Situação no plano de desligamento do Bitrix | **Aposentar**: "O Fuxico V2 não captura lead; inventariar o repo e aposentar o que sobrar" (D8 — e-mail que vira lead passa a entrar pelo **Zapp Web V2**, ZA-21) | `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-14-Segunda_onda.md` (FU-01, FU-02, tabela de identidade) |

Uso real em produção (quantos vendedores com a extensão instalada, volume de e-mails rastreados): **NÃO VERIFICADO**.

---

## 2. Papel no ecossistema e fronteiras

**Como funciona, para quem não é dev.** O vendedor instala a extensão "FUXICO — Email Tracker" no Chrome. Ao
escrever um e-mail no Gmail, a extensão pede ao Fuxico um código de rastreio (`create-tracking`) e coloca no corpo
do e-mail uma imagem invisível de 1 pixel e troca os links por links do Fuxico. **Quem envia o e-mail é o próprio
Gmail** — o Fuxico não envia. Quando o cliente abre o e-mail, a imagem é carregada (`track-pixel`); quando clica,
passa pelo Fuxico (`track-link`) antes de chegar ao destino; documentos compartilhados contam visualização e
download (`track-document`). O vendedor vê no Gmail (ícones da extensão) e no painel web quem abriu, quantas vezes,
de onde (cidade/país), em que aparelho, e recebe alerta (navegador, Slack, Teams, webhook). O sistema também
descarta "auto-aberturas" (o próprio vendedor abrindo) e robôs de antivírus.

Em cima do rastreio, o painel oferece: pontuação de interesse do contato (lead scoring), lembretes de follow-up,
sugestão de assunto e texto de follow-up por IA, relatórios agendados, teste A/B de assunto, sequências de
e-mails, enquetes, assinatura eletrônica de documento, certificado de entrega, descadastro (LGPD) e sincronização
com Bitrix24.

**Fronteiras — o que NÃO é dele:**
- **Captura de lead por e-mail** (5.385 leads/ano hoje criados pelo Bitrix a partir de e-mail): decidido que vai para
  o **Zapp Web V2** (D8, FU-01). O Fuxico não cria lead em lugar nenhum além do Bitrix (opcional).
- **Envio de e-mail marketing / disparos**: as telas de campanha em massa, lote e sequência **não enviam**
  (§3.4) — não substituem ferramenta de e-mail marketing.
- **Cadastro de cliente/empresa** (SINGU), **pedido** (Champions), **comunicação interna** (nenhum sistema
  analisado aqui; o Fuxico não tem chat interno).
- Não participa de orçamento, OS, compra, produção, faturamento ou expedição.

---

## 3. Funcionalidades exaustivas

### 3.1 Rotas públicas (10) — `src/App.tsx:86-95`

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/` | Index | Página inicial / apresentação | [REAL] |
| `/auth` | Login/cadastro | E-mail/senha (`supabase.auth.signUp/signInWithPassword`) e Google via Lovable | [REAL] (`src/contexts/AuthContext.tsx:68-83`); Google fora do Lovable **NÃO VERIFICADO** |
| `/pricing` | Preços | Planos (marketing — produto pensado como SaaS) | [PARCIAL] (estático) |
| `/privacy` | Privacidade | Política de privacidade | [REAL] |
| `/forgot-password`, `/reset-password`, `/verify-email` | Senha e e-mail | Fluxo padrão de conta | [REAL] |
| `/mfa-verify` | MFA | Verificação em 2 fatores (edge `totp`) | [REAL] |
| `/sign/:token` | Assinar documento | Página pública para o **cliente** assinar documento enviado pelo vendedor (edges `sign-document`, `generate-signed-document`) | [REAL] |
| `/poll/:id` | Votar em enquete | Página pública para o **cliente** responder enquete inserida no e-mail (edge `vote-poll`) | [REAL] |

### 3.2 Rotas protegidas (9 + `*`) — `src/App.tsx:98-169` (`PrivateRoute`)

| Rota | Tela | Status |
|---|---|---|
| `/dashboard` | Painel com 38 abas (§3.3) | [REAL] |
| `/settings` | Configurações do usuário e notificações (abriu, clicou, viu documento, baixou documento — `src/pages/Settings.tsx:539-557`) | [REAL] |
| `/security` | Segurança da conta | [REAL] |
| `/permissions` | Matriz de permissões (`permission_type`) | [REAL] |
| `/roles` | Papéis (admin/user) | [REAL] |
| `/two-factor-auth` | Ativar 2FA | [REAL] |
| `/tracking` | Detalhe de rastreio | [REAL] |
| `/audit` | Auditoria | [REAL] |
| `/admin/observability` | Observabilidade (admin) | [REAL] |
| `*` | Não encontrada | [REAL] |

### 3.3 Abas do `/dashboard` (38) — `DashboardLayout.tsx:76-113`; menu em `DashboardSidebar.tsx:191-277`

| Grupo do menu | Aba (id) | O que faz | Status |
|---|---|---|---|
| Visão Geral | Início (`home`) | Resumo: enviados, abertos, cliques, taxa | [REAL] (MV `email_stats_mv`) |
| Rastreamento | Emails (`emails`) | Lista de e-mails rastreados e eventos | [REAL] |
| | Links (`links`) | Links rastreados avulsos (`track-standalone-link`) | [REAL] |
| | Documentos (`documents`) | Documento com link rastreado, marca d'água em PDF, validade | [REAL] |
| | Agendamento (`scheduling`) | Relatórios agendados por e-mail (Resend) | [REAL] (único envio real de e-mail do sistema, ver §6) |
| | Histórico (`tracking_history`) | Linha do tempo de eventos | [REAL] |
| Analytics | Relatórios (`reports`), Analytics Avançado (`analytics`), Tempo Real (`realtime`), Geo Analytics (`geo`), Tendências (`trends`), Benchmark (`benchmark`) | Gráficos de abertura/clique por período, hora, país/cidade, aparelho | [REAL] — conteúdo de benchmark (comparação com "mercado") **NÃO VERIFICADO** |
| | Otimizador IA (`ai-optimizer`), Insights IA (`insights`) | Sugestão de assunto/horário e insights por IA (Lovable AI) | [PARCIAL] — usam gateway de IA do Lovable (`suggest-subject`, `generate-followup`, `ai-insights`); funcionamento após saída do Lovable **NÃO VERIFICADO** |
| Engajamento | Lead Scoring (`leads`) | Pontuação 0–100 por contato (`contact_scores`: aberturas, cliques, bounces) | [REAL] |
| | Segmentação (`segmentation`) | Grupos de contatos por engajamento | [REAL] |
| | Follow-up (`followup`) | Lembretes "não abriu em X dias" (`follow_up_reminders`) | [REAL] |
| | Sequências (`sequences`) | Cadência de e-mails com passos e condições | [PARCIAL] — **marca como enviado sem enviar** (§3.4) |
| | Campanhas (`campaigns`) | Agrupa e-mails rastreados por campanha | [REAL] (agrupamento) |
| | Enquetes (`polls`) | Enquete embutida no e-mail, voto na página pública | [REAL] |
| | Teste A/B (`abtesting`) | Variações de assunto, promoção automática do vencedor (cron `ab-test-auto-promote`) | [PARCIAL] — distribuição depende de envio que o sistema não faz |
| | Exclusão (`unsubscribe`) | Lista global de descadastro (LGPD) | [REAL] (`unsubscribed_emails`, edge `unsubscribe`) |
| Entregabilidade | Reputação (`deliverability`) | Checagem SPF/DKIM/DMARC do domínio | [REAL] (edge `check-deliverability`) |
| | Alertas Bounce (`bouncealerts`) | E-mails devolvidos (extensão reporta via `report-bounce`) | [REAL] |
| | Push Notif. (`push-notifications`), Histórico (`notifications`) | Notificações no navegador | [REAL] |
| Administração | Templates (`templates`), Feature Flags (`featureflags`), Segurança (`audit`), Usuários (`users`), Configuração (`config`) | Modelos de e-mail, liga/desliga funções, auditoria, gestão de usuários (`admin-rpc`), configuração | [REAL] |
| Integrações | Slack/Teams (`integrations`) | Alerta de abertura no Slack/Teams | [REAL] (Slack: `send-slack-notification`, `alert-dispatcher`) |
| | Bitrix24 (`bitrix`) | Configura webhook do Bitrix; lista contatos, atividades e negócios do Bitrix; sincroniza | [REAL] (§6) |
| | WhatsApp (`whatsapp`) | Formulário que salva configuração em `whatsapp_configs` | [PARCIAL] — **nenhuma edge lê a configuração**; nada é enviado por WhatsApp (`src/hooks/use-whatsapp-config.ts:47-77`; `grep whatsapp_configs supabase/functions` = 0) |
| | Webhooks (`webhooks`) | Envia eventos (aberto/clicado) a URL externa com assinatura e reenvio | [REAL] (`webhook-dispatch`, `webhook-retry-worker`) |
| | API & Zapier (`api-keys`) | Chaves de API e gatilho Zapier | [REAL] (`zapier-webhook`) |
| | Domínio próprio (`custom-domains`) | Domínio personalizado para os links de rastreio | [REAL] (`verify-custom-domain`) |

### 3.4 Funções que parecem enviar e-mail, mas não enviam

| Função | O que de fato faz | Evidência |
|---|---|---|
| Envio em massa (`send-mass-email`) | Só grava a campanha em `mass_email_campaigns` com status `queued`. **Nenhum processo consome essa fila** | `supabase/functions/send-mass-email/index.ts:50` |
| Envio em lote (`send-batch-emails`) | Cria o rastreio e **devolve o corpo do e-mail já com o pixel** para quem chamou; não envia | `supabase/functions/send-batch-emails/index.ts:59-109` |
| Sequências (`process-sequences`) | Para cada passo vencido, cria `tracked_emails` e grava a execução com `status: 'sent'` e avança o contato para o próximo passo — **sem nenhum envio** (sem fetch, SMTP ou Gmail). É disparado por botão (`SequencesTab.tsx:77`); sem cron | `supabase/functions/process-sequences/index.ts:200-225` |
| Mala direta (`send-mail-merge`), pedido de assinatura (`send-signature-request`) | Sem chamada a provedor de e-mail | `grep "resend\|smtp\|gmail.googleapis"` só acha `process-scheduled-reports` |
| Login Google (`gmail-auth`) | Pede escopo **`gmail.readonly`** (leitura) + e-mail do usuário — não tem permissão de envio | `supabase/functions/gmail-auth/index.ts:25` |

Conclusão: o único caminho de envio real é o **Gmail do vendedor** (com a extensão). Sequências, massa, lote e A/B
geram números de "enviado" que não correspondem a e-mails saídos. **Risco de relatório enganoso.**

### 3.5 Edge functions (52) — todas com `verify_jwt = false` (`supabase/config.toml`, 52 ocorrências)

Resumo por script em `~/projetos/_tmp/claude/manual/ps/hellofux/fuxico-edges.txt`.

| Edge | O que faz (1 linha) |
|---|---|
| ab-test-dispatch | Escolhe variante do teste A/B |
| admin-rpc | Operações de administração de usuários (checa papel admin) |
| ai-insights | IA: insights de engajamento |
| alert-dispatcher | Envia alertas (Slack) — cron a cada 5 min (`fuxico-dispatch-alerts`) |
| bitrix24-sync | Bitrix24: listar/sincronizar contato, criar negócio, registrar atividade, evento de e-mail (`crm.contact.list/add`, `crm.deal.add`, `crm.activity.add`) |
| check-deliverability | SPF/DKIM/DMARC do domínio |
| check-rate-limit | Limite de requisições |
| cleanup-security-data | Limpeza de dados de segurança |
| cold-archive-verifier | Verifica arquivamento frio (cron) |
| create-reminder | Cria lembrete de follow-up (extensão) |
| create-tracking | Cria código de rastreio do e-mail (extensão) |
| create-watermarked-pdf | PDF com marca d'água por destinatário |
| dsar-export | Atende pedido de titular LGPD (exportação dos dados do próprio titular) |
| generate-delivery-certificate | Certificado de entrega/abertura |
| generate-followup | IA: texto de follow-up (Lovable AI) |
| generate-signed-document | Gera documento assinado |
| geo-lookup | País/cidade pelo IP |
| get-config | Configuração da extensão |
| get-tracking-detail | Detalhe de um e-mail rastreado (extensão) |
| get-tracking-history | Histórico de eventos |
| get-tracking-stats | Estatísticas (extensão) |
| gmail-auth | OAuth Google (escopo só leitura) |
| health-check | Saúde do sistema |
| log-email-activity | Registra atividade de e-mail vinda da extensão |
| log-security-event | Evento de segurança |
| mcp-query | Consulta para servidor MCP |
| process-scheduled-reports | **Envia** relatórios agendados por e-mail (Resend) |
| process-sequences | Avança sequências (sem enviar — §3.4) |
| refresh-stats | Atualiza estatísticas |
| report-bounce | Registra devolução (extensão) |
| send-batch-emails | Prepara lote (sem enviar) |
| send-mail-merge | Mala direta (sem enviar) |
| send-mass-email | Enfileira campanha (sem consumidor) |
| send-push-notification | Notificação push no navegador |
| send-signature-request | Pedido de assinatura (sem envio de e-mail) |
| send-slack-notification | Mensagem no Slack |
| sign-document | Assinatura pelo destinatário |
| simulate-tracking-e2e | Simulação de rastreio ponta a ponta (teste) |
| suggest-subject | IA: sugestão de assunto (Lovable AI) |
| totp | 2FA |
| track-beacon | Evento de leitura por beacon |
| track-document | Visualização/download de documento |
| track-link | Clique em link (redireciona) |
| track-pixel | Abertura (imagem de 1 pixel) |
| track-standalone-link | Clique em link avulso |
| unsubscribe | Descadastro (LGPD) |
| verify-custom-domain | Verifica domínio próprio |
| vote-poll | Voto em enquete |
| webhook-dispatch | Envia evento a webhook externo |
| webhook-retry-worker | Reenvio de webhooks falhos (cron 2 min) |
| webhook-sequences | Gatilho externo de sequência |
| zapier-webhook | Integração Zapier |

**Crons declarados nas migrations:** `fuxico-dispatch-alerts` (5 min), `refresh_email_stats_mv_5min` /
`fuxico-refresh-email-stats-mv`, `webhook-retry-worker-2min`, `ab-test-auto-promote`, `cold-archive-verifier`,
`daily-health-score-snapshot`, `admin-rls-canary-full-daily`, retenção e partições. Se rodam em produção: **NÃO VERIFICADO**.

### 3.6 Tabelas principais (139 no `public`)

| Entidade | Tabela | Campos-chave |
|---|---|---|
| E-mail rastreado | `tracked_emails` | `tracking_id`, `user_id`, `sender_email`, `recipient_email`, `subject`, `campaign_id`, `delivery_status`, `bounce_*` |
| Evento | `tracking_events` (particionada) | `tracking_id`, `event_type` (open/click…), `ip_address`, `user_agent`, `link_url`, `is_self_open` |
| Link / documento | `tracked_links` (`original_url`, `click_count`), `tracked_documents` (`file_path`, `recipient_email`, `expires_at`) | — |
| Contato/interesse | `contact_scores` (`email`, `engagement_score`, `score_level`, `total_opens`, `total_clicks`, `total_bounces`) | — |
| Follow-up | `follow_up_reminders` (`tracking_id`, `reminder_days`, `status`) | — |
| Sequência | `email_sequences`, `sequence_steps`, `sequence_enrollments` (`contact_email`, `current_step`, `next_step_at`, `status`), `sequence_step_executions` | — |
| Campanha | `campaigns`, `mass_email_campaigns`, `email_batches`, `ab_tests` | — |
| Assinatura | `signature_requests`, signatários | — |
| Integrações | `bitrix24_config` (`webhook_url`, `auto_sync_contacts`, `auto_create_deals`, `auto_register_activities`, `default_deal_stage`), `webhook_configs`, `whatsapp_configs`, chaves de API | — |
| Acesso | `user_roles` (`role`), permissões | — |
| LGPD | `unsubscribed_emails`, `dsar_requests` | — |
| Estatística | MV `email_stats_mv` | — |

---

## 4. Ciclo de vida / estados

| Entidade | Estados | Gatilho | Evidência |
|---|---|---|---|
| E-mail rastreado | criado (`create-tracking`) → enviado pelo Gmail → eventos `open` / `click` / documento; `delivery_status` e bounce via `report-bounce` | Extensão no Gmail + abertura pelo cliente | `chrome-extension/`; edges `track-*` |
| Evento agregado | `sent` → `opened` → `clicked` / `bounced` / `unsubscribed` | Pixel/link/descadastro | MV `email_stats_mv` |
| Sequência | `draft` → `active` ↔ `paused` → `archived` | Vendedor | CHECK nas migrations |
| Inscrição em sequência | `active` → `completed` / `replied` / `bounced` / `unsubscribed` / `cancelled` (+ `paused`) | `process-sequences` (botão) | idem |
| Passo executado | `pending` → `sent` → `opened` / `clicked` / `replied` / `bounced` / `failed` | `process-sequences` grava `sent` sem enviar | `process-sequences/index.ts:221` |
| Pedido de assinatura | `draft` → `sent` → `in_progress` → `completed` / `cancelled` / `expired`; signatário `pending` → `viewed` → `signed` / `declined` | Vendedor e cliente (`/sign/:token`) | CHECK nas migrations |
| Teste A/B | `draft` → `running` → `completed` (+ `paused`) | cron `ab-test-auto-promote` | idem |
| Lembrete de follow-up | `pending` → `sent` / `opened` / `cancelled` | cron/alerta | idem |
| Campanha em massa | `queued` → `processing` → `completed` / `failed` / `cancelled` | **nunca sai de `queued`** (sem consumidor) | `send-mass-email/index.ts:50` |
| Lote | `processing` / `scheduled` → `completed` / `failed` / `cancelled` | — | CHECK nas migrations |
| Pedido LGPD | `pending` → `processing` → `completed` / `failed` / `expired` | `dsar-export` | idem |

---

## 5. Perfis e permissões

- Enum `app_role`: **`admin`**, **`user`**; enum `permission_type` com permissões finas; função `has_role`;
  edge `admin-rpc` para gestão de usuários (`types.ts`; `supabase/functions/admin-rpc/index.ts`).
- Cada vendedor vê os próprios e-mails rastreados (`user_id` nas tabelas principais; políticas RLS por usuário —
  conferência das policies em produção **NÃO VERIFICADA**).
- **Login próprio** (Supabase Auth do projeto `xmyvefffgltlrobazrmg`), autocadastro em `/auth`, Google via
  `@lovable.dev/cloud-auth-js` (`src/contexts/AuthContext.tsx:68-83`), 2FA por TOTP.
- **Não usa** cadastro de colaboradores/cargos do Departamento Pessoal V3 (0 referências a DP, colaborador,
  departamento no código).
- Todas as 52 edges estão com `verify_jwt = false` (validação de usuário feita dentro de cada função, quando feita).
  As edges de rastreio (`track-*`, `vote-poll`, `sign-document`, `unsubscribe`) precisam ser públicas por natureza.

---

## 6. Integrações

### Entradas

| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Gmail do vendedor (extensão Chrome) | Criação do rastreio, atividade, bounces, lembretes, leitura de estatísticas | 10 chamadas HTTP (create-tracking, track-pixel, track-link, track-document, get-tracking-stats, report-bounce, log-email-activity, get-config, get-tracking-detail, create-reminder) | [REAL] | `chrome-extension/manifest.json:20,35,47`; `chrome-extension/config.js` |
| Cliente (destinatário) | Abertura, clique, documento, voto, assinatura, descadastro | Pixel/link/páginas públicas | [REAL] | edges `track-*`, `/poll/:id`, `/sign/:token` |
| Google | Login e leitura de e-mail (escopo `gmail.readonly`) | OAuth | [PARCIAL] — uso efetivo da leitura **NÃO VERIFICADO** | `gmail-auth/index.ts:25` |
| Bitrix24 | Contatos, atividades e negócios exibidos na aba Bitrix | `bitrix24-sync` (`get_contacts` etc.) | [REAL] | `src/features/crm/hooks/use-bitrix24.ts:81-100,258-273` |

### Saídas

| Para onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| **Bitrix24** | Criar/achar contato pelo e-mail, criar negócio, registrar atividade "e-mail aberto" na linha do tempo do contato | `bitrix24-sync` com webhook do usuário em `bitrix24_config` (`crm.contact.*`, `crm.deal.add`, `crm.activity.add`) | [REAL] — chamada pela aba Bitrix; disparo **automático** a cada abertura (opções `auto_*`) **NÃO VERIFICADO** | `supabase/functions/bitrix24-sync/`; `BitrixTab.tsx:30-392` |
| Slack / Microsoft Teams | Alerta de abertura/clique | webhook | [REAL] (Slack) / Teams **NÃO VERIFICADO** | `send-slack-notification`, `alert-dispatcher` |
| Webhooks genéricos e Zapier | Eventos de rastreio | HTTP assinado + reenvio | [REAL] | `webhook-dispatch`, `webhook-retry-worker`, `zapier-webhook` |
| Resend | Relatórios agendados por e-mail | API | [REAL] | `process-scheduled-reports` |
| Navegador | Notificação push | Web Push | [REAL] | `send-push-notification` |
| WhatsApp | — | — | [PARCIAL] — só formulário de configuração | `use-whatsapp-config.ts` |
| HubSpot, Salesforce, Pipedrive, RD Station | — | — | **[PLANEJADO]** — o README e a especificação citam; **0 ocorrências no código** | `grep -ri "hubspot\|salesforce\|pipedrive"` em `src/` e `supabase/functions/` |
| **Zapp Web, Evolution, SINGU, Champions, Hello, Task Gifts, n8n, DP V3** | — | — | **Inexistente** — 0 referências no código | mesmo `grep` |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

O Fuxico **não participa do fluxo pedido-a-entrega**. Ele atua no **meio da negociação comercial**, depois que o
vendedor manda proposta/orçamento por e-mail:

1. **Envio de proposta/orçamento por e-mail (fase de negociação).** Gatilho: vendedor envia e-mail pelo Gmail com a
   extensão ligada. Passos: rastreio criado, pixel e links inseridos. Quem: vendedor (papel `user`).
2. **Acompanhamento.** Cliente abre/clica → vendedor recebe alerta (extensão, push, Slack) e vê o interesse do
   contato subir na pontuação. Pode gerar lembrete de follow-up e sugestão de texto por IA.
3. **Follow-up.** Vendedor liga (Hello/Bitrix) ou responde pelo Gmail no momento em que o cliente está "quente".
   Opcional: atividade "e-mail aberto" registrada no contato do **Bitrix24**.

Saída para outros sistemas hoje: só **Bitrix24** (opcional, por usuário). Quando o Bitrix sair (onda 4, FU-02), o
Fuxico **fica isolado** — nenhum evento chega ao SINGU (dono do contato) nem ao Champions (dono do orçamento/pedido).

---

## 8. Planejado e ainda não feito / lacunas

| # | Lacuna | Origem | Evidência |
|---|---|---|---|
| 1 | **Decisão de aposentar** (FU-01): e-mail que vira lead vai para o Zapp Web V2; "inventariar o repo e aposentar o que sobrar". Itens FU "não iniciado" | plano Segunda Onda, D8 | `claude-planos-14-Segunda_onda.md`; `claude-planos-execucao-E16.md` |
| 2 | **Conflito de memória:** a tabela de identidade do plano diz que "o tracking de abertura/clique que se atribuía a ele está no Sales Machine". O código prova que **o Fuxico V2 tem rastreio completo e funcional** (pixel, link, documento, extensão Gmail). Antes de aposentar, decidir se o rastreio migra para Sales Machine/Zapp ou se o Fuxico fica | plano × código | §3 |
| 3 | Remover `bitrix24-sync` na onda 4 (FU-02) — hoje é a única integração com CRM | plano | `supabase/functions/bitrix24-sync/` |
| 4 | Sequências, envio em massa, lote, mala direta e A/B **não enviam e-mail**, mas registram "enviado" | código | §3.4 |
| 5 | WhatsApp é só formulário | código | `use-whatsapp-config.ts` |
| 6 | HubSpot/Salesforce/Pipedrive/RD Station anunciados e inexistentes | README/especificação | `FUXICO-FUNCIONALIDADES-COMPLETAS-v2.md` (CR-001..004 "📋") |
| 7 | IA dependente do gateway do Lovable (`suggest-subject`, `generate-followup`) após saída do Lovable | código | **NÃO VERIFICADO** se ainda responde |
| 8 | `AGENTS.md` com referência desatualizada ao projeto Supabase | doc | `docs/agentes/banco.md` × `AGENTS.md` |
| 9 | Campos customizados no Bitrix previstos pela especificação (`UF_CRM_OPENS`, `UF_CRM_LAST_OPEN`, `UF_CRM_SCORE`) — existência no Bitrix e escrita pelo código **NÃO VERIFICADAS** | especificação | `FUXICO-ESPECIFICACAO-FUNCIONAL-ULTRA-DETALHADA.md` |
| 10 | Rastreio de abertura é afetado por proteção de privacidade de clientes de e-mail (pré-carregamento de imagens) — risco de "aberturas falsas"; o código filtra robôs e auto-abertura, eficácia **NÃO VERIFICADA** | técnico | edges `track-pixel`, `track-beacon` |

---

## 9. Equivalente no Bitrix24

- **Rastreio de e-mail do CRM** do Bitrix24 (e-mails enviados pelo CRM mostram "lido") e **atividades de e-mail na
  linha do tempo do contato**. O Fuxico escreve atividades nessa mesma linha do tempo (`crm.activity.add`).
- **Captura de lead por e-mail** do Bitrix (5.385 leads) — **não** é coberta pelo Fuxico; vai para o Zapp Web V2 (D8).

---

## 10. Fontes consultadas

**Repositório** (`~/projetos/Fuxico_V2`, main `d58d4d7b`): `AGENTS.md`, `README.md`, `docs/agentes/regras-dominio.md`,
`docs/agentes/banco.md`, `src/App.tsx`, `src/components/dashboard/DashboardLayout.tsx`,
`src/components/dashboard/DashboardSidebar.tsx`, `src/components/dashboard/menu-categories.ts`,
`src/components/dashboard/BitrixTab.tsx`, `src/components/dashboard/SequencesTab.tsx`,
`src/components/dashboard/WhatsAppIntegrationTab.tsx`, `src/features/crm/hooks/use-bitrix24.ts`,
`src/hooks/use-whatsapp-config.ts`, `src/contexts/AuthContext.tsx`, `src/pages/Settings.tsx`,
`src/integrations/supabase/types.ts`, `chrome-extension/manifest.json`, `chrome-extension/config.js`,
`public/_redirects`, `index.html`, `supabase/config.toml`, `supabase/functions/*/index.ts` (52),
`supabase/migrations/*.sql` (grep de CHECK e cron).
Saída de script: `~/projetos/_tmp/claude/manual/ps/hellofux/fuxico-edges.txt`.

**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Fuxico\` (cópias em `~/projetos/_tmp/claude/manual/ps/copias/hellofux/Fuxico_*`):
`LEIA-ME.txt` (departamento "(a preencher)"); `FUXICO-ESPECIFICACAO-FUNCIONAL-ULTRA-DETALHADA.md` (v4.0, mar/2026 —
"Email Intelligence", fluxo Bitrix com campos UF_CRM_*); `FUXICO-FUNCIONALIDADES-COMPLETAS-v2.md` (16 módulos,
387+ funções; BX-001..011 ✅; CR-001..004 📋); `SISTEMA-FUNCIONALIDADES-BLUEPRINT.md` (dez/2024, modelo de documento).

**Acervo de IA**: `~/Acervo-IA/sistemas/fuxico/LEIAME.md` (2 projetos Claude, 8 memórias, 6 conversas — temas:
rastreamento de e-mail e migração do Lovable para Supabase próprio; nenhuma conversa trata de comunicação interna);
`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-14-Segunda_onda.md`
(FU-01, FU-02, tabela de identidade), `claude-planos-00-README.md` (D8), `claude-planos-13-Bitrix24.md` (BX-01: 5.385
leads por e-mail), `claude-planos-execucao-E16.md`.
