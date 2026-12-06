# Dossiê — Hello V3 (telefonia / central de atendimento por voz)

> Levantamento somente-leitura em 06/12/2026. Todas as referências `arquivo:linha` são relativas a
> `~/projetos/Hello_V3` (clone espelho da `main`), salvo indicação. Banco de produção **não foi consultado**
> (regra do brief): todo estado de dados/runtime é **NÃO VERIFICADO**.
> Legenda: **[REAL]** implementado e ligado (rota + UI + dados) · **[PARCIAL]** existe mas incompleto, simulado,
> sem consumidor ou sem integração · **[PLANEJADO]** só em plano/doc/conversa.

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | **Hello V3** — nome interno do produto no código: "Bitrix Call Connect — VoIP Enterprise & AI Intelligence" | `README.md:1-3`; `ESTADO_ATUAL.md:3` ("plataforma VoIP / Call Center") |
| Repositório definitivo | `adm01-debug/Hello_V3`, branch `main`, **público** | `AGENTS.md` §Fluxo Git; `~/Acervo-IA/sistemas/hello/LEIAME.md` (tabela de versões) |
| Versões antigas (não usar) | `adm01-debug/hello` (arquivado), `Hello_V1`, `Hello_V2` (privados, sem envio desde 08/2026) | `~/Acervo-IA/sistemas/hello/LEIAME.md` |
| Último commit da main | `d7106bf9` — 2026-12-06 — "ci: banco descartavel aplicando 315/315 migrations e rodando 62/62 testes de RLS (#633)" | `git -C ~/projetos/Hello_V3 log -1 origin/main` |
| Tamanho | 108 rotas (11 públicas + 97 protegidas), 100 arquivos em `src/pages`, **100 edge functions** (todas com `index.ts`), 335 migrations, 168 tabelas no `types.ts` | `inventario/estado/rotas.json` (resumo); `ls supabase/functions`; `ls supabase/migrations \| wc -l`; contagem em `src/integrations/supabase/types.ts` |
| URL de produção | `https://hello-v3.vercel.app` (Vercel, projeto `hello-v3`, team `juca1`). A trilha antiga do Lovable não foi desligada | `docs/agentes/trilha-de-producao.md:1-15`; `supabase/functions/webauthn-authenticate/index.ts:85` |
| Projeto Supabase | **`cfmlmcdyjuotqobjapng`** ("Hello - V3"). Projeto anterior `dyibdjwuoibwwpidgsxu` — não escrever nele | `AGENTS.md` §Banco; `supabase/config.toml:1` |
| Stack | Vite + React 18 + TS, Supabase (Postgres/Auth/Storage/Realtime/Edge Deno), `jssip` (SIP sobre WebSocket/WebRTC), IA via OpenRouter | `AGENTS.md` §Stack; `src/hooks/useSipCall.ts:4-6`; segredo `OPENROUTER_API_KEY` em 25 edges (ver §3.3) |
| Departamento dono | **Não definido.** O `LEIA-ME.txt` do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Pelo plano aprovado do desligamento do Bitrix, o Hello é a **central telefônica da empresa** (decisão D8) — uso principal: Comercial (vendedores/SDR), atendimento e gestão comercial | `\\192.168.1.200\Gestão\40 - SISTEMAS\Hello\LEIA-ME.txt`; `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md:235` |
| Quem usa (cargos) | Papéis do sistema: **admin, supervisor, agent (atendente/vendedor), viewer**. Mapeamento cargo→papel da Promo **não existe no código** (planejado vir do DP V3) | `supabase/migrations/20251231115936_0cbef64e-….sql:7`; plano `claude-planos-14-Segunda_onda.md` HE-03/DP-08 |

**Situação de uso real:** o plano de desligamento do Bitrix registra que **as 5 linhas telefônicas da empresa continuam no
Bitrix24** até a portabilidade para um tronco SIP do Hello (decisão D29, pendente: operadora/custo). Ou seja, o Hello
**ainda não é a telefonia em produção da Promo** — o uso efetivo hoje é **NÃO VERIFICADO** (sem acesso ao banco).
Evidência: `claude-planos-13-Bitrix24.md:11,59,92` e `claude-planos-14-Segunda_onda.md:11,132`.

---

## 2. Papel no ecossistema e fronteiras

**O que é.** O Hello V3 é uma **central de atendimento telefônico (call center / softphone no navegador) com IA**.
O atendente liga e recebe ligações pelo navegador (SIP/WebRTC via `jssip` falando com um tronco SIP de operadora),
com fila, URA/fluxo de chamada, transferência, estacionamento de chamada, painel de ramais (BLF), discador
automático/preditivo com regras de "não perturbe" (DNC) e horário legal, gravação, transcrição, resumo e análise de
sentimento por IA, coaching de atendentes, ranking/gamificação e painéis de supervisor. Cada ligação atendida é
**registrada no CRM Bitrix24** (`telephony.externalcall.register`), com criação automática de lead/contato quando o
número é desconhecido (`src/hooks/useMultiChannelCall.ts:205-238`). Na arquitetura aprovada (D8), ele é o
**substituto da telefonia do Bitrix**: ligação recebida/perdida deve virar `lead.criado (origem=telefone)` para o
Champions e registro no contato do SINGU (HE-01/HE-02) — **isso ainda não existe no código** (ver §6 e §8).

**O que NÃO é responsabilidade dele (fronteiras):**
- **WhatsApp e e-mail com cliente** — são do **Zapp Web V2** (D8: "ZAPP V2 = WhatsApp + e-mail (→ lead)").
  O Hello tem uma "Inbox Omnichannel" (`/inbox`) e webhooks de WhatsApp/e-mail/chat, mas eles **só recebem**:
  a resposta digitada fica no banco do Hello e não é enviada ao provedor (§3, `/inbox`). **Sobreposição a resolver.**
- **Dono do cliente/empresa** — é o **SINGU/Promo Lux**. O Hello tem `contacts` e `accounts` próprios e importa
  contatos do Bitrix (`src/components/contacts/useBitrixSync.ts:26-46`), sem ligação com SINGU.
- **Dono do pedido, pós-venda, metas, ranking e comissão** — é o **Promo Champions**. O Hello tem módulos próprios de
  negócios (`/deals`), contas/saúde de cliente (`/accounts`), renovações (`/renewals`), planos de sucesso
  (`/success-plans`), cadências (`/cadences`), metas e ranking de atendentes (`/ranking`, `/gamification`) —
  **sobreposição** com Champions/Sales Machine (ver §8).
- **Cadastro de funcionários/ramais** — planejado vir do **Departamento Pessoal V3** (HE-03, D25). Hoje o Hello
  tem cadastro próprio (`agents`, `user_profiles`, `user_roles`) e importa usuários/departamentos do **Bitrix24**.
- Não participa de orçamento, OS, compras, produção, faturamento, frete ou expedição.

---

## 3. Funcionalidades exaustivas

