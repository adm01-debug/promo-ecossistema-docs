# Dossiê — Task Gifts V2 (gamificação e engajamento dos colaboradores)

> Levantamento somente leitura em 2026-12-06. Repo lido no clone espelho `~/projetos/Task_Gifts_V2`
> (`origin/main` = `68b90332`, 2026-12-06). Estado do banco lido **só** pelo snapshot que o próprio repo
> publica na branch `origin/contexto` (`26ae6c52`, 2026-12-06 18:17 UTC) — nenhuma consulta SQL/MCP foi feita.
> Legenda: **[REAL]** = rota + tela + tabela ligadas (fio completo no código); **[PARCIAL]** = existe mas
> incompleto, sem chamador, sem dado ou dependente de algo desligado; **[PLANEJADO]** = só em plano/doc.
> Aviso que vale para o dossiê inteiro: "[REAL]" aqui significa **fio de código completo**, não uso — o
> banco de produção tem ~8 perfis, 4 departamentos e 0 tarefas (ver §1 e §8).

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | **Task Gifts** ("Gamifique o seu trabalho"); nome interno antigo "TaskGifts" / "Gift Coin" (moeda) | `docs/agentes/regras-dominio.md` (tabela de vocabulário); planilha servidor `00 - Task Gifts - Ideias.xlsx` ("Nome da Moeda - Gift Coin") |
| Repo definitivo | `adm01-debug/Task_Gifts_V2` (**público**), branch `main` | `AGENTS.md` ("Repo `adm01-debug/Task_Gifts_V2`, branch `main`, **público**") |
| Versões anteriores | `adm01-debug/task-gifts` (arquivado, privado, 2025-12-15 → 2026-05-12); projeto Lovable original (Supabase `rvwpdecdopqqyvhdhsam`); projeto intermediário morto `awzhgfmqwddzgbqzqusc` | `~/Acervo-IA/sistemas/task-gifts/LEIAME.md` (tabela de versões); servidor `Material 2026 (Projeto Bitrix)\task-gifts-main\supabase\config.toml:1`; `supabase/migrations/20261109120000_fix_cron_wrong_project.sql:1-27` |
| Último commit main | `68b90332` 2026-12-06 — "feat(quests): salvar quest valida pelos schemas centrais (anexo A21) (#502)" | `git log -1 origin/main` |
| Produção | https://task-gifts-v2.vercel.app (Vercel, projeto `task-gifts-v2`, time `juca`; merge na `main` = deploy) | `AGENTS.md` §Serviços/Vercel |
| Supabase | **`eidsaqymojyuhprobfpn`** (Postgres 17.6) | `supabase/config.toml:1`; `AGENTS.md` §Banco |
| Stack | Vite 8 + React 19 + TS 5.9 + shadcn/Tailwind, Supabase (Postgres, Auth, Edge Functions Deno, pg_cron/pg_net), PWA, Vitest/Playwright, bun | `AGENTS.md` §Stack |
| Tamanho | 88 arquivos em `src/pages`, 88 rotas + 404 em `src/App.tsx`, **22 edge functions** (+ `_shared`; o pedido citava 23 contando `_shared`), 330 migrations; banco real: 240 tabelas, 298 funções, 550 policies, 35 jobs cron | `ls src/pages`, `src/App.tsx:246-340`, `ls supabase/functions`, `origin/contexto:docs/contexto/supabase/README.md` (Resumo) |
| Departamento dono | **Não definido** — o LEIA-ME do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Pelo conteúdo (metas, incentivo, remuneração variável, clima, PDI) o dono natural é **Gestão/RH** | servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Task Gifts\LEIA-ME.txt` |
| Quem usa (desenho) | Todo colaborador (perfil `employee`), gestor de área (`manager`), administrador (`admin`) | enum `app_role` em `supabase/migrations/20251212191618…sql` (`'admin','manager','employee'`) |
| Quem usa (real) | **Ninguém em operação.** Snapshot: `profiles` ≈ 8 linhas, `departments` 4, `team_members` 0, `task_scores` 0, `user_positions` 0, `shop_purchases` 1, `sales_campaigns` 5, `push_subscriptions` 0. Auditoria de 2026-08 já registrava "Nenhum usuário final jamais usou o sistema" | `origin/contexto:docs/contexto/supabase/stats.md`; `ESTADO_ATUAL.md:30-31`; `docs/prod-readiness.md:124` |

---

## 2. Papel no ecossistema e fronteiras

**O que ele é de verdade.** Apesar do nome, o Task Gifts V2 **não é um gerenciador de tarefas operacionais**. É uma
plataforma genérica de **gamificação, aprendizagem (LXP/LMS) e gestão de pessoas** para colaboradores: XP, níveis,
moedas, conquistas, ligas, duelos, ~12 minijogos (roleta, raspadinha, bingo, leilão, tabuleiro, chefão,
previsões…), loja de prêmios com aprovação dupla, trilhas de aprendizagem com quiz e certificado, ponto
gamificado, metas/OKR, PDI, check-ins 1:1, feedback 360, nine-box, pesquisas de clima/eNPS/NR-1, feed social,
kudos, comunicados, campanhas de incentivo de vendas e um bloco grande de SRE/segurança (alertas, runbooks,
error budget). A planilha de ideias do dono confirma a intenção original — "Tarefas atrasadas consomem pontos
diariamente… Criar alertas / Desenvolver aplicativo Task Gift / Nome da moeda Gift Coin" (servidor
`Visão\Gestão\Departamentos\Departamento - Metas - Task Gifts\00 - Task Gifts - Ideias.xlsx`) — mas o
"motor de tarefas" que sustentaria isso (cargos → modelos de tarefa → pontuação por prazo) existe só no banco e
no admin, **sem tela para o colaborador e sem fonte de tarefas** (ver §3.2 e §6).

**Decisão de arquitetura registrada.** O plano de modelagem pós-Bitrix (Acervo, `14-Segunda_onda.md` §5 e §11)
reclassificou o repo como "**Template genérico de gamificação (catálogo, XP, desafios), não é tarefas**", reduziu
TG-01 a "**não usar**" e decidiu que tarefas que hoje nascem por robô no Bitrix ("Aprovação de Pagamento",
"Validar PIX", "confirmar recebimento Lalamove", n8n "Bitrix - Criar tarefas") **viram estado/aprovação
dentro do app dono** (Finance, Lalamove…), e que "**não** transformar o Task Gifts em caixa de entrada de
aprovações" (§8 do mesmo plano). A gamificação de vendas foi atribuída ao **Champions** (decisão **D24**,
`claude-planos-00-README.md:251`: "Gamificação de vendas | Champions… Task Gifts fora"). A continuidade do
Task Gifts está listada como **decisão aberta do dono** (`14-Segunda_onda.md` §7).

**Fronteiras — o que NÃO é responsabilidade dele (hoje, por código e por decisão):**
- **Não recebe tarefas de nenhum sistema** (Champions, Gifts, Design, Finance, Supply, Bitrix, n8n): as portas de
  entrada (`external-api`, `external-webhook`, `bitrix24-webhook`) foram **apagadas** no PR #54 (`e1b0f36`,
  2026-11-13). Não é kanban de OS, compra, pedido ou entrega.
- **Não é dono de metas/ranking/comissão de vendedores** — isso é do Champions (D24). O módulo "Campanhas" do
  Task Gifts sobrepõe esse papel (ver §8, conflito).
- **Não é cadastro mestre de colaboradores/cargos/departamentos** — o mestre de funcionários é do
  Departamento Pessoal V3 (DP-05 no plano), mas o Task Gifts **mantém cadastro próprio** e não lê o DP (§6).
- **Não é ponto oficial** (o "Ponto" daqui é check-in gamificado para XP de pontualidade; não há vínculo com folha/DP).
- **Não paga prêmios nem compra itens**: o resgate na loja termina em "entregue" marcado por admin; nada vai
  para Finance/Supply.
- Não fala com cliente (sem WhatsApp/Evolution, sem e-mail transacional ao cliente).

---

## 3. Funcionalidades exaustivas

### 3.1 Todas as rotas do app (`src/App.tsx:246-340`; rótulos de `src/lib/routes.ts:75-182`)

`RotaProtegida` exige login; `role="manager"` libera manager e admin; `role="admin"` só admin
(`src/App.tsx:228-234`). Status pelo critério do topo; observações onde o código mostra lacuna.

**Acesso / público**

| Rota | Tela (rótulo) | Quem | O que faz | Status |
|---|---|---|---|---|
| `/auth` | Entrar | público | Login e-mail/senha (`Auth.tsx:177`), cadastro livre `signUp` (`Auth.tsx:222`), Google OAuth via SDK Lovable (`Auth.tsx:277`), passkey, 2º fator, checagem de IP (`verify-ip`) | [REAL] e-mail/senha; [PARCIAL] Google (depende do SDK `@/integrations/lovable` — NÃO VERIFICADO fora do Lovable) |
| `/forgot-password` | Recuperar senha | público | Pedido de reset (com aprovação de admin — `password_reset_requests`) | [REAL] |
| `/reset-password` | Redefinir senha | público | Nova senha | [REAL] |
| `/verificar`, `/verificar/:code` | Validar certificado | **público** | Verificação de certificado de trilha por código | [REAL] |
| `*` | 404 | público | Página não encontrada | [REAL] |

**Meu progresso / perfil**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/` | Dashboard | todos | Painel do colaborador: XP, nível, moedas, missões do dia, ranking, widgets | [REAL] |
| `/profile` | Perfil | todos | Avatar, kudos, preferências de push/notificação, 2FA/passkeys, tour | [REAL] |
| `/notificacoes` | Notificações | todos | Central de avisos (`notifications`) | [REAL] |
| `/estatisticas` | Estatísticas | todos | Estatísticas pessoais, comparativo semanal | [REAL] |
| `/conquistas` | Conquistas | todos | Achievements/badges | [REAL] |

