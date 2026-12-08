# Anexo — Tarefas, kanban e calendário em todos os sistemas (DD-88)

> Desenho, só leitura. Levantamento de 06/12/2026 nos clones `~/projetos/<Repo>` com `git -C … show/grep origin/main` (todas as `origin/main` de 05 ou 06/12/2026, exceto People Hub V2 de 08/11). Nenhum banco foi consultado; nada foi criado, alterado ou publicado nos repositórios.
> Marcas de estado: **[CONSTRUÍDO]**, **[CONSTRUÍDO, SEM TESTE]**, **[PARCIAL]**, **[A CONSTRUIR]**, **[DEFEITO]**. Sem evidência = **NÃO VERIFICADO**.

## 0. A decisão em uma página

**Decisão do dono (DD-88, 06/12/2026):** cada sistema tem um mini módulo de tarefas. Quando algo acontece (gatilho), o sistema cria a tarefa para o próximo colaborador. Exemplo: Compras comprou na XBZ → aparece "pagar fornecedor" no kanban do Financeiro, como hoje no Bitrix24. O dono pede três coisas: reaproveitar o código que já existe, usar os kanbans bons que já temos em todos os sistemas e juntar kanban, tarefas e calendário, ligados e automáticos.

**Complemento do dono (06/12/2026):** cada colaborador vê as suas tarefas **no sistema que usa no dia a dia**. As mesmas tarefas aparecem no **Zapp Web V2**, onde podem ser editadas e replicadas.

| Time | Sistema onde vê e faz as tarefas |
|---|---|
| Comercial (SDR, closer, coordenação) | Promo Champions V2.1 |
| Financeiro: três quadros, Contas a Pagar, Contas a Receber (inclui crédito e cobrança) e Faturamento | Promo Finance V2 |
| Compras | Promo Supply V2 |
| Artes: criação e fechamento de O.S. | Promo Design V2 |
| Gravação | Fast Gravações V2 (quadro Gravação) |
| Manuseio e embalagem (time próprio, separado da gravação) | Fast Gravações V2 (quadro Manuseio, com tarefas e gatilhos próprios) |
| Expedição, estoque e triagem | Estoki V2 |
| Logística | Loggi Flow V2 (Lalamove V2 por dentro) |
| RH e Departamento Pessoal | Departamento Pessoal V3 |
| **Todos: "Minhas tarefas" de todos os sistemas** | **Zapp Web V2** (cópia que se pode editar, sincronizada nos dois sentidos) |

**Os 6 pontos que decidem o desenho:**

1. **Componente único:** o módulo **Tarefas do Zapp Web V2**, chamado no código de "WorkItem" (nota 8,5 de 10). É o único que já é um módulo de tarefas completo: quadro, lista e agenda; regra de passagem entre colunas; lembretes com rotina automática; atualização ao vivo; RLS; chave contra duplicata; e 72 testes, de unidade e de ponta a ponta. Nele entram quatro peças de outros sistemas: colunas configuráveis (Champions), prazo e alerta (Supply), checklist (DP V3) e limite de cartões por coluna e raias (Fast). Detalhes na §1.4.
2. **Como compartilhar entre os ~15 repositórios:** uma **cópia versionada**. Um repositório-fonte `promo-tarefas` tem o código; um script copia esse código para `src/vendor/promo-tarefas/` de cada sistema e uma checagem de hash barra edição local. Não usamos pacote npm privado: os projetos Lovable e os builds da Vercel precisariam de token de registro em cada um dos 15 projetos, e o GitHub Actions dos repositórios privados está sem orçamento.
3. **Onde a tarefa vive:** a tarefa nasce e vive no **sistema dono** (o do time que faz o trabalho). O Zapp guarda uma **cópia editável**. Em conflito, **o sistema dono vence sempre**. Quem decide é um número de versão inteiro do dono; o `updated_at` não decide, porque os relógios dos sistemas podem estar diferentes.
4. **Quem é dono da regra gatilho→tarefa:** o **sistema que recebe a tarefa** (o de destino). Ele assina o evento, lê a regra na própria tabela e cria a tarefa. O sistema de origem só emite o evento da malha (Parte 7 §3). Contra duplicata: uma tarefa por (regra, evento) e por (regra, chave de negócio).
5. **Calendário:** prazos de tarefa no calendário do componente. A agenda de máquinas fica no **Fast**, que já tem agenda por máquina e por horário, com trava de conflito no banco. Os feriados e as horas úteis vêm de uma fonte só, o **DP V3**.
6. **Avisos** saem sempre pelo **Zapp**. O **Task Gifts** só lê as tarefas concluídas para dar pontos. Ele não cria tarefas, não guarda tarefas e não aprova nada.

---

## 1. Inventário do que já existe

### 1.1 Bibliotecas instaladas (`package.json` em `origin/main`)

| Biblioteca | Repositórios |
|---|---|
| `@dnd-kit/core` + `sortable` (arrastar) | Champions, Gifts, Supply, Design, Fast, Estoki, Loggi, Lalamove, Finance, DP V3, Hello, Visão, Sentinela, Lux, Sicoob, People Hub (16) |
| `@hello-pangea/dnd` (arrastar) | Zapp V2, Zapp V3, Loggi (Loggi tem as duas) |
| `react-day-picker` + `date-fns` (calendário simples, shadcn) | todos |
| FullCalendar, react-big-calendar, rrule, Gantt | nenhum |

Ninguém usa uma biblioteca pronta de calendário: todos os calendários foram feitos à mão sobre `date-fns`.

### 1.2 Kanbans

A nota vai de 0 a 10 e pesa seis coisas: se o componente serve para outros sistemas, os recursos, os testes e os tipos, a acessibilidade, o quanto depende do sistema onde está e o quanto atende a DD-88.