Status das telas: classificação da auditoria de estado de 16/08/2026 (`docs/estado/paginas-parte1.md`,
`paginas-parte2.md`) revisada com o código atual onde indicado. Edge/tabelas de cada rota vêm de
`inventario/estado/rotas.json` (gerado em 20/11/2026 a partir dos imports de cada página).
Guarda de rota: `src/routes/protectedRoutes.tsx:109-208` e `src/routes/publicRoutes.tsx:17-29`.
**Atenção:** o menu lateral (`src/components/layout/AppSidebar.tsx`, 396 linhas) não filtra por papel como as
rotas — um atendente vê itens que o levam a `/unauthorized` (`ESTADO_ATUAL.md:158-161`).

### 3.1 Rotas públicas (11) — `src/routes/publicRoutes.tsx:17-29`

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/login` | Login | E-mail/senha, Google (via `@lovable.dev/cloud-auth-js`), passkey (WebAuthn), checagem de IP/geo e bloqueio por tentativas (edges `login-attempt`, `validate-ip`, `notify-blocked-ip`, `webauthn-*`) | [REAL] (`src/pages/Login.tsx:171`) — login Google depende do Lovable: **NÃO VERIFICADO** após saída do Lovable |
| `/register` | Cadastro | Autocadastro por e-mail/senha (`supabase.auth.signUp`) | [REAL] (`src/hooks/auth/useAuthActions.ts:50`) |
| `/forgot-password` | Esqueci a senha | Pede redefinição (edge `request-password-reset`); **um admin aprova** em `/password-reset-approval` | [REAL] |
| `/reset-password` | Redefinir senha | Troca de senha com token | [REAL] |
| `/verify-email` | Verificar e-mail | Confirmação de e-mail | [REAL] |
| `/unauthorized` | Acesso negado | Destino de rota sem papel | [REAL] |
| `/landing` | Página de venda | Marketing do produto (texto estático) | [PARCIAL] (auditoria 🟨) |
| `/pricing` | Preços | Tabela de planos (marketing) | [PARCIAL] |
| `/vs/3cplus` | Comparativo | Comparação com o concorrente 3C Plus (marketing) | [PARCIAL] |
| `/status` | Status público | "Todos os sistemas operacionais" mesmo sem amostras | [PARCIAL] — número fabricado (`src/pages/Status.tsx:52`, `ESTADO_ATUAL.md:101`) |
| `/marketplace` | Marketplace | Vitrine de integrações (estático) | [PARCIAL] |

> As 4 telas de marketing mostram que o Hello foi desenhado como **produto SaaS vendável**, não só como ferramenta
> interna da Promo.

### 3.2 Telefonia — discar, atender, fila, ramais

| Rota | Tela | O que faz / botões | Edges e tabelas | Status |
|---|---|---|---|---|
| `/` | **Discador (PhoneDialer)** — tela inicial | Teclado, discar, atender, desligar, espera (hold), transferir, conferência, comando de voz, painel de IA ao vivo; barreira de DNC/horário legal na discagem | `sip-config`, `bitrix-api`, `voice-transcribe`, `voice-command`, `analyze-talk-ratio`, `detect-key-moments`, `generate-meeting-summary`; `call_sessions`, `call_transcriptions`, `calling_hours_config`… | [REAL] SIP de verdade (`src/hooks/useSipCall.ts:4-6,50,153`) |
| `/calls` | Central de chamadas (softphone unificado) | Multicanal: SIP, WhatsApp (Wavoip) e agente de voz (ElevenLabs); gravação manual | + `wavoip-call`, `elevenlabs-conversation-token`, `translate-utterance`; `call_recordings` | [PARCIAL] — Wavoip é **fachada** (`supabase/functions/wavoip-call/index.ts` cabeçalho "edge-stub-ok: NÃO implementa a API Wavoip"; `src/hooks/useWavoipCall.ts:125-134` marca "atendida" por `setTimeout`); ElevenLabs WebRTC é stub (`src/lib/elevenlabs-stub.ts:12-13`) |
| `/history` e `/call-history` | Histórico de chamadas | Lista com resumo IA, transcrição, momentos-chave, sentimento, tradução do resumo, gravação | `translate-summary`, `generate-meeting-summary`…; `call_summaries`, `call_key_moments` | [REAL] (`/call-history` é alias, `src/routes/CallHistoryAlias.tsx`) |
| `/call-park` | Estacionar chamada | Estaciona/retoma chamada em "órbitas" | `parked_calls`, `call_park_orbits`, RPC `expire_parked_calls` | [REAL] |
| `/blf` | Painel de ramais (BLF) | Quem está livre/ocupado/em chamada | `agents`, `call_sessions`, `parked_calls` | [REAL] |
| `/call-queues` | Filas de atendimento (supervisor/admin) | Cria fila, membros, áudios de espera | `call_queues`, `call_queue_members`, `queue_audio_prompts` | [REAL] |
| `/ring-groups` | Grupos de toque (supervisor/admin) | Toque simultâneo/sequencial | `ring_groups`, `ring_group_members` | [REAL] |
| `/call-flow-designer` | Desenho de URA/fluxo (supervisor/admin) | Editor visual do fluxo da chamada recebida | `call_flows` | [REAL] na tela; **execução do fluxo no tronco NÃO VERIFICADA** (não achei motor que aplique `call_flows` ao SIP) |
| `/routing-rules` | Regras de roteamento (sup/admin) | Regras por habilidade/prioridade | `routing_rules` | [REAL] (cadastro) |
| `/skills` | Habilidades (sup/admin) | Habilidades por atendente | `skills`, `agent_skills` | [PARCIAL] (auditoria 🟨) |
| `/callbacks` | Retornos agendados | Agenda "ligar de volta" com prioridade | `scheduled_callbacks` | [REAL] |
| `/voicemail` | Caixa postal | Mensagens de voz | `voicemail_messages` | [REAL] (origem do áudio no tronco **NÃO VERIFICADA**) |
| `/multi-device-ring` | Tocar em vários aparelhos | Regras de toque por dispositivo | `agent_devices`, `agent_ring_settings` | [REAL] |
| `/hot-desking` | Estação compartilhada | Check-in/check-out em posição de atendimento | `hot_desking_stations` | [REAL] |
| `/dialer` | Discador de campanha (sup/admin) | Campanhas, fila de contatos, DNC, horário legal, próximo contato | `dialer_campaigns`, `dialer_queue`, `dnc_list`; RPCs `claim_next_dialer_contact`, `check_dnc`, `check_calling_hours` | [REAL] |
| `/dialer/predictive` | Discador preditivo (sup/admin) | Ritmo de discagem automático (cron a cada minuto) | `dialer-pacing-tick`; RPC `calculate_predictive_pace` | [PARCIAL] (auditoria 🟨) |
| `/qr-provisioning` | Provisionar celular por QR (sup/admin) | Gera QR com dados SIP para app de celular | — | [PARCIAL] (só gera QR, `src/pages/QRProvisioning.tsx:71`) |
| `/admin/extensions` | Ramais (admin) | Cadastro de ramal × atendente × tronco | `agents`, `agent_devices`, `agent_trunk_assignments` | [REAL] |
| `/admin/voip-trunks` | Troncos SIP (admin) | Cadastro do tronco da operadora (provedores aceitos: **Nvoip, Directcall, TotalVoice, genérico, Wavoip**), senha no Vault, teste de saúde, failover | `voip-trunks-manage`, `voip-trunks-healthcheck`; `voip_trunks` | [REAL] (`supabase/migrations/20260418141900_bac7392a-….sql:3`; `src/components/admin/voip/VoipTrunkFormDrawer.tsx:80-82`). **Sonax não está na lista** |
| `/number-porting` | Portabilidade de número (admin) | Registra pedido de portabilidade | `number_porting_requests` | [PARCIAL] — só grava pedido; sem integração com operadora (`src/pages/NumberPorting.tsx:33`) |
| `/toll-free-numbers` | Números 0800 (admin) | Cadastro | `toll_free_numbers` | [PARCIAL] |
| `/virtual-fax` | Fax virtual | Recebe fax e faz OCR por IA | `ocr-virtual-fax`; `virtual_fax` | [PARCIAL] |
| `/video-conference` | Videoconferência | Cria sala (Jitsi); Zoom/Meet "Em breve" | `video_conferences` | [PARCIAL] |

### 3.3 Gravação, transcrição e IA da conversa

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/recordings` | Gravações | Lista, ouve, transcreve (ElevenLabs STT) e analisa sentimento | [REAL] — **mas a gravação capta só o microfone do atendente**: `useCallRecording.ts:32-33` usa `getUserMedia({audio:true})` + `MediaRecorder`, sem o áudio do cliente; arquivo vai para o bucket `call-recordings` (`useCallRecording.ts:57-59`). Gravação no tronco: **NÃO VERIFICADA** |
| `/external-recordings-import` | Importar gravações (sup/admin) | Busca gravações do **Microsoft Teams** (Graph API) | [PARCIAL] (edge `teams-fetch-recordings` real; tela 🟨) |
| `/agent-assist` | Assistente ao vivo | Detecta objeções/compliance durante a fala | [REAL] (edge `analyze-live-utterance`) |
| `/ai` | Assistente IA | Analisa chamada e sugere retorno | [PARCIAL] |
| `/meeting-summaries` | Resumos de reunião | Resumo executivo por IA | [REAL] |
| `/translation-center` | Tradução | Tradução de falas/resumos, dicas culturais | [REAL] |
| `/call-library` | Biblioteca de chamadas | Busca semântica em transcrições, playlists de treino, pesquisa de satisfação | [REAL] (edges `search-calls`, `send-survey`) |
| `/voice-security` | Segurança por voz | Biometria de voz (cadastro/verificação), redação de dados sensíveis | [REAL] |
| `/topic-detection` | Tópicos (sup/admin) | Tendências de assuntos | [PARCIAL] |
| `/trackers` | Rastreadores de palavras (sup/admin) | Alertas por termos falados | [PARCIAL] |
| (barra fixa) | Barra de chamada ativa | Transcrição ao vivo, próxima melhor ação, sugestões de CRM | [PARCIAL] — **nunca renderiza**: `src/components/calls/ActiveCallBar.tsx:63` inicia `call=null` e o único `setCall` é `setCall(null)` (`:213`); plano de religar em `docs/agentes/telefonia-voip.md` §5 |