**Objetivos (desenvolvimento e desempenho)**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/goals` | Metas | todos | Metas/OKR do colaborador (`goals`, status draft/active/completed/cancelled) | [REAL] |
| `/checkins` | Check-ins | manager | Reuniões 1:1 (`checkins`: scheduled→in_progress→completed/cancelled) | [REAL] |
| `/ponto` | Ponto | todos | Check-in/check-out com XP por pontualidade e sequência (`attendance_check_in`, `attendanceService.ts:171`) | [REAL] (gamificado; **não** é ponto legal) |
| `/pdi` | PDI | todos | Plano de desenvolvimento individual (`development_plans`, `development_plan_actions`) | [REAL] |
| `/mentoria` | Mentoria | todos | Pedidos e pares de mentoria | [REAL] |

**Aprendizado**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/trails` | Trilhas | todos | Catálogo de trilhas (LMS) + recomendações por IA (`trail-recommendations`) | [REAL] trilhas; [PARCIAL] recomendação IA (edge atrás da allowlist) |
| `/trails/:id` | Trilha | todos | Módulos (vídeo, texto, quiz, flashcard…), progresso, certificado | [REAL] |
| `/quiz` | Quiz diário | todos | Quiz do dia com XP | [REAL] |
| `/quiz/admin` | Administrar quiz | manager | Banco de perguntas; geração por IA (`generate-quiz-questions`) | [REAL] cadastro; [PARCIAL] IA |
| `/relampago` | Quiz relâmpago | todos | Sessões rápidas | [REAL] |

**Competição e jogos (economia de XP/moedas)**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/leagues` | Ligas | todos | Ligas por divisão | [REAL] (processamento semanal `weekly-league-processing` foi podado — promoção/rebaixamento automático NÃO VERIFICADO) |
| `/duelos` | Duelos | todos | Desafio 1×1 (`direct_duels`: pending→accepted→active→completed/declined/cancelled) | [REAL] |
| `/roleta`, `/roleta/admin` | Roleta da sorte / admin | todos / admin | Giro com prêmios; admin configura prêmios e janela | [REAL] |
| `/raspadinha` | Raspadinha | todos | `scratch_cards` pending→revealed | [REAL] |
| `/album` | Álbum de figurinhas | todos | Pacotes (`card_packs` sealed→opened), trocas (`card_trades`) | [REAL] |
| `/bingo` | Bingo | todos | Cartela de tarefas-jogo (`bingo_board_tasks`) | [REAL] |
| `/memoria`, `/memoria/admin` | Jogo da memória / admin | todos / admin | Jogo + cadastro de cartas | [REAL] |
| `/sequencia`, `/sequencia/admin` | Jogo da sequência / admin | todos / admin | Ordenar etapas de um procedimento + cadastro | [REAL] |
| `/tabuleiro`, `/tabuleiro/admin` | Tabuleiro / admin | todos / admin | Trilha de tabuleiro com checkpoints | [REAL] |
| `/torneios` | Torneios | todos | Chaveamento (`tournaments`: draft→registration→running→finished/cancelled) | [REAL] |
| `/guerra-departamentos` | Guerra de departamentos | todos | Disputa entre áreas (`department_wars`), alimentada por gatilhos de outras ações | [REAL] |
| `/leilao`, `/leilao/admin` | Leilão / admin | todos / admin | Lances em moedas (`auctions` draft→active→closed/cancelled) | [REAL] |
| `/previsoes`, `/previsoes/admin` | Previsões / admin | todos / admin | Mercado de previsão (`prediction_markets` draft→open→locked→settled/voided) | [REAL] |
| `/chefao` | Chefão | todos | Batalha coletiva contra "chefe" (`boss_battles` draft→running→defeated/expired→settled) | [REAL] |
| `/pergunta-do-dia`, `/pergunta-do-dia/admin` | Pergunta do dia / admin | todos / admin | Aposta de moedas com orçamento mensal (padrão 20.000) | [REAL] |
| `/eventos/:eventId` | Evento | todos | Evento sazonal | [REAL] |
| `/campanhas` | Campanhas | todos | Campanhas de incentivo de vendas (meta global/individual, prêmio em XP/moedas) | [REAL] (ver §3.4) |
| `/campanhas/historico` | Histórico | todos | Campanhas encerradas | [REAL] |
| `/campanhas/equipes` | Equipes | todos | Painel de equipes de campanha | [REAL] |
| `/campanhas/:id` | Campanha | todos | Detalhe, progresso, importação de resultados (admin), aposta em meta | [REAL] |
| `/campanhas/:id/ranking-equipes` | Ranking de equipes | todos | Ranking por equipe | [REAL] |

**Comunicação / clima**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/feed` | Feed social | todos | Publicações, reações, comentários, kudos | [REAL] |
| `/announcements` | Anúncios | todos | Comunicados internos | [REAL] |
| `/feedback` | Feedback | todos | Pedidos de feedback 360 (`feedback_requests` pending→in_progress→submitted/skipped) | [REAL] |
| `/surveys` | Pesquisas | todos | Pulse surveys | [REAL] |
| `/clima`, `/clima/admin` | Pesquisas de clima / gestão | todos / manager | Pesquisa de clima (`climate_surveys` draft→scheduled→active→completed/cancelled) | [REAL] |
| `/engajamento` | Engajamento | todos | Ciclos de engajamento contínuo | [REAL] |
| `/engajamento/diagnostico` | Diagnóstico de clima | manager | Insights agregados com anonimato mínimo de 5 respondentes (`src/lib/engagementInsights.ts:16`) | [PARCIAL] — inalcançável com a base atual (4 departamentos, ~8 perfis) |
| `/engajamento/opinioes` | Opiniões | todos | Canal de opinião anônima (`opinions`) | [REAL] |
| `/engajamento/nr1` | Riscos psicossociais (NR-1) | manager | Mapa de riscos NR-1 | [REAL] |
| `/planos-acao` | Planos de ação | manager | Planos a partir do clima (`action_plans` planning→active→paused→completed/cancelled) | [REAL] |