| # | Sistema · componente (arquivo:linha) | Biblioteca | Tabela | Recursos | Qualidade | Dependências do sistema | Nota |
|---|---|---|---|---|---|---|---|
| 1 | **Zapp V2 · Tarefas (WorkItem)**: `src/components/tasks/board/TasksBoardMode.tsx:1` (365 linhas), `BoardColumn.tsx`, `list/TasksListMode.tsx`, `agenda/TasksAgendaMode.tsx`; regras de estado em `src/hooks/tasks/workItemMachine.ts`, tipos em `workItem.types.ts:1-77`; ~9,7 mil linhas no total | `@hello-pangea/dnd` | `conversation_tasks`. Status `backlog/todo/doing/waiting/done/cancelled` (`supabase/migrations/20260928140000_tasks_unify_reminders_kanban.sql:56`); `position`, `remind_at`, `waiting_reason`, `started_at`, `status_changed_at` | Três modos (quadro, lista, agenda de 7 dias). Limite de cartões por coluna: "Fazendo" no máximo 3, "Aguardando" 5 (`workItem.types.ts` `WIP_LIMITS`). Motivo obrigatório para pôr em "Aguardando". Prioridade, prazo, lembrete e adiar. Ligação com o contato. Barra de filtros e de números. Atualização ao vivo. Aviso de prazo por rotina a cada minuto (`20260928140100_tasks_notify_due_cron.sql:6`). Chave contra duplicata `client_task_id` (`20261002411230_ia047_idempotencia_de_efeitos.sql:45`). "Promessa da conversa vira tarefa" (`src/components/inbox/contact-details/PromessaTarefaRascunho.tsx:1-17`). **Não tem:** delegar a outra pessoa (um gatilho grava responsável = quem criou, no mesmo arquivo de migration, passo 9), colunas configuráveis, checklist, comentários, anexos, recorrência e prazo em horas úteis | **72 testes** de unidade e de componente, mais 2 de ponta a ponta (`e2e/tarefas-quadro.spec.ts`, `tarefas-linha-de-base.spec.ts`). Tipos gerados do banco, sem `any` (`docs/design/TAREFAS_QUADRO_STATUS.md`, CP-B). Teclado (atalhos N/1/2/3), `aria` | Baixa: só `useMyWorkItems.ts` usa o Supabase; o resto é shadcn, `date-fns` e funções puras | **8,5** |
| 2 | **Fast · Kanban de jobs**: `src/pages/KanbanBoard.tsx:1-50` (579 linhas), `components/kanban/DroppableColumn.tsx`, `DraggableJobCard.tsx`, `KanbanFiltersBar.tsx`, `features/jobs/hooks/useKanbanDragDrop.ts` | dnd-kit, com teclado | `jobs` | Cinco colunas e três de exceção (pausado, atrasado, retrabalho), com limite por coluna (`KanbanBoard.tsx:39-50`). Raias. Filtros salvos no navegador (técnica, prioridade, máquina). Seleção em lote. Ações rápidas. Passagem de status validada (`assertTransition`). Barra de números. Conselheiro de IA. Atualização ao vivo | 1 teste (`src/pages/KanbanBoard.test.tsx`) | Alta: o cartão e as colunas são do "job" | **7,5** |
| 3 | **Champions · Funil + fila de tarefas**: `src/components/pipeline/PipelineBoard.tsx:1-60` (687 linhas); `src/components/tasks/TaskQueue.tsx` (391 linhas) | dnd-kit, com teclado | `pipelines` + `pipeline_stages` (colunas **guardadas no banco**: `src/hooks/useMultiplePipelines.ts:54`); `tasks` (tipo, prioridade, prazo, vendedor, venda, cliente); `task_assignments` (**recorrência** `recurrence_rule`, revisão, XP); `auto_task_queue_settings` (fila automática) | **Vários funis com colunas configuráveis**, probabilidade por etapa, saúde do funil, motivo de perda. Tarefas em colunas por prioridade. A função `trigger_generate_urgent_client_tasks` já cria tarefa por gatilho (`supabase/migrations/20260831163000_secure_churn_and_task_crons.sql:43`) | ~17 testes (`PipelineBoard.test.tsx`, `DealCard.test.tsx`…) | Média e alta: venda e vendedor | **7,5** |
| 4 | **DP V3 · Admissões**: `src/components/admissoes/AdmissoesKanban.tsx` (199 linhas); visual centralizado em `kanbanComum.ts:1-30` (527 linhas); Recrutamento `components/recrutamento/PipelineBoard.tsx`; `MedidasKanban.tsx`; `ferias/programacao/KanbanMes.tsx` | dnd-kit | `admissoes`, `workflows_definicoes/etapas` | O visual mais cuidado (padrão do "Dashboard Executivo"). **Checklist por etapa** com barra de progresso, pendência e protocolo | `AdmissoesKanban.test.tsx`, ponta a ponta `recrutamento-pipeline*.spec.ts` (23 testes da área) | Alta: admissão | **7,0** |
| 5 | **Supply · Kanban de solicitações e de compras**: `src/components/compras/SolicitacaoKanban.tsx`, `KanbanBoard.tsx`, `pages/kanban/KanbanWorkflow.tsx`; **regra de prazo** `src/lib/kanbanSla.ts:1-44` | dnd-kit | `solicitacoes`, `pedidos` | Alerta pela data de necessidade (vencida = vermelho; até 48 h = amarelo; sem data, conta a idade do cartão). Filtros e prioridade | 3 testes do kanban (`kanbanEntregaBloqueada`, `kanbanRecebimentoParcial`, `kanbanTypeGuards`) | Média | **6,5** |
| 6 | Loggi · `src/pages/KanbanEntregas.tsx` (546 linhas) | hello-pangea e dnd-kit | entregas | Atualização ao vivo, filtros | testes só do calendário | Alta | 6,0 |
| 7 | Gifts · `src/components/quotes/QuoteKanbanBoard.tsx` (431 linhas) | dnd-kit, com teclado | `quotes` | Orçamento por status | testes de teclado e acessibilidade | Alta | 6,0 |
| 8 | Brindes Sicoob · `ApprovalKanbanBoard.tsx`, `QuoteKanbanBoard.tsx` (cópia do Gifts) | dnd-kit | pedidos do portal | Aprovação | `kanban.spec.ts` | Alta | 5,5 |
| 9 | Finance · `src/components/contas-receber/ContasReceberKanban.tsx` (174 linhas) | não arrasta | `contas_receber` | Colunas por vencimento | `ContasReceberKanban.test.tsx` | Alta | 5,0 |
| 10 | Estoki · Gestão de tarefas `src/pages/GestaoTarefas.tsx` + `src/hooks/useTarefas.ts:21` + quadro genérico `src/components/ui/kanban/KanbanBoard.tsx:1-60`; quadro de lotes `pages/KanbanPipeline.tsx` | arrastar nativo do navegador | **`tarefas`** (tipos recebimento, triagem, armazenagem, expedição…: `src/types/tarefas.ts:2-11`; tabela em `supabase/migrations/20251216160741_…sql:33`) | Tarefa com tipo, status (inclui "bloqueada" e "atrasada"), prioridade e armazém. Quadro genérico simples | 1 teste (`KanbanBoard.test.tsx`) | Média | 5,0 |
| 11 | Lux · `src/components/lux/DealsView.tsx` | dnd-kit | negócios | Funil simples | NÃO VERIFICADO | Alta | 5,0 |
| 12 | Singu · `src/pages/Tarefas.tsx` (lista, sem quadro) e `components/deal-rooms/MilestoneKanban.tsx` | não arrasta | tarefas de follow-up | Atrasadas, concluir, reabrir | `create-task-contract.test.ts` | Média | 4,5 |
| 13 | Sentinela · `src/components/ui/KanbanBoard.tsx:1-40` (genérico: rótulos, responsável, prazo, limite) | arrastar nativo | — | Genérico, sem dado | sem teste | Baixa | 4,0 |
| 14 | Task Gifts · nenhum quadro. As funções de tarefa no banco não têm tela (`src/services/positionsService.ts:304,454` sem chamador) | — | `task_scores`, `position_task_templates` | — | — | — | 2,0 |

Repositórios sem kanban de tarefas: Design (só o painel), Lalamove, Hello, Visão, Fator X. **Promo Design V2 não tem quadro nenhum**, e é ele quem recebe a O.S.

### 1.3 Calendários e agendas

| Sistema · componente | O que faz | Qualidade | Nota |
|---|---|---|---|
| **Fast · agenda de máquinas**: `src/pages/WeeklyCalendar.tsx` (500 linhas, máquina × dia), `DailyCalendar.tsx`, `MonthlyCalendar.tsx`, `components/calendar/CalendarTimeline.tsx:28,99-156` (blocos de horário por máquina), `ConflictResolutionPanel.tsx`, `OptimizationAssistant.tsx`, exportação (`lib/calendarExports.ts`) | Agenda de **cada máquina por dia e por horário**. O job tem `scheduled_date`, `start_time` e `end_time` (`supabase/migrations/20251212212803_…sql:30-31`). **O banco recusa dois jobs na mesma máquina no mesmo horário** (`20260511192402_…sql:1-49` `check_job_overlap` + gatilho; corrigido em `20261118100000_fix_check_job_overlap_update_sem_mudanca.sql`) | `CalendarTimeline.test.tsx`, `OptimizationAssistant.test.tsx`, `calendarExports.test.ts` | **9,0** (recurso/máquina) |
| Champions · `src/components/calendar/ActivityCalendar.tsx` (325 linhas: mês, semana e dia, arrastar, iCal) + `pages/Agenda.tsx` (eventos da agenda) | Agenda de atividades do vendedor | NÃO VERIFICADO | 7,5 |
| Zapp · `components/tasks/agenda/TasksAgendaMode.tsx` (hoje mais 6 dias e atrasadas) + `schedule/ScheduleCalendarView.tsx` (mês, mensagens agendadas) + `integrations/GoogleCalendarIntegration.tsx` | Agenda pessoal de tarefas | testes do módulo Tarefas | 7,0 |
| Loggi · `src/pages/CalendarioLogistico.tsx` (coletas e entregas, `.ics`, teto por dia) | Calendário de coletas e entregas | ponta a ponta `calendar-teto-*.spec.ts` | 7,0 |
| Supply · `components/compras/DeliveryCalendar.tsx` | Entregas previstas dos fornecedores | `deliveryCalendarHelpers.test.ts` | 6,0 |
| DP V3 · `ferias/CalendarioFerias.tsx`, `turnos/CalendarioMensal.tsx`/`Semanal.tsx`, `treinamentos/AgendaSemanal.tsx` | Férias, turnos, treinamentos | `CalendarioFerias.test.tsx` | 6,5 |
| Singu, Sentinela, Hello, Visão | Datas importantes, follow-up, agenda de ligações | — | 4 a 5 |
| **Feriados e horas úteis** (base de qualquer prazo da RN-16) | **DP V3**: tabela `feriados` (`supabase/migrations/20251216170303_…sql:71`) + `eh_dia_util_br()` (`20261111000000_ferias_art145_antecipacao_oj123.sql:39`) + `ponto_rep_feriados`. **Gifts**: `business_calendar` (`20261120041000_production_lead_time_calendar.sql:44`) + tela `BusinessCalendarManager.tsx`. **Zapp**: horário de atendimento por conexão (`is_within_business_hours`). Hoje são três fontes diferentes. O Bitrix não serve de fonte: o calendário dele (expediente 8h–18h, seg–sex) traz só a lista de fábrica — 01/01, 04/07, 01/11 e 25/12 —, sem nenhum feriado brasileiro; nada é migrado dele (C9-A-17) (C9, v1.6) | — | — |

