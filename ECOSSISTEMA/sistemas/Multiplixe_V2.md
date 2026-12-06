# Dossiê — Multiplixe V2

> Somente leitura. Levantado em 06/12/2026. **Achado principal: o Multiplixe NÃO é sistema de leads nem de
> disparo em massa.** É a **plataforma interna de treinamento (LMS) da Promo Brindes** — cursos, trilhas,
> playbooks de vendas, onboarding, avaliações, gamificação e certificados. Não confundir com o "Multiplix",
> módulo de disparo em massa do ZAPP (`claude-planos-16-Sistemas_na_VPS.md:94`; `claude-planos-14-Segunda_onda.md:89`).
> Legenda: **[REAL]** · **[PARCIAL]** · **[PLANEJADO]**.

## 1. Identidade

| Campo | Valor | Evidência |
|---|---|---|
| Nome | Multiplixe V2 — "Promo Brindes — Plataforma de Aprendizagem" (antes "Ascend Learning Platform") | `README.md:1-3`; `~/Acervo-IA/sistemas/multiplixe/LEIAME.md` §Projetos |
| Repositório | `adm01-debug/Multiplixe_V2` (público) — clone `~/projetos/Multiplixe_V2`; V1 `Multiplixe-V1` arquivado | `LEIAME.md` §Versões |
| Último commit da main | `6787e88` · 2026-12-01 | `git log -1 origin/main` |
| Produção | `https://multiplixe-v2.vercel.app` (Vercel `multiplixe-v2`, team `juca1`; URLs `.vercel.app` com proteção SSO da Vercel) | `README.md` §Links; `docs/agentes/lovable-vercel.md` |
| Supabase | `ywsblgsikhiscvpmopkp` (Lovable Cloud) | `supabase/config.toml:1` |
| Porte | 100 migrations, 13 edge functions, ~75 tabelas, 320+ testes | `ls supabase/migrations`; `README.md` §Qualidade |
| Departamento dono | RH / Gestão (capacitação de colaboradores, com foco em **vendas**). Servidor: "(a preencher)" | `\\192.168.1.200\Gestão\40 - SISTEMAS\Multiplixe\LEIA-ME.txt` |
| Quem usa | Todos os colaboradores com e-mail `@promobrindes.com.br` (alunos), gestores (`gestor`), administradores | `docs/agentes/regras-dominio.md` §Login |

## 2. Papel no ecossistema e fronteiras

Treinar e engajar a equipe: novo vendedor faz o **onboarding de vendas**, estuda **playbooks de vendas**
(com resumo por IA), cursos e trilhas, faz **avaliações de habilidade** e quizzes, ganha XP/moedas/conquistas
e certificado (quiz final ≥ 90%). Fica **fora do ciclo pedido-a-entrega** e fora da captação de leads.

**Não é responsabilidade:** prospecção, cadência ou disparo (Lux / Sales Machine→Champions / ZAPP),
cadastro oficial de funcionário (DP V3), metas e ranking de **vendas** (Champions, CH-64 — o ranking daqui é de XP de estudo).
O plano de 2ª onda o marca "Fora do escopo" do redesenho sem Bitrix (`claude-planos-14-Segunda_onda.md:89`).

## 3. Funcionalidades (rotas em `src/App.tsx:134-162`)

| Rota | Tela | Status |
|---|---|---|
| `/` | Landing | [REAL] |
| `/auth`, `/forgot-password`, `/reset-password` | Login (domínio corporativo; Google escondido em produção Vercel) | [REAL] |
| `/dashboard` | Hub do aluno (progresso, metas, streak) | [REAL] |
| `/catalogo` | Catálogo de cursos | [REAL] |
| `/curso/:slug` | Detalhe do curso | [REAL] |
| `/curso/:slug/aula/:lessonId` | Player da aula (+25 XP/aula, +100 XP/curso — `LessonPlayer.tsx:130-131`) | [REAL] |
| `/trilhas`, `/trilha/:slug` | Trilhas de aprendizagem e certificado de trilha | [REAL] |
| `/playbooks`, `/playbook/:slug` | **Playbooks de vendas** com comentários e resumo por IA | [REAL] |
| `/biblioteca-videos` | Vídeos de treinamento | [REAL] |
| `/onboarding`, `/onboarding/executar` | **Onboarding de vendas** (fluxos configuráveis) | [REAL] |
| `/avaliacoes`, `/avaliacao/:id` | Avaliações de habilidade | [REAL] |
| `/flashcards` | Flashcards de estudo | [REAL] |
| `/mentoria` | Pedidos de mentoria | [REAL] código |
| `/loja` | Loja de recompensas com moedas virtuais | [REAL] código (prêmio físico: NÃO VERIFICADO) |
| `/ranking` | Ranking de XP / ligas | [REAL] |
| `/perfil`, `/usuario/:id` | Perfil e perfil público | [REAL] |
| `/verificar-certificado` | Validação pública de certificado | [REAL] |
| `/admin` | Administração (conteúdo, usuários, configurações, quizzes) | [REAL] (admin) |
| `/admin/security`, `/seguranca` | Rate limit, IPs, geobloqueio, MFA/passkeys, alertas | [REAL] |
| `*` | 404 | [REAL] |

**Edge functions:** `ai-playbook-summarize` (resumo executivo do playbook, Lovable AI), `ai-quiz-generator`
(gera questões), `generate-certificate` (PDF), `generate-sitemap`, `export-user-data` (LGPD), `admin-user-actions`,
`approve-password-reset`, `cleanup-security-logs`, `detect-new-device`, `send-security-alert`, `send-push`
(Web Push das notificações), `webhook-dispatch` (eventos assinados `X-Multiplixe-Signature`, formato Slack opcional),
`weekly-admin-digest` (KPIs da semana por e-mail aos admins).

