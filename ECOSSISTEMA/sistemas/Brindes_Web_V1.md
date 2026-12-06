# Dossiê — Brindes Web V1 ("BrindesHub", portal/marketplace de empresas de brindes)

> Gerado em 06/12/2026, somente leitura. Base: `~/projetos/Brindes_Web_V1` em `origin/main` **9fec685 (2026-12-04)**.
> Legenda: **[REAL]** implementado e ligado · **[PARCIAL]** incompleto/sem uso · **[PLANEJADO]** só em plano. Sem evidência = **NÃO VERIFICADO**.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome no produto | **BrindesHub** — "Portal de Empresas de Brindes Corporativos no Brasil" / "o marketplace de brindes corporativos do Brasil" | `src/routes/__root.tsx` (title); `src/routes/sobre.tsx` (title) |
| Nome do repo | "Brindes Online Hub" | `README.md:1` |
| Repositório | `adm01-debug/Brindes_Web_V1` (público), ligado ao **Lovable** (commits sincronizam com o editor) | `AGENTS.md` (bloco LOVABLE); `~/Acervo-IA/sistemas/brindes-web/LEIAME.md` |
| Versão anterior | `adm01-debug/PORTALPROMOBRINDES` (dez/2025) — **outro produto**: monorepo com 12 apps internos da Promo (salespro, fast-gravações, task-gifts, finance-hub, gifts-store, loggi-flow…). O acervo agrupa os dois sob "brindes-web", mas não são o mesmo sistema | `~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-19_portal-promo-brindes-github-repository_e01afa77.md` (resumo) |
| Último commit | `9fec685` 2026-12-04 — PR #4 "recupera o portal — backend repontado, backdoor de service_role e 30+ funcionalidades quebradas" | `git log origin/main` |
| Produção | `https://brinde-gallery.lovable.app` (hospedagem Lovable). E-mails de contato do domínio `brindeshub.com.br` | `docs/OPERACAO.md:63`; `src/routes/contato.tsx:97-156` |
| Supabase | **`styrwgbaiexckidrmnha`** (organização "Promo \| TI02", us-east-2); 113–120 migrations | `supabase/config.toml:1`; `docs/BANCO-DE-DADOS.md:3-6` |
| Stack | TanStack Start (SSR) + Vite 8, React 19, Tailwind v4, shadcn, Supabase, Zod, Vitest | `docs/ARQUITETURA.md` > "Stack" |
| Departamento dono | **NÃO VERIFICADO** — `LEIA-ME.txt` do servidor: "DEPARTAMENTO QUE ATENDE: (a preencher)" | `\\192.168.1.200\Gestão\40 - SISTEMAS\Portal - Brindes Web\LEIA-ME.txt` |
| Quem usa | Público (comprador de brindes, sem login), **empresas anunciantes** (papel `company_owner`), **admin** do portal (moderação) | enum `app_role ('admin','company_owner')` em `supabase/migrations/20260715185832_*.sql:5` |
| Estado de uso | Catálogo público **vazio**: 12 produtos cadastrados, todos `pending` e sem imagem (02/12/2026) | `docs/AUDITORIA-2026-12.md:190-197` |

---

## 2. Papel no ecossistema

**O que é.** Um **marketplace/diretório público de empresas de brindes**, inspirado no freeshop.com.br: "portal online onde centenas de empresas de brindes possam anunciar seus produtos. Cada empresa terá um painel de controle administrativo…" (`README.md` > "Objetivo"). O comprador navega por produto, categoria, data comemorativa, evento, público-alvo, kits e ideias; pede orçamento/amostra ou conversa com a empresa anunciante. A receita prevista é por **plano de anunciante**: Free (R$ 0), Pro (R$ 149/mês), Premium (R$ 399/mês) (`src/routes/planos.tsx:40-100`), com destaque na busca para planos pagos (`docs/ROADMAP.md` §1.2).

**Não é** o portal de vendas da Promo Brindes nem um canal que alimenta os sistemas internos. É um **negócio à parte** (portal de terceiros) em que a Promo seria a operadora/administradora — e, eventualmente, uma anunciante entre várias.

**Fronteiras (o que NÃO faz):**
- Não envia pedido nem orçamento para Champions, Gifts, SINGU, Zapp ou qualquer outro sistema Promo — **não há integração de saída** (busca por `resend|webhook|n8n|bitrix|champions|singu|promobrindes|net.http_post` em `src/` e migrations só acha o IndexNow e textos; ver §6).
- Não tem catálogo da Promo: os produtos são cadastrados por cada anunciante no próprio painel.
- Não tem checkout, pagamento nem cobrança de plano: o botão de plano pago leva a `/contato?plano=…`, que abre um `mailto:` (`src/routes/planos.tsx:184-188`; `src/routes/contato.tsx:97-100`). Sem gateway de pagamento (busca por stripe/mercado pago/asaas/pagar.me sem resultado).