### 3.4 Supervisão, qualidade, coaching e gestão de equipe

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/dashboard` | Painel | Chamadas ativas, fila, sussurro/intervenção (whisper/barge-in), metas | [PARCIAL] — bloco "Análise IA de Performance… Health Score 9.8" é texto fixo (`src/components/dashboard/PerformanceNarrative.tsx:24-45`); gráfico "Tendência do Dia" usa `Math.random()` (`supervisor/QueueTrendChart.tsx:23-24`) |
| `/executive` | Painel executivo (sup/admin) | KPIs, previsão de volume, SLA, risco de churn | [REAL] |
| `/queue-dashboard` | Métricas de fila (sup/admin) | Espera, abandono, nível de serviço, metas | [REAL] |
| `/queue-metrics-settings` | Limites de alerta de fila (sup/admin) | — | [REAL] |
| `/analytics` | Análise de chamadas | Volume, duração, sentimento | [REAL] |
| `/reports` | Relatórios | Desempenho por atendente/fila | [PARCIAL] (auditoria 🟨) |
| `/alerts`, `/alert-history` | Alertas | Alertas de chamada e de contato | [REAL] — botão "Criar Testes" grava dados fictícios (`CallAlertsList.tsx:63` → `useAlerts.ts:239`) |
| `/hold-metrics`, `/hold-alerts`, `/hold-settings` | Espera (hold) | Tempo em espera por atendente e alertas | [PARCIAL] — a gravação de `hold_events` sai sempre com sessão/atendente nulos (`src/hooks/useMultiChannelCall.ts:143`, `setCallDbSession` nunca chamado) → métrica zerada e alerta que não cessa (`ESTADO_ATUAL.md:126-128`) |
| `/scorecards` | Avaliação de qualidade (sup/admin) | Nota por critérios, automática por IA | [REAL] (edges `score-call`, `auto-scorecard`) |
| `/coaching` | Coaching | Recomendações e plano semanal por IA, trilhas | [REAL] |
| `/battle-cards` | Cartões de objeção (sup/admin) | Respostas a objeções exibidas durante a ligação | [REAL] |
| `/learning` | Treinamento | Módulos e conclusões | [REAL] |
| `/ranking` | Ranking de atendentes | Ranking por chamadas/notas/sentimento | [PARCIAL] — botão **"Criar Dados"** grava chamadas fictícias em produção (admin/supervisor) (`src/pages/AgentRanking.tsx:47`, `src/hooks/useAgentRanking.ts:262-307`) |
| `/gamification` | Gamificação (sup/admin) | Badges, metas semanais | [REAL] |
| `/scheduling` | Escalas (sup/admin) | Turnos, folgas, aderência à escala | [PARCIAL] (auditoria 🟨) |
| `/shift-swap-suggestions` | Troca de turno (sup/admin) | Sugestões por IA | [REAL] |
| `/financial-impact` | Impacto financeiro (sup/admin) | Custo/receita por atendente | [REAL] |
| `/admin/voice-quality` | Qualidade de voz (sup/admin) | MOS, jitter, perda | [PARCIAL] |
| `/network-diagnostics` | Diagnóstico de rede (sup/admin) | 13 edges `voip-*` (anomalias, previsão, recomendações) | [REAL] nas leituras; "Aplicar recomendação" não executa nada e conta como "aplicado" (`VoipRecommendationsPanel.tsx:104-125`) |

### 3.5 Contatos, CRM e atendimento multicanal (sobreposições)

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/contacts` | Contatos | Cadastro próprio; botão "Sincronizar com Bitrix24" importa contatos do Bitrix (`source='bitrix24'`); perfil de personalidade por IA | [REAL] (`src/components/contacts/useBitrixSync.ts:26-46`) |
| `/contacts/insights` | Insights de contato | Histórico de interações | [REAL] |
| `/deals` | Negócios | Kanban próprio de oportunidades (Prospecção → Qualificação → Proposta → Negociação → Ganha/Perdida), saúde do negócio e previsão por IA | [PARCIAL] (auditoria 🟨; `src/hooks/useDeals.ts:32-39`) — **não fala com Champions nem com Bitrix** |
| `/accounts` | Contas (Customer Success) | Saúde do cliente 0–100, risco de churn, jornada | [PARCIAL] (auditoria 🟨) |
| `/renewals` | Renovações | Renovação de contrato | [PARCIAL] |
| `/success-plans` | Planos de sucesso | Marcos com o cliente | [PARCIAL] |
| `/cadences` | Cadências (sup/admin) | Sequência de contatos (cron `cadence-tick`) | [PARCIAL] |
| `/outbound-compliance` | Conformidade de discagem (sup/admin) | Consentimento, melhor horário, nota da tentativa | [REAL] |
| `/compliance` | Compliance (sup/admin) | Lista DNC, horário legal, feriados, regras | [REAL] |
| `/inbox` | Inbox Omnichannel | Conversas de voz, WhatsApp, e-mail, chat e SMS; chatbot e reescrita de mensagem por IA | [PARCIAL] — **resposta não sai do sistema**: `useSendMessage` só insere em `conversation_messages` (`src/hooks/useConversations.ts:157`); nenhuma edge envia ao provedor (só `chatbot-respond`, `email-inbound`, `chat-widget-session`, `whatsapp-inbound` escrevem mensagens — todas de **entrada**) |
| `/knowledge` | Base de conhecimento | Artigos com busca semântica (pgvector) | [REAL] |
| `/sla-policies`, `/sla-violations` | SLA de conversas (sup/admin) | Prazos e violações (cron `enforce-sla`) | [REAL] |
| `/notifications` | Central de notificações | Notificações internas | [REAL] |