**Correção ao BX-B3 (item 8 e linha "Agenda de máquinas"):** o Fast **já agenda por horário**. O job tem início e fim, e o banco barra conflito na mesma máquina. Faltam três coisas: (a) as 50 estações do Booking do Bitrix cadastradas em `machines`; (b) o horário é texto `HH:mm`, sem fuso; (c) o horário útil de cada máquina. Na marca: agenda **[CONSTRUÍDO]**, cadastro das 50 estações **[A CONSTRUIR]**.

### 1.4 O escolhido: Tarefas do Zapp (WorkItem), com quatro peças de outros sistemas

**Por que o Zapp e não o Fast ou o Champions, que também têm nota alta:**

1. **É o único que já é um módulo de tarefas.** Os outros são quadros de um objeto de negócio (job, venda, admissão). O que a DD-88 pede é tarefa: título, responsável, prazo, estado, lembrete e origem.
2. **Tem mais testes que todos os outros juntos:** 72 testes, mais os de ponta a ponta. As regras de estado (`workItemMachine`), os filtros e os agrupamentos são funções puras e testadas, e servem a qualquer sistema sem mudança.
3. **Depende pouco do Zapp:** só um hook fala com o Supabase. Trocar a tabela é trocar esse hook.
4. **O complemento do dono põe "Minhas tarefas" no Zapp.** Se o componente é o mesmo no Zapp e nos sistemas donos, a tarefa aparece igual nos dois lugares e não se paga duas vezes pela mesma tela.
5. **O Zapp já resolve a duplicata** (`client_task_id`, índice único) e o aviso de prazo (rotina a cada minuto). Os dois são peças centrais da sincronia (§2.4).

**As quatro peças que entram nele (aproveitadas de outros sistemas, não reescritas):**

| Falta no Zapp | Vem de | O que muda |
|---|---|---|
| Colunas configuráveis por time | Champions: `pipelines` + `pipeline_stages` (`useMultiplePipelines.ts:54`) | Tabela `tarefa_quadros` e `tarefa_colunas`. Cada coluna aponta para um dos 6 status padrão, de modo que as regras de estado continuam valendo |
| Prazo e alerta | Supply: `src/lib/kanbanSla.ts` | Passa a contar **horas úteis** (feriados do DP V3) e ganha as faixas da régua de prazos da Parte 5.11: prestes a vencer, hoje, vencido, atrasado, risco iminente, +10, +15 e +30 dias |
| Checklist e progresso | DP V3: `kanbanComum.ts` (checklist por etapa) | Tabela `tarefa_checklist`. Item obrigatório pode impedir a conclusão |
| Limite por coluna, raias, ações em lote, filtros salvos | Fast: `KanbanBoard.tsx`, `KanbanFiltersBar.tsx` | O limite por coluna já existe no Zapp; vêm as raias (por responsável, prioridade ou pedido) e as ações em lote |
| Delegar, comentários, anexos, recorrência | os pedidos já registrados no próprio Zapp (`docs/pendencias/delegar-tarefa-a-outra-pessoa-assigned-to-res1.md`, `recorra-ncia-subtarefas-colunas-personaliza-veis-res2.md`); recorrência no formato do Champions (`task_assignments.recurrence_rule`) | Responsável deixa de ser igual a quem criou; nascem `tarefa_comentarios` e `tarefa_anexos` (Storage do sistema dono) |

**Arrastar:** a biblioteca `@hello-pangea/dnd` fica dentro do componente. Os 16 repositórios com dnd-kit não precisam mudar nada, e o quadro testado não é reescrito: a lógica de soltar já é uma função pura (`resolveDragEnd.ts`). Trocar para dnd-kit só se o tamanho do pacote baixado pesar. Essa decisão é técnica e não depende do dono.

---

## 2. Como reaproveitar sem fazer duas vezes

### 2.1 Como compartilhar entre os repositórios: cópia versionada

| Opção | Custo para começar | Manutenção | Por que fica ou sai |
|---|---|---|---|
| Pacote npm privado (GitHub Packages) | Médio: publicar, guardar token nos 15 projetos da Vercel e no Lovable | Cada versão exige trocar o número nos 15 `package.json` | **Sai.** O Lovable e a Vercel precisam de token de registro em cada projeto; o Actions dos repositórios privados está sem orçamento; um token espalhado em 15 lugares é risco |
| Monorepo | Muito alto: juntar 15 repositórios, 15 bancos e 15 deploys | — | **Sai.** Mudança de arquitetura que nada justifica |
| Submódulo ou subtree do Git | Baixo | Frágil no Lovable e na Vercel; agente esquece de atualizar | **Sai** |
| **Cópia versionada** | **Baixo:** 1 repositório-fonte, 1 script e 1 checagem | Cada versão abre 1 PR por sistema, automatizado pelo agente | **Escolhida:** funciona no Lovable, na Vercel e no build local sem nenhum token |

**Como funciona:**

1. Repositório-fonte `adm01-debug/promo-tarefas` (privado), com:
   - `src/` (componentes e hooks, sem Supabase direto);
   - `adapter.ts` (a interface que cada sistema implementa: ler, gravar, assinar ao vivo);
   - `sql/` (a migration modelo das tabelas);
   - `edge/` (as funções `tarefas-api` e `tarefas-inbox` para Deno);
   - testes;
   - `VERSION`.
2. Cada sistema recebe `src/vendor/promo-tarefas/` (e `supabase/functions/_shared/promo-tarefas/`) com um arquivo `.promo-tarefas.lock`: versão e hash.
3. `scripts/check-promo-tarefas.mjs` em cada repositório recalcula o hash e **reprova a checagem de PR se alguém editar a cópia**. Mudança só pelo repositório-fonte.
4. Adaptação local (cores, nome dos times, ícones) só por configuração (`tarefas.config.ts`), nunca na cópia.
5. **Custo estimado (relativo):** montar o repositório-fonte a partir do Zapp é 1 unidade; cada sistema novo é 0,3 unidade; cada atualização posterior, 15 PRs mecânicos.

### 2.2 Modelo mínimo da tarefa (mesmo nome de coluna em todos os sistemas)

Tabela `public.tarefas` no banco do **sistema dono**, criada pela migration modelo com GRANT, RLS e policies juntos. No Zapp, a mesma forma vive na cópia (§2.4).

