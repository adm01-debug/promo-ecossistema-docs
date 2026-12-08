# Dossiê — Fast Gravações V2

> Gerado em 2026-12-06 por agente Claude, somente leitura.
> Código lido em `origin/main` 36cbbec30 (2026-12-06 15:58 UTC) do repositório `~/projetos/Fast_Gravacoes_V2`.
> Banco real lido no retrato `origin/contexto:docs/contexto/supabase/` (coleta de 2026-12-04 00:55 UTC, marcado como "desatualizado 63h").
> Convenção: `arquivo:linha` sem prefixo = `origin/main` do Fast. `ctx:` = `origin/contexto:docs/contexto/supabase/`.
> **NÃO VERIFICADO** = não comprovado nesta leitura, com o motivo ao lado.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Fast Gravações V2 | `AGENTS.md` |
| O que é, em uma frase | Sistema de gestão do chão de fábrica da gravação interna da Promo (um MES): fila de ordens de gravação, Kanban, calendário, operador, embalagem, remessa, qualidade, manutenção e indicadores | `src/routes/AppRoutes.tsx:189-273` |
| Departamentos atendidos | Gravação; Manuseio e Embalagem | servidor `40 - SISTEMAS\Fast Gravações\LEIA-ME.txt` |
| Repositório | `adm01-debug/Fast_Gravacoes_V2` (público) | `docs/agentes/github-ci.md:34` |
| Versões anteriores | `fast-grava-es` (arquivado) e `Fast_Gravacoes_V1`; cópias em `90 - Código - Versões Antigas` no servidor | listagem do servidor (`ps/fast-ls.out`) |
| Origem | Projeto Lovable "FAST GRAVAÇÕES - V2" (cópia de 2026-08-16 no servidor), depois mantido por agentes via GitHub | listagem do servidor |
| Banco oficial | Supabase `uoujzvpecohinketylud` (refs antigos `xxroejpvloldkmqdydar` e `whnnzdreuwxczxelvqjh` não devem ser usados) | `AGENTS.md`, `docs/agentes/banco.md` |
| Endereço de produção | `fast-gravacoes-v2.vercel.app` (campo homepage) e domínio `fastgravacoes.com.br` citado em CORS/CSP | `docs/agentes/vercel-deploy.md:10`, `docs/agentes/github-ci.md:34` |
| Deploy | Vercel ligado ao GitHub: merge na `main` = publicação | `docs/agentes/vercel-deploy.md` |
| Tecnologia | Vite + React 18 + TypeScript + Tailwind/shadcn + TanStack Query; Supabase (Postgres com RLS + Edge Functions em Deno) | `package.json`, `AGENTS.md` |
| Grau de pronto declarado | "Sistema ~80% pronto, em manutenção" | `AGENTS.md` |
| Grau de pronto auditado (agosto/2026) | 52% das funções "ok"; meta-auditoria corrigiu para 43–47% | `ESTADO_ATUAL.md` (2026-08-16) — **parte já corrigida depois, ver §8** |
| Uso real hoje | Só a fila/Kanban de ordens tem uso: ~650 ordens. Embalagem, remessa, manutenção e arquivo têm 0 linhas | `ctx:stats.md` (tabelas `jobs`, `packaging_tasks`, `shipments`, `maintenance_records`, `archived_jobs`) |
| Usuários | ~10 contas de login | `ctx:stats.md` |

Planta física que o sistema representa (servidor, `Produção\Gestão da Produção SP 2025\00 - Processos e Pessoas - São Paulo - 2025.xlsx`, aba SETOR): unidade de São Paulo com
gravação no subsolo, térreo e 2º andar (laser, tampografia, hot stamping, serigrafia têxtil/vinílica plana/rotativa, sala de telas, lavador, impressão digital, prensa térmica, sublimação de canecas, forno de decalque),
manuseio e embalagem, triagem, expedição e almoxarifado de insumos de gravação.

---

## 2. Papel no ecossistema e fronteiras

### 2.1 O que ele é

- **Executor da gravação interna.** Recebe ordens de gravação (no sistema chamadas de *job*; na fábrica, *O.S.*), põe na fila por técnica, distribui por máquina e operador, registra início, fim, quantidade gravada e perdas.
- **Dono do manuseio/embalagem**, por decisão do dono de 26/11/2026 (D32): "Fast Gravações V2 é o dono do manuseio (kit, embalagem, contagem, perdas — SPA 1518); `PackagingKioskPage` é a base; emite `manuseio.concluido`" (`claude-planos-00-README.md:264`). Hoje a embalagem já existe no sistema como etapa automática depois da gravação (§4.2), mas sem uso real (0 tarefas).
- **Na visão da área de Compras, o Fast é um "fornecedor de gravação"**: no Painel Compras (repo `TIPROMO/painel-compras`), quando o fornecedor de gravação do item é `FAST GRAVAÇÃO`, o item cai no funil "Gravação Interna" (Fila Gravação → Em Gravação → Gravação Finalizada, todos "(EMPRESA)"); qualquer outro fornecedor cai em "Gravação Externa" (conversa Ti02 2026-11-27 "Ajustes na aba de produtos", trechos de 2026-11-28 10:42 e 14:41).

### 2.2 O que ele NÃO é (fronteiras)

| Assunto | Quem faz | Evidência |
|---|---|---|
| Arte, mockup, aprovação de arte pelo cliente, emissão da O.S. | Promo Design V2 (o Fast só recebe a O.S. pronta) | adapter `Promo_Design_V2:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:56-65`; nenhum fluxo de aprovação de arte no Fast (grep sem resultado) |
| Gravação terceirizada (gravadora externa) e sua peça piloto | Promo Supply V2 (SU-26) | `claude-planos-09-Fast_Gravacoes_V2.md:3,32` |
| Compra de produto liso e de insumos | Supply (insumo vira requisição de suprimentos do Finance — RN-32) | `claude-planos-09…:32,70` |
| Recebimento, triagem e expedição física | Estoki V2 | `claude-planos-09…:32` ("Não expedir (Estoki)") |
| Cotação de frete e transporte | Loggi Flow V2 / Lalamove V2 | `claude-planos-00-README.md:98` |
| Cadastro de máquinas (patrimônio) | Planejado para o Promo Finance V2 (RN-32); **hoje as máquinas são cadastradas no próprio Fast** (tabela `machines`) | `claude-planos-09…:69`; `ctx:tables/public/machines.md` |
| Ficha técnica oficial das técnicas (área máx., cores, tempo padrão) | Planejado: Promo Gifts V4 (D34, GI-04). Hoje o Fast tem fichas técnicas próprias (`technical_sheets`) | `claude-planos-00-README.md:266`; `ctx:tables/public/technical_sheets.md` |
| Preço da gravação | Promo Gifts V4 (tabelas de preço); a embalagem do Fast "não tem lógica de preço" | `docs/contexto/regras/manual/regras-implementadas-2026-11.md` (grupo R5) |

### 2.3 Fluxo da empresa em que ele se encaixa

"Logística traz o material → triagem (Estoki) → gravação (Fast, se grava) → manuseio (Fast, braço da gravação) → para despachar precisa faturar (Finance) e cotar frete (Loggi Flow)" (`claude-planos-00-README.md:98`; mesma frase registrada como decisão do dono em `Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md:18`).

---

## 3. Funcionalidades exaustivas

### 3.1 Telas (rotas) — 55 páginas, todas roteadas

Fonte única: `src/routes/AppRoutes.tsx`. Linha entre parênteses. Perfis: C = coordenador, G = gerente, O = operador, "todos" = qualquer perfil ativo.

**Públicas (sem login)**

| Rota | Para que serve | Linha |
|---|---|---|
| `/auth` | Login | 189 |
| `/reset-password` | Redefinir senha (pedido aprovado por admin — ver `approve-password-reset`) | 190 |
| `/install` | Instalar como app (PWA) | 192 |
| `/track` | **Rastreio público da ordem** pelo cliente (esconde o nome do cliente; RPC `get_public_tracking`, pendência F-001 resolvida em 2026-11-20) | 193 |
| `*` | Página não encontrada | 273 |

**Todos os perfis logados**