**Gestão / análise**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/manager` | Painel gestor | manager | Equipe, competências, missões, exportação | [REAL] (dados reais desde PR #118, Acervo `revisoes-devin/…/PR-00118`) |
| `/quest-builder` | Criar missão | manager | Cria missões (`custom_quests` draft→active→archived) com XP/moedas e prazo | [REAL] |
| `/reports` | Relatórios | manager | Relatórios de engajamento | [PARCIAL] — fórmulas fictícias na auditoria 2026-08 (`ESTADO_ATUAL.md:279-280`); NÃO VERIFICADO se corrigidas |
| `/bi` | Business Intelligence | manager | Painel BI | [PARCIAL] — tendências fixas na auditoria 2026-08 (`ESTADO_ATUAL.md:275-276`) |
| `/executivo` | Dashboard executivo | admin | KPIs de pessoas | [PARCIAL] — "economia" em R$ ainda calculada como `trainingCompletionRate*500` (`src/pages/ExecutiveDashboard.tsx:36`) |
| `/analytics` | Analytics | admin | Analytics em tempo real | [REAL] |

**Administração**

| Rota | Tela | Quem | O que faz | Status |
|---|---|---|---|---|
| `/admin` | Painel admin | admin | 22 abas: visão geral, métricas, economia, **usuários**, **departamentos**, organização, alertas, alertas de PDI, histórico, ligas, metas, pesquisas, ciclos de feedback, comunicados, celebrações, humor, **cargos e tarefas**, **penalidades**, nine-box, PDI, eNPS, whitelist de IP, RBAC, aprovação de reset de senha (`src/pages/AdminPanel.tsx:157-213`) | [REAL] (cada aba com seu nível) |
| `/loja`, `/loja/admin` | Loja / Administrar loja | todos / admin | Resgate de prêmios em moedas; admin cadastra prêmios (foto, raridade, estoque) e aprova/entrega | [REAL] (análise de risco IA [PARCIAL]) |
| `/admin/permissions` | Permissões | admin | Permissões por perfil | [REAL] |
| `/admin/api-keys` | Chaves de API | admin | CRUD de `external_api_keys` (`list_external_api_keys`, `src/services/apiKeysService.ts:48`) | [PARCIAL] — **não há mais endpoint que aceite essas chaves** (`external-api` apagada no PR #54) |
| `/admin/atributos-demograficos` | Atributos demográficos | manager | Atributos para recorte de pesquisas | [REAL] |
| `/admin/telemetria` | Telemetria | admin | Telemetria de consultas | [REAL] |
| `/admin/webhooks` | Integrações | admin | Lista de assinaturas de webhook de saída, botão de teste (`webhook-ping`) | [PARCIAL] (ver §6 — nenhum evento de negócio dispara envio) |
| `/admin/webhooks/new` | Nova assinatura | admin | Cadastra URL, eventos, segredo HMAC ≥32 | [REAL] cadastro |
| `/admin/webhooks/:id` | Assinatura | admin | Detalhe, rotação de segredo, reenvio de teste | [REAL] cadastro |
| `/admin/webhooks/executive` | Painel executivo | admin | Saúde/SLA dos webhooks | [PARCIAL] (sem entregas reais: `webhook_delivery_logs` = 0) |
| `/audit` | Logs de auditoria | admin | `audit_logs` | [REAL] |
| `/security` | Segurança | admin | Painel de rate limit/segurança (`RateLimitDashboard`) | [REAL] |
| `/security-dashboard` | — | — | Redireciona para `/security` (`App.tsx:316`) | [REAL] |
| `/admin/security-runbook`, `/admin/runbook/:type` | Runbooks | admin | Procedimentos de incidente | [REAL] |
| `/admin/security-digests` | Resumos de segurança | admin | Digest semanal | [REAL] |
| `/admin/reliability` | Confiabilidade | admin | SLO | [REAL] |
| `/admin/error-budget` | Orçamento de erro | admin | Error budget | [REAL] |
| `/admin/burn-rate` | Burn rate | admin | Alertas de burn rate | [REAL] |
| `/admin/incident-metrics` | Métricas de incidentes | admin | MTTR etc. | [REAL] |
| `/admin/postmortems` | Postmortems | admin | `postmortems` draft→in_review→published; ações open→in_progress→done/cancelled | [REAL] |
| `/admin/executive-report` | Relatório executivo SRE | admin | Relatório mensal gerado por cron (`generate_executive_monthly_report`) | [REAL] |

Observação: `SecurityDashboard` é importado em `src/App.tsx:115` mas nenhuma rota o renderiza (a rota legada
redireciona). Menu lateral: grupos "Meu progresso, Objetivos, Aprendizado, Competição, Comunicação, Recompensas"
(`src/components/sidebar/menus.tsx:93-171`). **Não existe rota `/tarefas`, `/tasks` nem `/bitrix24`** (a antiga
`/bitrix24` → `Bitrix24CRM.tsx` existia na versão do servidor, `Material 2026…\task-gifts-main\src\App.tsx`).

### 3.2 O "motor de tarefas" (o que dá nome ao sistema)

| Peça | O que é | Onde | Status |
|---|---|---|---|
| Cargos | `positions` (nome, departamento, nível) + `user_positions` (vínculo colaborador↔cargo) | `supabase/migrations/20251223002456…sql`; admin aba "Cargos, funções e tarefas" (`src/components/admin/PositionsManager.tsx:180`) | [REAL] cadastro (0 linhas em produção) |
| Modelos de tarefa por cargo | `position_task_templates`: título, frequência (daily/weekly/monthly), prioridade (low/medium/high/critical), duração, XP, moedas, penalidade por atraso e por retrabalho, prazo em horas | mesma migration; diálogo "Nova tarefa" (`PositionsManager.tsx:272-303`) | [REAL] cadastro / **[PARCIAL] uso**: **nenhum job ou função gera tarefas a partir dos modelos** (a única leitura é dentro de `complete_task_score`, `20261228170000…sql:259`) |
| Tarefa pontuada | `task_scores`: colaborador, modelo, `bitrix_task_id`, `source` ('internal' \| 'bitrix24' \| sistema externo), prazos, XP/moedas ganhos, penalidade, atraso, retrabalho, `bitrix_metadata` | `20251223002456…sql:52-80` | [PARCIAL] — **0 linhas**; hooks `useTaskScores`, `useMyTaskScores`, `useCompleteTaskScore`, `useApplyPenalty`, `useUserTaskStats` (`src/hooks/usePositions.ts:160-267`) **sem nenhum consumidor** em telas |
| Conclusão | RPC `complete_task_score(p_task_score_id, p_status)` calcula atraso, credita XP/moedas e penalidade | `supabase/migrations/20260728183016…sql:2-60` | [PARCIAL] — só chamável pelo service sem tela |
| Penalidades | `penalty_rules` (atraso, retrabalho, incompleto, qualidade; fixo/percentual; escalonamento) + `task_penalties` (histórico) | admin aba "Penalidades" (`PenaltyRulesManager`) | [REAL] cadastro de regra; [PARCIAL] aplicação |
| Gatilhos de jogo | Tarefa concluída alimenta guerra de departamentos, pacote de figurinhas e dano no chefão (`trg_war_hook_task_scores`, `trg_card_pack_task_scores`, `trg_boss_damage_task_scores`) | `supabase/migrations/20261228290000_paridade_de_triggers_e_retextos_funcionais.sql:25-29`; `20260728131056…sql:101-102` | [PARCIAL] (sem tarefas, nunca disparam) |
| Tarefas externas | `external_tasks` (sistema de origem, id externo, e-mail do colaborador, prazo, XP) + RPC `process_external_task` (acha o colaborador **pelo e-mail** e cria `task_scores`) e `complete_external_task` | `supabase/migrations/20251223004907…sql:67-90, 175-230` | [PARCIAL] — banco pronto, **porta de entrada apagada** (ver §6) |

### 3.3 Loja, resgate e governança

- Prêmios: `shop_rewards` (categoria `product|benefit|experience`, raridade `common|rare|epic|legendary`, foto,
  estoque) — enums em migrations (`reward_category`, `reward_rarity`). ~10 prêmios cadastrados (snapshot).
- Resgate: `shop_purchases.status` (`purchase_status`: `pending → approved → delivered`, ou `cancelled`).
- Aprovação dupla: `purchase_approvals` (ações `first_approval`, segunda aprovação, rejeição) — quando a análise
  de risco exige, a 1ª aprovação devolve `awaiting_second_approval: true` e mantém `pending`
  (`supabase/migrations/20261228290000…sql:95,152`; `src/services/purchaseGovernanceService.ts:9,40,116`;
  regra em `docs/agentes/regras-dominio.md`). Análise de risco determinística `src/lib/purchaseRisk.ts:102` +
  complemento IA na edge `reward-approval-review` (opcional, `ai_available:false` não trava).
- Flash sales / desconto: auditoria 2026-08 apontou desconto exibido e não cobrado (`ESTADO_ATUAL.md:306-307`);
  migration `20261230000000_economia_valor_no_servidor.sql` move valor para o servidor — correção NÃO VERIFICADA em produção.
- Ideias de prêmios do dono (planilha servidor `00 - Task Gifts - Ideias - Prêmios.xlsx`): recarga de celular,
  camisa autografada, TV, geladeira, caixa de som, notebook, Netflix/Spotify, viagem, créditos iFood/Uber/99/Zé
  Delivery/Mercado Livre/Magalu/Netshoes/Renner/drogaria/academia, vale-supermercado, celular.

### 3.4 Campanhas de incentivo de vendas (sobreposição com Champions)

- `sales_campaigns` (produto/SKU opcional, métrica `sales_amount` em BRL, meta global e individual, regra de
  rateio em JSON `xp_per_unit`, `coin_per_unit`, bônus global; status `draft→active→paused→completed/cancelled`)
  + `campaign_participants` (meta ajustada, progresso, XP/moedas ganhos, posição) + `campaign_progress_events`
  (`source` padrão `'manual'`) — `supabase/migrations/20260723130236…sql`.
- **Resultado de vendas entra por planilha** (CSV/XLSX) que o admin sobe: `CampaignImportDialog.tsx:244`
  (`accept=".csv,.xlsx,.xls"`), linhas em `campaign_result_rows` com `seller_identifier` resolvido contra o
  diretório de perfis (`campaignImportService.ts:84` → `admin_profile_directory`), aplicar/reverter por RPC
  (`apply_campaign_import`, `revert_campaign_import`, `campaignImportService.ts:172,179`). O CHECK aceita
  `source = 'api'` (`20260727100045…sql`), mas **não existe API** que grave isso.
- Encerramento automático: cron `close-expired-campaigns` a cada hora (job 5, `origin/contexto:…/cron.md`).
- Push de marco de campanha: edge `send-campaign-push` (`src/services/salesCampaignsService.ts`).

### 3.5 Edge functions (todas as 22 em `supabase/functions/`)

Gate do front: só chama função listada em `VITE_DEPLOYED_EDGE_FUNCTIONS`; lista vazia = nada liberado, exceto
`passkey-auth`, liberada fixo (`src/lib/edgeAvailability.ts:38,57`). Gate de JWT: `supabase/config.toml` desliga
JWT em `passkey-auth`, `push-public-key`, `push-outbox-dispatcher`, `security-weekly-digest`, `burn-rate-monitor`,
`error-budget-monitor`, `webhook-health-monitor`, `dispatch-critical-alert` (todas as outras exigem JWT).

| Função | O que faz (1 linha) | Chamador | Integração externa |
|---|---|---|---|
| `admin-alerts` | Alertas para admin: usuários inativos, XP zero, compras, certificações (`has_role` admin) | `src/hooks/useAdminAlerts.ts` | — |
| `ai-coach` | Coach de IA conversacional com contexto de competências/trilhas | `src/hooks/useAICoach.ts` (fetch direto) | OpenRouter |
| `ai-course-builder` | Gera trilha + módulos + quiz a partir de arquivo enviado (PDF/texto) | `src/services/aiCourseBuilderService.ts` | OpenRouter |
| `burn-rate-monitor` | SRE: burn rate de erros (janela 1h/6h), cria `security_alerts` | pg_cron `*/5` | — |
| `churn-prediction` | Prevê risco de saída por colaborador (presença, kudos, trilhas…) — só admin/manager | `src/hooks/useChurnPrediction.ts` | OpenRouter |
| `competency-alerts` | Calcula lacunas de competência e grava `notifications` | `src/hooks/useCompetencyAlerts.ts` | — |
| `detect-new-device` | Registra aparelho novo e alerta por e-mail | `src/hooks/useDeviceDetection.ts` | Resend (e-mail) |
| `dispatch-critical-alert` | Encaminha alerta high/critical para Slack e notificação in-app dos admins | trigger `trg_security_alerts_dispatch_critical` + monitores | Slack (opt-in) |
| `error-budget-monitor` | SRE: consumo do orçamento de erro 30d (75%/90%) | pg_cron diário 12h | — |
| `generate-quiz-questions` | Gera perguntas de quiz a partir de uma trilha | `src/components/quiz/AIQuestionGenerator.tsx` | OpenRouter |
| `passkey-auth` | Login/cadastro por passkey com verificação de assinatura no servidor | `src/services/webauthnService.ts`, `Auth.tsx` | — |
| `push-device-revoked` | Push de segurança aos outros aparelhos quando um é revogado | `src/services/pushSubscriptionService.ts` | Web Push (VAPID) |
| `push-outbox-dispatcher` | Consome a fila `push_outbox` (claim atômico, retry, quiet hours) | pg_cron `* * * * *` + telas de preferência | Web Push (VAPID) |
| `push-public-key` | Entrega a chave VAPID pública | `pushSubscriptionService.ts` | — |
| `reward-approval-review` | Análise de risco de resgate da loja com IA (complementar) | `src/services/purchaseGovernanceService.ts` | OpenRouter |
| `security-weekly-digest` | Digest semanal de segurança (SLA/MTTR) | pg_cron seg 13h | Slack (opt-in) |
| `send-campaign-push` | Push de campanha de vendas com retry e invalidação de endpoint | `src/services/salesCampaignsService.ts` | Web Push |
| `trail-recommendations` | Recomenda trilhas por perfil/departamento (anti-IDOR) | `TrailRecommendations.tsx`, `TeamCompetencyDashboard.tsx` | OpenRouter |
| `verify-ip` | Confere whitelist de IP no login (fail-closed) | `Auth.tsx`, `IpAccessGuard.tsx` | — |
| `webhook-dispatcher` | Entrega assinada HMAC a um assinante de `webhook_subscriptions` (contrato v1 depreciado / v2) | só via `webhook-ping` (service) | qualquer URL cadastrada |
| `webhook-health-monitor` | Taxa de sucesso por assinatura (<90% → alerta) | pg_cron `*/15` | — |
| `webhook-ping` | Ponte admin → `webhook-dispatcher` para teste de assinatura | `WebhooksAdmin.tsx`, `WebhookSubscriptionDetail.tsx` | — |

Variáveis de ambiente lidas pelas edges (só nomes): `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`,
`SUPABASE_ANON_KEY`, `OPENROUTER_API_KEY`, `RESEND_API_KEY`, `VAPID_*`, `SLACK_ALERT_WEBHOOK_URL`,
`UPSTASH_REDIS_REST_*` (rate limit), `SENTRY_*`, `CRON_SECRET`, `INTERNAL_FUNCTION_SECRET`, `WEBAUTHN_*`,
`ALLOWED_ORIGINS`, `SLO_TARGET`, `WEBHOOK_HEALTH_*`. **Nenhuma aponta para outro projeto Supabase** nem para
Bitrix/n8n (grep `Deno.env.get` em `supabase/functions`). Front: só `VITE_SUPABASE_*`,
`VITE_DEPLOYED_EDGE_FUNCTIONS`, `VITE_SENTRY_DSN`, `VITE_APP_VERSION`, `VITE_ENABLE_ANALYTICS`, `VITE_VERCEL_ENV`.
O `.env.example` ainda documenta `VITE_BITRIX_WEBHOOK_URL`, que **nenhum arquivo de `src/` lê**.

**Podadas no PR #54 (`e1b0f36`, 2026-11-13) — não existem mais na main:** `bitrix24-api`, `bitrix24-oauth`,
`bitrix24-webhook`, `external-api`, `external-webhook`, `external-db-bridge`, `verify-geo`, `cleanup-*`,
`send-email-notifications`, `send-email-digest`, `send-rate-limit-alert`, `birthday-celebrations`,
`checkin-reminders`, `survey-reminders`, `weekly-league-processing` (algumas de SRE voltaram depois:
`burn-rate-monitor`, `error-budget-monitor`, `security-weekly-digest`, `dispatch-critical-alert`,
`webhook-health-monitor`). `migrate-helper` também saiu do repo (ver §8, incidente).

### 3.6 Tabelas principais (entidades) e campos-chave

- **Pessoas/estrutura (cadastro próprio):** `profiles` (id = auth.users, e-mail, nome, avatar, `level`, `xp`,
  `coins`, `streak`, `quests_completed`), `departments` (nome, cor), `team_members` (user↔department,
  `is_manager`), `positions`, `user_positions`, `user_roles` (`app_role`), `organizations`.
- **Tarefas:** `position_task_templates`, `task_scores`, `task_penalties`, `penalty_rules`, `external_tasks`.
- **Missões:** `custom_quests` (+ `quest_assignments`: `current_step`, `completed_at`), `department_missions`
  (+ `user_mission_progress`, frequência daily/weekly/monthly, `metric_key`), `weekly_challenges`.
- **Economia/loja:** `shop_rewards`, `shop_purchases`, `purchase_approvals`, leilões, roleta, raspadinha,
  figurinhas, previsões, aposta diária, torneios, chefão, guerra de departamentos.
- **Aprendizagem:** `learning_trails`, `trail_modules`, `trail_enrollments`, `module_progress`, `quiz_questions`,
  `quiz_options`, `user_certifications`, `ai_course_jobs`.
- **Pessoas/RH:** `goals`, `checkins`, `development_plans`, `feedback_cycles`, `feedback_requests`,
  `feedback_evaluations`, `climate_surveys`, `enps_surveys`, `pulse_surveys`, `opinions`, `action_plans`,
  `mentorship_*`, `attendance_records`/`attendance_settings`/`attendance_streaks`.
- **Vendas/incentivo:** `sales_campaigns`, `campaign_participants`, `campaign_progress_events`,
  `campaign_result_imports`, `campaign_result_rows`, `campaign_team_split_batches`.
- **Integração:** `external_api_keys`, `api_request_logs`, `webhook_subscriptions`, `webhook_delivery_logs`,
  `webhook_idempotency`, e as órfãs **`bitrix24_tokens`, `bitrix24_sync_mappings`, `bitrix24_webhook_logs`**
  (0 linhas, ainda no banco — `origin/contexto:…/stats.md`).
- **Notificação/SRE:** `notifications`, `push_outbox`, `push_subscriptions`, `push_notification_logs`,
  `security_alerts`, `audit_logs`, `postmortems`, `runbook_executions`.

---

## 4. Ciclo de vida / estados

Não há kanban de tarefas no app (nenhum componente "kanban" em `src/` além de um hook de swipe). Os estados
são colunas de status no banco:

| Entidade | Estados (ordem) | O que dispara / quem age | Evidência |
|---|---|---|---|
| **Tarefa pontuada** (`task_scores.status`, enum `task_completion_status`) | `pending` → `on_time` \| `late` \| `rejected` \| `rework` | Criada por modelo/sistema externo (nenhum criador ativo); concluída por `complete_task_score` (calcula atraso → `late` com penalidade); `rework` incrementa `rework_count`; gestor aplica penalidade | `20251223002456…sql:3,57`; `20260728183016…sql:33-54` |
| Tarefa externa (`external_tasks.status`, texto livre) | `pending` → (processada) → concluída via `complete_external_task` | Sistema externo pela API apagada | `20251223004907…sql:67-90,230` |
| Prioridade de modelo de tarefa | `low`, `medium`, `high`, `critical` | Admin no cadastro do cargo | `20251223002456…sql` (comentário da coluna) |
| Frequência de modelo / missão | `daily`, `weekly`, `monthly` | Admin/gestor | idem; enum `mission_frequency` |
| Missão customizada (`custom_quests.status`) | `draft` → `active` → `archived` | Gestor no Quest Builder; colaborador avança `current_step` e conclui | `20251212195545…sql` |
| Resgate (`shop_purchases.status`) | `pending` → (1ª aprovação; se risco alto `awaiting_second_approval`) → `approved` → `delivered`; ou `cancelled` | Colaborador resgata; gestor/admin aprova (dupla quando exigido); admin marca entregue | §3.3 |
| Campanha de vendas | `draft` → `active` → `paused` → `completed` \| `cancelled` | Admin cria/ativa; cron fecha vencidas; import de planilha atualiza progresso | `20260723130236…sql` |
| Import de resultados | `pending` → `applied` \| `failed` → `reverted` | Admin sobe planilha, aplica ou reverte | `20260727100045…sql` |
| Meta (`goals`) | `draft` → `active` → `completed` \| `cancelled` | Colaborador/gestor | `20251220144518…sql` |
| Check-in 1:1 | `scheduled` → `in_progress` → `completed` \| `cancelled` | Gestor | idem |
| PDI / ação de PDI | `draft`/`active` → `completed` \| `cancelled`; ação `pending → in_progress → completed/cancelled` | Colaborador + gestor | `20251223123126…sql` |
| Plano de ação (clima) | `planning` → `active` → `paused` → `completed` \| `cancelled`; item `pending → in_progress → completed/cancelled/blocked` | Gestor | `20251225223108…sql` |
| Pesquisa de clima | `draft` → `scheduled` → `active` → `completed` \| `cancelled` | Gestor; cron `expire-climate-surveys` (15 min) e lembrete diário | idem; cron jobs 35/36 |
| Duelo | `pending` → `accepted` → `active` → `completed` \| `declined` \| `cancelled` | Colaboradores | `20251213152007…sql` |
| Leilão / torneio / previsão / chefão / guerra | ver §3.1 | Admin abre; cron fecha (`close-expired-auctions`, `auto-lock-prediction-markets`) | cron jobs 13/14 |
| Pedido de reset de senha | `pending` → `approved` \| `rejected` \| `expired` → `completed` | Admin aprova | `20251231024333…sql` |
| Fila de push | `pending` → `processing` → `sent` \| `failed` \| `skipped` | pg_cron → `push-outbox-dispatcher` | `20260728112123…sql` |

**Pipeline de tarefas idealizado pelo dono (planilhas do servidor, não implementado):**
- *Prazos* (`Pipelines - Tarefas - Prazos - Departamentos.xlsx`): Sem prazo · Vence esse mês · Vence em 2 semanas ·
  Vence na próxima semana · Vence esta semana · Vence hoje (alerta coordenador) · Vence amanhã · Prestes a vencer
  (2 dias antes) · Vencido 1 dia (alerta coordenador) · Atrasado 2 dias · Risco iminente – liderança intervir 3
  dias · "A coisa tá desandando" 10 dias · "Oremos" 15 dias · "O trem descarrilhou de vez" 30 dias (alertas
  coordenador + "SEO" a partir de 2 dias).
- *Resumo geral*: 1 Tarefas paradas · 2 Em execução · 3 Concluídas · 4 Pendências.
- *Etiquetas/Prioridade/Status/Tipo* (as quatro planilhas têm o mesmo conteúdo): Urgente · Alta prioridade ·
  Atrasado · Evento; tags motivacionais `#BoraBaterMeta #TamoJunto #BoraDecolar #BoraBrilhar
  #OS(TIMECOMERCIAL)ARRASAM #OMELHORDASGALÁXIAS #AMELHORDASGALÁXIAS #CONVOCAÇÃO #CONVITE`.