---

## 3. Funcionalidades

### 3.1 Vitrine pública (SSR, para SEO) — **[REAL]** no código; **vazia** em produção
- Início, busca com facetas e paginação (`search_products`), categorias, empresas (busca difusa `search_companies`, ordenação por plano), páginas por **tipo de brinde, data comemorativa, evento, público-alvo**, "brindes A-Z", "empresas A-Z", kits temáticos, ideias por ocasião, ofertas, inusitados, blog, comparação e favoritos (`docs/BANCO-DE-DADOS.md:99-112`; `src/routes/`).
- Página da empresa (`/empresa/:slug`) com contatos (e-mail, telefone, **link de WhatsApp da própria empresa**, site, redes) e avaliações (`src/routes/empresa.$slug.tsx:41,251`).
- Página do produto (`/produto/:id`): imagens, vídeo, faixas de preço por quantidade, variações, perguntas e respostas, botão "adicionar ao orçamento", "pedir amostra", "falar com a empresa".
- SEO: canonical/meta por rota, JSON-LD, 7 sitemaps, imagem OG gerada, IndexNow diário (`docs/ARQUITETURA.md` > "SEO"; `docs/ROADMAP.md` §1.3).

### 3.2 Demanda: orçamento, amostra, pergunta, conversa — **[REAL]**
- **Carrinho de orçamento** multiempresa: `/orcamento` → "Finalizar orçamento" → RPC `submit_quote_cart(_customer, _items)`: valida nome/e-mail/mensagem, até 50 itens, e **"fecha o carrinho em leads, uma por empresa"** (`supabase/migrations/20260723114547_*.sql`; `docs/BANCO-DE-DADOS.md:109`) → `/orcamento/enviado`.
- **Formulário de lead** direto na empresa/produto (`src/components/lead-form.tsx:73` — insert em `leads`) e **pedido de amostra** (`sample-request-form.tsx:52`, `kind = 'sample'` com endereço de entrega).
- **Perguntas** de produto (`product_questions`, status `pending/answered/rejected`), **avaliações** de empresa (`company_reviews`, moderadas pelo admin).
- **Chat** comprador × empresa: RPC `start_conversation`, tabelas `conversations`, `messages`, `message_reactions`, anexos no bucket `chat-attachments` (10 MB), tempo real (`docs/BANCO-DE-DADOS.md:23,110,133-144`).
- Notificações internas (`notifications`, tipos `lead/question/answer/review/system`) por trigger.

### 3.3 Painel da empresa anunciante (login) — **[REAL]**
- `/painel` (dashboard com série diária de visualizações e leads — `get_company_daily_series`), `/painel/produtos` (lista), `/painel/produtos/novo` e `/painel/produtos/:id/editar` (nome, descrição, categoria, imagens, faixas de preço, variações, vídeo; o produto entra em **moderação**), `/painel/leads` (caixa de leads com filtros por status e tipo), `/painel/mensagens` e `/painel/mensagens/:id` (chat), `/painel/perguntas` (responder perguntas), `/painel/perfil` (dados da empresa, WhatsApp, logo, banner; reenvio para moderação com `request_company_remoderation`).

### 3.4 Painel admin do portal — **[REAL]** (só `admin`)
- `/painel/admin` (KPIs ao vivo: pendências de moderação, leads, produtos novos — `get_admin_daily_series`), `/painel/admin/empresas` (aprovar/rejeitar/suspender empresa; plano e destaque), `/painel/admin/produtos` (moderação de produto), `/painel/admin/categorias`, `/painel/admin/kits`, `/painel/admin/avaliacoes` (moderação de avaliações), `/painel/admin/observabilidade` (web vitals, cron, eventos de segurança).
- O menu admin aparece quando `has_role(uid,'admin')` (`src/routes/_authenticated/painel.tsx:54-55`; `src/hooks/use-is-admin.ts`).

### 3.5 Todas as rotas (`src/routes/`, roteamento por arquivo; `src/routeTree.gen.ts` é gerado)

**Públicas**