### 3.6 Configurações, segurança e administração

| Rota | Tela | Status |
|---|---|---|
| `/settings` | Configurações gerais + **Integração Bitrix24** (URL do webhook, sincronizar agentes e departamentos do Bitrix, fila de sincronização) | [PARCIAL] (auditoria 🟨; `src/components/settings/BitrixIntegration.tsx:27`, `BitrixSyncStatus.tsx:104-120`) |
| `/onboarding` | Primeiros passos | [PARCIAL] |
| `/two-factor-auth`, `/passkeys`, `/sessions`, `/security` | MFA, passkeys, sessões ativas, painel de segurança do usuário | [REAL] |
| `/roles` (admin) | Papéis dos usuários | [REAL] |
| `/permissions` (admin) | Matriz de permissões | [PARCIAL] |
| `/password-reset-approval` (admin) | Aprova pedidos de redefinição de senha | [REAL] |
| `/audit-logs` (admin) | Auditoria de controle de chamada | [REAL] |
| `/security-monitoring`, `/blocked-access-logs`, `/ip-whitelist`, `/geo-blocking`, `/rate-limit` (admin) | Monitoramento, bloqueios, lista de IPs, bloqueio por país, limite de requisições | [REAL] (tabelas `geo_*` sem migration de criação — `ESTADO_ATUAL.md:112-114`) |
| `/security-report` (admin) | Relatório de segurança | [PARCIAL] — "22 tabelas com RLS" fixo (`src/lib/security-report-data.ts:20`) |
| `/ldap-sync` (admin) | Sincronização LDAP/AD | [PARCIAL] — tela é fachada (`src/pages/LDAPSync.tsx:31-50`), embora exista edge `ldap-sync` |
| `/observability` (admin) | Observabilidade | [PARCIAL] — "SIP Gateway Online 45ms / RLS 10/10" fixos (`SystemIntegrityDashboard.tsx:6-11`) |
| `/admin/security-audit`, `/admin/security-alerts`, `/admin/webhook-health`, `/admin/slo`, `/admin/database-health`, `/admin/data-export`, `/admin/client-errors` | Auditoria, alertas, saúde de webhooks, SLO, saúde do banco, exportação para data lake, erros do navegador | [REAL] (security-audit 🟨) |
| `/concurrency-conflicts` (sup/admin) | Conflitos de edição simultânea | [REAL] |
| `*` | Página não encontrada | [REAL] |

### 3.7 Edge functions (100) — `supabase/functions/*/index.ts`

`verify_jwt` declarado para todas em `supabase/config.toml` (bloco "verify_jwt declarado para as 99 edges (etapa 054)").
IA: as edges marcadas "IA" chamam `openrouter.ai` com `OPENROUTER_API_KEY` (o `docs/estado/integracoes.md`, de agosto,
ainda fala em Lovable AI Gateway — desatualizado). Resumo extraído por script em
`~/projetos/_tmp/claude/manual/ps/hellofux/hello-edges.txt`.

