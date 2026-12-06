# Dossiê — VISÃO V2 (Visao_V2)

> Escrito em 2026-12-06 para o Manual do Ecossistema Promo Brindes. Somente leitura: nenhum repositório, banco ou
> servidor foi alterado. Legenda: **[REAL]** implementado e ligado (rota + UI + dados) · **[PARCIAL]** existe mas
> incompleto, com dado inventado ou sem integração · **[PLANEJADO]** só em plano/doc/conversa · **NÃO VERIFICADO** =
> não consegui provar.
>
> **Aviso que muda o desenho do manual:** o pedido partiu da premissa "Visão = sistema de gestão/diretoria que
> consome indicadores de todos os sistemas". **O código não confirma isso.** O Visão V2 é uma plataforma de
> **videomonitoramento com IA** (câmeras, reconhecimento facial, leitura de placas, EPI, alarmes, gravações), com um
> módulo secundário chamado "Gestão" que mede **colaboradores pelas câmeras** (presença, jornada, fluxo entre zonas,
> "produtividade"). Não há uma linha de código que leia dados de Promo Champions, Promo Gifts, Finance, Supply, SINGU,
> DP, Bitrix24 ou n8n. A associação "Gestão → Visão" vem só da organização de pastas do servidor feita em 01/12/2026
> (memória `organizacao-gtd-servidor-gestao.md:50`: "Gestão→Visão"), não do produto.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | VISÃO (também "VIS-O — Sistema de Vigilância Inteligente") | `.env.example:2`; `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\02 - Planos e Análises\VIS-O_SPEC_DEFINITIVA_v3.md:1` |
| Repositório definitivo | `adm01-debug/Visao_V2` (público), clone `~/projetos/Visao_V2`. Versão anterior `adm01-debug/vis-o` está arquivada | `AGENTS.md` (seção Fluxo Git); `~/Acervo-IA/sistemas/visao/LEIAME.md` (tabela de versões) |
| Último commit da main | `dbef130ff` 2026-12-06 — "docs: reconcilia inventario com o banco real (buckets e particoes) (#395)" | `git -C ~/projetos/Visao_V2 log -1 origin/main` |
| Produção (frontend) | Vercel, projeto `visao-v2`; aliases `https://visao-v2-juca1.vercel.app` e `https://visao-v2-kappa.vercel.app` | `docs/agentes/deploy-infra.md:14`; `supabase/functions/_shared/cors.ts:4-5` |
| Supabase oficial | `pmzxbffnbenkmzpnbehb` (desde a migração de 2026-07-31). `fsisdfdwlbfeadwfqpir` = projeto Lovable antigo, morto | `AGENTS.md` (seção Banco) |
| Stack | Vite 8 + React 19 + TypeScript strict; Supabase (Auth, Postgres, Edge Functions Deno, Storage, pg_cron); MediaMTX (RTSP→HLS/WebRTC) numa VPS; agente local Node (`agent/`); worker de upload (`workers/media-uploader`) | `AGENTS.md` (Stack); `docs/agentes/mapa-repo.md` |
| Tamanho | 90 atributos `path=` em `src/App.tsx` (13 são redirecionamentos); 85 arquivos em `src/pages`; **78 edge functions** (+ `_shared`); **397 arquivos** em `supabase/migrations` (só 3 registrados em `schema_migrations` em 2026-08-16) | `grep -c 'path="' src/App.tsx`; `ls supabase/functions`; `docs/estado/_FATOS_RUNTIME.md` |
| Departamento dono | Servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Na prática: **Segurança patrimonial / Gestão (diretoria)** — NÃO VERIFICADO (nenhum doc nomeia o departamento usuário) | `\\...\Visão\LEIA-ME.txt` |
| Quem usa (cargos) | O app não tem cargos da empresa; tem 4 papéis técnicos: `admin`, `manager`, `operator`, `viewer` (seção 5). Pelo desenho, o usuário é o **dono/diretoria** e quem monitora câmeras (portaria/segurança). Uso real em produção: **1 perfil** (`profiles` = 1 linha) e **2 linhas em `user_roles`** em 2026-08-16 | `src/hooks/useUserRole.ts:7`; `docs/estado/_FATOS_RUNTIME.md` (tabelas com dados) |
| Maturidade medida | Auditoria do próprio repo: **20,7% pronto** (55 de 266 itens) no teto; piso ~10% porque boa parte dos dados de negócio era seed de demonstração | `ESTADO_ATUAL.md` (Contagem honesta, atualização 2026-11-28) |

Também existe uma **página de preços pública** (`/precos`: planos Free R$ 0, Pro R$ 149, Enterprise sob consulta) e
modelo multi-tenant por `organization_id` — o produto foi desenhado como SaaS de vigilância, não como sistema interno
da Promo (`src/pages/PricingPage.tsx:27,42,60`; `docs/agentes/regras-dominio.md` §1).

---

## 2. Papel no ecossistema e fronteiras

**O que é.** Central de videomonitoramento inteligente: cadastra câmeras IP/NVRs (RTSP/ONVIF), mostra ao vivo via
MediaMTX, grava e faz playback, roda IA sobre imagens (rosto, placa, EPI, comportamento), dispara alertas por regras
(Telegram, e-mail, WhatsApp, central de monitoramento), guarda evidência com selo/cadeia de custódia (registro
probatório) e tem um módulo "Gestão" que usa as câmeras para medir presença/jornada/fluxo de colaboradores entre
zonas. Na Promo Brindes ele se encaixa como **sistema de segurança das sedes (Rio Verde e São Paulo)** e, no futuro,
como ferramenta de **supervisão de presença da equipe** (o dono pesquisou em 2025 monitorar produtividade de
funcionários por câmera — conversas "IA para produtividade" 2025-05-22, "ANALISE MONITASK" e "Kickidler" 2025-12-18,
`~/Acervo-IA/sistemas/visao/LEIAME.md`).

**O que NÃO é responsabilidade dele (fronteiras comprovadas pelo código):**
- **Não é BI/painel de diretoria do negócio.** Não lê pedidos, orçamentos, metas de venda, financeiro, compras,
  estoque ou entregas de nenhum outro sistema. Única chamada externa de dados é ao **próprio** Supabase
  (`VITE_SUPABASE_URL`) — grep de `pgxfvjmuubtbowutlide`, `doufsxqlfjyuvxuezpln`, `bitrix`, `n8n`, `champions`,
  `singu`, `zapp`, `departamento_pessoal` em `src/` e `supabase/functions/` = **zero** chamadas (só a palavra
  "singular"/"colaboradores" em textos).
- **Não é o cadastro de colaboradores (isso é do DP).** Pessoas são digitadas à mão na tela `/people` e ficam na
  tabela própria `registered_persons` (`src/components/people/usePeopleData.ts:71-78`), com `department` e `role` em
  **texto livre** (`supabase/migrations/20251219_facial_recognition.sql:29-45`). Nenhum vínculo com
  Departamento_Pessoal_V3.
- **Não controla ponto/folha.** A folha de pagamento e o espelho de ponto são processo do Financeiro com "sistema de
  ponto" externo (servidor: `processos_financeiro.pdf` §4–5). O Visão mede presença por câmera, mas não emite ponto.
- **Não participa do fluxo pedido-a-entrega.** Nenhuma etapa do orçamento → OS → compra → gravação → expedição
  passa por ele.
- **Metas & KPIs do Visão ≠ metas comerciais.** A tela `/goals-alerts` trata de "Tempo produtivo mínimo, Máx. pausas
  por turno, Pontualidade, Tempo ocioso, Permanência em zona produtiva, Detecções comportamentais"
  (`src/pages/goals-alerts/goalsTypes.ts:33-96`) — metas comportamentais medidas por câmera, não metas de venda
  (essas são do Promo Champions / Task Gifts).