| Campo | Tipo | Regra |
|---|---|---|
| `id` | uuid | Identificador da tarefa no sistema dono |
| `sistema` | texto | `finance`, `supply`, `fast`, `champions`, `design`, `estoki`, `loggi`, `dp`, `zapp` (tarefa pessoal) |
| `tipo` | texto | Do catálogo de cada sistema, por exemplo `pagar_fornecedor`, `analisar_credito`, `fechar_os` |
| `titulo`, `descricao` | texto | Título gerado pela regra; pode ser editado se o tipo deixar |
| `responsavel_id` | uuid | **Colaborador do DP V3** (`colaboradores.id`, `Departamento_Pessoal_V3/supabase/migrations/20250102000000_dp_production.sql:4`). Nunca o usuário de login local. Ligação login → colaborador: tabela `acesso_usuario` + função `tarefas_meu_colaborador_id()`, que devolve nulo para conta inativa ou vencida (= sem acesso); decisão técnica de 06/12, já no `promo-tarefas` (`README.md:51`, `sql/promo_tarefas_modelo.sql:46`) |
| `time_id` | texto | Departamento da taxonomia do DP V3 (Parte 4.0) |
| `criado_por_id` | uuid ou nulo | Colaborador do DP V3; nulo quando foi uma regra |
| `quadro_id`, `coluna_id`, `posicao` | uuid, uuid, int | Quadro e coluna do time |
| `status` | enum | `backlog`, `todo`, `doing`, `waiting`, `done`, `cancelled` (os mesmos do Zapp) |
| `motivo_espera` | texto | Obrigatório em `waiting` |
| `prioridade` | enum | `low`, `medium`, `high`, `urgent` + etiquetas (Urgente, Alta prioridade, Atrasado, Evento) |
| `prazo` | timestamptz | Calculado pela regra em **horas úteis** (RN-16) |
| `sla_horas_uteis` | numeric | O prazo da regra, para medir atraso |
| `inicio_previsto`, `fim_previsto`, `recurso_id` | timestamptz, timestamptz, uuid | Para aparecer no calendário (máquina, sala, veículo) |
| `origem_evento`, `origem_evento_id` | texto, uuid | Evento da malha (ex.: `pagamento.solicitado`) e o id do evento |
| `ref_tipo`, `ref_id`, `pedido_id`, `item_id`, `os_id`, `compra_id` | texto e uuid | **Identificadores universais** (Parte 2.5): o que a tarefa toca |
| `regra_id` | uuid | Regra que criou a tarefa (nulo se foi manual) |
| `tarefa_mae_sistema`, `tarefa_mae_id` | texto, uuid | A tarefa da qual esta foi replicada (§2.4.4) |
| `conclusao` | enum | `manual` (qualquer lugar) · `por_evento` (só fecha quando o evento chega) · `no_dono` (só pela tela do sistema dono) |
| `evento_conclusao` | texto | Ex.: `pagamento.efetuado` com a mesma `compra_id` e parcela |
| `campos_travados` | text[] | O que o Zapp não pode mudar (§2.4.5) |
| `versao` | bigint | Sobe 1 a cada mudança no dono. **É quem decide conflito** |
| `chave_idempotencia` | texto único | `regra_id:evento_id` ou `regra_id:chave_de_negocio` |
| `created_at`, `updated_at`, `iniciada_em`, `concluida_em`, `status_mudou_em` | timestamptz | Igual ao gatilho do Zapp (`20260928140000_…sql`, passo 8) |

Tabelas ao lado:

- `tarefa_checklist` (item, obrigatório, feito por, quando);
- `tarefa_comentarios` (autor do DP V3, texto, menções);
- `tarefa_anexos` (caminho no Storage do dono, tipo e hash);
- `tarefa_eventos` (histórico e fila de saída, com `seq`);
- `tarefa_quadros` e `tarefa_colunas`;
- `regras_tarefa` (§2.3);
- `tarefa_recorrencias` (regra no formato RRULE, próxima data).

### 2.3 Como o gatilho cria a tarefa

```
Sistema de origem                         Sistema de destino (dono da tarefa e da regra)
───────────────────────                   ─────────────────────────────────────────────
grava o fato (ex.: compra)                 tarefas-inbox (Edge Function)
  └► outbox (Parte 7) ──── POST assinado ──►  1. confere a assinatura HMAC x-webhook-signature + x-timestamp
       evento_id, tipo, payload                2. guarda o evento_id (repetido = responde 200 e não faz nada)
       ids universais                          3. lê regras_tarefa ativas para este tipo de evento
                                               4. avalia a condição (ex.: valor <= 5000)
                                               5. monta a tarefa: título, time, responsável, prazo em horas úteis, checklist
                                               6. INSERT … ON CONFLICT (chave_idempotencia) DO NOTHING
                                               7. grava tarefa_eventos 'tarefa.criada' ► fila para o Zapp
```

- **Dono da regra:** o sistema de **destino**, porque é o time que faz o trabalho que sabe o prazo, o responsável e o checklist. Quem pode mudar: o **coordenador do time de destino** (pela tela "Regras" do componente, com registro de quem mudou) e a TI. O sistema de origem não sabe que tarefas o seu evento gera e só garante o evento.
- **Campos da regra:**
  - `evento`;
  - `condicao` (lista simples campo, operador e valor; sem código livre);
  - `tipo` e `titulo_modelo` (com marcadores `{fornecedor}`, `{pedido}`, `{valor}`);
  - `time_id`;
  - `responsavel` (`fixo`, `papel` como "coordenador do time", `rodizio` no time, `carteira` como "vendedor dono do cliente no Singu" ou `regra_alcada`);
  - `sla_horas_uteis` (ou `prazo_campo`, por exemplo o vencimento da parcela);
  - `checklist_modelo`;
  - `conclusao` e `evento_conclusao`;
  - `prioridade`;
  - `ativa`.
- **Contra duplicata (três travas):** (1) o `evento_id` fica guardado em `tarefa_inbox` com chave única (o mesmo padrão de `Promo_Supply_V2/supabase/functions/_shared/idempotency.ts:2-79`); (2) a tarefa tem `chave_idempotencia` única = `regra_id:chave_de_negocio` (ex.: `compra_id:parcela`), de modo que dois eventos diferentes do mesmo fato não geram duas tarefas; (3) a conclusão por evento é idempotente: tarefa já concluída ignora o segundo `pagamento.efetuado`.
- **Fechar sozinha:** se a regra tem `evento_conclusao`, o inbox procura a tarefa aberta com a mesma chave de negócio e a conclui (ex.: `pagamento.efetuado` fecha "Pagar fornecedor" e abre "Enviar comprovante" no Supply).
- **Sem evento, sem tarefa:** quase todos os eventos da malha estão **[A CONSTRUIR]** (Parte 7 §3: 27 de 45). A regra existe na tabela, mas só dispara quando o evento nascer. Não se cria tarefa lendo o banco do outro sistema.

### 2.4 "Minhas tarefas" no Zapp e a sincronia nos dois sentidos

#### 2.4.1 Onde fica

No **Zapp Web V2**, no módulo Tarefas que já existe (§1.2, linha 1), com um seletor de origem: "Todos", "Finance", "Supply" e assim por diante. Cada sistema dono mostra no próprio menu o quadro do time e as tarefas da pessoa, com o **mesmo componente**. O Zapp é a única tela que junta as tarefas de todos os sistemas.

#### 2.4.2 Cópia no Zapp

A tabela `conversation_tasks` ganha:

- `sistema_dono` (`zapp` para a tarefa pessoal);
- `tarefa_dono_id`;
- `versao_dono`;
- `campos_travados`;
- `conclusao`;
- `link_dono` (atalho de volta para o sistema dono);
- `sincronia` (`ok` ou `pendente_envio`).

Índice único em (`sistema_dono`, `tarefa_dono_id`). A tarefa pessoal do Zapp continua como está hoje.

#### 2.4.3 Sentidos, eventos e quem vence

| Sentido | Mecanismo | Eventos ou comandos |
|---|---|---|
| Dono → Zapp | O dono grava em `tarefa_eventos` e envia assinado para `zapp/tarefas-inbox`. O Zapp aplica só se `versao > versao_dono` (evento atrasado ou repetido é descartado) | `tarefa.criada`, `tarefa.atualizada` (campos alterados + versão), `tarefa.concluida`, `tarefa.cancelada`, `tarefa.reaberta`, `tarefa.comentada`, `tarefa.checklist` |
| Zapp → dono | O Zapp **não grava na tarefa do dono**: envia um **comando** para `dono/tarefas-api` com `versao_esperada`, o colaborador que agiu (DP V3) e `comando_id` (contra duplicata) | `tarefa.alterar`, `tarefa.mover`, `tarefa.comentar`, `tarefa.checklist.marcar`, `tarefa.concluir` (se `conclusao = manual`), `tarefa.criar` (replicar) |
| Resposta | O dono aplica, sobe a versão e devolve o estado novo, que segue também como `tarefa.atualizada` para os outros espelhos | — |

