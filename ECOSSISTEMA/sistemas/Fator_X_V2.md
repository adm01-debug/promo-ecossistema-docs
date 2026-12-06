# Dossiê — FATOR X V2 (Nexus Agents Studio, com o módulo DataHub)

> Dossiê do Manual do Ecossistema Promo Brindes. Somente leitura: nenhum repositório, banco ou servidor foi
> alterado. Data da leitura: 06/12/2026. Legenda: **[REAL]** = código ligado ponta a ponta (rota + tela +
> service/edge + tabela); **[PARCIAL]** = existe mas incompleto, quebrado, com mock ou sem integração;
> **[PLANEJADO]** = só em plano, doc ou conversa. **NÃO VERIFICADO** = sem prova nesta leitura.
>
> **Aviso que vale para o dossiê inteiro.** "[REAL]" aqui significa "o fio de código está ligado". O próprio
> repositório mede que quase nada teve uso de verdade: em 16/08/2026, 210 de 215 tabelas estavam vazias e
> havia 2 usuários (`ESTADO-ATUAL.md` §2.2). Em 02/12/2026 eram 25 tabelas com linhas e 26 jobs de
> `pg_cron` ativos (`ESTADO-ATUAL.md` §4, nota de 02/12). **Nenhuma funcionalidade de negócio tem prova de
> uso em produção.** O `AGENTS.md` registra isso como regra: "o código existe" aqui quase nunca quer dizer
> "funciona" (`AGENTS.md`, seção "Bugs e funcionalidades").

---

## 0. Resumo em 10 linhas (o que muda o desenho do fluxo)

1. **O Fator X V2 não é um DataHub de cadastro. É uma plataforma de agentes de IA** (Nexus Agents Studio).
   O DataHub é **1 das ~140 telas** (`/datahub`). O resto: criar, testar, publicar e monitorar agentes,
   memória corporativa ("Super Cérebro"), Oráculo (várias IAs deliberando), workflows, observabilidade,
   segurança e compliance (`README.md:1-16`, `src/App.tsx`).
2. **Ele não é a fonte da verdade de nenhum cadastro.** Decisão do dono (dez/2026): cliente, fornecedor e
   transportadora vêm do **Singu_V2**; colaborador e cargo do **Departamento_Pessoal_V3**; produto e
   personalização do **Promo_Gifts_V4**. O Fator X só **espelha** e **nunca cria cadastro próprio**
   (`docs/agentes/regras-dominio.md` §"Cadastro de empresa, contato e pessoa"; `AGENTS.md`, "Regras de domínio").
3. **Contradição no código:** o DataHub **lê e também escreve direto** nos bancos de origem (editar campo,
   editar em lote, criar, excluir registro) no Singu (`pgxfvjmuubtbowutlide`) e no Promo Gifts
   (`doufsxqlfjyuvxuezpln`), com a chave pública (anon) de cada um. A edge só confere se a pessoa está
   logada, sem checar papel (`supabase/functions/datahub-query/index.ts:262-280,665-885`). Isso viola a
   regra "só espelha".
4. **Colaborador aponta para o banco errado.** O DataHub lê `colaboradores` do projeto
   `hncgwjbzdajfdztqgefe` ("gestao_time_promo"), e **não** do DP V3 (`frjbfeamybqsejlvmqbl`)
   (`datahub-query/index.ts:45-55,1230-1235`; `Departamento_Pessoal_V3/AGENTS.md`). O DP V3 trata esse ref
   como "projeto de terceiros" (`Departamento_Pessoal_V3/docs/agentes/decisoes-e-gaps.md:1276`).
5. **Não existe sincronização (espelho) implementada para Singu, Gifts ou DP.** Não há tabela de espelho
   nem rotina: o DataHub consulta ao vivo. As abas "Sync" e "Identity" chamam ações que **não existem** na
   edge e recebem erro 400 (`docs/auditoria-funcionalidades-2026-11/04-dados-integracoes.md:102`).
6. **O único espelho que existe é do Bitrix24** para um CRM próprio (`crm_companies`, `crm_contacts`,
   `crm_deals`, cadências), e está **quebrado** (OAuth com 4 falhas, sem refresh de token)
   (`04-dados-integracoes.md:120-121`). Esse CRM próprio concorre com Singu (empresas/contatos), Promo
   Champions (negócio/pedido) e Sales Machine (cadências).
7. **Quase ninguém consome o Fator X V2.** Grep na `main` de Champions, Supply, Loggi, DP, Lux, Design,
   Finance, Estoki e Task Gifts: zero referências. **Único consumidor em código: Sales_Machine_V1**, que
   chama 3 edges de agentes (`agent-workflow-runner`, `quick-agent-test`, `cerebro-query`) por REST
   (`Sales_Machine_V1/src/integrations/external/fatorx.server.ts:23-52`). Se as variáveis `FATORX_*` estão
   preenchidas em produção: NÃO VERIFICADO.
8. **"FATOR X" tem dois significados.** O antigo projeto Supabase **"FATOR X" `tdprnylgyrogbbhgdoik`** era
   o espelho do WhatsApp (Evolution API, instância `wpp2`): é lá que vivem `fn_process_contacts_batch`,
   `evolution_webhook_dlq` e 1,83 milhão de `evolution_messages` (última data legível: 29/04/2026). Nada
   disso está no repo Fator_X_V2. O Zapp Web V2 já desligou a leitura desse banco (`USE_EXTERNAL_DB=false`,
   `Zapp_Web_V2/docs/adr/ADR-009-inbox-fonte-unica-de-mensagens.md`).
9. **Planos originais (servidor de arquivos)** previam o Fator X como "assistente pessoal" de cada
   colaborador, com um agente de IA por tarefa (cadastro de clientes/fornecedores/transportadoras, cotação
   de fornecedores, cotação de frete, conciliação bancária, recrutamento, mockup). Nenhum desses agentes
   está operando; existem só como **32 modelos de agente** carregados por migration em 01/12/2026
   (`supabase/migrations/20261201000000_catalogo_de_agentes_por_squad.sql`).
10. **Não substitui nenhum funil do Bitrix24.** É camada de IA por cima dos outros sistemas, ainda sem
    ligação real com o fluxo pedido→entrega.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome no código | **Nexus Agents Studio** ("Fator X V2") | `README.md:1`, `AGENTS.md:1` |
| Repositório | `adm01-debug/Fator_X_V2`, **público** (medido em 02/12/2026) | `AGENTS.md`, "Fluxo Git" |
| Versão definitiva | V2. A V1 (`adm01-debug/fator-x-v1`) está arquivada | `~/Acervo-IA/sistemas/fator-x/LEIAME.md:11-14` |
| Último commit da `main` | `6ef380415` em 06/12/2026: "fix(custo): uma unica tabela de preco de LLM nas edges (etapa 123) (#371)" | `git -C ~/projetos/Fator_X_V2 log -1 origin/main` |
| URL de produção | `https://fator-x-v2.vercel.app` (projeto Vercel `fator-x-v2`, time `juca1`). Há também `https://nexus.promobrindes.com.br` citado no código; se esse domínio está ativo: NÃO VERIFICADO | `docs/agentes/deploy.md:6-40`; grep de URLs no repo |
| Deploy | Merge em `main` publica o front na Vercel (6 deploys `READY` seguidos em 02/12/2026); as 88 edges sobem pelo `.github/workflows/edge-deploy.yml` | `docs/agentes/deploy.md` (nota de 02/12) |
| Supabase oficial | **`qdlnzopxrlsoljcrcmzv`** | `AGENTS.md`, "Banco"; `supabase/config.toml:1` |
| Outros IDs que já circularam | `tdprnylgyrogbbhgdoik` (antigo "FATOR X", WhatsApp, abandonado no código pela PR #80), `tifbqkyumdxzmxyyoqlu` (Lovable antigo), `fqdohnmgmtaycfwsioik` (3 migrations de trigger antigas) | `ESTADO-ATUAL.md` §4.6; `AGENTS.md`, "Banco" |
| Bancos externos lidos pelo DataHub | `pgxfvjmuubtbowutlide` (Singu, "bancodadosclientes"), `doufsxqlfjyuvxuezpln` (Promo Gifts, "supabase-fuchsia-kite"), `hncgwjbzdajfdztqgefe` ("gestao_time_promo", RH antigo), `rhqfnvvjdwvnulxybmrk` ("backupgiftstore", WhatsApp antigo) | `supabase/functions/datahub-query/index.ts:45-55,1230-1235` |
| Stack | Vite + React 18 + TypeScript, Tailwind/shadcn, Supabase (~89 edges Deno, 412 arquivos de migration), Vitest, Playwright | `AGENTS.md`, "Stack"; `ls supabase/functions` (89 pastas com `_shared`) |
| Provedor de IA das edges | **DeepSeek** (no lugar do Lovable AI Gateway); HuggingFace para embeddings e modelos abertos | `docs/agentes/integracoes.md`, "efeito no llm-gateway"; `~/Acervo-IA/memorias-claude/Adm01/areas/fator-x-v2.md` |
| Departamento dono | Não definido. O `LEIA-ME.txt` do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)". Na prática é TI/Diretoria | `\\192.168.1.200\Gestão\40 - SISTEMAS\Fator X\LEIA-ME.txt` |
| Quem usa (cargos) | Hoje: o dono e agentes de engenharia (2 usuários medidos em 08/2026). Previsto: todos os departamentos, cada um com seus agentes (Comercial, Compras, Logística, Financeiro, RH, Marketing, Artes) | `ESTADO-ATUAL.md` §2.2; `docs/AGENTES-A-IMPLEMENTAR.md`; servidor `01 - Ideias e Requisitos` |