| Edge | O que faz (1 linha) |
|---|---|
| analyze-call | IA: análise de uma chamada (não persiste) |
| analyze-contact-profile | IA: perfil de personalidade do contato |
| analyze-live-utterance | IA: objeção/compliance numa fala ao vivo |
| analyze-sentiment | IA: sentimento do resumo |
| analyze-talk-ratio | Proporção fala atendente × cliente |
| approve-password-reset | Admin aprova redefinição de senha |
| auto-scorecard | IA: nota automática da chamada (trigger de banco) |
| bitrix-api | Proxy ao Bitrix24: contatos, leads, negócios, **registrar/finalizar ligação** (`telephony.externalcall.register/finish`), usuários, departamentos (`bitrix-api/index.ts:14,131-162`) |
| chat-widget-session | Widget público de chat (cria conversa) |
| chatbot-respond | IA: chatbot responde com base de conhecimento |
| check-alerts | Varre alertas de chamada |
| check-calling-hours | Verifica horário legal de discagem (RPC) |
| check-contact-alerts | Alertas por contato |
| check-dnc | Verifica lista "não ligue" (RPC) |
| check-goals | Metas × realizado, gera violações |
| check-hold-alerts | Alertas de espera longa |
| check-queue-metrics | Limites de fila (cron) |
| cleanup-lock-conflicts | Limpeza semanal (cron) |
| cleanup-recordings | Retenção de gravações (cron diário) |
| compute-account-health | Saúde da conta 0–100 |
| compute-adherence | Aderência à escala |
| compute-best-time | Melhor horário para ligar ao contato |
| compute-deal-health | Saúde do negócio |
| data-lake-flush | Exporta para data lake (cron diário) |
| database-backup | Backup acionado por admin |
| database-cleanup | Limpeza de logs/tentativas |
| detect-churn-risk | Sinais de churn |
| detect-key-moments | IA: momentos-chave da chamada |
| dialer-pacing-tick | Ritmo do discador preditivo (cron 1 min) |
| elevenlabs-conversation-token | Token do agente de voz ElevenLabs |
| email-inbound | Webhook de e-mail entrante → conversa/ticket |
| embed-kb-article | IA: vetor do artigo da base |
| enforce-sla | Varredura de SLA de conversas (cron) |
| enroll-voice | Cadastro de biometria de voz |
| export-data-lake | Exportação manual (admin) |
| extract-crm-fields | IA: sugere campos de CRM a partir da conversa |
| forecast-call-volume | Previsão de volume (28 dias) |
| forecast-deals | Previsão de negócios |
| fuzz-test-runner | Teste de robustez (admin; sem chamador) |
| generate-coaching | IA: recomendações de coaching |
| generate-coaching-plan | IA: plano semanal |
| generate-coaching-track | Trilhas de coaching (cron diário) |
| generate-meeting-summary | IA: resumo de reunião/chamada |
| generate-summary | IA: resumo da chamada |
| global-load-test | Teste de carga (admin; sem chamador) |
| health-check | Saúde pública dos componentes |
| ldap-sync | Sincronização LDAP (sem tela real) |
| login-attempt | Registro/bloqueio de tentativas de login |
| notify-blocked-ip | E-mail (Resend) de IP bloqueado |
| notify-new-device | E-mail (Resend) de novo dispositivo |
| ocr-virtual-fax | IA: OCR do fax |
| process-digest | Resumo diário de notificações |
| realtime-analysis | IA: análise em tempo real |
| record-consent | Registro de consentimento (LGPD) |
| redact-sensitive-audio | Marca trechos sensíveis da transcrição |
| request-password-reset | Pedido de redefinição de senha |
| rls-audit | Relatório de RLS (sem chamador) |
| score-call | IA: avaliação por scorecard |
| score-call-attempt | Nota da tentativa (DNC + horário + engajamento) |
| search-calls | Busca em transcrições |
| send-notification | Cria notificação interna |
| send-survey | Pesquisa de satisfação (in-app; sem gatilho) |
| sip-config | Entrega a credencial SIP do tronco do atendente ao softphone |
| suggest-shift-swaps | Sugestão de troca de turno |
| sync-crm-queue | Drena a fila de reenvio ao Bitrix (cron 5 min) |
| teams-fetch-recordings | Busca gravações no Microsoft Teams (Graph) |
| transcribe-recording | Transcreve gravação (ElevenLabs STT) |
| translate-summary | IA: traduz resumo (sem chamador em agosto) |
| translate-utterance | IA: traduz fala |
| turn-credentials | Credencial TURN efêmera (NAT) |
| validate-geo | Bloqueio por país (ip-api) |
| validate-ip | Lista de IPs permitidos |
| verify-voice | Verificação de biometria de voz / fraude |
| voice-command | IA: comando de voz do atendente |
| voice-transcribe | Transcrição ao vivo (ElevenLabs STT) |
| voip-anomaly-detector | Anomalias de qualidade de voz |
| voip-anomaly-remediation | "Remediação" (só registra, não executa) |
| voip-capacity-forecast | Previsão de capacidade |
| voip-capacity-recommendations | Recomendações de capacidade |
| voip-diagnostic-voice-qa | IA: diagnóstico de qualidade |
| voip-executive-narrative | IA: narrativa executiva de qualidade |
| voip-executive-summary | Resumo executivo de qualidade |
| voip-failover-notifier | Notifica failover de tronco |
| voip-load-test | Teste de carga de voz (admin) |
| voip-quality-alerts-summary | Resumo de alertas de qualidade |
| voip-quality-forecast | Previsão de qualidade |
| voip-quality-heatmap | Mapa de calor de qualidade |
| voip-recommendation-history | Histórico de recomendações |
| voip-recommendation-insights | KPI de efetividade (mede não-ações) |
| voip-recommendation-simulate | Simulação de recomendação |
| voip-recommendations | Recomendações de rede/voz |
| voip-sla-report | Relatório de SLA de voz |
| voip-trunks-healthcheck | Saúde dos troncos (cron) |
| voip-trunks-manage | CRUD de tronco (senha no Vault) |
| wavoip-call | **Fachada**: exige `WAVOIP_TOKEN` e devolve respostas fixas |
| webauthn-authenticate | Login por passkey |
| webauthn-challenge | Desafio de passkey |
| webhook-handler | Webhook genérico assinado (HMAC) → caixa de entrada |
| whatsapp-inbound | Webhook de WhatsApp (assinatura `WAVOIP_WEBHOOK_SECRET`) → conversa |
| whatsapp-rewrite | IA: reescreve mensagem de WhatsApp |

Sem chamador no repositório (inventário de 20/11/2026): `email-inbound`, `fuzz-test-runner`, `generate-coaching-track`
(depois ligado a cron), `global-load-test`, `rls-audit`, `sync-crm-queue` (depois ligado a cron), `translate-summary`,
`whatsapp-inbound` (`inventario/estado/edges.json`, campo `sem_chamador_no_repo`).

**Crons declarados nas migrations** (nomes): `cadence-tick`, `crm-sync-queue`, `dialer-pacing-tick`, `enforce-sla`,
`generate-coaching-tracks-daily`, `queue-metrics-check`, `voip-trunks-healthcheck`, `cleanup-recordings-daily`,
`cleanup-lock-conflicts-weekly`, `data-lake-flush-daily`, `deal-pipeline-snapshot-daily`, `purge-webhook-inbox`,
`cron-watchdog-hourly`, manutenção de banco (`weekly-vacuum-analyze-hot-tables`, `weekly-bloat-monitor`…).
Se rodam de fato em produção: **NÃO VERIFICADO**.

### 3.8 Tabelas principais (168 no `public`)

| Entidade | Tabela | Campos-chave |
|---|---|---|
| Chamada | `call_sessions` | `agent_name`, `caller_phone`, `caller_name`, `direction` (inbound/outbound), `status`, `started_at`, `ended_at`, `duration_seconds`, `hold_count`, `contact_id`, `deal_id`, **`bitrix_call_id`** |
| Gravação | `call_recordings` | `call_session_id`, `file_path` (bucket `call-recordings`), `duration_seconds`, `source` |
| Transcrição/IA | `call_transcriptions`, `call_summaries`, `call_analyses`, `call_key_moments`, `call_translations`, `call_transcripts_searchable` | texto, sentimento, resumo, momentos |
| Atendente/ramal | `agents` (`name`, `email`, `extension`, `department`, `status`), `user_profiles` (`agent_id`, `role`), `user_roles` (`role` enum `app_role`) | — |
| Tronco SIP | `voip_trunks` (`provider`, `sip_server`, `sip_username`, senha cifrada/Vault, `transport`, `max_channels`, `priority`), `agent_trunk_assignments` | — |
| Contato | `contacts` (`name`, `phone`, `email`, `company`, `external_id`, `source`, `account_id`) | `external_id` = ID do Bitrix quando importado |
| Fila/URA | `call_queues`, `call_queue_members`, `ring_groups`, `call_flows`, `routing_rules`, `parked_calls` | — |
| Discador | `dialer_campaigns`, `dialer_queue`, `dnc_list`, `calling_hours_config`, `holidays`, `consent_records` | — |
| Retorno | `scheduled_callbacks` (`caller_phone`, `assigned_agent`, `scheduled_at`, `status`, `priority`) | — |
| CRM próprio | `deals` (`stage`, `status`, `value_cents`, `owner_agent_name`, `external_id`), `accounts` (`health_score`, `churn_risk_score`, `mrr`, `arr`, `status`), `renewals`, `success_plans`, `cadences` | sobreposição com Champions |
| Ponte Bitrix | `bitrix_users`, `bitrix_departments`, `crm_sync_queue` | — |
| Conversas | `conversations` (`channel` voice/whatsapp/email/chat/sms, `status`, `priority`), `conversation_messages`, `email_tickets`, `chat_sessions` | — |