- **Quem vence:** **o sistema dono, sempre.** Se `versao_esperada` é diferente da versão atual, o dono responde `409` com o estado atual. O Zapp desfaz a mudança otimista (o hook já faz isso: `useMyWorkItems`, `onError` restaura o snapshot), mostra "Alterada no Finance às 14:32 por …" e oferece "reaplicar a minha mudança" em 1 clique, sobre a versão nova.
- **`updated_at` não decide:** os relógios dos 15 sistemas não estão sincronizados. Ele só aparece na tela.
- **Fora do ar:** se o dono não responde, a mudança fica `pendente_envio` no Zapp (com selo no cartão) e é reenviada com o mesmo `comando_id`. Nada é dado como feito sem a confirmação.
- **Comentários e checklist** também vivem no dono. O Zapp mostra e envia, mas não guarda uma cópia que se possa editar.

#### 2.4.4 O que é "replicar"

1. **Na conversa** (cliente, fornecedor ou colega), o atendente escolhe "Criar tarefa para…" e indica o time de destino (pela tabela da §0) e, se quiser, o colaborador. O Zapp envia `tarefa.criar` ao **sistema do time de destino**, com:
   - `origem = {tipo: 'zapp.conversa', conversa_id, mensagem_id}`;
   - os ids universais que a conversa já conhece (pedido, orçamento, empresa do Singu);
   - `chave_idempotencia = hash(conversa_id, mensagem_id, destino, texto original)`, o mesmo padrão de `src/lib/tasks/promiseTaskKey.ts`.

   A tarefa nasce no sistema de destino (passa a ser dele) e volta ao Zapp como cópia.
2. **A partir de uma tarefa**, "Replicar para outro time ou colaborador" cria uma tarefa **filha** no sistema do destino, com `tarefa_mae_*` preenchido. A mãe mostra as filhas e o estado de cada uma. Concluir a filha não fecha a mãe, a menos que a mãe tenha o item de checklist "aguardar filhas".
3. **Duplicar para mim** cria uma cópia pessoal (`sistema_dono = zapp`), ligada à original só como referência.

Replicar **nunca move** a tarefa: a original fica onde está.

#### 2.4.5 O que não se edita no Zapp (fica travado e mostra "Abrir no sistema")

| Tarefa ou campo | Por quê | Onde se faz |
|---|---|---|
| Aprovar pagamento com alçada (Clarkson até R$ 5.000; Danila acima), marcar pago, anexar comprovante, escolher a chave PIX | Controle contra fraude (DD-43, Parte 5.13): Compras não vê a visão do Financeiro | **Finance**: `conclusao = por_evento` (`pagamento.efetuado`) |
| Aprovar ou reprovar crédito, mudar limite | RN-07..RN-10 | Finance `/credito` |
| Aprovar desconto acima da alçada | Alçada do coordenador comercial (plano CH-81) | Champions ou Gifts |
| Confirmar recebimento, triagem, contagem | Exigem a contagem no sistema | Estoki |
| Aprovar primeira peça, aceitar ou devolver O.S. | DD-39/40, com foto e registro | Fast / Design |
| Emitir NF, despachar | Ato fiscal ou logístico | Finance / Estoki / Loggi |
| Em **qualquer** tarefa criada por regra: prazo da regra, tipo, ids universais, regra de origem e valor | O prazo da regra mede o atraso; mudá-lo apagaria o "Atrasado" | Só o coordenador do time, no sistema dono, com motivo |
| Responsável | Pode ser reatribuído no Zapp **só** por quem é coordenador daquele time no DP V3; o dono confere de novo | Zapp ou dono |

Tudo o que não está acima pode ser editado no Zapp: título (se o tipo deixar), descrição, prioridade, etiquetas, coluna (se a passagem é permitida), comentários, checklist sem trava, lembrete pessoal e "aguardando" com motivo.

#### 2.4.6 Permissões (RN-30)

- **Quem vê:** o colaborador vê no Zapp as tarefas em que é responsável. O **coordenador** vê as do seu time. A **diretoria** vê todas. O time e o cargo vêm do DP V3, porque o perfil do Zapp vem do cargo (RN-30, Parte 5.10).
- **Assinatura:** cada mensagem e cada comando é assinado com o segredo do par "sistema → Zapp" e "Zapp → sistema", guardado como segredo do serviço, nunca no código.
- **O dono confere sempre** se o colaborador que agiu pode fazer aquilo. Ele não confia só no Zapp.
- **Dados de outro time:** a cópia no Zapp leva só título, prazo, estado, ids e o link. Valor e dados de fornecedor de uma tarefa do Financeiro só aparecem para quem é do Financeiro, porque o dono manda `campos_visiveis` por papel.

### 2.5 Calendário

- **Agenda do colaborador** (Zapp e cada sistema dono), feita a partir do `TasksAgendaMode` do Zapp: prazos das tarefas, lembretes, `inicio_previsto`/`fim_previsto`, e reuniões do Google Agenda pela integração que já existe no Zapp (`GoogleCalendarIntegration.tsx`). Vista de mês, semana e dia aproveitada do `ActivityCalendar.tsx` do Champions (já arrasta e exporta iCal).
- **Agenda de recursos**: fica no **Fast** (`WeeklyCalendar.tsx`, `CalendarTimeline.tsx`, trava `check_job_overlap`). A tarefa "Agendar gravação" (regra 25 da §3) abre a agenda da máquina. Quando o job ganha máquina e horário, `fim_previsto` e `recurso_id` vão para a tarefa e ela aparece na agenda do colaborador. As **50 estações** do Booking do Bitrix (15 tipos, BX-B3 §2.10) entram como cadastro de `machines` no Fast **[A CONSTRUIR]**. Também falta guardar o horário com fuso e o horário útil de cada máquina.
- **Data-limite de entrega e de envio** (os 2 calendários do Bitrix): são prazos do pedido. Champions para a entrega e Loggi para o despacho, mostrados como eventos na agenda do vendedor e da logística (BX-B3 regra 11).
- **Feriados e horas úteis: fonte única no DP V3** (tabela `feriados` + `eh_dia_util_br`). O componente traz `horasUteis.ts` (função pura), com a lista copiada por evento `calendario.feriado.*` ou lida da API do DP V3. O `business_calendar` do Gifts e o horário de atendimento do Zapp passam a ler dessa fonte. Isso cumpre a regra "horas úteis seguem o mesmo calendário de feriados em todos os sistemas" (Parte 5.11).

### 2.6 Avisos (sempre pelo Zapp)

- O **dono** calcula a faixa do prazo (régua da Parte 5.11). O **Zapp** avisa, pela mensagem interna ao colaborador e pela notificação na tela. A rotina que já existe (`notify_due_tasks`, a cada minuto) passa a cobrir as cópias.
- **Quem recebe o alerta, por faixa:** prestes a vencer (2 dias antes) → responsável. Hoje e vencido → também o coordenador. Atrasado (+2 dias) e risco iminente (+3) → também a direção. +10, +15 e +30 dias → coordenador e direção. Estourar um dos quatro prazos da RN-16 → alerta ao gestor da área, e o item fica "Atrasado" na linha do tempo do pedido.
- **Horários:** aviso interno não segue a janela da RN-17, que é para o cliente. Aviso fora do expediente do colaborador fica para a próxima hora útil, exceto para o que é urgente.

### 2.7 O que fica com o Task Gifts

- **Só lê** `tarefa.concluida` e `tarefa.cancelada`. Uma assinatura só, vinda do Zapp, que já junta as tarefas de todos os sistemas. Com isso dá pontos: concluída no prazo soma; atrasada **perde pontos por dia** (planilha do dono "Tarefas atrasadas consomem pontos diariamente"); concluída antes do prazo dá bônus.
- **Não cria tarefas, não guarda tarefas e não aprova nada** (plano 14: o Task Gifts não é caixa de aprovações). A gamificação de **vendas** continua no Champions (D24); o Task Gifts não pontua venda, para não contar duas vezes.
- **Usa o colaborador do DP V3:** o cadastro de pessoas próprio do Task Gifts passa a ler o DP V3 (ponto 5 das lacunas do dossiê).
- **Recupera o que já existe e está parado:** `task_scores` (trocar `bitrix_task_id` por `sistema` + `tarefa_id`) e `position_task_templates`. Os modelos de tarefa por cargo, diários, semanais e mensais, viram **regras recorrentes no sistema dono do cargo**, não no Task Gifts.