- A aba INFO das planilhas diz "PIPELINE - COMPRAS" (modelo copiado de outro pipeline). **[PLANEJADO]** — nada
  disso existe no Task Gifts V2 (nem os 14 baldes de prazo, nem os alertas escalonados ao coordenador).

---

## 5. Perfis de usuário e permissões

- Enum `app_role`: `admin`, `manager`, `employee` em `user_roles` (separado de `profiles`); checagem servidor por
  `has_role` / `_require_admin()` (RLS em 100% das tabelas — `ESTADO_ATUAL.md:317-320`).
- Front: `RotaProtegida role=…` (`src/App.tsx:228`) + `minRole` no manifesto (`src/lib/routes.ts`) + filtro de menu
  `filtrarPorPapel` (`src/components/sidebar/menus.tsx:76-84`).
- `team_members.is_manager` marca o gestor da área (escopo de equipe do Painel gestor).
- Aba "RBAC" e "/admin/permissions": permissões finas por perfil.
- Entrada de usuário: **auto-cadastro aberto** (`signUp`) + Google; o trigger `handle_new_user` cria o perfil com
  e-mail e nome (`supabase/migrations/20261228170000_reaplica_funcoes_desatualizadas_em_producao.sql:841-857`).
  Não há restrição por domínio `@promobrindes` (grep sem resultado) nem importação de colaboradores — o admin
  atribui papel, departamento e cargo à mão (`src/hooks/useAdminUsers.ts`). Proteções extras: whitelist de IP,
  2FA TOTP, passkey, aprovação de reset de senha.