| Rota | Arquivo | O que é |
|---|---|---|
| `/` | `index.tsx` | Início |
| `/auth` | `auth.tsx` | "Entrar ou cadastrar sua empresa" |
| `/buscar` | `buscar.tsx` | Busca com filtros e facetas |
| `/categorias`, `/categoria/:slug` | `categorias.tsx`, `categoria.$slug.tsx` | Categorias |
| `/empresas`, `/empresa/:slug`, `/empresas-a-z` | `empresas.index.tsx`, `empresa.$slug.tsx`, `empresas-a-z.tsx` | Anunciantes |
| `/fornecedores/:slug` | `fornecedores.$slug.tsx` | Página por fornecedor/facet — **NÃO VERIFICADO** o conteúdo exato |
| `/produto/:id` | `produto.$id.tsx` | Produto |
| `/brindes-a-z` | `brindes-a-z.tsx` | Índice A-Z |
| `/tipos-de-brinde`, `/tipos-de-brinde/:slug` | `tipos-de-brinde.*` | Faceta tipo |
| `/brindes-por-data`, `/brindes-por-data/:slug` | `brindes-por-data.*` | Faceta data |
| `/brindes-por-evento`, `/brindes-por-evento/:slug` | `brindes-por-evento.*` | Faceta evento |
| `/brindes-por-publico-alvo`, `/brindes-por-publico-alvo/:slug` | `brindes-por-publico-alvo.*` | Faceta público |
| `/datas-comemorativas`, `/datas-comemorativas/:slug` | `datas-comemorativas.*` | Calendário |
| `/ideias`, `/ideias/:slug` | `ideias.*` | Ideias por ocasião |
| `/kits`, `/kit/:slug` | `kits.index.tsx`, `kit.$slug.tsx` | Kits temáticos |
| `/ofertas`, `/inusitados` | `ofertas.tsx`, `inusitados.tsx` | Vitrines |
| `/comparar`, `/favoritos` | `comparar.tsx`, `favoritos.tsx` | Comparação / favoritos |
| `/orcamento`, `/orcamento/` (index), `/orcamento/enviado` | `orcamento.tsx` (layout), `orcamento.index.tsx`, `orcamento.enviado.tsx` | Carrinho de orçamento e confirmação |
| `/planos`, `/vender` | `planos.tsx`, `vender.tsx` | Planos para anunciante; "Compradores qualificados" |
| `/como-funciona`, `/sobre`, `/faq`, `/contato`, `/privacidade`, `/termos` | arquivos homônimos | Institucionais (contato = `mailto:`) |
| `/blog`, `/blog/:slug` | `blog.*` | Blog |
| `/i/*` | `i.$.ts` | Proxy de imagem: assina URL do bucket privado no servidor (`product-images`, `company-assets`) |
| `/sitemap.xml`, `/sitemap-paginas.xml`, `/sitemap-empresas.xml`, `/sitemap-produtos.xml`, `/sitemap-produtos/:page.xml`, `/sitemap-vitrines.xml`, `/sitemap-conteudo.xml` | `sitemap*.ts` | Sitemaps |
| `/api/public/health` | `api/public/health.ts` | Saúde |
| `/api/public/hooks/csp-report`, `/api/public/hooks/web-vitals`, `/api/public/hooks/indexnow` | `api/public/hooks/*` | Coleta CSP / web vitals; ping IndexNow (chamado por `pg_net`) |
| `/api/public/og/empresa/:slug`, `/api/public/og/produto/:id` | `api/public/og.*` | Imagem Open Graph |

**Logadas (`_authenticated`, `ssr: false`, redireciona para `/auth?next=`)**

| Rota | Arquivo | Quem |
|---|---|---|
| `/painel` | `painel.tsx` (layout) + `painel.index.tsx` | anunciante |
| `/painel/produtos`, `/painel/produtos/novo`, `/painel/produtos/:id/editar` | `painel.produtos.*` | anunciante |
| `/painel/leads` | `painel.leads.tsx` | anunciante |
| `/painel/mensagens`, `/painel/mensagens/:id` | `painel.mensagens.*` | anunciante |
| `/painel/perguntas` | `painel.perguntas.tsx` | anunciante |
| `/painel/perfil` | `painel.perfil.tsx` | anunciante |
| `/painel/admin` | `painel.admin.index.tsx` | admin |
| `/painel/admin/empresas`, `/produtos`, `/categorias`, `/kits`, `/avaliacoes`, `/observabilidade` | `painel.admin.*` | admin |

### 3.6 Edge functions
**Nenhuma** — não existe `supabase/functions/`. O backend é Postgres (RPCs, triggers, pg_cron, pg_net) + rotas de servidor do TanStack Start (`src/server.ts`, `src/routes/api/`).

