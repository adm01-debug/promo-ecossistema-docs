# Dossiê — Sales Machine V1

> Somente leitura. Levantado em 06/12/2026 a partir do repositório (main), acervo e servidor de arquivos.
> **Sem acesso ao banco de produção** (`twkajyybcwvideusutsb`): nenhum MCP desta sessão aponta para ele e o
> plano de 26/11 registra 401 no MCP (`claude-planos-17-Revisao_exaustiva_v4.md:91`). Todo número de uso
> real é **NÃO VERIFICADO**.
> Legenda: **[REAL]** implementado e ligado · **[PARCIAL]** existe mas incompleto/sem integração ·
> **[PLANEJADO]** só em plano/doc.

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | Sales Machine V1 — motor de prospecção outbound com IA (B2B) | `AGENTS.md` "O que é este sistema"; `01-contexto-negocio/01-visao-produto.md:7-17` |
| Repositório | `adm01-debug/Sales_Machine_V1` — clone `~/projetos/Sales_Machine_V1`. Antecessores: `salespro` (12/2025), `vindex-core`, `vindex-sales` | `~/Acervo-IA/sistemas/sales-machine/LEIAME.md` §Versões |
| Último commit da main | `a46c962` · 2026-12-01 | `git log -1 origin/main` |
| Produção | Vercel `sales-machine-v1` (team `juca1`), `homepage: https://sales-machine-v1.vercel.app`; alias real **NÃO VERIFICADO**. Crons chamam a **URL de preview do Lovable** gravada nas migrations | `docs/agentes/deploy-lovable.md:9-12,27,43` |
| Supabase | `twkajyybcwvideusutsb` | `supabase/config.toml:1`; `docs/agentes/banco.md:19` |
| Stack | TanStack Start (React 19, SSR/Nitro) — endpoints como rotas `src/routes/api/public/*`, não edge functions Deno (ADR-0001) | `AGENTS.md` §Stack |
| Porte | 45 migrations (3 em base64 **nunca aplicadas**: 009, 010, 012), 36 tabelas, 14 enums, 14 rotas de API, 4 crons, 478 testes (61 falhando na baseline) | `AGENTS.md` §Banco e §Contexto; `.contexto-compartilhado/dump-arquitetura.json` |
| Departamento dono | Comercial (SDR / gestor de prospecção). Servidor diz "(a preencher)" | `01-contexto-negocio/05-personas-e-jornadas.md` §2; `\\192.168.1.200\Gestão\40 - SISTEMAS\Sales Machine\LEIA-ME.txt` |
| Quem usa | Admin (dono da operação), Operator (SDR/gestor de prospecção), Viewer (liderança) | `05-personas-e-jornadas.md` §Personas |

## 2. Papel no ecossistema e fronteiras

**Desenho original do próprio repo** (`01-visao-produto.md:11-17`, `02-arquitetura-engenharia/02-arquitetura-software.md`):

```
LUX (descobre empresas ICP) → SALES MACHINE (cadência 1:1 + broadcast) → SINGU (executa o envio / CRM)
   → FATOR X (escreve a mensagem com IA) → PROMO CHAMPIONS (recebe o "deal quente" quando o lead responde)
   + FUXICO (rastreio de abertura/clique)
```

O Sales Machine é o **orquestrador de toques**: decide quando, por qual canal e com que mensagem
contatar cada decisor, com trava de consentimento (LGPD), limite diário por remetente, intervalo mínimo por
conta e aprovação humana opcional. Ele **não envia sozinho** — pede ao SINGU (WhatsApp via Evolution, e-mail,
SMS) — e **não é CRM** ("SINGU já é o CRM", `01-visao-produto.md` §Não-objetivos).

**Decisão D21 do dono (26/11/2026): o Sales Machine é PORTADO para dentro do Promo Champions.**
As cadências CH-50..63 do Champions "não são construídas: são o porte do Sales_Machine_V1" (tabelas
`cadence_*`/`journey_*`/`consent_*`/`sender_*`, `tick-cadence`, `tick-journeys`, `check_consent()`, stop-words,
descadastro, double opt-in, `compute_daily_cap()`, `sender_health`, tracking) e o envio passa a ser só via
**ZAPP V2** (`claude-planos-01-Promo_Champions_V2.1.md:159`; `claude-planos-16-Sistemas_na_VPS.md:87,124-129,149`;
`claude-planos-00-README.md:248`). Ou seja: **como app separado ele está em fim de vida**; o que vale é o
motor, que muda de casa. `signal_score()` e `fn_calculate_churn_risk()` vão para SINGU/Champions (SI-08).

**NÃO é responsabilidade do Sales Machine:** descobrir empresas (Lux/SINGU), cadastro mestre (SINGU),
orçamento (Gifts), pedido (Champions), canal de WhatsApp/e-mail (ZAPP no desenho aprovado; SINGU no código).

