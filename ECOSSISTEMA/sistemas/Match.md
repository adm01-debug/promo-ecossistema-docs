# Dossiê — Match (ATS: recrutamento e seleção)

> Levantamento somente-leitura em 06/12/2026. **Não há clone local**: `ls ~/projetos | grep -i match` → vazio;
> `~/projetos/_docs` sem pasta do Match. O código lido é a **cópia do servidor**
> `\\192.168.1.200\Gestão\40 - SISTEMAS\Match\90 - Código - Versões Antigas\Projetos Lovable\Match_V2\`
> (arquivos de 08/09/2026; a subpasta interna `Match_V2\` copiada em 29/11 tem os mesmos tamanhos), copiada
> parcialmente para `~/projetos/_tmp/claude/manual/ps/copias/sentmatch/match-v2/` (abaixo `MV/`). O GitHub
> `adm01-debug/Match_V2` recebeu PRs até 29/11/2026 (#107–#116) — tudo o que mudou depois de set/2026 está
> **NÃO VERIFICADO** (sem rede/gh nesta tarefa, por instrução). Os 5 docs do servidor (mar/2026) descrevem a
> **V1** (`adm01-debug/match`).
> Legenda: **[REAL]** rota + UI + dados ligados no código · **[PARCIAL]** existe mas incompleto/sem integração ·
> **[PLANEJADO]** só em doc. Uso em produção: **NÃO VERIFICADO** para tudo (sem SQL/MCP de banco).

---

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | **Match ATS** ("Applicant Tracking System"); apelido técnico `unified-hub-flow` | `MV/README.md:1-3`; memória `Ti01/projects/MCP - SUPABASE - LOVABLE CLOUD - MATCH_V2/overview.md` |
| Repositório vivo | `adm01-debug/Match_V2` — privado, último envio 29/11/2026 | `~/Acervo-IA/sistemas/match/LEIAME.md` tabela "Versões" |
| Repositório antigo | `adm01-debug/match` (V1, arquivado, dez/2025–jun/2026) | idem |
| Último commit da main | **NÃO VERIFICADO** (sem clone e sem rede). Último PR visto no acervo: #116 (09/11/2026) | `~/Acervo-IA/revisoes-codex/Match_V2/PR-00116_*.md` |
| URL de produção | `https://match-v2.vercel.app` (citada 5× na sessão de 08/11/2026) — no ar hoje: NÃO VERIFICADO | `~/Acervo-IA/claude-code-nuvem/Aquarella/sessoes-ao-vivo/2026-11/2026-11-08_match-v2-claude-md-criacao_*.md` |
| Supabase | `syinhicmyrsdeaeyayjs` (era gerenciado pelo Lovable Cloud; projeto Lovable `ef70593f-…`) | `MV/supabase/config.toml:1`; memória `Adm01/projects/MCP - SUPABASE-LOVABLE CLOUD - MATCH_V2/overview.md` |
| Tamanho (cópia set/2026) | 38 telas na raiz de `src/pages` (+ subpastas `admin`, `auth`, `portal`, `public`, `security`, `settings`), 97 migrations, 26 edge functions (25 após remover `migrate-helper`, PR #115) | `MV/pages-lista.txt`, `MV/migrations-lista.txt`, `ls MV/supabase/functions`; `revisoes-codex/Match_V2/PR-00116_*.md` |
| Departamento dono | **Não definido** no servidor ("DEPARTAMENTO QUE ATENDE: (a preencher)"); funcionalmente é **RH** | `\\…\Match\LEIA-ME.txt` |
| Quem usa | **Recrutador/RH** (papel `rh`), **gestor da vaga** (`gestor`, portal do gestor), **admin**; **candidatos externos** (página de carreiras, candidatura em um clique, portal do candidato, assinatura de proposta, testes) | `MV/src/routes/MainRoutes.tsx`, `AppRoutes.tsx`, `PortalRoutes.tsx`; `Match/SYSTEM_FEATURES.md:130-138` (`app_role: admin | rh | gestor`) |

**Atenção ao nome:** no acervo, "match" também aparece em temas que **não são este sistema** — recomendação de
produtos para vendedores com "match de cores" (conversa 2025-12-14) e deduplicação/"matching" de CRM com
Whaticket (2026-02-25, 2026-03-02). O índice `~/Acervo-IA/sistemas/match/LEIAME.md` mistura os três.

## 2. Papel no ecossistema

O Match é um **ATS completo de recrutamento e seleção**: o RH cria e publica vagas, recebe candidaturas (site de
carreiras público, portal do candidato, indicação, caçador de perfis por extensão de navegador), faz triagem com
IA (leitura de currículo, nota de aderência, resumo e alertas), conduz o candidato por um **funil kanban de 12
etapas**, aplica provas técnicas e **14 avaliações comportamentais** (DISC etc.), calcula o "Deu Match" (quiz de
20 valores culturais empresa × candidato), agenda entrevistas com lembretes, envia e-mail/WhatsApp e termina em
**proposta com aceite/assinatura eletrônica** do candidato. É um sistema **próprio e separado**, com banco e
login próprios.

**Fronteiras:** o Match termina quando o candidato **aceita a proposta** (etapa `contratado`). A **admissão**
(documentos, contrato, eSocial, cadastro do colaborador) é do **Departamento_Pessoal_V3**. **Não há nenhuma
integração Match → DP V3**: grep por `admiss`, `departamento pessoal`, `DP`, `bitrix`, `convenia` em todo o
código e docs copiados do Match = vazio; grep por `match`/`syinhicmyrsdeaeyayjs` no DP V3 = vazio. A ação
`iniciar_onboarding, gerar_documentos` da etapa `contratado` existe só como rótulo de ação no plano do funil
(`Match/AUDITORIA_MATCH_ATS_V2.md:113-126`); nenhuma edge/código que a execute foi encontrado.

**Conflito de responsabilidade (grave):** o **DP V3 tem o próprio módulo de Recrutamento** — rota
`/recrutamento` (`~/projetos/Departamento_Pessoal_V3/src/App.tsx:57,308`), serviço com tabelas reais `vagas`,
`candidatos`, `candidaturas`, `recrutamento_entrevistas`, `recrutamento_testes`, `recrutamento_anotacoes`
(`src/services/recrutamentoService.ts:14-189`), funil de 5 etapas Triagem → Entrevista → Teste Técnico →
Proposta → Contratado (`src/components/recrutamento/pipelineEtapas.ts:26-36`), mock só em dev
(`src/mocks/recrutamentoMock.ts:59-61`), além de **Admissões** com aba "Gestão de Candidatos"
(`src/components/admissoes/GestaoCandidatos.tsx:3`) e `/contratacao`. Ou seja: **hoje existem dois ATS**
(Match e DP V3/Recrutamento), em bancos diferentes, sem troca de dados. O dono precisa decidir qual fica com
o recrutamento (ver §8).

## 3. Funcionalidades exaustivas

Status: código conferido na cópia de set/2026; o "funciona de verdade" vem das auditorias de mar/2026 (V1)
`Match/AUDITORIA_MATCH_ATS_V2.md` e `AUDITORIA_MATCH_ATS_COMPLETA.md`.

### 3.1 Rotas públicas (sem login) — `MV/src/routes/AppRoutes.tsx`

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/carreiras`, `/carreiras/:slug` | Página de carreiras | Vagas publicadas da empresa | [REAL] |
| `/carreiras/vaga/:vagaId`, `/vagas/:vagaId/aplicar` | Aplicar à vaga | Candidatura em um clique: cria usuário por convite, sobe currículo para bucket `curriculos`, cria `candidatos` + `candidaturas` (edge `public-apply`, `MV/supabase/functions/public-apply/index.ts:1-12`) | [REAL] |
| `/assinar-proposta/:token` | Assinar proposta | Candidato aceita/recusa proposta e assina (edge `sign-proposal` → RPC `assinar_proposta`, `sign-proposal/index.ts:51`) | [REAL] no código |
| `/avaliacao-cognitiva`, `/avaliacao-cognitiva/:vagaId` | Teste cognitivo | Candidato faz teste | [PARCIAL] NÃO VERIFICADO |
| `/status` | Status do sistema | Saúde pública (edge `health`) | [REAL] |
| `/termos`, `/privacidade` | Termos e privacidade (LGPD) | Texto | [REAL] |
| `*` | NotFound | — | — |

### 3.2 Portal do candidato — `PortalRoutes.tsx` (login separado, `user_type='candidato'`, tabela `candidatos_auth`)

| Rota | O que faz | Status |
|---|---|---|
| `/portal` | Login/cadastro do candidato | [REAL] |
| `/portal/dashboard` | Candidaturas ativas, etapa atual, entrevistas | [REAL] |
| `/portal/vagas` | Vagas abertas e candidatar-se | [REAL] |
| `/portal/perfil` | Dados, experiência, formação, currículo | [REAL] |

### 3.3 Autenticação — `AuthRoutes.tsx`

`/auth`, `/auth/login`, `/auth/register`, `/auth/forgot-password`, `/auth/reset-password`, `/auth/2fa` (TOTP;
WebAuthn/passkeys e dispositivos confiáveis no código) — [REAL]. Reset de senha com **aprovação de admin**
(edge `password-reset-approval`) — [REAL] no código.

### 3.4 Área do RH — `MainRoutes.tsx` (todas exigem login; `ProtectedRoute`)

| Rota | Tela | O que faz | Papéis | Status |
|---|---|---|---|---|
| `/` | Dashboard | KPIs, funil, vagas urgentes, ações pendentes, agenda do dia (8 consultas reais — `AUDITORIA_MATCH_ATS_V2.md:406-440`) | todos | [REAL] |
| `/vagas`, `/vagas/nova`, `/vagas/:id`, `/vagas/:id/editar` | Vagas | Lista, cria/edita (33 campos: cargo, departamento, salário, requisitos, gestor, recrutador, prioridade, status), detalhe | todos | [REAL] |
| `/vagas/:vagaId/ranking` | Ranking da vaga | Candidatos ordenados por nota de aderência | admin, rh, gestor | [REAL] |
| `/pipeline` | Funil (kanban) | Arrastar candidato entre etapas; ações por etapa; ações em lote | todos | [REAL] |
| `/talentos` | Candidatos | Base de candidatos com filtros e tags | todos | [REAL] |
| `/candidato/:id` | Perfil do candidato | Linha do tempo, notas, nota de aderência, insights IA, comunicações, documentos | todos | [REAL] |
| `/banco-talentos` | Banco de talentos | Listas de talentos para reaproveitar | todos | [REAL] |
| `/parser-curriculo` | Leitura de currículo | IA extrai dados do CV (edge `parse-resume`) | todos | [REAL] (IA) |
| `/agenda` | Agenda | Entrevistas; lembretes automáticos (edge `interview-reminders`) | todos | [REAL]; Google/Outlook Calendar [PARCIAL] |
| `/avaliacao/:processoId`, `/avaliacoes` | Avaliação de entrevista | Formulário e lista de avaliações/scorecards | todos | [REAL] |
| `/testes`, `/testes/nova`, `/testes/:id/editar`, `/testes/:provaId/aplicar` | Provas | Banco de provas, editor de questões, aplicação | todos | [REAL] |
| `/avaliacoes-comportamentais`, `/avaliacao-comportamental` | Avaliações comportamentais | 14 instrumentos (DISC, VAK, Metaprogramas, IE de Goleman, perfil sob stress, 3 cérebros…) — `AUDITORIA_MATCH_ATS_V2.md:340-364` | todos | [REAL] |
| `/deu-match` | "Deu Match" | Quiz de 20 valores culturais empresa × candidato; nota 0-100 (`match_perfeito` … `nao_recomendado`) — `AUDITORIA_MATCH_ATS_V2.md:387-404` | todos | [REAL] |
| `/comunicacao` | Central de comunicação | E-mail (Resend) e WhatsApp (Evolution) com modelos; fila de reenvio | todos | [REAL] |
| `/indicacoes` | Indicações | Indicação de candidato por colaborador | todos | [REAL] |
| `/ofertas` | Propostas | Monta proposta e gera link de assinatura | todos | [REAL] no código |
| `/gestor` | Portal do gestor | Gestor vê candidatos das vagas dele e avalia | gestor, admin | [REAL] |
| `/gamification` | Gamificação | XP, conquistas, selos dos recrutadores | todos | [PARCIAL] |
| `/relatorios`, `/analytics-basico`, `/analytics` | Relatórios e analytics | Funil, tempo por etapa, fontes; avançado só admin/rh | variados | [REAL] |
| `/workflows` | Editor de automações | Gatilhos (candidato novo, etapa mudou, entrevista agendada, teste concluído, SLA vencido) → ações (e-mail, mover etapa, notificar, tag, agendar, enviar teste, webhook). Em mar/2026 **salvava no navegador (localStorage)** — `AUDITORIA_MATCH_ATS_V2.md:468-492`; tabelas `workflows`/`regras_automacao` existem na cópia de set/2026 | todos | [PARCIAL] |

### 3.5 Administração — `AdminRoutes.tsx` (admin + 2FA obrigatório)

`/admin` (painel), `/security/roles` (papéis), `/security/rate-limit`, `/configuracoes/seguranca` (qualquer
logado), `/diagnostico`, `/edge-functions-test`, `/admin/dlq` (fila de mensagens que falharam),
`/admin/audit-log` — [REAL] no código. Controle por IP permitido (`ip-guard`) e por país (`geo-check`).

### 3.6 Edge functions (cópia set/2026: 26 pastas; `migrate-helper` removida na PR #115 → 25)

| Edge | 1 linha (cabeçalho do arquivo) |
|---|---|
| `ai-assistant` | Assistente de IA para o recrutador |
| `ai-screening` | Triagem automática da candidatura: resumo, pontos fortes, alertas, nota 0-100, recomendação (grava `triagem_ia`) |
| `behavioral-analysis` | Análise comportamental do candidato com IA |
| `cultural-fit` | Aderência cultural candidato × empresa com IA (`valores_culturais`, `perfis_comportamentais_empresa`) |
| `match-score` | Nota de aderência candidato × vaga com IA |
| `parse-resume` | Extrai dados do currículo com IA |
| `generate-scorecard` | Gera scorecard do candidato com IA |
| `evolution-api` / `evolution-health` | Proxy e teste de conexão da **Evolution API v2** (instância própria do Match) |
| `send-whatsapp` | Envia WhatsApp pela Evolution |
| `send-email` / `resend-webhook` | Envia e-mail (Resend) / recebe eventos de entrega (assinatura Svix) |
| `webhook-handler` | Recebe webhooks externos (Evolution, Resend) com HMAC |
| `interview-reminders` | Lembretes de entrevista para candidato e entrevistador |
| `proactive-alerts` | Alertas de SLA de entrega/circuit breaker (pg_cron 5 min) |
| `process-retry-queue` | Drena a fila de reenvio de comunicação (pg_cron 5 min) |
| `public-apply` | Candidatura em um clique sem cadastro prévio |
| `sign-proposal` | Aceite/recusa e assinatura da proposta pelo token |
| `hunter-sync` | Recebe perfis capturados pela **extensão de navegador** do recrutador (`hunter_leads`, dedup por perfil) |
| `geo-check` / `ip-guard` / `new-device-alert` | Acesso por país, IP permitido, alerta de novo dispositivo |
| `password-reset-approval` | Aprova/rejeita pedido de reset de senha |
| `github-api` | Proxy para a API do GitHub |
| `health` | Saúde pública (banco, filas) para monitor externo |
| `migrate-helper` | Temporária de migração; **removida** (expunha chave) — PR #115 |

Provedor de IA: **Lovable AI gateway** (6 edges de IA citam `lovable.dev`/modelos Gemini) — continuidade após a
saída do Lovable: NÃO VERIFICADO.

### 3.7 Tabelas principais (de `MV/tables_created.txt`)

- **Vagas e seleção:** `vagas` (status, prioridade, departamento, gestor, recrutador), `departamentos` (próprio), `perfis_cargo`, `criterios_selecao`, `competencias`, `processos_seletivos` (etapa atual, status, dias na etapa, nota), `historico_etapas`, `candidaturas`, `candidatos`, `candidatos_auth`, `documentos_candidatos`, `notas_candidatos`, `candidate_tags`, `talent_pools`, `indicacoes`, `match_scores`, `comparativos_candidatos`.
- **Entrevistas/avaliação:** `entrevistas` (45 colunas), `templates_entrevista`, `avaliacoes`, `scorecards`, `scorecard_templates`, `provas`, `questoes`, `resultados_provas`, `assessments`, `behavioral_assessment_results`, `valores_culturais`, `perfil_valores`.
- **Comunicação:** `comunicacoes`, `email_templates`, `communication_retry_queue`, `notificacoes_candidato`, `integration_health_events`.
- **Automação:** `workflows`, `workflow_stages`, `workflow_etapas`, `workflow_transitions`, `workflow_actions`, `regras_automacao`, `regras_log`.
- **Gamificação:** `user_gamification`, `xp_transactions`, `user_badges`, `user_achievements`.
- **Segurança/multiempresa:** `tenants`, `tenant_members`, `user_roles`, `roles`, `permissions`, `user_2fa`, `trusted_devices`, `webauthn_credentials`, `allowed_ips`, `allowed_countries`, `blocked_ips`, `audit_logs`, `data_deletion_requests`, `user_consents`.

## 4. Ciclo de vida / estados

- **Vaga** (`vagas.status`): `rascunho` → `aguardando_aprovacao` → `aprovada` → `publicada` → `em_selecao` → `pausada` | `encerrada` | `cancelada` (`Match/AUDITORIA_MATCH_ATS_V2.md:36`).
- **Processo seletivo** (kanban, `pipelineConfig.ts`, `AUDITORIA_MATCH_ATS_V2.md:113-126`): `novo` → `em_triagem` → `pre_selecao` → `entrevista_rh` → `teste_tecnico` → `entrevista_gestor` → `entrevista_final` → `aprovado` → `proposta_enviada` → **`contratado`**; saídas: `reprovado`, `banco_talentos`. Novo processo nasce em `novo` com status `em_andamento`; mover de etapa zera "dias na etapa". Quem move: recrutador (RH) e gestor; o candidato move só ao assinar/recusar a proposta.
- **Deu Match:** `match_perfeito` | `match_forte` | `match_moderado` | `revisar` | `nao_recomendado`.
- **Fonte do candidato:** `linkedin`, `site`, `indicacao`, `portal`, `headhunter`, `outro` (`AUDITORIA_MATCH_ATS_V2.md:75,90`).
- (Especificação mar/2026 lista um funil de 10 etapas com "Desistência" — `MATCH_ATS_ESPECIFICACAO_COMPLETA.md:450-460`; a de 12 etapas é a do código auditado.)

## 5. Perfis e permissões

- `app_role`: `admin`, `rh`, `gestor` (`Match/SYSTEM_FEATURES.md:138`). Rotas restritas: ranking (`admin, rh, gestor`), portal do gestor (`gestor, admin`), analytics avançado (`admin, rh`), toda a administração (`admin` + 2FA) — `MV/src/routes/MainRoutes.tsx`, `AdminRoutes.tsx`.
- **Candidato**: login separado (`user_metadata.user_type='candidato'`, `candidatos_auth`), só portal e páginas públicas.
- Multiempresa por `tenants` (herdado de template; uso pela Promo com 1 empresa).

## 6. Integrações

**ENTRADAS**

| De onde | O quê | Meio | Status |
|---|---|---|---|
| Candidato (site de carreiras/portal) | Candidatura + currículo | `public-apply`, portal | [REAL] |
| Extensão de navegador do recrutador | Perfis caçados (ex.: LinkedIn) | `hunter-sync` | [REAL] no código; extensão publicada: NÃO VERIFICADO |
| Evolution API / Resend | Status de entrega, respostas | `webhook-handler`, `resend-webhook` | [REAL] no código |
| LinkedIn, Catho, Indeed, InfoJobs, Vagas.com | Divulgação/importação de vagas | só camada de serviço no front, sem edge (`AUDITORIA_MATCH_ATS_V2.md:546-560`) | [PARCIAL]/[PLANEJADO] |
| Departamento_Pessoal_V3 / Sentinela / Bitrix24 | — | nenhuma | inexistente |

**SAÍDAS**

| Para | O quê | Meio | Status |
|---|---|---|---|
| Candidato por **WhatsApp** | Convites, lembretes, comunicações | `send-whatsapp` → **Evolution API própria do Match** (não passa pelo Zapp Web) | [REAL] (mar/2026 "funcional") |
| Candidato por **e-mail** | Idem | `send-email` → Resend | [REAL] |
| Google Calendar / Outlook / Slack / Teams | Agenda e avisos | serviços no front sem edge | [PARCIAL] |
| IA (Lovable AI gateway, modelos Gemini) | Triagem, currículo, aderência, cultura, scorecard | 6 edges de IA | [REAL] no código; após saída do Lovable NÃO VERIFICADO |
| **Departamento_Pessoal_V3 (admissão)** | Candidato contratado | **não existe** | lacuna |

## 7. Linha do tempo no processo da empresa

O Match **não participa do fluxo comercial** (orçamento → entrega). Ele atende o **RH**, antes da admissão:

1. **Gatilho:** gestor de um departamento pede contratação → RH cria vaga em `/vagas/nova` (rascunho → aprovação → publicada).
2. **Captação:** vaga aparece em `/carreiras`; candidatos se inscrevem (um clique/portal), recrutador captura perfis (extensão) ou recebe indicação.
3. **Triagem:** IA lê o currículo e dá nota; recrutador move no `/pipeline` (triagem → pré-seleção).
4. **Seleção:** entrevista RH (`/agenda`, lembretes), provas (`/testes`), avaliações comportamentais e Deu Match, entrevista com o gestor (`/gestor`), entrevista final.
5. **Proposta:** `/ofertas` gera link; candidato assina em `/assinar-proposta/:token` → etapa `contratado`.
6. **Saída esperada:** entregar o contratado ao **DP V3** para admissão — **hoje não acontece por sistema**: o DP recadastra o candidato no módulo Admissões dele (ou usa o próprio Recrutamento do DP). Reprovados vão para banco de talentos.

Quem executa: RH/recrutador (todas as etapas), gestor da vaga (avaliação/decisão), candidato (inscrição, testes, assinatura), admin (segurança).

## 8. Planejado e não feito / lacunas / conflitos

1. **Dois sistemas de recrutamento**: Match (banco `syinhicmyrsdeaeyayjs`) × DP V3 `/recrutamento` + Admissões (banco do DP). Decisão do dono: (a) Match é o ATS e o DP só recebe o contratado, ou (b) o DP absorve o recrutamento e o Match é aposentado. Hoje nenhum dos dois conversa com o outro.
2. **Sem passagem para admissão**: falta "contratado no Match → nova admissão no DP V3" (webhook/edge ou tabela compartilhada). A ação `iniciar_onboarding` é só rótulo.
3. **Sem repositório local** em `~/projetos` (regra do dono: um clone por repo em `~/projetos/<Repo>`); o LEIA-ME do servidor diz "sem repositório ativo", mas o GitHub `Match_V2` recebeu PRs em nov/2026 — estado atual da `main`, CI e deploy: NÃO VERIFICADO.
4. **Saída do Lovable incompleta** (set/2026): projeto Supabase ainda sob a conta do Lovable Cloud, segredos `EVOLUTION_API_KEY`/`RESEND_API_KEY` marcados como placeholders, `migrate-helper` expôs chave (removida na #115; rotação NÃO VERIFICADO) — memórias `Ti01/…MATCH_V2/overview.md` e `Adm01/…MATCH_V2/overview.md`.
5. **Integrações de job boards e calendários só no front** (sem edge/credencial) — [PARCIAL].
6. **Editor de automações** salvava no navegador (mar/2026); persistência no banco na V2: NÃO VERIFICADO.
7. **Planos no repo** (`MV/docs/PLANO_MELHORIAS_50_ETAPAS.md`, `BENCHMARK_GEEKHUNTER.md`, `ROADMAP.md`, `MELHORIAS_PENDENTES.md`) — não lidos em detalhe; [PLANEJADO].
8. **Departamento dono indefinido** no servidor.
9. **WhatsApp com instância própria** da Evolution, fora do Zapp Web: mais um número/instância a manter.

## 9. Equivalente no Bitrix24

Nenhum funil do Bitrix24 foi confirmado como substituído. Existe um **padrão de projeto** (skill
`recruitment-bot-pattern`, `~/.claude/skills/recruitment-bot-pattern/SKILL.md:19-40`) que descreve uma SPA
"Recrutamento" no Bitrix24 (etapas Cadastrado → Triagem → Currículo recebido → Em teste → Teste concluído →
Entrevista agendada → Aprovado/Reprovado → Banco de talentos) alimentada por bot de WhatsApp + n8n — se essa SPA
existe no portal: **NÃO VERIFICADO**. Se existir, o Match (ou o Recrutamento do DP V3) é o substituto.

## 10. Fontes consultadas

- Servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Match\`: `LEIA-ME.txt`; `01 - Ideias e Requisitos\Funcionalidades\AUDITORIA_MATCH_ATS_COMPLETA.md`, `AUDITORIA_MATCH_ATS_V2.md`, `MATCH_ATS_ESPECIFICACAO_COMPLETA.md`, `MATCH_ATS_FUNCIONALIDADES_COMPLETAS.md`, `SYSTEM_FEATURES.md` (cópias em `ps/copias/sentmatch/Match/`); `02` e `03` vazias; `90 - Código - Versões Antigas\Projetos Lovable\Match_V2\` (cópia parcial em `ps/copias/sentmatch/match-v2/`: `AGENTS.md`, `README.md`, `.hermes.md`, `package.json`, `src/App.tsx`, `src/routes/*`, `src/constants/*`, `docs/*.md`, `supabase/config.toml`, `supabase/functions/*/index.ts`, `tables_created.txt`, listas de páginas e migrations); `Github - Versões\match-main.zip` e `Lovable - Original\MATCH - V2.zip` só listados. Não abertos: `04 - Dados`, `_Credenciais`, `Match V2 - Supabase .txt` (provável credencial).
- Acervo: `~/Acervo-IA/sistemas/match/LEIAME.md`; memórias `memorias-claude/Ti01/projects/MCP - SUPABASE - LOVABLE CLOUD - MATCH_V2/overview.md` e `memorias-claude/Adm01/projects/MCP - SUPABASE-LOVABLE CLOUD - MATCH_V2/overview.md`; `revisoes-codex/Match_V2/PR-00116_*.md`; `claude-code-nuvem/Aquarella/sessoes-ao-vivo/2026-11/2026-11-08_match-v2-claude-md-criacao_*.md`
- DP V3 (`~/projetos/Departamento_Pessoal_V3`, `origin/main` `debdb838d1` 2026-12-06): `src/App.tsx:38,57,58,264,308,554`; `src/services/recrutamentoService.ts:14-189`; `src/components/recrutamento/pipelineEtapas.ts:26-36`; `src/mocks/recrutamentoMock.ts:40-61`; `src/components/admissoes/GestaoCandidatos.tsx:3`
- Skill: `~/.claude/skills/recruitment-bot-pattern/SKILL.md`