### 3.7 Tabelas (33) — `docs/BANCO-DE-DADOS.md:8-30`
- Catálogo e empresas: `companies` (status `pending/approved/rejected/suspended`, `plan` `free/pro/premium`, `featured_until`, `whatsapp`, `owner_id`, `cnpj` — colunas sensíveis fora do grant público), `products` (`moderation_status` `pending/approved/rejected`, `is_active`, `deleted_at`), `product_images`, `product_price_tiers`, `product_variants`, `categories`.
- Taxonomia e vitrines: `facet_axes`, `facet_terms`, `product_facets`, `facet_counts_state`, `commemorative_dates`, `product_commemorative_dates`, `kits`, `kit_items`.
- Demanda: `leads` (company_id, product_id, nome, e-mail, telefone, quantidade, mensagem, `kind` `quote/sample`, endereço de amostra, `status`, `read_at`), `lead_notes`, `quote_cart_items`, `product_questions`, `company_reviews`, `favorites`.
- Conversas: `conversations`, `messages`, `message_reactions`, `notifications`.
- Operação: `product_views`, `metrics_daily`, `web_vitals_events`, `web_vitals_daily`, `audit_log`, `security_events`, `storage_cleanup_queue`, `user_roles`, `product_embeddings` (pgvector sem uso). View materializada `mv_company_stats`.
- 13 jobs pg_cron (facetas, limpeza de storage, watchdog, estatísticas, purgas, IndexNow diário) (`docs/BANCO-DE-DADOS.md:146-161`).

---

## 4. Ciclo de vida / estados

| Entidade | Estados | Transição / quem |
|---|---|---|
| Empresa | `pending` → `approved` / `rejected` / `suspended` | Cadastro pelo anunciante; admin modera; rejeitada volta a `pending` só por `request_company_remoderation()` (`docs/BANCO-DE-DADOS.md:86-93`) |
| Produto | `pending` → `approved` / `rejected` | Anunciante cadastra; admin modera; `request_product_remoderation` (`rejected → pending`) |
| Lead | `new` → `contacted` → `won` / `lost` (+ `archived` no CHECK) | Criado por `submit_quote_cart` ou formulário; anunciante muda em `/painel/leads` (`src/routes/_authenticated/painel.leads.tsx:51-62`; migration com CHECK `new,contacted,won,lost,archived`); purga mensal `leads_purge_job` |
| Tipo de lead | `quote` (orçamento) / `sample` (amostra) | definido pelo formulário |
| Pergunta | `pending` → `answered` / `rejected` | anunciante responde |
| Plano | `free` / `pro` / `premium` | só admin altera (guarda `companies_guard_owner_update`); contratação por e-mail |

---

## 5. Perfis e permissões

- `anon` (comprador): lê só empresas `approved` e produtos aprovados/ativos; envia lead, amostra, pergunta, carrinho de orçamento (rate limit por IP — `src/lib/client-ip.ts`).
- `company_owner`: gerencia a própria empresa, produtos, leads, mensagens, perguntas; **não** pode alterar `status`, `plan`, `featured_until`, `slug`, `owner_id`, nem moderação (triggers de guarda — `docs/BANCO-DE-DADOS.md:70-84`).
- `admin`: moderação e configuração do portal (`has_role(uid,'admin')`).
- 124 policies RLS; teste `src/lib/rls-contract.test.ts` bate no PostgREST real (`docs/BANCO-DE-DADOS.md:47-68`).

---

## 6. Integrações

| Direção | O quê | Com quem | Meio | Status | Evidência |
|---|---|---|---|---|---|
| Saída | Ping de indexação de URLs | IndexNow (buscadores) | `pg_net` + job `indexnow-daily` | **[REAL]** desde 02/12/2026 | `docs/ROADMAP.md` §1.3; migration `20261202140100_schedule_indexnow.sql` |
| Saída | Contato comercial / plano pago | e-mail `contato@brindeshub.com.br` | `mailto:` no navegador | **[PARCIAL]** (não grava nada) | `src/routes/contato.tsx:97-100` |
| Saída | Lead para a empresa anunciante | anunciante | tabela `leads` + notificação interna + realtime | **[REAL]** | §3.2 |
| Saída | Lead/pedido para **Promo Champions, Promo Gifts, SINGU, Promo Lux, Zapp** | — | — | **NÃO EXISTE** | busca sem resultado |
| Saída | E-mail transacional (aviso de lead ao anunciante) | — | — | **NÃO EXISTE** — aviso só dentro do painel | busca por `resend` sem resultado |
| Entrada | Relatórios de CSP e Web Vitals | navegador | `/api/public/hooks/*` | **[REAL]** | `src/routes/api/public/hooks/` |
| — | Busca semântica (pgvector `match_products`) | — | — | **[PARCIAL]**: "ninguém gera embedding e ninguém chama" | `docs/ROADMAP.md:122-140` |
| — | Pagamento de plano (Stripe etc.) | — | — | **NÃO EXISTE** | busca sem resultado |