### 2.8 Quadros de cada sistema (decisões do dono de 06/12)

Cada quadro é uma linha de `tarefa_quadros` do sistema dono, com time próprio (DP V3), colunas próprias e regras próprias. O colaborador vê o quadro do seu time no sistema e as suas tarefas também no Zapp.

| Sistema | Quadro (time) | O que cai nele (regras da §3) |
|---|---|---|
| **Promo Finance V2** | **Contas a Pagar** | Pagar fornecedor: sinal e parcelas (regra 1), com alçada Clarkson até R$ 5.000 / Danila acima. Pagar saldo do fabricado depois da triagem aprovada (regra 24, DD-48). Pagar frete (P41). Validar troca de chave PIX. Contas a pagar da semana (segunda, 07 h). Boleto a pagar vencendo |
| Promo Finance V2 | **Contas a Receber** | Analisar crédito (regra 9). Emitir boleto e cobrar o sinal quando o pedido é formalizado com crédito aprovado (regra 13). Cobrança de boleto do cliente 1 dia antes, no dia e em atraso, com aviso ao cliente e ao vendedor da carteira (regra 31, DD-42). Baixa e conciliação (P40) |
| Promo Finance V2 | **Faturamento** | Faturar e emitir NF quando o pedido está pronto para expedir (regra 28). **É o portão do Finance: sem `nf.autorizada` o Estoki e o Loggi não despacham.** Enviar NF de venda e boleto depois da entrega (regra 30). Entregues sem faturamento (relatório semanal, DD-42) |
| **Fast Gravações V2** | **Gravação** | Aceitar ou devolver O.S. (regra 18). Agendar a gravação por máquina e horário (regra 25). Primeira peça. Perdas → reposição |
| Fast Gravações V2 | **Manuseio** (time próprio) | Manusear, embalar e montar kit quando a gravação termina (regra 26), com checklist de embalagem (a tabela `packaging_checklist_items` já existe). Ao terminar, a tarefa de expedição nasce no Loggi (regra 27) |
| Promo Supply V2 | Compras | Cotar e comprar, liberar compra do fabricado, enviar comprovante, comunicar ocorrência ao fornecedor (OCF), acompanhar o fornecedor |
| Promo Champions V2.1 | Comercial | Lead, follow-up, desconto, crédito reprovado, formalização, cadastro, primeira peça, pós-venda |
| Promo Design V2 | Criação · Fechamento de O.S. | Layout e mockup (8 h úteis); fechar O.S. |
| Estoki V2 | Expedição Entrada · Triagem · Expedição Saída | Receber, triar, romaneio, despachar depois da NF |
| Loggi Flow V2 | Logística | Data-limite de despacho, coleta, expedição e transporte, rastreio |
| Departamento Pessoal V3 | DP / RH | Admissão, desligamento, acessos, férias |

---

## 3. As primeiras regras gatilho → tarefa (31, pela jornada P01–P45)

Estado da regra = estado do **evento** que a dispara (Parte 7 §3) **e** do lugar onde a tarefa cai. "Prazo" com RN-16 é regra do dono; os outros são proposta, marcada como tal.

