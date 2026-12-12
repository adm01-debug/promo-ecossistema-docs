# Dossiê — SINGU V2 (cadastro de empresas, contatos e carteira)

> Levantamento somente leitura feito em 06/12/2026. Legenda: **[REAL]** = implementado e ligado (rota + tela + dados);
> **[PARCIAL]** = existe, mas incompleto, sem dado, com contrato quebrado ou sem integração; **[PLANEJADO]** = só em
> plano, doc ou conversa. **NÃO VERIFICADO** = não deu para provar só lendo código, docs e inventários.
> Números de banco vêm de inventários já gerados por outros agentes (`inventario/estado/banco.json`, de 30/11, e
> `D_banco_vivo.md`, de 06/12). Nenhuma consulta ao banco foi feita neste levantamento.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | SINGU CRM, "Sistema de Inteligência Relacional". No ecossistema funciona como **Cadastro de Empresas, Contatos e Carteira** | `~/projetos/Singu_V1/README.md`; nome do projeto Supabase |
| Repositório definitivo | `adm01-debug/Singu_V2` (público), clone em `~/projetos/Singu_V2` | `AGENTS.md`; `~/Acervo-IA/sistemas/singu/LEIAME.md` |
| Último commit da main | `62a2708b0` de 2026-12-06: "fix: edges de efeito global deixam de aceitar qualquer JWT (SEGU-176) (#514)" | `git log -1 origin/main` |
| Versões anteriores | `adm01-debug/singu` (arquivado; ativo de 17/03 a 22/06/2026) e `Singu_V1` (criado em 10/05/2026, Lovable Cloud). Ver §10.1 | `~/Acervo-IA/sistemas/singu/LEIAME.md` |
| URL de produção | `https://singu-v2.vercel.app`: merge na main publica na Vercel. URL antiga do Lovable: `dialogue-diamond.lovable.app` | `supabase/functions/_shared/auth.ts` (CORS, commit `10361d0`); 13 ocorrências no repo; `PLANEJADO_NAO_EXECUTADO.md` §0 (A5) |
| Projeto Supabase | `pgxfvjmuubtbowutlide`, "Singu - V2 \| Cadastro de Empresas / Contatos". No MCP aparece como "SUPABASE - GESTÃO DE CLIENTES". Postgres 17.6 | `supabase/config.toml` (project_id); `AGENTS.md`; `PENDENCIAS.md` P5 |
| Stack | Vite 6 + React 18 + TypeScript + Tailwind + shadcn; TanStack Query; Zod; Supabase (Auth, Postgres, Edge Functions em Deno) | `ARCHITECTURE.md` |
| Tamanho | 1.143 migrations; 114 edge functions com código no repo (+ `_shared`); 128 URLs de tela; 432 tabelas, 137 views, 1.388 funções, 38 crons (33 ativos); banco de 3,35 GB | `supabase/migrations/`, `supabase/functions/`, `inventario/estado/rotas.json`, `inventario/estado/banco.json` |
| Maturidade declarada | "~80% pronto, em manutenção". A auditoria de 28/11 encontrou 840 itens planejados: 50% implementados, 32% parciais, 10% não implementados e 7% não verificáveis | `AGENTS.md`; `docs/auditoria/planejado-x-implementado-20261128/00_CONSOLIDADO.md` §1 |
| Departamento dono | O servidor diz "(a preencher)". Na prática é do **Comercial**: gestor ou coordenador comercial, vendedores (closer e SDR) e o time de inteligência comercial. A TI administra | `\\192.168.1.200\Gestão\40 - SISTEMAS\Singu\LEIA-ME.txt`; memória `singu-cadastro-empresas-decisoes.md` |
| Quem usa | 26 usuários e 12 vendedores (`salespeople`). Papéis em `user_roles`: 13 linhas, com um único admin | `banco.json` (users 26, salespeople 12, user_roles 13); `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md` ("único admin em user_roles") |

Volume do cadastro (06/12/2026):
- **Empresas:** 57.475 linhas, 56.979 ativas. Por papel: 54.919 clientes, 754 fornecedores, 114 transportadoras e 1.580 sem papel.
- **Contatos:** 4.755 linhas. 1.804 estão sem empresa e só 426 têm cargo.
- **Cooperativas ativas:** 11.451 (4 confederações, 32 centrais, 17 entidades de sistema, 1.338 singulares e cerca de 10.060 PACs).
- **Fichas comerciais (`customers`):** 48.623 linhas. 35.122 delas têm vendedor.

Fonte: `_docs/analise-cadastro-empresas-cooperativas-2026-12-06/D_banco_vivo.md` e o relatório consolidado da mesma pasta.

---

## 2. Papel no ecossistema e fronteiras

**Papel.** O SINGU V2 deveria ser o **cadastro mestre** da Promo Brindes:
- empresas: clientes, prospects, fornecedores, transportadoras e cooperativas com toda a hierarquia;
- contatos (pessoas, stakeholders e estatutários);
- grupos econômicos;
- **carteira por vendedor** e o **rodízio** de clientes inativos;
- enriquecimento, deduplicação e qualidade cadastral.

A arquitetura aprovada põe "SINGU e Promo Lux" como gestão e captação de clientes de perfil ideal (ICP), cada um com seu banco (`~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`). O plano Bitrix→sistemas próprios de 26/11 vai além e chama SINGU V2 e Promo Lux V2 de "cadastro mestre de empresas, contatos (stakeholders), ICP, prospecção e enriquecimento". A decisão D34 (26/11) diz que o SINGU é mestre de **empresas-clientes, contatos e fornecedores**, que produtos e gravações ficam no Gifts, transportadoras no Loggi, motoristas no Lalamove e funcionários no DP V3 (`~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-11-Singu_V2_e_Promo_Lux_V2.md` §0 e §10, SI-13).

Além do cadastro, o app acumula um CRM completo herdado do Lovable: pipeline de deals, interações, inteligência comportamental (DISC, PNL, vieses, EQ), marketing (campanhas, nurturing, landing pages, formulários), RevOps, CS, NPS, deal rooms, playbooks e voz (ElevenLabs). Boa parte disso fica fora do papel aprovado e tem pouco dado real (§3 e §8).

**O SINGU é a fonte da verdade?**
- **Empresa e contato: sim, de fato e por declaração.** O banco `pgxfvjmuubtbowutlide` guarda o único cadastro com 57 mil empresas. Gifts, Zapp, Finance e Fator X leem dele (§6). O Fator X declara que "não é dono de cadastro" e que cliente, fornecedor e transportadora vêm do Singu_V2 (`~/projetos/Fator_X_V2/docs/agentes/regras-dominio.md:20-60`).
- **Ressalva 1: falta um contrato único.** Não há API única, e o barramento de eventos existe mas ainda não publica nada **em produção** — o produtor dos 5 tipos de cadastro está escrito e provado em branch, aguardando o dono aplicar a migration (SI-02, 09/12/2026). Cada consumidor tem sua ponte, com credencial e regra de escopo próprias (§6.3).
- **Ressalva 2: o Champions não usa o cadastro.** O dono do pedido tem tabela `clients` própria e não lê nem escreve no SINGU (§6.3).
- **Ressalva 3: Zapp e Promo Lux têm cadastros paralelos.** O Zapp mantém contatos no próprio banco, e o Promo Lux tem `companies` próprio.
- **Ressalva 4: a carteira real fica numa tabela que as telas de empresa não usam para permissão.** Ela está em `customers.vendedor_id`, enquanto a permissão de `companies` filtra por `user_id`, vazio em 94% das empresas (§5).

**O que NÃO é responsabilidade do SINGU:**
- orçamento, produtos e gravações (Promo Gifts V4). O próprio `ARCHITECTURE.md` diz "Módulos Proibidos: Produtos, Propostas — gerenciado pelo ERP externo";
- pedido, cadência de venda, metas e comissão do vendedor (Promo Champions V2.1). O SINGU ainda tem telas `/metas`, `/comissoes` e pipeline, que são sobreposição;
- crédito, boleto e NF (Finance);
- homologação de fornecedor (Supply);
- cadastro operacional de transportadora e praças (Loggi);
- conversa de WhatsApp e e-mail com o cliente (Zapp; decisão D8: Hello = telefone, ZAPP = WhatsApp/e-mail);
- colaboradores (DP V3).

---

## 3. Funcionalidades exaustivas

Rotas lidas de `src/app/AppRoutes.tsx` (223 linhas). O inventário `inventario/estado/rotas.json` conta 128 URLs: 13 públicas, 1 autenticada, 82 protegidas e 32 de admin, com 44 itens no menu lateral. Status cruzado com `docs/auditoria/planejado-x-implementado-20261128/*.md` (IDs CORE-/REV-/MKT-/SEG-/UX-).

### 3.1 Cadastro de empresas (núcleo do papel aprovado)