---

## 2. Papel no ecossistema e fronteiras

**O que ele é.** Uma "fábrica de agentes de IA" interna: a pessoa monta um agente (persona, prompt, modelo,
ferramentas, memória, guardrails), testa, publica e acompanha custo, qualidade e incidentes. Os agentes
deveriam atuar sobre os dados dos outros sistemas da Promo (clientes do Singu, catálogo do Promo Gifts,
WhatsApp, Bitrix24). Para isso existem três peças de dados:

- **DataHub** (`/datahub`): visor federado que consulta ao vivo os bancos de outros sistemas e monta "fichas"
  de cliente, fornecedor, transportadora, produto, colaborador e conversa de WhatsApp, cruzando por telefone,
  e-mail ou raiz de CNPJ.
- **Super Cérebro** (`/brain`): memória corporativa (fatos, entidades, grafo de conhecimento, RAG). O plano
  era o DataHub alimentar o Cérebro; essa ponte não existe (ação `sync_to_cerebro` ausente, §8).
- **CRM próprio** (`/crm`): negócios, contatos, empresas, ICP e cadências, espelhados do Bitrix24.

O plano original do servidor de arquivos é mais simples: um **assistente pessoal por colaborador**, com um
agente para cada tarefa repetitiva (cadastro, cotação, conciliação, recrutamento, artes), e um "diretório
JSON por pessoa" (cliente, fornecedor, colaborador) com todas as conversas para a IA analisar
(`01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\...Colaboradores.xlsx`,
aba "BANCO DE DADOS").

**O que NÃO é responsabilidade dele (fronteiras):**

| Assunto | Dono | Evidência |
|---|---|---|
| Cadastro de cliente, fornecedor e transportadora (empresa + contatos) | Singu_V2 (`pgxfvjmuubtbowutlide`) | `docs/agentes/regras-dominio.md` (tabela "Entidade/Fonte"); `Singu_V2/AGENTS.md:24` |
| Colaborador e cargo | Departamento_Pessoal_V3 | idem |
| Produto, variante, técnica de gravação, área e preço de personalização | Promo_Gifts_V4 (`doufsxqlfjyuvxuezpln`) | idem; `Promo_Gifts_V4/AGENTS.md:23` |
| Orçamento, pedido, etapa do pedido, comissão | Promo Champions V2.1 (centro) | `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md` |
| Conversa com cliente no WhatsApp/e-mail | Zapp Web V2 (Evolution) | idem |
| Mockup, arte e fechamento de OS | Promo Design | idem |

Regras explícitas do repo: nunca criar tabelas `clientes`, `fornecedores`, `transportadoras`,
`colaboradores` ou `produtos`; nunca editar cadastro no espelho; nunca duplicar catálogo; "se o dado ainda
não estiver no espelho, a resposta é sincronizar a fonte, não criar aqui" (`regras-dominio.md`, "Nunca").
O que o Fator X acrescenta (nota de ICP, enriquecimento, negócio, atividade) é local e **não volta** para a
fonte (idem).

---

## 3. Funcionalidades

### 3.1 Foco: entidades que o Fator X "centraliza" — de onde vêm e quem é dono

Mapa de entidades do DataHub: `src/config/datahub-entities.ts` (front) e cópia dentro da edge
`supabase/functions/datahub-query/index.ts:70-185`. Colunas e filtros de tela: `src/config/datahub-columns.ts`.

| Entidade (tela) | Banco/tabela lida | Dados agregados | Cruzamento com outro banco | Fonte da verdade | Papel do Fator X |
|---|---|---|---|---|---|
| **Cliente** | Singu `companies` com `is_customer = true AND status='ativo'` (`datahub-entities.ts:48-72`) | `customers` (vendedor), `company_addresses`, `company_phones`, `company_emails`, `contacts` ("só 3% têm contacts"), `company_social_media`, `interactions` | `backupgiftstore.contacts` por telefone | **Singu_V2** | Visor ao vivo + escrita direta (§3.2). Não guarda cópia |
| **Contato** | Não é entidade própria no DataHub; vem como satélite do cliente (`contacts`). No CRM próprio: `crm_contacts` espelhado do Bitrix24 | — | — | **Singu_V2** (contato da empresa); Bitrix24 até sair | Cópia (Bitrix→`crm_contacts`), quebrada |
| **Fornecedor** | Singu `companies` com `is_supplier = true` (`datahub-entities.ts:74-100`) | `suppliers` (homologado, score), `supplier_scores`, endereço | Promo Gifts `suppliers` por raiz de CNPJ (8 dígitos), com nome aproximado de reserva; traz custo e quantidade de `variant_supplier_sources` | **Singu_V2** (empresa); vínculo produto↔fornecedor no **Promo_Gifts_V4** | Visor + escrita direta |
| **Transportadora** | Singu `companies` com `is_carrier = true` (`datahub-entities.ts:102-116`) | `carriers` (score, estados atendidos), endereço | — | **Singu_V2** | Visor + escrita direta |
| **Produto** | Promo Gifts `products` (`datahub-entities.ts:118-138`) | `product_variants` (SKU/cor), `variant_supplier_sources` (custo/estoque do fornecedor), `product_images`, categorias, `print_area_techniques`, `tabela_preco_gravacao_oficial`, tags | — | **Promo_Gifts_V4** | Visor + escrita direta (o repo proíbe duplicar catálogo) |
| **Colaborador** | `hncgwjbzdajfdztqgefe` `colaboradores` com `status='ativo'` (`datahub-entities.ts:140-165`) | `departamentos`, `cargos`, `controle_ponto` (30 últimos) | Singu `users` por e-mail (cargo, departamento, se é vendedor) | **Departamento_Pessoal_V3** pela decisão do dono, mas o código lê **outro projeto** | Visor; campos `cpf`, `salario`, `conta_bancaria`, `pix` bloqueados para edição (`datahub-query/index.ts:676-682`) |
| **Conversa WhatsApp** | `rhqfnvvjdwvnulxybmrk` ("backupgiftstore") `contacts` + 50 últimas `messages` (`datahub-entities.ts:167-188`) | — | Singu `company_phones` por telefone | **Zapp Web V2** (banco próprio dele) | Visor de um banco de WhatsApp **antigo**; ação "resumir conversa" com IA (`datahub-query/index.ts:888`) |
| Pedido, orçamento, OS, compra, entrega | Não mapeados | — | — | Champions / Gifts / Design / Supply / Loggi | Fora do DataHub |

**Fontes de ingestão citadas no pedido — o que existe de fato neste repo:**

