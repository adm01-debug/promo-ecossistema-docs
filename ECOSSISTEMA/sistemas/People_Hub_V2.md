# Dossiê — People Hub V2 e My Place V2 (absorvidos pelo Departamento Pessoal V3)

> Levantamento somente leitura feito em 06/12/2026.
> Etiquetas: **[REAL]**, **[PARCIAL]**, **[PLANEJADO]**. **NÃO VERIFICADO** = não deu para provar, com o motivo ao lado.
> Este dossiê cobre os dois sistemas que o servidor declara "absorvidos" pelo DP V3. O DP V3 está em `Departamento_Pessoal_V3.md`.

---

## 1. Identidade

| Item | People Hub V2 ("RH360") | My Place V2 (Portal do Colaborador) |
|---|---|---|
| O que é, em uma frase | Plataforma de **desenvolvimento de pessoas**: avaliação, metas e OKR, 1:1, PDI, feedback, reconhecimento, sucessão, carreira, clima, treinamentos, analytics | **Autoatendimento do colaborador**: ponto, férias, holerites, vales, solicitações, documentos, reembolsos, empréstimos, reservas, chamados, kudos, FAQ |
| Repositório | `adm01-debug/People_Hub_V2`: privado, **não arquivado**, último push 12/11/2026 | `adm01-debug/My_Place_V2`: privado, **não arquivado**, último push 09/11/2026, último commit `b6c41d2` (08/11/2026) |
| Clone local | `~/projetos/People_Hub_V2`, `main` `d9886ff` (08/11/2026), 3.195 commits, 8 commits desde 01/10 | **Não há clone local.** Lido via `gh api`; cópias de `App.tsx`, `AGENTS.md` e da árvore em `~/projetos/_tmp/claude/manual/ps/copias/dp/myplace/` |
| Gerações anteriores | `People_hub_V1` (privado, ativo, último push 28/08/2026) | `my-place` (arquivado, último push 18/04/2026). Em 12/2025 foi copiado para o monorepo PROMO-HUB (`~/Acervo-IA/sistemas/my-place/LEIAME.md`). |
| Supabase | `smcbyapunlwwukpoixrj` (Lovable Cloud) (`supabase/config.toml:1`) | Oficial `twdechwttlqtmmfzwapc` (`AGENTS.md:72-73`), mas o `config.toml` ainda aponta `pwxaijahjuxnusrlkgic`: divergência |
| App publicado | https://people-hub-v2.vercel.app (HTTP 200 em 06/12) | https://my-place-v2.vercel.app (HTTP 200 em 06/12) |
| Stack | React + Vite + Supabase (Lovable) | React + Vite + Supabase (Lovable), PWA com modo offline |
| Tamanho | 33 rotas, 13 edge functions, 164 migrations, 121 tabelas | 46 rotas, 8 edge functions no repositório atual (o doc antigo cita 19), 113 migrations |
| Papéis (`app_role`) | admin, gestor, colaborador | admin, gestor, user |
| Estado declarado | `ESTADO_ATUAL.md` (16/08): 80,7% IMPLEMENTADO_TOTAL de 296 unidades, mas automações inoperantes | Deploy **não é automático** na `main` (`AGENTS.md`) |