---

## 6. Integrações

### 6.1 Entradas (o que o Task Gifts recebe)

| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| **Bitrix24** | Eventos de tarefa (`ONTASKADD/UPDATE/COMPLETE/DELETE`) para concluir missões e dar XP; eventos de lead/deal/contato/usuário para mapeamento | edge `bitrix24-webhook` + OAuth `bitrix24-oauth` + proxy `bitrix24-api` | **Removido** (só restam 3 tabelas vazias) — nunca teve chamador nem foi deployado | `git show e1b0f36^:supabase/functions/bitrix24-webhook/index.ts:188-379`; `docs/prod-readiness.md:153`; stats `bitrix24_*` = 0 |
| Qualquer sistema (Champions, Gifts, Design, Finance, n8n…) | Tarefas (`POST /tasks`, `/tasks/:id/complete`), XP/moedas (`/users/:email/add-xp`, `add-coins`), conquistas, consulta de ranking/departamentos/cargos | edge `external-api` com `x-api-key`/`x-api-secret` (`external_api_keys`) + `external-webhook` | **Removido** no PR #54 ("external_api_keys=0, 401 permanente"); banco e tela de chaves continuam | `git show e1b0f36^:supabase/functions/external-api/index.ts:74-221`; `src/pages/ApiKeysAdmin.tsx`; RPCs `process_external_task`, `get_user_stats_api`, `get_leaderboard_api` (`20251223004907…sql:142-388`) |
| Planilha de vendas (origem humana, provavelmente export do Champions/Bitrix) | Resultado de vendas por vendedor para campanhas | Upload CSV/XLSX pelo admin | [REAL] (manual) | §3.4 |
| n8n | — | — | **Nenhuma** referência a n8n no código/edges | grep `n8n` sem resultado em `src/` e `supabase/functions/` |
| Departamento Pessoal V3 | Colaboradores, cargos, departamentos | — | **Não existe**: cadastro próprio (`profiles`, `departments`, `positions`, `team_members`); nenhuma env var/FDW para outro Supabase (`foreign-servers.md` = "nenhum") | §3.5; `origin/contexto:docs/contexto/supabase/foreign-servers.md` |