| Fonte | Situação no Fator_X_V2 | Evidência |
|---|---|---|
| Bitrix24 (empresas, contatos, negócios, leads) | **[PARCIAL]** webhook + REST → CRM próprio `crm_*` ("casca" pendente + hidratação). Morto na prática: OAuth quebrado em 4 pontos e sem refresh de token | `supabase/functions/bitrix24-webhook/index.ts:319-323`; `_shared/crmNormalize.ts:1-15`; `crm-bitrix-sync/index.ts:1-16`; `04-dados-integracoes.md:120-121` |
| Bling | **Ausente.** Só aparece como ideia de "Especialista - Bling" no servidor | grep sem resultado em `src/` e `supabase/`; servidor `Especialistas - Agentes de IA\Especialista - Bling\` |
| Planilhas | **Ausente** como ingestão. `ImportCSV`/bulk upsert de cadastro não existe | grep sem resultado |
| XBZ, Stricker/SPOT, Asia, Só Marcas | **Ausente** como integração. Só nomes de tabelas de staging do Promo Gifts na **lista negra** do DataHub (para não exibir): `xbz_gallery_staging`, `_asia_api_staging`, `sm_images_staging`, `spot_precos_gravacao`, `spot_extracao_controle` | `src/config/datahub-blacklist.ts:5-19` |
| Staging tables | Idem: são do Promo Gifts/Singu, não do Fator X; o DataHub as esconde | idem |
| `fn_process_contacts_batch`, bulk-upsert, DLQ | **Não existem no Fator_X_V2.** Existem no **antigo "FATOR X" `tdprnylgyrogbbhgdoik`** (espelho Evolution/WhatsApp): `public.fn_process_contacts_batch(p_contacts jsonb, p_instance text DEFAULT 'wpp2')` e `public.evolution_webhook_dlq` (status `pending/retrying/failed/resolved/...`). São contatos de **WhatsApp**, não cadastro de empresa | `~/projetos/FATOR_X - Supabase/FATOR_X_backup_2026-12-01/banco/estrutura.sql:18366,30858,34565`; a skill `~/.claude/skills/fator-x-system/SKILL.md` descreve esse projeto antigo |
| DLQ no Fator_X_V2 | Só a DLQ do **Slack** (`slack-dlq-retry`, `slack-dlq-discard`), sem cron agendado | `docs/agentes/integracoes.md`, "Slack" |

> A skill `fator-x-datahub` aponta para o repo antigo `fator-x-super-agentes-de-ia/src/config/` e diz que o
> DataHub "expõe 109 tabelas do banco externo"; no código atual são 6 entidades em 4 bancos. A skill
> `fator-x-system` usa o projeto `tdprnylgyrogbbhgdoik`. As duas descrevem versões anteriores.

### 3.2 DataHub (`/datahub`, `src/pages/DataHubPage.tsx`, 10 abas)

Edge `datahub-query` (1.359 linhas) aceita 14 ações; a tela chama 5 que não existem
(`04-dados-integracoes.md:100-106`; conferido: `grep "action === '"` na edge × `grep "action: '"` nos componentes).

| Aba | O que faz | Ação na edge | Status |
|---|---|---|---|
| Entidades | Lista as 6 entidades com contagem, abre a lista de registros com colunas e filtros por entidade (`datahub-columns.ts`) | `list_entities`, `query_entity` | [REAL] (depende das variáveis `SUPABASE_URL_*`/`SUPABASE_ANON_KEY_*` de cada banco estarem configuradas — NÃO VERIFICADO) |
| Explorer / ficha | Ficha do registro com satélites e cruzamento entre bancos; editar célula, editar em lote, criar e excluir registro (`InlineEditCell`, `BulkEditDialog`, `CreateRecordDialog`) | `query_entity`, `update_field`, `batch_update`, `create_record`, `delete_record` (`datahub-query/index.ts:665,729,810,856`) | [REAL] no código; **escreve no banco de origem** (Singu, Gifts, RH antigo, WhatsApp antigo) com a chave anon de lá. Se a escrita passa depende do RLS de cada origem: NÃO VERIFICADO |
| Conexões | Testa os 4 bancos com resposta em tempo real (streaming) | `test_connections` | [REAL] |
| Schema | Lista tabelas por conexão | `list_tables` | [PARCIAL] — lista só as tabelas primárias do mapa, não o schema |
| MCP Server | Mostra o servidor MCP do DataHub | edge `datahub-mcp-server` | [PARCIAL] — o servidor consulta o **próprio** banco do Fator X (`SUPABASE_URL`), onde `companies`, `products`, `contacts`, `profiles` não existem (`datahub-mcp-server/index.ts:375-378`; 0 `CREATE TABLE` dessas nas migrations) |
| Health / bancos hibernados | Pinga cada projeto; painel "reativar banco hibernado" | `health_check` | [PARCIAL] — mostra `financeiro_promo` (`xyykivpcdbfukaongpbw`) como "ativo" por erro de leitura da resposta (`04-dados-integracoes.md:103`) |
| Query | Construtor de SQL livre | `execute_sql` | [PARCIAL] — ação inexistente → 400 |
| Identity | Busca uma pessoa/empresa em todos os bancos por nome, e-mail, telefone ou CNPJ | `identity_resolution` | [PARCIAL] — ação inexistente → 400 |
| Sync | Status de sincronização por tabela, "sincronizar com o Cérebro", ligar/desligar | `sync_status`, `sync_to_cerebro`, `toggle_sync` | [PARCIAL] — as 3 ações inexistentes → 400; não há espelho |
| Permissions | Matriz de quem pode ver o quê + políticas RLS ao vivo | `list_rls_policies` | [PARCIAL] — matriz fixa no código; RLS ao vivo depende de `exec_sql` nos bancos externos (NÃO VERIFICADO) |

Outras ações de IA da edge: `natural_language_query` (pergunta em português vira consulta, padrão
`bancodadosclientes`, `datahub-query/index.ts:975`), `table_qa` (perguntas sobre uma tabela, `:1069`),
`summarize_conversation` (resume conversa de WhatsApp, `:888`), `stats` (`:1297`). [PARCIAL]: sem prova de uso.

**Segurança da edge:** exige usuário logado (`:262-280`) e limite "heavy" de 5 req/min (`:280`), mas **não
confere papel** antes de editar ou excluir. O RBAC do front (`datahub.read/write/connections`,
`src/services/rbacService.ts:67-69`) é só tela (ADR 005, `regras-dominio.md` §RBAC).

**Números divulgados × medidos:** "5 bancos, 340+ tabelas, 920K+ registros" (`README.md:9`) — no código
são **4 conexões** e a ação `stats` conta só as tabelas primárias (`04-dados-integracoes.md:33-34,106`).

### 3.3 CRM próprio (`/crm` e `/vendas`, `src/pages/CrmPage.tsx`)

Abas: **Negócios** (filtro aberto/ganho/perdido), **Contatos**, **Empresas**, **ICP & Score**, **Cadências**
(`CrmPage.tsx:239-286`). Botões de sincronizar com o Bitrix24 e enriquecer empresas (`CrmPage.tsx:54-113`).
Tabelas (migrations `20260726195702_*`, `20260726200653_*`, `20260726201930_*`, `20260726203915_*`):
`crm_pipelines`, `crm_stages`, `crm_deals` (`status` open/won/lost), `crm_companies` (`icp_score`,
`enrichment_json`, `external_ref`), `crm_contacts`, `crm_activities` (note/email/call/message/stage_change/
task/system), `crm_icp_profiles`, `crm_cadences`, `crm_cadence_steps` (canal email/whatsapp/slack/task),
`crm_cadence_enrollments` (active/completed/stopped/failed), `crm_cadence_runs`.
Status: **[PARCIAL]** — rota e telas ligadas, mas a alimentação (Bitrix24) não funciona e não há prova de
dado. O comentário do service chama isso de "modelo canônico próprio" (`src/services/crmService.ts:1-8`); o
repo corrige: no negócio é espelho de Bitrix24 **e** de Singu (`regras-dominio.md`). Espelho de Singu: não
existe código.

### 3.4 Todas as rotas do app (`src/App.tsx`, 147 `<Route>`, ~140 páginas)

Status da auditoria de páginas de 16/08/2026 (`docs/auditoria-estado-2026-08/01-frontend-paginas.md`):
T = fio ligado → [REAL]; P = [PARCIAL]; S = sugerido/iniciado → [PLANEJADO]. Nenhuma tem prova de uso real.

**Públicas:** `/auth` (login) [REAL] · `/reset-password` [REAL] · `/share/n` (nota pública) [REAL] ·
`/help/:slug`, `/help/:slug/:articleSlug` (central de ajuda pública) [REAL] · `/help/:slug/forum`,
`/help/:slug/forum/:threadId` (fórum) [REAL].

**Painel:** `/` e `/dashboard` (DashboardPage) [REAL] · `/search` (busca global) [REAL].

**Agentes:** `/agents` (lista) [REAL] · `/agents/new` (criar) [PARCIAL] · `/agents/templates` (modelos) [REAL] ·
`/agents/:id` (detalhe) [PARCIAL] · `/agents/:id/versions` e `/agents/:id/versions/v/:versionId` [REAL] ·
`/agents/:id/traces` [REAL] · `/agents/:id/alerts` [PARCIAL] · `/builder/:id` (Agent Builder, 15 abas) [REAL] ·
`/chat`, `/chat/:agentId` (conversar com agente) [REAL] · `/agents/swarm` [PARCIAL] ·
`/agents/installed-skills` [REAL] · `/agents/workflows` [REAL] · `/agent-sessions` [REAL] ·
`/agent-experiments` [REAL] · `/agent-evals` [REAL] · `/arena` [REAL] · `/debugger` [PLANEJADO] ·
`/simulation` [PLANEJADO] · `/orchestration` [REAL] · `/routing` (qual agente atende qual canal) [REAL] ·
`/smolagent` (agente autônomo) [REAL] · `/replay` [REAL] · `/graph-executions` [REAL].

**Inteligência e conhecimento:** `/brain` (Super Cérebro; `/super-cerebro` redireciona) [REAL] ·
`/super-cerebro/e2ee-simulacao` [sem status na auditoria] · `/oracle` (Oráculo) [REAL] · `/knowledge` [PARCIAL] ·
`/knowledge-management`, `/knowledge-management/article/:id` [REAL] · `/knowledge-decay` [REAL] ·
`/knowledge-graph` [PLANEJADO] · `/memory` [REAL] · `/nlp` [REAL] · `/ai-studio` [REAL] ·
`/fine-tuning` [PLANEJADO] · `/federated-learning` (redireciona) [PLANEJADO] · `/voice` [PLANEJADO] ·
`/voice-agents` [REAL] · `/voice-telephony` [PLANEJADO] · `/vision` [PLANEJADO] · `/browser-agent` [REAL] ·
`/computer-use` [REAL] · `/code-interpreter` [PARCIAL] · `/entity-resolution` (fusões de entidades do
Cérebro, não de cadastro) [REAL].

**Prompts, skills e ferramentas:** `/prompts` [PARCIAL] · `/prompts/:id` [REAL] · `/prompts/experiments`
[PARCIAL — grava dado sintético, `ESTADO-ATUAL.md` §5.1] · `/ab-test` [PLANEJADO] · `/skills` [REAL] ·
`/skills/library` [REAL] · `/skills/composer` [REAL] · `/skills/audit` [REAL] · `/skills/harvest` [REAL] ·
`/tools` [PARCIAL] · `/mcp-servers` [REAL] · `/a2a` [sem status] · `/widget-builder` [PARCIAL] ·
`/marketplace-pro` [PARCIAL] · `/creator-payouts` [PARCIAL] · `/synthetic-data` [PLANEJADO].

**Dados e vendas:** `/datahub` [REAL/PARCIAL por aba, §3.2] · `/data-storage` [PARCIAL — latências fictícias] ·
`/crm` e `/vendas` [PARCIAL, §3.3] · `/schema-dictionary` [REAL] · `/email-triggers` [REAL].

**Workflows e automação:** `/workflows` [PARCIAL] · `/automation` [REAL] (`/automations` redireciona) ·
`/approvals` (fila de aprovação humana) [REAL] · `/evaluations` [REAL] · `/system-jobs` [REAL] ·
`/webhook-events` [REAL].

**Deploy e custo:** `/deployments` [PARCIAL] · `/canary` [PLANEJADO] · `/openclaw` (`/deploy/openclaw`
redireciona) [REAL] · `/openclaw/templates` [REAL] · `/mobile-sdk` [PARCIAL] · `/billing` [REAL] ·
`/budgets` [REAL] · `/settings/budget` [REAL] · `/cost-simulator` [REAL] · `/cost-optimizer` [PLANEJADO] ·
`/llm-cost-by-caller` [REAL].

**Observabilidade:** `/monitoring` [PARCIAL] · `/monitoring/metrics` [REAL] · `/traces` [REAL] ·
`/observability` [PARCIAL] · `/observability/slo` [PARCIAL] · `/observability/chaos` [REAL] ·
`/observability/synthetic` [REAL] · `/observability/cost-anomalies` [REAL] · `/observability/game-days`,
`/observability/game-days/:id/live` [REAL] · `/observability/playbooks` [REAL] · `/observability/oncall` [REAL] ·
`/observability/dr-drills` [REAL] · `/observability/postmortems`, `/observability/postmortems/:id` [REAL] ·
`/disaster-recovery` (redireciona) [PLANEJADO].

**Segurança, governança e compliance:** `/security` [REAL] · `/security/performance` [REAL] ·
`/security/secrets-rotation` [REAL] · `/security/forensic-snapshots` [REAL] · `/security/sbom` [REAL] ·
`/security/vulnerabilities` [REAL] · `/security/pentests` [REAL] · `/security/pentest-findings` [REAL] ·
`/security/risks` [REAL] · `/security/vendors` [REAL] · `/security/bcp` [REAL] · `/security/bcp-tests` [REAL] ·
`/security/changes` [REAL] · `/security/ir` [REAL] · `/security/assets` [REAL] · `/security/ip-whitelist` [REAL] ·
`/security/chaos-experiments` [REAL] · `/governance` [REAL] · `/governance/freeze-windows` [REAL] ·
`/lgpd` [REAL] · `/lgpd-governanca` [sem status] · `/compliance-reports` [REAL] · `/compliance-frameworks` [REAL] ·
`/residency` [PLANEJADO] · `/sso` [PLANEJADO] · `/multi-tenancy` (redireciona) [PLANEJADO].

**Administração:** `/admin` [REAL] · `/team` [REAL] · `/settings` [PARCIAL] · `/settings/slack` [REAL] ·
`/rbac/roles`, `/rbac/roles/:roleKey`, `/rbac/permissions` [REAL] · `/docs/typography`, `/docs/partitioning` [REAL] ·
`*` (página não encontrada).

### 3.5 Edge functions (`supabase/functions/`, 88 + `_shared`)

Dados e cadastro: **datahub-query** — visor/editor federado dos 4 bancos externos (§3.2) · **datahub-mcp-server**
— expõe o DataHub como servidor MCP (JSON-RPC), mas lê o banco errado · **crm-bitrix-sync** — carga inicial e
hidratação dos registros "casca" vindos do Bitrix24 · **crm-enrich** — enriquecimento em cascata de empresas
(domínio, setor por palavra-chave, LLM só no que sobrar; não sobrescreve dado confirmado) · **crm-cadence-runner**
— executa a fila de cadências de vendas (para se o negócio fechou, se o contato pediu descadastro ou se não há
canal) · **global-search**, **semantic-search** — busca no conhecimento · **geo-code** — geocodificação.

Integrações: **bitrix24-oauth** (conectar conta), **bitrix24-api** (proxy REST), **bitrix24-webhook** (recebe
eventos de negócio/contato/lead, grava auditoria, roteia para agente e espelha em `crm_*`) ·
**whatsapp-webhook** (Meta/Twilio), **whatsapp-outbound** (envio server-side), **whatsapp-router** (resposta
automática por agente para mensagens do OpenClaw) · **openclaw-proxy**, **openclaw-webhook** (runtime
self-hosted OpenClaw) · **slack-events-webhook**, **slack-agent-notify**, **slack-alert-dispatcher**,
**slack-dlq-retry**, **slack-dlq-discard**, **slack-rag-sync**, **slack-verify-connection** · **webhook-receiver**
(webhooks genéricos) · **widget-proxy** (widget de chat para sites) · **notification-sender** (notificações com
retentativa) · **a2a-server** (protocolo agente-a-agente).

Agentes e IA: **llm-gateway** (porta única para os modelos; DeepSeek + HF) · **smart-model-router** ·
**cost-calculator** · **agent-conversational-builder** (criar agente conversando) · **agent-workflow-runner**
(executa agente/workflow — chamado pelo Sales Machine) · **quick-agent-test** · **smolagent-runtime** (agente
autônomo ReAct) · **graph-execute** (vários agentes em grafo) · **workflow-engine-v2** · **automation-pipeline** ·
**replay-fork-execute** · **oracle-council**, **oracle-research** (Oráculo) · **cerebro-brain**, **cerebro-query**
(Super Cérebro) · **memory-manager**, **memory-tools** · **rag-ingest**, **rag-embed-v2**, **rag-embed-backfill**,
**rag-rerank**, **rag-rerank-v2**, **doc-parse**, **doc-ocr**, **doc-rechunk** · **kb-analyze-gaps**,
**kb-translate-article** · **nlp-pipeline** (português) · **guardrails-engine**, **guardrails-ml** ·
**skill-harvester**, **skill-classify-llm**, **skill-describe-llm** · **eval-engine-v2**, **eval-judge**,
**agent-eval-runner**, **test-runner** · **hf-autotrain** (ajuste fino) · **image-analysis**, **visual-search**,
**product-mockup** (mockup de produto com logo: segmentar, trocar fundo, aplicar logo, ampliar; **sem tela**,
`docs/AGENTES-A-IMPLEMENTAR.md:100`) · **audio-transcribe**, **voice-transcribe**, **voice-synthesize**,
**text-to-speech**, **voice-session**, **notebook-podcast-generate** · **browser-agent-run**,
**browser-session-cancel**, **computer-use-execute**, **code-interpreter-execute** (execução simulada por LLM).

Operação: **cron-executor**, **queue-worker**, **synthetic-runner** (checagens a cada minuto),
**incident-orchestrator**, **dr-orchestrator**, **health-check**, **pg-net-smoke-test**, **sbom-scanner**,
**lgpd-manager**, **validate-access** (IP + país).

Classificação medida em 08/2026: 51 com fio ligado, 31 parciais, 1 sugerida, 3 mortas (`ESTADO-ATUAL.md` §2.1).

### 3.6 Tabelas principais do banco próprio (`qdlnzopxrlsoljcrcmzv`)

233 tabelas em `public`, todas com RLS, 884 policies (`docs/banco/estado-verificado.md`, 27/11/2026).
Famílias: agentes (`agents` com `agent_status`, `agent_versions`, `agent_usage`, `agent_traces`,
`agent_templates`, `agent_routing_config`), memória/RAG (`chunks`, `knowledge_entities`,
`entity_resolution_logs`), prompts (`prompt_versions`), CRM (`crm_*`, §3.3), integrações
(`bitrix24_webhook_events`, `whatsapp_webhook_events`, `openclaw_whatsapp_instances`,
`openclaw_whatsapp_messages`, `slack_channel_routes`), segurança/governança (`roles`, `user_roles`,
`workspaces`, `workspace_members`, `workspace_secrets`, `audit_log`, `alert_rules`), operação
(`retention_job_runs`). **Não há** tabela de cliente, fornecedor, transportadora, produto ou colaborador
(conferido: 0 `CREATE TABLE` de `companies`, `products`, `contacts`, `suppliers`, `colaboradores`,
`employees` nas migrations).

---

## 4. Ciclo de vida / estados

| Entidade | Estados (ordem) | O que muda | Quem age | Evidência |
|---|---|---|---|---|
| Agente | `draft` → `configured` → `testing` → `staging` → `review` → `production` → `monitoring` → `deprecated` → `archived` | Configurar no Builder; testar; promover (aba Deploy: "Promover para Staging/Produção"); aposentar | Quem tem papel `agent_editor` ou `workspace_admin` | `src/integrations/supabase/types.ts:17948-17960`; `src/components/agent-builder/modules/DeployModule.tsx:634-642` |
| Negócio do CRM próprio | `open` → `won` / `lost` | Mudança de etapa (`crm_stages`) vinda do Bitrix24 ou manual | Vendedor / espelho Bitrix | `20260726195702_*.sql:110` |
| Inscrição em cadência | `active` → `completed` / `stopped` / `failed` | Runner envia o passo; para se negócio fechou, descadastro ou sem canal; `failed` ao esgotar tentativas | Cron → `crm-cadence-runner` | `20260726201930_*.sql:78`; `crm-cadence-runner/index.ts:1-16` |
| Registro espelhado do Bitrix | "casca" com `enrichment_json.sync_state='pending'` → hidratado | Webhook cria casca; `crm-bitrix-sync` completa pela REST API | Automático | `_shared/crmNormalize.ts:9-15` |
| Status de sync do DataHub (tela) | `pending` → `syncing` → `synced` / `failed` / `partial` | Só tela; a edge não implementa | — | `src/components/datahub/DataHubSyncTab.tsx` (tipo `SyncStatus`) |

Pedido, OS, compra e entrega **não têm ciclo no Fator X**.

---

## 5. Perfis de usuário

5 papéis e 31 permissões, hierarquia `workspace_admin` (100) > `agent_editor` (70) > `operator` (50) >
`auditor` (40) > `agent_viewer` (30) (`src/hooks/useRBAC.ts:112-120`; `src/services/rbacService.ts:93`).
`workspace_admin` passa em qualquer checagem (`useRBAC.ts:103`). Permissões do DataHub: `datahub.read`,
`datahub.write`, `datahub.connections` (`rbacService.ts:67-69`).
**O RBAC é só de tela** (ADR 005): a proteção real é RLS + checagem dentro da edge
(`regras-dominio.md` §RBAC). No DataHub a edge não checa papel (§3.2). Tudo é separado por **workspace**
(`workspaces`, `workspace_members`; 3 workspaces medidos em 08/2026, `ESTADO-ATUAL.md` §2.2).
Não existe perfil por departamento da Promo (vendedor, comprador, financeiro): o "departamento" aparece só
como categoria de skill/agente (`src/config/skill-departments.ts`).

---

## 6. Integrações

### 6.1 Entradas (o que o Fator X recebe)

| De onde | O quê | Meio | Status | Evidência |
|---|---|---|---|---|
| Singu_V2 (`pgxfvjmuubtbowutlide`) | Empresas (clientes, fornecedores, transportadoras), satélites, contatos, usuários | Leitura ao vivo pela edge `datahub-query` com a chave anon do Singu (variáveis `SUPABASE_URL_BANCODADOSCLIENTES` / `SUPABASE_ANON_KEY_BANCODADOSCLIENTES`) | [PARCIAL] — código pronto; se as variáveis estão no projeto: NÃO VERIFICADO (não documentadas no repo) | `datahub-query/index.ts:45-55` |
| Promo_Gifts_V4 (`doufsxqlfjyuvxuezpln`) | Produtos, variantes, fornecedor da variante, técnicas, tabela de preço de gravação | Idem (`SUPABASE_URL_FUCHSIAKITE`) | [PARCIAL] | idem |
| RH antigo (`hncgwjbzdajfdztqgefe`) | Colaboradores, cargos, departamentos, ponto | Idem (`SUPABASE_URL_GESTAO`) | [PARCIAL] — **não é o DP V3** | idem; `DP_V3/docs/agentes/decisoes-e-gaps.md:1273-1276` |
| WhatsApp antigo (`rhqfnvvjdwvnulxybmrk`) | Contatos e mensagens de WhatsApp | Idem (`SUPABASE_URL_BACKUP`) | [PARCIAL] — banco legado; o Zapp V2 grava no próprio banco | idem; `Promo_Gifts_V4/docs/HANDOFF-2026-05-07.md:247` ("pra que servem?") |
| Departamento_Pessoal_V3 (`frjbfeamybqsejlvmqbl`) | Colaborador e cargo | Nenhum meio no código | [PLANEJADO] (só a regra do `AGENTS.md`) | grep do ref no repo: 0 |
| Bitrix24 | Negócios, contatos, empresas, leads | Webhook (`bitrix24-webhook`, `verify_jwt=false`, token `BITRIX24_APP_TOKEN`) + REST (`crm-bitrix-sync`) + OAuth | [PARCIAL] — OAuth quebrado, sem refresh; "morto na prática" | `docs/agentes/integracoes.md`; `04-dados-integracoes.md:117-121` |
| WhatsApp (Meta/Twilio) | Mensagens inbound | `whatsapp-webhook` | [PARCIAL] | `docs/agentes/integracoes.md`, "WhatsApp" |
| OpenClaw (VPS, gateway self-hosted) | WhatsApp inbound, eventos do runtime | `openclaw-webhook` → `openclaw_whatsapp_messages` → trigger → `whatsapp-router` | [PARCIAL] — trigger de autorresposta posta no projeto errado e engole o erro | `docs/agentes/integracoes.md`; `whatsapp-router/index.ts:1-10` |
| Slack | Eventos/mensagens | `slack-events-webhook` (HMAC) | [PARCIAL] — o fio mais completo, mas sem cron | idem |
| Sales_Machine_V1 | Pedido para rodar agente, teste rápido, consulta ao Cérebro | REST nas edges `agent-workflow-runner`, `quick-agent-test`, `cerebro-query` com `FATORX_URL`/`FATORX_SERVICE_KEY` | [PARCIAL] — código do lado do Sales Machine existe e é chamado na cadência (`tick-cadence.ts:210-215`, `orchestrator.functions.ts:87-88,514-520`); configuração em produção NÃO VERIFICADA | `Sales_Machine_V1/src/integrations/external/fatorx.server.ts:23-52`; `config.server.ts:23-28` |

### 6.2 Saídas (o que o Fator X entrega)

| Para quem | O quê | Meio | Status |
|---|---|---|---|
| Singu, Promo Gifts, RH antigo, WhatsApp antigo | **Edição, criação e exclusão de registros** | `datahub-query` (`update_field`, `batch_update`, `create_record`, `delete_record`) | [PARCIAL] — existe e contraria a regra "só espelha"; efeito depende do RLS da origem (NÃO VERIFICADO) |
| Sales Machine | Resposta do agente (texto gerado, análise) | Resposta HTTP das edges | [PARCIAL] |
| Clientes de IA externos | Dados do DataHub via MCP | `datahub-mcp-server` | [PARCIAL] — lê o banco errado |
| Outros agentes | Protocolo A2A | `a2a-server` | [PARCIAL] |
| Sites | Widget de chat | `widget-proxy` | [PARCIAL] |
| Slack | Alertas e notificações | `slack-alert-dispatcher`, `slack-agent-notify` (sem chamador) | [PARCIAL] |
| WhatsApp | Respostas automáticas | `whatsapp-outbound`, `whatsapp-router` | [PARCIAL] |
| Bitrix24 | Criar negócio/contato/tarefa (conector pronto) | `bitrix24-api`, preset `connectorPresets.ts:4` | [PARCIAL] |
| E-mail | Envio | `sendEmail()` "retorna sucesso sem entregar" | [PLANEJADO] (`docs/agentes/integracoes.md`) |
| Promo Champions, Supply, Loggi, Finance, DP, Lux, Design, Zapp | Nada | — | Sem integração (grep na `main` de cada repo: 0 referências ao Fator X V2) |

### 6.3 Externas

| Serviço | Status | Evidência |
|---|---|---|
| DeepSeek (LLM padrão das edges) | [REAL] por variável de ambiente | `docs/agentes/integracoes.md` |
| HuggingFace (embeddings, modelos abertos, NL→SQL do DataHub) | [REAL] por variável | idem; `datahub-query/index.ts:550` |
| Sentry | [REAL] por variável | idem |
| Chaves próprias de OpenAI/Anthropic/Google/OpenRouter por workspace | [PARCIAL] — coluna `key_value` foi recriada em texto claro (contra o próprio plano) | `04-dados-integracoes.md:110` |
| Lovable AI Gateway (`LOVABLE_API_KEY`) | Ainda lido por `crm-enrich`, `kb-translate-article`, `agent-conversational-builder`; a chave **nunca existiu** neste projeto | `inventario/estado/edges.json` (crm-enrich); `docs/agentes/integracoes.md` |
| MCPs externos em `agent.json` (Bitrix24, n8n, Chrome em `*.workers.dev`) | [PLANEJADO] — "não trate como infraestrutura do produto" | `agent.json`; `docs/agentes/integracoes.md`, "MCP" |
| Evolution API, Bling, Sefaz/NF, bancos, XBZ, Stricker/SPOT, Asia, Só Marcas, Rodonaves, Loggi, Lalamove, Melhor Envio, Gmail/Resend | **Nenhuma** neste repo | grep sem resultado; "Routing via Gmail": nenhuma edge recebe Gmail (`04-dados-integracoes.md:20`) |

---

## 7. Linha do tempo do sistema no processo da empresa

Hoje o Fator X V2 **não entra em nenhuma etapa do fluxo real** orçamento → pedido → crédito → OS → compra →
logística → triagem → gravação → manuseio → faturamento/frete → expedição → pós-venda. Não recebe pedido do
Champions nem devolve status a ninguém.

Onde ele **entraria** pelo plano (agentes de `docs/AGENTES-A-IMPLEMENTAR.md` e servidor de arquivos), sempre
como **assistente de IA de quem executa a etapa**, sem ser dono do dado:

| Etapa do fluxo | Agente planejado | Lê de | Gatilho previsto | Status |
|---|---|---|---|---|
| Captação/prospecção | Prospector Outbound; "SDR WhatsApp"; pipeline de prospecção via n8n + CNPJá + Bitrix24 | Singu/Lux, web | Lista de ICP | [PLANEJADO] (servidor `02 - Planos e Análises\00 - Pipeline - Prospecção Automática\Pipeline - Prospecção - Automática.xlsx`). Hoje a cadência de prospecção roda no **Sales Machine**, que chama o Fator X para gerar a mensagem [PARCIAL] |
| Atendimento e orçamento | Vendas Closer (fecha até R$ 5 mil), Cotador (preço por quantidade/gravação/frete), Triagem WhatsApp | Catálogo (Gifts), cliente (Singu), WhatsApp (Zapp) | Mensagem do cliente | [PLANEJADO] (32 modelos de agente: migration `20261201000000_*`; aplicação no banco NÃO VERIFICADA) |
| Mockup | Designer de Mockup | Produto (Gifts) + logo | Pedido de arte | [PARCIAL] — edge `product-mockup` existe, sem tela |
| Compras | Comprador Sourcing; Cotação/Acompanhamento/Prospecção de fornecedores | Fornecedor (Singu), custo (Gifts) | Pedido aprovado | [PLANEJADO] |
| Logística | Agente Logística; Cotação de fretes; Acompanhamento de transportadoras | Transportadora (Singu) | Pedido pronto | [PLANEJADO] |
| Qualidade | QA Inspector (foto do produto pronto) | Fotos | Antes de expedir | [PLANEJADO] |
| Financeiro | Contas a pagar/receber, Fiscal, Controller, Conciliação bancária, Evitar fraudes | Finance | — | [PLANEJADO] |
| Pós-venda | Pós-Venda CS (NPS, recompra) | Champions/Bitrix | Mudança de etapa | [PLANEJADO] (plano cita "mudança de status no Bitrix24") |
| RH | Recrutador (bot de WhatsApp), Onboarding, Provas | DP | Vaga aberta | [PLANEJADO] (servidor `00 - Agente de IA - Bot - Recrutamento e Seleção`) |

Quem executa: o colaborador do departamento, com o agente como assistente; quem cria e publica os agentes é
o dono/TI no Agent Builder. Gatilho de saída: resposta do agente para o canal (chat, WhatsApp, Slack) ou para
o sistema que chamou (Sales Machine).

---

## 8. Planejado e não feito; conflitos

### 8.1 Lacunas do próprio sistema

1. **Espelho de cadastro (Singu, DP, Gifts) não existe.** A regra manda espelhar "por rotina" com
   `external_ref` (`regras-dominio.md`); não há tabela, cron nem edge para isso.
2. **DataHub → Super Cérebro** (`sync_to_cerebro`) e **resolução de identidade** (`identity_resolution`) só
   na tela; edge não implementa. O plano de 31/03/2026 colocava a Identity Resolution como "obrigatória"
   (`~/Acervo-IA/projetos-claude/Ti01/FATOR X - SUPER AGENTES DE IA/docs/DATAHUB-AUDITORIA-E-PLANO-CORRIGIDO.md`,
   "MUDANÇA 1") e tabelas `datahub_connections`, `datahub_sync_log` etc. (`NEXUS-DATAHUB-PLANO-IMPLEMENTACAO.md`,
   l. 364-491) — nenhuma `datahub_*` nas migrations.
3. **Quinto banco** `financeiro_promo` (`xyykivpcdbfukaongpbw`) — hibernado desde março; aparece só no front.
4. **Bitrix24**: OAuth com 4 falhas, sem refresh de token, sem evento de tarefa (`04-dados-integracoes.md:19,120-121`).
5. **Jobs agendados**: 26 ativos em 02/12/2026, mas DLQ do Slack, limpeza e sincronização RAG continuam
   só no papel (`docs/agentes/integracoes.md`, "Slack"). Quais são os 26: NÃO VERIFICADO.
6. **32 agentes do plano** (17 semanas, 9 sprints, `docs/AGENTES-A-IMPLEMENTAR.md:235-250`): nenhum em
   produção; o piloto comercial de 30 dias (Closer + Cotador) não começou
   (`~/Acervo-IA/memorias-claude/Ti01/projects/FATOR X - SUPER AGENTES DE IA/overview.md`).
7. **Telas com dado fictício**: `PromptExperimentsPage` grava 50 execuções com `Math.random()`;
   `RealtimeVectorCharts` com badge "Live" e série fixa; `IngestionLogsPanel` com logs falsos
   (`regras-dominio.md`, "Telas que mostram número").
8. **Repositório público** com histórico que já teve chave de serviço (`ESTADO-ATUAL.md` §4, nota de 02/12).

### 8.2 Conflitos de responsabilidade com outros sistemas

| Conflito | Com quem | Detalhe | Evidência |
|---|---|---|---|
| **Empresas e contatos** | Singu_V2 (e Promo Lux) | Fator X tem `crm_companies`/`crm_contacts` próprios (espelho Bitrix) **e** edita direto `companies` no Singu pelo DataHub. A regra diz só espelhar | `crmService.ts:1-8`; `datahub-query/index.ts:665-885`; `regras-dominio.md` |
| **Qual tabela é "cliente" no Singu** | Singu_V2 | A regra do repo diz `companies` + `clients`; o código do DataHub usa `companies.is_customer` + `customers` e põe `clients` (e `sales`) na lista negra como "dados fake" | `regras-dominio.md` (tabela); `datahub-entities.ts:52-60`; `datahub-blacklist.ts:31-33`. Qual é a canônica hoje: NÃO VERIFICADO (as duas tabelas existem nas migrations do Singu_V2) |
| **Produtos** | Promo_Gifts_V4 | DataHub pode editar/criar/excluir `products` no banco do Gifts. O próprio Gifts diz que o banco dele é SSOT e que o CRM externo só entra pela `crm-db-bridge` | `Promo_Gifts_V4/AGENTS.md:23-25`; `datahub-query/index.ts:810-885` |
| **Colaboradores** | Departamento_Pessoal_V3 | DataHub lê um projeto de RH antigo (`hncgw…`) em vez do DP V3; dado de colaborador pode estar velho ou divergente | §6.1 |
| **Negócio/pipeline/pós-venda** | Promo Champions V2.1 | `crm_deals`, `crm_pipelines`, `crm_stages` e o agente "Pós-Venda CS" disparado por etapa do Bitrix duplicam o papel do Champions (dono do pedido) | `20260726195702_*.sql`; `AGENTES-A-IMPLEMENTAR.md:105-110`; `ecossistema-sistemas.md` |
| **Cadências de prospecção** | Sales_Machine_V1 | Fator X tem `crm_cadences` + `crm-cadence-runner`; o Sales Machine tem a própria cadência (`tick-cadence`) e usa o Fator X só para gerar texto | `crm-cadence-runner/index.ts`; `Sales_Machine_V1/src/routes/api/public/hooks/tick-cadence.ts:210-215` |
| **WhatsApp** | Zapp Web V2 | Fator X tem `whatsapp-webhook/outbound/router` e OpenClaw com autorresposta; o canal oficial com cliente é o Zapp V2 (Evolution). DataHub ainda lê um banco de WhatsApp legado | `docs/agentes/integracoes.md`; `ecossistema-sistemas.md` |
| **Nome "FATOR X"** | Zapp Web V2 / Evolution | No Zapp, "FATOR X" = banco antigo do Evolution (`tdprnylgyrogbbhgdoik`), desligado por constante (`USE_EXTERNAL_DB=false`). O projeto antigo ainda roda crons (tabela de saúde mudou durante o backup de 01/12/2026), mas a última mensagem legível é de 29/04/2026. A Promo_Gifts_V4 pergunta desde maio "pra que serve" | `Zapp_Web_V2/docs/adr/ADR-009-*.md`; `FATOR_X_backup_2026-12-01/LEIA-ME.md`; `Promo_Gifts_V4/docs/AUDITORIA_2026-05-07.md:899` |
| **Bitrix24 sai da arquitetura** | Todos | Decisão do dono: excluir o Bitrix24 das integrações. O único fio de dado "de entrada" do Fator X é justamente o Bitrix24, e vários agentes planejados disparam por etapa do Bitrix | `ecossistema-sistemas.md`; `AGENTES-A-IMPLEMENTAR.md` |

### 8.3 Resposta direta: fonte da verdade × cópia, por cadastro

| Cadastro | Fonte da verdade | O Fator X é… | Observação |
|---|---|---|---|
| Cliente (empresa) | **Singu_V2** | Visor ao vivo (DataHub) + cópia própria do Bitrix (`crm_companies`, quebrada) + **editor indevido** | Não deveria editar |
| Contato | **Singu_V2** (Bitrix até a saída) | Satélite no DataHub; cópia `crm_contacts` | — |
| Fornecedor | **Singu_V2** (empresa) / **Promo_Gifts_V4** (vínculo com produto e custo) | Visor + editor indevido | Cruzamento por raiz de CNPJ; 287 empresas são cliente e fornecedor (`datahub-entities.ts:99`) |
| Transportadora | **Singu_V2** | Visor + editor indevido | — |
| Produto (e gravação) | **Promo_Gifts_V4** | Visor + editor indevido | Técnica não mapeada no Gifts não é oferta válida (`regras-dominio.md`) |
| Colaborador | **Departamento_Pessoal_V3** | Visor de **outro** banco (RH antigo) | Precisa apontar para o DP V3 |
| Conversa WhatsApp | **Zapp_Web_V2** | Visor de banco legado | — |
| Agentes, prompts, memória, custos de IA | **Fator X V2** | **Fonte da verdade** | Única área em que ele é dono |

---

## 9. Equivalente no Bitrix24

Não substitui funil nem SPA do Bitrix24. O que se aproxima:
- **Robôs/BizProc e CoPilot do Bitrix** → agentes, workflows e automações do Fator X (`/agents`, `/workflows`,
  `/automation`). Plano: agentes disparados por evento do Bitrix (`bitrix24-webhook` + `agent_routing_config`).
- **CRM do Bitrix (Negócios, Contatos, Empresas, Leads)** → `/crm` do Fator X é uma cópia de leitura para
  pontuar ICP e rodar cadências, não um substituto. Com a saída do Bitrix, esse espelho perde a fonte.
- **"Raio-X do Bitrix24"** e skills do Bitrix eram material de conhecimento do agente comercial
  (`~/Acervo-IA/memorias-claude/Ti01/projects/FATOR X - SUPER AGENTES DE IA/overview.md`, "Protected files").
Funil/SPA específico substituído: **nenhum** (NÃO VERIFICADO no portal Bitrix24; não consultado).

---

## 10. Fontes consultadas

Repositório `~/projetos/Fator_X_V2` (`origin/main` `6ef380415`, 06/12/2026):
- `AGENTS.md`, `README.md`, `ESTADO-ATUAL.md` (§1-4, 10-13), `FUNCIONALIDADES-DO-SISTEMA.md` (§D), `BACKLOG-10-10.md`
- `docs/agentes/regras-dominio.md`, `docs/agentes/integracoes.md`, `docs/agentes/deploy.md`, `docs/agentes/banco.md`
- `docs/banco/estado-verificado.md`, `docs/AGENTES-A-IMPLEMENTAR.md`
- `docs/auditoria-estado-2026-08/01-frontend-paginas.md`, `docs/auditoria-funcionalidades-2026-11/04-dados-integracoes.md`
- `docs/pendencias/_ordem.md`, `_regras-de-negocio.md`; `inventario/estado/README.md`, `inventario/estado/edges.json`
- `src/App.tsx`, `src/pages/DataHubPage.tsx`, `src/pages/CrmPage.tsx`, `src/config/datahub-entities.ts`,
  `src/config/datahub-columns.ts`, `src/config/datahub-blacklist.ts`, `src/components/datahub/*` (Sync, Identity,
  QueryBuilder, Hibernated), `src/services/crmService.ts`, `src/services/rbacService.ts`, `src/hooks/useRBAC.ts`,
  `src/integrations/supabase/types.ts` (enum `agent_status`), `src/data/agentTemplates.ts`
- `supabase/functions/*` (cabeçalho de todas; leitura de `datahub-query`, `datahub-mcp-server`, `crm-bitrix-sync`,
  `crm-enrich`, `crm-cadence-runner`, `bitrix24-webhook`, `_shared/crmNormalize.ts`, `whatsapp-router`, `product-mockup`)
- `supabase/migrations/20260726195702_*`, `20260726201930_*`, `20261201000000_catalogo_de_agentes_por_squad.sql`; `agent.json`
- `graphify-out/GRAPH_REPORT.md`: **não existe** neste clone (o grafo não vem no clone, `AGENTS.md`, "Grafo")

Outros repos (grep na `origin/main`, só leitura): `Sales_Machine_V1` (`src/integrations/external/fatorx.server.ts`,
`config.server.ts`, `tick-cadence.ts`, `orchestrator.functions.ts`, `02-arquitetura-engenharia/01-stack-tecnologica.md`),
`Zapp_Web_V2` (`docs/adr/ADR-009-*`, `docs/design/MODULO_INBOX_CHAT_TEAMS.md`, `AGENTS.md`), `Promo_Gifts_V4`
(`AGENTS.md`, `docs/AUDITORIA_2026-05-07.md`, `docs/HANDOFF-2026-05-07.md`), `Singu_V2` (`AGENTS.md`, migrations),
`Departamento_Pessoal_V3` (`AGENTS.md`, `docs/agentes/decisoes-e-gaps.md`), `Visao_V2` (`docs/estado/02-LOGICA.md`);
Champions, Supply, Loggi, Lux, Design, Finance, Estoki, Task Gifts: 0 referências.

Backups (só leitura de LEIA-ME/estrutura): `~/projetos/FATOR_X - Supabase/FATOR_X_backup_2026-12-01/` (`LEIA-ME.md`,
`banco/estrutura.sql`, `banco/cron_jobs.sql`, `validacao/dados_prod.tsv`, datas de `evolution_messages`),
`FATOR_X_backup_2026-11-30/funcoes_publicadas/` (lista).

Docs extras: `~/projetos/_docs/MAPA-INTEGRACAO-GERAL.md`, `~/projetos/_docs/Fator_X_V2/MAPA-INTEGRACAO.md`.

Acervo de IA: `~/Acervo-IA/sistemas/fator-x/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`;
`~/Acervo-IA/memorias-claude/Adm01/areas/fator-x-v2.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/FATOR X - SUPER AGENTES DE IA/overview.md`;
`~/Acervo-IA/memorias-claude/Ti01/projects/API - EVOLUTION API/overview.md`;
`~/Acervo-IA/projetos-claude/Ti01/FATOR X - SUPER AGENTES DE IA/docs/NEXUS-DATAHUB-PLANO-IMPLEMENTACAO.md` e
`DATAHUB-AUDITORIA-E-PLANO-CORRIGIDO.md`; busca `buscar "datahub"`.

Skills (só leitura): `~/.claude/skills/fator-x-datahub/SKILL.md`, `~/.claude/skills/fator-x-system/SKILL.md`
(ambas descrevem versões anteriores — §3.1).

Servidor de arquivos `\\192.168.1.200\Gestão\40 - SISTEMAS\Fator X\` (listagem com profundidade 4, sem
`04 - Dados` e `_Credenciais`; script `~/projetos/_tmp/claude/manual/ps/fatorx-ls.ps1`, saída `fatorx-ls.out`):
- `LEIA-ME.txt` (departamento "a preencher")
- `01 - Ideias e Requisitos\00 - Agente de IA - Assistente Pessoal - Colaboradores\` (planilha geral; "1ª Etapa" com
  agentes de Cadastro de Clientes/Fornecedores/Transportadoras, Comercial SDR/Triagem WhatsApp, Compras, Financeiro,
  Logística, Marketing, RH, Redes Sociais, Artes; 66 pastas "Especialista - …"; Closer em 6 versões .docx)
- `01 - Ideias e Requisitos\00 - Agente de IA - Bot - Recrutamento e Seleção\`, `00 - Prospecção Automática - SDR\`
- `02 - Planos e Análises\00 - Pipeline - Prospecção Automática\Pipeline - Prospecção - Automática.xlsx`, `Portal_Promo_Doc_BPMN.pdf` (não lido)
- `03 - APIs e Integrações\` (vazia)
- `90 - Código - Versões Antigas\` (fator-x-v1, claude-cerebro, superagent-lab, Lovable V2; não lido)
- Lidos (cópia em `~/projetos/_tmp/claude/manual/ps/copias/fatorx/`): planilha geral de colaboradores, "Cadastro -
  Clientes" (só cabeçalho ETAPA/FASE/AGENTE/FUNÇÃO, vazia), "Sistemas - Prospecção Automática - SDR",
  "Pipeline - Prospecção - Automática", "Auxiliar - Time Comercial", "Closer 4.docx".

### NÃO VERIFICADO (resumo)
- Se as variáveis `SUPABASE_URL_*`/`SUPABASE_ANON_KEY_*` dos 4 bancos externos estão configuradas na edge (sem acesso a secrets; não documentadas no repo).
- Se o RLS do Singu e do Promo Gifts deixa a chave anon editar/excluir (efeito real das escritas do DataHub).
- Se `FATORX_URL`/`FATORX_SERVICE_KEY` estão preenchidos no Sales Machine em produção (uso real da única integração consumidora).
- Se a migration `20261201000000` (32 modelos de agente) foi aplicada no banco; quais são os 26 jobs `pg_cron` ativos.
- Se `https://nexus.promobrindes.com.br` está no ar; uso real de qualquer tela.
- Qual tabela o Singu considera canônica para cliente (`clients` × `customers`).
- O que o projeto `hncgwjbzdajfdztqgefe` é hoje e quem mais escreve nele; quem ainda escreve no antigo `tdprnylgyrogbbhgdoik`.
- Funil/SPA equivalente no portal Bitrix24 (portal não consultado); `Portal_Promo_Doc_BPMN.pdf` não lido.