| Rota | Tela | O que faz / ações | Status |
|---|---|---|---|
| `/empresas` | Empresas | Lista, filtra e cria/edita empresa com abas básicas e logo. Lê `companies` e as views `vw_companies_*` pelo proxy `external-data` | **[REAL]** lista/edição. **[PARCIAL]** logo aponta para o bucket `company-logos`, que não existe (CORE-008, `CompanyLogoUpload.tsx:40-48`); importação e exportação CSV usam colunas inexistentes (`name, email, phone…`) (CORE-009 `useBulkImport.ts:21-23,176`; CORE-017 `exporterConfigs.ts:34-43`) |
| `/empresas/:id` | Detalhe da empresa | Ficha com abas Comercial, Interações e Dados; card enriquecido; duplicatas; card de intenção (`EmpresaDetalhe.tsx:301`) | **[PARCIAL]** card enriquecido e widget de duplicatas filtram `user_id` em views sem a coluna (CORE-014 `useCompaniesCompletoView.ts:12-15`; CORE-015). "Registrar interação" no estado vazio não tem `onClick` (CORE-029) |
| `/empresas/:companyId/analytics` | Analytics da empresa | Indicadores da conta | **[REAL]** (lê o mesmo banco; `01_core_crm.md:91`). O benchmark do setor foi removido por falta de fonte (REV-039) |
| `/grupos-economicos` | Grupos Econômicos | Lista os grupos (`grupos_economicos`, 1.334 linhas) e suas empresas | **[PARCIAL]** só leitura: vincular empresa ao grupo (`add_to_economic_group`) não tem chamador (REV-028). A tabela gêmea `economic_groups` tem 0 linhas e duplica a estrutura (relatório 06/12) |
| `/clientes` | Clientes 360 | Visão 360 do cliente: `vw_cliente_completo`, `vw_empresas_hierarquia`, `vw_cooperativas_estrutura` (hierarquia confederação → central → singular → PAC), `vw_empresa_historico_completo` | **[REAL]** leitura (`src/pages/Clientes.tsx`; views read-only da migration `20261126180000`). Rota com `<Protected>` |
| `/parceiros` | Fornecedores e Transportadoras | Ranking e homologação de fornecedores e transportadoras a partir de views espelhadas | **[PARCIAL]** só leitura. `suppliers.categoria/tipo` estão 100% vazios; os papéis "prestador" e "parceiro" não existem (relatório 06/12). Rota admin. A ficha do fornecedor deve abrir com os campos da categoria escolhida (no Bitrix era um "layout" por tipo de fornecedor, trocado à mão; RB-155; C10-V-01) (C10, v1.7) |
| `/admin/qualidade-cadastral` | Qualidade cadastral | Cobertura do vínculo com o Bitrix (`v_bitrix_coverage`) e lacunas de preenchimento | **[REAL]** leitura (`src/pages/QualidadeCadastral.tsx`) |
| `/cadastro` | Cadastro | Abas **Empresa**, **Pessoa**, **Vínculo** e **Pendências**. Empresa e Pessoa gravam com `insertExternalData`; Vínculo grava em `entity_relationships` (`useCreateEntityRelationship`) | **[PARCIAL]** não verifica duplicidade antes de criar. O CNPJ só tem validação `max(20)` (`src/pages/cadastro/EmpresaForm.tsx:17`). `entity_relationships` está vazia, não tem FK e não é limpa quando o registro é excluído (CORE-047). A tela fica fora do layout padrão (CORE-013) |
| `/deduplicacao` | Deduplicação | Detecta duplicatas por similaridade no navegador (`src/lib/fuzzyDedup`, `useDedupEngine`) e mescla com a RPC `merge_records_atomically` (`useMergeRecords.ts:43`) | **[PARCIAL]** só varre os primeiros 2.000 registros (`useDedupEngine.ts:65-69,82-86`) e só os do próprio usuário (`companies.user_id = userId`); como 94% não têm dono, quase nada é varrido. Não aparece no menu, só no Ctrl+K (CORE-021, CORE-028) |
| `/enrichment` | Enriquecimento | Painel de enriquecimento (Firecrawl, LinkedIn/EnrichLayer, e-mail finder/verifier, telefone) | **[PARCIAL]** o card "Custo" é texto fixo "R$ 0 / sem APIs pagas" (REV-030, `Enrichment.tsx:60`). Os segredos das APIs não foram verificados (MKT-059) |
| `/mapa-empresas` | Mapa | Mapa (Leaflet) com geocodificação Nominatim gravada em `company_addresses` | **[REAL]** (`MapaEmpresas.tsx:139-140`, `pages/mapa/companyQueries.ts:12-13`). Chamadas a Nominatim/ipapi saem direto do navegador, sem proxy (MKT-039) |
| `/territorios`, `/territory-optimization` | Territórios / otimização | Divisão por território; sugestão de IA | **[PARCIAL]** qualquer usuário edita qualquer território (REV-007). "Aplicar" mostra só o toast "em breve" (REV-008, `TerritoryRecommendationCard.tsx:72`) |
| `/admin/field-mapping` | Mapeamento de campos | Mapeia os campos do banco (apoio a `FIELD_MAPPING.md`; edge `ai-suggest-mapping`) | **[REAL]** NÃO VERIFICADO em uso |

