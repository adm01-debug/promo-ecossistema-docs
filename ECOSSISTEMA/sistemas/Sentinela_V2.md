# Dossiê — Sentinela V2 (monitoramento de colaboradores)

> Levantamento somente-leitura em 06/12/2026. Código lido de `origin/main` extraído com `git archive` para
> `~/projetos/_tmp/claude/manual/ps/copias/sentmatch/sentinela-main/` (abaixo citado como `SM/`), porque o
> checkout `~/projetos/Sentinela_V2` estava 5 commits atrás e com 2 arquivos modificados por outra sessão.
> Inventário gerado do repo: branch `origin/contexto` (`f2c5191ae`, base `0b37bc873`).
> Legenda: **[REAL]** rota + UI + dados ligados · **[PARCIAL]** existe mas incompleto/sem dado/sem gatilho ·
> **[PLANEJADO]** só em doc/plano. "Uso real em produção" só foi medido pela auditoria de 16/08/2026
> (`SM/ESTADO_ATUAL.md`) e pelo cron de 25/11/2026 — nada foi consultado no banco nesta tarefa.

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | Sentinela V2 (pacote `sentinela` v17.0.0; apelido antigo "guardian-angel-os") | `SM/package.json:2-3`; memória `Ti01/projects/MCP - SUPABASE - LOVABLE CLOUD - SENTINELA_V2/overview.md` |
| Repositório | `adm01-debug/Sentinela_V2` — **público** | `SM/AGENTS.md` seção "Fluxo Git" |
| Último commit da main | `b1e900ce4` 2026-12-06 — `feat(sync): espelhar Singu, Departamento Pessoal e Promo Gifts (#546)` (o pedido citava `0b37bc873`, que é o commit anterior, #545) | `git -C ~/projetos/Sentinela_V2 log -3 origin/main` |
| URL de produção | `https://sentinela-v2.vercel.app` (Vercel, projeto `sentinela-v2`, team `juca1`) | `SM/docs/agentes/deploy-infra.md:16`; `SM/AGENTS.md` "Serviços" |
| Supabase oficial | `jgnmwvzephsozsqmcpzb` ("Sentinela - V2") | `SM/AGENTS.md` "Banco"; `SM/supabase/config.toml:1` |
| Supabase antigos (não escrever) | `ybvdtjpyolbnjirjrthe` (Lovable Cloud, origem da migração) e `rmiznlzpbwqpbzaiyydw` (backend antigo do agente desktop) | `SM/AGENTS.md` "Banco"; memória Sentinela_V2 overview |
| Tamanho | 79 rotas, 77 telas em `src/pages`, 547 hooks, **57 edge functions** (56 no inventário + `sync-fonte-externa`), 207 tabelas no código, 165 migrations, 5 cron jobs no código | `git show origin/contexto:docs/contexto/codigo/INDEX.md`; `ls SM/supabase/functions` |
| Antecessores | `adm01-debug/sentinela` (V1, arquivado, dez/2025–abr/2026), `secure-orbit-now`, `secure-scene-scanner` (ativos, privados) | `~/Acervo-IA/sistemas/sentinela/LEIAME.md` tabela "Versões" |
| Departamento dono | **Não definido** — o LEIA-ME do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Na prática é da **Gestão/Diretoria + TI** | `\\192.168.1.200\Gestão\40 - SISTEMAS\Sentinela\LEIA-ME.txt` |
| Quem usa | **Gestores/diretoria** (administrador e supervisor no app). Os relatórios da V1 eram enviados a **Joaquim e Abner** (bot do Bitrix24). O **colaborador monitorado** só interage pelo agente instalado no PC/celular, pela página pública de políticas e pelo aceite/contestação de violações | conversa `2026-02-21_consolidar-multiplos-relatorios...` (acervo); `SM/src/routes/AppRoutes.tsx:164-170` |

## 2. Papel no ecossistema

O Sentinela é o **sistema de monitoramento de produtividade e conduta dos colaboradores da Promo Brindes**
("employee monitoring", no estilo Teramind/ActivTrak). Um **agente instalado no computador do colaborador**
(Electron, roda como administrador) captura tela a cada 5 min, teclas, aplicativo ativo a cada 5 s, tempo
ocioso, bloqueia USB e Print Screen, faz DLP da área de transferência e vigia transferência de arquivos
(`SM/desktop-agent/src/config.ts:7-30`, `SM/desktop-agent/src/services/`). Há também coletor mobile com
geolocalização/geofence, controle de acesso à internet, ponto/jornada, violações com alerta por Slack/WhatsApp/
e-mail, gravação de sessão, visualização ao vivo (WebRTC), DLP, UEBA (risco por comportamento), relatórios e LGPD.
Na origem (V1, fev/2026) o uso real foi um **workflow n8n** que lia relatórios HTML de uso de internet e
digitação, classificava com Gemini, gerava um PDF por colaborador no Google Drive e entregava aos gestores pelo
Bitrix24 — os PDFs `Sentinela_<colaborador>_2026-02-21.pdf` estão no servidor em
`\Departamento Pessoal\RH\Resíduos a Processar 2025\RESÍDUOS A PROCESSAR\` (`ps/ls40-filtrado.out`).

**Ele NÃO monitora os outros sistemas da empresa.** Não existe edge function que pingue URLs de outros apps,
colete logs de outros projetos Supabase ou receba webhooks deles: as únicas rotas de "saúde" olham para o
próprio Sentinela (`health-check` lê só `employees`; `/admin/integrations-health` lê só `slack_*`,
`edge_function_logs` e `whatsapp_notification_settings` — `SM/src/pages/admin/IntegrationsHealthPage.tsx:78-90,145`;
`/admin/edge-functions` mostra as edges dele). O único elo com outros sistemas é **novo (06/12/2026)** e é de
**leitura**: `sync-fonte-externa` copia para espelhos somente-leitura os cadastros de **Singu_V2** (empresas e
contatos), **Departamento_Pessoal_V3** (colaboradores, cargo, departamento) e **Promo_Gifts_V4** (produtos e
técnicas). Os "health checks" de rotinas n8n/Supabase/Zapp vistos no acervo (nov/2026) são rotinas do Claude
Code na nuvem, não do app.

**Fronteiras (o que não é dele):** não é dono do cadastro de colaboradores (fonte = DP V3, pela própria regra
do commit #546), nem de clientes/fornecedores (Singu), nem de produtos (Promo Gifts); não participa do fluxo
orçamento → pedido → entrega; não é WhatsApp com cliente (Zapp Web). **Conflitos reais hoje:** mantém um
**segundo cadastro de funcionários** (`employees`) e um **segundo ponto/jornada** (`time-clock`, `attendance`,
`timesheets`, `work-schedules`, geofence) que também existem no DP V3 (`PontoPage`, `PontoKioskPage`,
`PontoGeofencingPainel` em `~/projetos/Departamento_Pessoal_V3/src/App.tsx:31,125` e `src/pages/PontoPage.tsx:66`).

## 3. Funcionalidades exaustivas

### 3.1 Rotas (todas as declarações de `<Route>` de `SM/src/routes/AppRoutes.tsx`; o inventário gerado conta 79 URLs de tela)

Proteção padrão do bloco principal: `AuthGuard` → `MFAGuard` → `PolicyGate` (obriga aceite da política de
monitoramento; fail-open) → `MainLayout` (`AppRoutes.tsx:196-208`; `SM/src/components/PolicyGate.tsx:1-7`).
Status por funcionalidade vem de `SM/ESTADO_ATUAL.md` §6 (medido em 16/08/2026; contagens de linhas citadas).

**Públicas / acesso**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/auth` (GuestGuard); `/login`, `/register` → `/auth` | Auth | Login/cadastro Supabase Auth | [REAL] 2 usuários em 16/08 (`ESTADO_ATUAL.md` §5.8) |
| `/forgot-password` (GuestGuard), `/reset-password` | Recuperação de senha | E-mail via edge `send-password-reset` (Resend) | [REAL] |
| `/verify-report` | Verificação pública de relatório | Confere assinatura/QR de relatório PDF (edge `verify-report`) | [PARCIAL] `report_signatures`=0 |
| `/monitoring-policies` | Políticas de monitoramento (pública) | Colaborador lê o que é monitorado | [REAL] (página) |
| `/dev/chart-simulation`, `/dev/verify-simulator`, `/dev/live-view-simulator` | Simuladores | Só em build de desenvolvimento (`AppRoutes.tsx:146-157`) | fora de produção |
| `*` | NotFound | — | — |

**Painel e pessoas** (menu "Principal", `SM/src/components/AppSidebar.tsx:98-102`)

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/` → `/dashboard` | Dashboard | KPIs; **gráficos são constantes fixas** (`SM/src/pages/dashboard/DashboardCharts.tsx:34,56`) | [PARCIAL] |
| `/employees`, `/employees/new`, `/employees/:id` | Funcionários | CRUD do cadastro **próprio** `employees` | [REAL] 8 registros em 16/08 |
| `/activities`, `/activities/:id`, `/activities/timeline` | Atividades / Linha do tempo | Atividade coletada pelo agente | [PARCIAL] `activity_logs`=0 |
| `/monitoring` | Monitoramento | Status online/offline e captura | [PARCIAL] |
| `/admin/teams` (perm. TEAMS_VIEW), `/admin/teams/:id` | Equipes | Equipes e membros | [REAL] 7 equipes/27 membros |
| `/admin/departments`, `/admin/departments/:id` | Departamentos | Cadastro próprio de departamentos | [PARCIAL] (sem RLS em 16/08) |
| `/organization/chart` | Organograma | Deriva de departamentos/equipes | [PARCIAL] |

**Ponto e produtividade**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/time-clock` | Ponto | Registro de entrada/saída (`time_entries`) | [REAL] 42 registros em 16/08 |
| `/attendance` | Presença | `attendance_records` | [REAL] 30 registros |
| `/timesheets` | Folhas de horas | `timesheets` | [PARCIAL] |
| `/hours-tracking` | Horas | Acompanhamento de horas | [PARCIAL] NÃO VERIFICADO em detalhe |
| `/projects` | Projetos | Projetos e tarefas | [PARCIAL] 4 projetos/10 tarefas |
| `/work-schedules` | Escalas | `work_schedules`, `employee_schedules` | [PARCIAL] |
| `/calendar` | Calendário | Agenda de escalas/eventos | [PARCIAL] |
| `/gamification` | Gamificação | Ranking/conquistas; edge `award-gamification-points` | [PARCIAL] pontos=0 |
| `/analytics`, `/analytics/productivity`, `/analytics/applications`, `/analytics/trends` | Analytics | Produtividade por app/tendência | [PARCIAL] `productivity_logs`=0 |

**Segurança e conduta** (menu "Segurança", `AppSidebar.tsx:120-125`)

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/violations`, `/violations/:id` | Violações | Lista/detalhe de violações; disputa, aceite do colaborador | [REAL] 15 violações em 16/08 |
| `/alerts`, `/alerts/:id`; `/alerts/rules*` → `/admin/violation-rules` | Alertas | Alertas gerados | [REAL] |
| `/screenshots`, `/screenshots/:id` | Capturas de tela | Prints do agente | [PARCIAL] bucket vazio em 16/08 |
| `/admin/session-recordings` (SupervisorGuard) | Gravações de sessão | Vídeo da tela em blocos | [PARCIAL] 6 metadados sem mídia |
| `/admin/file-transfers` (SupervisorGuard) | Transferências de arquivos | Cópia para USB/nuvem detectada pelo agente | [REAL] 10 registros |
| `/internet-access` | Acesso à internet | Regras de sites permitidos/bloqueados (`internet_access_rules`, `SM/src/hooks/useInternetAccessPage.ts:66-134`) | [PARCIAL] |
| `/devices` | Dispositivos | PCs/celulares pareados (`devices`, `agent_keys`) | [REAL] 6 dispositivos |
| `/geofencing`, `/geofencing/alerts` (SupervisorGuard) | Geofence | Cercas geográficas e violações | [REAL] 5 cercas/10 violações |
| `/agents/onboarding` (Admin) | Onboarding do agente | Gera chave e instala agente | [REAL] |
| `/agents/:agentId/live` (Admin) | Live View | Ver tela ao vivo (WebRTC, `live-view-authorize`, `webrtc-ice-config`) | [PARCIAL] nunca usado em 16/08 |

**Relatórios e IA**

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/reports`, `/reports/:id`, `/reports/custom`, `/reports/metrics` | Relatórios | Gera relatório (edge `generate-report`), métricas customizadas | [PARCIAL] |
| `/reports/scheduled` (Admin) | Relatórios agendados | `send-scheduled-report` | [PARCIAL] sem agendamento cadastrado |
| `/export` | Exportação | `export-data` | [PARCIAL] |
| `/ai-analysis`, `/ai/recommendations`, `/ai/trends` | "IA" | Edges `analyze-activity`, `smart-recommendations`, `trend-forecasting` etc. — **são regras/estatística, não chamam modelo de IA** (nenhum `fetch` externo em `SM/supabase/functions/analyze-activity/index.ts`, idem demais) | [PARCIAL] 12 relatórios IA em 16/08 |
| `/compliance` | Conformidade | Aceite de políticas, LGPD | [PARCIAL] |

**Configurações e integrações**

| Rota | Tela | Status |
|---|---|---|
| `/settings`, `/settings/profile`, `/settings/security`, `/settings/notifications`, `/settings/integrations`, `/settings/billing`, `/settings/api` | Configurações (perfil, MFA, notificações, integrações, plano, chaves de API) | [REAL] perfil/segurança; [PARCIAL] billing/API (sem provedor de pagamento; `generate-api-key` removida) |
| `/integrations`, `/integrations/webhooks`, `/integrations/whatsapp` | Integrações, Webhooks de saída, WhatsApp | [REAL] WhatsApp (483 mensagens até 11/08); [PARCIAL] webhooks (0 cadastrados) |
| `/docs/api` | Documentação da API | [PARCIAL] |

**Administração** (`AdminGuard` salvo indicação; menu "Administração", `AppSidebar.tsx:166-229`)

| Rota | Tela | Status |
|---|---|---|
| `/admin/users`, `/admin/users/invite`, `/admin/users/:id` | Usuários (convite via `admin-invite-user`, remoção `admin-remove-user`) | [REAL] |
| `/admin/roles` (perm. ADMIN_ROLES) | Papéis | [PARCIAL] permissões granulares vazias (RPC stub, `SM/docs/agentes/regras-dominio.md`) |
| `/admin/audit` | Log de auditoria | [PARCIAL] `audit_logs`=0 em 16/08 |
| `/admin/security` | Segurança (IP, geobloqueio, rate limit) | [PARCIAL] |
| `/admin/telemetria` | Telemetria de queries | [PARCIAL] |
| `/admin/fontes-sincronizacao` | **Sincronização de Fontes** (espelhos Singu/DP/Promo Gifts) — novo em #546 | [PARCIAL] tela pronta, sem agendamento (ver §6) |
| `/admin/dlp/policies`, `/admin/dlp/incidents`, `/admin/dlp/redactions`, `/admin/dlp/keywords`, `/admin/dlp/fingerprints` | DLP: políticas, incidentes, redações, palavras sensíveis, impressões digitais de documento | [PARCIAL] políticas configuradas, 0 incidentes |
| `/admin/retention` | Retenção de dados (`data-retention-enforcer`) | [PARCIAL] |
| `/admin/compliance-frameworks` | Normas (SOC2/ISO/LGPD) | [PARCIAL] |
| `/admin/sso` | SSO e SCIM (`scim-v2`) | [PARCIAL] |
| `/admin/finops` | FinOps e residência | [PARCIAL] |
| `/admin/disaster-recovery` | Alta disponibilidade | [PARCIAL] |
| `/admin/forensics` | Custódia da prova | [PARCIAL] |
| `/admin/focus-time` | Tempo de foco | [PARCIAL] |
| `/admin/screen-capture-privacy` | Privacidade das capturas (borrar/pseudonimizar) | [PARCIAL] |
| `/admin/benchmarking` | Benchmarking setorial | [PARCIAL] |
| `/admin/process-mining` | Mineração de processos | [PARCIAL] |
| `/admin/policy-exemptions` | Isenções de aceite | [PARCIAL] |
| `/admin/keystrokes` | Detalhe de digitação | [PARCIAL] `keystroke_logs`=0 em 16/08 |
| `/admin/siem` | Conectores SIEM (Splunk/Sentinel/CEF, `siem-forwarder`) | [PARCIAL] |
| `/admin/mitre` | Classificação MITRE ATT&CK | [PARCIAL] |
| `/admin/feature-flags`, `/admin/app-config` | Flags e configurações globais | [REAL] (config) |
| `/admin/dsar` | Pedidos do titular LGPD (`delete-user-data`) | [PARCIAL] |
| `/admin/plan-requests` | Solicitações de plano | [PARCIAL] |
| `/admin/message-templates` | Modelos de mensagem (WhatsApp) | [PARCIAL] |
| `/admin/rate-limits` | Rate limiting | [PARCIAL] |
| `/admin/mobile-monitoring` | Monitoramento mobile (`mobile-collector`) | [PARCIAL] 0 logs mobile |
| `/admin/monitoring-policies` | Políticas de monitoramento (o que coletar) | [REAL] |
| `/admin/violation-rules` | Regras de violação (site/palavra/app/extensão/horário) | [PARCIAL] 0 regras em 16/08 |
| `/admin/ueba`, `/admin/ueba/settings`, `/admin/ueba/:employeeId` | UEBA: risco por comportamento | [PARCIAL] 0 scores |
| `/admin/edge-functions` | Painel das edge functions | [REAL] |
| `/admin/ice-diagnostics`, `/admin/live-view-report` | Diagnóstico WebRTC e relatório Live View | [PARCIAL] |
| `/admin/acknowledgment-report` | Relatório de aceites de política | [PARCIAL] |
| `/admin/dispute-metrics`, `/admin/dispute-escalation-audit` | Contestação de violações e escalonamento SLA | [PARCIAL] 0 disputas |
| `/admin/integrations-health` | Saúde de integrações (Slack/WhatsApp deste app) | [REAL] |

Telas sem rota: `src/pages/Settings.tsx` (é a implementação usada por `SettingsPage.tsx`),
`admin/TelemetryTable.tsx`, `admin/TelemetryComponents.tsx` (componentes) — nenhuma tela órfã de fato.

### 3.2 Agente desktop e mobile

| Peça | O que faz | Status |
|---|---|---|
| `desktop-agent/` (Electron 28, instalador NSIS com admin) | Captura de tela 5 min, app ativo 5 s, teclas, ocioso, USB/Print Screen bloqueados, DLP de clipboard, OCR local + fallback nuvem, transferência de arquivos, notificação de violação ao colaborador | [PARCIAL] código real; build Windows; scripts mac/linux novos (#534); publicação manual (`SM/docs/agentes/desktop-agent.md`) |
| Backend do agente | Agora aponta para produção `jgnmwvzephsozsqmcpzb` por padrão (`SM/desktop-agent/src/config.ts:3-5`) — `docs/agentes/desktop-agent.md` ainda diz `rmiznlzpbwqpbzaiyydw` (doc desatualizado) | [REAL] no código; instalações antigas NÃO VERIFICADO |
| Mobile | `mobile-collector` + geofence (`check-geofence`) | [PARCIAL] 3 celulares, 0 logs |

### 3.3 Edge functions (57 em `SM/supabase/functions/`, + `_shared`)

Fonte: `origin/contexto:docs/contexto/codigo/edge-functions.json` (chamadores, `verify_jwt`, env) + leitura do código.

| Edge | 1 linha | Chamada por |
|---|---|---|
| `acknowledge-violation` | Colaborador confirma ciência da violação (via chave do agente) | front/agente |
| `admin-invite-user` / `admin-remove-user` | Convida/remove usuário do painel | front |
| `agent-collector` | Recebe telemetria do agente (atividade, teclas, cliques, prints, presença, DLP) | agente |
| `analyze-activity`, `behavior-pattern`, `predict-anomaly`, `summarize-activity`, `smart-recommendations`, `trend-forecasting`, `generate-insights`, `natural-language-query` | Análises "IA" por regras/estatística sobre teclas, violações, produtividade (sem LLM) | front |
| `award-gamification-points` | Credita pontos de gamificação | front |
| `behavioral-baseline-builder` | Monta linha de base comportamental (UEBA) | sem chamador/cron |
| `risk-score-calculator` | Calcula risco por colaborador (UEBA) | front |
| `check-geofence` | Valida posição contra cercas | front/mobile |
| `data-retention-enforcer` | Aplica retenção (expurgo) | sem cron no código |
| `delete-user-data` | Exclusão LGPD do titular | front |
| `dlp-incident-report` / `dlp-policy-sync` | Agente reporta incidente DLP / baixa políticas DLP | agente |
| `escalate-dispute-sla` | Escala contestação fora do SLA (push FCM) | cron 15 min |
| `expire-recordings` | Expira gravações | cron horário |
| `export-data` | Exporta dados | front |
| `generate-report` / `send-scheduled-report` / `verify-report` | Gera relatório, envia agendado, verifica assinatura | front / público |
| `get-mapbox-token` | Token do mapa | front |
| `health-check` | Saúde do próprio app (lê `employees`) | externo |
| `ingest-file-transfer` | Agente reporta cópia de arquivo | agente |
| `live-view-authorize` / `webrtc-ice-config` | Autoriza e configura visão ao vivo (TURN) | front/agente |
| `mcp-query` | Gateway SQL para automações internas (header secreto; bloco admin removido) | MCP externo |
| `mobile-collector` | Recebe telemetria do celular | app mobile |
| `notify-dispute-decision` / `notify-new-device` | Push de decisão de contestação / e-mail de novo dispositivo | interno / front |
| `ocr-screenshot` | OCR de print (Lovable AI gateway) para DLP | front/agente |
| `pending-employee-violations` | Agente busca violações pendentes do colaborador | agente |
| `process-violation-alert` | Dispara alerta de violação (Slack/WhatsApp/webhook) | front/trigger |
| `rate-limit-logs` | Logs de rate limit | órfã |
| `scim-v2` | Provisionamento SCIM | IdP externo |
| `send-email-notification`, `send-password-reset` | E-mail via Resend | front |
| `send-push-notification` | Push FCM | front |
| `send-slack-notification`, `slack-notify`, `slack-dlq-replay`, `slack-dlq-bulk-replay`, `slack-fallback-test`, `slack-mttr-monitor`, `slack-weekly-digest` | Alertas Slack com fila de reentrega, MTTR e resumo semanal | front / cron |
| `send-webhook` | Webhook de saída genérico | front |
| `send-whatsapp` / `sync-whatsapp-templates` | WhatsApp por **Meta Cloud API ou Evolution** (env `WHATSAPP_PROVIDER`) / sincroniza templates Meta | front |
| `siem-forwarder` | Envia eventos ao SIEM | sem gatilho |
| `sync-fonte-externa` | **Novo:** espelha Singu, DP V3 e Promo Gifts (uma fonte por chamada, idempotente) | só cron/service_role — **nenhum cron criado** |
| `upload-recording-chunk` | Recebe blocos de gravação de tela | agente |
| `validate-agent-key` | Valida chave do agente | agente |

Cron jobs ativos (lidos em 25/11/2026 pela Management API, `ESTADO_ATUAL.md` §5.4 "DERRUBADO"):
`cleanup-edge-function-logs-daily`, `cleanup-slack-dlq-daily`, `escalate-dispute-sla-every-15min`,
`expire-recordings-hourly`, `slack-mttr-monitor-hourly`, `slack-weekly-digest-monday`.

### 3.4 Tabelas principais (entidades)

- **Pessoas:** `employees` (nome, e-mail, `department` e `position` em **texto livre**, `team_id`, `company_id`, status — `SM/src/integrations/supabase/types.ts:2472-2489`), `teams`, `team_members`, `departments`, `companies` (multi-empresa), `profiles`, `user_roles`.
- **Coleta:** `devices`, `agent_keys`, `activity_logs`, `keystroke_logs`, `click_logs`, `productivity_logs` (particionadas por mês), `screen_captures`, `recording_sessions`/`recording_chunks`, `file_transfers`, `mobile_devices`, `mobile_activity_logs`, `employee_status`.
- **Conduta:** `security_violations` (colaborador, política, dispositivo, IP, local, ciência do colaborador com IP/assinatura, `dispute_status`, notas de resolução — `types.ts:6673-6694`), `violation_disputes`, `violation_rules`, `application_rules`, `internet_access_rules`, `security_policies`, `policy_acknowledgments`, `dlp_policies`, `dlp_incidents`, `dlp_classifiers`, `sensitive_keywords`, `geofences`, `geofence_violations`.
- **Ponto:** `time_entries`, `attendance_records`, `timesheets`, `work_schedules`, `employee_schedules`, `overtime_requests`.
- **Risco/IA:** `user_risk_scores`, `behavioral_baselines`, `risk_score_factors`, `ai_analysis_reports`, `mitre_techniques`.
- **Notificação:** `slack_integrations`, `slack_delivery_events`, `slack_notification_dlq`, `whatsapp_config`, `whatsapp_message_logs`, `webhooks`, `webhook_logs`, `siem_*`.
- **Espelhos (novos, só leitura):** `fonte_sync_runs`, `empresas_espelho` (papéis cliente/fornecedor/transportadora), `contatos_empresa_espelho`, `colaboradores_espelho` (CPF mascarado, cargo, departamento, gestor, admissão/desligamento), `produtos_espelho`, `produto_tecnicas_espelho` (`SM/supabase/migrations/20261207020000_sincronizacao_fontes_externas.sql:9-139`).

## 4. Ciclo de vida / estados

- **Violação** (`security_violations`): gerada pelo agente (`agent-collector`, `ingest-file-transfer`, `dlp-incident-report`) ou regra → `process-violation-alert` notifica gestor (Slack/WhatsApp/e-mail) → colaborador é notificado no PC (`pending-employee-violations`, `violationNotifier.ts`) e **dá ciência** (`acknowledge-violation`, grava IP/assinatura) → pode **contestar**: `dispute_status` = `pending` → `under_review` → `approved` | `rejected` | `withdrawn` (`SM/supabase/migrations/20260723152502_*.sql:51`) → se passar do SLA, `escalate-dispute-sla` (cron 15 min) escala; decisão notificada por `notify-dispute-decision`.
- **Tipos de regra** (`violation_rule_type`): `blocked_site`, `blocked_keyword`, `blocked_app`, `blocked_file_extension`, `work_hours` (`types.ts` Enums).
- **Gravação de sessão:** `recording` → `completed` | `failed` | `expired` (CHECK em migration; `expire-recordings` horário).
- **SIEM outbox:** `pending` → `sent` | `failed` → `dead_letter`.
- **Sincronização de fonte** (`fonte_sync_runs.status`): `em_andamento` → concluído/erro (`sync-fonte-externa/index.ts:84-130`).
- Não há kanban de negócio (pedido/OS/compra): o sistema não tem essas entidades.

## 5. Perfis e permissões

- Enum `user_role_type`: `viewer`, `supervisor`, `manager`, `admin`, `super_admin`; enum legado `app_role`: `admin`, `user`, `Admin`, `Analyst`, `Manager`, `User` (vocabulário duplicado) — `types.ts` Enums; `SM/src/constants/roles.ts:1` define só `admin|manager|user|viewer`.
- `AdminGuard`: exige `isAdmin`/`roleFromDb`/`role==="admin"` (`SM/src/guards/index.tsx:49,88`). A regra antiga "admin por e-mail `@securitywatch.com`" **não existe mais** no código (grep vazio) — `docs/agentes/regras-dominio.md` está desatualizado nisso.
- `SupervisorGuard`: gravações de sessão, transferências, geofence. `PermissionGuard`: papéis (ADMIN_ROLES) e equipes (TEAMS_VIEW); permissões granulares retornam vazio (RPC stub — `regras-dominio.md`).
- Barreira real = RLS no banco (multi-empresa por `company_id`); MFA obrigatório no bloco principal (`MFAGuard`).
- Colaborador monitorado não tem login no painel: age pelo agente (chave em `agent_keys`).

## 6. Integrações

**ENTRADAS**

| De onde | O quê | Meio | Status |
|---|---|---|---|
| Agente desktop (PC do colaborador) | Atividade, teclas, prints, gravações, DLP, cópia de arquivo | edges `agent-collector`, `upload-recording-chunk`, `ingest-file-transfer`, `dlp-incident-report` | [PARCIAL] código real; tabelas de coleta vazias em 16/08 |
| App/celular do colaborador | Posição, atividade mobile | `mobile-collector`, `check-geofence` | [PARCIAL] |
| **Singu_V2** | Empresas (papel cliente/fornecedor/transportadora) e contatos | `sync-fonte-externa` lê `companies`, `contacts`, `suppliers`, `carriers` com service key do Singu (`sync-fonte-externa/index.ts:141-190`) | [PARCIAL] sem cron; secrets `SINGU_*` NÃO VERIFICADO |
| **Departamento_Pessoal_V3** | Colaboradores, cargo, departamento, gestor, admissão/desligamento | idem, lê a view `vw_colaboradores_completo` (`index.ts:232`) | [PARCIAL] idem; **não alimenta `employees`** |
| **Promo_Gifts_V4** | Produtos e técnicas de personalização | idem, lê `products`, `product_personalization_options` (`index.ts:277-310`) | [PARCIAL] idem; uso no Sentinela não definido |
| IdP corporativo | Provisionamento de usuários | `scim-v2` | [PARCIAL] |
| Automações internas (MCP/Claude) | Consultas SQL | `mcp-query` (header secreto) | [REAL] (gateway) |

**SAÍDAS**

| Para | O quê | Meio | Status |
|---|---|---|---|
| Gestores no **Slack** | Alerta de violação, resumo semanal, MTTR, fila de reentrega | `slack-notify` & cia. | [REAL] 504 eventos até 11/08/2026 |
| Gestores no **WhatsApp** | Alerta de violação | `send-whatsapp` — Meta Cloud API (`graph.facebook.com`) **ou Evolution API** (`_shared/whatsapp-evolution.ts`); **não passa pelo Zapp Web** | [REAL] 483 mensagens até 11/08/2026 |
| E-mail (Resend) | Reset de senha, novo dispositivo, notificações | `send-email-notification`, `send-password-reset`, `notify-new-device` | [PARCIAL] |
| Push (Firebase FCM) | Notificações mobile | `send-push-notification`, `escalate-dispute-sla` | [PARCIAL] |
| Webhooks genéricos / SIEM | Eventos de segurança | `send-webhook`, `siem-forwarder` | [PARCIAL] 0 cadastrados |
| Lovable AI gateway | OCR de capturas | `ocr-screenshot` | [PARCIAL] |
| Mapbox, TURN (WebRTC) | Mapa, visão ao vivo | `get-mapbox-token`, `webrtc-ice-config` | [PARCIAL] |
| (V1) Google Drive + Gemini + bot Bitrix24 via **n8n** | PDF diário por colaborador para Joaquim e Abner (19h análise, 20h30 envio) | workflow n8n fora do repo | [REAL em fev/2026]; estado atual do workflow NÃO VERIFICADO |

Não existe integração com Promo Champions, Zapp Web, Promo Finance, Bling, transportadoras ou Bitrix24 no
código do V2 (grep por esses nomes em `src/` e `supabase/functions/` só encontra os 3 espelhos acima).

## 7. Linha do tempo no processo da empresa

O Sentinela **não entra no fluxo pedido-a-entrega**. Ele roda **em paralelo, todo dia, sobre todos os
departamentos**:

1. **Admissão (DP V3)** → hoje o gestor recadastra o colaborador em `/employees` e instala o agente em
   `/agents/onboarding` (gera chave). Com o #546 o DP passa a ser a fonte, mas o vínculo
   `colaboradores_espelho` → `employees` **não existe** (cadastro manual continua).
2. **Jornada** → colaborador liga o PC; o agente coleta continuamente; o colaborador bate ponto em
   `/time-clock` (duplicando o ponto do DP V3).
3. **Desvio** → regra de violação (site/app/palavra/horário/arquivo) gera violação → alerta imediato ao gestor
   (Slack/WhatsApp) → colaborador dá ciência ou contesta → gestor decide.
4. **Fim do dia/semana** → relatórios (`/reports`, agendados), resumo semanal no Slack; na V1, PDF por
   colaborador via n8n/Bitrix24 para a diretoria.
5. **Desligamento (DP V3)** → `colaboradores_espelho.data_desligamento` chega pelo espelho, mas nada desativa
   o agente nem o `employees` automaticamente (não há código que use o espelho para isso).

Quem executa: diretoria/gestores (análise e decisão), TI (instalação do agente), colaborador (ciência/contestação).

## 8. Planejado e não feito / lacunas / conflitos

1. **Sistema dormente**: última escrita de negócio em 11/08/2026, 2 usuários, 8 funcionários, 52% das tabelas vazias (`ESTADO_ATUAL.md` §1, §5.8). Uso atual em produção NÃO VERIFICADO (sem SQL nesta tarefa).
2. **Espelhos sem gatilho**: `sync-fonte-externa` só aceita cron/service_role e **não há cron** na migration nem em outro lugar (grep `sync-fonte-externa` só acha function, config, guia e catálogo); o guia diz "agendamento deve ser feito por fora" (`SM/docs/guides/SINCRONIZACAO_FONTES_EXTERNAS.md:65-68`) e ainda cita `SYNC_FONTE_TOKEN`, que o código não usa mais (`index.ts:59-63`). Se a migration foi aplicada em produção: NÃO VERIFICADO.
3. **Duas verdades sobre colaborador**: `employees` (texto livre de cargo/departamento) × `colaboradores_espelho` (DP V3). Falta ligar `employees` ao espelho (ou substituir).
4. **Ponto duplicado com o DP V3** (ponto, presença, escalas, geofence) — decidir qual sistema é dono do ponto.
5. **Dashboard com números fixos** (`DashboardCharts.tsx:34,56`).
6. **Roadmap enterprise** (`SM/ESTADO_ATUAL.md` §7, `docs/ROADMAP_2026.md`): DLP F2–F4, UEBA baseline diário, SIEM Splunk/Sentinel/CEF, normas SOC2/ISO, DSAR self-service, retenção por jurisdição com cron, modo privacidade, log imutável (hash chain), SAML/OIDC, multi-região, FinOps — [PLANEJADO]/[PARCIAL] (telas existem, motores sem dado).
7. **Infra declarada e inerte**: Docker, k8s, Helm, Terraform, Prometheus/Grafana, Sentry (AGENTS.md "Serviços").
8. **Segurança/LGPD**: repo **público** com segredos ainda no histórico git (AGENTS.md "Postura" e "Fluxo Git"; rotação só com o dono); o servidor tem `PROMPT_CONTINUACAO_SENTINELA.md:11` com um token GitHub em texto (não copiado aqui; a memória diz que expirou — rotação/remoção NÃO VERIFICADO); `seed/` contém nomes reais de colaboradores (`regras-dominio.md`). Monitorar teclas/tela exige base legal LGPD — decisão do dono.
9. **Departamento dono indefinido** no servidor (LEIA-ME "a preencher").
10. Docs do servidor (`AUDITORIA_FUNCIONALIDADES_SENTINELA*.md`, `FUNCIONALIDADES_E_FERRAMENTAS.md`, mar/2026) descrevem a **V1** (`adm01-debug/sentinela`, 54 páginas, 63 edges, ~33% stubs) — não refletem o V2.

## 9. Equivalente no Bitrix24

Nenhum funil/SPA substituído. Na V1 o Bitrix24 era só **canal de entrega**: bot que enviava aos gestores o
link do PDF diário de cada colaborador (conversa `2026-02-21_consolidar-multiplos-relatorios-em-um-unico-arquivo`
no acervo; o `[DISK=id]` foi abandonado por erro de permissão, ficou link do Drive). Os alertas do V2 vão por
Slack/WhatsApp, não pelo Bitrix24.

## 10. Fontes consultadas

- Código `origin/main` `b1e900ce4`: `SM/AGENTS.md`, `SM/ESTADO_ATUAL.md` (§1, §5.4–5.8, §6, §7), `SM/src/routes/AppRoutes.tsx`, `SM/src/constants/routes.ts`, `SM/src/constants/roles.ts`, `SM/src/guards/index.tsx`, `SM/src/components/AppSidebar.tsx`, `SM/src/components/PolicyGate.tsx`, `SM/src/pages/admin/IntegrationsHealthPage.tsx`, `SM/src/hooks/useInternetAccessPage.ts`, `SM/src/hooks/useFontesEspelho.ts`, `SM/src/pages/FontesSincronizacaoPage.tsx`, `SM/src/integrations/supabase/types.ts`, `SM/supabase/functions/*` (lista, `sync-fonte-externa`, `send-whatsapp`, `analyze-activity`, `mcp-query`), `SM/supabase/migrations/20261207020000_sincronizacao_fontes_externas.sql`, `SM/supabase/config.toml`, `SM/desktop-agent/src/config.ts`, `SM/desktop-agent/package.json`, `SM/docs/agentes/{regras-dominio,desktop-agent,deploy-infra}.md`, `SM/docs/guides/SINCRONIZACAO_FONTES_EXTERNAS.md`
- Inventário gerado: `git show origin/contexto:docs/contexto/codigo/{INDEX.md,edge-functions.json,rotas.json}` (cópias em `ps/copias/sentmatch/sent-*.json`)
- DP V3 (sobreposição de ponto): `~/projetos/Departamento_Pessoal_V3` `origin/main` `debdb838d1` — `src/App.tsx:31,108,125`, `src/pages/PontoPage.tsx:66,362`
- Acervo: `~/Acervo-IA/sistemas/sentinela/LEIAME.md`; `memorias-claude/Ti01/projects/SENTINELA/overview.md`; `memorias-claude/Ti01/projects/MCP - SUPABASE - LOVABLE CLOUD - SENTINELA_V2/overview.md`; conversas `conversas/claude/Ti01/2026-02/2026-02-18_analise-de-relatorio-de-uso-de-internet-com-n8n_*.md`, `2026-02-18_sentinela-abner-01_*.md`, `2026-02-21_consolidar-multiplos-relatorios-em-um-unico-arquivo_*.md`
- Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Sentinela\`: `LEIA-ME.txt`; `01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_FUNCIONALIDADES_SENTINELA.md`, `AUDITORIA_FUNCIONALIDADES_SENTINELA_v2.md`, `FUNCIONALIDADES_E_FERRAMENTAS.md`, `PROMPT_CONTINUACAO_SENTINELA.md` (cópias em `ps/copias/sentmatch/Sentinela/`); `02` e `03` vazias; `90 - Código - Versões Antigas` só listado (`sentinela-main.zip`, `secure-orbit-now-main.zip`, `SENTINELA - V2.zip`, `Projetos Lovable\Sentinela_V2`)
- Listagem do servidor: `~/projetos/_tmp/claude/manual/ps/ls40-filtrado.out` (PDFs `Sentinela_*` no RH)
- Não aberto: `04 - Dados`, `_Credenciais`, `~/projetos/Sentinela_V2 - Supabase/` (backups do banco)