---

## 4. Ciclo de vida / estados

| Entidade | Estados (ordem) | Gatilho de transição | Evidência |
|---|---|---|---|
| Chamada (`call_sessions.status`) | `ringing` → `active` → (`on_hold` ↔ `active`) → `completed` · ou `missed` (não atendida) · `abandoned` (desistiu na fila) · `failed` · `cancelled` | Softphone: `useMultiChannelCall.updateCallStatus` grava a sessão **na transição para `active`**; `endCall` fecha com `completed`/`missed`/`abandoned`; ao atender, registra no Bitrix (fire-and-forget) | CHECK em `supabase/migrations/20261205003000_call_sessions_status_check_consolidado.sql:117`; `docs/agentes/telefonia-voip.md` (§"Arquitetura… dono do ciclo de vida", itens 2–3); `src/hooks/useMultiChannelCall.ts:205-238,299` |
| Registro no Bitrix | ligação atendida → `register_call` (CRM_CREATE=1 cria lead/contato se número novo) → `finish_call` (duração, código 200 ou 304) · falha → `crm_sync_queue` (`pending`/`failed`, até 5 tentativas, cron a cada 5 min) | Automático pelo softphone | `src/hooks/useBitrix.ts:291-331`; `supabase/functions/sync-crm-queue/index.ts:7-40` |
| Negócio (`deals.stage`) | `prospecting` → `qualification` → `proposal` → `negotiation` → `closed_won` / `closed_lost` | Arrastar no kanban `/deals` (atendente) | `src/hooks/useDeals.ts:32-39` |
| Conta (`accounts.status`) | `active`, `at_risk`, `churned`, `paused` (estágio padrão `onboarding`) | Edges `compute-account-health`/`detect-churn-risk` + manual | migration de `accounts` (comentário da coluna) |
| Renovação | `open` → `in_negotiation` → `won`/`lost`/`on_hold` | Manual | migration de `renewals` |
| Conversa (`conversations.status`) | `open` → `pending` → `resolved` → `closed` (+ `snoozed`) | Atendente na `/inbox`; SLA por cron `enforce-sla` | CHECK nas migrations (`status IN ('open','pending','resolved','closed','snoozed')`) |
| Fila do discador (`dialer_queue`) | `pending` → `dialing` → `completed` / `skipped` (compliance) / `failed` | Discador (`claim_next_dialer_contact`), barreira DNC/horário | CHECK `('pending','dialing','completed','skipped','failed')`; `docs/agentes/telefonia-voip.md` §6 |
| Chamada estacionada | `parked` → `retrieved` / `expired` / `abandoned` | Atendente / RPC `expire_parked_calls` | CHECK nas migrations |
| Pedido de senha | `pending` → `approved`/`rejected` → `completed`/`expired` | Admin em `/password-reset-approval` | CHECK nas migrations |
| Retorno agendado | `pending` → … (valores sem CHECK no repo) | Atendente | `scheduled_callbacks.status` default `'pending'` — demais valores **NÃO VERIFICADOS** |

---

## 5. Perfis e permissões

- Enum `app_role`: **`admin`, `supervisor`, `agent`, `viewer`** (`supabase/migrations/20251231115936_0cbef64e-….sql:7`).
  Fonte de verdade: `public.user_roles` (governa ~255 policies via `is_admin_or_supervisor()`), espelhada em
  `user_profiles.role` (`supabase/migrations/20261122240000_policies_read_user_roles.sql:3`,
  `20261122290000_sync_profile_role_from_user_roles.sql`).
- Rotas: **sem `roles:`** = qualquer usuário logado (atendente) — discador, histórico, contatos, negócios, inbox,
  ranking etc.; **supervisor+admin** = filas, grupos de toque, discador de campanha/preditivo, URA, scorecards,
  compliance, executivo, escalas, gamificação, battle cards; **só admin** = troncos, ramais, segurança, papéis,
  permissões, portabilidade, 0800, LDAP, observabilidade, saúde do banco, exportação (`src/routes/protectedRoutes.tsx:144-206`).
- Existe uma matriz fina `permissions`/`role_permissions` (tela `/permissions`, 🟨) e um `PermissionGate` sem
  importador (`ESTADO_ATUAL.md:344`).
- **Login próprio** (Supabase Auth do projeto `cfmlmcdyjuotqobjapng`), com autocadastro aberto em `/register`,
  Google via Lovable, MFA e passkeys. **Não usa** o cadastro de colaboradores do Departamento Pessoal V3 —
  nenhuma referência a DP, colaborador ou cargo no código (`grep -ri "departamento\|colaborador"` só acha o campo
  `department` vindo do Bitrix). Usuários/departamentos podem ser importados do **Bitrix24**
  (`src/hooks/useBitrix.ts:150-215` → `bitrix_users`, `bitrix_departments`).

---

## 6. Integrações

### Entradas (o Hello recebe)

| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Operadora SIP (tronco) | Ligações recebidas e efetuadas, credencial por atendente | SIP sobre WebSocket (`jssip`) direto do navegador ao tronco; credencial via edge `sip-config` | [REAL] no código; **qual operadora está ligada hoje é NÃO VERIFICADO** (provedores previstos: Nvoip, Directcall, TotalVoice, genérico, Wavoip) | `src/hooks/useSipCall.ts:4-6,50,153`; `supabase/functions/sip-config/index.ts` (env `SIP_SERVER/SIP_USERNAME/SIP_PASSWORD`) |
| Bitrix24 | Contatos, leads, negócios, usuários e departamentos | Edge `bitrix-api` (webhook `BITRIX_WEBHOOK_URL`) | [REAL] | `supabase/functions/bitrix-api/index.ts:14,131-162`; `src/components/contacts/useBitrixSync.ts` |
| Provedor de WhatsApp (Wavoip) | Mensagens recebidas | Webhook `whatsapp-inbound` (HMAC `WAVOIP_WEBHOOK_SECRET`) | [PARCIAL] — sem registro do webhook no provedor no repo; sem chamador | `supabase/functions/whatsapp-inbound/index.ts:1-30` |
| Provedor de e-mail | E-mails recebidos → ticket | Webhook `email-inbound` | [PARCIAL] (sem origem configurada no repo) | `supabase/functions/email-inbound/index.ts` |
| Site (widget) | Chat anônimo | `chat-widget-session` | [PARCIAL] | idem |
| Microsoft Teams | Gravações de reunião | Graph API (`MS_CLIENT_ID/SECRET/TENANT_ID`) | [PARCIAL] (edge real, tela 🟨) | `supabase/functions/teams-fetch-recordings/index.ts` |
| LDAP/AD | Usuários/contatos | Edge `ldap-sync` | [PARCIAL] (tela fachada) | `src/pages/LDAPSync.tsx:31-50` |
| Departamento Pessoal V3 | Lista oficial de funcionários/ramais, ausências (`funcionario.atualizado`, `funcionario.ausencia`) | Evento assinado | **[PLANEJADO]** (HE-03, DP-07) — zero código | `claude-planos-14-Segunda_onda.md:13,99,131,140,152` |