| Rota | Para que serve | Linha |
|---|---|---|
| `/` | Painel inicial | 196 |
| `/design-system` | Catálogo visual interno | 191 |
| `/alerts` | Alertas | 205 |
| `/operator` | **Painel do operador**: iniciar/pausar/finalizar ordem, registrar quantidade produzida, perdas e fotos (`src/components/operator/ProductionRegistrationModal.tsx:37-66`) | 230 |
| `/assistant` | Assistente de IA técnico (chat) | 247 |
| `/knowledge` | Base de conhecimento / fichas técnicas | 248 |
| `/documents` | Documentos técnicos (com aprovação: pending/approved/rejected) | 249 |
| `/scanner` | Leitor de QR da ordem | 252 |
| `/shift-handover` | Passagem de turno | 253 |
| `/gamification` | Ranking, metas e recompensas de operadores | 254 |
| `/notifications` | Central de notificações | 255 |
| `/mfa-enrollment` | Cadastro de segundo fator | 258 |
| `/status` | Saúde do sistema | 266 |
| `/kiosk` | Modo quiosque (tela de fábrica) | 270 |

**Coordenador + gerente**

| Rota | Para que serve | Linha |
|---|---|---|
| `/calendar/daily`, `/weekly`, `/monthly` | Calendário de produção por dia/semana/mês | 199-201 |
| `/new-job` | **Criar ordem de gravação manualmente** | 207 |
| `/kpis`, `/efficiency`, `/oee`, `/spc`, `/executive`, `/bi`, `/report-builder` | Indicadores: KPIs, eficiência, OEE (disponibilidade × desempenho × qualidade), controle estatístico, painel executivo, BI, montador de relatórios | 212-218 |
| `/abc-costing` (`/abc` redireciona) | Custeio ABC por ordem | 221-222 |
| `/tpm` | Manutenção produtiva total (planos, execuções, checklists) | 225 |
| `/ml-predictions` | Previsão de falha de máquina (IA) | 226 |
| `/digital-twin` | "Gêmeo digital" da fábrica | 227 |
| `/operators`, `/operator-productivity`, `/operator-history` | Cadastro, produtividade e histórico de operadores | 231-234 |
| `/machines`, `/machines/compare` | Cadastro e comparação de máquinas | 237-238 |
| `/energy` | Consumo de energia (exige permissão `energy:read`) | 239 |
| `/inventory` | Estoque de insumos de gravação (tinta, tela, solvente…) | 240 |
| `/traceability` | **Rastreabilidade de lotes** (com assinatura eletrônica para mudar status — F-012 resolvida) | 243 |
| `/logistics` | **Remessas**: transportadora, código de rastreio, custos | 244 |
| `/settings`, `/security`, `/audit` | Configuração, segurança, trilha de auditoria | 260-262 |
| `/master-api` | Chaves e documentação da API externa (`erp-api`) | 263 |
| `/admin/telemetria`, `/admin/monitoring` | Telemetria e monitoramento | 264-265 |
| `/simulation` | Simulador de cenários de produção | 267 |

**Só coordenador**

| Rota | Para que serve | Linha |
|---|---|---|
| `/pending` | **Fila de Produção (backlog)**: escolher ordens, marcar "No Jeito" ou "Em Produção", buffer automático por técnica | 204 |
| `/integrations/bitrix24` | Configurar a ponte com o Bitrix24 | 259 |

**Coordenador + gerente + operador**

| Rota | Para que serve | Linha |
|---|---|---|
| `/kanban` | **Kanban das ordens** (arrastar muda status, validado pela máquina de estados — `src/pages/KanbanBoard.tsx:165,208,228`) | 206 |
| `/packaging` | Painel de embalagem/manuseio | 208 |
| `/packaging/kiosk` | Quiosque de embalagem (bancada) com SLA | 209 |

### 3.2 Funções de servidor (Edge Functions) — 33

Lista e gatilho conforme `supabase/functions/REGISTRY.md`. "Órfã" = sem chamador no sistema.

| Função | O que faz (1 linha) |
|---|---|
| `approve-password-reset` | Admin aprova pedido de redefinição de senha |
| `auto-promote-jobs` | Mantém 3 ordens "No Jeito" por técnica, puxando da fila (`supabase/functions/auto-promote-jobs/index.ts:110,153-207`); chamada pela tela, por gatilho e por cron a cada 5 min |
| `backup-scheduler` | Backup agendado (cron só no painel) |
| `bitrix24-sync` | Puxa negócios do Bitrix24 como ordens e devolve status (1.337 linhas) — ver §6 |
| `calculate-inventory-intelligence` | Recalcula consumo e cobertura dos insumos |
| `calculate-rankings` | Ranking de gamificação (órfã/painel) |
| `check-login-lockout` | Bloqueia login após tentativas erradas |
| `cleanup-security-logs` | Limpa logs de segurança antigos |
| `create-operator` / `update-operator` | Cadastro e edição de operador (exige segundo fator) |
| `cron-alert-email` | Alerta por e-mail quando rotina falha (Resend — **sem chave em produção**) |
| `cron-cleanup` | Retenção de logs + arquivamento de ordens com mais de 180 dias |
| `csp-report` | Recebe relatórios de segurança do navegador (público) |
| `daily-maintenance-summary` | Resumo diário de manutenção |
| `erp-api` | **API externa** que o Promo Design usa para criar ordens (§6) |
| `excel-export` | Exportação em planilha (órfã) |
| `external-db-bridge` | Ponte SQL genérica (órfã) |
| `health-check` / `health-monitor` | Saúde do sistema (cron 5 min) |
| `image-optimizer` | Stub que responde 501 (segundo `ESTADO_ATUAL.md`, agosto — **NÃO VERIFICADO hoje**) |
| `metrics-collector` | Coleta métricas (cron 5 min) |
| `ml-predictions` | Previsão de falha de máquina (IA) |
| `new-device-alert` | Avisa login em dispositivo novo |
| `pdf-generator` | Gera "PDF" que na verdade é texto (segundo `ESTADO_ATUAL.md`, agosto — **NÃO VERIFICADO hoje**) |
| `security-alert` | Alerta de segurança |
| `send-email-report` | Relatório por e-mail |
| `send-loss-risk-alert` | Disparado por `tpm_execution_alerts` (risco de perda) |
| `send-push-notification` | Notificação push no navegador (criptografia corrigida — F-008 "resolvida") |
| `send-tpm-email` | Disparado por `maintenance_alerts` |
| `technical-assistant` | Chat de IA técnico (gateway Lovable, gemini-2.5-flash) — **sem chave em produção** |
| `tpm-notifications` | Notificações de manutenção — canais de teste WhatsApp/e-mail simulados (F-011 "parcial") |
| `validate-login-ip` | Valida IP no login (órfã; F-004/F-005 "parcial") |
| `webhook-handler` | Recebe webhooks de provedores |

Rotinas agendadas em produção (`ctx:cron.md`): ids 3, 7, 9, 12 (`auto_reassign_stale_packaging_tasks`, a cada 5 min — devolve à fila tarefas de embalagem paradas), 13 (`auto-promote-jobs-fallback`), 22 (arquivamento diário 04:07 UTC), 35, 39, 40, 41 — todas com execução recente `succeeded`.

### 3.3 Tabelas do banco real — 131 em `public`

Fonte: `ctx:tables/public/` (131 arquivos). Agrupadas por assunto; contagem aproximada de `ctx:stats.md` quando relevante.