**Candidato a "painel de diretoria que consome todos os sistemas":** nenhum encontrado neste repositório. No servidor,
`40 - SISTEMAS\Bitrix24\Vision360\` contém um plano "Bitrix24 - Vision360º" (lista de integrações para centralizar
tudo no Bitrix: XBZ, Spot, Asia, Só Marcas, Lalamove, Bling, Gmail, assistentes de IA por departamento) e
"Listagem de Sistemas Conectados" (cita Power BI como "Plano 2 - se Grafana não funcionar"). Isso é **[PLANEJADO]**
e pertence ao dossiê do Bitrix24, não ao Visão (`ps/copias/bitrix/054_Bitrix24 - Vision360º.xlsx`,
`055_Listagem de Sistemas Conectados.xlsx`).

---

## 3. Funcionalidades exaustivas

Status de tela: a classificação vem da auditoria do repo (`docs/estado/01-FRONTEND.md`, atualizada até 2026-12-02)
conferida com o código atual. Nota importante: até 2026-12-02 as 10 tabelas centrais tinham RLS sem política de
SELECT (nenhum usuário lia nada) e um seed de demonstração reinseria câmeras falsas sem parar (87.433 câmeras e
~24 mil alertas falsos, limpos na PR #268) — `docs/estado/12-SESSAO-2026-12-02.md` §1–2. Logo, "[REAL]" aqui =
código ligado ponta a ponta; **uso real pela Promo não comprovado**.

Menu lateral (grupos): Monitoramento · Segurança · Inteligência · Gestão · Configurações
(`src/components/sidebar/config/categories.ts:59-410`).

### 3.1 Todas as rotas de `src/App.tsx`

Guarda: `ProtectedLayoutRoute` = exige login; `minRole` = papel mínimo (`src/components/ProtectedRoute.tsx:11-39`).

| # | Rota | Tela (título) | Componente | Papel mín. | Status |
|---|---|---|---|---|---|
| 1 | `/` | Início (landing; logado vai ao app) | `Index` | público | [PARCIAL] landing estática |
| 2 | `/auth` | Autenticação (login/cadastro, Google/Apple via Lovable, MFA TOTP) | `Auth` | público | [REAL] |
| 3 | `/login`, `/register` | → `/auth` | redirecionamento | — | — |
| 4 | `/persons` | → `/people` | redirecionamento | — | — |
| 5 | `/vehicles` | → `/license-plate` | redirecionamento | — | — |
| 6 | `/auth/callback` | Retorno do OAuth | `AuthCallback` | público | [REAL] |
| 7 | `/reset-password` | Redefinir senha | `ResetPasswordPage` | público | [REAL] |
| 8 | `/docs/api` | Documentação da API pública | `ApiDocsPage` | público | [PARCIAL] sem dados |
| 9 | `/precos` (`/pricing` →) | Planos de assinatura | `PricingPage` | público | [PARCIAL] sem pagamento (nenhum gateway existe) |
| 10 | `/dashboard` | Dashboard (widgets de câmeras, alertas, regras) | `DashboardV2` | login | [REAL] |
| 11 | `/cameras` (`/cameras/novo` → `?novo=1`) | Câmeras: lista, cadastrar (assistente com ONVIF, teste de porta, validação RTSP), editar | `CamerasPage` | login | [REAL] |
| 12 | `/cameras/:id` → `status`; `/cameras/:id/status` | Status da câmera | `CameraStatusPage` | login | [REAL] |
| 13 | `/cameras/frota` (`/frota` →) | Painel da frota (saúde das câmeras) | `CameraFleetHealthPage` | login | [REAL] |
| 14 | `/visualizacoes` (`/favoritos` →) | Visualizações favoritas (mosaicos salvos) | `FavoriteViewsPage` | login | [PARCIAL] |
| 15 | `/dispositivos` | Conexão por Registro (gravador atrás de NAT se registra sozinho) | `DeviceRegistrationsPage` | login | [PARCIAL] tabela vazia |
| 16 | `/monitor/:cameraId` | Monitor destacado (janela só com a câmera) | `DetachedMonitorPage` | login | [PARCIAL] depende do MediaMTX |
| 17 | `/alerts` | Alertas (lista, filtro, marcar lido, exportar) | `AlertsPage` | login | [REAL] |
| 18 | `/alerts-timeline` | Linha do tempo de alertas | `AlertsTimelinePage` | login | [REAL] |
| 19 | `/event-alerts` | Dashboard de alertas de evento (abrir/reconhecer/resolver) | `EventAlertsDashboardPage` | login | [REAL] |
| 20 | `/eventos/fora-de-area` | Pessoas fora da área permitida | `OutOfAreaEventsPage` | login | [REAL] (lê `zone_events`) |
| 21 | `/eventos/noturnos` | Alertas noturnos suspeitos | `NightSuspiciousEventsPage` | login | [REAL] |
| 22 | `/notificacoes` | Notificações de incidentes (destinatários) | `IncidentNotificationsPage` | login | [PARCIAL] |
| 23 | `/relatorio-semanal` | Relatório semanal consolidado | `WeeklyReportPage` | login | [REAL] |
| 24 | `/evaluation` | Avaliação de detecções (verdadeiro/falso positivo) | `EvaluationPage` | login | [PARCIAL] |
| 25 | `/zones` | Zonas (desenhar áreas na imagem) | `ZonesPage` | login | [REAL] |
| 26 | `/recordings` | Gravações (lista + modo Timeline com zoom, desde 2026-12-06) | `RecordingsPage` | login | [PARCIAL] `video_clips` vazia; 0 de 10 buckets com objeto |
| 27 | `/playback` | Playback sincronizado multi-câmera | `SyncPlaybackPage` | login | [PARCIAL] |
| 28 | `/playback/downloads` (`/nvr-downloads` →) | Baixar gravação do NVR (Dahua, conversão .dav→MP4) | `NvrDownloadsPage` | login | [PARCIAL] |
| 29 | `/playback/downloads/history` | Histórico de downloads | `NvrDownloadHistoryPage` | login | [PARCIAL] |
| 30 | `/analytics` | Analytics geral | `AnalyticsPage` | login | [PARCIAL] séries com `Math.random()` (`AnalyticsPage.tsx:173-212`) |
| 31 | `/settings` | Configurações gerais | `SettingsPage` | manager | [PARCIAL] |
| 32 | `/security` | Segurança (auditoria, acessos, regras) | `SecurityPage` | manager | [REAL] |
| 33 | `/face-recognition` | Reconhecimento facial ao vivo | `FaceRecognitionPage` | login | [PARCIAL] |
| 34 | `/busca-de-faces` (`/face-search` →) | Busca de faces nos registros | `FaceSearchPage` | operator | [PARCIAL] |
| 35 | `/license-plate` | Placas (ALPR, veículos cadastrados, histórico) | `LicensePlatePage` | login | [REAL] histórico; [PARCIAL] análise por upload grava placa aleatória se a IA falha (`LicensePlateRecognition.tsx:41,69-77`) |
| 36 | `/heatmap` | Mapa de calor | `HeatmapPage` | login | [PARCIAL] 100 pontos aleatórios (`useHeatmap.tsx:199-212`) |
| 37 | `/reports` | Relatórios (alertas, reconhecimentos, câmeras, zonas) | `ReportsPage` | login | [REAL] |
| 38 | `/ppe` | EPI (capacete, colete, luvas… por zona) | `PPEPage` | login | [REAL] (dados de seed) |
| 39 | `/people` | **Colaboradores/Pessoas** (cadastro com foto, lista branca/negra/VIP/funcionário/visitante/terceiro) | `PeoplePage` | operator | [REAL] (12 pessoas, digitadas no próprio Visão) |
| 40 | `/recognition-logs` | Logs de reconhecimento | `RecognitionLogsPage` | login | [REAL] |
| 41 | `/recognition-analytics` | Analytics de reconhecimento | `RecognitionAnalyticsPage` | login | [REAL] |
| 42 | `/stream-settings` | Config. de stream (MediaMTX) | `StreamSettingsPage` | manager | [PARCIAL] |
| 43 | `/telegram-settings` | Config. Telegram | `TelegramSettingsPage` | manager | [PARCIAL] sem credencial em produção |
| 44 | `/notification-settings` | Config. de notificações (e-mail, WhatsApp, webhook) | `NotificationSettingsPage` | manager | [PARCIAL] |
| 45 | `/stream-alert-thresholds` | Parâmetros de alerta de stream | `StreamAlertThresholdsPage` | manager | [PARCIAL] |
| 46 | `/automation-rules` | Regras de automação (gatilho → condição → ação) | `AutomationRulesPage` | manager | [PARCIAL] |
| 47 | `/profile` | Perfil (avatar, MFA, excluir/exportar meus dados — LGPD) | `ProfilePage` | login | [REAL] |
| 48 | `/help` | Ajuda (conteúdo estático) | `HelpPage` | login | [REAL] |
| 49 | `/panic-events` | Eventos de pânico (botão de pânico) | `PanicEventsPage` | login | [REAL] |
| 50 | `/schedules` | Agendamentos de câmera (armar/desarmar, gravar) | `SchedulesPage` | login | [PARCIAL] |
| 51 | `/timelapse` | Timelapse | `TimelapsePage` | login | [PARCIAL] |
| 52 | `/motion-masks` | Máscaras de movimento | `MotionMasksPage` | login | [PARCIAL] |
| 53 | `/stream-health` | Saúde dos streams | `StreamHealthPage` | login | [PARCIAL] |
| 54 | `/bandwidth-monitor` | Consumo de banda | `BandwidthMonitorPage` | login | [PARCIAL] |
| 55 | `/productivity` | **Produtividade** de colaboradores | `ProductivityDashboardPage` | login | [PARCIAL] **sempre vazia**: `generateProductivityData()` retorna `[]` porque a tabela `activity_logs` não existe (`ProductivityDashboardPage.tsx:66-72,109-118`) |
| 56 | `/behavior-detection` | Detecção de comportamento | `BehaviorDetectionPage` | login | [PARCIAL] câmera sorteada e mock no erro da IA (`BehaviorDetectionPage.tsx:86`; `useBehaviorAnalysis.ts:126-128`) |
| 57 | `/journey-reports` | **Relatórios de jornada** (entrada/saída por zona, pontualidade; envia por Telegram) | `JourneyReportsPage` | login | [REAL] desde 2026-12-02 (lê `registered_persons`, `recognition_logs`, `zone_events`, `zones` — `components/journey/useJourneyData.ts:67-124`) |
| 58 | `/collaborator-flow` | **Fluxo de colaboradores** entre zonas (ocupação = entradas − saídas) | `CollaboratorFlowMapPage` | login | [REAL] desde 2026-12-02 (`CollaboratorFlowMapPage.tsx:41,59`) |
| 59 | `/goals-alerts` | **Metas & KPIs** comportamentais por colaborador | `GoalsAlertsPage` | login | [PARCIAL] sem fonte de dados; sem pessoas mostra 8 colaboradores fictícios (`GoalsAlertsPage.tsx:70-81`) |
| 60 | `/users` | Gestão de usuários (listar, trocar papel) | `UserManagementPage` | admin | [REAL] |
| 61 | `/coverage` | Cobertura de testes (JSON estático) | `CoveragePage` | admin | [PARCIAL] ferramenta interna de dev |
| 62 | `/operations` | Operações (saúde do banco, cron, erros de edge, ~60 RPCs) | `OperationsPage` | admin | [REAL] |
| 63 | `/test-mode` | Modo teste (simular regras sem disparar) | `TestModePage` | manager | [PARCIAL] |
| 64 | `/agentes-locais` | Agentes locais (instalador na rede do cliente que acha câmeras) | `LocalAgentsPage` | manager | [PARCIAL] tabela vazia |
| 65 | `/rede-colaborativa` | Rede colaborativa (compartilhar alertas entre organizações) | `CollabNetworkPage` | manager | [REAL] |
| 66 | `/manutencao` (`/maintenance` →) | Console de manutenção | `MaintenanceConsolePage` | admin | [REAL] |
| 67 | `/esquemas-de-alarme` (`/alarm-schemes` →) | Esquemas de alarme (armado/desarmado, escalonamento) | `AlarmSchemesPage` | manager | [PARCIAL] |
| 68 | `/planta-baixa` | Planta baixa com câmeras posicionadas | `SitePlanPage` | operator | [REAL] |
| 69 | `/conferencia-atestado` | Conferência de atestado de trajetória | `AttestationConferencePage` | manager | [PARCIAL] |
| 70 | `/registro-probatorio` | Registro probatório (exportar evidência selada) | `EvidenceExportsPage` | manager | [REAL] |
| 71 | `/nvrs`, `/nvrs/:id` | NVRs (gravadores) e detalhe | `NvrsPage`, `NvrDetailPage` | manager | [PARCIAL] tabela vazia |
| 72 | `/admin/api-usage` | Uso da API pública | `ApiUsageDashboardPage` | admin | [PARCIAL] |
| 73 | `/admin/csp-reports` | Relatórios CSP (segurança do navegador) | `CspReportsDashboardPage` | admin | [PARCIAL] |
| 74 | `/cls-report`, `/dev/loading-states` | Ferramentas de dev (só com `VITE_DEV_ROUTES`) | — | login | dev |
| 75 | `/__test/live-preview`, `/__test/ptz-calibration` | Harness de teste E2E | — | — | dev |
| 76 | `/acesso-negado`, `*` | Acesso negado / 404 | `AcessoNegado`, `NotFound` | — | [REAL] |

Fonte: `src/App.tsx:206-1016` (extração path → componente → `minRole` → título de `withRouteErrorBoundary`).
34 das 76 rotas reais não estão no menu lateral (`docs/estado/01-FRONTEND.md`, tabela de medições).

### 3.2 Edge functions (`supabase/functions/*`, 78)

Chamador e status resumidos de `docs/estado/03-BACKEND-EDGE.md:144-216` e do cabeçalho de cada `index.ts`.

**Câmeras, stream e dispositivos**
- `mediamtx-proxy` — ponte autenticada entre o navegador e a Control API do MediaMTX (`useMediaMTX.ts:80,93`).
- `resolve-camera-url` — monta a URL RTSP com credencial da vault (só chamado por outras edges).
- `camera-credentials-vault` — cofre de usuário/senha das câmeras (criptografia envelope, auditoria).
- `validate-rtsp-stream` — testa handshake/latência RTSP; alerta crítico.
- `rtsp-preview` — prévia HLS efêmera ao cadastrar câmera.
- `rtsp-revalidate-scheduler` — revalida RTSPs a cada minuto (pg_cron).
- `stream-health-probe` — sonda saúde dos streams, grava `stream_health_checks`.
- `camera-health-monitor` — monitor de saúde das câmeras (cron + painel da frota).
- `fleet-health` — consulta agregada da saúde da frota.
- `camera-port-probe` — diagnóstico de porta antes da descoberta.
- `onvif-autodiscover` — descobre câmera ONVIF e pré-preenche o cadastro.
- `onvif-event-puller` — puxa eventos nativos ONVIF (PullPoint) — dormente.
- `firmware-fingerprint` — detecta marca/modelo pelo firmware.
- `camera-ptz-control` — mover câmera PTZ (ONVIF/Hikvision/Dahua/Axis).
- `ptz-onvif-discover` — descobre capacidades e presets PTZ.
- `ptz-presets-import` — importa presets da câmera.
- `ptz-backends-test` — testa backends PTZ no assistente.
- `camera-io-control` — aciona relés/entradas físicas ONVIF.
- `wizard-apply-camera-setup` — aplica o assistente de cadastro (idempotente).
- `agent-pair` — gera token de pareamento do Agente Local.
- `agent-ingest` — recebe heartbeat/descobertas do Agente Local e opera relé HTTP.
- `device-connect` — porta pública da "Conexão por Registro" (gravador atrás de NAT).
- `device-commands` — gravador busca ordens pendentes.
- `ingest-auth` — webhook de autenticação de publish/unpublish do MediaMTX.
- `frame-producer` — alimenta o pipeline de visão sem depender de aba aberta.
- `process-frame` — processa quadro (sem chamador; citado só em comentários).

**IA de visão**
- `analyze-image` — análise geral de imagem (objetos/EPI) via provedor de visão.
- `detect-faces` — detecta rostos.
- `compare-faces` — compara rosto com cadastro.
- `generate-face-encoding` — gera assinatura facial (não fabrica quando a IA falha).
- `analyze-license-plate` — lê placa.
- `detect-behavior` — comportamento suspeito.
- `insightface-detect`, `insightface-encode`, `insightface-analyze`, `insightface-liveness`,
  `insightface-migrate-batch` — trilha alternativa via Replicate (InsightFace/ArcFace) — [PLANEJADO/sem credencial].
- Provedor real: `_shared/visionProvider.ts:34-86` escolhe **SiliconFlow** ou **Lovable AI Gateway**
  (`google/gemini-1.5-flash`).

**Alertas, regras e notificações**
- `process-automation-rules` — motor de regras (gatilho → ações: alertar, notificar, gravar, armar, acionar saída).
- `replay-rule-execution` — reexecuta regra no modo teste.
- `promote-test-executions` — promove execuções do modo teste para produção.
- `send-alert-notification` — envia alerta por e-mail (Resend), WhatsApp (API estilo Evolution) e webhook
  (`index.ts:94-137,217-308`).
- `send-telegram` — envia mensagem Telegram (inclusive relatório de jornada).
- `telegram-bot` — bot do Telegram do sistema.
- `monitoring-center-dispatch` — despacha alarmes para central de monitoramento (SIA DC-09/Contact ID) — dormente.
- `maintenance-alerts-dispatch` — envia alertas de manutenção do banco por e-mail.
- `connectivity-resolution-alert`, `preview-telemetry-alert`, `cron-watchdog`, `cron-watchdog-escalate`,
  `watchdog-ack-sla-alert`, `vault-coverage-watchdog`, `glacier-stuck-monitor` — vigias de saúde do próprio sistema.
- `alertmanager-silence` — silencia alertas no Alertmanager.

**Evidência, mídia e retenção**
- `evidence-seal` — servidor sela a prova (hash/cadeia de custódia).
- `timeline-attest` — emite atestado de trajetória.
- `upload-media` — recebe snapshot/clipe (também do worker `media-uploader`).
- `resolve-media-url` — URL assinada de mídia em qualquer camada (quente/morna/fria).
- `promote-hot-to-warm`, `archive-warm-to-cold`, `storage-tiering-orchestrator` — Supabase Storage → Cloudflare R2 →
  AWS S3 Glacier.
- `nvr-recording-download`, `nvr-recording-convert` — baixa do NVR Dahua e converte .dav→MP4.
- `timelapse-capture`, `timelapse-render` — timelapse.
- `run-retention` — dispara retenção (sem chamador; o cron chama SQL direto).
- `forget-user-media` — apaga mídia de um titular (LGPD).

**Conta, admin, API e observabilidade**
- `admin-users` — lista usuários e troca papel (só admin) (`admin-users/index.ts:76-81`).
- `delete-my-account`, `export-my-data` — direitos do titular (LGPD art. 18).
- `settings-backup` — exporta/importa configuração.
- `public-api` — API REST v1 (`/v1/cameras`, `/v1/events`, `/v1/alerts`, `/v1/panic`…) — [PARCIAL], sem consumidor
  conhecido.
- `admin-slow-queries` — consultas lentas do banco.
- `metrics-prometheus` — métricas para Prometheus.
- `csp-report`, `csp-anomaly-notify` — relatórios de violação CSP.
- `health` — health check público.
- `check-ip` — whitelist de IP (sem chamador funcional: `/api/check-ip` não é roteado).
- `get-mapbox-token` — entrega token público do Mapbox (mapa de câmeras).

Contagem da auditoria (74 funções na época): 17 totais, 47 parciais, 3 iniciadas, 7 mortas
(`docs/estado/03-BACKEND-EDGE.md:23`). Em 2026-08-16 todos os 14 cron jobs que chamavam edges apontavam para o host
antigo (0% de sucesso); medido em 2026-12-02: 0 de 70 jobs citam o host antigo (`AGENTS.md`, seção Banco).

### 3.3 Tabelas principais (169 tabelas em `public`, 61 com dados em 2026-08-16)

| Entidade | Tabela | Campos-chave | Linhas (2026-08-16 / 12-02) |
|---|---|---|---|
| Câmera | `cameras` | nome, `stream_url` (com credencial, só a vault lê), status (`camera_status`), protocolo | 35 / 19 após limpeza |
| Alerta | `alerts` | `type` (`alert_type`), `severity`, `camera_id`, `is_read`, `is_test`, `message`, `thumbnail` | 26.879 (inflado por seed) / 993 |
| Alerta de evento | `event_alerts` | severidade, status `open/acknowledged/resolved/dismissed` | 60 |
| Zona | `zones`, `zone_events` (enter/exit) | polígono, câmera, tipo | 32 / 384 |
| Pessoa / colaborador | `registered_persons` | `name`, `document`, `company`, `department`, `role` (texto livre), `list_type`, `status`, `face_encoding`, `allowed_cameras`, `access_schedule`, `last_seen_at` | 12 |
| Reconhecimento | `recognition_logs` (particionada) | pessoa, câmera, confiança, data | 250 |
| Placas | `registered_plates`, `plate_detections` | placa, lista, câmera | 15 / 100 |
| EPI | `ppe_zones`, `ppe_violations`, `ppe_configs` | tipo de EPI faltante | 6 / 12 / 3 |
| Pânico | `panic_events` | origem, câmera | 6 |
| Regras | `rules`, `rule_executions` | categoria, condição, ação | 8 / 0 |
| Evidência | `evidence_exports`, `timeline_attestations` | hash, selo | 25 / 0 |
| Organização | `organizations`, `organization_members` (`org_role` owner/admin/member/viewer) | multi-tenant | 3 / 3 |
| Usuário | `profiles`, `user_roles` (`app_role`) | papel | 1 / 2 |
| Planta | `site_plans`, `site_plan_placements` | câmeras na planta | 3 / 6 |
| Gravação | `video_clips`, `media_assets`, `stream_recordings` | camada `hot/warm/cold` | 0 |

Fonte: `src/integrations/supabase/types.ts` (175 blocos `Row`); contagens de `docs/estado/_FATOS_RUNTIME.md` e
`docs/estado/12-SESSAO-2026-12-02.md` §1. **Não existe** tabela `activity_logs` (base prometida da produtividade).

---

## 4. Ciclo de vida / estados

Enums de `src/integrations/supabase/types.ts` (bloco `Enums`):

- **Câmera** (`camera_status`): `online` → `warning` → `alert` → `offline`. Transição por sondas automáticas
  (`stream-health-probe`, `camera-health-monitor`, cron) — ninguém age manualmente.
- **Stream** (`stream_status`): `connecting` → `active` | `error` | `inactive`.
- **Alerta de evento** (`event_alert_status`): `open` → `acknowledged` (operador reconhece) → `resolved` ou
  `dismissed`; resolução codificada em `alarm_resolution_code`: `incident_confirmed`, `handled_on_site`,
  `no_action_needed`, `false_positive`, `duplicate`, `test`. Quem age: `operator`/`manager`.
- **Alerta simples** (`alerts`): `is_read` falso → verdadeiro (usuário marca como lido).
- **Tipos de alerta** (`alert_type`): security, safety, operations, access, analytics, absence, agglomeration,
  anomaly, panic, arm_disarm, scene_change, camera_offline, recurrent_vehicle, qr_code_event.
- **Eventos de câmera** (`camera_event_type`): motion, person/vehicle/face/plate_detected, zone_entry, zone_exit,
  loitering, tampering, offline, online, ppe_violation, behavior_anomaly, panic, manual.
- **Regra** (`rule_action`): alert, notify, record, lockdown, dispatch, arm, disarm, panic, trigger_output;
  severidade `low/medium/high/critical`.
- **Revisão de detecção** (`event_review_verdict`): true_positive, false_positive, false_negative, uncertain.
- **Pessoa** (`person_status`): `pending` → `active` → `inactive` | `blocked`; lista (`person_list_type`):
  whitelist, blacklist, vip, employee, visitor, contractor, unknown
  (`supabase/migrations/20251219_facial_recognition.sql:12-21`).
- **Mídia** (`storage_tier`): `hot` → `warm` (R2) → `cold` (Glacier); restauração (`restore_status`): none →
  in_progress → available → expired. Disparado por cron (`storage-tiering-orchestrator`, a cada 15 min).
- **Notificação** (`notification_dispatch_status`): pending → sent | skipped | failed; canal `email` | `whatsapp`.

Não há kanban de pedido/OS/compra/entrega — o sistema não tem essas entidades.

---

## 5. Perfis e permissões

- **Login próprio**: Supabase Auth do projeto `pmzxbffnbenkmzpnbehb`, e-mail/senha com cadastro aberto
  (`src/contexts/AuthContext.tsx:42-60`), OAuth Google/Apple via Lovable Cloud Auth
  (`src/components/OAuthButtons.tsx:45`), MFA TOTP para quem ativou (PR #209). **Não recebe colaboradores nem cargos
  do DP** — nenhum SSO, nenhuma sincronização.
- **Papéis do app** (`app_role`, tabela `user_roles`): hierarquia `viewer` < `operator` < `manager` < `admin`;
  padrão `viewer` (`src/hooks/useUserRole.ts:7,20-27,97`).
  - `viewer`: vê dashboard, câmeras, alertas, relatórios, telas de gestão.
  - `operator`: + Pessoas/Colaboradores, Busca de faces, Planta baixa.
  - `manager`: + Configurações, Segurança, streams, Telegram, notificações, regras de automação, modo teste, agentes
    locais, rede colaborativa, esquemas de alarme, atestado, registro probatório, NVRs.
  - `admin`: + Usuários, Operações, Manutenção, Cobertura, Uso da API, CSP.
  - Troca de papel só pela tela `/users` → edge `admin-users` (POST `user_id`, `new_role`).
- **Papel na organização** (`org_role`): owner, admin, member, viewer (multi-tenant).
- **Capacidades finas**: `user_capability_grants` (`src/lib/permissions/capabilities.ts:58`) — tabela vazia.

---

## 6. Integrações

### Entradas
| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Câmeras IP / NVR na rede da empresa | vídeo RTSP, eventos ONVIF, gravações Dahua | MediaMTX (VPS) + edges ONVIF/NVR + Agente Local | [PARCIAL] — streams funcionam em teste; 0 mídia armazenada | `docs/estado/06-INTEGRACOES.md`; `_FATOS_RUNTIME.md` (0 de 10 buckets) |
| MediaMTX | webhook publish/unpublish | `ingest-auth` | [PLANEJADO]/sem chamador | `03-BACKEND-EDGE.md:178` |
| Agente Local (instalado no PC da sede) | descobertas, heartbeat | `agent-ingest`, `agent-pair` | [PARCIAL] tabela vazia | `agent/src/relay.ts:80` |
| Usuário (cadastro manual) | pessoas/colaboradores com foto, placas, zonas | telas `/people`, `/license-plate`, `/zones` | [REAL] | `usePeopleData.ts:71-78` |
| **DP (Departamento_Pessoal_V3)** | colaboradores, cargos, departamentos | — | **não existe** | grep zero |
| **Promo Champions / Gifts / Finance / Supply / SINGU / Zapp / Bitrix24 / n8n** | indicadores | — | **não existe** | grep zero; `docs/estado/10-PLANEJADO-VS-IMPLEMENTADO.md:407` (N-206: Bitrix24 prometido, ❌) |

### Saídas
| Para | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Telegram | alertas, relatório de jornada, alertas de CSP/watchdog | Bot API | [PARCIAL] — código real, **credencial ausente em produção** | `06-INTEGRACOES.md` (Telegram); `send-telegram/index.ts` |
| E-mail | alertas e manutenção | **Resend** | [PARCIAL] — credencial ausente em produção | `send-alert-notification/index.ts:94,122-137` |
| WhatsApp | alertas | POST `{WHATSAPP_API_URL}/message/sendText/{instance}` (padrão **Evolution API**, direto, **não** via Zapp Web) | [PLANEJADO]/sem credencial | `send-alert-notification/index.ts:226-243` |
| Webhook genérico | `alert.created` com HMAC | HTTP | [PLANEJADO] | `send-alert-notification/index.ts:251-308` |
| Central de monitoramento 24h | alarmes SIA DC-09/Contact ID | HTTP para receptoras | [PLANEJADO] dormente | `monitoring-center-dispatch/index.ts:1-9` |
| API pública | câmeras, eventos, alertas, pânico | `public-api` v1 + OpenAPI + SDK TS | [PARCIAL], OpenAPI ainda aponta para o host antigo | `public/openapi.yaml:1-25` |
| Prometheus/Grafana/Alertmanager | métricas e alertas de infraestrutura | scrape/API | [PARCIAL] | `observability/` |

### Externas (não Promo)
- IA: **SiliconFlow** e **Lovable AI Gateway** (Gemini 1.5 Flash) [PARCIAL]; **Replicate** (InsightFace) [PLANEJADO];
  face-api.js e TensorFlow.js no navegador [PARCIAL] (`_shared/visionProvider.ts`; `06-INTEGRACOES.md`).
- Armazenamento: Supabase Storage, **Cloudflare R2**, **AWS S3 Glacier** [PLANEJADO] (sem objetos).
- Mapa: **Mapbox** [PARCIAL].
- **Não usa**: Evolution via Zapp, Bling, Sefaz/NF, bancos, XBZ, Stricker/SPOT, Asia, Só Marcas, Rodonaves, Loggi,
  Lalamove, Melhor Envio, Gmail, Stripe/pagamentos, SMS (grep zero — `06-INTEGRACOES.md`, tabela de mensageria).

---

## 7. Linha do tempo do sistema dentro do processo da empresa

O Visão **não entra** em nenhuma etapa do fluxo orçamento → pedido → OS → compra → gravação → expedição → pós-venda.
Ele corre **em paralelo**, o dia todo, nas sedes:

1. **Gatilho de entrada**: câmera publica vídeo / pessoa ou veículo aparece / horário de jornada começa.
2. **Passos internos**: MediaMTX recebe stream → IA detecta rosto/placa/EPI/comportamento → grava `recognition_logs`,
   `zone_events`, `plate_detections` → regras de automação avaliam → alerta.
3. **Quem executa**: automático (IA + cron); quem olha é o **operador de segurança/portaria** (papel `operator`) e o
   **gestor/dono** (`manager`/`admin`), que também consulta Jornada, Fluxo de colaboradores e Relatório semanal.
4. **Gatilho de saída**: alerta enviado por Telegram/e-mail/WhatsApp; relatório de jornada enviado por Telegram;
   evidência selada exportada.
5. **Para onde vai**: para pessoas (gestor), não para outros sistemas.

**Pontos de contato potenciais com o fluxo** (nenhum implementado — todos [PLANEJADO] por inferência, NÃO VERIFICADO
em plano escrito): (a) câmera da área de **Triagem/Tratamento em SP** registrando chegada de caixas (os BPMN de
Tratamento pedem contagem e etiqueta QR — ver §11); (b) presença/jornada como insumo do **ponto** do DP; (c) placa de
veículo de **transportadora/coleta** na expedição (`alert_type` já tem `recurrent_vehicle` e `qr_code_event`).

---

## 8. Planejado e ainda não feito / lacunas

- **Produtividade, Metas & KPIs**: telas existem, dado não. Falta a fonte `activity_logs` (`ProductivityDashboardPage.tsx:109-118`;
  `goalsTypes.ts:102`). Metas mostra 8 colaboradores fictícios quando não há cadastro.
- **Integrações prometidas nos planos do servidor** (`VIS-O_PARTE2_INTEGRACOES.md`, índice de 23: AWS, Azure, GCP,
  Firebase, SMTP/SendGrid, Telegram, WhatsApp, Twilio, Slack, Discord, WebRTC, FFmpeg, GStreamer, OpenAI, Anthropic,
  Stripe, MercadoPago, **Bitrix24**, Microsoft Graph, Google Calendar, Twitch, YouTube, Zoom) e dadas como "✅ 100%"
  na `VIS-O_SPEC_DEFINITIVA_v3.md:78`. Realidade: só Telegram/Resend/WhatsApp-Evolution/IA/R2/S3 existem em código, e
  sem credencial; Bitrix24 = ❌ (`docs/estado/10-PLANEJADO-VS-IMPLEMENTADO.md:407`, N-206).
- **Mídia nunca armazenada**: 0 de 10 buckets com objetos; gravações/timelapse/evidência de vídeo sem conteúdo real.
- **Credenciais de produção ausentes**: Telegram e Resend provados ausentes; WhatsApp sem config
  (`docs/estado/11-CREDENCIAIS-PRODUCAO.md`).
- **Drift de banco**: 397 migrations no repo × 3 registradas em `schema_migrations` (medido 2026-08-16).
- **Código morto**: 373 de 1.186 arquivos de `src/` inalcançáveis (31,5%) — por regra do dono, trabalho a terminar,
  não a apagar (`docs/estado/01-FRONTEND.md`).
- **Fronteira com DP**: cadastro de colaboradores duplicado (Visão `registered_persons` × DP). Se o Visão for usado
  para jornada, deveria **receber** colaboradores/cargos/departamentos do DP — não existe e não está planejado em
  nenhum doc encontrado.
- **Conflito de nome**: o servidor colocou o departamento **Gestão** (organograma, processos, tarefas e metas) dentro
  de `40 - SISTEMAS\Visão\Gestão`; o produto não trata nada disso. Decisão de negócio pendente: ou o Visão ganha um
  módulo de gestão empresarial (indicadores dos sistemas), ou a pasta Gestão deve apontar para outro sistema
  (ex.: Promo Champions para metas, Task Gifts para tarefas/incentivo).

---

## 9. Equivalente no Bitrix24

Nenhum. O Bitrix24 não tem módulo de câmeras. As telas "Gestão" do Visão (jornada, metas comportamentais) não
correspondem a funil/SPA do Bitrix. O plano **Vision360** fica em `40 - SISTEMAS\Bitrix24\Vision360\` e é uma visão de
integração do Bitrix, sem relação com o código do Visão (só semelhança de nome) — NÃO VERIFICADO se o dono
pretendia que o Visão herdasse esse papel.

---

## 10. Fontes consultadas

**Repositório** (`~/projetos/Visao_V2`, main `dbef130ff`): `AGENTS.md`; `ESTADO_ATUAL.md`; `src/App.tsx`;
`src/components/sidebar/config/categories.ts`; `src/hooks/useUserRole.ts`; `src/components/ProtectedRoute.tsx`;
`src/contexts/AuthContext.tsx`; `src/pages/ProductivityDashboardPage.tsx`; `src/pages/GoalsAlertsPage.tsx`;
`src/pages/goals-alerts/goalsTypes.ts`; `src/components/journey/useJourneyData.ts`;
`src/pages/CollaboratorFlowMapPage.tsx`; `src/components/people/usePeopleData.ts`; `src/pages/PricingPage.tsx`;
`src/integrations/supabase/types.ts`; `supabase/migrations/20251219_facial_recognition.sql`;
`supabase/functions/*/index.ts` (cabeçalhos), `_shared/visionProvider.ts`, `_shared/cors.ts`,
`send-alert-notification/index.ts`, `admin-users/index.ts`; `.env.example`; `docs/agentes/{deploy-infra,regras-dominio}.md`;
`docs/estado/{01-FRONTEND,03-BACKEND-EDGE,06-INTEGRACOES,10-PLANEJADO-VS-IMPLEMENTADO,12-SESSAO-2026-12-02,_FATOS_RUNTIME}.md`.

**Docs extras**: `~/projetos/_docs/Visao_V2/MAPA-INTEGRACAO.md` (branches pendentes; nada de negócio).

**Acervo**: `~/Acervo-IA/sistemas/visao/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/VISÃO/overview.md`;
`~/Acervo-IA/projetos-claude/Ti01/VISÃO/PROJETO.md`; busca `buscar "visão" --tema visao`.
Memória: `~/.claude/projects/-mnt-c-Users-Joaquim-Ataides/memory/organizacao-gtd-servidor-gestao.md` (linha 50).

**Servidor** (`\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\`; listagem completa em
`~/projetos/_tmp/claude/manual/ps/visao-ls.out`, script `ps/visao-ls.ps1`; cópias em `ps/copias/visao/` via
`ps/visao-copy.ps1` + `ps/visao-copy-list.txt`): `LEIA-ME.txt`; `02 - Planos e Análises\VIS-O_SPEC_DEFINITIVA_v3.md`,
`VIS-O_FUNCIONALIDADES_COMPLETAS.md`, `VIS-O_PARTE2_INTEGRACOES.md`, `VIS-O_ESPECIFICACAO_FINAL_EXAUSTIVA_v2.md`,
`VIS-O_AUDITORIA_COMPLETA_GITHUB_API.md`. `01 - Ideias e Requisitos` e `03 - APIs e Integrações` estão vazias.
Documentos de processo da subpasta `Gestão` listados na §11.

---

## 11. Processos documentados da empresa (servidor Gestão)

Raiz: `\\192.168.1.200\Gestão\40 - SISTEMAS\Visão\Gestão\`. Abaixo, `RP26` =
`Gestão\Organograma e Processos 2026\Rotinas e Processos\` (versão mais nova) e `RPold` = `Gestão\Rotinas e Processos\`
(cópia anterior, com 2 docs de Artes que não estão na de 2026). Cópias lidas em
`~/projetos/_tmp/claude/manual/ps/copias/visao/`.

### 11.0 Panorama — quais documentos existem e de quando

| Doc | Data | O que cobre | Caminho |
|---|---|---|---|
| **Documentação de Processos da PromoBrindes (BPMN)** — 14 processos ponta a ponta, desenhados para um futuro portal/sistema | 23/10/2023 | Comercial, Compras, Artes, Tratamento, Manuseio, Logística, Expedição, Financeiro | `RP26\Portal_Promo_Doc_BPMN (1).pdf` (também `RPold\Portal_Promo_Doc_BPMN.pdf`, `RP26\Documentação\`, `RP26\Processos\Documentação\`) |
| Diagramas BPMN individuais (imagem, HEFLO) | 2023 | um por processo do doc acima | `RP26\Comercial 1\Orçamento-Cotação\BPMN\Comercial - Orçamento à cotação v5.pdf`; `RP26\Comercial 1\Pedido de venda\BPMN\Comercial - Pedido de venda v2.pdf`; `RP26\Expedição\Montagem-pedido\BPMN\...`; `RP26\Financeiro\Emissao-NF\BPMN\...`; `RP26\Logística\{Envio-expedicao-transportadora, Envio-fornecedor-gravacao\BPMN, Envio-gravacao-tratamento\BPMN}\...`; `RP26\Manuseio\Embalagem-de-peças\BPMN\...`; `RP26\Tratamento\{Chegada-material-fornecedor, Chegada-material-gravado}\BPMN\...` |
| Texto-fonte Comercial | 2023 | Orçamento à cotação; Pedido de venda | `RP26\Comercial\Orçamento-Cotação\Orçamento à cotação.txt`, `Processo com site - comercial.docx`; `RP26\Comercial\Pedido de venda\Pedido de venda.txt` |
| Lista "Processos mapeados" | 2023 | ordem dos 7 primeiros processos | `RP26\Arquivos complementares\Processos mapeados.txt` |
| Requisitos funcionais do Portal | 2023 | ~70 requisitos do portal/e-commerce | `RP26\Requisitos Portal\Req funcionais.txt` |
| **Processos de Compras** v1.1 | 26–29/02/2024 | compra, gravação, reposição, problemas, cronograma de manuseio | `RP26\00 - Mapeamento de Processos\Passo a Passo e Rotinas\Compras\processos_compras.pdf` (+ `markmap.html/svg`) |
| **Processos de Prospecção Ativa** v1.0 | 29/02/2024 | captação de leads, cadastro de contatos | `...\Passo a Passo e Rotinas\Prospecção\processos_prospec_ativa.pdf` |
| **Cadastro de empresas no Bitrix** v1.1 | 26–29/02/2024 | captador de leads + Leads2b | `...\Prospecção\processo_prospec_cadastro_bitrix.pdf` |
| **Processos de Logística** v1.0 | 06/03/2024 | despacho, cotação, coleta, rastreio, atrasos, NF errada, Sefaz, presentes | `...\Logística\processos_logistica.pdf`; `Rotinas - Logística.xlsx`; `Rotina da logística1.pdf` (cópia não lida: caminho com caractere diferente; existe também em `RP26\RO\`) |
| **Processos do Financeiro** v1.0 | 14/03/2024 | despacho/NF, contas a receber, controle de vendas, folha, espelho de ponto, pagamento de cotações, contas mensais | `...\Financeiro\processos_financeiro.pdf` (+ `markmap`) |
| **Processos de Artes — Criação** v2.0 | 26–27/09/2024 | propostas, aprovações, redesenho de logo | `RPold\Mapeamento de Processos\Passo a Passo e Rotinas\Artes - Criação\processo_criacao_artes.pdf` |
| **Processos de Artes — Fechamento de arquivos** v2.0 | 19–20/09/2024 | fechamento por técnica (laser, UV, bordado, silk, DTF, sublimação, fabricados, 360º) | `RPold\...\Artes - Fechamento de Arquivos\processos_artes.pdf` |
| **Processo de Orçamento Comercial (com Bitrix24)** v1.4 — o mais recente | 22/08/2025 → 07/11/2025 | orçamento, layout, aprovações, negociação, análise financeira, desagrupamento em pedidos, KPIs, RACI | `Gestão\Resíduos a Processar 2025\Processo_de_Orçamento_e_Criação_de_artes_e_Pedido.pdf` |
| Rotina diária de Compras | 2024 | tarefas por pessoa, fornecedores, gravadoras | `...\Compras\ROTINA DIÁRIA - DEPARTAMENTO DE COMPRAS.docx`; `Rotina Diária - Compras.xlsx` (também em `RP26\RO\`) |
| Status e atividades da OS | s/d | status da Ordem de Serviço | `RP26\Rotinas Diárias\Tarefas e Status - Ordem de Serviço.docx` |
| Nomenclatura / listas de tarefas | 2024 | nomes padrão de tarefas, prioridades, assunto de e-mail | `RP26\Rotinas Diárias\00 - Nomenclatura de Tarefas.xlsx`; `RP26\RO\00 - Listagem de Tarefas _ Compromissos _ Rotinas.xlsx`; `RP26\Rotinas Diárias\Listagem de {Assunto,Prioridade,Status,Tipos} de Tarefa(s).pdf` (não lidos) |
| Estrutura e tarefas por departamento | s/d | polos, departamentos, tarefas Comercial/Financeiro/Logística | `Gestão\Organograma\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx` |
| Lista de departamentos e campos de pedido/OS | 2026 | 17 departamentos; campos do pedido | `Gestão\Organograma e Processos 2026\Departamentos - Promo Brindes.xlsx`, `Campos - Pedido - O.S..xlsx`, `Tarefas Bitrix - Automação.xlsx` |
| Pipelines de tarefas | s/d | etapas de prazo/status/resumo para gestão de tarefas | `Gestão\Departamentos\Pipelines - Tarefas - {Resumo Geral, Prazos, Status, Prioridade, Tipo, Tags}.xlsx`; `Departamento - Processos\Pipeline - Processo - Melhoria Continua.xlsx` (só cabeçalho); `Departamento - Tecnologia e Sistemas\...\Pipeline - Sistemas - {Liberação,Gestão} - Acessos.xlsx` (só cabeçalho) |
| Modelos genéricos HEFLO (não são da Promo) | s/d | Vendas, Atendimento, Compras, Contas a pagar/receber, Férias, Desligamento, Recrutamento, ITIL… (18 PDFs) | `RP26\00 - Mapeamento de Processos\Passo a Passo e Rotinas\00 - Fluxograma - Rotinas\*.pdf` — conferi `Vendas.pdf`: é template genérico do HEFLO |
| Material de referência externo (livros/apostilas) | — | gestão por processos, KPIs, planejamento | `Gestão\Gestão por Processos 2025\*.pdf` (10 PDFs de terceiros); `Gestão\Departamentos\Departamento - Importação\Material - Diversos\Departamento - Importação - Etapas.pdf` (texto genérico sobre importação) |
| Vazio | — | — | `Gestão\Mapeamento de Processos 2025\Claude\Processo - Orçamento\files.zip` (22 bytes) |

### 11.1 Comercial

**A. Orçamento à cotação (2023, BPMN §1)** — ator: **Vendedor**.
1) Pedido do cliente chega (site, WhatsApp, e-mail, ligação) → 2) busca produto (categoria/palavra-chave) →
3) sistema mostra estoque dos fornecedores padrão; se faltar, fornecedor secundário → 4) escolhe cor →
5) tipo de gravação (só as válidas para o produto) → 6) cobrança por cor → 7) quantidade →
8) preço = (produto + gravação) × margem → 9) mais itens ("carrinho") → 10) busca/atualiza/cadastra cliente →
11) gera PDF da proposta → 12) envia → 13) fim.

**B. Pedido de venda (2023, BPMN §2)** — ator: **Vendedor**.
Cliente aprova → prazo de entrega → endereço (faturamento = entrega? senão "faturamento especial" com vários
endereços e divisão de itens) → forma e prazo de pagamento → **presente para o cliente** (não repetir presente já
dado; ofertas conforme valor do pedido) → finaliza → vai ao painel de Compras.

**C. Orçamento Comercial com Bitrix24 (v1.4, nov/2025 — o mais atual)** — atores e cargos:
**Executivo de Vendas**, **Coordenador de Criação de Artes**, **Designer**, **Financeiro**, **Cliente**.
Etapas Bitrix24 em ordem: `SOLICITAÇÃO - LAYOUT` (Executivo) → `FILA - CRIAÇÃO - LAYOUTS`/`EM CRIAÇÃO` (Designer; padrão
15 min) → `APROVAÇÃO TÉCNICA` (Coordenador; se reprova → `CORREÇÃO - LAYOUT`) → `ANÁLISE COMERCIAL` (Executivo; se
pede ajuste → `REVISÃO - LAYOUT`) → `AGUARDANDO CLIENTE` → negociação (follow-up em pipeline própria) → validar dados
cadastrais → emitir **pedido de venda (fatura)** → **1ª compra do cliente? Financeiro analisa crédito**; reprovado →
pedir entrada ou pagamento total → `NEGÓCIO/PEDIDO - DESAGRUPADO` (automação cria `PEDIDO - 2638-1, -2…` por item) →
`ENVIAR - PEDIDO - COMPRAS` → `NEGÓCIO APROVADO` → `APROVAÇÃO DO PEDIDO`. Resultados: aprovado / declinado /
recusado. KPIs: criação 15–30 min; 1º layout em 24–48 h; aprovação 1ª versão >60%; técnica >70%; <3 ciclos;
conversão >30%; aprovação financeira >80%; ciclo total 5–7 dias. RACI no Anexo B (Executivo R/A em quase tudo;
Coordenador R/A na aprovação técnica; Designer R/A no layout; Financeiro R/A na análise de cadastro; Cliente R/A na
aprovação final). Ferramentas citadas: Bitrix24, "Sistema de Artes", ERP, e-mail, WhatsApp Business, CorelDRAW,
Photoshop, Illustrator, Acrobat; fluxograma no HEFLO.

**D. Regras do Comercial** (`Organograma\PROCESSOS E ESTRUTURA - PROMO BRINDES.xlsx`, aba TAREFAS - COMERCIAL):
prospectar por telefone, orçar, lançar pedido, follow-up, acompanhar prazos com Compras/Logística, planilhas de vendas
e de orçamentos, **pós-venda após entrega**, suporte a troca/atraso, indicar presente, **pedido com prazo curto
precisa de autorização da Vanessa ou do Joaquim**, prazo padrão de entrega **21 a 30 dias**, **amostra só com
aprovação do Joaquim**.

### 11.2 Prospecção (SDR)

- **Captação de leads (v1.0, 29/02/2024)** — gestor indica vendedor e segmento → verifica se o segmento já foi
  prospectado (planilha por vendedor) → prospecta empresas → acha responsável por compra de brindes → apresentação →
  levanta demanda → pede contatos → agenda próximo contato.
- **Cadastro de contatos** (8h e 17h): CRM → Clientes → Contatos → criar, vincular à empresa, colher redes sociais.
- **Cadastro de empresas no Bitrix (v1.1)** — ator: **Captador de Leads**; gestor define nicho/ramo/CNAE → consulta
  CNAE no **Leads2b** → pesquisa Google/Instagram/LinkedIn/Facebook → analisa → cadastra no Bitrix → levantamento no
  fim do dia.

### 11.3 Artes (Criação e Fechamento)

- **Criação de propostas (v2.0, set/2024)**: Comercial abre pedido de proposta em **grupo do cliente no Bitrix**
  (imagem, produto, código, quantidade, valor, personalização, link, se é repetição) → **Gestão de Criação** avalia e
  designa designer (distribuição no **Trello**) → designer assume, executa, salva → correção → gestão valida →
  envia ao vendedor → Comercial analisa e envia ao cliente. Também: Criação de aprovações (mockup de como a gravação
  fica) e Redesenho de logotipo.
- **Fechamento de arquivo (v2.0, set/2024)** — ator: **Arte-finalista**: **Compras define a prioridade** → fila no
  grupo Bitrix "Fila de Fechamento" → pega a proposta no grupo de Compras do vendedor → se faltar dado, Compras
  consulta fornecedor → pesquisa cliente no servidor de arquivos → confere logo → identifica técnica → fecha
  (variações: laser, digital UV, bordado, silk, DTF, sublimação, fabricados, 360º) → salva "parcialmente fechado" →
  salva arquivo final aprovado.
- 2023 (BPMN §6): arte-finalista elabora fechamento → anexa → **Compras aprova** → vai para a gravação.

### 11.4 Compras

**Processos de Compras v1.1 (fev/2024)** — ator: **Comprador** (setor de Compras), com **Gestão/Gestor
Administrativo** aprovando pagamentos.
1. **Compra dos produtos do pedido**: pedido chega no **grupo de WhatsApp "COMPRAS - [vendedor] [ano]"** (cliente,
   data de entrega, se é evento, presente, endereços, produto, gravação, cor, valor, quantidade, link, imagem) →
   cotação por categoria → **importado** (principais: XBZ e Asia Import por e-mail, SPOT pelo site; secundárias por
   WhatsApp/telefone) → disponível? **Compras aciona a Gestão para pagar** → envia comprovante ao fornecedor e ao
   grupo "Comprovantes" no Bitrix; indisponível → vendedor negocia troca → transporte pela importadora ou pela
   **Logística (grupo Bitrix "Missões Compras/Logística")**. **Fabricado** (ex.: boné): verifica fabricante → **50%
   na contratação (aprovação do Gestor Administrativo)** → acompanha fabricação → 50% no fim (exceção: fabricante
   padrão de bonés pago por planilha mensal) → pede coleta à Logística.
2. **Gravação: cotação → aprovação**: tipo de gravação (laser claro/escuro, rotativo, digital UV, DTF, CO2, silk,
   silk cilíndrico, tampografia, adesivo resinado) → cota por WhatsApp com gravadoras principais/secundárias → escolhe
   (técnica, prazo, preço) → **Artes faz o fechamento** → **Compras envia a OS por e-mail** → aprova a 1ª peça
   (compara com a aprovação do grupo) → autoriza gravação → acompanha → **informa a Triagem (SP)** → informa Logística.
3. **Reposição de produto sem gravação** (falta ou defeito detectado por Triagem/Manuseio): motivo → pede reposição →
   gerente libera → cronograma de SP → Logística → entrega na Expedição.
4. **Problema com produto gravado**: motivo → Logística leva → acompanha retrabalho → volta à Expedição.
5. **Cronograma para manuseio** (fim do expediente): grupo "Recebimento de SP" → prazos → planilha → imprime e
   distribui → acompanha.
- 2023 (BPMN §3–5) previa o mesmo com tarefa por produto no sistema e "Organização de tarefas para manuseio" feita
  pelo comprador.
- **Rotina diária** (docx/xlsx): responsáveis citados — **Elizene** (lista de compras, colocar pedido em produção no
  mesmo dia, materiais de evento, revisar prazos com vendedores, planilhas de compras e de artes/fechamentos, pedir
  pagamentos ao financeiro, conferir arquivos fechados pelo arte-finalista **Matheus**, imprimir programação de SP,
  comprar na XBZ/Spot) e **Vanessa** (acompanhar gravações e fornecedores, cotar produtos e gravações, passar agenda
  para **Ana** em SP, avisar Logística de eventos, telefone). Docx: OS enviadas para Ana no grupo "Ordens de Serviço";
  arquivos para **Matheus e Helo** fecharem as artes; grupos de compras de vendedores (Sirlei, Letícia, Henrique,
  Andriele, Gabryelly); lançar datas de entrega no **calendário do Bitrix**.

### 11.5 Tratamento / Triagem (São Paulo)

- **Chegada do material do fornecedor em SP** (BPMN §7, imagem conferida): verificar a OS → verificar qualidade →
  defeito? informar quantidade e o sistema cria tarefa de resolução para **Compras** → contar peças → bate com o
  pedido de compra? senão notificar Compras → separar aptas/defeituosas (defeituosas em caixa identificada; aptas em
  "seção de pendências") → separar aptas para gravação → **cria tarefa para a Logística levar à gravação**.
- **Chegada do material gravado em SP** (BPMN §8): verificar OS → tratar → contar (sistema valida) → separar aptos →
  **etiqueta com QR code que abre a página do pedido** → prateleira → gera tarefa de "organização para manuseio".

### 11.6 Manuseio e Embalagens (SP)

BPMN §9: solicitação → sistema lista tarefas → imprime OS → pede à Triagem os materiais → organiza na ordem →
especificações de manuseio → executa → aciona a **Expedição**.

### 11.7 Expedição (SP)

BPMN §13: busca material manuseado → verifica OS → junta o pedido e separa em caixas → informa tamanho e quantidade de
caixas → sistema gera relatório → **gera tarefa de emissão de NF para o Financeiro** → etiqueta as caixas → segue para
"Logística — Expedição à Transportadora". Na prática (Financeiro 2024 §1.1): a Expedição manda volumes/tamanhos no
grupo de WhatsApp **"Conferências de etiquetas"**.

### 11.8 Logística

**Processos de Logística v1.0 (mar/2024)**:
1. **Despachar material**: Expedição manda relatório (WhatsApp) → reúne dados → calcula peso → cota → **envia cotação
   ao Financeiro** → coleta → planilha de Controle Logística → acompanha.
2. **Cotação**: busca transportadoras, liga, posta no grupo Bitrix "Cotações", aprova; aéreo cotado na **Melhor
   Envio**; ônibus via **Quero Passagem**; cita Rodonaves/Braspress como referência; cotações em planilha.
3. **Coletar material** em SP com motorista de aplicativo (**Lalamove**): aciona, acompanha corrida.
4. **Rastreio** no início do expediente: planilha, NF, relatório, situação → **envia pós-venda** (avisar o vendedor
   que foi entregue).
5. **Atraso pela transportadora**; 6. **NF errada** (transportadora pede e-mail, envia NF corrigida); 7. **Material
   preso na Sefaz** (liga para a Sefaz da cidade, resolve, informa Financeiro); 8. **Controle de presentes** para
   clientes (consulta vendedor, planilha); 9. **Controle de cotações**.
- BPMN 2023 §10–12: Fornecedor → Gravação; Gravação → Tratamento/Expedição; Expedição → Transportadora.
- `Rotinas - Logística.xlsx` (26 rotinas): acompanhar despacho, entregadores de app, transportadoras, conferir caixas
  (anti-extravio), conferir **DACTE × cotação**, guardar comprovante de entrega, **avisar vendedor da entrega
  (pós-venda)**, entregas em SP por app, despacho por ônibus, planilha de fretes. Problemas típicos: Sefaz, CT-e
  diferente da cotação.

### 11.9 Financeiro

**Processos do Financeiro v1.0 (mar/2024)**:
1. **Despachar material**: recebe volumes da Expedição → compara com o pedido (incompleto → **Gestão Administrativa
   decide** envio parcial ou espera) → rascunho da NF (Simples Nacional) → manda dados para cotação (grupo Bitrix
   "Cotações") → insere transportadora → confere → **emite NF (Bling)** → gera etiqueta → envia NF+etiqueta no grupo
   "Notas Fiscais - São Paulo" → acompanha entrega; NF com problema → **carta de correção** no Bling.
2. **Contas a receber**: busca pedidos por vendedor (**cliente novo: 30% de entrada**) → planilha de controle de
   vendas → cobra 30 dias após a entrega (alguns clientes grandes, 45 dias) → NF de venda (com frete se o cliente paga)
   → transferência/Pix/boleto (parcelado) → e-mail → se não pagou: **vendedor autoriza** e o Financeiro cobra por
   WhatsApp → atualiza status Pago/Parcelado/Pendente.
3. **Controle de vendas**: pasta no Drive por cliente/UF/data de pagamento com proposta, aprovação etc.
4. **Folha de pagamento**: espelho de ponto → conferir horas → vales e empréstimos → salário base → horas extras →
   planilha para a **contabilidade** → holerites → pagamentos. 5. **Espelho de ponto** (sistema de ponto externo).
6. **Pagamento de cotações** lançadas pela Logística. 7. **Contas mensais**.
- BPMN 2023 §14: emissão de NF com seleção do CNPJ de faturamento (cada CNPJ = uma conta Bling via API) →
  valida → emite NF e etiquetas → anexa na tarefa.
- `PROCESSOS E ESTRUTURA`, aba TAREFAS - FINANCEIRO: NF, boletos, baixas, extratos, conciliação (entradas/saídas),
  vendas do mês, frete às segundas, contas a pagar/receber, empréstimos, vales, **pagar contas da semana na segunda**.

### 11.10 Estrutura, OS e gestão de tarefas (transversal)

- **Polos**: Rio Verde (Comercial, Compras, Logística, Financeiro, RH/DP, Artes, TI) e São Paulo (Expedição,
  Manuseio e Embalagens, Triagem, Gravação) — `PROCESSOS E ESTRUTURA`, aba DEPARTAMENTOS.
- **17 departamentos (2026)**: Artes-Criação/Designer; Artes-Fechamento/Arte Final; Vendas-Gestão de Clientes
  (Closer); Vendas-Inteligência Comercial; Vendas-SDR/Prospecção; Compras; Auditoria/Controladoria/Patrimônio;
  Expedição; Financeiro (pagar/receber) e Faturamento; Gravação (Fast Gravações); Transporte e Logística; Triagem e
  Estoque; RH/DP; Manuseio e Embalagens; TI/Inovação/Infra; Conservação e Limpeza; Importação.
- **Campos do pedido (2026)**: empresa (carteira do vendedor), produto (inventário), data de entrega, data do pedido
  (auto), material de evento, endereço de entrega × faturamento, nº pedido (auto), **prioridade automática pela data
  de entrega**, vendedor (auto pela carteira), comprador (contato da empresa).
- **Status da Ordem de Serviço** (docx): Aguardando Aprovação - Financeiro → Não Aprovado - Financeiro (restrição) →
  Aguardando Material para Criação/Layout → Aguardando Criação - Layout → Aguardando Aprovação - Layout → Aguardando
  Aquisição Produtos - Fornecedor → Personalizando/Gravando/Imprimindo → Produto em Trânsito (Transportadora/Correios)
  → Aguardando Check-List → Liberado para Entrega - Consultor → Produto Entregue → Aguardando Pós-Venda → Finalizado /
  Cancelado. Atividades: arte criada/enviada ao consultor, aprovada pelo cliente, enviada à gravação; produto comprado;
  coleta solicitada (gravação/transportadora); contrato chegou; conferido e liberado; pós-venda realizado.
- **Nomenclatura de tarefas**: Acompanhar O.S.; Acompanhar Transportadora; Despachar Material (fornecedor → Rio
  Verde); Enviar Material (fornecedor → fornecedor); Solicitar Coleta; Cotar Material; Cotar Personalização; Cotar/
  Fechar Negócio. A listagem de 2024 tem ~60 tarefas padrão por área (Comercial: e-mails/WhatsApp de orçamento,
  aprovação de arte, pós-venda, aniversário; Compras/Financeiro: comprar na XBZ, depósito, NF, coleta; Artes: criar,
  corrigir, fechar arte, lançar pedido). Prioridades 01 Normal → 04 Urgente.
- **Pipeline de prazos de tarefas** (gestão): Sem prazo → Vence esse mês → em 2 semanas → próxima semana → esta semana
  → Vence hoje (alerta coordenador) → Vence amanhã → Prestes a vencer → Vencido 1 dia (alerta coordenador) → Atrasado
  2 dias → Risco iminente 3 dias → 10, 15 e 30 dias (alerta coordenador + "SEO" [provável CEO]). Resumo geral: Paradas
  → Em execução → Concluídas → Pendências. Tags: Urgente, Alta prioridade, Atrasado, Evento.
- **Tarefas Bitrix - Automação (2026)**: conectar APIs XBZ, Spot, Asia, Só Marcas; ajustar produtos; filtros de
  inventário; campos de fornecedores/transportadoras; cadastrar fornecedores, transportadoras e contatos do WhatsApp
  no Bitrix.

### 11.11 Cargos responsáveis por etapa (o que os documentos citam)

| Etapa | Cargo/pessoa citado | Fonte |
|---|---|---|
| Orçamento, negociação, pedido de venda, desagrupamento | Executivo de Vendas / Vendedor / Consultor | Orçamento v1.4 §2.1; BPMN §1–2 |
| Atribuir layout, aprovação técnica | Coordenador de Criação de Artes (Gestão de Criação) | Orçamento v1.4 §2.2; Artes-Criação §1.2–1.3 |
| Criar layout/proposta | Designer | Orçamento v1.4 §2.3 |
| Fechamento de arquivo | Arte-finalista (Matheus, Helo) | Artes-Fechamento; Rotina Compras |
| Análise de crédito, NF, boleto, cobrança, folha | Financeiro | Orçamento v1.4 §2.4; Financeiro v1.0 |
| Aprovar pagamento a fornecedor / 50% de fabricação / despacho parcial | Gestão / Gestor Administrativo | Compras §1.7.1, §1.8.2; Financeiro §1.2 |
| Prazo curto e amostras | Vanessa ou Joaquim (prazo); Joaquim (amostra) | PROCESSOS E ESTRUTURA, aba Comercial |
| Compras do dia, pedido em produção, conferência de fechamento | Elizene (Compras) | Rotina Diária - Compras.xlsx |
| Acompanhar gravações/fornecedores, cotar, agenda de SP | Vanessa (Compras) | idem |
| Coordenar equipe de SP (programação do dia) | Ana | ROTINA DIÁRIA docx |
| Captar leads / cadastrar empresas | Captador de Leads (Prospecção/SDR) sob o gestor | Prospecção v1.0/v1.1 |
| Triagem, Manuseio, Expedição | setores de SP (sem cargo nomeado) | BPMN §7–13 |

### 11.12 O que isso mostra sobre o fluxo (insumo para a linha do tempo)

- Hoje (2024–2025) a coordenação real roda em **grupos de WhatsApp** ("COMPRAS - vendedor", "Conferências de
  etiquetas", "Ordens de Serviço", "Recebimento de SP") e **grupos/etapas do Bitrix24** ("Missões Compras/Logística",
  "Cotações", "Comprovantes", "Fila de Fechamento", "Notas Fiscais - São Paulo"), mais planilhas (compras, artes,
  controle de vendas, controle logístico, cotações, presentes). São exatamente esses canais que os sistemas próprios
  precisam substituir.
- Ordem documentada: **Comercial (orçamento → layout → aprovação → crédito → pedido) → Compras (compra/fabricação +
  cotação de gravação) ↔ Artes (fechamento priorizado por Compras) → Logística (fornecedor → gravação/SP) → Triagem
  (contagem/defeitos, QR) → Gravação → Triagem → Manuseio → Expedição (caixas/relatório) → Financeiro (NF, etiqueta)
  → Logística (cotação de frete, coleta, rastreio) → Comercial (pós-venda) → Financeiro (cobrança 30/45 dias)**.
- Diferença em relação ao brief: nos docs de 2024 **a cotação de frete acontece antes da NF** e o Financeiro aguarda a
  cotação aprovada para completar a NF com dados da transportadora; o **pagamento a fornecedor passa pela "Gestão"**
  (não só pelo Financeiro).