Conferência reversa: nenhum outro repo da empresa chama o Task Gifts. `git grep` por
`eidsaqymojyuhprobfpn|task-gifts|Task Gifts` em `Promo_Champions_V2.1` (`358f1da2`) = zero;
`Departamento_Pessoal_V3` só tem o texto "Task Gifts — Living Styleguide" na página de design system
(`src/pages/DesignSystemPage.tsx:82`, herança visual, não integração); `Zapp_Web_V2` só cita o nome em docs de auditoria.

### 6.2 Saídas (o que o Task Gifts envia)

| Para quem | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Qualquer sistema assinante | Eventos `task.completed`, `task.overdue`, `user.level_up`, `user.achievement_unlocked`, `attendance.check_in`, `quest.completed`, `kudos.given`, `test.ping` (sugeridos na tela) | `webhook-dispatcher` (HMAC, contrato v2, retries) | **[PARCIAL]** — o cadastro existe, mas **nenhum trigger/serviço de negócio chama o dispatcher**; só o botão de teste via `webhook-ping`. `webhook_subscriptions` = 0, `webhook_delivery_logs` = 0 | `src/pages/WebhookSubscriptionNew.tsx:18-26`; grep `webhook-dispatcher` em `src/` e migrations só acha `webhook-ping` e o próprio monitor |
| Pontos/prêmios/metas para Champions, Finance, DP | — | — | **Não existe.** Resgate de prêmio não gera pedido de compra (Supply) nem pagamento (Finance); remuneração variável não sai para o DP | ausência de qualquer cliente HTTP/env de outro sistema (§3.5) |
| Colaborador | Notificação in-app, Web Push, e-mail de novo aparelho | `notifications`, `push_outbox` → `push-outbox-dispatcher`, Resend | [REAL] in-app; [PARCIAL] push (0 aparelhos inscritos; ~92 envios `skipped`), e-mail só em `detect-new-device` | `docs/prod-readiness.md:124`; `docs/agentes/regras-dominio.md` (Fila de notificação) |
| Admin/TI | Alertas de segurança e SRE | Slack (`SLACK_ALERT_WEBHOOK_URL`, opt-in) + in-app | [PARCIAL] (secret NÃO VERIFICADO) | `dispatch-critical-alert/index.ts` |