| # | Passo | Origem → evento | Tarefa criada (sistema dono) | Time / responsável | Prazo | Estado no código (evidência) |
|---|---|---|---|---|---|---|
| 1 | P23 | **Supply → `pagamento.solicitado`** (compra emitida; uma solicitação por compra, com todas as parcelas) | **"Pagar fornecedor {fornecedor} — OC {n}, parcela {k}"** no quadro Contas a Pagar do **Finance**. Fecha com `pagamento.efetuado` + comprovante (`conclusao = por_evento`) | Financeiro – Contas a Pagar. **Até R$ 5.000: Clarkson Gabriel** (Analista Financeiro). **Acima de R$ 5.000: Danila Silva** (Coord. Financeira). A alçada vale sobre o total da OC e a soma do dia do mesmo fornecedor (DD-43) | Aprovação: 2 h úteis (RN-16). Pagamento: vencimento da parcela; saldo do fabricado só depois de `triagem.ok` (RN-21) | **[A CONSTRUIR]**. Evento inexistente (malha #16). Hoje o Supply cria o pagamento **dentro dele mesmo** (`Promo_Supply_V2/supabase/migrations/20261113122251_fix_gatilhos_solicitacao_pagamento_orcamento.sql:228` `auto_create_pagamento_on_delivery`). Finance: alçada de 1 aprovador a partir de R$ 5.000 **[PARCIAL]** (`Promo_Finance_V2/src/components/contas-pagar/__tests__/RegistrarPagamentoDialog.alcada.test.tsx:139`), sem a divisão Clarkson/Danila e sem a soma do dia |
| 2 | P23 | Finance → `pagamento.efetuado` (com comprovante) | "Enviar comprovante ao fornecedor pelo Zapp (uma vez)" no **Supply** | Compras: comprador da OC (DD-43) | Proposta: 4 h úteis | **[A CONSTRUIR]** (malha #17) |
| 3 | P04/P05 | Site, Hello ou Zapp → `lead.criado` (Singu deduplica) | "Distribuir lead" no **Champions** | Coordenador comercial (fila única, RN-06) | Proposta: 1 h útil | **[A CONSTRUIR]** (`lead.criado` não aparece em nenhum lugar: BX-B3 §3) |
| 4 | P05 | Champions → `lead.atribuido` | "Primeiro contato com {empresa}" | Closer atribuído | **1 h útil** (RN-16) | **[PARCIAL]**: monitor de prazo com padrão de 24 h (`Promo_Champions_V2.1/src/components/analytics/LeadSLAMonitor.tsx:40`), não 1 h; sem evento |
| 5 | P08 | Gifts ou Champions → `layout.solicitado` | "Criar layout/mockup — orçamento {n}" no **Design** (um por produto, BX 4776) | Coord. de Criação (Heloisa Santos) distribui → Designer | **8 h úteis** (RN-16); 4 h sem designer → alerta à coordenação | **[A CONSTRUIR]** (malha #5; prazo de layout sem resultado no Design: BX-B2 #26). O Design não tem quadro |
| 6 | P09 | Design → `layout.entregue` | "Revisar layout e enviar ao cliente" no **Champions** | Closer do orçamento | Revisão da coordenação 2 h / dúvida do executivo 4 h (DD-84, pendente) | **[A CONSTRUIR]**: evento inexistente; `mockup.aprovado` **[PARCIAL]**, grava o token sem avisar ninguém (`Promo_Design_V2/src/features/mockup/pages/ClientApprovalPage.tsx:6`) |
| 7 | P07 | Gifts → `orcamento.pendente_aprovacao` (desconto acima da alçada) | "Aprovar desconto — orçamento {n}" (`conclusao = no_dono`) | Coordenador comercial | 2 h úteis (plano CH-81) | **[PARCIAL]**: o status existe no Gifts (`Promo_Gifts_V4/src/components/quotes/QuoteBuilderSummaryColumn.tsx:56`); evento e tarefa não existem |
| 8 | P12 | Champions → `orcamento.enviado` | "Follow-up do orçamento {n}". Recorrente: 4 h, 24 h e 48 h conforme a prioridade; aviso no 5º dia; para no 7º (RN-05) | Closer | 4 h / 24 h / 48 h (plano-D3) | **[PARCIAL]**: cadência `quote_followup` (`Promo_Champions_V2.1/src/components/cadences/quote/EnrollQuoteCadenceDialog.tsx:30`); o 4852 do Bitrix nunca é disparado (BX-B2) |
| 9 | P16 | Champions → `credito.solicitado` | "Analisar crédito — {cliente}" no **Finance** (`conclusao = no_dono`) | Analista de crédito (Larissa Silva) | **2 h úteis** (RN-16) | **[PARCIAL]**: evento **[CONSTRUÍDO]** e fila **Clientes › Análise de crédito** existe (rota `/clientes/analise-credito`, `Promo_Finance_V2/src/routes/financeiroRoutes.tsx:175`; decisão e aviso ao Champions em `src/hooks/useAnalisesCredito.ts:146-175`); falta a fila virar tarefa com prazo de 2 h e cópia no Zapp |
| 10 | P16 | Finance → `credito.decidido` (reprovado) | "Crédito reprovado: negociar pagamento antecipado" no **Champions** | Closer | Proposta: 4 h úteis | **[CONSTRUÍDO, SEM TESTE]** para o evento (malha #11); o caso "reprovado" não tem fluxo |
| 11 | P17 | Finance → `credito.decidido` (aprovado) | "Formalizar pedido por e-mail corporativo do contato" (RN-24) | Closer | Proposta: mesmo dia útil | **[A CONSTRUIR]** (P17) |
| 12 | P15 | Champions → `pedido.criado` com cadastro incompleto | "Completar dados de faturamento e entrega (Singu)" | Closer | Proposta: 4 h úteis | **[A CONSTRUIR]**: o pedido não tem endereço de entrega (BX-B2 #28) |
| 13 | P19 | Champions → `pedido.formalizado` (com `credito.decidido` aprovado) | "Emitir boleto e cobrar o sinal (50% para cliente novo, RN-07..09) e lançar títulos a receber" no quadro **Contas a Receber** do **Finance**. Produção só com o sinal | Financeiro – Contas a Receber | Proposta: 1 dia útil | **[A CONSTRUIR]** na `main`; PRs abertas Champions #1079 e Finance #750/#776 — a #770 foi fechada sem merge em 06/12 (malha #9) |
| 14 | P19 | Champions → `pedido.formalizado` | "Definir data-limite de despacho" no **Loggi** | Logística | Proposta: 1 dia útil | **[A CONSTRUIR]** (P19) |
| 15 | P20 | Champions → `os.aberta` (`pedido.item.criado`) | "Fechar O.S. do item {item}" no **Design** (fabricado personalizado: antes da compra) | Coord. de Arte-Final | Mesmo dia útil (C2-10, a confirmar) | **[A CONSTRUIR]** (malha #12) |
| 16 | P21 | Champions → `pedido.criado` (item liberado) | "Cotar e comprar {item} (+2%, ou +3% em vidro e porcelana)" no **Supply** | Analista de Compras | **8 h úteis** para a cotação (RN-16) | **[PARCIAL]**: chega ao Supply, um por item, sem valor nem prazo; 284 itens parados na triagem (malha #9); a regra do +2% não existe (BX-B2 #24) |
| 17 | P20→P21 | Design → `os.fechada` | "Liberar compra do fabricado — O.S. {n}" no **Supply** | Analista de Compras | Mesmo dia útil (C2-10, a confirmar) | **[PARCIAL]**: o envio do Design ao Supply foi desligado de propósito em 03/12 (malha #13, PND-10) |
| 18 | P20→P31 | Design → `os.fechada` | "Aceitar ou devolver O.S. {n}" no **Fast** (`conclusao = no_dono`) | Coord. de Gravação | Proposta: 4 h úteis | **[PARCIAL]**: exercitado em 24/11 sem arte, mockup nem nº do pedido (malha #13) |
| 19 | P24 | Supply → `compra.primeira_peca_pronta` | "Aprovar primeira peça — {item}" (uma no Champions, uma no Design; o cliente também quando marcado: DD-39/40) | Closer + Coord. de Criação | Proposta: 4 h úteis | **[A CONSTRUIR]** (malha #23) |
| 20 | P25 | Supply → `compra.coleta_autorizada` | "Planejar coleta (modal)" no **Loggi** | Logística | Proposta: 4 h úteis | **[A CONSTRUIR]** (malha #18) |
| 21 | P28 | Loggi → `coleta.realizada` | "Receber e conferir volumes da OC {n}" no **Estoki** (herda o robô 1534 "Confirmar o Recebimento") | Expedição – Entrada | Aceite 15 min (RN-35); conferência 4 h (plano-D51, pendente) | **[A CONSTRUIR]** para o evento (malha #20); a tabela `tarefas` do Estoki já tem o tipo `recebimento` **[PARCIAL]** (`Estoki_V2/src/types/tarefas.ts:2-11`) |
| 22 | P28 | Estoki → `recebimento.conferido` com divergência | "Comunicar OCF ao fornecedor" no **Supply** | Comprador da OC | **4 h úteis** (C5-E1-11) | **[PARCIAL]**: o aviso de divergência sai por e-mail (`Estoki_V2/supabase/functions/alerta-divergencia-fornecedor/index.ts:70`); sem evento nem tarefa |
| 23 | P29 | Estoki → `recebimento.conferido` | "Triar e fazer o CQ do lote {n}" no **Estoki** | Estoque e Triagem | 8 h (plano-D51, pendente) | **[PARCIAL]**: o estado existe só dentro do Estoki (malha #21) |
| 24 | P29→P23 | Estoki → `triagem.ok` (fabricado) | "Pagar saldo do fabricado — OC {n}" no quadro **Contas a Pagar** do **Finance** (mesma alçada da regra 1). O 2º 50% do fabricado é pago **depois da triagem aprovada no Estoki** (DD-48, decidida pelo dono em 06/12/2026); o "fim da fabricação" e o "antes da coleta" são divergência histórica | Clarkson até R$ 5.000 / Danila acima | Vencimento da parcela; retido se houver ocorrência aberta (RN-34) | **[A CONSTRUIR]** (malha #22) |
| 25 | P31 | Estoki → `triagem.ok` | "Agendar gravação (máquina e horário)" no **Fast**: abre a agenda de máquinas | Coord. de Gravação | Proposta: 1 dia útil | **[A CONSTRUIR]** para o evento; agenda por máquina e horário **[CONSTRUÍDO]** (`Fast_Gravacoes_V2/supabase/migrations/20260511192402_…sql:1-49`, teste `src/components/calendar/CalendarTimeline.test.tsx`) |
| 26 | P33 | Fast (quadro Gravação) → `gravacao.concluida` | "Manusear, embalar e montar kit — {pedido}" no quadro **Manuseio** do **Fast** (time próprio), com checklist de embalagem | Manuseio e Embalagem | Manuseio 8 h (plano-D51, pendente) | **[PARCIAL]**: só interno, um gatilho cria `packaging_tasks` (`Fast_Gravacoes_V2/supabase/migrations/20260723125433_…sql:217`); nada sai do Fast (malha #24) |
| 27 | P34→P35 | Fast (quadro Manuseio) → `manuseio.concluido` | "Programar a expedição (frete, coleta e romaneio)" no **Loggi** + "Conferir pedido completo e separar volumes" no **Estoki** | Logística / Expedição – Saída | Expedição 24 h (plano-D51, pendente) | **[PARCIAL]**: só interno, cria `shipments` (`Fast_Gravacoes_V2/supabase/migrations/20260723142509_…sql:18`) (malha #25) |
| 28 | P36 | Estoki → `pedido.completo` (pronto para expedir) | "Faturar e emitir NF — pedido {n}" no quadro **Faturamento** do **Finance** (`conclusao = por_evento` `nf.autorizada`). **Portão:** sem NF, a tarefa de despacho do Estoki e do Loggi fica bloqueada | Financeiro – Faturamento | Proposta: mesmo dia útil; alerta às 20 h se a NF ainda pode ser cancelada (FI-38) | **[A CONSTRUIR]**: emissão no V2 desligada (malha #26) |
| 29 | P37 | Finance → `nf.autorizada` | "Despachar pedido {n}" no **Estoki** + "Contratar e acompanhar transporte" no **Loggi** | Expedição – Saída / Logística | Data-limite de despacho (regra 14) | **[A CONSTRUIR]** (malha #26) |
| 30 | P39→P42 | Loggi ou Lalamove → `pedido.entregue` | "Pós-venda: confirmar entrega e pedir NPS" no **Champions** + "Enviar NF de venda e boleto" no quadro **Faturamento** do **Finance** | Closer / Faturamento e Contas a Receber | Proposta: 1 dia útil | **[PARCIAL]**: "entregue" existe só dentro de Loggi, Lalamove e Estoki; nada sai (malha #30) |
| 31 | P40 | Finance → `aviso.financeiro.boleto` (boleto do cliente 1 dia antes, no dia e em atraso) | "Cobrar boleto {n} — {cliente}" no quadro **Contas a Receber** do **Finance**. Aviso ao cliente e ao vendedor da carteira pelo Zapp; fecha com `titulo.pago` | Financeiro – Contas a Receber + vendedor da carteira (Singu) | 1 dia antes, no dia e a cada dia de atraso (DD-42) | **[PARCIAL]**: a régua de cobrança é agendada (`Promo_Finance_V2/supabase/migrations/20260822115000_agendar_regua_cobranca.sql`), mas o WhatsApp não passa pelo Zapp e nenhuma tarefa é criada (malha #45) |

**Contagem (31 regras; a 31ª entrou pelo detalhe do dono sobre cobrança):** 0 [CONSTRUÍDO] · 1 [CONSTRUÍDO, SEM TESTE] (10) · 13 [PARCIAL] (4, 7, 8, 9, 16, 17, 18, 22, 23, 26, 27, 30, 31) · 17 [A CONSTRUIR] (1, 2, 3, 5, 6, 11, 12, 13, 14, 15, 19, 20, 21, 24, 25, 28, 29) · 0 [DEFEITO].

**Próximas regras da fila** (32 a 41, mesmo formato quando forem feitas):

- `comissao.apurada` → Finance "Pagar comissão" (P44);
- `singu.carteira.transferida` e avisos de 90/60/30/15 dias → closer "Proteger cliente" (P45, DD-41);
- `ocorrencia.aberta` → Compras e Estoque (P43);
- `colaborador.criado` → TI "Criar acessos" e `colaborador.desligado` → TI "Revogar acessos" (DP V3);
- `fornecedor.chave_pix.trocada` → Financeiro "Validar chave por videochamada" (DD-43);
- `aviso.financeiro.contas_da_semana` (segunda, 07 h);
- `gravacao.perdas` → Compras "Repor peças";
- "Revisão de Layout" à coordenação de Criação (desenho do dono; no Bitrix **nenhum robô** cria essa tarefa: o robô 1734 da Artes 1114 só move o cartão para a aprovação do coordenador, e as 19 tarefas abertas de 11/2025 vieram de um robô que não existe mais). No CRM inteiro, pela tela de 06/12/2026, só há **uma** tarefa criada por robô — "Executar Triagem – {título}", robô 1478 (Triagem) — mais 2 aprovações (1270/1272, pagamento acima de R$ 3.000) e 1 revisão (1534 "Confirmar o Recebimento") (`fontes/bx2/VALIDACAO-TELAS.md` V-04, V-05, V-35);
- tarefas recorrentes por cargo (modelos do Task Gifts levados ao sistema dono);
- tarefa avulsa humana (a delegação do diretor: as 107 tarefas desde 01/10 do BX-B3), que nasce em qualquer sistema ou no Zapp, sem regra.

---

## 4. Ordem de construção, esforço e riscos

Esforço em unidades relativas (1 = montar o repositório-fonte a partir do Zapp). "Pronto" em cada onda = PR mergeada + deploy + uma tarefa real criada pelo gatilho e vista no sistema dono e no Zapp.

| Onda | O quê | Sistemas | Esforço | Depende de |
|---|---|---|---|---|
| **0** | Repositório `promo-tarefas` a partir do Tarefas do Zapp: separar o adaptador do Supabase, ligar o responsável ao DP V3 (delegar), quadros e colunas configuráveis, checklist, comentários, anexos, prazo em horas úteis (`horasUteis.ts`), migration modelo (GRANT + RLS + policies), `tarefas-api` e `tarefas-inbox` com HMAC e chave contra duplicata, script de cópia e checagem de hash | promo-tarefas, Zapp | 3 | Dono: feriados no DP V3 como fonte única (§2.5) |
| **1** | **A regra do dono:** Supply → Finance. Evento `pagamento.solicitado` (SU-27/FI-10), tarefa "Pagar fornecedor" com alçada Clarkson/Danila, `pagamento.efetuado` fecha a tarefa e abre "Enviar comprovante" no Supply. Cópia no Zapp com a aprovação travada | Supply, Finance, Zapp | 2,5 | Onda 0; outbox do Supply (hoje vazia) |
| **2** | Cópia no Zapp para todos + replicar a partir da conversa + avisos pela régua da Parte 5.11 (coordenador e direção) | Zapp | 1,5 | Onda 1 |
| **3** | Espinha comercial e de artes: regras 3–15 (Champions, Design, Finance). O **Design ganha o seu primeiro quadro** | Champions, Design, Finance, Gifts | 3 | Eventos `lead.criado`, `layout.solicitado`, `os.aberta` (malha) |
| **4** | Compras → operação SP: regras 16–27 (Supply, Loggi, Estoki, Fast). Cadastro das 50 estações no Fast e horário com fuso | Supply, Loggi, Estoki, Fast | 3,5 | Eventos #15, #18, #20–#25 |
| **5** | Faturar, expedir, cobrança e pós-venda: regras 28–31 e 32–41; tarefas recorrentes por cargo; tarefa avulsa da diretoria | Finance, Estoki, Loggi, Champions, DP V3 | 2,5 | `nf.autorizada`, `pedido.entregue` |
| **6** | Task Gifts lendo `tarefa.concluida` (pontos, perda por atraso); limpar o resto de Bitrix (`bitrix_task_id`) | Task Gifts | 1 | Onda 2; decisão de continuidade do Task Gifts |
| — | Desligar as tarefas e os robôs do Bitrix por time, depois de 2 semanas de uso em paralelo | todos | 0,5 | Cada onda |

**Total ≈ 17,5 unidades.** As ondas 3 e 4 podem andar em paralelo, porque são repositórios e times diferentes.

**Riscos e como evitar:**

| Risco | Efeito | Como evitar |
|---|---|---|
| Eventos da malha não existem (27 de 45 a construir) | A regra fica pronta e não dispara | Ordem das ondas = ordem da espinha da Parte 7; cada onda entrega evento e regra juntos |
| Cópias locais da pasta `vendor` mudam e divergem | 15 versões diferentes do "mesmo" componente | Checagem de hash obrigatória; mudança só no repositório-fonte |
| Conflito de edição Zapp × dono | O usuário perde uma alteração | Versão do dono, `409` e "reaplicar"; nada vale como feito sem a confirmação do dono |
| A cópia do Zapp vira um segundo dono | Pagamento aprovado fora do Finance | `campos_travados`, `conclusao = no_dono/por_evento`, conferência no dono a cada comando |
| Responsável sem cadastro no DP V3 (o DP não tem fila de eventos, V4-14) | A tarefa não acha a pessoa | Fila de colaboradores do DP (evento #39) antes da onda 1; enquanto isso, leitura da API do DP |
| Três fontes de feriado | Prazos diferentes em cada sistema | Fonte única DP V3 na onda 0 |
| Mudança grande de interface no Zapp (o quadro hoje é pessoal) | Atrapalha o atendimento | O seletor de origem começa em "Pessoais"; "Todos" é opcional por 2 semanas |
| Dois motores de regra já existem em vários sistemas (`automation_rules` no Singu/Fator X, `workflow_*` no Supply/DP) | Mais um motor | `regras_tarefa` só cria tarefa; os motores que existem continuam fazendo o que fazem e podem emitir eventos para ela |
| Arrastar com duas bibliotecas (hello-pangea e dnd-kit) | Pacote maior | Aceitável; trocar só se o tamanho medido pesar |
| Lovable reescrever a pasta `vendor` | Checagem quebra | Regra no AGENTS.md de cada repositório: `src/vendor/**` não se edita |

**Decisões que ainda dependem do dono:**

1. Feriados e expediente com o **DP V3** como dono único (§2.5).
2. Prazos ainda sem regra, marcados como "Proposta" na §3 (4 h úteis para comprovante, primeira peça e O.S. no Fast; 1 dia útil para títulos, despacho e pós-venda).
3. **Continuidade do Task Gifts** só como pontuação (§2.7), o que reabre o TG-01 ("não usar").