### 3.2 Contatos

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/contatos` | Contatos | Lista e cria contatos (`contacts`, 4.755) com papel no contato: owner, manager, buyer, contact, decision_maker, influencer (`FUNCIONALIDADES_SISTEMA.md`) | **[REAL]** |
| `/contatos/:id` | Detalhe do contato | Abas Comercial, Comportamental e Dados; redes sociais; datas importantes; preferências | **[PARCIAL]** as abas Comercial, Comportamental e Dados dão erro porque o proxy força `user_id` em views sem a coluna (CORE-003/010/011; causa em `external-data/index.ts:324-326`). As preferências de horário não aparecem no formulário |
| `/contatos/:id/ficha-360` | Ficha 360 | Timeline, prontidão, churn, próxima ação, resumo de conversa (edge `ficha360-conversation-summary`) | **[PARCIAL]** não mostra interações (CORE-001). O CTA "Registrar interação" envia `p_contact_id`, mas a RPC aceita `p_company_id` (CR8, `ProximaAcaoCTA.tsx:106`) |
| `/relatorio/:id` | Relatório do contato | Relatório imprimível do contato | **[REAL]** NÃO VERIFICADO |
| `/network` | Network | Rede de relacionamentos entre contatos e empresas | **[REAL]** leitura |
| `/perfis-comportamentais` | Perfis comportamentais | Perfis DISC/PNL gerados por IA (`generate-behavioral-profile`, `disc-analyzer`) | **[PARCIAL]** várias tabelas comportamentais estão com 0 linhas e sem produtor (IA-002..011) |
| `/whatsapp/importar` | Importar WhatsApp | Importa conversas e transcrições em lote (edge `whatsapp-import`) | **[PARCIAL]** nenhum link de menu aponta para a tela (CORE-028) |
| `/historico` | Histórico unificado | Linha do tempo de interações | **[REAL]** fora do layout padrão |
| `/eventos` | Eventos de cliente | `vw_timeline_cliente` | **[PARCIAL]** a rota abre **sem login e sem MFA** (UX-002, `AppRoutes.tsx:177`) |

### 3.3 Carteira, rodízio e distribuição (regra de negócio central)

| Rota | Tela | O que faz | Status |
|---|---|---|---|
| `/carteira` | Carteira e ativação | Painel do vendedor e do gestor: `vw_dashboard_vendedor_v2`, `vw_resumo_diario_vendedor`, `vw_quem_ativou`, `vw_quem_inativou`, `vw_risco_inativacao`, `vw_clientes_prioridade`, `vw_top_clientes_vendedor`, `vw_matriz_filiais`, `vw_historico_carteira` (`src/hooks/useCarteira*`) | **[PARCIAL]** a tela existe e lê dados, mas **não há compras**: `customer_purchases` = 0 linhas e só 2 empresas com CLIENTE_ATIVO. A ativação depende de `registrar_pedido_erp`, que ninguém chama (REV-001) |
| `/rodizio` | Rodízio | Módulo `LeadRoutingModule` com abas Equipe, Regras, Handoff e Métricas; `src/lib/rodizioRpc.ts`; hooks `useRodizio*`. Crons `singu-rodizio-segmentar` (01:00), `singu-rodizio-bloqueios` (07:10), `singu-rodizio-closer` (segunda 06:00), `singu-rodizio-sdr` (segunda 06:10) | **[PARCIAL]** o motor roda (9–10 execuções REAL, a última em 23/11), mas com **0 rotações**: ninguém passou pela onda inicial e não há compras (plano SI-17; `banco.json` rodizio_execucoes 10). A rota é só de admin (`AppRoutes.tsx:139`) e falta no menu lateral (REV-016) |
| `/aprovacoes-follow-up` | Aprovações de follow-up | Gestor aprova follow-ups | **[REAL]** NÃO VERIFICADO com dado |
| `/lead-scoring`, `/lead-scoring/config`, `/lead-scoring/automations` | Lead scoring | Score com decaimento temporal (edges `lead-scorer`, `lead-score-cron`, `lead-score-threshold-runner`) | **[PARCIAL]** `lead_status` = 'novo' em 100% das empresas (D_banco_vivo). O runner tem SSRF sem `safeFetch` (SEG-016) |

### 3.4 CRM de vendas (sobreposição com o Champions)

| Rota | Tela | Status |
|---|---|---|
| `/pipeline` | Pipeline de deals (kanban de 6 etapas, §4) | **[PARCIAL]** só 3 deals no banco. Os filtros não filtram. O win/loss não é capturado (REV-004). "Criar deal rápido" usa parâmetros errados |
| `/interacoes` (e `/whatsapp` → `/interacoes?canal=whatsapp`) | Conversas/interações (`interactions`, 10.461) | **[REAL]** leitura e registro |
| `/inbox` | Caixa de entrada unificada | **[PARCIAL]** só no Ctrl+K |
| `/tarefas` | Tarefas | **[PARCIAL]** `complete_task` tem 2 assinaturas em produção, então a chamada é ambígua (CORE-002) |
| `/calendario` | Calendário | **[REAL]** |
| `/metas`, `/performance` | Metas, ranking e performance | **[PARCIAL]** escondem erros; métricas calculadas no navegador (REV-006, REV-011) |
| `/comissoes` | Comissões (edge `comissoes-gestao`) | **[PARCIAL]** tabelas e 7 RPCs existem, mas a tela está incompleta (REV-002). Sobrepõe o Champions |
| `/funil-vendas`, `/forecasting` (+`/setup`), `/revops`, `/win-loss` (+`/setup`) | Funil, previsão, RevOps, ganho/perda | **[PARCIAL]** (REV-*). Fora do menu lateral (REV-016) |
| `/customer-success` (+`/account/:id`) | Saúde do cliente (edge `cs-health-recalc`) | **[PARCIAL]** |
| `/deal-rooms` (+`/:id`) | Salas de negociação compartilháveis | **[PARCIAL]** |
| `/playbooks`, `/playbooks/:id`, `/playbooks/battle-cards/:id` | Playbooks e battle cards | **[PARCIAL]** |
| `/abm`, `/abm/campanhas`, `/abm/:id` | Account-Based Marketing | **[PARCIAL]** |
| `/erp` | "ERP · Produtos & Propostas" | **[PARCIAL]**, sempre vazio: 7 tabelas fora da allowlist e o erro é engolido (`PLANEJADO_NAO_EXECUTADO.md` §6.1) |

### 3.5 Inteligência, IA e análise

`/` (Dashboard; **[PARCIAL]** tem números fixos como "94.2%" em `DashboardStatsGrid.tsx:62`), `/insights`, `/nlp-analytics`, `/analytics`, `/inteligencia-ramos`, `/intelligence`, `/intelligence/auditoria`, `/intelligence/relacionamento/auditoria`, `/bi`, `/report-builder`, `/relatorios-customizaveis`, `/assistente` (assistente de IA / pergunte ao CRM), `/conversation-intelligence` (+`/setup`), `/intent` (+`/setup`), `/crm/copywriting`, `/knowledge-base`, `/suporte`.

Status geral: **[PARCIAL]**. A IA roda via DeepSeek (cerca de 33 edges leem `DEEPSEEK_API_KEY`). Há dado fictício em vários hooks (`useEmotionalIntelligence.ts:53,73`, `useDealVelocity.ts:67`, `suggest-next-action:192`), e sete tabelas comportamentais não têm produtor (`00_CONSOLIDADO.md` §2 item 2).

### 3.6 Marketing e automação

`/marketing`, `/marketing/forms/:id`, `/marketing/lead-magnets/:id`, `/campanhas`, `/sequencias`, `/nurturing`, `/automacoes`, `/landing-pages`, `/sms-marketing`, `/nps`, `/documentos`. Páginas públicas: `/lp/:slug`, `/f/:slug`, `/lm/:slug`, `/survey/:token`, `/dr/:token` (deal room do comprador), `/signature/:token`.

Status: **[PARCIAL]**.
- O motor de `/automacoes` não executa nenhuma das 59 regras (MKT-041).
- O nurturing repete a mesma etapa (MKT-001).
- O SMS falha no insert (MKT-002).
- Não existe disparo de campanha de e-mail (MKT-042).
- A assinatura pública dá 500 (`get-signature`).

Fora do papel aprovado: marketing e cadência são do Champions e do Multiplixe.

### 3.7 Administração, segurança e plataforma

`/configuracoes`, `/notificacoes`, `/notificacoes/configuracoes`, `/onboarding`, `/seguranca`, `/admin`, `/admin/roles`, `/admin/permissions`, `/admin/role-permissions`, `/admin/seguranca`, `/admin/schema-drift`, `/admin/email-diagnostics`, `/admin/voice-diagnostics`, `/admin/lux-config`, `/admin/secrets-management`, `/admin/conexoes` (+`/logs`), `/admin/audit-trail`, `/admin/knowledge-export`, `/admin/error-logs`, `/admin/docs`, `/admin/feature-flags`, `/admin/error-budget`, `/admin/insight-feedback`, `/admin/behavioral-regen-audit`, `/admin/telemetria`, `/admin/readiness`, `/admin/automacoes`, `/admin/ia`, `/admin/workspaces`, `/admin/observabilidade`, `/admin/component-gallery`.

Páginas públicas e técnicas: `/auth`, `/reset-password`, `/sso/callback`, `/status` (edge `system-health`), `/design-system`, `*` (NotFound).

Status: **[REAL]** no geral, com brechas:
- quem não tem papel passa por qualquer guarda (SEG-010, `RequirePermission.tsx:21`);
- 11 views SECURITY DEFINER furam a RLS (SEG-017);
- não há retenção LGPD (SEG-001) nem backup externo (SEG-002).

Observação: `/admin/knowledge-export` é uma exportação, o que esbarra na regra "nenhuma informação sai do sistema". NÃO VERIFICADO o que exporta.

### 3.8 Edge functions (114 com código no repo)

Fonte: `supabase/functions/*/index.ts` e `inventario/estado/edges.json` (gerado em 04/12). Marcadas com † as que **não têm chamador no repo**: attribution-calculator, auto-rebatch-behavioral, bitrix24-webhook, coop004-pacs-report, enrich-contacts, evolution-bitrix-connector, health-aggregate, mcp-server, submit-signature e sync-product-catalog.

**Cadastro, dados e integrações**
- `external-data`: proxy único das telas para o banco, com allowlist de tabelas/RPCs, 100 req/min e cliente com escopo do usuário (`external-data/index.ts`, 407 linhas).
- `bitrix-outbound`: MKT-045, envia empresa ou contato do Singu ao Bitrix24, um por chamada, idempotente por `bitrix_*_id`; deals ficam de fora.
- `bitrix24-webhook`†: recebe eventos do Bitrix (fim de ligação) e grava contato e interação.
- `evolution-bitrix-connector`†: v7, ponte Evolution↔Bitrix (`/inbound`, `/outbound`, `/open-chat`).
- `evolution-webhook`: recebe mensagens do WhatsApp (Evolution) com segredo compartilhado.
- `evolution-api`: 44 ações de envio pelo Evolution; sem chamador na UI (§6.5 do planejado).
- `whatsapp-import`: importa mensagens e transcrições em lote.
- `incoming-webhook`: entrada genérica de webhooks com quotas, mapeamento de payload e DLQ.
- `process-webhook-dlq`: reprocessa a DLQ com backoff (cron).
- `lux-trigger`: dispara o n8n do "Lux Intelligence".
- `lux-webhook`: recebe o retorno do n8n e cria até 50 stakeholders como contatos.
- `enrich-contacts`†: casa contatos por variantes de telefone em lote.
- `enrichlayer-linkedin`: perfil do LinkedIn via EnrichLayer.
- `firecrawl-scrape`: raspa sites (Firecrawl).
- `social-profile-scraper`, `social-events-detector`, `sync-social-interests`, `social-behavior-analyzer`: redes sociais do contato.
- `email-finder`, `email-verifier`: acham e validam e-mails.
- `phone-validator`: valida telefone (libphonenumber).
- `bulk-revalidate`: fila de revalidação de contatos (`validation_queue`, teto de 50 mil).
- `validation-queue-worker`: consome essa fila (cron).
- `coop003-executor`: preenche o CNPJ de empresas a partir de uma lista (PLT-043: tocou 1.135 empresas fora do repo e está parada).
- `coop004-pacs-report`†: lista os PACs de um grupo sem CNPJ.
- `sync-product-catalog`†: espelha os produtos do Promo Gifts (`doufsxqlfjyuvxuezpln`) em `public.products`, chave `sku`.
- `mcp-server`†: servidor MCP v1.2.0 (token próprio, 120 req/min).
- `connection-tester`, `connection-introspect`, `connection-anomaly-detector`: testam e monitoram conexões.
- `ai-suggest-mapping`: sugere mapeamento de campos por IA.

**Carteira, vendas e RevOps**
- `comissoes-gestao`: proxy de gestor para aprovar e pagar comissão.
- `territory-optimization`: sugere territórios.
- `lead-scorer`, `lead-score-cron`, `lead-score-threshold-runner`: score de lead.
- `mql-evaluator`: avalia MQL (cron).
- `forecast-analyzer`, `forecast-narrative`, `forecast-snapshot-cron`, `demand-forecast`: previsão.
- `revops-snapshot-builder`: fotos de RevOps (cron).
- `win-loss-analyzer`, `win-loss-record-deal`: ganho e perda.
- `deal-room-share`, `deal-room-buyer-view`, `deal-room-health`: salas de negociação.
- `cs-health-recalc`: saúde do cliente (cron).
- `detect-churn-risk`: risco de churn.
- `rfm-analyzer`: RFM, sem compras.
- `generate-offer-suggestions`: sugere oferta a partir do catálogo espelhado.
- `abm-account-scorer`, `abm-whitespace-analyzer`: ABM.
- `attribution-calculator`†: atribuição.
- `playbook-generator`, `playbook-recommender`: playbooks.
- `next-best-action`, `suggest-next-action`: próxima ação.

**IA, comportamento e voz**
- `ai-assistant`: assistente.
- `ask-crm`: transforma pergunta em SQL.
- `conversational-search`, `semantic-search`, `visual-search`: buscas.
- `ai-email-refine`, `ai-writing-assistant`: escrita.
- `email-thread-summary`, `meeting-summary`, `ficha360-conversation-summary`: resumos.
- `conversation-analyzer`, `conversation-coaching-digest`: análise e coaching.
- `disc-analyzer`, `generate-behavioral-profile`, `retry-behavioral-profile`, `auto-regen-behavioral-profiles`, `auto-rebatch-behavioral`†, `process-behavioral-regen-queue`: perfis comportamentais.
- `objection-handler`, `objection-context-summary`: objeções.
- `generate-insights`: insights.
- `intent-tracker`, `intent-aggregator`, `intent-pixel-snippet`: sinais de intenção (pixel).
- `elevenlabs-tts`, `elevenlabs-scribe-token`, `voice-to-text`, `voice-agent`, `voice-ai-health`: voz.

**Marketing e notificações**
- `sequence-processor` (cron de 5 min) e `sequence-track` (pixel e cliques): sequências.
- `nurturing-runner`: nurturing (cron).
- `send-sms-campaign`: SMS (Twilio).
- `send-transactional-email`: e-mail (Resend).
- `send-survey`: pesquisas (NPS/CSAT).
- `form-submit-handler`: formulário público.
- `send-push-notification`: Web Push, VAPID ausente.
- `smart-notify`: notifica pelo WhatsApp via Evolution, sem `EVOLUTION_API_KEY`.
- `smart-reminders`, `check-notifications`, `client-notifications`, `template-success-notifications`, `weekly-digest`: lembretes e resumos.
- `get-signature`, `submit-signature`†: assinatura de documento.

**Segurança e observabilidade**
- `validate-access`: bloqueio por IP e país.
- `detect-new-device`: dispositivo novo.
- `clear-must-reset-flag`: força troca de senha.
- `audit-analytics`: auditoria.
- `health`, `health-aggregate`†, `system-health`, `check-health-alerts`, `error-budget`, `email-pipeline-health`, `crm-automation-monitor`: saúde e alertas.

**Edges no projeto sem código no repo (43)**
O projeto Supabase também hospeda 43 funções de outro sistema, mantidas por decisão do dono de 08/11 (`docs/agentes/edges-externas.md`; `scripts/inventario/edges-externas.txt`). 23 delas rodam **sem JWT**:
- bigquery-cnpj-proxy, bigquery-proxy, bitrix-extract-companies, bitrix24-proxy, bling-proxy;
- cloudflare-proxy, comtele-proxy, coop003-executor, coop004-pacs-report;
- evolution-proxy, fornecedores-proxy, lalamove-* (3), leadcontact-proxy, lusha-proxy, mapbox-proxy, mcp-query, phantombuster-proxy;
- rodonaves-unified, spot-unified, xbz-api-proxy, xbz-unified;
- mais 20 de IA/ML (media-pipeline, rag-embed-v2, nlp-pipeline…) chamadas pelo schema `zapp_history`.

Risco documentado: chaves do dono podem ser usadas sem credencial. Quem chama essas funções: NÃO VERIFICADO.

### 3.9 Tabelas principais (entidades) e campos-chave

Fonte: `FIELD_MAPPING.md` (15/04), migrations e `banco.json`.

- **`companies`** (57.475): a empresa.
  - Nomes e identificação: `nome_crm`, `nome_fantasia`, `razao_social`, `cnpj`, `cnpj_base`.
  - Segmento: `ramo_atividade`, `nicho_cliente`, `tags_array`.
  - Papéis em colunas booleanas: `is_customer`, `is_supplier`, `is_carrier`, `is_matriz`.
  - Dados da Receita: `porte_rf`, `situacao_rf`, `natureza_juridica`, `extra_data_rf`.
  - Grupo: `grupo_economico_id`.
  - Cooperativa: `tipo_cooperativa` (CONFEDERACAO, CENTRAL, SINGULAR, PAC, ENTIDADE_SISTEMA), `numero_cooperativa`, `matriz_id`, `central_id`, `singular_id`, `confederacao_id`.
  - Outros: `bitrix_company_id`, `cores_marca`, `lead_score`, `lead_status`, `user_id` (dono; vazio em 53.404), `status` (`company_status`), `data_source`.
- **Satélites da empresa:** `company_phones` (87.977), `company_emails` (56.923), `company_addresses` (91.154; fonte da verdade de endereço), `company_social_media` (99.245; fonte da verdade de redes), `company_cnaes` (287.500), `company_rfm_scores` (48.615).
- **`contacts`** (4.755): `company_id` (uma empresa só), cargo, papel, `relationship_stage`, perfis comportamentais, `bitrix_contact_id`, `data_source`. Satélites: `contact_phones` (3.142) e `contact_emails` (3.071).
- **`customers`** (48.623): ficha comercial 1:1 da empresa-cliente. **`vendedor_id` é a carteira real** (35.122 com vendedor, cerca de 5.400 por vendedor). Ligadas a ela: `customer_rotation_state` (48.623), `customer_ownership_history` (12; histórico de carteira), `customer_purchases` (0; compras vindas do ERP).
- **`suppliers`** (754) e **`carriers`** (114): fichas 1:1 de fornecedor e transportadora. `customer_contacts`, `supplier_contacts` e `carrier_contacts` estão vazias.
- **`salespeople`** (12): vendedores.
- **`config_regras_negocio`** (33): parâmetros, entre eles `DIAS_PARA_INATIVACAO=180`, `RODIZIO_CLOSER_ATIVO` e `RODIZIO_SDR_ATIVO`.
- **`rodizio_execucoes`** (10): execuções do rodízio.
- **`grupos_economicos`** (1.334; a gêmea `economic_groups` tem 0) e **`entity_relationships`** (0; vínculo N:N contato↔empresa).
- **`interactions`** (10.461), **`activities`** (8.442), **`deals`** (3), **`products`** (7.974; espelho do Gifts), **`audit_log`** (434.174), **`health_alerts`** (92.553).
- **Catálogos e staging:** `cnaes` (1.494), `cidades` (5.571), `staging_portal_sicoob` (4.423).
- **Schema `zapp_history`:** dados do Zapp hospedados no banco do Singu. Os crons `zapp-*` estão inativos.

**Funções SQL de contrato:**
- `get_contact_360_by_phone` (`20260401160405`);
- `get_companies_by_phones_batch` (`20260401174211`);
- `sync_interaction_from_zapp` (`20260401192028`);
- `get_contact_sidebar_by_phone` (`20261002154500`);
- `registrar_pedido_erp`: "Contrato ERP → SINGU", só service_role; grava `customer_purchases`; devolve erro `CLIENTE_NAO_ENCONTRADO` (`20260924153509`);
- `definir_hierarquia_cooperativa` e `merge_companies` (`20260720000005`);
- `merge_contacts` e `merge_records_atomically` (`20261013000821`);
- `get_duplicate_contacts` e `get_orphan_contacts` (`FIELD_MAPPING.md`).

---

## 4. Ciclo de vida e estados

| Entidade | Estados (em ordem) | Quem ou o que move | Evidência |
|---|---|---|---|
| Empresa: situação cadastral | `ativo`, `inativo`, `bloqueado`, `inadimplente`, `prospeccao` | Edição manual ou importação. Não achei regra automática que marque inadimplente; o Finance não escreve aqui (NÃO VERIFICADO) | enum `company_status` (`RELATORIO_MIGRACAO_CRM_2026-02-06`, relatório A) |
| Empresa: status comercial | PROSPECT → PROSPECT_ATIVADO → CLIENTE_ATIVO → EX_CLIENTE | Calculado pela view `vw_status_clientes` a partir das compras. Sem `customer_purchases`, ninguém vira CLIENTE_ATIVO (só 2) | migrations do rodízio bloco 1–3; relatório 06/12 |
| Cliente no rodízio | `NAO_ATIVADO` → `ATIVO` → `INATIVO` (180 dias sem compra, por `DIAS_PARA_INATIVACAO`) → volta ao anel e vai para outro vendedor | Crons de segmentação (diário 01:00), bloqueios (07:10), rotação de closer (segunda 06:00) e de SDR (segunda 06:10). O gestor decide as exceções | `banco.json` crons; `config_regras_negocio`; plano SI-04/SI-17 |
| Lead inbound | fila única → o gestor atribui → o vendedor tem **15 dias** para agir; sem ação, volta à fila | Decisão RN-06/RN-20 (26/11); o módulo de distribuição fica em modo manual | plano Bitrix §11 (SI-04 +) |
| Contato: relacionamento | unknown → prospect → qualified_lead → opportunity → negotiation → customer → loyal_customer → advocate; desvios at_risk e lost | Manual e por IA (insights) | `contacts.relationship_stage` (migrations) |
| Contato: funil | visitor → lead → mql → sql → opportunity → customer | `mql-evaluator` (cron) e lead scoring | migrations |
| Deal (kanban `/pipeline`) | lead "Novo Lead" (10%) → primeiro_contato (20%) → qualificacao (30%) → proposta (50%) → negociacao (70%) → fechamento (90%); ganho/perda | Vendedor arrasta (`move_deal_atomic`) | `src/components/pipeline/DealDialog.tsx:42-49` |
| Conta em CS | onboarding → adopting → mature → at_risk → churned | `cs-health-recalc` | migrations CS |
| Pedido de enriquecimento Lux | pending → processing → completed / error | `lux-trigger` → n8n → `lux-webhook` | `lux_intelligence`; `useLuxIntelligence.ts:101,141` |
| Sugestão de oferta | pending → presented → accepted / rejected | `generate-offer-suggestions`, vendedor | `offer_suggestions` |
| Origem do registro | `data_source`: CRM, SPA_CLIENTE, SPA_FORNECEDOR, SPA_TRANSPORTADORA, MERGED, MANUAL, LINKEDIN, LUSHA, LEADCONTACT, WHATSAPP | Gravado na importação ou criação | enum (`20260307132320`/baseline) |

---

## 5. Perfis, papéis e permissões

- **Papéis** (enum `app_role`): `admin`, `manager`, `salesperson`, `moderator`, `user`. A atribuição fica em `user_roles` e a checagem em `has_role()`. As permissões de rota são `view_analytics`, `view_audit`, `view_cadences`, `view_goals`, `view_playbooks`, `view_sales` e `view_settings` (`src/lib/routePermissions.ts`). As telas `/admin/*` usam `RequireAdmin`, e o admin exige MFA nível aal2 (`MFAGuard`).
- **Brechas:**
  - quem não tem papel passa por todas as guardas, como "acesso legado" (SEG-010, `RequirePermission.tsx:21`);
  - `/eventos` não tem proteção (UX-002);
  - risco de lockout de MFA (R8, `ESTADO_ATUAL.md`).
- **Visibilidade da carteira hoje:**
  - a RLS de `companies` filtra por `user_id`, mas 94% das empresas não têm dono (53.404 de 56.979);
  - a carteira real está em `customers.vendedor_id`, onde 35.122 clientes têm vendedor;
  - há 764 PACs com vendedor diferente do da sua singular e 8.555 empresas sem linha em `customers`;
  - a deduplicação só enxerga os registros do próprio usuário.

  Resultado: na tela de empresas o vendedor não vê a carteira dele. Já no Gifts o escopo é correto, porque o Gifts filtra por `customers.vendedor_id` (§6.3). Fonte: relatório consolidado de 06/12.
- **Decisões do dono de 06/12, ainda não implementadas** (memória `singu-cadastro-empresas-decisoes.md`):
  - (1) o vendedor vê só a própria carteira; gestor e admin veem tudo;
  - (1a) empresa sem responsável fica para o gestor distribuir;
  - (1b) consulta de existência por nome ou CNPJ com 4 respostas possíveis;
  - (1d) a singular é dona dos seus PACs, e o cliente pode pedir mudança;
  - fornecedores e transportadoras ficam liberados para todos (decisão 24/09, memória Zapp `banco-unico-singu`).
  - Pendentes: 1b (resto) e 1c, que é usar o "Responsável" do Bitrix como carteira inicial (51.131 empresas, 23 pessoas).
- **Planejado:** login Google Workspace e provisionamento de acesso pelo DP V3 (D36). O app do Promo Lux é só do coordenador comercial e do time de inteligência; o vendedor não acessa (LX-01). **[PLANEJADO]**

---

## 6. Integrações

### 6.1 Entradas (o que o SINGU recebe)

| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Bitrix24 (carga inicial) | Cerca de 49 mil empresas (`bitrix_company_id` em 49.241 a 49.436) e cerca de 4,4 mil contatos, vindos de COMPANY/CONTACT e dos SPAs cliente, fornecedor e transportadora | Export de 10/02/2026 + staging + edge externa `bitrix-extract-companies` (sem código no repo). Origem gravada em `data_source` = SPA_* | **[REAL]**, carga feita | `bitrix-outbound/index.ts` (cabeçalho, 01/12: 4.446/4.729 contatos e 49.436/57.475 empresas com id Bitrix); relatório C de 06/12 |
| Bitrix24 (dia a dia) | Fim de ligação → contato e interação | `bitrix24-webhook` (form-urlencoded) | **[PARCIAL]** sem chamador configurado; busca contato de **qualquer** usuário com `ilike` (MKT-015, `bitrix24-webhook/index.ts:110-114`) | `edges.json` |
| Redes sociais do Bitrix | Instagram, LinkedIn, Facebook e Contacts | Workflow n8n "Importação Redes Sociais - Bitrix24 → Supabase" (6 nós de código, disparo manual) | **[REAL]** histórico; 31–45 mil redes e "Sobre" ficaram de fora | `\\192.168.1.200\...\Singu\03 - APIs e Integrações\workflow_importacao_completa.json`; relatório C |
| Zapp Web V2 | Interação de cada conversa encerrada | Outbox do Zapp (`crm_sync_outbox`, depois de `conversation_closures`) → RPC `sync_interaction_from_zapp` no banco do Singu | **[PARCIAL — parada]**: código existe, mas em 06/12/2026 a fila tinha 474 itens nunca tentados (mais antigo ~70 dias) porque faltam os segredos `crm_sync_outbox_url`/`crm_sync_outbox_cron_secret` no Zapp — nenhuma interação chega ao Singu hoje | `~/projetos/Zapp_Web_V2/supabase/functions/crm-integration/index.ts:626`; commit Zapp `1d57bbfdf48` (#3708) |
| Evolution (WhatsApp do próprio Singu) | Mensagens recebidas pela instância `wpp2` | `evolution-webhook` | **[PARCIAL]** provado uma vez em 25/11 com dado sintético. A instância está "connecting", com 0 mensagens em 7 dias. Faltam apontar o webhook no painel Evolution, ler o QR e configurar `EVOLUTION_API_KEY` | `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md`; `banco.json` |
| Champions / ERP (compras) | Pedido emitido → `customer_purchases` → ativa o cliente e alimenta RFM e rodízio | RPC `registrar_pedido_erp` (só service_role) | **[PLANEJADO]**, **sem chamador**: 0 linhas; o Champions não referencia a RPC (grep vazio em `~/projetos/Promo_Champions_V2.1`) | migration `20260924153509`; REV-001 |
| Promo Gifts (catálogo) | Produtos (7.974) para sugestão de oferta | `sync-product-catalog` (lê `ERP_SUPABASE_URL`, chave `sku`) | **[PARCIAL]**: sem cron e sem chamador (MKT-040) | `edges.json` |
| n8n "Lux Intelligence" | Enriquecimento de empresa e stakeholders | `lux-trigger` → n8n → `lux-webhook` | **[PARCIAL]**: o n8n externo não foi inspecionado (CORE-061) | `useLuxIntelligence.ts:101,141` |
| Enriquecimento de CNPJ (histórico) | Dados da Receita para cerca de 20 mil empresas | BigQuery `basedosdados.br_me_cnpj` + webhook n8n "CNPJ-01" (fora do repo). 8.489 seguros importados e 11.595 por telefone/endereço (TIER1–3). **Parado desde 28/02** | **[REAL]** histórico, hoje parado | relatório C de 06/12 |
| Coop003 | CNPJ de cooperativas por lista | `coop003-executor`, edge que deu UPDATE em `companies` sem passar pelo repo: 1.135 empresas, 1.799 ainda elegíveis | **[PARCIAL]**, parado | PLT-043 |
| Formulários públicos, pixel de intenção, webhooks genéricos | Leads e sinais | `form-submit-handler`, `intent-tracker`, `incoming-webhook` (HMAC opcional) | **[PARCIAL]** | §3.6 |
| Planilhas e stagings não carregados | `*_AGENCIAS_AUDITADAS_2026-10.xlsx`; `stg_bcb_cooperativas`, `stg_portal_sicoob`, `stg_site_sicoob_pacs` (4.472); Whaticket (cerca de 27,9 mil, só 60 importados); Polichat 11.730; Gmail 6.112; Bling (3 contas, CNPJ em 78–95%) | — | **[PLANEJADO]** / nunca processados | relatórios A, C e consolidado de 06/12 |

### 6.2 Saídas (o que o SINGU entrega)

| Para quem | O quê | Meio | Status |
|---|---|---|---|
| Bitrix24 | Uma empresa ou um contato por chamada | `bitrix-outbound` (MKT-045), botão manual | **[PARCIAL]** sem sincronização automática de lead, deal ou atividade |
| n8n (Lux) | Pedido de enriquecimento | `lux-trigger` | **[PARCIAL]** |
| Cliente (e-mail, SMS, WhatsApp, push) | Campanhas, pesquisas, notificações | Resend, Twilio, Evolution e Web Push | **[PARCIAL]** sem disparo real (MKT-002/003/042) |
| Consumidores de dado (Gifts, Zapp, Finance, Fator X) | Cadastro de empresas e contatos | Cada consumidor lê direto no banco pela própria ponte (§6.3). **Corrigido em 09/12/2026 (v1.6):** o Singu **tem** a outbox do kit `promo-tarefas` desde a `20261207015200_promo_eventos` (tabelas `outbox`, `outbox_entregas`, `evento_destinos`, `evento_inbox` + as 4 funções, conferidas em produção) e, pela branch `claude/feat-barramento-singu-261209-1120`, o código de entrega e a tela `/admin/barramento`. Ainda **não publica nada**: 0 rotas e 0 eventos até o dono aplicar o painel, publicar as 2 edges, cadastrar os segredos, agendar o cron e cadastrar a primeira rota. API de leitura segue inexistente | **[PARCIAL]** |
| Clientes de IA (MCP) | Ferramentas sobre o CRM | `mcp-server` | **[PARCIAL]**: nenhuma ferramenta retorna sucesso (F39) |

### 6.3 De onde os outros sistemas leem cliente, empresa e contato

| Sistema | Lê do Singu? | Como | Escopo e credencial | Evidência |
|---|---|---|---|---|
| **Promo Gifts V4** (orçamento) | **Sim** | Edge `crm-db-bridge` no projeto do Gifts. "Substitui completamente o acesso a bitrix_clients". Tabelas: companies, contacts, company_addresses, company_social_media, contact_emails, contact_phones, customers, suppliers, carriers (colunas em allowlist). Usada no seletor de empresa do orçamento (`CompanySearchDropdown`), em `useClientBrandSignals` e em seller-links | Service role no servidor; o vendedor vê a própria carteira por `customers.vendedor_id` + clientes sem dono (decisão 15/11); fornecedor e transportadora sem escopo. Escrita bloqueada para vendedor (`VENDOR_WRITE_TABLES` vazio) e com MFA aal2 para os demais | `~/projetos/Promo_Gifts_V4/src/lib/crm-db.ts:1-15`; `supabase/functions/crm-db-bridge/query-policy.ts`, linhas 332-382; `index.ts:228,1017-1028` |
| **Zapp Web V2** (WhatsApp) | **Sim**, e também escreve | Edge `crm-integration`: contactLookup, contactLookupBatch, RPCs em allowlist (`get_companies_by_phones_batch`, `get_contact_360_by_phone`, `get_contact_intelligence_by_phone`, `get_contact_sidebar_by_phone`, `search_contacts_advanced`); `mutate` em companies e contacts (admin/supervisor); outbox → `sync_interaction_from_zapp`. Adaptador `singu-adapter.ts` (CT-002: empresa, logo, vendedor, ativo, pedidos, valor, RFM) | Confere `EXPECTED_EXTERNAL_PROJECT_REF = pgxfvjmuubtbowutlide`. Selo "Singu CRM" × "Zapp CRM" (`useContactSource.ts`) | `~/projetos/Zapp_Web_V2/supabase/functions/_shared/crm-integration-contract.ts`; `src/services/crm/singu-adapter.ts` |
| **Promo Finance V2** | **Sim**, só leitura | Edge própria `external-data` (companies + customers/suppliers + contacts); hooks `useClientesFornecedores`, `useExpertContext` | Chave de serviço do Singu no Finance | `~/projetos/Promo_Finance_V2/.env.example:96-99` ("Gestão de Clientes … SOMENTE-LEITURA"); `supabase/functions/external-data/index.ts:241-249` |
| **Fator X V2** (DataHub) | **Sim**, declarado | `datahub-query` e `datahub-mcp-server` (Clientes = companies com `is_customer`; Contatos); `auto-facts.ts:20` lê `config_regras_negocio`; espelho `crm_*` com `external_ref` | Usa **chave anon** (`SUPABASE_ANON_KEY_BANCODADOSCLIENTES`). Sob a RLS por `user_id` deve enxergar pouco (NÃO VERIFICADO). A regra cita a tabela `clients`, mas no Singu a tabela é `customers` | `~/projetos/Fator_X_V2/supabase/functions/datahub-query/index.ts:45-49`; `datahub-mcp-server/index.ts:53-61`; `src/config/datahub-entities.ts:52,78,106`; `docs/agentes/regras-dominio.md:20-60` |
| **Promo Champions V2.1** (dono do pedido) | **Não** | Tabela própria `public.clients` (migration `20251214012659`). A ponte genérica `external-db-bridge` (clients, salespeople, sales…) está marcada "sem consumidor comprovado" e só aparece na tela de configuração | — | `~/projetos/Promo_Champions_V2.1/docs/estado/13_INTEGRACOES.md:96`; `src/components/admin/ExternalDBSettings.tsx:27`; grep por `registrar_pedido_erp`/`customer_purchases` vazio |
| **Promo Lux V2** (captação) | **Não** | Banco próprio `pttzwlbidamibjssqiqb` com `companies`, `lusha_contacts`, `lead_scores`, `stakeholders` e `scrape_jobs`. O Singu aparece lá só como banco proibido | — | `~/projetos/Promo_Lux_V2/AGENTS.md:108` |
| **Promo Supply V2** | Só em docs | Memória: segredo `SINGU_SUPABASE_SECRET_KEY` no GitHub Actions do Supply. Integração por código NÃO encontrada | — | `~/projetos/Promo_Supply_V2/AGENTS.md:95` |
| **Visão V2** | Só leitura externa (doc) | — | — | `~/projetos/Visao_V2/docs/agentes/banco.md:12` |
| **Sales Machine V1** | Decisão: "SINGU é o CRM. Não construir CRM próprio" | — | — | `~/projetos/Sales_Machine_V1/.contexto-compartilhado/decisoes-recentes.md:24` |

### 6.4 Serviços externos

| Serviço | Uso | Status |
|---|---|---|
| DeepSeek | IA de cerca de 33 edges (antes Lovable AI) | **[REAL]** NÃO VERIFICADO o segredo em produção |
| ElevenLabs | Voz (TTS e transcrição) | **[REAL]** NÃO VERIFICADO o segredo |
| Firecrawl | Raspagem de site e redes | **[PARCIAL]** segredo NÃO VERIFICADO |
| EnrichLayer | Perfil LinkedIn | **[PARCIAL]** segredo NÃO VERIFICADO |
| Evolution API | WhatsApp (entrada `evolution-webhook`, saída `evolution-api`/`smart-notify`) | **[PARCIAL]** falta `EVOLUTION_API_KEY`/`EVOLUTION_INSTANCE_NAME` |
| Twilio | SMS | **[PARCIAL]** insert falha |
| Resend | E-mail transacional | **[PARCIAL]** |
| Bitrix24 | Entrada e saída (§6.1/6.2) | **[PARCIAL]** |
| n8n | Lux Intelligence; histórico de importação de CNPJ e redes | **[PARCIAL]** |
| Nominatim / ipapi / Leaflet CDN | Mapa e geolocalização | **[REAL]** sem proxy |
| Lusha, LeadContact, PhantomBuster, BigQuery (proxies), Bling, Mapbox, XBZ, SPOT, Rodonaves, Lalamove, Comtele | Edges **externas** hospedadas no mesmo projeto, sem código no repo | Uso NÃO VERIFICADO; no código do Singu, "lusha" só aparece no enum `data_source` e nos tipos |
| Apollo, BrasilAPI, ReceitaWS, CNPJá, BCB Olinda | Citados em planos (SI-05) e na skill; **0 ocorrências** no código do Singu (grep) | **[PLANEJADO]** |
| Proxycurl, Stripe, GitHub, Slack, PagerDuty | Prometidos em docs | **[PLANEJADO]** (`ESTADO_ATUAL.md` integrações 🟦) |

### 6.5 Enriquecimento: resumo das fontes

1. **Receita Federal via BigQuery** (`basedosdados.br_me_cnpj`) + n8n CNPJ-01. Lote único, parado desde 28/02. 15.596 casamentos TIER3 foram de baixa confiança e 5.720 cooperativas foram casadas só por endereço.
2. **Bitrix24**, que já trazia CNPJ em só 0,9% das empresas.
3. **Lux Intelligence** via n8n (stakeholders).
4. **Firecrawl e EnrichLayer** sob demanda na ficha do contato.
5. **Validação de telefone e e-mail** (`phone-validator`, `email-verifier`, `validation-queue-worker`).
6. **Coop003**, lista de CNPJs de cooperativas.

O planejado e ainda não feito é enriquecimento automático no cadastro (CNPJá, BrasilAPI ou OpenCNPJ) com reprocessamento periódico (SI-05). Lusha, LeadContact, PhantomBuster e Apollo não têm código no Singu.

---

## 7. Linha do tempo no processo da empresa

1. **Captação: prospect ou lead.**
   - *Hoje:* empresas entram por carga em massa (Bitrix, BigQuery, coop003), por `/cadastro` (manual, sem checar duplicidade) ou como stakeholders do Lux Intelligence.
   - *Planejado:* site Promo_Brindes_V1, Hello (telefone), Zapp (WhatsApp/e-mail) e LinkedIn entram como `lead.criado`. O Promo Lux cria empresas ICP como `NAO_ATIVADO` no anel do rodízio (SI-09, LX-01) **[PLANEJADO]**.
   - *Quem:* time de inteligência comercial, SDR e gestor comercial.
2. **Qualificação e distribuição.**
   - O gestor comercial atribui o lead, e o vendedor tem 15 dias para agir.
   - O cliente tem dono em `customers.vendedor_id`.
   - O rodízio semanal entrega ao closer ou SDR as empresas inativas há 180 dias.
   - Status: motor **[PARCIAL]** (0 rotações).
3. **Atendimento.**
   - O vendedor conversa pelo Zapp. O Zapp consulta o Singu pelo telefone (sidebar 360) e, ao fechar a conversa, grava a interação no Singu **[REAL no código]**.
4. **Orçamento.**
   - No Promo Gifts, o vendedor escolhe a empresa no seletor que lê o Singu (`crm-db-bridge`) **[REAL]**.
   - Planejado: dados fiscais completos (IE, endereço de entrega alternativo, `modo_fiscal_padrao`) por API assinada (SI-01, SI-15) **[PLANEJADO]**.
5. **Pedido, crédito e faturamento.**
   - O Champions **não lê** o cliente do Singu. O Finance lê o cadastro só para consulta.
   - A compra deveria voltar ao Singu por `registrar_pedido_erp` para ativar o cliente e zerar o relógio de inativação. **Hoje não volta**: o elo pedido→carteira está quebrado.
6. **Pós-venda e recompra.**
   - Carteira, RFM, risco de inativação, NPS e CS no Singu **[PARCIAL]**, todos sem compras.
   - Gatilho de saída: um cliente sem compra há 180 dias volta ao anel do rodízio.

Gatilho de entrada no Singu: qualquer empresa ou contato novo. O Singu não participa de OS, compra, produção, gravação, expedição nem NF.

---

## 8. Planejado e ainda não feito, lacunas e conflitos

### 8.1 Cadastro de empresas e cooperativas (análise de 06/12/2026, 13 achados)

Fonte: `_docs/analise-cadastro-empresas-cooperativas-2026-12-06/00_RELATORIO_CONSOLIDADO.md` (cópia no servidor, em `02 - Planos e Análises`).

**Hierarquia de cooperativas inconsistente:**
- 869 PAs com central diferente da central da sua singular;
- 170 com confederação diferente;
- 55 com `singular_id` inválido;
- 235 PAs sem singular, 701 singulares sem central e 705 sem PA.

O modelo-alvo usa um único `parent_id` e um gatilho que deriva central, singular e confederação, mais `coop_sistema_id`, `numero_pa` e chaves únicas. Os 8 sistemas cooperativos estão em `coop_sistemas`, com totais divergentes. **[PLANEJADO]**

**Unimed, agro e bancos mal classificados:**
- 310 singulares e 206 PAs da Unimed estão no grupo COOPERATIVA_CREDITO, junto com Coamo, Coopavel, Cargill, Rabobank e Banco do Nordeste.
- Decisão do dono (2): são clientes comuns, só com grupo econômico.
- Decisão (3): as 6 cooperativas Uniprime viram "Independentes" com vínculo comercial. **[PLANEJADO]**

**CNPJ sem chave única:**
- 221 CNPJs repetidos em 445 linhas e 50 com tamanho errado;
- 3.403 raízes de CNPJ com mais de uma empresa, mas `matriz_id` está preenchido em só 10;
- número de PA inexistente e número de cooperativa em 7.415 de 11.451.

Planejado: trava única por CNPJ e dedupe síncrono na criação (SI-07, SI-01 +). **[PLANEJADO]**

**Papéis e subtipos:**
- prestador e parceiro não existem;
- 1.580 empresas estão sem papel;
- categoria e tipo de fornecedor estão 100% vazios.

O modelo-alvo usa `company_roles` (cliente, prospect, fornecedor_revenda, fornecedor_suprimentos, prestador_servico, transportadora, parceiro). Transportadora terá matriz/filiais e praças (`carrier_pracas`) de 3 fontes (API, raspagem e manual, com a manual vencendo) e uma área de conferência. Decisões (4) e (6). **[PLANEJADO]**

**Estatutários viram contatos:**
- cerca de 7.654 pessoas: Sicoob 3.729, Independentes 1.595, Cresol 780, Sicredi 582, Unicred 399, Ailos 226, Uniprime 176, CrediSIS 167;
- serão ligadas à singular. Decisão (5). **[PLANEJADO]**

**Contato preso a uma empresa só:**
- 1.804 contatos estão sem empresa, e `entity_relationships` (N:N) está vazia;
- o alvo é contato com várias empresas. **[PLANEJADO]**

**Estruturas duplicadas:** `grupos_economicos` (1.334) e `economic_groups` (0), com 10 políticas sobrepostas.

**Perdas históricas:**
- hard delete de 2.747 contatos em 21/03/2026;
- classificação por IA de 5.372 chats de WhatsApp perdida;
- 11.302 leads do Bitrix nunca migrados (19.872 no total, 19.102 nunca tratados);
- redes sociais e o campo "Sobre" excluídos na importação (31–45 mil);
- planilhas-modelo de ago–set/2025 (crédito, PIX, transportadoras do cliente, cores do logo, quadro societário, rodízio SDR) não incorporadas.

**Fases 0–6 do plano de saneamento.** Pendentes de decisão: 1b (resto) e 1c. Não executar REL BANC-006, que apagaria `carrier_*`/`supplier_*`. A skill `sicoob-sicredi-cooperativas` manda fazer hard delete, o que contraria a regra do dono.

### 8.2 Carteira e rodízio

- **REV-001.** Não há compras: `registrar_pedido_erp` não tem chamador, então o rodízio não rotaciona e a carteira não ativa. Depende do Champions (dono do pedido). As regras mudaram ao longo do ano:
  - 03/02/2026: ativo = compra a cada 6 meses;
  - 24/09: "compra = pedido emitido no ERP = Champions, não Bling";
  - 27/11: ativo/IPC/inativo, 48 h, 15 dias para lead parado;
  - há conflito de nome no termo "inativo".
  
  Fonte: memória de 06/12.
- **Regulamento de carteira 2025**, ainda **[PLANEJADO]** no sistema: no máximo 20 inativas por vendedor, com revisão semestral a partir de jan/2027.
- **Disputa de carteira (D39):** vale o primeiro contato registrado; o gestor decide em 24 h; a comissão não se divide. Sem tela. **[PLANEJADO]**
- **Contato herda o responsável da empresa** e a troca se propaga (SI-04). **[PLANEJADO]**
- **Histórico de carteira:** `customer_ownership_history` tem só 12 linhas; a decisão de fev/2026 foi recomeçar do zero. **[PARCIAL]**

### 8.3 Integrações que faltam (plano Bitrix→sistemas próprios, 26/11)

- **SI-01:** API assinada de consulta e criação de empresa/contato por id e CNPJ, com dedupe síncrono, para o Champions e o bot L1. **[PLANEJADO]**
- **SI-02:** eventos `empresa.criada/atualizada`, `contato.*`, `responsavel.alterado` (outbox). **[PARCIAL — 09/12/2026]** A infraestrutura está pronta: fila, código de entrega assinado, recebedor e painel de operação (ANDAMENTO EX-94). Já existe **um** produtor vivo em produção, e não é nenhum destes 4 tipos: o trigger `pix_accounts_historico_e_eventos` (habilitado, lido em `pg_trigger` em 09/12) chama `fn_chave_pix_publicar_evento` → `eventos_publicar` e publica os `fornecedor.chave_pix.*` do evento 44 (`20261207015300_chave_pix_fornecedor.sql`). Ele nunca disparou porque `pix_accounts` tem **0 linhas** — e, se disparasse hoje, o evento ficaria na `outbox` sem entrega, porque `evento_destinos` tem **0 rotas**. Falta, então: (a) o dono aplicar o painel, publicar as 2 edges, cadastrar os segredos, agendar o cron e cadastrar a rota; (b) **o produtor dos tipos de cadastro, escrito em 09/12/2026** (EX-96): a `20261209190000_barramento_produtor_cadastro.sql`, na branch `claude/feat-produtor-cadastro-261209-1900`, publica `empresa.criada`, `empresa.atualizada`, `responsavel.alterado`, `contato.criado` e `contato.atualizado` por gatilho AFTER em `companies` e `contacts`, chamando o `eventos_publicar` do kit na mesma transação do fato. Três coisas medidas antes de escrever: o responsável vivo é `companies.user_id` (a `customers`, que a `transfer_portfolio` atualiza, tem **0 linhas**, e a `customer_ownership_history` tem 12 linhas de teste de 04/02/2026); publicar todo UPDATE inundaria a fila (59.833 empresas, 14 gatilhos; 24.326 contatos, 21 gatilhos), então só a lista de identidade publica e o evento leva `campos_alterados`; e ~61% das empresas vieram de carga (`importacao_bitrix`), que não publica — como não publica nada com `app.bulk_import_mode = true`. O payload leva identidade e canais de contato, não inteligência interna nem dado pessoal sensível (sem DISC/VAK, `lead_score`, `notes`, CPF, nascimento ou nota pessoal). 22 asserções em PostgreSQL 16.15 local e teste na matriz do repo (`tests/rls/eventos_cadastro_produtor.sql`). **Falta ao dono aplicar a migration.**
- **SI-03:** ICP, lead scoring, fonte de leads, dedupe e `enrich-lead` saem do Champions e passam a viver só no Singu. **[PLANEJADO]**
- **SI-06:** validação de e-mail (Reacher na VPS) antes de o Champions inscrever em cadência. **[PLANEJADO]**
- **SI-08:** perfil do comprador (o SPA 1954 do Bitrix) entregue ao Champions. **[PLANEJADO]**
- **SI-10:** fim de ligação e classificação de conversa passam a vir de eventos do ZAPP e do Hello, não do Bitrix/Evolution. **[PLANEJADO]**
- **SI-11:** prospecção B2B e lookalikes (Lusha; cookie renovado a cada 20 min não é estável). **[PLANEJADO]**
- **SI-14:** `integration_health` + `integration-inbound` com envelope v2. **[PLANEJADO]**
- **SI-16:** pedido de titular LGPD. **[PLANEJADO]**
- **SI-18:** trilha de auditoria P14, inclusive das leituras. **[PLANEJADO]**
- **Desligar** `bitrix24-webhook` e `evolution-bitrix-connector` depois de SI-09/SI-10.
- **Saneamento das 43 edges externas sem JWT** (`docs/agentes/edges-externas.md`). **[PLANEJADO]**

### 8.4 Plataforma e qualidade (auditoria de 28/11: 425 pendentes)

- **Proxy `external-data`:** força o filtro `user_id` em 24 relações sem essa coluna e quebra a Ficha 360 e as abas do contato.
- **Buckets:** 4 não existem (anexos, áudio, avatar, logo).
- **Migrations:** 370 estão fora do ledger de produção; o check "Supabase Preview" está vermelho; a main não tem proteção.
- **Testes:** E2E e RLS rodam contra produção.
- **Telas:** 52 abrem fora do layout padrão, e há números inventados no dashboard.

Fonte: `00_CONSOLIDADO.md` §2–§3.

### 8.5 Conflitos de responsabilidade

| Conflito | Situação | Evidência |
|---|---|---|
| **Champions × Singu (cliente)** | O Champions mantém `clients` próprio. O plano diz que "o Champions só consome" o cadastro do Singu, mas isso não existe em código. Dois cadastros de cliente | §6.3 |
| **Champions × Singu (vendas)** | O Singu tem pipeline, metas, comissões, forecast e cadências (`/pipeline`, `/metas`, `/comissoes`, `/sequencias`); são papéis do Champions. Só 3 deals no Singu | §3.4; arquitetura aprovada |
| **Promo Lux × Singu** | Os dois são "captação/cadastro de ICP" na arquitetura, mas o Lux tem `companies`, `stakeholders` e `lusha_contacts` próprios, sem integração. O desenho LX-01 (empresa do Lux nasce `NAO_ATIVADO` no Singu) não existe. Além disso, o módulo "Lux Intelligence" do Singu (n8n) não é o sistema Promo Lux, e o nome repetido confunde | `~/projetos/Promo_Lux_V2/AGENTS.md:108`; plano LX-01 |
| **Zapp × Singu (contatos)** | O Zapp tem contatos no próprio banco (selo "Zapp CRM" × "Singu CRM") e pode editar companies/contacts do Singu (`mutate`). O "banco único no Singu" decidido em 24/09 **não foi executado**. Mesmo assim, o schema `zapp_history` e 20 edges de IA do Zapp moram no projeto do Singu | memória Zapp `banco-unico-singu`; `crm-integration-contract.ts`; `edges-externas.md` |
| **Fator X × Singu** | O Fator X declara o Singu como fonte, mas lê com chave anon (provavelmente vê pouco) e cita a tabela `clients`, que no Singu é `customers`. Também mantém espelho `crm_*` do Bitrix: há risco de três versões do cliente | `regras-dominio.md:20-60`; `datahub-query/index.ts:45-49` |
| **Fornecedor e transportadora** | D34: o Singu é mestre de fornecedores, transportadora é do Loggi e homologação é do Supply. O Singu tem 754 fornecedores e 114 transportadoras sem subtipo, e o Supply não lê por código | plano SI-13; §6.3 |
| **Bling × Champions como fonte de compra** | Em 24/09: compra = pedido emitido no Champions (não Bling). O CNPJ confiável está no Bling (78–95%), que nunca foi integrado | memória de 06/12; relatório C |
| **Projeto Supabase compartilhado** | 43 edges e o schema de outro sistema no mesmo projeto, e crons `zapp-*` inativos. Mistura de donos no banco "mestre" | `scripts/inventario/edges-externas.txt` |

---

## 9. Equivalente no Bitrix24

O SINGU substitui no Bitrix:
- **entidades nativas do CRM**: Empresa (COMPANY, 51.131 no export de 10/02/2026) e Contato (CONTACT, 3.030), com o campo **"Responsável"**, que é a carteira (51.131 empresas para 23 pessoas; decisão 1c pendente) e os campos `UF_CRM_*` (Tipo de empresa: CLIENTE 50.710 / FORNECEDOR 237 / TRANSPORTADORA 82; Tipo Cooperativa: PAC 6.422 / Singular 1.092 / Central 33);
- **SPAs de cadastro** cliente, fornecedor e transportadora: origem `SPA_CLIENTE`, `SPA_FORNECEDOR` e `SPA_TRANSPORTADORA` no enum `data_source`;
- **SPA 1316 "Empresas (Clientes)"**: 5 funis e 45 etapas, entre eles o funil "Cadastro \| Empresas \| CNPJá" (Filtro → Automação CNPJá → Validação → Verificar Duplicidade → Cadastrado / Já Constava no CRM) (SI-19);
- **SPA 1328 "Stakeholders (Empresas)"**: busca de stakeholders no LinkedIn (SI-20);
- **SPAs 1816/1820/1824** (colaboradores, concorrentes, fornecedores; vazios) e **SPA 1954 cat 1430 "Perfil do comprador"** (SI-08);
- **robôs e n8n de carteira**: "Rodízio de Cliente", "Mensagem Rodízio de Clientes Anual", "Atribuir Contatos ao Responsável", "Buscar última Atualização", "Normalizador", "Worker – Acha empresa com mesmo nome", "Automatização CNPJá – EMPRESAS(CLIENTES)", relatório hierárquico de cooperativas (SI-04, SI-07, SI-12);
- **entrada de Leads** (19.872 no total, 19.102 nunca tratados, todos "Não designado"), que deveria virar a captação do Singu (SI-09). Os leads **não foram migrados**.

Decisão D9: o Bitrix vira arquivo só-leitura e nada mais migra. No plano, o "cadastro já foi migrado pelo dono".

Fonte: `claude-planos-11-Singu_V2_e_Promo_Lux_V2.md` §2, §3 e §12; relatório C de 06/12.

---

## 10. Fontes consultadas

### 10.1 Contexto histórico (Singu V1)

- **fev/2026:** o banco CRM no Supabase nasce com importação do Bitrix, Whaticket e n8n.
- **mar/2026:** módulo Lux e Cresol. Em 21/03, unificação SINGU + PROMO SALES, com hard delete de 2.747 contatos.
- **abr/2026:** migração Lovable → Supabase externo, acessado pelo proxy `external-data`.
- **10/05/2026:** criado o `Singu_V1` (Lovable Cloud, `~/projetos/Singu_V1`, main `488d5154` de 2026-12-01). O README diz "SINGU CRM — Sistema de Inteligência Relacional", com os mesmos módulos comportamentais.
- **11/05/2026:** criado o `Singu_V2`.
- **jul/2026:** auditoria contra o banco "GESTÃO DE CLIENTES".
- **set/2026:** abandono do Lovable. Em 24/09, banco único com o Zapp e rodízio.
- **out/2026:** painel do contato do Zapp integrado ao Singu.

O repositório original `adm01-debug/singu` está arquivado. Hoje o app e o "banco externo" são o mesmo projeto (`external-data/index.ts:395-397`). O plano de 26/11 registra que algum agente trabalhou por engano no `Singu_V1` em 22–23/11.

Fonte: `~/Acervo-IA/sistemas/singu/LEIAME.md`.

### 10.2 Repositório Singu_V2 (main `62a2708b0`)

- **Docs na raiz:** `AGENTS.md`, `ARCHITECTURE.md`, `ESTADO_ATUAL.md` (16/08), `FUNCIONALIDADES_SISTEMA.md` (15/03), `FIELD_MAPPING.md` (15/04), `PENDENCIAS.md` (18/11), `PLANEJADO_NAO_EXECUTADO.md` (12/10; substituído).
- **Auditoria de 28/11:** `docs/auditoria/planejado-x-implementado-20261128/00_CONSOLIDADO.md`, `01_core_crm.md`, `03_marketing_integracoes.md`, `04_vendas_revops.md`.
- **Inventário e edges externas:** `docs/agentes/edges-externas.md`, `scripts/inventario/edges-externas.txt`, `inventario/estado/rotas.json`, `inventario/estado/edges.json`, `inventario/estado/banco.json`.
- **Código e configuração:** `supabase/config.toml`, `supabase/functions/*/index.ts` (cabeçalhos das 114), `supabase/functions/external-data/index.ts`, `supabase/functions/_shared/auth.ts`, migrations citadas em §3.9 e §4, `src/app/AppRoutes.tsx`, `src/app/lazyPages.tsx`, `src/pages/{Cadastro,Carteira,Rodizio,Clientes,Parceiros,QualidadeCadastral,GruposEconomicos,EventosCliente,Deduplicacao,ErpViewer,Enrichment}.tsx`, `src/pages/cadastro/EmpresaForm.tsx`, `src/components/pipeline/DealDialog.tsx`, `src/lib/externalData.ts`.
- **Evidência de WhatsApp:** `_docs/EVIDENCIA-WHATSAPP-INGESTAO-25-11-2026.md`.
- **Análise de 06/12:** `_docs/analise-cadastro-empresas-cooperativas-2026-12-06/` (`00_RELATORIO_CONSOLIDADO.md`, `A_documentos.md`, `C_fontes.md`, `D_banco_vivo.md`).

### 10.3 Outros repositórios (grep rápido, somente leitura)

- `~/projetos/Fator_X_V2`: `docs/agentes/regras-dominio.md`, `supabase/functions/datahub-query/index.ts`, `supabase/functions/datahub-mcp-server/index.ts`, `src/config/datahub-entities.ts`.
- `~/projetos/Promo_Gifts_V4`: `src/lib/crm-db.ts`, `supabase/functions/crm-db-bridge/{index.ts,query-policy.ts}`.
- `~/projetos/Zapp_Web_V2`: `supabase/functions/crm-integration/index.ts`, `supabase/functions/_shared/crm-integration-contract.ts`, `src/services/crm/singu-adapter.ts`, `src/hooks/useContactSource.ts`.
- `~/projetos/Promo_Champions_V2.1`: `docs/estado/13_INTEGRACOES.md`, `src/components/admin/ExternalDBSettings.tsx`, migration `20251214012659`.
- `~/projetos/Promo_Finance_V2`: `.env.example`, `supabase/functions/external-data/index.ts`, `src/hooks/financial/useClientesFornecedores.ts`.
- `~/projetos/Promo_Lux_V2/AGENTS.md`, `~/projetos/Promo_Supply_V2/AGENTS.md`, `~/projetos/Visao_V2/docs/agentes/banco.md`, `~/projetos/Sales_Machine_V1/.contexto-compartilhado/decisoes-recentes.md`.

### 10.4 Acervo e memórias

- `~/Acervo-IA/sistemas/singu/LEIAME.md`.
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`.
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-11-Singu_V2_e_Promo_Lux_V2.md`.
- Busca `buscar "enriquecimento" --tema singu`: conversas "SINGU - MELHORIAS 06" (12/04, enriquecimento CNPJ com 4 funções + 1 tabela) e wiki Devin "4.3 Dados Externos, Webhooks e Integrações". Só listadas, não lidas por inteiro.
- Memórias `singu-cadastro-empresas-decisoes.md` (06/12), Supply `singu-v2` e Zapp `banco-unico-singu`.

### 10.5 Servidor de arquivos `\\192.168.1.200\Gestão\40 - SISTEMAS\Singu\`

Listado e copiado pelos scripts `~/projetos/_tmp/claude/manual/ps/singu-ls.ps1` e `singu-copia.ps1`.

- `LEIA-ME.txt`: departamento "(a preencher)"; organizado em 29/11 pelo método GTD.
- `01 - Ideias e Requisitos/Funcionalidades - Sistema - Singu/`: FUNCIONALIDADES_SISTEMA.md e PRODUCT_DESIGN_STRATEGY_ANALYSIS_V6.md.
- `02 - Planos e Análises/`:
  - auditorias e relatórios: AUDITORIA_EXAUSTIVA_BD_CRM_2026-02-08, AUDITORIA_MELHORIAS_SUPABASE_2026-02-15, DECISOES_ARQUITETURAIS_CRM, RELATORIO_MIGRACAO_CRM_2026-02-06, RAIO_X_SINGULARES_SICOOB_2026-02-18;
  - pipeline e integrações: DOC_PIPELINE_WHATSAPP_CRM, PLANO_INTEGRACAO_EVOLUTION_API_SINGU (copiado, não lido por inteiro), PLANO_INTEGRACAO_WORKSPACE_CRM;
  - redes sociais: GUIA_REDES_SOCIAIS_CRM, PLANO_IMPORTACAO_REDES_SOCIAIS;
  - gap analysis e processos: GAP_ANALYSIS_CRM_ENTERPRISE, singu-gap-analysis-crm-enterprise, Portal_Promo_Doc_BPMN (2023);
  - pasta "Análise Cadastro Empresas e Cooperativas - 2026-12-06".
  
  O conteúdo foi coberto pelo resumo do relatório A de 06/12.
- `03 - APIs e Integrações/`: `workflow_importacao_completa.json` (n8n "Importação Redes Sociais - Bitrix24 → Supabase", 6 nós; só os nomes dos nós foram lidos), `API - Consulta - Inscrição Estadual.xlsx` e `000 - API - Google Maps - Hernnane.xlsx` (não abertos).
- `04 - Dados`, `05 - Credenciais` e `90 - Código - Versões Antigas`: **não abertos**, por regra.
- Não há subpastas de departamento.