### 6.3 Integrações externas (terceiros)

| Serviço | Uso | Status |
|---|---|---|
| OpenRouter (IA) | coach, curso por IA, quiz por IA, churn, recomendação de trilha, risco de resgate | [PARCIAL] — edges deployadas em 14/11 (`docs/prod-readiness.md:155`), mas chamadas pelo front dependem da allowlist (valor em produção NÃO VERIFICADO); `ai-coach`/`trail-recommendations` chamam por `fetch` direto |
| Web Push (VAPID) | push de campanha, segurança, fila | [PARCIAL] (0 inscrições) |
| Resend | e-mail de novo dispositivo | [PARCIAL] (secret NÃO VERIFICADO) |
| Slack | alertas críticos e digest | [PARCIAL] opt-in |
| Upstash Redis | rate limit das edges | NÃO VERIFICADO (secret) |
| Sentry | erros front/edge | [REAL] código (`#482`); DSN NÃO VERIFICADO |
| Google OAuth (via Lovable) | login | NÃO VERIFICADO |
| Bitrix24, Evolution/WhatsApp, Bling, bancos, transportadoras, fornecedores | — | **inexistentes** |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

**Hoje (código da main):** o Task Gifts **não entra em nenhuma etapa do fluxo orçamento → pedido → OS → compra →
gravação → expedição → pós-venda.** Nenhum gatilho de outro sistema chega até ele e ele não devolve status a
ninguém. Ele é um sistema lateral, de **gente** (engajamento, aprendizagem, clima, reconhecimento).

Onde ele tocaria o dia a dia, se fosse operado:

1. **Admissão / cadastro** — admin (Gestão/RH) cria/convida o colaborador, atribui papel, departamento e cargo
   **à mão** (`/admin` → Usuários, Departamentos, Cargos). *Gatilho de entrada:* auto-cadastro ou admin. Sem
   ligação com a admissão no DP V3.
2. **Rotina diária do colaborador** — check-in no `/ponto` (XP de pontualidade), quiz do dia, missões do
   departamento, trilhas de treinamento (ex.: técnicas de gravação, onboarding por área — recomendação do
   projeto "TASK GIFTS" no Acervo), feed e kudos.