**Situação de "absorvido":**
- A absorção existe só em documento. O `LEIA-ME.txt` da pasta `\\192.168.1.200\Gestão\40 - SISTEMAS\Departamento Pessoal\` diz: "DEPARTAMENTO QUE ATENDE: Departamento Pessoal e RH. Absorveu People Hub e My Place." A pasta foi organizada em 29/11/2026.
- No servidor **não há** mais pasta própria de People Hub nem de My Place. O material deles ficou em `Departamento Pessoal\01 - Ideias e Requisitos\` (subpastas "My Place", "My Place - soltos", "People Hub - soltos").
- **Nenhum código foi portado.**
  - `git log --all --grep` no DP V3 por "people hub", "my place" e "rh360" retorna 0 commits.
  - O grep no código do DP V3 também retorna 0.
- Os dois repositórios continuam **ativos e não arquivados**, e os dois apps continuam **no ar** (HTTP 200).
- Recomendação registrada em 24/11/2026: trazer ao DP V3 só os módulos que faltam e depois arquivar os dois. Fonte: `~/Acervo-IA/conversas/claude/Ti01/2026-11/2026-11-24_juntar-projetos-github_65511c53.md`.
- O dono **não respondeu** se alguém usa os dois com dados reais.

---

## 2. Papel e fronteiras

- **People Hub** cuidava do lado "RH estratégico": desempenho, carreira, engajamento. Não fazia folha, eSocial nem admissão legal.
- **My Place** era a "porta do colaborador": telas para o funcionário ver e pedir coisas. Não calculava nada trabalhista; dependia do DP para holerite e ponto.
- **No desenho atual**, os dois papéis cabem no DP V3:
  - o People Hub corresponde às abas de `/avaliacao`, `/treinamentos` e `/pesquisas-clima`;
  - o My Place corresponde ao `/portal` ("Meu Portal").
- **Fronteira com os outros sistemas:**
  - Nenhum dos dois é consumido por outro sistema. O grep por `smcbyapunlwwukpoixrj` e `twdechwttlqtmmfzwapc` nos repositórios de `~/projetos` só encontra os próprios repositórios. NÃO VERIFICADO além do grep.
  - O People Hub tem uma **API pública com token** (`supabase/functions/public-api/index.ts:2-49`, rotas `employees`, `vacancies` e `departments`, escopo `read:employees`). É o único dos três sistemas de RH com API de leitura para terceiros.
  - Não há chamador conhecido dessa API: NÃO VERIFICADO.

---

## 3. Funcionalidades exaustivas

### 3.1 People Hub V2: rotas

Fonte: `src/App.tsx:93-126`.

| Rota | Função |
|---|---|
| `/auth`, `/reset-password` | Login (inclui Google, que estava ativo em agosto) |
| `/`, `/dashboard` | Painel |
| `/meu-perfil` | Perfil do colaborador |
| `/ausencias` | Ausências e licenças |
| `/avaliacao/*` | Ciclos de avaliação, calibração, 9-box |
| `/sucessao` | Plano de sucessão |
| `/analytics` | People Analytics |
| `/reconhecimento` | Reconhecimento (kudos) |
| `/metas/*` | Objetivos e resultados-chave (OKR) |
| `/pdi`, `/pdi/employee/:employeeId` | PDI |
| `/one-on-one/*` | Reuniões 1:1 (pautas e ações) |
| `/feedback/*` | Feedback contínuo |
| `/clima/*` | Pesquisa de clima e engajamento |
| `/treinamentos/visao-geral`, `/treinamentos/*` | Treinamentos, trilhas, badges, pontos |
| `/agenda` | Agenda |
| `/relatorios/desenvolvimento`, `/admin/relatorios/:code` | Relatórios |
| `/configuracoes/*`, `/configuracoes/favoritos`, `/configuracoes/organizacao` | Configuração, incluindo a estrutura organizacional |
| `/notificacoes`, `/notificacoes/historico` | Notificações |
| `/status` (admin), `/realtime-status`, `/ajuda/realtime`, `/demo/feedback-announce` | Operação e demo |
| `/plano-carreira` | Plano de carreira (trilhas de cargo) |
| `/ponto` | Ponto |
| `/admin/integracoes` | Integrações (webhooks) |
| `*` | 404 |

### 3.2 People Hub V2: edge functions (13)

- `analyze-sentiment`
- `gdpr-delete-user`, `gdpr-export-user-data`
- `migrate-helper`
- `notify-compensation-alerts`, `notify-cron-failures`, `notify-one-on-one-reminders`, `notify-sensitive-action-bursts`, `notify-training-deadlines`
- `ponto-insights`, `ponto-reminders`
- `public-api`
- `send-email`

`ESTADO_ATUAL.md` (16/08):
- 7 de 12 funções não tinham chamador.
- Os crons apontavam para **outro projeto**, então as automações não rodavam.
- O REVOKE em `has_role` foi apontado como risco.

### 3.3 People Hub V2: tabelas (121, `src/integrations/supabase/types.ts`)

Agrupadas por área:

| Área | Tabelas |
|---|---|
| Pessoas e estrutura | `profiles`, `departments`, `job_titles`, `pay_grades`, `locations`, `employment_statuses`, `employee_*` (endereço, dependentes, documentos, formação, contatos, idiomas, onboarding, skills, experiência, turnos) |
| Desempenho | `evaluation_cycles`, `evaluations`, `evaluation_ratings`, `competencies`, `cycle_competencies`, `calibration_*`, `nine_box_configs`, `nine_box_placements` |
| Metas | `objectives`, `key_results`, `key_result_updates` |
| 1:1 e feedback | `one_on_ones`, `one_on_one_topics`, `one_on_one_actions`, `feedbacks`, `feedback_reactions` |
| Desenvolvimento | `pdi_plans`, `pdi_actions`, `career_paths`, `career_steps`, `user_career_progress`, `succession_plans`, `succession_candidates`, `talent_pools`, `talent_pool_members`, `skills_catalog` |
| Reconhecimento | `recognitions`, `recognition_reactions`, `company_values` |
| Engajamento | `climate_surveys`, `survey_*`, `engagement_factors`, `engagement_pillars` |
| Aprendizado | `trainings`, `training_enrollments`, `training_reviews`, `learning_paths`, `learning_path_items`, `learning_path_enrollments`, `learning_badges`, `learning_points_log` |
| Ausências e ponto | `absences`, `leave_types`, `leave_entitlements`, `leave_request_*`, `leave_approvals`, `vacation_records`, `holidays`, `time_entries`, `time_records`, `time_adjustments`, `time_configurations`, `work_shifts` |
| Remuneração | `payroll_records`, `variable_compensation`, `benefits`, `transportation_vouchers`, `compensation_alert_log` |
| Recrutamento | `vacancies`, `candidates`, `candidate_applications`, `interviews`, `interview_feedback` |
| Patrimônio e documentos | `assets`, `asset_assignments`, `organization_documents`, `document_acknowledgments`, `disciplinary_records` |
| Plataforma | `workflow_*` (definições, estados, transições, instâncias, histórico), `webhook_subscriptions`, `webhook_deliveries`, `api_tokens`, `api_audit_log`, `report_definitions`, `report_executions`, `feature_flags`, `i18n_*`, `notifications`, `security_*`, `user_*` |

**Departamentos e cargos do People Hub** (seed genérico, sem ligação com a Promo), em `supabase/migrations/20260717113330_c21382fa-…sql:137-156`:
- Departamentos: Engenharia, Produto, Design, Recursos Humanos, Comercial.
- Cargos (`job_titles`, com nível de senioridade): Estagiário (1), Analista Júnior (3), Analista Pleno (5), Analista Sênior (7), Especialista (8), Coordenador (8), Gerente (9), Diretor (10), Product Designer (6), Engenheiro de Software (6).

### 3.4 My Place V2: rotas

Fonte: `App.tsx:121-171`, cópia em `~/projetos/_tmp/claude/manual/ps/copias/dp/myplace/App.tsx`.

| Grupo | Rotas |
|---|---|
| Acesso | `/login`, `/reset-password` |
| Colaborador | `/` (início), `/perfil`, `/ponto`, `/ferias`, `/holerites`, `/solicitacoes`, `/vales`, `/documentos`, `/assinaturas`, `/epis`, `/treinamentos`, `/trilhas`, `/onboarding` |
| Financeiro pessoal | `/emprestimos`, `/reembolsos`, `/viagens`, `/calculadoras` |
| Ausência e ponto | `/justificativas`, `/atestados` |
| Desenvolvimento e engajamento | `/feedback-360`, `/metas`, `/clima`, `/kudos`, `/ideias`, `/exit-interview` |
| Serviços internos | `/reservas` (salas), `/chamados`, `/patrimonio`, `/calendario`, `/faq`, `/politicas`, `/bi` |
| Notificações | `/notificacoes`, `/notificacoes/preferencias`, `/notificacoes/historico` |
| Admin | `/admin`, `/admin/locais`, `/admin/aprovacoes`, `/admin/usuarios`, `/admin/holerites`, `/admin/relatorios`, `/admin/configuracoes`, `/admin/auditoria`, `/admin/integracoes`, `/admin/rate-limits`, `/admin/notif-templates` |
| Outros | `*` (404) |

### 3.5 My Place V2: edge functions (8 no repositório)

- `admin-user-mgmt`
- `bi-export`
- `integracoes-dispatcher`, `integracoes-test`
- `link-preview`
- `notificacoes-digest`
- `totp-2fa`
- `webauthn`

O documento antigo `FUNCIONALIDADES_MYPLACE_COMPLETO_v2.md` (servidor, cópia `03_…`) cita 19 funções, 28 páginas e 36 migrations. Ele descreve uma geração anterior.

---

## 4. Ciclo de vida e estados

- **People Hub**:
  - ciclo de avaliação: abrir → avaliar → calibrar → 9-box → PDI;
  - OKR: objetivo → KR → check-ins;
  - 1:1: pauta → ações;
  - ausências: pedido → aprovação (`leave_approvals`) → registro;
  - motor de workflow genérico: `workflow_states` e `workflow_transitions`.
  - Os valores de status dessas tabelas **não foram extraídos**: NÃO VERIFICADO.
- **My Place**:
  - toda solicitação do colaborador (férias, ajuste ou justificativa de ponto, reembolso, empréstimo, atestado, reserva, chamado) passa por `/admin/aprovacoes`;
  - os estados de cada pedido não foram extraídos: NÃO VERIFICADO.

---

## 5. Perfis e papéis

| Sistema | Papéis | Observação |
|---|---|---|
| People Hub | admin, gestor, colaborador | Login com Google ativo (agosto) |
| My Place | admin, gestor, user | 2FA por TOTP e WebAuthn (edges `totp-2fa`, `webauthn`) |
| DP V3 (destino) | admin, rh, gestor, user, supervisor, coordenador | Ver dossiê do DP |

Usuários reais nos dois sistemas: **NÃO VERIFICADO**. Não houve consulta ao banco por regra da tarefa, e não existe backup local desses dois Supabase em `~/projetos`.

---

## 6. Integrações

| Sistema | Entrada | Saída | Etiqueta |
|---|---|---|---|
| People Hub | — | `public-api` (Bearer + `api_tokens`; employees, vacancies, departments); `webhook_subscriptions`/`webhook_deliveries`; `send-email`; `analyze-sentiment` (IA) | [PARCIAL]: consumidor da API NÃO VERIFICADO |
| My Place | — | `integracoes-dispatcher` (webhooks), `bi-export`, `notificacoes-digest` | [PARCIAL] |
| Ligação com o DP V3 | **Nenhuma.** Não há leitura nem escrita entre os três bancos. | — | — |
| Bitrix24 | O plano "Portal do Colaborador – Bitrix24" (servidor) queria no portal a pontuação do Task Gifts, o período de férias, o holerite, o ponto e as metas | — | [PLANEJADO] |

**Segurança (My Place):** a conversa de 24/11/2026 registra que uma **chave de serviço do My Place vazou e não foi rotacionada**. NÃO VERIFICADO se já foi rotacionada. O valor não foi copiado.

---

## 7. Linha do tempo

| Data | Evento | Fonte |
|---|---|---|
| 12/2025 | `my-place` criado; copiado para o monorepo PROMO-HUB; análises de concorrentes de RH (Factorial, Sólides, Qulture, Mindsight, Humand) | `~/Acervo-IA/sistemas/my-place/LEIAME.md`, `~/Acervo-IA/sistemas/people-hub/LEIAME.md` |
| 04/2026 | `my-place` arquivado | GitHub |
| 05/2026 | Criados `People_hub_V1`, `People_Hub_V2` e `My_Place_V2` (Lovable) | GitHub |
| 16/08/2026 | Auditoria `ESTADO_ATUAL` do People Hub (80,7% total; automações paradas) | `People_Hub_V2/ESTADO_ATUAL.md` |
| 09/2026 | Migração do Lovable para Supabase próprio documentada (memórias "MCP - SUPABASE - LOVABLE CLOUD") | acervo |
| 08/11/2026 | Últimos commits nos dois (lint e manutenção) | git |
| 24/11/2026 | Recomendação: portar ao DP V3 só o que falta e arquivar os dois | conversa `2026-11-24_juntar-projetos-github` |
| 29/11/2026 | Servidor reorganizado: "Departamento Pessoal absorveu People Hub e My Place" | `LEIA-ME.txt` do servidor |
| 06/12/2026 | Repositórios ativos, apps no ar, nada portado | este levantamento |

---

## 8. Absorção item a item (o que foi e o que não foi para o DP V3)

Legenda da coluna Situação:
- **Absorvido** = o DP V3 tem equivalente próprio, construído do zero e não portado;
- **Parcial** = o DP V3 cobre só parte;
- **Não absorvido** = não existe no DP V3.

| Funcionalidade | People Hub | My Place | Equivalente no DP V3 (evidência) | Situação |
|---|---|---|---|---|
| Holerites | — | `/holerites` | `/holerites`, `/portal` aba financeiro | Absorvido |
| Ponto (consulta e registro) | `/ponto` | `/ponto` | `/ponto`, `/ponto/kiosk` | Absorvido |
| Justificativa / ajuste de ponto | — | `/justificativas` | `solicitacoes_ajuste_ponto`, `ajustes_ponto` | Absorvido |
| Férias | `/ausencias` | `/ferias` | `/ferias`, `/ferias/programacao` | Absorvido |
| Atestados | — | `/atestados` | `/afastamentos` (`documentos_afastamento`) | Parcial: sem tela de envio pelo colaborador comprovada |
| Ausências e licenças | `/ausencias` | — | `/afastamentos`, `/faltas` | Absorvido |
| Benefícios e vales | — | `/vales` | `/beneficios`, `/vales` | Absorvido |
| EPIs | — | `/epis` | `/epis`, `/admin/sst/epis` | Absorvido |
| Documentos e assinaturas | `organization_documents` | `/documentos`, `/assinaturas` | `/documentos`, `/assinaturas` | Absorvido |
| Onboarding | `employee_onboarding` | `/onboarding` | `/onboarding` | Absorvido |
| Treinamentos e trilhas | `/treinamentos` (badges, pontos) | `/treinamentos`, `/trilhas` | `/treinamentos` (`trilhas_aprendizado`) | Parcial: sem gamificação (badges e pontos) |
| Pesquisa de clima | `/clima` | `/clima` | `/pesquisas-clima` | Absorvido |
| Avaliação de desempenho e calibração | `/avaliacao/*` | — | `/avaliacao` (ciclos, competências) | Parcial: calibração sem tabela equivalente |
| 9-box | `nine_box_*` | — | `/avaliacao` aba ninebox | Absorvido (o preview usa mock) |
| Metas / OKR | `/metas/*` | `/metas` | `metas_okrs` (aba metas) | Absorvido |
| PDI | `/pdi` | — | `pdi_plano_desenvolvimento`, `pdis` | Absorvido |
| Feedback / 360 | `/feedback/*` | `/feedback-360` | `feedbacks_360*` | Absorvido |
| Reunião 1:1 | `/one-on-one/*` | — | nada (0 ocorrências) | **Não absorvido** |
| Sucessão | `/sucessao` | — | nada | **Não absorvido** |
| Plano de carreira | `/plano-carreira` | — | só PCS (`/cargos-salarios`) e trilhas de aprendizado | **Não absorvido** |
| Banco de talentos | `talent_pools` | — | nada | **Não absorvido** |
| Reconhecimento / kudos | `/reconhecimento` | `/kudos` | nada (`/premiacoes` é remuneração variável, outra coisa) | **Não absorvido** |
| People Analytics | `/analytics` | `/bi` | `/indicadores-pessoal`, `/dashboard-executivo`, Metabase | Parcial |
| Recrutamento | `vacancies`, `candidates` | — | `/recrutamento` | Absorvido |
| Remuneração variável | `variable_compensation` | — | `/premiacoes` | Absorvido |
| Medida disciplinar | `disciplinary_records` | — | `/medidas-disciplinares` | Absorvido |
| Patrimônio (equipamento com o colaborador) | `assets` | `/patrimonio` | só a etapa "devolução de equipamentos" no desligamento | **Não absorvido** |
| Empréstimos | — | `/emprestimos` | `/convenios`, `/descontos` (`emprestimos_consignados`), `adiantamento-salarial` | Absorvido |
| Reembolsos | — | `/reembolsos` | `/despesas` (tipo reembolso) | Absorvido |
| Viagens | — | `/viagens` | `/despesas` (tipo despesa_viagem) | Parcial: sem módulo de pedido de viagem (o servidor tem "Solicitação de Viagens" como requisito) |
| Reserva de salas | — | `/reservas` | nada | **Não absorvido** |
| Chamados (helpdesk interno) | — | `/chamados` | nada | **Não absorvido** |
| Banco de ideias | — | `/ideias` | nada (o servidor tem "Pipeline – Programa Ideias", só com cabeçalho) | **Não absorvido** |
| Entrevista de desligamento | — | `/exit-interview` | pesquisa tipo "saida" (`PESQUISA_TIPO`) | Parcial |
| FAQ e políticas corporativas | — | `/faq`, `/politicas` | `/sst` regimento interno e aba regimento do `/portal` | Parcial: sem FAQ |
| Calculadoras do colaborador | — | `/calculadoras` | `/calculadora-rescisao` (RH) | Parcial |
| Calendário corporativo | `/agenda` | `/calendario` | `/feriados` | Parcial |
| Comunicados e notificações | `/notificacoes` | `/notificacoes*`, digest | `/comunicacao-interna`, `/notificacoes` | Absorvido |
| 2FA (TOTP, WebAuthn) | — | `totp-2fa`, `webauthn` | MFA AAL2, `webauthn_credentials` | Absorvido |
| API pública de leitura | `public-api` | — | nada (só webhook de saída sem assinante) | **Não absorvido**. Relevante: é o que os outros sistemas precisariam para ler pessoas. |
| LGPD (exportar e apagar dados do titular) | `gdpr-*` | — | `/lgpd` | Absorvido |
| Análise de sentimento (IA) | `analyze-sentiment` | — | `alertas-preditivos` (outra finalidade) | **Não absorvido** |
| i18n (multi-idioma) | `i18n_*` | — | nada | Não absorvido (sem demanda conhecida) |

**Saldo:**
- Cerca de 25 itens têm equivalente nativo no DP V3.
- Cerca de 9 estão parciais.
- **12 não existem no DP V3**:
  1. 1:1
  2. sucessão
  3. plano de carreira
  4. banco de talentos
  5. reconhecimento/kudos
  6. patrimônio
  7. reserva de salas
  8. chamados
  9. banco de ideias
  10. API pública
  11. análise de sentimento
  12. i18n

Se os dois sistemas forem arquivados antes de portar esses itens, eles se perdem. Isso vale se alguém usa os dois: NÃO VERIFICADO.

**Estado de arquivamento e deploy:**

| Item | People Hub V2 | My Place V2 |
|---|---|---|
| Repositório arquivado? | Não | Não |
| Deploy ativo? | Sim (HTTP 200) | Sim (HTTP 200) |
| Supabase ativo? | NÃO VERIFICADO (sem consulta) | NÃO VERIFICADO; além disso, o projeto real diverge do `config.toml` |
| Backup local do banco? | Não encontrado em `~/projetos` | Não encontrado em `~/projetos` |
| Pasta no servidor | Absorvida em `Departamento Pessoal\01 - Ideias e Requisitos\People Hub - soltos` | Absorvida em `Departamento Pessoal\01 - Ideias e Requisitos\My Place` e `My Place - soltos` |

Observação sobre documentos: o arquivo `LEVANTAMENTO_FUNCIONALIDADES.md` da pasta "People Hub - soltos" na verdade descreve o **sistema DP** (v1.5.0, 31/12/2025). O `AUDITORIA_EXAUSTIVA_PROFUNDA_V2.md` audita o repositório `departamento-pessoal`. Os dois foram arquivados na pasta errada; não descrevem o People Hub.

---

## 9. Equivalente Bitrix24

| Funcionalidade | Bitrix24 |
|---|---|
| Kudos / reconhecimento | "Agradecimentos" (badges) no Feed |
| Calendário, reserva de salas | Calendário + recursos (salas) |
| Chamados | Tarefas / Helpdesk (SPA) |
| FAQ, políticas | Base de conhecimento / Knowledge Base |
| Ausências | Gráfico de Ausências |
| Portal do colaborador | Intranet / Feed |
| Metas / OKR | Metas (Objetivos) em Tarefas e Projetos |

O dono quer tirar o Bitrix24 do ecossistema (`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`). Então os itens "Não absorvido" acima também deixam de ter apoio no Bitrix.

---

## 10. Fontes

People Hub (`~/projetos/People_Hub_V2`, `main` `d9886ff`):
- `src/App.tsx:93-126`, `src/integrations/supabase/types.ts`, `supabase/config.toml:1`
- `supabase/functions/*` (13), `supabase/functions/public-api/index.ts:2-49`
- `supabase/migrations/20260717113330_c21382fa-…sql:137-156`
- `ESTADO_ATUAL.md` (16/08; linha 378: o único MCP alcançável era o das tabelas 360 do DP)

My Place (GitHub via `gh api`; cópias em `~/projetos/_tmp/claude/manual/ps/copias/dp/myplace/`):
- `App.tsx:121-171`, `AGENTS.md:72-73`, `tree.txt`

Servidor (cópias em `~/projetos/_tmp/claude/manual/ps/copias/dp/srv/`):
- `LEIA-ME.txt` (Departamento Pessoal)
- `FUNCIONALIDADES_MYPLACE_COMPLETO_v2.md`
- `LEVANTAMENTO_FUNCIONALIDADES.md` e `AUDITORIA_EXAUSTIVA_PROFUNDA_V2.md` (estes descrevem o DP)
- `Portal do Colaborador - Bitrix24.xlsx`

Acervo:
- `~/Acervo-IA/sistemas/people-hub/LEIAME.md`, `~/Acervo-IA/sistemas/my-place/LEIAME.md`
- `~/Acervo-IA/conversas/claude/Ti01/2026-11/2026-11-24_juntar-projetos-github_65511c53.md`

DP V3: `git log --all --grep` por "people hub", "my place" e "rh360" retorna 0; o grep no código também retorna 0.

**NÃO VERIFICADO:**
- se alguém usa People Hub ou My Place com dados reais;
- quantidade de usuários e linhas nos dois bancos;
- se os projetos Supabase dos dois estão ativos ou pausados;
- se a chave vazada do My Place foi rotacionada;
- quem consome a `public-api` do People Hub;
- status e enums das tabelas de workflow dos dois sistemas.
