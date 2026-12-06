# Dossiê — Promo Supply V2 (compras, cotação, pedido de compra, acompanhamento)

> Levantamento **somente leitura** em 2026-12-06. Repositório lido em `main` @ `a4327cb7` (2026-12-06, PR #858) e o
> retrato do banco de produção na branch automática `origin/contexto` (`docs/contexto/**`, lida com `git show`, sem
> fetch). Nenhum SQL, MCP de banco, branch ou push. Contagens vêm do snapshot `docs/contexto/supabase/stats.md` e das
> migrations/auditorias que citam medição em produção — são **aproximadas**.
>
> Legenda: **[REAL]** funciona e tem uso/dado em produção · **[PARCIAL]** código existe mas falta dado, configuração ou
> ligação · **[PLANEJADO]** só em plano/decisão · **NÃO VERIFICADO** = sem prova nesta leitura.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Supply V2 | `AGENTS.md` |
| Para quem | Departamento de Compras | servidor `40 - SISTEMAS\Promo Supply\LEIA-ME.txt` |
| Repositório | `~/projetos/Promo_Supply_V2` (GitHub `adm01-debug/Promo_Supply_V2`, **público**) | `AGENTS.md`, `docs/agentes/deploy.md` |
| Supabase oficial | `lmypcdfsrgfftzhxawao` | `supabase/config.toml:1` |
| URL | `promo-supply-v2.vercel.app` (Vercel, time `juca1`); domínio `promosupply.com.br` **NÃO VERIFICADO** | `docs/agentes/deploy.md` |
| Pilha | Vite + React + TS + shadcn + TanStack Query; Supabase (Postgres + RLS + Edge Functions Deno) | `package.json` |
| Tamanho | 145 tabelas, 42 edge functions, 441 migrations, 28 cron jobs | `origin/contexto:docs/contexto/supabase/README.md`, `cron.md` |
| Multiempresa | por `tenant_id` (1 tenant em produção) | stats.md; migration `20261203050000_*` |
| Uso real | ~300 solicitações (284 vindas do Champions, presas em triagem), ~60 cotações, ~30 pedidos de compra, 3 pagamentos; **última cotação e último pedido em 06/08/2026**; ~220 pedidos XBZ sincronizados | `docs/pendencias/auditoria-consolidada-2026-12-05.md` item 3; stats.md |

Origem: conversa "Sistema de compras baseado no painel financeiro" (19/06/2026), que usou a tabela
`vendas.ordens_compra` + função `fn_update_oc_v2` do Painel Financeiro da VPS como referência (acervo
`~/Acervo-IA/sistemas/promo-finance/LEIAME.md`; plano 03 SU-37). Material de processo anterior (nov/2025) no
servidor: 5 processos BPMN para o Heflo (ver §7).

---

## 2. Papel e fronteiras

**Papel aprovado** (plano `claude-planos-03-Promo_Supply_V2.md`, "Papel"; memória `Ti01/areas/ecossistema-sistemas.md`):
receber a necessidade de compra do pedido formalizado no Champions (ou da OS fechada no Design, para material
fabricado/personalizado), cotar com fornecedores, escolher, gerar a **ordem de compra**, **acompanhar a produção** no
fornecedor até a coleta, homologar fornecedor, e **pedir pagamento ao Finance**.

**Não é dele** (decisões do dono): **não paga** (D1 — quem paga é o Finance); **não cota frete** (D2 — Loggi/Lalamove);
**não confere o material recebido** (é o Estoki); **não é mestre de fornecedor** (D34 — mestre é o SINGU) nem de
produto (D34 — mestre é o Promo Gifts).

**Como está hoje:** o Supply tem tela **/pagamentos**, tabela `pagamentos` e trigger que cria pagamento na entrega
(`auto_create_pagamento_on_delivery`) — ou seja, ele mesmo controla pagamento, em choque com D1. Tem tela
**/recebimento** e **/estoque** próprias, em choque com o papel do Estoki. Cadastro de fornecedores próprio
(`fornecedores`, ~10 linhas), sem ponte com o SINGU.

---

## 3. Funcionalidades exaustivas

### 3.1 Rotas (55 URLs) — `src/routes/AppRoutes.tsx` (inventário `inventario/estado/rotas.json`)

Grupos de papel (`src/routes/papeisPorRota.ts:16-21`): `ROLES_ORDEM` = admin, coordinator, buyer, finance ·
`ROLES_FINANCEIRO` = admin, coordinator, finance, buyer · `ROLES_APROVACAO` = admin, coordinator, finance ·
`ROLES_ADMIN` = admin.

| Rota | Função | Papel |
|---|---|---|
| `/` | redireciona para `/compras` | login |
| `/auth` | login (senha; passkey desligada fail-closed) | público |
| `/compras` | painel de compras | login |
| `/solicitacoes` | solicitações de compra (Kanban/lista) | login |
| `/aprovacoes` | fila de aprovação (alçada) | ROLES_APROVACAO |
| `/cotacao`, `/cotacao/:id` | cotação com fornecedores, comparação, seleção | ROLES_ORDEM |
| `/gerar-ordem` | gerar ordem de compra (pedido) a partir da cotação | ROLES_ORDEM |
| `/pedidos` | pedidos de compra | ROLES_ORDEM |
| `/kanban` | Kanban de pedidos | login |
| `/acompanhamento` | Kanban de acompanhamento (cotação → entregue) | ROLES_ORDEM |
| `/pagamentos` | pagamentos a fornecedor | ROLES_FINANCEIRO |
| `/recebimento` | conferência de recebimento | login |
| `/devolucoes` | devoluções a fornecedor | login |
| `/estoque` | estoque | login |
| `/fornecedores` | cadastro de fornecedores | ROLES_ORDEM |
| `/qualificacao-fornecedores` | homologação/qualificação | login |
| `/supplier-performance` | desempenho de fornecedor (SLA) | ROLES_ORDEM |
| `/buyer-performance` | desempenho do comprador | login |
| `/portal-fornecedor` | portal do fornecedor | supplier, admin |
| `/catalogo-produtos`, `/catalogo-spot`, `/catalogo-xbz` | catálogos (próprio, SPOT, XBZ) | login |
| `/recompra-inteligente` | sugestão de recompra | login |
| `/negociacao-ia` | negociação assistida por IA | login |
| `/sourcing`, `/sourcing/novo`, `/sourcing/:id`, `/sourcing/:id/auction` | eventos de sourcing / leilão reverso | login |
| `/licitacoes` | licitações | login |
| `/contratos` | contratos com fornecedor | login |
| `/orcamentos` | orçamento por centro de custo | login |
| `/configuracoes-centro-custo` | centros de custo e gestores | login |
| `/historico-compras` | histórico | login |
| `/documentos-fiscais` | NF de fornecedor (leitura por IA) | login |
| `/relatorios`, `/relatorios/negociacoes` | relatórios | ROLES_ORDEM |
| `/dashboard-executivo` | painel executivo | ROLES_ORDEM |
| `/auditoria`, `/compliance`, `/seguranca` | auditoria, conformidade RLS, segurança | admin (auditoria) / login |
| `/admin/dependency-health`, `/admin/docs`, `/admin/erp`, `/admin/fiscal`, `/admin/health`, `/admin/health/alerts/:id`, `/admin/punchout`, `/admin/sourcing-pipeline`, `/admin/sso`, `/admin/storage-migration`, `/admin/telemetria`, `/admin/workflows` | administração técnica | admin |
| `/__dev/xbz-network-panel` | painel de rede XBZ (dev) | dev |
| `*` | 404 | — |

### 3.2 Funcionalidades de negócio — estado real

| Função | Estado | O que existe | Evidência |
|---|---|---|---|
| **Entrada da necessidade de compra** | [PARCIAL] | `receive-os-sync` recebe OS fechada do Design (`integration-dispatcher`) **ou** pedido aprovado do Champions (`supply-dispatcher`), HMAC, cria `solicitacoes` com `tipo='material'`, `status='pendente'`, `prioridade='alta'`, `external_ref=os_id`, idempotente por `os:<id>`. **284 solicitações do Champions chegaram sem valor/data/solicitante e ficaram presas**; migration de 03/12 as marcou para triagem (`triagem_motivo='pedido_externo_sem_valor'`) | `supabase/functions/receive-os-sync/index.ts:9,156-157,192`; `mapping.ts:15,210`; `supabase/migrations/20261203050000_triagem_pedidos_champions_sem_valor.sql:1-25` |
| Risco de duplicidade | [PARCIAL] | Champions usa id do item, Design usa id da OS como chave → o mesmo item pode virar duas solicitações | `mapping.ts:15`; plano 03 SU-01 (idempotência por order_item) |
| **Solicitação + alçada** | [PARCIAL] | máquina de estados; auto-aprovação de baixo valor no INSERT (legado: sem regra e sem centro de custo aprova até R$ 1.000); desde 05/12, informar valor na triagem decide no banco (abaixo do piso → aprovada; acima → `em_cotacao` com workflow aberto). **`approval_rules` = 0** em produção → alçada real inexistente | `src/features/solicitacoes/hooks/useSolicitacoes.ts`; migration `20261205030000_triagem_informar_valor_recalcula_alcada.sql:1-30`; auditoria 05/12 item 2 |
| Trava de orçamento | [PARCIAL] | só na tela (urgente passa, centro sem orçamento passa, erro da RPC passa); gatilhos do banco só contabilizam | auditoria 05/12 item 4; `useSolicitacoes.ts:218-232` |
| **Cotação a fornecedores** | [PARCIAL] | `/cotacao` registra cotações, compara, calcula score (`calculate_cotacao_scores`), seleção corrigida (`Cotacao.tsx:111` chama `selectCotacao`); follow-up automático por cron (`check-cotacao-followup`) — **e-mail não sai** (sem `RESEND_API_KEY`), só aviso no app; ~60 cotações, última em 06/08 | `docs/pendencias/_indice.md` fio-1; auditoria 05/12 item 15 |
| SLA de cotação 8 h úteis | [PLANEJADO] | RN-16 | plano 03 |
| **Ordem / pedido de compra** | [PARCIAL] | `/gerar-ordem` cria `pedidos` + `pedido_itens` a partir da cotação; guarda `guard_pedido_exige_solicitacao_aprovada`; bug de fornecedor errado corrigido (PR #297); ~30 pedidos, 7 itens | `_indice.md` item `oc-fornecedor-errado`; stats.md |
| Envio do pedido ao fornecedor (e-mail/WhatsApp/ZAPP) | [PLANEJADO] | SU-09/18 — hoje é manual fora do sistema | plano 03 |
| Grupos Pronta Entrega Liso / Fabricado Liso / Fabricado Personalizado; tiragem +2% | [PARCIAL] | `tipo_produto` no código: `pe_liso`, `fabricacao_liso`, `fabricacao_personalizado`, `produto`, `servico`, `material`; enum do banco `tipo_produto_enum` = importado/fabricado/personalizado; regra +2% (RN-13) não implementada | `src/pages/acompanhamento/AcompanhamentoHelpers.ts`; plano 03 SU-02 |
| **Acompanhamento de produção no fornecedor** | [PARCIAL] | Kanban `/acompanhamento` com colunas AGUARDANDO_COTACAO → … → ENTREGUE; `pedido_itens.status_producao` (`pendente`, `primeira_peca`, `em_producao`, `personalizando`, `concluido`); faixa de prazo `SLAStatus` (atrasado/crítico/atenção/no prazo/entregue + sem prazo); alerta usa a data de necessidade do pedido (PR #858) | `AcompanhamentoHelpers.ts:52-70,136`; `Acompanhamento.tsx:144-146,313`; commit `a4327cb7` |
| Peça piloto, ficha técnica, prova de gravação, amostra de tecido | [PLANEJADO] | SU-24/25/26 — só o status `primeira_peca` existe | plano 03 |
| Gravação terceirizada como solicitação filha | [PLANEJADO] | SU-03 | plano 03 |
| **Prazo e recebimento previsto** | [PARCIAL] | `pedidos.data_previsao`, `data_entrega`, `data_necessidade`; RPC `get_compras_sla_metrics` calcula atraso médio e % no prazo | `_indice.md` item `fake-dash-sla` (PR #298) |
| Prioridade Programado/Urgente/Diário | [PLANEJADO] | SU-32 | plano 03 |
| **Pagamento a fornecedor** | [PARCIAL, contra D1] | `/pagamentos`, tabela `pagamentos` (3 linhas) com status próprio; trigger `auto_create_pagamento_on_delivery` cria pagamento quando o pedido vira `entregue`; nenhum evento vai ao Finance | migrations `20260315150651_*`, `20260619150136_*`; `process-outbox` sem alvo Finance |
| Pedir pagamento ao Finance com three-way match | [PLANEJADO] | SU-27; pagamento em partes com gatilho (SU-23; sinal até 50%, RN-21) | plano 03 |
| **Recebimento** | [PARCIAL, contra papel do Estoki] | `/recebimento` com checklist (`receiving_checklists` 0 linhas); devolução com crédito/reposição (`devolucoes` 3, `creditos_fornecedor` 0) | `src/hooks/useDevolucoes.ts`; stats.md |
| Recebimento vindo do Estoki | [PLANEJADO] | SU-30 | plano 03 |
| Coleta no fornecedor (Loggi/Lalamove) | [PLANEJADO] | SU-29 `compra.coleta_autorizada` ao Loggi (XBZ = depósito Cambuci) | plano 03 |
| Homologação de fornecedor | [PARCIAL] | `/qualificacao-fornecedores`, `supplier_qualification_scores` (~10), risco por IA (`ai-supplier-risk`); checklist do plano (Receita, Escavador, financeira, Street View, Google, Reclame Aqui, motoboy) e homologação provisória teto R$ 5.000 (D37/SU-38) **não** implementados | plano 03 SU-14/38 |
| **XBZ** | [REAL, parado] | `xbz-sync-pedidos` (cron 30 min) sincroniza pedidos e **detecta pagamento** (PENDENTE→PAGO); ~220 pedidos; **parado desde 04/12 15:57 UTC** (21 falhas "XBZ sem resposta"); edge `xbz-api-fetch` publicada à mão, sem código no repo | `xbz-sync-pedidos/index.ts:2-5,101-107`; auditoria 05/12 itens 1 e 10 |
| **SPOT (Stricker)** | [PARCIAL] | `spot-api` (API oficial, cron 30 min de pedidos) e `spot-proxy` (login-robô no portal — risco de bloqueio); `spot_pedidos` 0 linhas; criação de pedido via API pela metade | auditoria 05/12 item 6 e "Integrações de fornecedor" |
| Asia Import, Só Marcas | [PLANEJADO] | só documentação no servidor (`03 - APIs e Integrações`) | servidor |
| PunchOut (catálogo do fornecedor) | [PARCIAL] | `punchout-setup/receive/encrypt`; "Testar Setup" sem handshake cXML real | auditoria 05/12 item 7 |
| ERP genérico | [PARCIAL] | `erp-sync` faz pull REST real desde PR #769 (antes 501); nenhum ERP configurado | auditoria 05/12 "Fechados" |
| NF de fornecedor | [PARCIAL] | `process-invoice-idp` lê PDF/imagem por IA (OpenRouter Gemini); `fiscal-orchestrator` com retry SEFAZ; `fiscal_documents` ~20 | `_indice.md` itens `fake-invoice`, `edge-fiscal` |
| Contratos, assinatura digital | [PARCIAL] | contratos (5); assinatura persistida desde PR #768 | auditoria 05/12 |
| Sourcing/leilão, licitações, negociação IA, recompra | [PARCIAL] | telas e edges de IA; várias mostram números fixos ("fachadas") | auditoria 05/12 "Dados inventados na tela" |

### 3.3 Edge functions — todas (42), uma linha cada

Fonte: `supabase/functions/*/index.ts` (primeiro comentário).

**Entrada do ecossistema**
- `receive-os-sync` — recebe OS fechada do Design ou pedido aprovado do Champions e cria solicitação de compra.
- `process-solicitacao-neural` — IA lê texto livre e preenche campos da solicitação.

**Fluxo de compra e aprovação**
- `workflow-engine` — motor do fluxo de aprovação (resolve tenant pelo banco).
- `check-approval-escalations` — escala aprovação parada (cron).
- `escalate-solicitacao` — escala uma solicitação manualmente.
- `check-cotacao-followup` — cobra fornecedor que não respondeu cotação (cron).
- `cotacao-followup-request` — dispara follow-up de cotação.
- `check-sla-alerts` — alertas de SLA de entrega (cron).
- `check-expiry-alerts` — alertas de vencimento (documentos e contratos).
- `generate-contract-pdf` — PDF de contrato.

**Fornecedores e catálogos**
- `xbz-proxy` — proxy seguro para a API XBZ.
- `xbz-sync-pedidos` — sincroniza pedidos XBZ e detecta pagamento (cron 30 min).
- `spot-api` — API oficial SPOT/Stricker (pedidos, cron 30 min).
- `spot-proxy` — acesso ao portal SPOT (login-robô, circuit breaker).
- `punchout-setup` / `punchout-receive` / `punchout-encrypt` — PunchOut cXML.
- `external-db-bridge` — ponte de leitura do catálogo PIM externo (faltam `EXTERNAL_DB_URL/KEY` em produção — NÃO VERIFICADO).
- `erp-sync` — sincronização com ERP via REST.
- `erp-credential-encrypt` — cifra credenciais do ERP.

**IA**
- `ai-demand-prediction` — previsão de demanda (fallback por regra).
- `ai-negotiation` — sugestões de negociação.
- `ai-supplier-risk` — risco do fornecedor.
- `ai-supplier-suggestion` — sugere fornecedores.
- `guided-buying-ai` — compra guiada por IA (catálogo do tenant).

**Fiscal**
- `fiscal-orchestrator` — orquestra validação SEFAZ com retry.
- `process-invoice-idp` — extrai dados de NF de fornecedor por IA.

**Saída / notificação**
- `process-outbox` — worker do outbox (alvos `bitrix`, `inter`, `whatsapp`, `erp`; **nada** para Champions/Finance/Loggi/Estoki; outbox vazia).
- `alert-dispatcher` — despacha alertas (cron 1 min).
- `send-push-notification` — Web Push.
- `weekly-report` / `weekly-summary-report` — relatórios semanais de compras.

**Segurança, saúde, administração**
- `webauthn-register` / `webauthn-authenticate` — passkey (login desligado, fail-closed).
- `scim-v2` — provisionamento SCIM 2.0.
- `run-audit` — auditoria RLS (admin).
- `system-simulation` — simulação do sistema (admin).
- `telemetry` — telemetria do front.
- `health-dashboard`, `dependency-health` — saúde.
- `maintain-partitions` — manutenção de partições (inativa por decisão).
- `migrate-storage-paths` — migra caminhos antigos de arquivos.

Fora do repositório: `xbz-api-fetch` publicada à mão em produção (auditoria 05/12 item 10).

### 3.4 Tabelas principais (de 145) e volume

| Assunto | Tabelas (linhas aprox.) |
|---|---|
| Solicitação | `solicitacoes` (~300), `approval_workflows` (~290 no snapshot; auditoria 05/12 diz 0 — divergência, ver §8), `approval_steps`, `approval_rules` (0) |
| Cotação | `cotacoes` (~60) |
| Pedido de compra | `pedidos` (~30), `pedido_itens` (7) |
| Pagamento | `pagamentos` (3) |
| Recebimento/devolução | `receiving_checklists` (0), `devolucoes` (3), `creditos_fornecedor` (0) |
| Fornecedor | `fornecedores` (~10), `supplier_qualification_scores` (~10), `produtos` (~10), `produto_fornecedores` (0) |
| Integração | `xbz_pedidos` (~220), `spot_pedidos` (0), `webhook_events` (~280), `integration_outbox` (0) |
| Fiscal/contrato | `fiscal_documents` (~20), `contracts` (5) |
| Pessoas | `profiles` (~10), `tenants` (1), `user_roles` (0 no snapshot) |

---

## 4. Ciclo de vida e estados (todos os enums/status)

Fonte: `origin/contexto:docs/contexto/regras/07-REGRAS-DE-NEGOCIO.md` + transições no código. "livre" = texto sem CHECK.

### 4.1 Solicitação de compra (`solicitacoes.status`)
Valores: `pendente`, `em_cotacao`, `aprovada`, `rejeitada`, `em_andamento`, `concluida`, `cancelada`.
Transições (`src/features/solicitacoes/hooks/useSolicitacoes.ts`, `VALID_SOLICITACAO_TRANSITIONS`; validadas também
no banco por `validate_solicitacao_status_transition`):
- `pendente` → `em_cotacao` | `aprovada` | `rejeitada` | `cancelada`
- `em_cotacao` → `aprovada` | `rejeitada` | `cancelada`
- `aprovada` → `em_andamento` | `cancelada`
- `em_andamento` → `concluida` | `cancelada`
- `rejeitada` → `pendente`
Gatilhos automáticos: `auto_transition_solicitacao_on_cotacao_approval`, `…_on_pedido_created`, `…_on_pedido_delivery`,
`…_on_workflow_approved`; `auto_approve_low_value_solicitacao`; `guard_solicitacao_exige_orcamento`.
Marca de triagem: `triagem_motivo = 'pedido_externo_sem_valor'` (migration `20261203050000_*`).

### 4.2 Cotação (`cotacoes.status`)
`pendente`, `analisando`, `aprovada`, `rejeitada`, `expirada`.

### 4.3 Pedido de compra (`pedidos.status`)
Valores: `pendente`, `aprovado`, `enviado`, `em_transito`, `parcial`, `entregue`, `cancelado` (+ `concluido` no mapa
do código). Transições (`src/lib/statusTransitionsBanco.ts:29`, `TRANSICOES_PEDIDO_BANCO`; trigger
`validate_pedido_status_transition`):
- `pendente` → `aprovado` | `cancelado`
- `aprovado` → `enviado` | `em_transito` | `cancelado`
- `enviado` → `em_transito` | `entregue` | `cancelado`
- `em_transito` → `entregue` | `parcial` | `cancelado`
- `entregue` → `parcial`
- `parcial` → `entregue` | `cancelado`
- `cancelado`, `concluido` → (fim)
`entregue` dispara `auto_create_pagamento_on_delivery` e `auto_transition_solicitacao_on_pedido_delivery`.

### 4.4 Kanban de acompanhamento (tela) × status do banco
Colunas (`AcompanhamentoHelpers.ts:52-70,136`): `AGUARDANDO_COTACAO`, `EM_COTACAO`, `FORNECEDOR_SELECIONADO`,
`PEDIDO_GERADO`, `AGUARDANDO_PAGAMENTO`, `PAGO`, `EM_TRANSITO`, `PARCIAL`, `ENTREGUE`, `CANCELADO`.
Mapeamento para `pedidos.status` (`src/features/pedidos/statusTransitions.ts`): FORNECEDOR_SELECIONADO e PEDIDO_GERADO →
`pendente`; AGUARDANDO_PAGAMENTO → `aprovado`; **PAGO → `enviado`**; EM_TRANSITO → `em_transito`; ENTREGUE →
`entregue`. ENTREGUE e PARCIAL são só leitura no Kanban (conferência na tela Recebimento). **Pagamento é inferido do
status do pedido**, não vem do Finance.

### 4.5 Produção no fornecedor (`pedido_itens.status_producao`, enum `status_producao_enum`)
`pendente` → `primeira_peca` → `em_producao` → `personalizando` → `concluido`.

### 4.6 Prazo
`SLAStatus`: `no_prazo`, `atencao`, `critico`, `atrasado`, `entregue`; `SaudeDoPrazoStatus` acrescenta `sem_prazo`.
Plano: faixas Prazo Normal / Risco de Atraso / Atrasada (SU-19).

### 4.7 Pagamento (`pagamentos.status`)
`pendente`, `agendado`, `aprovado`, `parcial`, `pago`, `atrasado`, `cancelado` (trigger
`validate_pagamento_status_transition`; `trigger_update_saldo_on_pagamento`).

### 4.8 Aprovação
| Tabela | Valores |
|---|---|
| `approval_workflows.status` | `pending`, `approved`, `rejected`, `escalated`, `cancelled` |
| `approval_steps.status` | `pending`, `approved`, `rejected`, `skipped` |
| UI `StatusEtapaAprovacao` | `concluida`, `atual`, `pendente`, `rejeitada`, `pulada` |

### 4.9 Fornecedor, devolução, demais
| Tabela | Valores | Default |
|---|---|---|
| `fornecedores.status` | `ativo`, `inativo`, `bloqueado`, `pendente` | — |
| `devolucoes.status` | livre; fluxo no código: `rascunho` → `solicitada` → `aprovada`/`rejeitada` → `em_transito` → `recebida_fornecedor` → `credito_emitido`/`reposicao_enviada` → `concluida`; `cancelada` (`src/hooks/useDevolucoes.ts`) | `rascunho` |
| `creditos_fornecedor.status` | livre | `ativo` |
| `spot_pedidos.status` | livre | `'Submetida'` |
| `xbz_pedidos` | campos de status livres (`id_lote_debito_status`, `status_logistico`, `pago` booleano) | — |
| `contracts.status` | livre | `draft` |
| `integration_outbox.status` | `pending`, `retrying`, `delivered`, `dead` | — |
| `webhook_events.status` | `processing`, `processed`, `failed` | — |
| enum `tipo_produto_enum` | `importado`, `fabricado`, `personalizado` | — |
| `sourcing_*`, `workflow_*`, `licitacoes` | vários (ver 07-REGRAS) | — |

---

## 5. Perfis / papéis

Enum `app_role`: `admin`, `coordinator`, `buyer`, `finance`, `viewer`, `supplier`.

| Papel | O que faz | Evidência |
|---|---|---|
| `admin` | tudo, inclusive rotas `/admin/*` e auditoria | `papeisPorRota.ts:21` |
| `coordinator` (coordenador de compras) | cotação, pedido, aprovação, etapas de aprovação | `papeisPorRota.ts:16-19`; migration `20261205030000` (policy de `approval_steps`) |
| `buyer` (comprador) | cotação, pedido, pagamentos (tela), triagem; **não** aprova | `papeisPorRota.ts:16-17` |
| `finance` | vê pedidos/pagamentos e **aprova** | `papeisPorRota.ts:16-19` |
| `viewer` | leitura | enum |
| `supplier` | portal do fornecedor | `/portal-fornecedor` |

Achados de acesso (auditoria 05/12): policy ALL em `approval_workflows` sem checar papel (qualquer membro edita o
processo de aprovação, item 8); `permissions`/`role_permissions` estavam vazias até PR #296; MFA com 0 fatores; anônimo
consegue travar conta por e-mail (item 9); CORS `*` em produção (item 5).

---

## 6. Integrações (entrada e saída)

| Parceiro | Direção | Como | Estado | Evidência |
|---|---|---|---|---|
| **Promo Champions** | entra | `supply-dispatcher` → `receive-os-sync` (HMAC, `PROMO_CHAMPIONS_WEBHOOK_SECRET`) | [PARCIAL] — 284 chegaram sem valor e ficaram em triagem; D12 manda **pausar** `supply-dispatch-1min` do Champions | `receive-os-sync/index.ts:157`; migration `20261203050000_*`; plano 03 D12 |
| Promo Champions | sai | status da compra de volta (SU-05), `compra.criada` (SU-40) | [PLANEJADO] | plano 03 |
| **Promo Design** | entra | `integration-dispatcher` → `receive-os-sync` (OS fechada; `PROMO_DESIGN_WEBHOOK_SECRET`) | [PARCIAL] — NÃO VERIFICADO se o dispatcher do Design está ligado em produção | `receive-os-sync/index.ts:156` |
| Promo Design | entra | arquivo final da OS (SU-22) | [PLANEJADO] | plano 03 |
| **Promo Finance** | sai | `pagamento.solicitado` com three-way match (SU-27) | [PLANEJADO] — hoje o Supply cria `pagamentos` sozinho | plano 03; `process-outbox` sem alvo |
| Promo Finance | entra | `pagamento.efetuado` | [PLANEJADO] | plano 02 FI-14 |
| **Loggi Flow / Lalamove** | sai | `compra.coleta_autorizada` (SU-29) | [PLANEJADO] | plano 03 |
| **Estoki** | entra | recebimento conferido (SU-30) | [PLANEJADO] — hoje recebimento é tela própria | plano 03 |
| SINGU (mestre de fornecedor, D34) | entra | — | [PLANEJADO] | plano 03 |
| Promo Gifts / PIM (mestre de produto) | entra | `external-db-bridge` (leitura do catálogo); backfill `pim_product_id` 0% | [PARCIAL] | auditoria 05/12 "Ponte PIM" |
| **XBZ** | ida e volta | API `api.minhaxbz.com.br:5001`, credencial cifrada no banco | [REAL, parado desde 04/12] | `docs/agentes/servicos-externos.md`; auditoria 05/12 item 1 |
| **SPOT / Stricker** | ida e volta | `ws.spotgifts.com.br/api/v1` + portal | [PARCIAL] | `servicos-externos.md` |
| Asia Import, Só Marcas | — | documentação no servidor | [PLANEJADO] | servidor `03 - APIs e Integrações` |
| ZAPP (WhatsApp) | sai | envio de pedido ao fornecedor (SU-09/18) | [PLANEJADO] | plano 03 |
| Bitrix24 | sai | alvo `bitrix` no outbox | declarado, nunca implementado | `servicos-externos.md` |
| Banco Inter | sai | alvo `inter` no outbox | sem produtor | `process-outbox` |
| SEFAZ | entra | `fiscal-orchestrator` | [PARCIAL] | `_indice.md` `edge-fiscal` |
| OpenRouter (IA), Resend (e-mail), Slack | sai | IA real; **Resend sem chave** | [PARCIAL] | auditoria 05/12 item 15 |
| ERP genérico, PunchOut, SCIM | ida e volta | — | [PARCIAL] | §3.2 |

Resumo: **o Supply recebe, mas não avisa ninguém.** `integration_outbox` está vazia e o worker
(`outbox-worker-1min`, roda a cada 15 min) não tem produtor nem destino no ecossistema
(`docs/pendencias/job-outbox-worker.md`; `_indice.md` item `job-outbox-worker`).

---

## 7. Linha do tempo no processo

```
Champions: pedido aprovado/formalizado ──supply-dispatcher──┐
Design: OS fechada (material fabricado/personalizado) ──────┤ (para fabricado, a OS fecha ANTES da compra)
                                                            ▼
SUPPLY (1) solicitação de compra (pendente)                  [PARCIAL — 284 presas em triagem sem valor]
       (2) alçada: baixo valor auto-aprova; acima → workflow [PARCIAL — 0 regras]
       (3) cotação a fornecedores (pronta-entrega liso / fabricado liso / gravação / fabricado personalizado)
                                                             [PARCIAL — última em 06/08]
       (4) fornecedor selecionado → ordem de compra (pedidos) [PARCIAL]
       (5) pedido enviado ao fornecedor (e-mail/WhatsApp)     [manual — PLANEJADO via ZAPP]
       (6) pagamento: pede ao FINANCE ──pagamento.solicitado──► FINANCE autoriza e paga  [PLANEJADO]
             hoje: coluna AGUARDANDO_PAGAMENTO/PAGO do Kanban + tabela pagamentos própria
       (7) acompanhamento de produção: 1ª peça → produção → personalização → concluído  [PARCIAL]
             fabricado: 50% na encomenda, 50% antes da coleta (processo do servidor)
       (8) coleta: ──compra.coleta_autorizada──► LOGGI/LALAMOVE                         [PLANEJADO]
       (9) recebimento: ◄──recebimento conferido── ESTOKI                               [PLANEJADO]
             hoje: tela /recebimento própria; "entregue" cria pagamento automático
      (10) devolução/reposição ao fornecedor (XBZ: ticket + crédito)                    [PARCIAL]
       ──status da compra──► CHAMPIONS                                                  [PLANEJADO]
```

**Como Compras trabalha hoje (material do servidor, fora do sistema):**
- `01 - Ideias e Requisitos\Processo - Compras\DOCUMENTACAO_PROCESSOS_COMPRAS.md` (06/11/2025, 5 processos BPMN para o
  Heflo): (1) Compra de produtos do pedido — pedido chega pelos grupos de WhatsApp de Compras; importado (XBZ e Asia
  Import por e-mail, SPOT pelo site; secundárias por WhatsApp/ligação) → cotação → disponibilidade → "acionar Gestão
  para pagamento" → comprovante por e-mail e no grupo Bitrix → transporte; fabricado → 50% de sinal → acompanhar
  fabricação → 50% restantes → pedir coleta à Logística (exceção RD Bonés, controle mensal). (2) Gravação: cotar por
  WhatsApp, escolher gravadora pela matriz de serviços (Artstilo, Polo, Makestamp, JP, LK; secundárias 25 Gravações,
  LTP, Marques, Personalize), arte de fechamento, OS por e-mail, **aprovar 1ª peça**, autorizar o restante, cobrar
  prazo, avisar Triagem (SP) e Logística. (3) Reposição sem gravação (XBZ: ticket e crédito para compra futura).
  (4) Problemas com produto gravado (retrabalho). (5) Cronograma diário do Manuseio SP.
- `01 - …\Departamento - Compras\00 - …Coordenação\Pipeline - Compras - Coordenador.xlsx` — etapas: 1 Solicitações de
  compra (todos os pedidos de todos os vendedores) → 2 Pedidos validados → 3 Ajuste do pedido (itens comprados a mais,
  % de perda) → 4–7 Em negociação (Pronta-Entrega Liso / Fabricado Liso / Gravação / Fabricado Personalizado) → 4.1
  Fechamento de arquivo (pipeline Artes) → 8/9 Fornecedor de produto/serviço selecionado (valores e forma de pagamento)
  → 6.1 Compra realizada → 6.2 Pagamento realizado → 6.3 Comprovante enviado → 6.4 Fornecedor confirmou (pedido em
  produção) → 10.x Acompanhar (importadoras PE liso / fabricantes liso / fabricantes personalizado / gravação
  terceirizada) → 6.5–6.9 Coleta, cotação de frete, transportadora, coleta agendada, em transporte (pipeline
  Logística) → 6.10 Material recebido — Expedição → 11 Pendências (com banco de motivos).
- `…\01 - …Analista 01\Pipeline - Compras - Analista 01.xlsx` — Compra autorizada → Compra realizada → Solicitação
  de pagamento → Pagamento realizado → Comprovante enviado → Pendências → Aprovar fechamento → Fechamento aprovado /
  correções → Enviar OS → OS enviada → Confirmar recebimento da OS → Pedido em produção → Aguardando produção →
  Produção finalizada → Solicitar coleta.
- `02 - Planos e Análises\WorkFlow - Compras.xlsx` — cartões do coordenador: 1ª peça aprovada (fabricante/gravação),
  aguardando aprovação de 1ª peça (cliente/fabricante/gravação), aguardando liberação para coleta, **aguardando
  pagamento — Financeiro**, aguardando produção, aguardando transporte interno/externo, OS enviada, estoque aguardando
  gravação/manuseio/triagem, expedição; cartões do analista: material finalizado aguardando coleta
  externa/interna, monitorar motorista de aplicativo.

Essas etapas (1ª peça do cliente, OS enviada/confirmada, liberação para coleta, % de perda) **não existem** como estado
no Supply V2 — o Kanban só tem cotação → pagamento → trânsito → entregue.

---

## 8. Planejado e não feito; conflitos

### 8.1 Planejado (plano `claude-planos-03-Promo_Supply_V2.md`, SU-01..50) e não feito
SU-01 idempotência por item do pedido; SU-02 grupos e tiragem +2%; SU-03 gravação como solicitação filha; SU-05 status
de volta ao Champions; SU-09/18 envio pelo ZAPP; SU-14 checklist de homologação; SU-17 XBZ/SPOT completos; SU-19 faixas
de prazo; SU-21 cancelamento; SU-22 arquivo final da OS; SU-23 pagamento em partes; SU-24/25/26 ficha técnica, amostra,
prova de gravação, peça piloto, rito da OS de gravação; SU-27 pedido de pagamento ao Finance (three-way match); SU-28
momento de abrir o acompanhamento; SU-29 coleta ao Loggi; SU-30 recebimento do Estoki; SU-32 prioridades; SU-38
homologação provisória R$ 5.000 (D37); SU-40 `compra.criada`; SU-41 compras internas; SU-42 OCF. Regras RN-13 (perda
2% na gravadora), RN-16 (cotação em 8 h úteis), RN-21 (sinal até 50%).

### 8.2 Conflitos e riscos
1. **Supply paga (contra D1).** Tabela `pagamentos`, tela `/pagamentos`, trigger na entrega; e o Finance tem
   `pedidos_compra` próprio. Os dois módulos atravessam a fronteira um do outro.
2. **Recebimento duplicado com o Estoki** (`/recebimento`, `/estoque` no Supply).
3. **Fornecedor duplicado** com o SINGU (D34) e produto com o Gifts (D34); ponte PIM com 0% de vínculo.
4. **Fila parada:** 284 solicitações do Champions sem valor em triagem; nenhum pedido/cotação desde 06/08 — o
   departamento continua operando por WhatsApp/planilha/Bitrix.
5. **Alçada vazia:** `approval_rules` = 0; o legado "sem regra = aprova até R$ 1.000" ainda vale no INSERT. Snapshot do
   contexto fala em ~290 `approval_workflows`, a auditoria de 05/12 diz 0 — divergência NÃO VERIFICADA (pode ter
   havido limpeza).
6. **Duplicidade de entrada** Champions × Design para o mesmo item (chaves diferentes).
7. **XBZ parado** desde 04/12; edge `xbz-api-fetch` existe só em produção, sem código no repo.
8. **Saída inexistente:** outbox vazia, nenhum evento para Champions/Finance/Loggi/Estoki.
9. Segurança: CORS `*`, policy ALL em `approval_workflows`, login-robô no portal SPOT, repositório público.
10. Fachadas: vários painéis mostram números fixos (auditoria 05/12 "Dados inventados na tela").

---

## 9. Equivalente no Bitrix24

| SPA (entityTypeId) | Assunto | Vai para | Evidência |
|---|---|---|---|
| 2212 | Solicitação de compra — Revenda | `solicitacoes` | plano 03 SU-44..50 |
| 2216 | Ordem de Compra | `pedidos` + `pedido_itens` | plano 03 |
| 2226 | Acompanhamento | `/acompanhamento` + `status_producao` | plano 03 |
| 1186 | Compras (antiga) | legado | plano 03 |
| 1370, 2074, 1806, 1320, 1440, 1444, 1998 | demais SPAs de compras listadas no plano | ver tabela SU-44..50 | plano 03 |

Hoje o comprovante de pagamento ainda é postado "no grupo Bitrix" (processo 1 do servidor). Planilhas de requisitos
"Bitrix + XBZ" e "Bitrix + Spot" estão em `03 - APIs e Integrações\00 - API - Fornecedores\API - XBZ` e `API - Spot`.
O Bitrix24 será aposentado.

---

## 10. Fontes

**Repositório `~/projetos/Promo_Supply_V2`**: `AGENTS.md`; `ESTADO_ATUAL.md` (16/08, desatualizado);
`docs/agentes/regras-dominio.md`, `servicos-externos.md`, `deploy.md`; `docs/pendencias/_indice.md`,
`auditoria-consolidada-2026-12-05.md`, `job-outbox-worker.md`; `inventario/estado/rotas.json`;
`src/routes/AppRoutes.tsx`, `papeisPorRota.ts`; `src/lib/statusTransitionsBanco.ts:29`;
`src/features/pedidos/statusTransitions.ts`; `src/features/solicitacoes/hooks/useSolicitacoes.ts`;
`src/pages/acompanhamento/AcompanhamentoHelpers.ts`; `src/hooks/useDevolucoes.ts`; `supabase/config.toml`;
`supabase/functions/*/index.ts` (42), `receive-os-sync/mapping.ts`; migrations `20261203050000_*`,
`20261205030000_*`, `20260315150651_*`, `20260619150136_*`.
**Branch `origin/contexto`**: `docs/contexto/regras/07-REGRAS-DE-NEGOCIO.md`, `docs/contexto/supabase/README.md`,
`stats.md`, `cron.md`.
**Acervo**: `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/
claude-planos-03-Promo_Supply_V2.md` (SU-01..50, D1, D2, D12, D34, D37, RN-13/16/21); `~/Acervo-IA/sistemas/
promo-finance/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/Painel Financeiro e Compras/overview.md`;
`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`.
**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Supply` (listagem + leitura de LEIA-ME, documentos de processo
e planilhas de pipeline; `04 - Dados` e credenciais **não** abertos; arquivos "Chave de API" da Asia Import **não**
abertos): `01 - Ideias e Requisitos` (Compras: compra dos produtos do pedido, gravação/cotação/aprovação, organização de
tarefas de manuseio — BPMN; Departamento - Compras: pipelines Coordenador, Pendências, Analista 01, Insumos, Logística,
Logística Externa/Interna, Lalamove; Processo - Compras: `DOCUMENTACAO_PROCESSOS_COMPRAS.md`, `RESUMO_EXECUTIVO.md`,
5 `.bpmn`, guia Heflo), `02 - Planos e Análises` (auditorias e funcionalidades da "Unified Business Suite",
`SISTEMA_COMPRAS_DOCUMENTACAO.md`, `WorkFlow - Compras.xlsx`, Tarefas Léo — Pedidos), `03 - APIs e Integrações` (Asia
Import, SPOT com condições comerciais e prazos de personalização 2025/26, Só Marcas, XBZ com guia v001 e análises,
Direct Data, automação União/Pontual Brindes, Produtos-Bitrix24). Subpasta `Compras` (arquivo operacional: catálogos
A–Z, fornecedores, listagens de fornecedores 2018/2024, importação, leilões 2019, fotos de recebimento 2015–16, Time de
Compras SP 2025, avulsos 2020–2026 — **só nomes**).

### NÃO VERIFICADO nesta leitura
- Domínio `promosupply.com.br`.
- Se o `supply-dispatcher` do Champions (D12 manda pausar) e o `integration-dispatcher` do Design estão ligados hoje.
- Divergência `approval_workflows` (~290 no snapshot × 0 na auditoria de 05/12).
- Secrets `EXTERNAL_DB_URL/KEY` da ponte PIM em produção.
- Se o sync XBZ voltou depois de 05/12.
- Contagens exatas (snapshot aproximado).