### Saídas (o Hello envia)

| Para onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| **Bitrix24 (CRM)** | Registro de cada ligação atendida no card (cria lead/contato se número novo), fim da ligação com duração; criar/atualizar lead | `telephony.externalcall.register` / `.finish`, `crm.lead.add/update` via `bitrix-api`; fila de reenvio `crm_sync_queue` | [REAL] — **a gravação/áudio NÃO é anexada ao Bitrix** (não há `attachRecord`) | `src/hooks/useMultiChannelCall.ts:205-238,299`; `src/hooks/useBitrix.ts:291-331`; `supabase/functions/bitrix-api/index.ts:147-152` |
| **SINGU / Promo Champions** | Fim de ligação → registro no contato + resumo/classificação IA; ligação recebida/perdida → `lead.criado (origem=telefone)` | Outbox HMAC | **[PLANEJADO]** (HE-01/HE-02, D8) — **zero referência a SINGU/Champions no código** | `grep -ri "singu\|champions"` em `src/` e `supabase/functions/` = 0; `claude-planos-14-Segunda_onda.md:11-12,102` |
| Zapp Web / Evolution / n8n / Task Gifts / Fuxico | — | — | **Inexistente** (0 referências no código) | mesmo `grep` (`evolution` só aparece como nome de gráfico "PerformanceEvolutionChart") |
| Resend (e-mail) | Alertas de segurança (IP bloqueado, novo dispositivo) | `api.resend.com` | [REAL] | `supabase/functions/notify-blocked-ip`, `notify-new-device` |
| Data lake | Exportações | `data-lake-flush`, `export-data-lake` | [PARCIAL] | `docs/estado/integracoes.md` §3 |

### Externas de apoio

| Serviço | Uso | Status |
|---|---|---|
| OpenRouter (LLM) | Resumo, sentimento, coaching, momentos-chave, OCR, tradução, chatbot (25 edges) | [REAL] (chamada HTTP real; uso/custo **NÃO VERIFICADO**) |
| ElevenLabs | Transcrição (speech-to-text) real; agente de voz WebRTC é stub | [REAL]/[PARCIAL] |
| Wavoip (ligação por WhatsApp) | Edge e hook simulados | [PARCIAL] — fachada |
| TURN (`TURN_URL`, `TURN_SHARED_SECRET`) | Atravessar NAT | [PARCIAL] — sem as variáveis, ligação atrás de NAT simétrico falha calada (`docs/agentes/telefonia-voip.md` §TURN) |
| ip-api / ipapi.co, HIBP | Geobloqueio, novo dispositivo, senha vazada | [REAL] |
| **Sonax** (telefonia da Promo pesquisada para Bitrix) | — | **Inexistente no código** (0 ocorrências); só em planilha do servidor (§10) |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

O Hello **não participa do fluxo pedido-a-entrega** (orçamento → crédito → OS → compra → produção → expedição).
Ele atua **nas pontas de contato por voz** do ciclo comercial:

1. **Captação / lead por telefone (antes do orçamento).** Gatilho: cliente liga para a linha da empresa (ou o
   vendedor liga para um prospect). Passos: a chamada toca no navegador do atendente (fila/grupo/URA); ao atender, o
   Hello cria `call_sessions` e registra a ligação no Bitrix24 — se o número for novo, o Bitrix cria lead/contato
   (`CRM_CREATE=1`). Quem executa: vendedor/SDR ou recepção (papel `agent`). Saída hoje: **card no Bitrix24**.
   Saída planejada: `lead.criado (origem=telefone)` ao **Champions**, que distribui pelo gestor comercial (RN-06),
   com prazo de 1 h útil para o primeiro retorno (RN-16) — **[PLANEJADO]**.
2. **Negociação / follow-up por voz (orçamento em aberto).** Vendedor liga para o cliente a partir do discador,
   da lista de retornos (`/callbacks`) ou de campanha (`/dialer`, supervisor). IA resume a ligação e sugere próximos
   passos. Saída hoje: histórico **dentro do Hello** e registro de ligação no Bitrix. Saída planejada: resumo e
   classificação ao contato no **SINGU/Champions** (HE-02) — **[PLANEJADO]**.
3. **Pós-venda / SAC por voz.** Cliente liga com dúvida de pedido/entrega. O Hello **não consulta** status de
   pedido (não há integração com Champions/Loggi). Atendente precisa abrir o Champions à parte.
4. **Gestão da equipe de atendimento (contínuo).** Supervisor acompanha filas, escuta/sussurra, avalia qualidade,
   coaching, escalas e ranking — tudo interno ao Hello.

Gatilho de saída real hoje: apenas o **registro da ligação no Bitrix24** (que será desligado na onda 4 — HE-04).
Quando o Bitrix sair, **o Hello fica sem nenhuma saída para os outros sistemas** se HE-02 não for feito antes.

---

## 8. Planejado e ainda não feito / lacunas