---

## 7. Linha do tempo do sistema dentro do processo da empresa

Ele **não entra** no fluxo pedido-a-entrega da Promo Brindes. É um canal de **geração de demanda de terceiros**:

1. Empresa de brindes se cadastra (`/auth`), preenche perfil e produtos → admin do portal aprova empresa e produtos.
2. Comprador encontra produto (busca/SEO), monta carrinho de orçamento com itens de várias empresas → `submit_quote_cart` cria **um lead por empresa**; ou pede amostra / pergunta / abre chat.
3. Cada empresa anunciante trata o lead no próprio painel (`new → contacted → won/lost`).

Se a Promo Brindes for anunciante no portal, os leads dela ficam presos em `/painel/leads` do BrindesHub — **não chegam** ao SINGU/Promo Lux (captação) nem ao Champions (pedido). Quem executa: comercial de cada anunciante; admin/curadoria do portal (cargo **NÃO VERIFICADO**).

---

## 8. Planejado e não feito / lacunas

- **Ações do dono** (`docs/ROADMAP.md` §0): rotacionar `service_role` e senha do banco (o segredo esteve exposto num arquivo versionado — `docs/SEGURANCA.md` §1); **moderar os 12 produtos e subir as fotos** (catálogo público vazio); excluir 3 branches já incorporadas. (O merge do PR #4, item 0.1, já ocorreu — commit `9fec685`.)
- CSP ainda com `unsafe-inline` (versão com nonce em Report-Only); RLS do storage por objeto; SSR de `/buscar` (`docs/ROADMAP.md` §2).
- Busca semântica sem pipeline (§3.1 do ROADMAP); campos sem uso (§3.2).
- Sem cobrança de planos, sem e-mail transacional, sem domínio próprio confirmado (produção em `*.lovable.app`; e-mails citam `brindeshub.com.br` — **NÃO VERIFICADO** se o domínio está ativo).
- Incidente de 02/12/2026: backend apontava para projeto Supabase inexistente (`atphsqbixdfqwobhiaoz`), produção em HTTP 500 (`docs/OPERACAO.md:65-70`); repontado para `styrwgbaiexckidrmnha` no PR #4.
- **Indefinição de papel no ecossistema**: não consta da arquitetura aprovada (Champions/Gifts/SINGU/Lux/Zapp/Design). Se o objetivo for também captar leads para a Promo, falta ponte `leads` → SINGU/Promo Lux. Decisão de negócio pendente.

---

## 9. Equivalente no Bitrix24

Nenhum. O portal não tem relação com funil/SPA do Bitrix24 (nenhuma referência a Bitrix no código).

---

## 10. Fontes consultadas

- Repo: `~/projetos/Brindes_Web_V1/AGENTS.md`, `README.md`, `docs/{ARQUITETURA,BANCO-DE-DADOS,OPERACAO,SEGURANCA,ROADMAP,AUDITORIA-2026-12}.md`, `src/routes/**` (lista completa), `src/routes/planos.tsx`, `src/routes/contato.tsx`, `src/routes/empresa.$slug.tsx`, `src/routes/_authenticated/{route,painel,painel.leads}.tsx`, `src/components/{lead-form,sample-request-form,message-seller-button}.tsx`, `src/hooks/use-is-admin.ts`, `supabase/config.toml`, migrations `20260715185832_*.sql`, `20260723114547_*.sql`, `20260723130554_*.sql`, `20260723131309_*.sql`, `20261202140100_schedule_indexnow.sql`; `git log origin/main`.
- Acervo: `~/Acervo-IA/sistemas/brindes-web/LEIAME.md`; conversa `~/Acervo-IA/conversas/claude/Ti01/2025-12/2025-12-19_portal-promo-brindes-github-repository_e01afa77.md` (resumo).
- Servidor: `\\192.168.1.200\Gestão\40 - SISTEMAS\Portal - Brindes Web\` — só `LEIA-ME.txt` e `90 - Código - Versões Antigas` (zip do Lovable original); `01`, `02`, `03` vazias. `04 - Dados` e `_Credenciais` não abertos.
- `~/projetos/_docs/Brindes_Web_V1` não existe.