| Assunto | Tabelas |
|---|---|
| **Ordens de gravação** | `jobs` (~650), `archived_jobs` (0), `job_status_history`, `job_status_audit`, `pre_production_checklists`, `product_categories`, `techniques` |
| **Máquinas e operadores** | `machines`, `machine_downtime` (sem uso no código), `machine_event_audit`, `machine_health_metrics`, `machine_predictions`, `prediction_history`, `operator_machines` (quem opera qual máquina), `operator_skills`, `operator_goals`, `operator_status_audit`, `operator_rankings`, `operator_achievements`, `gamification_rewards`, `reward_redemptions` |
| **Perdas e qualidade** | `production_losses` (disponibilidade/desempenho/qualidade), `spc_measurements`, `spc_control_parameters`, `spc_alerts`, `spc_capability_history`, `kpi_alerts` (~7,1 mil), `efficiency_alert_history` |
| **Lotes e rastreabilidade** | `production_lots`, `lot_components`, `lot_movements`, `lot_quality_inspections`, `qr_scan_history`, `materials` |
| **Embalagem/manuseio** | `packaging_tasks` (0), `packaging_defects`, `packaging_checklist_items`, `packaging_task_checklist`, `packaging_settings`, `packaging_sla_overrides` |
| **Remessa** | `shipments` (0), `shipping_providers` (nomes semeados: Loggi, Jadlog… — `supabase/migrations/20260512173356…sql:101`) |
| **Insumos** | `inventory_items`, `inventory_movements` |
| **Manutenção (TPM)** | `maintenance_records` (0), `maintenance_schedules`, `maintenance_types`, `maintenance_checklists`, `maintenance_checklist_items`, `maintenance_item_responses`, `maintenance_alerts`, `tpm_executions`, `tpm_execution_parts`, `tpm_execution_supplies`, `tpm_execution_alerts`, `tpm_execution_audit_logs`, `tpm_parameter_alerts`, `tpm_severity_configs`, `tpm_notification_queue`, `tpm_notification_logs`, `tpm_notification_templates`, `tpm_notification_templates_published` |
| **Turnos** | `shift_handovers`, `shift_handover_checklist`, `shift_checklist_templates`, `shift_pending_tasks`, `shift_occurrences`, `daily_summaries` |
| **Fichas e documentos técnicos** | `technical_sheets`, `technical_sheet_steps`, `technical_sheet_materials`, `technical_sheet_tips`, `technical_sheet_versions`, `technical_sheet_favorites`, `technical_sheet_audit`, `technical_sheet_audit_logs`, `technical_documents`, `document_versions`, `technical_conversations`, `technical_messages`, `chat_messages` |
| **Custos e energia** | `abc_activities`, `abc_activity_rates`, `abc_cost_pools`, `abc_job_costs`, `energy_consumption`, `energy_targets`, `energy_alerts` |
| **Integrações** | `erp_api_keys` (chaves da API externa, só gerente), `bitrix24_field_mappings`, `bitrix24_oauth_states`, `bitrix24_oauth_tokens` (0), `bitrix24_sync_history` (~500), `webhook_logs` |
| **Usuários e permissões** | `profiles`, `user_roles`, `role_permissions`, `user_mfa_settings`, `user_devices`, `user_favorites`, `user_notification_settings`, `password_reset_requests`, `login_audit`, `login_lockouts`, `new_device_alerts` |
| **Segurança** | `blocked_ips`, `ip_allowlist`, `geo_blocking_rules`, `geo_blocking_settings`, `geo_blocking_logs`, `security_events`, `rate_limit_logs`, `rate_limit_settings`, `csp_violation_reports`, `rls_test_results` |
| **Operação do sistema** | `error_logs` (~2,9 milhões, 1,3 GB — 93% do banco), `audit_log`, `system_metrics`, `telemetry_traces`, `query_telemetry`, `cron_health_history`, `cron_p95_daily`, `edge_health_history`, `backup_logs`, `feature_flags`, `business_config`, `dashboard_layouts`, `dashboard_presets`, `report_templates`, `push_notifications`, `push_subscriptions` |

### 3.4 Campos da ordem de gravação (`jobs`) — o que uma O.S. carrega

Fonte: `ctx:tables/public/jobs.md`.

| Grupo | Campos |
|---|---|
| Identificação | `order_number` (único — número da O.S.), `external_ref` (chave do sistema de origem; comentário: "ex.: service_orders.id do Promo Design"), `parent_job_id` (ordem-mãe, para retrabalho) |
| Pedido | `client`, `product`, `quantity`, `product_category_id`, `notes` |
| Técnica e máquina | `technique_id`, `machine_id`, `gravure_color` |
| Agenda | `scheduled_date`, `start_time`, `end_time`, `estimated_duration` (padrão 60 min), `sort_order`, `priority` (low/medium/high/urgent) |
| Execução real | `status`, `actual_start_time`, `actual_end_time`, `operator_id`, `produced_quantity`, `lost_pieces`, `loss_category`, `production_photos[]` |
| Exceções | `delay_reason`, `rework_reason`, `cancel_reason` |
| Saída | `shipment_id`, `shipping_status` (texto livre copiado da remessa) |

**Não existem na ordem** (comparar com o que a fábrica usa — §9): arquivo/arte da gravação, mockup aprovado, posição/local da gravação, tamanho da gravação, cores/Pantone, nº de peças extras ("tiragem"), data de recebimento do arquivo e das peças, arte-finalista, vendedor, data-limite de despacho, foto de finalização como campo obrigatório, peça piloto.

O modelo de O.S. que a fábrica desenhou (servidor, `…\03 - Fast Gravações\Modelo de OS\Modelo O.xlsx`, L2-L14) pede: tipo de gravação, data, arte-finalista, produto, código do produto, cliente, quantidade, **peças extras**, **data de recebimento do e-mail (arquivo)**, **data de recebimento das peças**, **nome/logo/arquivo**, previsão de cronograma, prazo de entrega. O sistema cobre 6 dos 13.