## 3. Funcionalidades exaustivas

### 3.1 Telas (`src/routes/`, todas sob login em `_authenticated/route.tsx`, exceto as públicas)

| Rota | Tela / o que faz | Status |
|---|---|---|
| `/` | Entrada (redireciona) | [REAL] |
| `/auth` | Login (Supabase + OAuth Lovable Google/Apple/Microsoft) | [REAL] |
| `/confirmar` | Confirmação de double opt-in de formulário (token assinado) | [REAL] |
| `/f/:slug` | **Formulário público de captura de lead** (lead form) | [REAL] código |
| `/dashboard` | Saúde do funil, métricas por campanha/canal, drill-down | [REAL] |
| `/prospecting` | **Prospecção**: lista empresas ICP lidas do Lux (`listIcpCompanies`), mostra se já estão em campanha, "dossiê" da empresa (Lux decisores + SINGU próxima ação + Fator X), enfileira lote de até 200 empresas numa campanha (`enqueueBatchProspection`) | [PARCIAL] — chamada ao Lux incompatível (§6) |
| `/campaigns`, `/campaigns/:id` | Campanhas 1:1 com preset de cadência (agressiva/padrão/enterprise/custom), canais, aprovação humana on/off, alvos e estados | [REAL] código |
| `/approvals` | Fila de mensagens geradas pela IA aguardando aprovação (aprovar/editar/recusar) | [REAL] código |
| `/companies`, `/companies/:id` | Empresas (vindas do Lux, via `entity_map`) | [PARCIAL] |
| `/contacts`, `/contacts/:id` | Contatos, perfil 360, consentimento, churn | [PARCIAL] |
| `/audiences`, `/audiences/:id` | Audiências por regras para broadcast | [REAL] código |
| `/journeys`, `/journeys/:id` | Editor de jornadas (gatilho/envio/espera/condição/divisão/meta/saída) | [REAL] código |
| `/library` | Biblioteca de modelos de mensagem com variáveis validadas | [REAL] código |
| `/forms`, `/forms/:id` | Formulários de captura (double opt-in) | [REAL] código |
| `/compliance` | Termos proibidos por nicho regulado, violações | [REAL] código |
| `/deliverability` | Saúde dos remetentes (aquecimento, bounce, limite diário) | [REAL] código |
| `/evals` | Casos de teste para avaliar a IA do Fator X | [REAL] código |
| `/ops` | Alertas operacionais (orçamento, bounce, travas, dead-letter) | [REAL] código |

### 3.2 Endpoints de API (`src/routes/api/public/`)

| Rota | Função | Status |
|---|---|---|
| `webhooks/lux` | Recebe evento do Lux (HMAC `x-signature`) → `sales_machine_events` | [PARCIAL] formato incompatível com o Lux (§6) |
| `webhooks/singu` | Recebe resposta/evento do SINGU; detecta **stop-word** ("pare") e grava opt-out no `consent_ledger` | [REAL] código — **não** muda o alvo para `replied` |
| `webhooks/singu-bounce` | Bounce/reclamação de e-mail | [REAL] código |
| `webhooks/fatorx` | Retorno do agente de IA (`agent.reply`, `agent.tool_call`, `agent.handoff`) | [REAL] código |
| `webhooks/fuxico` | Eventos de abertura/clique do Fuxico | [REAL] código |
| `hooks/tick-cadence` | Worker da cadência 1:1 (lote de 10, trava otimista 5 min, consentimento, cooldown de conta, orçamento, IA, aprovação, envio) | [PARCIAL] — **não há cron agendado** para ele (`docs/agentes/banco.md:95`) |
| `hooks/tick-journeys` | Worker das jornadas (cron 1 min) | [REAL] código; cron declarado |
| `hooks/tick-marketing` | Worker de campanhas de marketing/broadcast (cron 5 min) | [REAL] código |
| `hooks/alert-sweep` | Varredura de alertas (cron 15 min) → webhook externo assinado | [REAL] código |
| `hooks/budget-reallocate` | Realoca orçamento entre canais | [PARCIAL] sem cron |
| `track/open.gif`, `track/click` | Pixel e clique rastreado (aceitam `tp` não assinado — forjável) | [REAL] código |
| `unsubscribe` | Descadastro 1 clique com token assinado | [REAL] |
| `agent-tools/send-message` | Ferramenta do agente IA para mandar mensagem (bearer) | [REAL] |

Crons declarados (`dump-arquitetura.json` → `jobs`): `sm-tick-marketing` */5, `sm-alert-sweep` */15,
`sm-prune-target-events` semanal, `sm-tick-journeys` */1. Estado ao vivo NÃO VERIFICADO.

### 3.3 Tabelas (36 — `dump-arquitetura.json` → `banco.tabelas`)