3. **Tarefas pontuadas** *(desenho, não ligado)* — modelos de tarefa por cargo gerariam `task_scores`; concluir
   no prazo daria XP/moedas, atraso/retrabalho tiraria pontos (ideia "tarefas atrasadas consomem pontos
   diariamente"). *Falta:* gerador de tarefas, tela do colaborador e qualquer fonte externa.
4. **Campanhas de vendas** — Comercial/gestão cria campanha; ao fim de período, alguém exporta vendas (hoje do
   Bitrix/Champions) para planilha e sobe em `/campanhas/:id`; o sistema rateia XP/moedas e ranqueia. *Quem:*
   admin + vendedores. **Conflita com Champions** (ranking/XP de vendedor).
5. **Gestão de pessoas** — gestor faz check-in 1:1, PDI, feedback 360, nine-box, plano de ação de clima, NR-1.
6. **Recompensa** — colaborador resgata prêmio na `/loja`; gestor/admin aprova (dupla se risco alto); admin
   compra/entrega **fora do sistema** e marca "entregue". *Saída:* nenhuma (sem Supply/Finance).
7. **Remuneração variável** — planejada (planilha "Software - Remuneração Variável"; campo Bitrix "REMUNERAÇÃO
   VARIÁVEL - TASK GIFTS R$" na SPA 1550 Recrutamento) e **inexistente** no código.

---

## 8. Planejado e não feito / lacunas / conflitos

**Lacunas de produto (código):**
1. **Sem fonte de tarefas**: API externa e webhook Bitrix apagados; nenhum job gera tarefas a partir de
   `position_task_templates`; `process_external_task`/`complete_external_task` ficaram sem porta de entrada.
2. **Sem tela de tarefas para o colaborador**: 5 hooks de tarefa sem consumidor (`usePositions.ts:160-267`). O
   nome do sistema promete algo que a UI não oferece.
3. **Webhooks de saída sem emissor**: eventos `task.completed`, `user.level_up` etc. só existem como sugestão na
   tela; nada dispara.
4. **Tela "Chaves de API" sem API**: gera chaves que nenhum endpoint aceita (`/admin/api-keys`).
5. **Cadastro de pessoas duplicado** em relação ao DP V3 (mestre de funcionários, DP-05) — sem sincronização,
   sem bloqueio por domínio.
6. **Loja sem integração** com Compras/Financeiro (prêmio físico/crédito é comprado e pago fora).
7. **Painéis com métrica fictícia** ainda presentes (`ExecutiveDashboard.tsx:36`); BI/relatórios marcados como
   fictícios na auditoria 2026-08 — correção NÃO VERIFICADA.
8. **Edges atrás da allowlist**: valor de `VITE_DEPLOYED_EDGE_FUNCTIONS` no Vercel NÃO VERIFICADO; se vazio, IA,
   push de campanha, alertas e `verify-ip` não saem do front (`edgeAvailability.ts:57`).
9. **Resto do Bitrix no banco**: `bitrix24_tokens`, `bitrix24_sync_mappings`, `bitrix24_webhook_logs`,
   `task_scores.bitrix_task_id/bitrix_metadata`, `positionsService.ts:456-485` (`createBitrixTaskScore`,
   `getBitrixTaskScore`) — TG-02 ("dependência de Bitrix sai na onda 4: feature flag → remover") está pendente.
10. **Planilhas do dono não implementadas**: os 14 baldes de prazo com alerta escalonado ao coordenador, o resumo
    paradas/execução/concluídas/pendências e as etiquetas (§4) não existem; a moeda "Gift Coin" virou "moedas".

**Riscos registrados no próprio repo (não detalhados aqui, só apontados):** incidente aberto do
`migrate-helper` expondo credencial de serviço em produção, com correção no PR #249 sem deploy por token de
deploy expirado (`docs/prod-readiness.md:12-14`, `docs/incidente-migrate-helper.md`); auditoria 2026-08 com
economia editável pelo cliente e 2FA contornável — parte corrigida depois (PRs #54, #86, #164, migration de
economia no servidor), estado atual NÃO VERIFICADO em produção.

**Conflitos de responsabilidade:**
- **Champions × Task Gifts (gamificação de vendas):** D24 manda a gamificação de vendas para o Champions, que já
  tem `salesperson_xp`, `xp_history`, `salesperson_badges`, `race_badges`, `ranking_notifications`
  (`Promo_Champions_V2.1` migrations, `358f1da2`). O módulo `/campanhas` do Task Gifts (meta de venda em R$,
  rateio por vendedor, ranking) é **sobreposição direta**.
- **DP V3 × Task Gifts (pessoas):** PDI, nine-box, feedback 360, clima, eNPS, NR-1, check-in 1:1, ponto e cargos
  aqui competem com o DP V3 (que absorve People Hub V2 e My Place V2 — decisões D25/D26). Não há fronteira
  escrita; NÃO VERIFICADO o que o DP V3 já cobre desses itens.
- **Apps donos × "tarefas"**: o plano proíbe usar o Task Gifts como caixa de aprovações operacionais; tarefas
  de robô do Bitrix vão para Finance (FI-06/FI-07), Lalamove (LA-01) etc.
- **Multiplixe V2 (LMS)**: o plano classifica `Multiplixe_V2` como plataforma de aprendizagem; o Task Gifts tem
  LMS próprio (trilhas, quiz, certificado, curso por IA) — sobreposição a decidir.

**Decisões do dono pendentes (plano `14-Segunda_onda.md` §5/§7):** TG-01 "decidir se o Task Gifts V2 continua
(tarefas internas sem dono de processo) ou é aposentado" — registrado depois como "não usar"; continuidade do
Task Gifts listada entre as decisões abertas; departamento dono "(a preencher)" no servidor.

---

## 9. Equivalente no Bitrix24

- **Módulo Tarefas do Bitrix24** (tarefas por responsável com prazo, criadas à mão ou por robô/BizProc, e pelo
  n8n "Bitrix - Criar tarefas" a cada 1 min — hoje **desligado**, `claude-planos-12-n8n.md:92`). O Task Gifts
  foi pensado para **pontuar** essas tarefas (webhook `ONTASK*` → XP), não para substituí-las; esse elo foi
  removido. As 17 tarefas de robô ainda abertas (Validar PIX, confirmar recebimento Lalamove — item BX-10,
  `claude-planos-13-Bitrix24.md:25`) vão para os apps donos, não para cá.
- As planilhas "Pipelines - Tarefas - *" (servidor, pasta Visão\Gestão\Departamentos) descrevem os filtros de
  prazo/etiquetas usados para tarefas por departamento — equivalentes a visões/filtros de Tarefas do Bitrix, sem
  contraparte no Task Gifts.
- Campo **"REMUNERAÇÃO VARIÁVEL - TASK GIFTS R$"** na SPA **1550 Recrutamento** (RH | Gestão de Talentos)
  (`claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md:1542`) — único rastro do Task Gifts dentro do Bitrix; indica
  que a remuneração variável gamificada fazia parte da proposta ao candidato. Sem equivalente no código.
- Nenhum funil/SPA de CRM é substituído por ele.

---

## 10. Fontes consultadas

**Repositório `~/projetos/Task_Gifts_V2` (`origin/main` 68b90332):** `AGENTS.md`; `README.md`; `ESTADO_ATUAL.md`
(auditoria 2026-08); `docs/prod-readiness.md`; `docs/agentes/edge-functions.md`, `regras-dominio.md`;
`docs/pendencias/_regras-de-negocio.md`; `src/App.tsx`; `src/lib/routes.ts`; `src/components/sidebar/menus.tsx`;
`src/lib/edgeAvailability.ts`; `src/pages/AdminPanel.tsx`, `Auth.tsx`, `ExecutiveDashboard.tsx`,
`WebhookSubscriptionNew.tsx`, `ApiKeysAdmin.tsx`; `src/services/positionsService.ts`, `campaignImportService.ts`,
`salesCampaignsService.ts`, `attendanceService.ts`, `purchaseGovernanceService.ts`, `apiKeysService.ts`;
`src/hooks/usePositions.ts`, `useAdminUsers.ts`; `src/components/admin/PositionsManager.tsx`,
`src/components/campaigns/CampaignImportDialog.tsx`; `supabase/config.toml`; `supabase/functions/*/index.ts`
(cabeçalhos, tabelas, URLs, env vars); `supabase/migrations/` (20251212191618, 20251212193329, 20251212195545,
20251213020807, 20251223002456, 20251223004907, 20260723130236, 20260727100045, 20260728183016,
20261109120000, 20261224110000, 20261228170000, 20261228290000 e varredura de `CREATE TYPE`/`status`/`cron.schedule`);
`.env.example` (sem valores secretos); histórico `git show e1b0f36` (poda) e `e1b0f36^` (edges Bitrix/external
removidas); branch `origin/contexto` (`docs/contexto/00-INDEX.md`, `supabase/README.md`, `stats.md`, `cron.md`,
`edge-functions.md`, `foreign-servers.md`, `errors.md`, `regras/07-REGRAS-DE-NEGOCIO.md`).

**Outros repos (git grep, só leitura):** `~/projetos/Promo_Champions_V2.1` (358f1da2), `Departamento_Pessoal_V3`,
`Zapp_Web_V2`.

**Docs extras:** `~/projetos/_docs/Task_Gifts_V2/MAPA-INTEGRACAO.md`, `EXECUCAO-29-10.md`.

**Acervo:** `~/Acervo-IA/sistemas/task-gifts/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/TASK GIFTS/overview.md`;
`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-00-README.md`,
`claude-planos-12-n8n.md`, `claude-planos-13-Bitrix24.md`, `claude-planos-14-Segunda_onda.md`,
`claude-planos-24-Auditoria_Bitrix_SPA_a_SPA.md`, `claude-planos-execucao-E16.md`; busca `buscar "task gifts" -n 20`.

**Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\`** (via `~/projetos/_tmp/claude/manual/ps/taskgifts-copia.ps1`,
saída `taskgifts-copia.out`, cópias em `ps/copias/taskgifts/`):
`Task Gifts\LEIA-ME.txt`; `Task Gifts\01 - Ideias e Requisitos\Funcionalidades\INVENTARIO_FUNCIONALIDADES.md`
(quase idêntico ao do repo — versão anterior com Bitrix24 CRM e API externa); `…\Gamificação - Treinamento -
Colaboradores\Aplicativo - Gamificação - Colaboradores - Modelagem.xlsx` (só lista de plataformas de referência:
gamefic.me, LudosPro, engage.bz, comunitive, humand, i9ação, polgo, TeamCulture);
`Task Gifts\Material 2026 (Projeto Bitrix)\task-gifts-main\` (`README.md` = template Lovable; `src/App.tsx` com 25
rotas incluindo `/bitrix24`; `supabase/config.toml` projeto `rvwpdecdopqqyvhdhsam` com `bitrix24-webhook`/`oauth`
sem JWT; 26 páginas, 9 edges, 30 migrations 2025-12-12…12-13 → **versão antiga (dez/2025) do V1 `task-gifts`**,
o "Bitrix" do nome é a página `Bitrix24CRM.tsx` + 3 edges Bitrix24); `Task Gifts\90 - Código - Versões Antigas\`
(cópias GitHub `task-gifts-main`, `artful-ace-main`, Lovable original `TASK GIFTS - V2` — só listadas);
`02 - Planos e Análises` e `03 - APIs e Integrações` **vazias**;
`Visão\Gestão\Departamentos\Departamento - Metas - Task Gifts\` (planilhas `00 - Task Gifts - Ideias.xlsx`,
`00 - Task Gifts - Ideias - Prêmios.xlsx`, `00 - Sistemas - Modelagem - Software - Incentivo.xlsx` e `…Remuneração
Variável.xlsx` — as duas últimas só listas de concorrentes/referências: ClickUp, Monday, Pipefy, incentivar.io,
Applause, Mereo, Splitc, TeamCulture…; imagens não lidas); `Visão\Gestão\Departamentos\Pipelines - Tarefas -
{Prazos - Departamentos, Prioridade, Resumo Geral - Departamentos, Status, Tags - Etiquetas, Tipo}.xlsx`.
Não abertos: `04 - Dados`, `_Credenciais`, PDFs/livros de gamificação.