A **O.S. impressa** que a fábrica usa (fotos e dois vídeos de set/2024 em `…\Modelo de OS\`, uma por técnica — Sublimação, Laser) vai além da planilha: topo com cliente (a Promo), produto, quantidade, **sobra**, nome do arquivo, data do e-mail, chegada do material (data e hora), data de entrega (quando muda, a antiga é riscada e a nova escrita ao lado), autor do layout, observação ("mandar foto", "peça para troca", data pedida pelo cliente) e caixas Transportadora/Correios e Repetição/DXF/TXT/Fotolito/Transfer; layout com as medidas da gravação e o aviso fixo "letras muito pequenas e finas poderão não ter definição e nem leitura e ainda borrar"; e um bloco assinado por setor — **Recebimento** (divergência falta/sobra), **Troca com o fornecedor** (fornecedor, quantidade, ida e retorno), **Gravação** (responsável, ajudante, aprovação com hora, início e fim, erros e motivo; na de laser, operador por máquina), **Expedição** (responsável, divergência falta/sobra, erros) e **Retirada** (nome, documento, data e hora). O `jobs` do Fast não tem ajudante, aprovação com hora, troca com o fornecedor, divergência falta/sobra por setor nem registro de retirada **[A CONSTRUIR]** (liga com P32, primeira peça/DD-39, e P43, troca com fornecedor). A O.S. de laser traz um cabeçalho "MAESTTRO: nº" de um sistema não identificado (NÃO VERIFICADO). (C10-3-01, C10-V-04) (C10, v1.7)

### 3.5 Técnicas

- **Em produção** os códigos são curtos: `bordado`, `dtf`, `flexo`, `laser`, `serigrafia`, `sublimacao`, `tampografia`, `tamposec`, `uv` — usados por 413 ordens e 10 máquinas, segundo a prova da integração no Design (`Promo_Design_V2:docs/pendencias/PND-10-webhooks-erp.md`). A migration `supabase/migrations/20261124111000…` acrescentou `embossing`, `corte`, `decalque`, `hotstamp`.
- **O código** ainda tipa as técnicas com 16 códigos longos do cadastro antigo (`silk-textile` … `cut-media`) em `src/types/scheduling.ts` (cadastro original em `supabase/migrations/20251212212803…sql:80-96`). Divergência aberta.
- Cada técnica tem tempo de preparação (`setup_time`) e limites baixo/médio/alto de carga; a auditoria de agosto apontou que esses limites são lidos ora como minutos, ora como % (`docs/estado/_lote-01-producao-jobs.md`).
- Técnicas da fábrica sem código correspondente no sistema: laser fiber × CO2 × UV (o sistema tem só `laser` e `uv`), silk têxtil × vinílico plano × vinílico rotativo (só `serigrafia`), prensa térmica/transfer, sublimação de canecas, forno de decalque, aplicação de mídia, corte de mídia (planilha de estúdios, §9.3).

---

## 4. Ciclo de vida e estados

### 4.1 Ordem de gravação (`jobs.status`) — o principal

Rótulos em português da tela: `src/lib/shiftReportPdf.ts:101-103`. Regras de transição: `src/features/jobs/services/jobStateMachine.ts:13-23`. Valores aceitos pelo banco (CHECK): `ctx:tables/public/jobs.md`.

| Ordem | Código | Rótulo na tela | Pode ir para |
|---|---|---|---|
| 1 | `queue` | Na Fila | `scheduled`, `ready`, `cancelled` |
| 2 | `scheduled` | Agendado | `ready`, `production`, `queue`, `cancelled` |
| 3 | `ready` | No Jeito | `production`, `scheduled`, `queue`, `cancelled` |
| 4 | `production` | Em Produção | `paused`, `delayed`, `finished`, `rework`, `cancelled` |
| 5 | `paused` | Pausado | `production`, `cancelled` |
| 6 | `delayed` | Atrasado | `production`, `cancelled` |
| 7 | `rework` | Retrabalho | `production`, `finished`, `cancelled` |
| 8 | `finished` | Finalizado | (fim) |
| 9 | `cancelled` | Cancelado | `queue` (reabrir) |
| — | `buffer`, `packaging` | — | Aceitos pelo banco, mas **o sistema nunca grava**; comentário "Etapa 109" na máquina de estados: a embalagem vive em `packaging_tasks` |

**Quem dispara cada transição**

| Transição | Quem / o quê | Evidência |
|---|---|---|
| (nova) → `queue` | Promo Design ao fechar a O.S. (via `erp-api`, prioridade fixa `high`); coordenador/gerente em `/new-job`; Bitrix24 (pull, se configurado); defeito de embalagem com decisão "retrabalho" (ordem filha) | adapter Design `fast_gravacoes.ts:56-65`; `AppRoutes.tsx:207`; `bitrix24-sync/index.ts:601-613`; função `on_packaging_defect_create_rework_job` (`ctx:functions/public/`) |
| `queue` → `ready` (No Jeito) | **Automático**: `auto-promote-jobs` mantém 3 ordens prontas por técnica (cron 5 min + gatilho ao finalizar ordem + botão); ou coordenador em `/pending` "Marcar No Jeito" | `auto-promote-jobs/index.ts:110,153-207`; `src/pages/PendingQueue.tsx:551,599`; gatilho `on_job_finished_promote` |
| `queue`/`ready` ↔ `scheduled` | Coordenador/gerente no calendário ou Kanban | `AppRoutes.tsx:199-201,206` |
| `ready`/`scheduled` → `production` | Operador no painel `/operator` ou Kanban; coordenador em `/pending` "Em Produção". Carimba início real e o operador (só no 1º início) | `src/features/jobs/services/jobsService.ts:264-271` |
| `production` → `paused` / `delayed` | Operador ou coordenador (atraso pede motivo `delay_reason`) | máquina de estados |
| `production`/`rework` → `finished` | Operador ao registrar a produção (quantidade gravada, perdas, fotos). Carimba fim real | `jobsService.ts:272-278`; `ProductionRegistrationModal.tsx:37-66` |
| `production` → `rework` | Operador/coordenador (motivo `rework_reason`); retrabalho no máximo 2 níveis | gatilho `trg_validate_job_rework_depth` |
| qualquer → `cancelled` | Coordenador/gerente; **motivo obrigatório** (até 2.000 caracteres) | `jobsService.ts:255-262`; gatilho `trg_validate_job_cancel_reason` |
| `cancelled` → `queue` | Coordenador/gerente (reabrir) | máquina de estados |
| `finished` → arquivo | **Automático** às 04:07 UTC: ordem finalizada cuja embalagem está "pronta para envio" vai para `archived_jobs`; acima de 180 dias, `cron-cleanup` | funções `archive_jobs`/`archive_finished_jobs`; cron 22 |
| Toda mudança de status | Grava histórico (`job_status_history`) e auditoria; tenta avisar o Bitrix24 ("dispara e esquece" — falha só vira aviso no log) | gatilhos `trigger_log_job_status_change`, `tr_audit_job_status`; `jobsService.ts:283-296` |

Travas do banco sobre a ordem: não pode haver sobreposição de horário na mesma máquina (`trigger_check_job_overlap`); só se apaga ordem sem peças produzidas/perdidas e em `queue`/`scheduled`/`cancelled` (erro FG001, `validate_job_delete_allowed`); edição concorrente é barrada ("Esta OS foi alterada por outra pessoa…", `jobsService.ts:23-24`).

### 4.2 Tarefa de embalagem/manuseio (`packaging_tasks.status`)

Fonte: `ctx:tables/public/packaging_tasks.md`, funções em `ctx:functions/public/`, serviço `src/features/packaging/services/packagingService.ts`.

| Ordem | Código | Significado | Quem dispara |
|---|---|---|---|
| 1 | `pending` | Aguardando manuseio | **Automático** quando a ordem vira `finished` (`on_job_finished_create_packaging_task`), com quantidade recebida = produzida (ou a do pedido) |
| 2 | `in_triage` | Em conferência/triagem | Embalador que assume a tarefa (`assign_packaging_task`) ou coordenador em lote (`bulkAssign`) |
| 3 | `packaging` | Embalando | Embalador ao registrar tipo de embalagem, nº de volumes e peso (`registerPackaging`) |
| 4 | `ready_to_ship` | Pronto para envio | Embalador; **bloqueado** se faltar item obrigatório do checklist (`enforce_packaging_checklist_before_ship`); carimba conclusão e marca se terminou atrasado |
| — | `on_hold` | Em espera | **Automático** se a ordem for cancelada (exceto se já pronta) ou se houver defeito crítico |

Regras: SLA padrão triagem 4 h, embalagem 8 h, total 24 h, aviso em 75% (override só coordenador/gerente); máximo 30 kg por volume e 500 volumes por tarefa; perda acima de 5% exige motivo (`docs/contexto/regras/manual/regras-implementadas-2026-11.md`, grupos R1–R5). Tarefa parada é devolvida à fila a cada 5 min (cron 12). O peso hoje é digitado (botão "Ler balança" só aparece se houver balança ligada — nenhuma tela liga: `PackagingRegisterForm.tsx:74-82`, sem outro uso de `onScaleWeight`); o peso sorteado citado em `ESTADO_ATUAL.md` não existe mais.

### 4.3 Defeito na embalagem (`packaging_defects`) — o controle de qualidade de saída

- Tipo: desalinhamento da gravação, desvio de cor, risco, contaminação, material errado, dimensional, outro.
- Gravidade: leve, grave, crítica (crítica → aviso e tarefa em espera).
- Decisão: **retrabalho** (cria ordem filha `<O.S.>-RW-xxxxxx`, status `queue`, prioridade `high`, motivo `RETRABALHO-EMB:…`), **descarte**, **aceitar com nota**.
- Foto vai para o bucket `production-photos` (3 arquivos em produção).
- Registro atômico e à prova de clique duplo (`record_packaging_defect` com `request_id`).

### 4.4 Remessa (`shipments.status`)

- Nasce **automaticamente** quando a embalagem fica `ready_to_ship` (`on_packaging_ready_create_shipment`): status `pending`, destino = cliente da ordem, nota "Criado automaticamente após conclusão do manuseio e embalagem".
- Estados usados pela tela (`src/features/logistics/hooks/useLogistics.ts:19`): `pending` → `in_transit` → `delivered`; ou `returned` / `cancelled`. O banco aceita texto livre.
- **Quem muda:** só gente, na tela `/logistics` (coordenador/gerente). Não há transportadora ligada; o status é copiado para `jobs.shipping_status` (`useLogistics.ts:90,161`).

### 4.5 Outros ciclos

| Objeto | Estados em ordem | Quem dispara |
|---|---|---|
| Lote de produção (`production_lots`) | `active` → `consumed` / `quarantine` / `blocked` / `expired`; `quarantine` → `active`/`blocked`; `blocked` → `quarantine`/`active`; `expired` → `blocked` | Coordenador/gerente em `/traceability`, com assinatura eletrônica |
| Execução de manutenção (`maintenance_records`, `tpm_executions`) | `in_progress` → `completed` → `approved` / `correction_requested` | Técnico executa; coordenador aprova |
| Passagem de turno (`shift_handovers`) | `open` → `pending_acceptance` → `completed` / `cancelled` | Turno que sai abre; turno que entra aceita |
| Pendência de turno (`shift_pending_tasks`) | `pending` → `in_progress` → `completed` / `cancelled` | Operadores |
| Ficha técnica (`technical_sheets`) | `draft` → `published` → `review_needed` | Coordenação |
| Documento técnico | `pending` → `approved` / `rejected` | Coordenação |
| Pedido de nova senha | `pending` → `approved` / `rejected` | Admin |
| Fila de aviso de manutenção | `pending` → `processing` → `sent` / `failed` | Automático |
| Sincronização Bitrix24 | `success` / `partial` / `error` (tipo pull/push/webhook) | Automático |

Listas fixas complementares: tipo de perda `availability`/`performance`/`quality`; tipo de parada de máquina `setup`/`maintenance`/`breakdown`/`idle`/`other` (tabela sem uso); nível do operador `basic`/`advanced`/`expert`; meta do operador `efficiency`/`jobs_completed`/`pieces_produced`/`loss_rate`; turno `morning`/`afternoon`/`night`; ocorrência de turno `incident`/`maintenance`/`quality`/`safety`/`production`/`other` com gravidade `info`→`critical`; categoria de insumo `ink`/`screen`/`solvent`/`consumable`/`other`; motivo de atraso na embalagem `atraso_producao`, `fila_manuseio`, `retrabalho`, `falta_material`, `falta_operador`….

**Máquina não tem status próprio.** A tabela `machines` só tem código, nome, técnica e ativo/inativo; "produzindo/ociosa/pausada" é deduzido das ordens no painel `LiveMachineStatusPanel`.

---

## 5. Perfis e permissões

Perfis (`app_role`): **coordenador**, **gerente**, **operador** e, mais tarde, **admin**. Permissões semeadas em `supabase/migrations/20251231125744_…sql:38-86`.

| Perfil | Pode | Não pode |
|---|---|---|
| Coordenador | Tudo, inclusive gerenciar usuários, segurança, apagar máquinas; único com Fila de Produção (`/pending`) e configuração do Bitrix24 | — |
| Gerente | Ver e operar quase tudo (painéis, calendário, criar ordem, logística, rastreabilidade, API externa); único que gerencia chaves `erp_api_keys` | Apagar operadores/máquinas; alterar configurações gerais |
| Operador | Ver ordens, mudar status, registrar produção, ver máquinas e relatórios; Kanban e embalagem | Criar/apagar ordem, painéis gerenciais, logística, rastreabilidade |
| Admin | Aprovar redefinição de senha e telas de administração | (escopo exato **NÃO VERIFICADO** — não li a migration que criou o papel) |

No banco (`ctx:tables/public/jobs.md`): todos os perfis ativos leem as ordens; criar, alterar e apagar só coordenador/gerente; **o operador só altera ordens de máquinas atribuídas a ele** (`operator_machines`). O acesso anônimo tem privilégio de tabela, mas a RLS barra. Cadastro de operador exige segundo fator (`create-operator`). Débito aberto: o operador ainda consegue gravar `external_ref` (a chave do Promo Design) — **NÃO VERIFICADO** se já foi fechado; citado como débito em `Promo_Design_V2:docs/pendencias/PND-10-webhooks-erp.md`.

---

## 6. Integrações (entradas e saídas)

| # | Com quem | Sentido | O que trafega | Estado | Evidência |
|---|---|---|---|---|---|
| 1 | **Promo Design V2 → Fast** | Entrada | Quando a O.S. vira `pronta` no Design, nasce o evento `os.closed`; quando vira `entregue`, `os.completed`. A fila `integration_queue` do Design (cron a cada minuto) chama `POST /jobs` no Fast com: `order_number` = nº da O.S., cliente, produto, quantidade, técnica traduzida (`integration_technique_map`; técnica sem tradução é pulada), `priority = "high"` fixo, `scheduled_date` = data de entrega, `external_ref` = id da O.S., notas com SKU, material e observações. **Não leva arte, mockup, máquina, posição, cores nem tiragem** | **REAL** — prova ponta a ponta em 24/11 (ordem E2E-86901 criada e removida); PND-10 "DONE" | `Promo_Design_V2:supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:56-65`; `Promo_Design_V2:docs/pendencias/PND-10-webhooks-erp.md`; Fast `supabase/functions/erp-api/index.ts:87-96,232-269`; migrations `20261125130000` e `20261125170000` |
| 2 | **API externa `erp-api`** (Design e outros) | Entrada/saída | Listar/criar/consultar/alterar ordens; listar máquinas, operadores, resumo do dia, lotes, KPIs. Autenticação por chave (`x-api-key`, guardada com hash); idempotência por `external_ref` | **REAL** (usada pelo Design); demais consumidores **NÃO VERIFICADO** | `erp-api/index.ts:87-96`; `src/pages/MasterAPIPage.tsx:44,218-222`; `ErpApiKeysPanel.tsx:94` |
| 3 | **Bitrix24 ↔ Fast** | Entrada e saída | Puxa negócios (`crm.deal.list`) e cria ordens `BTX-<id>`; devolve etapa + quantidade produzida, perdas e data de conclusão (`crm.deal.update`). Tradução etapa→status: NEW/PREPARATION→Na Fila, PREPAID_INVOICE→No Jeito, EXECUTING/FINAL_INVOICE→Em Produção, WON→Finalizado, LOSE/APOLOGY→Cancelado. Técnica desconhecida cai em `silk-textile`, código que **não existe** entre as técnicas de produção | **PARCIAL** — código completo, mas produção não tem as chaves `BITRIX24_*` e o token OAuth está vazio (0 linhas); há ~500 registros antigos de sincronização. Todo status alterado no Fast tenta empurrar ao Bitrix e falha em silêncio | `supabase/functions/bitrix24-sync/index.ts:410-466,494-496,601-613,689-712`; `jobsService.ts:283-296`; `ctx:edge-functions.md` (lista de segredos); `ctx:stats.md` |
| 4 | Promo Champions V2.1 | — | Nenhuma. Planejado: Fast avisar início/piloto/conclusão/problema e perdas ao vendedor (FA-06, FA-10) | **PLANEJADO** | grep `fast` em `Promo_Champions_V2.1` origin/main = 0 arquivos; `claude-planos-09…` FA-10 |
| 5 | Estoki V2 | — | Nenhuma. Planejado: `triagem.ok` do Estoki libera a ordem ("pronto para gravar"); Fast devolve `manuseio.concluido` para expedição; bip de volumes (FA-15) | **PLANEJADO** | grep em `Estoki_V2` = 0 arquivos; `claude-planos-09…` FA-01, FA-08, FA-15 |
| 6 | Loggi Flow V2 | — | Nenhuma. O Fast cria a remessa internamente mas não chama o Loggi. A lista de transportadoras do Fast tem "Loggi" só como nome | **PLANEJADO** (no plano, quem fala com o Loggi é o Estoki) | grep em `Loggi_Flow_V2` só acha uma frase dizendo que o banco do Fast "não é este" (`docs/agentes/contexto-ia.md:61`); `migrations/20260512173356…sql:101` |
| 7 | Promo Gifts V4 | — | Nenhuma. Planejado: ler a ficha técnica das técnicas no Gifts (FA-09). O Gifts só cita "Fast Grava ES" numa lista de notificações a unificar | **PLANEJADO** | `Promo_Gifts_V4:docs/NOTIFICATION_SYSTEM.md:275`; `docs/estado/12_PLANEJADO_E_SUGERIDO.md:104` |
| 8 | Promo Supply V2 | — | Nenhuma. Planejado: perdas acima da tiragem abrem reposição; redirecionar ordem para gravadora externa (FA-14) | **PLANEJADO** | grep em `Promo_Supply_V2` = 0 arquivos |
| 9 | Promo Finance V2 | — | Nenhuma. Planejado: máquinas vêm do patrimônio do Finance; insumo vira requisição de suprimentos | **PLANEJADO** | grep em `Promo_Finance_V2` = 0 arquivos; `claude-planos-09…:69-70` |
| 10 | Painel Compras (Apps Script/React, `TIPROMO/painel-compras`) | Nenhuma ligação técnica | Trata "FAST GRAVAÇÃO" como fornecedor de gravação → funil Gravação Interna (3 etapas) | **Processo paralelo, sem integração** | conversa Ti02 2026-11-27, trechos 2026-11-28 |
| 11 | Planilha "Fast Gravações" (Apps Script, fev/2026) | Fora do sistema | Copia da planilha de Ordem de Compras (aba Produtos do mês, coluna AK = "Fast Gravações") pedido, empresa, produto, qtd pedido/compra, tipo de gravação, vendedor, layout; painel web com 7 status ("Pendente", "Aguardando Chegada do Material", … "Gravação Concluída") e registro de perda com fotos no Drive | **Processo paralelo; uso atual NÃO VERIFICADO** | conversa Ti01 2026-02-06 "Integração de pedidos Fast Gravações com App Script" |
| 12 | SPOT / Stricker / XBZ | — | Nenhuma | **Inexistente** (nem planejado no plano 09) | grep no repo do Fast sem resultado |
| 13 | E-mail (Resend) | Saída | Alertas e relatórios | **PARCIAL** — código existe, chave `RESEND_API_KEY` ausente em produção | `ctx:edge-functions.md` |
| 14 | IA (gateway Lovable) | Saída | Assistente técnico | **PARCIAL** — chave `LOVABLE_API_KEY` ausente em produção | `ctx:edge-functions.md` |
| 15 | WhatsApp/SMS (Twilio) na manutenção | Saída | Avisos de TPM | **Falso** — só variável de ambiente, nenhum código; canal de teste simulado (F-011 "parcial") | `ESTADO_ATUAL.md` §5; `docs/pendencias/F-011…` |
| 16 | Rastreio público `/track` | Saída para o cliente | Status da ordem sem o nome do cliente | **REAL** (F-001 resolvida com evidência em produção 2026-11-20) | `docs/pendencias/F-001…` |

Segredos presentes em produção (só nomes): `CRON_SECRET`, `CSP_REPORT_ALLOWED_HOSTS`, `SUPABASE_*`, `VAPID_*` (`ctx:edge-functions.md`). Faltam `BITRIX24_*`, `RESEND_API_KEY`, `LOVABLE_API_KEY`.

---

## 7. Linha do tempo no processo da empresa

Passo a passo de um item gravado internamente, juntando o que o sistema faz hoje (**Fast hoje**) e o que a fábrica faz fora dele (**fora**).

| # | Etapa | Onde acontece hoje | Comentário |
|---|---|---|---|
| 1 | Vendedor fecha o pedido; Compras decide se a gravação é interna (fornecedor = FAST GRAVAÇÃO) ou externa | Fora (Bitrix24 / Painel Compras / planilha Ordem de Compras) | Não há evento de pedido no Fast |
| 2 | Artes cria a O.S. de gravação, cliente aprova o layout | Fora (Promo Design V2) | Aprovação de arte não existe no Fast |
| 3 | O.S. fica "pronta" no Design | Design → **Fast hoje**: nasce a ordem em "Na Fila", prioridade alta, data = data de entrega | Arquivo de gravação não vem junto; o operador precisa buscar no Design/Drive (**NÃO VERIFICADO** como fazem hoje) |
| 4 | Produto liso chega e passa pela triagem | Fora (Estoki V2 / planilhas) | O Fast **não sabe** se o material chegou: a ordem pode ir para "No Jeito" sem material. O processo desenhado pela fábrica tem a pendência "Material não Liberado - Triagem" (planilhas de pipeline, L40) |
| 5 | Ordem é priorizada e vai para "No Jeito" | **Fast hoje**: automático (3 por técnica) ou coordenador em `/pending` | Prioridade Urgente/Diária/Agendada do processo real vira só `priority` + `scheduled` |
| 6 | Operador analisa a O.S. impressa, tira dúvidas, prepara a máquina | Fora (processo humano) | No processo desenhado há "Dar START no processo da O.S." com hora de início (Pipeline - Gravação - Stúdios.xlsx L5-L9) |
| 7 | 1ª peça física aprovada e guardada como **peça piloto** | Fora | Etapa obrigatória no desenho da fábrica (L11-L13) e em todos os SPAs de gravação do Bitrix; **inexistente no Fast** |
| 8 | Gravação em andamento | **Fast hoje**: "Em Produção", com início real e operador | Apontamento de tempo = carimbos de início/fim + pausas |
| 9 | Gravação finalizada + registro de perdas | **Fast hoje**: "Finalizado", quantidade produzida, peças perdidas, categoria de perda, fotos | Perdas não avisam ninguém fora do Fast |
| 10 | Material coletado no estúdio pelo time de Estoque/Triagem | Fora | Etapa "Material Coletado no Studio" do desenho (L18) |
| 11 | Manuseio/embalagem (kit, selar, shrink, contagem, repescagem) | **Fast hoje**: tarefa de embalagem nasce sozinha, com checklist, SLA, defeitos e retrabalho | **Sem uso real** (0 tarefas). Na prática o manuseio é guiado por planilha (ex.: `Manuseio - 14-07-2025.xlsx`: prioridade, cliente, material, qtd venda/compra, orientação de manuseio) |
| 12 | Pronto para envio | **Fast hoje**: remessa criada sozinha | 0 remessas em produção |
| 13 | Faturamento, cotação de frete, expedição, entrega | Fora (Finance, Loggi Flow, Estoki, Lalamove) | O Fast só tem um registro manual de transportadora/rastreio |
| 14 | Design marca a O.S. como entregue | Design envia `os.completed` ao Fast | O que o Fast faz com esse evento: **NÃO VERIFICADO** (não li o tratamento de PATCH/`os.completed` no `erp-api`) |
| 15 | Arquivamento | **Fast hoje**: automático às 04:07 UTC | 0 ordens arquivadas — porque nenhuma embalagem chegou a "pronto para envio" |

Equipe prevista pela fábrica (aba CARGOS da planilha de Processos e Pessoas): 1 coordenador de gravação, 1 coordenador de manuseio, 1 de expedição, 1 de estoque e triagem, estoquista, auxiliares de manuseio, operadores de shrink e seladora. Estações de PC previstas: Gravação 01-03, Manuseio 01, Triagem 01, Expedição 01-03.

---

## 8. Planejado e não feito / lacunas

### 8.1 Lacunas que mudam o desenho do fluxo

1. **A ordem nasce sem o material e sem o arquivo.** O Design cria a ordem ao fechar a O.S.; nada liga a ordem à chegada/triagem do produto (Estoki) nem traz o arquivo de gravação. O plano FA-01 prevê "job em dois tempos": "aguardando material" (com arquivo por URL assinada copiado para o Fast) → "pronto para gravar" quando o Estoki manda `triagem.ok` (`claude-planos-09…:14`). Nada disso existe.
2. **Sem peça piloto.** O processo real da fábrica (planilhas do servidor e todos os 13 SPAs de gravação do Bitrix) tem "Aprovação | Peça Piloto" antes do lote. O Fast não tem esse estado. A regra decidida (RN-12): piloto só quando o pedido marcar "cliente pediu piloto", e aí é portão com foto e aprovação via vendedor (`claude-planos-09…:66`).
3. **Sem estúdio (máquina) como fila.** A fábrica organiza a fila por técnica **e por estúdio** (FB01–FB04, LC01–LC02, ST01–ST10…) com "Urgente → Diária → Agendado". O Fast tem máquina na ordem, mas a fila automática é só por técnica (3 por técnica, fixo) e não há capacidade por máquina/dia (FA-03).
4. **Perdas não saem do Fast.** No Bitrix existia o processo "Aviso de Perdas" em cada SPA de gravação; no Fast as perdas ficam registradas, mas não avisam vendedor nem Compras, e não abrem reposição. Tolerância decidida: 2% (RN-13, `claude-planos-09…:67`).
5. **Telas e clichês** (preparação da matriz de serigrafia/tampografia) não existem como etapa (FA-04; SPA 1702 vazio no Bitrix).
6. **Remessa sem destino real.** A remessa nasce sozinha, mas o plano diz que o Fast não expede (Estoki expede). Há sobreposição a resolver: tela `/logistics` do Fast × Estoki/Loggi.
7. **Gravação terceirizada não passa pelo Fast** e não há como redirecionar o saldo de uma ordem para fora quando a máquina para (FA-14).
8. **Técnicas desencontradas.** Banco usa `laser`/`serigrafia`/…; código e Bitrix usam `silk-textile`/…; a fábrica tem 13+ técnicas físicas (fiber, CO2, UV, silk têxtil/plano/rotativo, decalque + forno, prensa, sublimação, DTF, corte e aplicação de mídia).
9. **Bitrix24 meio ligado.** Toda mudança de status tenta avisar o Bitrix e falha em silêncio (sem chaves). O plano é desligar o `bitrix24-sync` quando FA-01 estiver de pé (FA-11).
10. **Uso real só no Kanban.** Embalagem, remessa, manutenção, rastreabilidade e arquivo estão vazios em produção; o banco é 93% log de erro (`error_logs` ~2,9 milhões de linhas).

### 8.2 Plano oficial (Ti01, "BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS")

`claude-planos-09-Fast_Gravacoes_V2.md` lista FA-01 a FA-33; `claude-planos-execucao-E09.md` desdobra em 240 etapas. **Todas as 37 linhas da tabela de progresso estão "não iniciado"** (`claude-planos-execucao-E09.md:16-54`).

| ID | Item | Estado |
|---|---|---|
| FA-01 | Ordem em dois tempos (aguardando material → pronto para gravar), arquivo final copiado | Não iniciado |
| FA-02 | Confirmar ao Design que o arquivo abriu / pedir correção | Não iniciado |
| FA-03 | Fila por técnica e estúdio; capacidade por máquina/dia; prazo Normal/Risco/Atrasado | Não iniciado |
| FA-04 | Telas e clichês como etapa | Não iniciado |
| FA-05 | Peça piloto (quando o cliente pedir) | Não iniciado |
| FA-06 | Perdas descontam da tiragem; aviso ao vendedor/Compras; reposição acima de 2% | Não iniciado |
| FA-07 | Requisição de insumos de gravação (vira requisição do Finance) | Não iniciado |
| FA-08 | Manuseio no Fast (decidido D32), emitindo `manuseio.concluido` | Base existe (`/packaging`), integração não |
| FA-09 | Ficha técnica das técnicas lida do Gifts | Não iniciado |
| FA-10 | Devolver conclusão ao Champions e ao Estoki | Não iniciado |
| FA-11 | Desligar `bitrix24-sync` | Não iniciado |
| FA-12/13 | Reagir a pedido cancelado/alterado | Não iniciado |
| FA-14 | Redirecionar saldo para gravação terceirizada | Não iniciado |
| FA-15 | Bip de volumes nas estações de gravação e manuseio (QR) | Não iniciado (há `/scanner`, mas lê QR da ordem, não volumes do Estoki) |
| FA-16 | Trilha de auditoria imutável (schema `audit`) | Não iniciado; precisa OK do dono (migration) |
| FA-17..33 | Absorver o desenho dos SPAs de gravação do Bitrix (§9) | Não iniciado |

Eventos previstos que o Fast deve emitir (`claude-planos-00-README.md:175,187,194`): `gravacao.aguardando_material`, `gravacao.iniciada`, `gravacao.piloto`, `gravacao.concluida`, `gravacao.perdas`, `gravacao.redirecionada`, `manuseio.concluido`. E consumir: `os.fechada`/`os.correcao` (Design), `triagem.ok` (Estoki), `patrimonio.manutencao` (Finance), `calendario.atualizado` (Champions). Nenhum existe hoje além de `os.closed`/`os.completed`.

### 8.3 Pendências técnicas do próprio repositório

`docs/pendencias/` (status em `origin/main`):

| Pendência | Estado |
|---|---|
| F-001 rastreio público, F-002 reset de senha, F-003 movimentos de insumo, F-007 gerenciador de permissões, F-008 push sem criptografia, F-010 corrida em quantidade rejeitada, F-012 assinatura eletrônica, F-013 upload de evidência, F-015 Kanban gravando status direto, F-016 troca de papel | Resolvidas |
| F-014 QR incompatível | "resolvida na auditoria (dossiê desatualizado)" |
| F-004 bloqueio de IP, F-005 allowlist de IP, F-006 bloqueio geográfico, F-009 buffer promove todas as técnicas, F-011 canais de manutenção falsos | **Parciais** |

Outros: `~/projetos/_docs/Fast_Gravacoes_V2/MAPA-INTEGRACAO.md` lista 1 PR pendente (#238, allowlist de IP). A auditoria `ESTADO_ATUAL.md` (agosto) está **desatualizada** em vários pontos já corrigidos (peso sorteado, Kanban sem validação, F-001/F-012); não usar como retrato atual sem conferir.

### 8.4 Processos paralelos ainda vivos (risco de duplicidade)

- Planilha/painel Apps Script "Fast Gravações" (fev/2026) com status próprios.
- Painel Compras com sub-funil "Gravação Interna".
- Planilha de manuseio do dia (jul/2025).
Qual deles é usado hoje pela fábrica: **NÃO VERIFICADO**.

---

## 9. Equivalente no Bitrix24

Fonte: `claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md` (leitura dos 124 SPAs em 27/11/2026) e `claude-planos-09…` FA-17 a FA-33. Última movimentação real nos SPAs de gravação: 12–16/03/2026 — o Bitrix deixou de ser usado para gravação desde então.

### 9.1 Funil de acompanhamento do pedido (visão do vendedor/Compras)

SPA 2226 "Acompanhamento | Pedidos", funil `1614` **Gravação | Interna** (11 etapas): O.S. Enviada Gravação → Produção Prazo Normal → Produção Risco Atraso → Produção Atrasada → Aprovação Peça Piloto → Pedido Finalizado Total → Pedido Finalizado Parcial → Pedido Liberado Coleta/Entrega → Pendências → Solicitação Transporte Log/Compras → Mal sucedido. (O funil `1612` Gravação | Externa é o equivalente para gravadoras de fora.)

### 9.2 SPAs de execução por técnica (visão do chão de fábrica)

Todos seguem o mesmo desenho: funil "Planejamento" (Criar/Agendamento → Material Agendado → Gravação Urgente → Gravação Diária → Em Gravação → Aprovação Peça Piloto → Material Finalizado → Material Coletado → Pendências) + um funil por estúdio. Processos de negócio em cada um: Adicionar Produtos, Nome do Card, **Adicionar Tiragem**, **Atualizar Etapas** (status ao vendedor), **Aviso de Perdas**.

| SPA | Técnica | Estúdios | Itens | Equivalente no Fast hoje |
|---|---|---|---|---|
| 1284 | Fiber Laser | FB01–FB04 | 11 | técnica `laser` + máquinas |
| 1288 | Laser CO2 | LC01–LC02 | 7 | `laser` (sem distinção) |
| 1292 | Laser UV | LUV01 | 5 | `uv` |
| 1296 | Silk Têxtil | ST01–ST10 | 30 | `serigrafia` |
| 1300 | Silk Vinílico/UV Plano | SVP01–SVP05 | 15 | `serigrafia` |
| 1304 | Silk Vinílico/UV Rotativo | SVR01–SVR05 | 10 | `serigrafia` |
| 1308 | Tampografia | TP01… | 7 | `tampografia`/`tamposec` |
| 1312 | Hot Stamping | HS01 | 4 | `hotstamp` |
| 1970 | Prensa Térmica | PRT-01…11 | 14 | sem técnica própria (`dtf`?) — **NÃO VERIFICADO** |
| 2050 | Silk Decalque | SD01 | 4 | `decalque` |
| 1988 | Decalque Forno | FN01–FN04 | 0 | sem equivalente (etapa encadeada) |
| 1992 | Aplicação de Mídia (DTF-UV/decalque) | AP01–AP03 | 0 | sem equivalente |
| 1974 | Corte de Mídia | CM01–CM03 | 0 | `corte` |
| 1978 | Sublimação Caneca | SC01–SC02 | 0 | `sublimacao` |
| 1698 / 1778 | DTF Têxtil / DTF UV | — (não configurados) | 0 | `dtf` |
| 1366 | Compras Gravação | — (não configurado) | 0 | não migrar |

Campos que esses SPAs têm e o Fast não tem (lista de FA-17): local da gravação, tamanho da gravação, cores da gravação, código Pantone, grupo/variação/nuance de cor do item, arquivo EzCad (.ezd)/CDR/JPG/fotolito, "arte igual ao pedido anterior", mockup aprovado, ordem de compra, data-limite de despacho, data de entrega do pedido, entrega do material ao estúdio, previsão início/fim, responsável pela gravação, registro e quantidade de perdas, foto de finalização, observações do fechamento, "ATENÇÃO!".

### 9.3 Outros SPAs que pertencem ao Fast

| SPA | Nome | Desenho | Itens |
|---|---|---|---|
| 1702 | Gravação Telas/Clichês | Planejamento + Gravação de telas e de clichês (11 etapas com peça piloto e registro de perdas) | 0 |
| 1756 | REQ Materiais Gravação | Solicitações Urgente/Diária/Programadas → Material a caminho → Entregue | 0 |
| 1518 | Gestão Manuseio | Planejamento Times (Fila → Agendado → Urgente → Diário → Em Manuseio) + 10 times (Fila → Diário → Em Manuseio → Aprovação Peça Piloto → Finalizado → Registro de Perdas → Liberado Coleta → Contagem → Coletado) | 0 |
| 406 (no SPA de Compras) | Ordem de Serviço Gravação | Selecionada → Enviar O.S. → O.S. Enviada → Validou Recebimento | — |

Nenhum desses SPAs tem robô configurado; todos estão vazios ou parados desde março/2026.

### 9.4 Desenho da fábrica fora do Bitrix (servidor)

`01 - Ideias e Requisitos\Departamento - Gravação\01 - Pipelines…\Pipeline - Gravação - Stúdios.xlsx`:
Gravação Urgente → Fila de Gravação → Gravações do Dia → **START da O.S. (hora de início)** → Análise da O.S. impressa → Dúvidas? (sim: ligar ao coordenador) → Setup da máquina → Iniciar gravação → **Aprovar 1ª peça física → guardar como peça piloto** → Em gravação → Finalizada → **Registro de perdas** → **STOP da O.S. (hora de fim)** → Material coletado no estúdio (time de Estoque e Triagem). Motivos de pendência: material não liberado pela triagem; falta de insumo (tinta etc.).

`…\Pipeline - Manuseio e Embalagem.xlsx` e `…Individual.xlsx`: Material no box de entrada → Agenda diária geral e individual (por pessoa e bancada) → Urgente → Em manuseio (hora de início) → Análise da O.S. → Checklist de material (embalagens, saco, acabamentos) → Aprovação da 1ª peça (se exigida) → Finalizado → Registro de perdas com motivo e fotos → Peças não conformes em caixa → STOP (hora de fim) → **Repescagem** (completar o pedido com peças recuperadas) → Liberado para coleta (estoque ou expedição) → Coletado.

Parque de máquinas previsto para São Paulo 2025 (`Produção\Gestão da Produção SP 2025\00 - Studios de Gravação - São Paulo - 2025.xlsx`): 5 fornos de decalque, 1 hot stamping, 5 impressoras digitais (UV, DTF têxtil, DTF UV), 3 lasers CO2, 5 fiber lasers, 2 lasers UV, 1 plotter, 11 prensas térmicas, 8 estações de silk têxtil, 3 silk plano, 5 silk rotativo, 2 sublimação de canecas, 4 tampografias, 2 bancadas de corte de mídia. O Fast tem **10 máquinas** cadastradas que recebem ordens (PND-10 do Design).

---

## 10. Fontes

**Repositório `~/projetos/Fast_Gravacoes_V2` (`origin/main` 36cbbec30)**
- `AGENTS.md`; `ESTADO_ATUAL.md` (2026-08-16, parcialmente desatualizado)
- `src/routes/AppRoutes.tsx:189-273`
- `src/features/jobs/services/jobStateMachine.ts:13-35`; `src/features/jobs/services/jobsService.ts:23-296`
- `src/pages/KanbanBoard.tsx:34,165,208,228`; `src/pages/PendingQueue.tsx:81,305,429,551,599`
- `src/lib/shiftReportPdf.ts:101-103`
- `src/components/operator/ProductionRegistrationModal.tsx:37-66`
- `src/features/packaging/services/packagingService.ts`; `src/features/packaging/components/PackagingRegisterForm.tsx:15-82`
- `src/features/logistics/hooks/useLogistics.ts:19,90,161`
- `src/pages/MasterAPIPage.tsx:44,218-222`; `ErpApiKeysPanel.tsx:94`
- `supabase/functions/REGISTRY.md`; `supabase/functions/erp-api/index.ts:87-96,220-269`; `supabase/functions/bitrix24-sync/index.ts:410-496,601-613,689-712`; `supabase/functions/auto-promote-jobs/index.ts:110-207`
- `supabase/migrations/20251212212803…sql:80-96`, `20251231125744…sql:38-86`, `20260512173356…sql:101`, `20261124111000…`, `20261125130000…`, `20261125170000…`
- `docs/agentes/vercel-deploy.md:10,16`; `docs/agentes/github-ci.md:34`; `docs/agentes/banco.md`
- `docs/estado/_lote-01-producao-jobs.md`; `docs/contexto/regras/manual/regras-implementadas-2026-11.md`; `docs/pendencias/F-001..F-016`

**Retrato do banco real (`origin/contexto:docs/contexto/supabase/`, 2026-12-04)**
- `tables/public/*.md` (131 tabelas; em especial `jobs.md`, `packaging_tasks.md`, `packaging_defects.md`, `shipments.md`, `machines.md`, `techniques.md`)
- `functions/public/` (gatilhos de embalagem, remessa, retrabalho, arquivamento, validações)
- `cron.md`, `edge-functions.md`, `stats.md`

**Outros repositórios (`origin/main`)**
- `Promo_Design_V2`: `supabase/functions/integration-dispatcher/adapters/fast_gravacoes.ts:56-65`; `docs/pendencias/PND-10-webhooks-erp.md`
- `Loggi_Flow_V2`: `docs/agentes/contexto-ia.md:61`
- `Promo_Gifts_V4`: `docs/NOTIFICATION_SYSTEM.md:275`; `docs/estado/12_PLANEJADO_E_SUGERIDO.md:104`
- `Estoki_V2`, `Promo_Champions_V2.1`, `Promo_Supply_V2`, `Promo_Finance_V2`: busca por "fast gravações" sem resultado

**Documentos locais**
- `~/projetos/_docs/Fast_Gravacoes_V2/MAPA-INTEGRACAO.md`; `EXECUCAO-29-10.md`
- `~/Acervo-IA/sistemas/fast-gravacoes/LEIAME.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md:18`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/`: `claude-planos-00-README.md` (linhas 87, 98, 167-175, 187, 194, 264, 266, 305-311), `claude-planos-09-Fast_Gravacoes_V2.md`, `claude-planos-execucao-E09.md:1-54`, `claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md` (SPA 2226 funil 1614, 1702, 1756, 1518)
- Conversas: Ti01 2026-02-06 "Integração de pedidos Fast Gravações com App Script"; Ti02 2026-11-27 "Ajustes na aba de produtos" (Painel Compras)

**Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Fast Gravações\`** (listagem em `~/projetos/_tmp/claude/manual/ps/fast-ls.out` e `fast-ls2.out`; planilhas convertidas em `ps/fast-xlsx.out`; `04 - Dados` e credenciais não abertos)
- `LEIA-ME.txt`
- `01 - Ideias e Requisitos\Departamento - Gravação\03 - Fast Gravações\Modelo de OS\Modelo O.xlsx` e `Modelo O.S. - Requisitos - Campos.xlsx`
- `01 - Ideias e Requisitos\Departamento - Gravação\01 - Pipelines - Departamento - Gravação\Pipeline - Gravação.xlsx` e `Pipeline - Gravação - Stúdios.xlsx`
- `01 - Ideias e Requisitos\Departamento - Manuseio e Embalagem\01 - Pipelines…\Pipeline - Manuseio e Embalagem.xlsx` e `…Individual.xlsx`
- `Produção\Gestão da Produção SP 2025\00 - Studios de Gravação - São Paulo - 2025.xlsx`, `00 - Setores - Produção - São Paulo - 2025.xlsx`, `00 - Processos e Pessoas - São Paulo - 2025.xlsx`
- `Produção\Resíduos a Processar 2025\Manuseio - 14-07-2025.xlsx`
- Não lidos (só listados): `Funcionalidades\AUDITORIA_*` e `FUNCIONALIDADES_*` (mar/2026, cópias de documentação do código), `02 - Planos e Análises\Portal_Promo_Doc_BPMN.pdf`, `Modelagem - Concorrentes - Fast Gravações.xlsx`, `Fast Gravações - Aquisições e Melhorias.xlsx`, imagens do Modelo de OS, rotina do coordenador (PDF/MD)

**NÃO VERIFICADO nesta leitura**
- Qual ferramenta a fábrica usa de fato hoje para a fila (Fast, painel Apps Script, Painel Compras ou papel).
- O que o Fast faz ao receber `os.completed` do Design.
- Se o operador ainda consegue alterar `external_ref`.
- Escopo do perfil admin.
- Estado atual de `image-optimizer` e `pdf-generator` (fonte é a auditoria de agosto).
- Retrato do banco tem 63 h; números de linhas são estimativas do Postgres.
- Equivalência exata Prensa Térmica ↔ código de técnica.