Orquestração: `entity_map` (identidade cruzada: `lux_id`, `singu_id`, `fatorx_thread_id`), `sales_machine_events`
(eventos de entrada, append-only), `campaigns_orchestration`, `campaign_targets` (alvo da cadência, estado),
`campaign_target_events`, `contact_touchpoints` (cada toque), `cadence_rules` (presets).
Broadcast: `marketing_campaigns`, `campaign_variants` (A/B), `campaign_sends`, `audiences`, `audience_members`,
`journeys`, `journey_nodes`, `journey_edges`, `journey_enrollments`, `journey_enrollment_events`, `message_templates`,
`template_preflight_history`, `lead_forms`, `lead_form_submissions`.
Compliance: `consent_ledger`, `compliance_terms`, `compliance_violations_log`.
Entregabilidade e custo: `sender_health`, `email_deliverability_events`, `channel_budgets`, `channel_quotas`,
`channel_roi_stats`, `budget_reallocations`.
Inteligência: `signal_weights`, `contact_churn_scores`, `agent_eval_cases`, `agent_eval_runs`.
Operação: `ops_alert_notifications`, `user_roles`.
**Não há tabela própria de empresa/contato**: o sistema guarda só o mapa de ids (`entity_map`) e lê os dados no Lux/SINGU.

## 4. Ciclo de vida / estados (enums de `dump-arquitetura.json`)

- **Alvo de cadência** (`sm_target_state`): `queued → running → (paused) → replied | stopped | lost | completed | dead_letter`.
  Entrada: operador enfileira empresas na campanha (`enqueueBatchProspection`). `tick-cadence` faz `queued/running`
  avançar. **Nenhum código grava `replied`** (grep de `'replied'` em `src/` só acha gráficos) e não existe handoff
  — `RF-09 … [CONFIRMAR endpoint]` (`01-contexto-negocio/02-requisitos-funcionais.md:18`).
- **Toque** (`sm_touchpoint_status`): `queued → pending_approval → sent → delivered → read → replied`; ou `failed`,
  `opted_out`, `pending_provider` (canal social sem provedor), `dead_letter`.
- **Campanha**: `draft → active → paused → archived`; **Jornada**: `draft, active, paused, archived`;
  **Inscrição em jornada**: `active, waiting, completed, exited, goal_reached, failed`.
- **Evento recebido**: `received → processing → processed | error | ignored`.
- **Preset**: `aggressive | standard | enterprise | custom`. **Canais**: `whatsapp, email, sms, rcs, mms, linkedin, instagram` (LinkedIn/Instagram = stub).
- **Nicho de compliance**: `geral, saude, financeiro, juridico, apostas, suplementos, custom`.

Qualificação/score: `signal_score()` com decaimento no tempo (`signal_weights`), churn por contato
(`fn_calculate_churn_risk()`), sentimento da resposta (`src/lib/sentiment.ts`) — RF-29..32.

## 5. Perfis e permissões

`app_role`: `admin` (primeiro usuário do tenant; único que apaga dado pessoal — LGPD), `operator` (padrão;
SDR/gestor), `viewer` (leitura). RLS em todas as 36 tabelas, 82 policies (`AGENTS.md` §Banco;
`05-personas-e-jornadas.md`).

## 6. Integrações

| Direção | Sistema | O quê / meio | Status | Evidência |
|---|---|---|---|---|
| ENTRADA | **Promo Lux** | Lista empresas ICP (`GET public-api?resource=companies`), decisores (`oracle-search-decisors`), enriquecimento (`oracle-enrich-contact`) | [PARCIAL] **quebrado por contrato**: envia `Authorization: Bearer` e query `resource=`; o Lux exige `X-API-Key` e caminho `/public-api/companies` (`Promo_Lux_V2/supabase/functions/public-api/index.ts:272-282`); decisores enviam `company_id`, o Lux exige `company_name` + `departments` (`oracle-search-decisors/index.ts:66-68`) | `src/integrations/external/lux.server.ts:23-47` |
| ENTRADA | Lux (webhook) | Eventos assinados | [PARCIAL] Lux assina `X-Webhook-Signature` com `{event,data}`; aqui exige `x-signature` com `{event_type,payload}` | `src/routes/api/public/webhooks/lux.ts:5-8,22` |
| SAÍDA/ENTRADA | **SINGU** | Envio WhatsApp (`evolution-api`), SMS (`send-sms-campaign`), e-mail (`sequence-processor`), próxima melhor ação, playbook; recebe respostas e bounces | [PARCIAL] — funções existem no `Singu_V2/supabase/functions/`, mas **nenhum código preenche `entity_map.singu_id`**, então empresa vinda do Lux nunca tem contato SINGU para receber mensagem | `src/integrations/external/singu.server.ts`; grep `singu_id` sem escrita |
| SAÍDA | **Fator X** | Gera mensagem por agente de IA; avaliação (evals) | [PARCIAL] NÃO VERIFICADO em produção | `fatorx.server.ts`, `orchestrator.functions.ts:87-88` |
| SAÍDA | **Fuxico** | Cria link/pixel rastreado | [PARCIAL] só se configurado | `email-tracking.server.ts:38-42` |
| SAÍDA | **Promo Champions** | Handoff de "deal quente" | **[PLANEJADO]** — sem endpoint, sem código | `02-requisitos-funcionais.md:18` |
| SAÍDA | Webhook de alertas | Alertas operacionais assinados | [REAL] código | `alert-sweep.ts:167-174` |
| Externo | Unipile / PhantomBuster | LinkedIn/Instagram | [PARCIAL] stub, sem chaves → no-op | `src/integrations/social/types.ts:26-83` |
| Externo | Lovable OAuth | Login social | [REAL] | `src/integrations/lovable/index.ts` |