**Tabelas principais:** `courses`, `lessons`, `categories`, `learning_paths`(+`_courses`), `playbooks`, `playbook_comments`,
`training_videos`, `quizzes`/`quiz_questions`/`quiz_options`, `skill_assessments`, `onboarding_workflows`, `certificates`,
progresso (`user_course_progress`, `user_lesson_progress`, `user_learning_path_progress`, `user_onboarding_progress`),
gamificação (`user_xp`, `user_xp_history`, `user_streaks`, `achievements`, `user_achievements`, `user_leagues`,
`daily_challenges`, `department_challenges`, `store_items`, `coin_transactions`, `user_purchases`, `seasonal_events`),
`mentorship_requests`, `notifications`, `push_subscriptions`, `webhook_endpoints`/`webhook_deliveries`, segurança
(`login_attempts`, `blocked_ips`, `whitelisted_ips`, `geo_blocking_config`, `webauthn_credentials`, `user_mfa_settings`),
`user_roles`, `permissions`, `role_permissions`, `platform_settings`, `audit_logs`.

## 4. Ciclo de vida

Aluno: cadastro (só domínio permitido — hook `before_user_created`) → onboarding → aulas (XP) → quiz final ≥ 90%
→ certificado (`certificado.emitido`) → ranking/ligas. Eventos de webhook: `curso.concluido`, `certificado.emitido`,
`conquista.desbloqueada`, `ranking.semanal` (`supabase/functions/webhook-dispatch/index.ts:65-75`).

## 5. Perfis

`app_role`: `admin`, `user`, `gestor` (`supabase/migrations/20261125150600_*.sql:20`); permissão fina em
`permissions`/`role_permissions`; rota admin com `<ProtectedRoute requireAdmin>`.

## 6. Integrações

| Direção | Com | O quê | Status |
|---|---|---|---|
| SAÍDA | Webhooks genéricos / Slack | Eventos de aprendizagem assinados | [REAL] código (destinos cadastrados: NÃO VERIFICADO) |
| Externo | Lovable AI Gateway | Resumo de playbook, geração de quiz | [REAL] código |
| Externo | Resend (e-mail) | Alertas e digest | [REAL] código (secret `RESEND_API_KEY` — `docs/agentes/lovable-vercel.md`) |
| Com sistemas da empresa | — | **Nenhuma** integração com DP V3, Champions, SINGU ou ZAPP (grep sem resultado) | — |

## 7. Linha do tempo no processo

Não entra no fluxo orçamento→entrega. Entra no **ciclo de pessoas**: admissão (DP V3) → onboarding e
treinamento de vendas aqui → vendedor apto a usar Champions/Gifts. Hoje a lista de usuários **não** vem do DP V3.

## 8. Planejado / lacunas

- Ideia original no servidor: "aplicativo de gestão de pessoas com prêmios, gratificações e viagens por metas",
  vendido a outras empresas com setup + mensalidade por colaborador, começando na Promo e na Fast
  (`\\...\Multiplixe\01 - Ideias e Requisitos\Projetos Futuros 2024\Tarefas - Multiplixe.xlsx`) — **[PLANEJADO]**,
  não é o que o código faz (o código é LMS interno).
- Benchmark de plataformas de treinamento (Qulture, Woli, Descola, Wellhub, Conquer…) em
  `\\...\Multiplixe\01 - Ideias e Requisitos\Plataforma - Treinamento - Colaboradores.xlsx`.
- Especificação V2 (arquitetura + edge functions) em `\\...\Multiplixe\01 - Ideias e Requisitos\Funcionalidades\` (não lida na íntegra).
- Provisionamento de usuários pelo DP V3 (D36/DP-08) e registro de treinamento assinado (AU-11, doc 23) — **[PLANEJADO]** nos planos gerais, não no repo.
- Possível rotação de `service_role` se o antigo `migrate-helper` chegou a ser publicado (NÃO VERIFICADO — `docs/agentes/regras-dominio.md`).
- Sobreposição: **People Hub V2** também tem "treinamentos" e o plano manda "DP V3 (treinamentos) cobre" o SPA 1616 Treinamento (`claude-planos-14-Segunda_onda.md:171`) — três candidatos ao mesmo papel.

## 9. Equivalente no Bitrix24

SPA 1616 "Treinamento" (RH | Gestão de Talentos) — vazio, não configurado; o plano atribui ao DP V3 (`claude-planos-14-Segunda_onda.md:171`). Não há funil de vendas/leads equivalente.

## 10. Fontes consultadas

`~/projetos/Multiplixe_V2/AGENTS.md`, `README.md`, `src/App.tsx`, `supabase/config.toml`, `supabase/functions/*`,
`supabase/migrations/*` (nomes de tabela e enum), `docs/agentes/regras-dominio.md`, `docs/agentes/lovable-vercel.md`, `progress.txt`;
`~/Acervo-IA/sistemas/multiplixe/LEIAME.md`; planos `claude-planos-14-Segunda_onda.md:89,171`, `claude-planos-16-Sistemas_na_VPS.md:94`;
servidor `\\192.168.1.200\Gestão\40 - SISTEMAS\Multiplixe\` (LEIA-ME, as duas planilhas de `01 - Ideias e Requisitos`; `90 - Código - Versões Antigas` só listado).