| # | Lacuna | Origem | Evidência |
|---|---|---|---|
| 1 | **Substituir as 5 linhas do Bitrix (HE-01)**: depende de contratar operadora/tronco e portar números (D29). Até lá a telefonia real continua no Bitrix | plano `14-Segunda_onda` HE-01, D29 | `claude-planos-00-README.md:261`; `claude-planos-13-Bitrix24.md:11,92`; tabela de progresso do E16: "não iniciado" (`claude-planos-execucao-E16.md:18-21`) |
| 2 | **Fim de ligação → SINGU/Champions (HE-02)** e `lead.criado` ao Champions | D8 | 0 referências no código |
| 3 | **Funcionários/ramais vindos do DP V3 (HE-03)**, ausência redireciona ramal ao substituto | D25, DP-07 | 0 referências; hoje importa do Bitrix |
| 4 | **Remover `bitrix-api` (HE-04)** na onda 4 — hoje é a única saída de dados do Hello | onda 4 | `supabase/functions/bitrix-api/` |
| 5 | Barra de chamada ativa não renderiza → transcrição ao vivo, próxima melhor ação e sugestões de CRM inalcançáveis | código | `ActiveCallBar.tsx:63,213` |
| 6 | Gravação só do lado do atendente (microfone), sem áudio do cliente; não anexada ao CRM | código | `useCallRecording.ts:32-33,57-59` |
| 7 | Métrica de espera (hold) sempre nula | código | `useMultiChannelCall.ts:143,169` |
| 8 | Ligação por WhatsApp (Wavoip) e agente de voz ElevenLabs são simulados | código | `wavoip-call/index.ts`; `elevenlabs-stub.ts` |
| 9 | Inbox omnichannel não envia respostas — **conflito com o Zapp Web V2** (dono de WhatsApp/e-mail) | D8 × código | `useConversations.ts:157` |
| 10 | CRM paralelo (negócios, contas, renovações, cadências, ranking) — **conflito com Champions/Sales Machine/SINGU** | arquitetura aprovada | rotas `/deals`, `/accounts`, `/renewals`, `/success-plans`, `/cadences`, `/ranking` |
| 11 | Botões que fabricam dados em produção ("Criar Dados", "Criar Testes") e 6 painéis com números fixos | código | `ESTADO_ATUAL.md` R3/R4 |
| 12 | Barreira de DNC/horário só no navegador (cliente modificado contorna); decisão do dono pendente (token por edge e/ou bloqueio no tronco) | doc | `docs/agentes/telefonia-voip.md` §6 (etapa 037) |
| 13 | Sonax: requisitos levantados (discagem pelo Bitrix, card automático, áudio no card, softphone MicroSIP) — **nunca implementado**; Hello seguiu outro desenho (softphone próprio no navegador) | servidor | planilhas Sonax (§10) |
| 14 | "Sistema de notificações omnichannel" com integração a 16 sistemas (Finance Hub, WMS, Compras, DP, SalesPro, Match, Fast Grava, Lalamove…) descrito como 95–100 % pronto nos docs do servidor — **não existe no Hello V3** (0 referências a WMS/SalesPro/Twilio/push) | servidor | `INDICE_MASTER.md`, `LEVANTAMENTO_FUNCIONALIDADES_COMPLETO.md` §6, `RESUMO_VISUAL_FUNCIONALIDADES.md` (§10) |
| 15 | Documentação canônica otimista: `SYSTEM_FEATURES.md` marca 185/185 pronto e os 52 ADRs "Aceito" | repo | `AGENTS.md` §Postura; `ESTADO_ATUAL.md` §8 |
| 16 | Login Google via Lovable após migração para Vercel/Supabase próprio | código | `src/integrations/lovable/index.ts:14-15` — **NÃO VERIFICADO** se ainda funciona |

---

## 9. Equivalente no Bitrix24

- **Telefonia do Bitrix24** (5 linhas ativas; conector SIP PBX com roteamento de chamada recebida, música de
  boas-vindas, ramal, caixa postal, encaminhar ao responsável do CRM, fila; gravação e avaliação) — print da
  configuração em `\\192.168.1.200\Gestão\40 - SISTEMAS\Hello\03 - APIs e Integrações\API - Telefonia\c68facce-….jpeg`
  e link `https://promobrindes.bitrix24.com.br/telephony/` na planilha Sonax.
- **Lead criado por ligação**: 10.293 dos 19.872 leads do Bitrix vieram de ligações (BX-01,
  `claude-planos-13-Bitrix24.md:11`). O Hello V3 é o substituto decidido (D8), mas ainda **grava no próprio Bitrix**.
- Não substitui nenhum funil/SPA de pedido.

---

## 10. Fontes consultadas

**Repositório** (`~/projetos/Hello_V3`, main `d7106bf9`): `AGENTS.md`, `README.md`, `ESTADO_ATUAL.md`,
`docs/CONTEXTO-PARA-AGENTES.md`, `docs/agentes/telefonia-voip.md`, `docs/agentes/trilha-de-producao.md`,
`docs/agentes/edge-functions.md`, `docs/estado/integracoes.md`, `docs/estado/paginas-parte1.md`,
`docs/estado/paginas-parte2.md`, `docs/estado/edge-functions-parte1.md`, `docs/estado/dados-schema-migrations.md`,
`inventario/estado/rotas.json`, `inventario/estado/edges.json`, `src/routes/protectedRoutes.tsx`,
`src/routes/publicRoutes.tsx`, `src/hooks/useBitrix.ts`, `src/hooks/useMultiChannelCall.ts`,
`src/hooks/useCallRecording.ts`, `src/hooks/useDeals.ts`, `src/hooks/useConversations.ts`,
`src/components/contacts/useBitrixSync.ts`, `src/pages/Inbox.tsx`, `src/integrations/supabase/types.ts`,
`supabase/config.toml`, `supabase/functions/*/index.ts` (100), `supabase/migrations/*.sql` (grep).
Saídas de script: `~/projetos/_tmp/claude/manual/ps/hellofux/hello-edges.txt`, `hello-rotas.txt`.

**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Hello\` (cópias em `~/projetos/_tmp/claude/manual/ps/copias/hellofux/`):
- `LEIA-ME.txt` — departamento "(a preencher)".
- `01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_EXAUSTIVA_HELLO.md` e `AUDITORIA_PROFUNDA_HELLO_V2.md`
  (15/03/2026, repo antigo `adm01-debug/hello`, 45 telas/28 edges — histórico).
- `FUNCIONALIDADES_COMPLETAS.md` (levantamento do "HELLO Contact Center", gerado no Lovable).
- `INDICE_MASTER.md`, `LEVANTAMENTO_FUNCIONALIDADES_COMPLETO.md`, `RESUMO_VISUAL_FUNCIONALIDADES.md` — tratam de um
  **"Sistema de Notificações Omnichannel"** (16 sistemas integrados, ROI R$ 63 mil/mês) que **não corresponde ao
  código do Hello V3** (§8 item 14).
- `03 - APIs e Integrações\API - Telefonia\API - Integração - Sonax - Telefonia.xlsx` — links da base Sonax
  (API de integração de voz), artigos Bitrix24 sobre telefonia, softphone Zoiper; anotações "ERNANNE — retirar tela
  de script da ligação, deixar só para prospecção" e "deixar o processo de ligação mais rápido (sem 02 telas)".
- `Requisitos - API - Integração - Sonax - Telefonia.xlsx` — requisitos Sonax + Bitrix24: sem SIP Connector,
  discagem pela interface do Bitrix, card de contato/lead automático para número novo, histórico no card,
  MicroSIP/softphone local, dados e áudio da chamada no card, telefonia independente de instabilidade do Bitrix,
  relatórios de telefonia do Bitrix.
- `API - WaVoip - Telefonia\API - WaVoip - Telefonia.xlsx` — links wavoip.com, pacote npm `wavoip-api`,
  `github.com/wavoip/evolution-scripts` (Wavoip pensado junto com a Evolution API).
- `c68facce-….jpeg` — tela "Roteamento de chamada recebida" da telefonia SIP do Bitrix24.
- `02 - Planos e Análises` — sem arquivos listados.

**Acervo de IA**: `~/Acervo-IA/sistemas/hello/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/HELLO/overview.md`;
`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/`
`claude-planos-00-README.md` (D8, D29), `claude-planos-13-Bitrix24.md` (BX-01), `claude-planos-14-Segunda_onda.md`
(HE-01..04, DP-05/07/08), `claude-planos-execucao-E16.md` (progresso "não iniciado"),
`claude-planos-18-Simulacao_dia_a_dia.md` (RN-06/RN-16, S-18).