## 7. Linha do tempo no processo da empresa

Etapa: **prospecção ativa (SDR), antes do orçamento**.
1. **Entrada:** operador abre **Prospecção**, vê empresas ICP do Lux, enfileira um lote numa campanha (ou lead
   chega por formulário `/f/:slug` com double opt-in).
2. **Cadência:** a cada tick, para cada alvo: consentimento → intervalo por conta → orçamento do canal → Fator X
   escreve → (aprovação humana em `/approvals`) → SINGU envia → toque `sent`.
3. **Resposta:** SINGU avisa pelo webhook; se for "pare", opt-out imediato.
4. **Saída prevista:** lead respondeu e qualificou → handoff ao Champions (vendedor). **Não implementado.**
Desenho aprovado (D21): tudo isso passa a acontecer **dentro do Champions**, com envio pelo ZAPP V2.

## 8. Planejado e não feito / lacunas

- **D21 (porte para o Champions)**: decidido, execução no plano do Champions (CH-50..63) — status de execução NÃO VERIFICADO nesta análise.
- Handoff para o Champions (RF-09) sem endpoint.
- Sem cron para `tick-cadence` (o coração do 1:1).
- Contrato com o Lux quebrado (3 incompatibilidades); `singu_id` nunca preenchido.
- 3 migrations base64 não aplicadas → `fn_claim_cadence_batch`, trigger de transição de estado e 4 tabelas/9 funções não existem.
- Disclosure de IA na 1ª mensagem (regra 8): **sem implementação** (`AGENTS.md` regra 8).
- Tracking forjável; hooks de cron autenticados com a chave pública.
- Sem CI de lint/teste/typecheck; baseline vermelha.
- Conflito: envio planejado pelo **ZAPP V2**, mas o código envia pelo **SINGU** (que por sua vez usa Evolution direto) — ZA-01.

## 9. Equivalente no Bitrix24

**SPA 2010 "Comercial | SDR"** (funis 1290 Vendas Mensal SDR, 1310 Follow Up SDR, 1312 Listagem Empresas Prospecção — vazios):
"a função é do **Sales Machine dentro do Champions**" (`claude-planos-01-Promo_Champions_V2.1.md:227`, CH-90).
As 3 cadências de follow-up do SPA 1954 também vão para o Champions (plano 11 SI-08).

## 10. Fontes consultadas

- Repo `~/projetos/Sales_Machine_V1`: `AGENTS.md`, `01-contexto-negocio/01-visao-produto.md`, `02-requisitos-funcionais.md`,
  `05-personas-e-jornadas.md`, `04-glossario-dominio.md`, `docs/agentes/integracoes.md`, `banco.md`, `deploy-lovable.md`,
  `.contexto-compartilhado/dump-arquitetura.json`, `.contexto-compartilhado/pendencias-conhecidas.md`,
  `src/routes/**`, `src/integrations/external/*.server.ts`, `src/lib/orchestrator.functions.ts`.
- Repos vizinhos: `~/projetos/Promo_Lux_V2/supabase/functions/public-api/index.ts`, `oracle-search-decisors/index.ts`,
  `webhook-dispatcher/index.ts`; `~/projetos/Singu_V2/supabase/functions/` (existência de `evolution-api`, `send-sms-campaign`, `sequence-processor`, `next-best-action`, `playbook-generator`, `enrich-contacts`).
- Acervo: `~/Acervo-IA/sistemas/sales-machine/LEIAME.md`; planos `claude-planos-00-README.md:248`,
  `claude-planos-01-Promo_Champions_V2.1.md:159,227`, `claude-planos-16-Sistemas_na_VPS.md:87,124-129,149`,
  `claude-planos-17-Revisao_exaustiva_v4.md:91` (pasta `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/`).
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Sales Machine\` — só `LEIA-ME.txt`; pastas 01/02/03 vazias.
