# Dossiê — Promo Gifts V4 (catálogo, gravações e orçamento)

> Fonte única deste dossiê: leitura do repositório, da branch automática `origin/contexto` (retrato do banco de produção), do acervo de IA e do servidor de arquivos, em 06/12/2026. Nada foi alterado.
>
> **Legenda:**
> - **[REAL]**: implementado e ligado (tela, dados e uso).
> - **[PARCIAL]**: existe, mas está incompleto, sem uso ou sem integração.
> - **[PLANEJADO]**: só aparece em plano, doc ou conversa.
> - **NÃO VERIFICADO**: não foi possível comprovar.
>
> Prefixos usados nos caminhos:
> - `repo:` = `~/projetos/Promo_Gifts_V4`
> - `ctx:` = `git show origin/contexto:<caminho>` no mesmo repo
> - `srv:` = `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\`

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Gifts V4 ("Promo Brindes – catálogo e orçamentos") | `repo:AGENTS.md` |
| Repositório | `adm01-debug/Promo_Gifts_V4`. É a versão definitiva; antes vieram gifts-store, PROMO-HUB e Promo_Gifts V1–V3. | `repo:AGENTS.md`; `~/Acervo-IA/sistemas/promo-gifts/LEIAME.md` |
| Visibilidade | Repositório **público**, por decisão do dono, por falta de verba para o privado. Por isso nenhum segredo pode entrar no repo. | `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-04-Promo_Gifts_V4.md` §0 |
| Último commit da main | `801aba11a` em 2026-12-06: "Técnica Jato de areia (desligada) e UV Digital plano aceita papel e couro sintético (#4465)" | `git log -1 origin/main` |
| Stack | React + TypeScript + Vite; Supabase (Postgres 17); deploy na Vercel (merge em `main` = produção). Projeto Vercel `prj_9UfugNYCuboH2R0XB04Jv8PpjDpZ`. | `repo:AGENTS.md` |
| URL de produção | `https://www.promogifts.com.br` aparece como base do sitemap e do monitoramento. **NÃO VERIFICADO** se é o endereço do app interno ou do site. | `repo:api/sitemap.ts:7`, `repo:api/monitoring.ts:5` |
| Projeto Supabase | `doufsxqlfjyuvxuezpln` (promo-gifts) | `repo:AGENTS.md` |
| Banco de clientes externo | `pgxfvjmuubtbowutlide`, o banco do **SINGU V2**. O Gifts chama esse banco de "CRM externo" e só o acessa pela edge `crm-db-bridge`. | `ctx:docs/contexto/supabase/tables/public/crm_seller_identity_links.md`; `~/Acervo-IA/memorias-claude/Adm01/areas/singu-v2.md:8` |
| Projeto proibido | `pqpdolkaeqlyzpdpbizo` (legado Lovable) | `repo:AGENTS.md` |
| Tamanho (código) | 3.147 migrations, 112 edge functions, 89 workflows de CI, cerca de 1.006 componentes, 186 páginas, 146 rotas | `repo:STATUS.md`; `ctx:docs/contexto/codigo/rotas.json` |
| Tamanho (banco de produção) | 441 tabelas, 149 jobs de cron, 5,5 GB | `ctx:docs/contexto/supabase/stats.md`, `cron.md` |
| Departamento dono | Comercial (orçamento) e Produtos/Compras (catálogo e gravação). O LEIA-ME do servidor diz "DEPARTAMENTO QUE ATENDE: (a preencher)", então o dono formal é **NÃO VERIFICADO**. | `srv:LEIA-ME` (listagem em `~/projetos/_tmp/claude/manual/ps/gifts-ls.out`) |
| Quem usa | Vendedor (monta carrinho e orçamento), supervisor e coordenador (aprovam desconto), admin e dev (cadastros, gravação, segurança) e o time de Produtos (cadastro de produto e gravação). | `repo:src/lib/auth/auth-utils.ts:28`; `repo:docs/RBAC_MATRIX.md` |

---

## 2. Papel no ecossistema e fronteiras

**Papel.** Pela arquitetura aprovada pelo dono, o Gifts V4 é o **mestre de produtos e de gravações** e a **ferramenta onde o vendedor monta o orçamento** (decisão D34, de 26/11/2026). Nele ficam:
- o catálogo dos fornecedores (XBZ, Spot/Stricker, Só Marcas, Asia Import e produtos próprios), normalizado numa camada "gold";
- o cadastro das técnicas de gravação, dos locais de gravação por produto e das tabelas de preço de gravação;
- o cálculo do preço (produto + gravação + markup);
- o carrinho do vendedor, o orçamento, o PDF da proposta, o mockup gerado e a aprovação de desconto.

Pronto o orçamento, o vendedor o **envia ao Promo Champions**, que é o centro e dono do pedido. Fontes: `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`; plano GI-27 no `claude-planos-04-Promo_Gifts_V4.md` §11.

Na prática, o banco de produção mostra que hoje o Gifts é usado sobretudo como **catálogo e motor de gravação**:
- catálogo: cerca de 8,5 mil produtos, 26,7 mil variantes e 28,4 mil preços de personalização;
- orçamentos: cerca de 4, com 10 itens;
- pedidos: 5 linhas.

Fonte: `ctx:docs/contexto/supabase/stats.md`.

**O que NÃO é responsabilidade dele** (fronteiras):
- **Envio do orçamento ao cliente** por WhatsApp ou e-mail e o **follow-up**: cabem ao Champions, pelo Zapp Web V2 (plano GI-18 e GI-19). Hoje o Gifts só abre um link `wa.me` e baixa o PDF (ver §6).
- **Pedido, acompanhamento de etapas, comissão, metas e ranking**: cabem ao Champions. No Gifts, as telas `/comissoes` e `/admin/performance` foram **descontinuadas** (`repo:src/routes/*-routes.tsx`, `DeprecatedRoute`; ver §3.9).
- **Cadastro de empresas e contatos**: cabe ao SINGU (e ao Promo Lux para captação). O Gifts só **lê** clientes do SINGU pela edge `crm-db-bridge`.
- **Layout oficial e fechamento de OS**: cabem ao Promo Design. O mockup do Gifts é rascunho interno (`repo:docs/MOCKUP_DECISOES_2026-10-08.md`; plano GI-11).
- **Compra, gravação, logística, financeiro e NF**: cabem ao Supply, Fast, Estoki, Loggi/Lalamove e Finance. O Gifts não tem nenhuma integração com esses sistemas (ver §6).

---

## 3. Funcionalidades (por módulo)

A lista completa das 129 rotas declaradas está no **Apêndice A**. As rotas são montadas em `repo:src/routes/client-routes.tsx`, `admin-routes.tsx` e `tools-routes.tsx`.

### 3.1 Catálogo de produtos [REAL]

| Tela | Rota | O que faz |
|---|---|---|
| Catálogo (início) | `/` (`src/pages/Index.tsx`) | Vitrine com busca, filtros, badges, estoque e preço. Ações: adicionar ao carrinho, favoritar, comparar. |
| Produtos / Filtros | `/produtos`, `/filtros` (FiltersPage) | Filtros por categoria, material, cor, técnica, faixa de preço, estoque e fornecedor. |
| Ficha do produto | `/produto/:id` (ProductDetail) | Fotos, variantes de cor, estoque por fornecedor, locais e técnicas de gravação, simulação de preço. Ações: "adicionar ao orçamento" e "gerar mockup". |
| Novidades | `/novidades` | Lançamentos dos fornecedores, alimentados pelo cron `populate-novelties-from-supplier` (`ctx:docs/contexto/supabase/cron.md`). |
| Favoritos | `/favoritos` | Lista pessoal. O watcher `favorites-watcher` avisa quando muda preço ou estoque. |
| Comparar | `/comparar` | Comparação lado a lado. Há um assistente de IA (`comparison-ai-advisor`) e um alerta de preço (`comparison-price-watcher`). |
| Coleções | `/colecoes`, `/colecoes/:id` | Coleções temáticas, vigiadas por `collections-watcher`. |
| Match de produto | `/match` (ProductMatchPage) | Acha produtos equivalentes. |
| Raio-X / busca visual | `/raio-x` (VisualSearchPage) | Busca por foto (`visual-search`, `product-visual-search`). |
| Busca de preço | `/busca-preco` | Consulta rápida de preço. |
| Estoque | `/estoque` (StockDashboardPage) | Painel de estoque por fornecedor. |
| Reposição | `/reposicao` (ReplenishmentsPage) | Previsões de reposição dos fornecedores. |

O catálogo tem três camadas (`repo:docs/suppliers/README.md`):
- **Bronze** `supplier_products_raw`: cerca de 21 mil linhas, cópia crua do fornecedor;
- **Silver**: camada intermediária;
- **Gold**: `products` (cerca de 8,5 mil), `product_variants` (cerca de 26,7 mil) e `variant_supplier_sources`.

### 3.2 Fornecedores e ingestão do catálogo [REAL, dependente do n8n]

Fonte: `repo:docs/suppliers/README.md`; `ctx:docs/contexto/supabase/cron.md`.

| Fornecedor | Como entra | Rotinas (cron no banco) | Status |
|---|---|---|---|
| **XBZ** | `fn_process_staged_product`, com 4 fontes: api_clientes, api_ruiz, api_carrinho e site_scraping | `xbz-site-scrape` (`fn_xbz_site_tick`: coleta → fila → silver → guarda → promove para gold) e `xbz-enrich-gold-extractors`. As imagens passam pela edge `xbz-image-uploader`. | [REAL] |
| **Spot / Stricker** | `fn_process_raw_v2`, com 3 canais (webservice XML …) | `spot-stock-fast-sync`, `spot-health-check-daily`, `spot-relink-family-images`. O estoque **depende do n8n "SPOT - ATUALIZAÇÃO ESTOQUE"**, que falha se o bronze tiver mais de 6 h. | [PARCIAL]: a regra R4c registra a Spot **sem atualização desde 22/06/2026**, como defeito a investigar (`~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/01-REGRAS-DE-NEGOCIO.md` R4c) |
| **Só Marcas** | `fn_process_raw_v2` + leitura de site via Jina, com 5 fontes | `sm-site-scrape-auth`, `sm-category-*`, `sm-url-*`, `sm-stock-guard`, `sm-variant-coherence-guard`, `sm-session-check` | [REAL] |
| **Asia Import** | Edge `asia-ingestion` grava no bronze (sem gatilho versionado no repo) | `asia-stock-sync`, `asia-enqueue-new-products` | [PARCIAL]: o README marca "parcial" |
| 88 Brindes | — | — | fora de escopo (README) |
| Rotinas gerais | — | `process-pending-products`, `populate-novelties-from-supplier`, `reconcile-stock-gold-daily`, `sync-is-stockout-universal`, `fantasmas-deactivate-guard` | [REAL] |

**Observação.** O doc `repo:docs/estado/11_INTEGRACOES.md` (16/08/2026) diz que não há cliente de API para XBZ/SPOT/SM. Isso está **desatualizado**: a ingestão real é **n8n (fora do repo) + funções SQL + cron**. O n8n `n8n.atomicabr.com.br` tem mais de 200 workflows, entre eles "Importação XBZ/Asia/SPOT/SM" (`srv:02 - Planos e Análises/ARQUITETURA_PROMO_BRINDES_v1.md`, 03/2026; **o documento contém credenciais, não copiadas**).

Cadastro de fornecedor: tabela `suppliers` (5 linhas), com os campos `api_type`, `api_base_url`, `sync_enabled`, `sync_interval_minutes`, `last_sync_status`, `default_markup_percent`, `is_product_supplier` e `is_engraving_supplier` (`ctx:docs/contexto/supabase/tables/public/suppliers.md`). Tela: aba **Fornecedores** em `/admin/cadastros` (`repo:src/pages/admin/AdminCadastrosPage.tsx:133`).

### 3.3 Cadastros de produto e gravação (admin) [REAL]

`/admin/cadastros` tem as abas (`repo:src/pages/admin/AdminCadastrosPage.tsx:128-168`):
- Produtos
- Fornecedores
- Caixas de transporte, com as sub-abas "Caixas" e "Produtos sem dados de frete"
- Categorias
- Ramos de atividade
- Classificação
- **Personalização**
- Badges
- Qualidade
- Busca por foto

A ficha de um produto abre em `/admin/cadastros/produto/:id`. As rotas antigas `/cadastro-produtos`, `/cadastro-gravacao` e `/admin/personalizacao` redirecionam para `/admin/cadastros`.

A aba **Personalização** (`EngravingRegistrationContent`, `repo:src/pages/tools/EngravingRegistrationPage.tsx:25-45`) tem as abas:
- Técnicas
- Preços
- Grupos
- Regras
- Por Produto
- Cadastro

O cadastro é guiado pelo `useEngravingWizard`.

Outras telas de cadastro:
- `/admin/embalagens`
- `/admin/descontinuados`
- `/admin/produtos-sem-foto`
- `/admin/video-variantes`
- `/admin/validade-precos`: validade dos preços
- `/admin/frete`
- `/admin/kit-templates` e `/admin/kit-templates/metricas`

### 3.4 Gravação: técnicas e preço [REAL]

**Como o preço da gravação é calculado (arquitetura v5.9)** (`repo:src/hooks/simulation/useGravacaoPriceV2.ts`):
1. Produto → local de gravação (`product_print_areas` / `print_area_techniques`, com 25.288 ligações).
2. Local de gravação → **tabela de preço oficial** (`tabela_preco_gravacao_oficial`, cerca de 90 tabelas, como `FIBER-PL-01` = Laser Fiber plano).
3. Tabela de preço → **faixas** por quantidade e dimensão (cerca de 950).
4. As faixas alimentam a RPC `fn_get_customization_price(p_area_id, …)`.
5. A RPC devolve: custo base, cores, setup, manuseio, aplicação, termo, forno, `markup_percent`, `preco_unitario_final`, `faturamento_minimo_gravacao` e `prazo_dias`.

**Catálogo de técnicas** (`ctx:docs/contexto/supabase/tables/public/tecnicas_gravacao.md`): `tecnicas_gravacao`, com código, nome, slug, ativo e ordem.
- Eram 16 técnicas-mãe, 11 ativas.
- Em 05/12/2026 entrou a 17ª, `JATO_AREIA`, **desligada** por falta de tabela de preço (`repo:supabase/migrations/20261205160000_tecnica_jato_areia_e_uvdig_papel.sql:12-14`).

**Campos-chave da tabela de preço** (`ctx:.../tabela_preco_gravacao_oficial.md`):
- `codigo_tabela`, `grupo_tecnica`
- `cobra_por_cor`, `max_cores`, desconto da 2ª, 3ª e 4ª+ cor
- `custo_setup`, `custo_manuseio`, `custo_aplicacao`, `custo_queima_forno`
- `cobra_por_area`, `cobra_por_pontos`, `usa_faixa_dimensional`
- `opcoes_modificadores` (materiais aplicáveis etc.)
- `markup_percent`, `preco_minimo_unitario`, `faturamento_minimo`
- `validade_inicio`/`validade_fim`, `tecnica_variante_id`

**Catálogo antigo em inglês**: `personalization_techniques` (cerca de 10 linhas), usado por mockups e embalagens e ligado ao novo por `personalization_technique_mappings`. Também existem `product_customization_prices` (cerca de 28,4 mil linhas) e a RPC `fn_get_product_customization_options`.

**Regras de negócio aprovadas pelo dono em 04–05/12/2026** (`~/projetos/_docs/Promo_Gifts_V4/analise-padronizacao-2026-12-03/01-REGRAS-DE-NEGOCIO.md`, `02-MODELOS-DE-GRAVACAO.md`, `12-PLANO-UNICO-DE-EXECUCAO.md`):
- **R8:** catálogo único com 16 (agora 17) técnicas-mãe e 43 variantes.
  - O cliente vê "técnica + variante" (R8a).
  - Nenhuma técnica sai do catálogo (R8b).
  - Há quantidade mínima por técnica, como Heat Transfer ≥ 5.000 un. (R8d). O campo **ainda não existe** no banco.
- **R9:** o modelo de gravação fica na **categoria**, e o material da parte gravada escolhe a variante.
  - Ajuste manual trava o produto.
  - Produto sem modelo entra na lista "gravação a configurar".
  - Hoje, no lugar da herança, `fn_apply_print_profiles` copia as técnicas do produto mais comum da categoria. As tabelas de variante e de modelo por categoria **não existem** [PLANEJADO].
- **R10:** preço de gravação, ainda **em aberto**.
  - Fatores por técnica vêm do cadastro Vision360 (`srv:04 - Dados/...` citado pelo doc; **pasta não aberta, por regra**).
  - Sem preço: Jato de areia e Serigrafia epóxi.
- **Modelo Squeeze | Garrafas:** APROVADO em 04/12/2026, com 257 produtos a mudar de categoria.
- O plano da BPMN de 2023 dá a fórmula de preço: **(VP + VG) × M** (preço do produto + preço da gravação, multiplicados pelo markup) (`srv:02 - Planos e Análises/Portal_Promo_Doc_BPMN.pdf`).

**Regras de produto (mesmo doc):**
- **R1:** código Promo próprio, como `CTP-0001-AZR`. O cliente vê só esse código. **Ainda não implantado**: o campo `sku_promo` hoje guarda o código do fornecedor [PLANEJADO].
- **R2:** mesmo produto em vários fornecedores. Ligação sugerida e confirmada por pessoa; o vendedor escolhe o fornecedor no orçamento [PLANEJADO].
- **R3:** campo editado à mão trava contra a atualização do fornecedor [PARCIAL].
- **R4:** nenhum produto sai do catálogo sozinho [PLANEJADO].
- **R5:** 6 modos de fornecimento, mas o banco aceita só 3, e todos os 7.994 ativos estão como "pronta entrega liso" [PARCIAL].

### 3.5 Carrinho do vendedor [REAL]

| Tela | Rota | O que faz |
|---|---|---|
| Carrinhos | `/carrinhos`, `/carrinhos/:cartId` | Vários carrinhos por vendedor (`seller_carts` com cerca de 90 linhas, `seller_cart_items`), com desfazer e restaurar em lote (`repo:src/pages/products/seller-carts/undoCopy.ts`, `bulkRestoreSummary.ts`). Ação: converter o carrinho em orçamento. |

### 3.6 Orçamento e proposta [REAL, quase sem uso em produção]

| Tela | Rota | O que faz e botões |
|---|---|---|
| Orçamentos (lista) | `/orcamentos`, `/orcamentos/lista` (QuotesListPage) | Lista com filtros por status e mapa de "visualizado" (`useQuoteViewedMap`). |
| Novo / editar orçamento | `/orcamentos/novo`, `/orcamentos/:id/editar` (QuoteBuilderPage) | Monta o orçamento: cliente (vindo do SINGU), itens, cor, tamanho, gravação por item (técnica, local, cores, área), embalagem, frete (CIF/FOB), desconto, **markup de negociação** (0–50%, nunca mostrado ao cliente), validade e templates. Tem salvamento automático (`useAutoSaveQuote`), trava de concorrência (`useQuoteConcurrencyGuard`) e **bloqueio de fechamento por preço defasado** (`repo:src/hooks/quotes/stale-price-guard.ts`). O número sai no formato `NNNNN/YY` (`repo:docs/QUOTE_NUMBERING.md`; trigger `generate_quote_number`). |
| Ver orçamento | `/orcamentos/:id` (QuoteViewPage) | Visualização e ações: **Baixar PDF** (gerado no navegador, `generateProposalPDFv2`); **WhatsApp** (abre `wa.me` com o texto da proposta, `repo:src/pages/quotes/quote-view/useQuoteViewData.ts:255-274`); **Copiar link de aprovação** (ver lacuna em §8); **Sincronizar com Promo Champions**; **Sincronizar com Bitrix**; **Sincronizar tudo**; histórico; versões; comentários. |
| Dashboard | `/orcamentos/dashboard` | Funil de orçamentos (`useQuoteFunnel`). |
| Kanban | `/orcamentos/kanban` | Colunas por status (ver §4). |
| Templates | `/orcamentos/templates` | Modelos de orçamento (`useQuoteTemplates`). |
| Aprovação de desconto | `/admin/aprovacoes-desconto/:id` (DiscountRequestDetailPage); fila em `/admin/usuarios?tab=discounts` | Supervisor ou acima aprova ou rejeita o pedido de desconto acima do limite (`useDiscountApproval`, `discount_approval_requests`). |
| Limites de desconto | `/admin/limites-desconto` (SellerDiscountLimitsAdminPage) | Alçada por vendedor (`seller_discount_limits`): `max_discount_percent` é o limite rígido; `approval_required_above` abre a aprovação. O padrão é 5% / 10% (`ctx:.../seller_discount_limits.md`). |

Outros recursos do orçamento:
- **Markup de negociação:** `negotiation_markup_percent` tem teto de 50%. É reaplicado nos preços que o cliente vê, mas o percentual nunca aparece (`repo:src/hooks/quotes/quoteMarkup.ts:1-24`).
- **Versões:** `quote_versions`, com `parent_quote_id`, `is_latest_version` e `version`.
- **Histórico:** `quote_history`, que registra `sync_started`, `sync_success` e `sync_error`.
- **Kits:** `/montar-kit`, `/meus-kits` e `/kit-builder` (legado); tabelas `custom_kits` e `kit_quote_requests` (registro de idempotência); edges `kit-ai-builder` e `kit-identity-suggest`.
- **Trava de qualidade do PDF (C7, v1.5; C7-A-08):** a esteira de testes do Gifts tem o `.github/workflows/pdf-quality.yml`, com testes visuais do PDF da proposta. Regra do plano 04 (GI-16): PR que aumenta erro de TypeScript ou de ESLint, ou que quebra esse teste, não entra. Estado registrado no plano (out/2026): TypeScript com 0 erro (PR #619), ESLint congelado em 7 avisos, RLS em 100% das tabelas, 5 travas de CI (fonte: `fontes/C7-A.md`).
- **Lembrete de follow-up:** a edge `quote-followup-reminders` roda pelo cron `17 9 * * *` e avisa o vendedor quando um orçamento `sent` ou `viewed` passa de 2 dias sem resposta. Tabela `follow_up_reminders`, com cerca de 150 linhas.

**Tabelas e campos-chave:**
- **`quotes`** (`ctx:docs/contexto/supabase/tables/public/quotes.md`):
  - identificação: `quote_number`, `seller_id`, `client_id`/`contact_id` (IDs do SINGU, **sem FK**), `status`, `stage`;
  - valores: `subtotal`, `discount_percent`/`discount_amount`, `negotiation_markup_percent`, `real_subtotal`, `real_discount_percent`, `shipping_type` (cif/fob/fob_pre), `shipping_cost`, `tax_amount`, `total`;
  - datas e envio: `valid_until`, `approval_token`, `viewed_at`, `view_count`, `sent_at`, `last_sent_at`, `approved_at`, `client_response`;
  - conversão e sincronização: `converted_to_order_id`, `converted_at`, `bitrix_deal_id`, `bitrix_quote_id`, `synced_to_bitrix`;
  - frete e prioridade: `freight_plan`, `show_freight_plan_to_client`, `freight_mix_mode` (misturar/separar), `priority` (low/normal/high/urgent);
  - desconto: `discount_approval_status`.
- **`quote_items`:** `product_id`, `product_sku`, `product_variant_id`, `color_name`/`color_hex`, `size_code`, `quantity`, `unit_price`, `discount_percentage`, `subtotal`, `has_personalization`, `personalization_config`, `personalization_cost`, `mockup_urls`, `artwork_urls`, `kit_group_id`, `selected_packaging_*`, `price_updated_at`, `price_confirmed_at`, `bitrix_product_id`.
- **`quote_item_personalizations`:** `technique_id`, `technique_name`, `colors_count`, `positions_count`, `area_cm2`, `width_cm`, `height_cm`, `location_code`, `location_name`, `setup_cost`, `unit_cost`, `total_cost`. Tem **0 linhas** em produção.

**Volume em produção** (`ctx:.../stats.md`, aproximado): `quotes` cerca de 4, `quote_items` cerca de 10, `quote_approval_tokens` 0, `discount_approval_requests` **NÃO VERIFICADO**.

### 3.7 Simuladores, frete e ferramentas de venda

| Tela | Rota | Status |
|---|---|---|
| Simulador (assistente) | `/simulador` (SimuladorWizard), `/simulacao`, `/simulador-precos` | [REAL]: usa `useGravacaoPriceV2` e `simulation-orchestrator` |
| Simulador de frete | `/simulador-frete` | [PARCIAL]: calcula volumes e caixas (`repo:src/lib/freight`). **Não cota transportadora.** O contrato de cotação Loggi existe só como documento (`repo:docs/frete/contrato-cotacao-loggi.md`, `repo:src/lib/freight/quoteContract.ts`) [PLANEJADO]. |
| Gerador de mockup | `/mockup-generator` (`/mockup` e `/gerador-mockup` redirecionam), `/mockups/historico` | [REAL] técnico, quase sem uso: `generated_mockups` tem 1 linha e `mockup_approval_links` 0. Edges `generate-mockup` (compositor determinístico) e `mockup-assistant` (assistente "Matheus", DeepSeek Flash). |
| Magic Up | `/magic-up` | [REAL]: módulo separado de IA para imagem publicitária (`magic-up-score`, `generate-ad-image`, `generate-ad-prompt`). Fronteira em `repo:docs/ADR_FRONTEIRA_MOCKUP_MAGICUP.md`. |
| Revista / catálogo digital | `/magazine`, `/magazine/:id`, `/magazine/:id/print`, `/magazine/print`, `/magazine/templates`; pública `/revista-publica/:token` | [REAL]: `magazines` tem cerca de 2,3 mil linhas; edges `magazine-public-view`, `magazine-public-react`, `magazine-reader-state-*`, `magazine-import-local`. |
| Promoflix | `/promoflix-playground` | [PARCIAL]: rota de teste |
| Dropbox | `/dropbox` | [PARCIAL]: lista arquivos (`dropbox-list`) |

### 3.8 Clientes, BI e inteligência

| Tela | Rota | Status |
|---|---|---|
| Clientes | `/clientes`, `/clientes/:id` | [REAL]: **somente leitura do SINGU** via `crm-db-bridge` (companies, contacts, endereços, redes sociais, e-mails, telefones, customers, suppliers, carriers; `repo:supabase/functions/crm-db-bridge/query-policy.ts:1`), com escopo por vendedor (`crm_seller_identity_links`). |
| Dashboard | `/dashboard` (CustomizableDashboard) | [REAL] |
| BI | `/ferramentas/bi`, `/ferramentas/bi/comparar`, `/ferramentas/cobertura` | [REAL]: `bi-copilot` |
| Inteligência comercial | `/inteligencia-comercial`, `/tendencias` | [REAL]: `market-intelligence-insights`, `trends-insights` |
| Desempenho de cliente | `/admin/client-performance` | [REAL] |
| Assistentes de IA | (componentes globais) | `expert-chat`, `ai-recommendations`, `semantic-search`, `voice-agent`, `elevenlabs-tts`, `elevenlabs-scribe-token`, `word-magic`, `generate-product-seo`, `analyze-logo-colors` |

### 3.9 Telas descontinuadas e redirecionamentos

- `/comissoes`: DeprecatedRoute "O módulo de Comissões foi descontinuado nesta plataforma."
- `/admin/comissoes` → `/admin/usuarios`
- `/admin/performance` e `/admin/performance-comercial` → `/ferramentas/bi`
- `/configuracoes` e `/perfil` → `/admin/usuarios`
- `/admin` → `/admin/usuarios`
- `/admin/aprovacoes-desconto` → `/admin/usuarios?tab=discounts`

Tabelas que sobram dessas telas:
- `sales_goals` (metas mensais, semanais e trimestrais): **0 linhas** [PARCIAL/sem uso].
- `orders`: 5 linhas, sem nenhuma tela de pedidos. `repo:src/services/orderService.ts` é código órfão; a tabela só é lida por BI e widgets.

Pela regra do dono, esse código não deve ser apagado. Ele fica como lacuna: se o papel passou ao Champions, é preciso decidir o destino (ver §8).

### 3.10 Administração, segurança e operação [REAL]

**Usuários e permissões:**
- `/admin/usuarios`, `/admin/usuarios/promover`
- `/admin/roles`, `/admin/role-permissoes`, `/admin/permissoes`, `/admin/rbac-rotas`
- `/admin/sessoes`, `/admin/login-attempts`
- `/admin/seguranca`, `/admin/seguranca-acesso`, `/admin/seguranca/chaves`, `/admin/seguranca/exemplos-challenge`, `/admin/seguranca/migracao-papeis`
- `/admin/rate-limit`, `/admin/rls-denials`
- `/admin/auditoria-propriedade`, `/admin/audit-suite`

**Integrações e operação:**
- `/admin/conexoes` e `/admin/conexoes/status`: credenciais de integração em `integration_credentials`/Vault, resolvidas por `resolveCredential`.
- `/admin/external-db`, `/admin/vinculos-vendedor-crm` (vendedor ↔ usuário do SINGU)
- `/admin/v4-callbacks`: reprocessa callbacks do Champions.
- `/admin/workflows`, `/admin/observabilidade`, `/admin/telemetria`, `/admin/infra-ops`, `/admin/status`, `/admin/ema-health`, `/admin/consumo-ia`, `/admin/prompts-ia`
- `/admin/cloudflare-images`, `/admin/storage-test`, `/admin/qa`, `/admin/qa/sidebar`, `/admin/design-tokens`, `/admin/temas`, `/admin/badges-inteligencia`

**Autenticação e páginas institucionais:**
- `/auth`, `/login`, `/auth/callback`, `/reset-password`, `/forgot-password-confirmation`
- `/privacidade`, `/termos`, `/unauthorized`
- `/external-db-test`, `/debug/images`

**APIs da Vercel:** `/api/health`, `/api/ready`, `/api/monitoring`, `/api/sitemap`.

### 3.11 Edge functions (112), uma linha cada

Fontes: `repo:supabase/functions/*`; `ctx:docs/contexto/codigo/edge-functions.json`.

**Orçamento e integração com o Champions, Bitrix e n8n:**
- `quote-sync-promo-champions`: envia o orçamento ao Champions (detalhe em §6). [REAL]
- `receive-crm-callback`: recebe os eventos de volta do Champions (approved, rejected, order_created, sent_to_client, expired). [REAL]
- `crm-callback-reprocess`: reprocessa callbacks pela tela `/admin/v4-callbacks`. [REAL]
- `crm-callback-alerts`: alerta de falha de callback no Sentry; **sem cron**. [PARCIAL]
- `sync-quote-bitrix`: envia o orçamento ao n8n → Bitrix24, com o link do PDF assinado por 7 dias. [REAL, legado]
- `quote-sync`: sync_quote, sync_all_pending e test_webhook. Lê o orçamento do banco externo e envia ao n8n e ao SalesPro (dormente). [PARCIAL]
- `bitrix-sync`: classificado como morto (`repo:docs/estado/11_INTEGRACOES.md`). [PARCIAL]
- `quote-followup-reminders`: lembrete diário de orçamento parado há mais de 2 dias. [REAL]
- `webhook-dispatcher`: despacha `outbound_webhooks`/`webhook_deliveries`; o cron `process-webhook-outbox` está **desativado**. [PARCIAL]
- `webhook-inbound`: entrada genérica de webhook, com "fio partido" (sem produtor conhecido). [PARCIAL]
- `product-webhook`: webhook de produto, produtor desconhecido. [PARCIAL]

**Clientes (SINGU) e cadastros auxiliares:**
- `crm-db-bridge`: lê clientes do SINGU, com escopo por vendedor e kill-switch `edge_crm_db_bridge`.
- `cnpj-lookup`: consulta CNPJ (CNPJá).
- `categories-api`, `materials-api`: APIs de categorias e materiais.
- `commemorative-dates`: datas comemorativas.

**Catálogo e imagens:**
- `asia-ingestion`: grava o catálogo da Asia no bronze.
- `xbz-image-uploader`: sobe imagens da XBZ.
- `image-proxy`: proxy de imagens.
- `hash-product-images`, `generate-blurhashes`, `backfill-image-dimensions`: tratamento de imagens.
- `semantic-search`, `visual-search`, `product-visual-search`: buscas.
- `intelligence-substitute-applied`: registra substituto aplicado.

**Watchers:**
- `collections-watcher`, `favorites-watcher`, `comparison-price-watcher`.

**IA e conteúdo:**
- `expert-chat`, `ai-recommendations`, `bi-copilot`, `comparison-ai-advisor`, `market-intelligence-insights`, `trends-insights`
- `generate-mockup`, `mockup-assistant`, `magic-up-score`, `generate-ad-image`, `generate-ad-prompt`, `generate-product-seo`, `word-magic`
- `kit-ai-builder`, `kit-identity-suggest`
- `voice-agent`, `elevenlabs-tts`, `elevenlabs-scribe-token`, `analyze-logo-colors`

**Revista:**
- `magazine-public-view`, `magazine-public-react`, `magazine-reader-state-read`, `magazine-reader-state-write`, `magazine-import-local`

**Notificações e e-mail:**
- `send-transactional-email` (Resend), `send-notification`, `send-digest`, `process-scheduled-reports`, `send-scheduled-reports`, `cleanup-notifications`, `cleanup-novelties`, `process-queue`

**MCP (acesso por agentes de IA):**
- `mcp-server`: expõe orçamentos e pedidos para clientes MCP.
- `mcp-query`.
- `mcp-keys-issue`, `mcp-keys-revoke`, `mcp-keys-rotate`, `mcp-keys-update`.

**Segurança e acesso:**
- `check-login` (Turnstile), `validate-access`, `verify-2fa-token`, `step-up-verify`, `verify-email`
- `manage-users`, `bulk-random-passwords`, `force-global-logout`, `block-ip-temporarily`, `anonymize-user`
- `secrets-manager`, `secure-upload` (VirusTotal)
- `detect-new-device`, `get-visitor-info`, `log-login-attempt`, `rate-limit-check`

**Diagnóstico e testes:**
- `health-check`, `ema-pipeline-health`, `full-op-diagnostics`
- `connection-tester`, `connections-auto-test`, `connections-health-check`, `connections-hub-audit`
- `audit-suite`, `cors-audit`, `ownership-audit`, `ownership-repair`
- `rls-audit`, `rls-integration-tests`, `rls-matrix-export`
- `load-test`, `tests`, `test-cart-concurrency`, `test-cart-limit`, `test-cart-rls`, `test-contract-orchestrator`, `test-inventory-orchestrator`
- `e2e-cleanup`, `github-credentials-test`, `migrate-helper`

**Banco externo legado e outros:**
- `external-db-bridge` (stub que responde 410), `external-db-inspect`, `sync-external-db`
- `dropbox-list`, `simulation-orchestrator`

---

## 4. Ciclo de vida e estados

### 4.1 Orçamento (`quotes.status`)

O CHECK `valid_quote_status` aceita 10 valores (`ctx:docs/contexto/supabase/tables/public/quotes.md`). Os rótulos de tela estão em `repo:src/lib/quote-status-config.ts`.

| Ordem | Status | Rótulo na tela | Quem ou o que move |
|---|---|---|---|
| 1 | `draft` | Rascunho | O vendedor cria no QuoteBuilder. |
| 2 | `pending_approval` | Aguardando Aprovação | Desconto acima da alçada (`discount_approval_requests`). Supervisor ou acima aprova. |
| 3 | `pending` | Pendente | Vendedor. |
| 4 | `sent` | Enviado | Vendedor clica em "Sincronizar com Promo Champions" (a edge grava `sent`, `sent_at` e `last_sent_at`) ou muda o status à mão. O trigger `set_quote_sent_at` grava a data. |
| 5 | `viewed` | Visualizado | Previsto para quando o cliente abre o link. Como **não existe link público** (§8), na prática não é disparado. **NÃO VERIFICADO** se algo grava `viewed_at` hoje. |
| 6 | `approved` | Aprovado | Vendedor, ou callback `approved` do Champions (ver o defeito em §6.2). |
| 7 | `converted` | Convertido em Pedido | Callback `order_created` do Champions, que grava `converted_to_order_id`. |
| — | `rejected` | Rejeitado | Vendedor, ou callback `rejected`. |
| — | `expired` | Expirado | Cron `daily-expire-quotes` (`30 3 * * *`) → `fn_expire_overdue_quotes`, ou callback `expired`. |
| — | `cancelled` | Cancelado | Vendedor. |

**Transições permitidas no front** (`repo:src/lib/quote-status-config.ts`, `QUOTE_VALID_TRANSITIONS`):
- `draft` → pending, pending_approval, sent, cancelled
- `pending_approval` → draft, pending, cancelled
- `pending` → draft, pending_approval, sent, expired, cancelled
- `sent` → approved, rejected, viewed, pending, expired, cancelled
- `viewed` → approved, rejected, pending, expired, cancelled
- `approved` → converted
- `rejected` → draft, sent, cancelled
- `expired` → draft, pending, sent, cancelled
- `converted` e `cancelled`: estados finais.

**Transições aceitas pelo banco para os eventos do Champions** (`fn_apply_crm_callback`, `ctx:docs/contexto/supabase/functions/public/fn_apply_crm_callback__871c8be4c18af68b.sql`):
- `sent_to_client`: grava `last_sent_at` e `sent_at` (COALESCE); o status não muda.
- `approved`: **só a partir de `draft`**; grava approved, `approved_at`, `client_response` e `approved_by_client_name`.
- `rejected`: a partir de `draft` ou `approved`; grava `client_feedback`.
- `order_created`: só a partir de `approved`; vira `converted` com `converted_to_order_id` e a nota "Pedido criado no CRM: <n>".
- `expired`: aceito em qualquer status, menos `converted`.

**Colunas do Kanban** (`repo:src/components/quotes/QuoteKanbanBoard.tsx:59`): draft, pending_approval, pending, sent, approved, rejected, expired. As colunas `viewed`, `converted` e `cancelled` não aparecem no kanban.

**Coluna paralela `stage`**, texto livre sem CHECK: elaboration, internal_approval, sent_to_client, negotiation, won, lost. **NÃO VERIFICADO** quem a preenche.

**Proteções no banco:**
- `fn_quotes_enforce_immutability`: orçamento `approved` ou `converted` não pode ter valores alterados.
- `fn_quotes_validate_discount`, `fn_quotes_calc_real_values`: validação de desconto e cálculo dos valores reais.
- `increment_quote_version`, `generate_quote_number`: versão e número.
- `notify_quote_status_change`: avisa o vendedor. Para `converted`, o aviso aponta para `/pedidos`, **rota que não existe no Gifts**.

### 4.2 Desconto (`discount_approval_requests.status` e `quotes.discount_approval_status`)

Valores: `pending` → `approved` / `rejected` / `expired`. Tem trava de concorrência por `version` e `quote_snapshot_hash` (`ctx:.../discount_approval_requests.md`).
- Quem pede: o vendedor, quando o desconto passa de `approval_required_above`.
- Quem decide: supervisor ou acima.

### 4.3 Pedido no Gifts (`orders`, resíduo sem tela)

- `status`: pending, confirmed, processing, shipped, delivered, cancelled
- `payment_status`: pending, partial, paid, refunded
- `fulfillment_status`: pending, processing, shipped, delivered

Tem 5 linhas e nenhuma tela. O pedido de verdade vive no Champions (ver o dossiê `Promo_Champions_V2.1.md`).

### 4.4 Entrega do webhook para o Champions (`webhook_dispatcher_log.delivery_status`)

Valores: `pending` → `delivered` / `failed` / `timeout` (`ctx:.../webhook_dispatcher_log.md`). Atenção: `delivered` quer dizer só que o `pg_net` aceitou o pedido (`response_body = 'pg_net_request_id=…'`), **não** que o Champions respondeu 200 (`fn_notify_champions_on_quote_status`, `ctx:docs/contexto/supabase/functions/public/fn_notify_champions_on_quote_status__*.sql`, bloco do `UPDATE ... delivery_status = 'delivered'`).

### 4.5 Gravação (governança do cadastro)

Os modelos de gravação por categoria passam por RASCUNHO → APROVADO, com aprovação do dono (`02-MODELOS-DE-GRAVACAO.md`). As técnicas podem estar ligadas ou desligadas (`tecnicas_gravacao.ativo`).

---

## 5. Perfis e papéis

- **`app_role`** (enum): dev, supervisor, admin, manager, agente, coordenador, vendedor. A hierarquia está em `repo:src/lib/auth/auth-utils.ts:28`.
- **`profiles.role`**: CHECK legado com admin, manager, sales e seller (`ctx:.../profiles.md`). Convive com o `app_role`.

**Matriz de acesso às edges:** `repo:docs/RBAC_MATRIX.md`. As rotas de admin são protegidas pela tabela de RBAC por rota (`/admin/rbac-rotas`).

Na prática:

| Papel | Pode |
|---|---|
| vendedor / agente | Catálogo, carrinho, orçamento próprio (a edge `quote-sync-promo-champions` devolve **403** se o orçamento não é do vendedor: `index.ts:100`), clientes do SINGU no escopo dele, mockup e simuladores. |
| coordenador / supervisor / manager | Aprovar pedidos de desconto (`useDiscountApproval`) e ver BI. Os papéis exatos aceitos pela função `can_approve_discount` são **NÃO VERIFICADOS**. |
| admin / dev | Cadastros, gravação, fornecedores, conexões, segurança, usuários, limites de desconto, reprocessar callbacks e telas de QA. |

---

## 6. Integrações

### 6.1 Saída: Gifts → Promo Champions (envio do orçamento) [REAL]

Existem **dois canais independentes**:

**Canal A: botão do vendedor.**
1. Na tela `/orcamentos/:id`, o vendedor clica em "Sincronizar com Promo Champions".
2. O front chama `syncQuoteToPromoChampions` (`repo:src/pages/quotes/quote-view/QuotePromoChampionsSync.ts:45`), a partir de `handleSyncPromoChampions` (`useQuoteViewData.ts:300`).
3. "Sincronizar tudo" (`useQuoteViewData.ts:318-355`) dispara **Bitrix e Champions em paralelo** (`Promise.allSettled`).
4. A edge `quote-sync-promo-champions` (`repo:supabase/functions/quote-sync-promo-champions/index.ts`):
   - valida o JWT do vendedor e se o orçamento é dele (`:100`, responde 403 se não for);
   - aplica o limite de 10 sincronizações por hora por vendedor×orçamento (`request_rate_limits`, `:110-153`);
   - grava `status='sent'`, `sent_at` e `last_sent_at`;
   - monta `correlation_key = quote:<id>:sent:<updated_at>` (`:200`);
   - assina o corpo com HMAC SHA-256 usando o segredo `PROMO_CHAMPIONS_WEBHOOK_SECRET`, lido por `resolveCredential` (`:61`);
   - faz POST para `https://rapjswienfhkobhlamxb.supabase.co/functions/v1/receive-quote-sync` (`:16`) com o cabeçalho `x-webhook-event: quote.sent` (`:237`).
5. O payload leva só o cabeçalho do orçamento: `quote_id`, `quote_number`, `status`, `client_id`, `client_name`, `total`, `updated_at`, `seller_email` (`:26`, `:205-217`). **Não vão os itens, a gravação, as cores nem os arquivos.**

**Canal B: trigger do banco, automático.**
- O trigger `trg_quotes_notify_champions` → `fn_notify_champions_on_quote_status` (v8) dispara em **toda mudança de status**.
- Envia o evento `quote.<status>` por `net.http_post` para a URL guardada no Vault (`CHAMPIONS_RECEIVE_QUOTE_SYNC_URL`), assinado com o segredo `WEBHOOK_DISPATCHER_SECRET`.
- Payload: `quote_id`, `quote_number`, `status`, `old_status`, `seller_id`, `client_id`, `client_name`, `total`, `event_at`.
- Cada envio fica registrado em `webhook_dispatcher_log` (`ctx:docs/contexto/supabase/functions/public/fn_notify_champions_on_quote_status__*.sql`; tabela criada em 10/07/2026, segundo `ctx:.../webhook_dispatcher_log.md`).
- **NÃO VERIFICADO:** se o receptor do Champions aceita os eventos além de `quote.sent` e se o segredo do Vault é o mesmo que o Champions espera. Ver o dossiê do Champions.

**Destino desatualizado (achado cruzado com o dossiê do Champions).**
- O banco oficial do Champions hoje é `usyxfpqlsspldubptrdl` (`~/projetos/Promo_Champions_V2.1/AGENTS.md:74`).
- O projeto `rapjswienfhkobhlamxb`, chumbado no canal A (`quote-sync-promo-champions/index.ts:16`), **não é mais o banco do Champions**.
- Logo, o botão envia para o banco antigo. **NÃO VERIFICADO** para onde aponta a URL do canal B, que está no Vault.

**O que acontece lá (lado Champions, ver `Promo_Champions_V2.1.md` §6).**
- O `receive-quote-sync` grava o evento só no espelho `quotes_inbound`, visível apenas ao admin.
- O espelho **não cria cotação, venda nem pedido** para o vendedor.
- A porta que cria a venda (`receive-quote-webhook`) nunca foi chamada pelo Gifts.

**Contrato do lado do Champions** (artefatos guardados no Gifts): `repo:docs/promo-champions/README.md`.
- O Champions guarda em `quotes_inbound`, `webhook_inbound_dedupe` e `webhook_inbound_log`.
- Lá o segredo se chama `PROMOGIFTS_WEBHOOK_SECRET`.
- Respostas: 200 / 400 / 401 / 500.

### 6.2 Entrada: Champions → Gifts (retorno de status) [REAL com provável defeito]

A edge `receive-crm-callback` (`repo:supabase/functions/receive-crm-callback/index.ts`):
- autentica pelo cabeçalho `x-api-key` = `CRM_CALLBACK_API_KEY`, com comparação timing-safe (`:10`, `:122`);
- limita a 300 requisições por minuto (`:33-37`);
- aceita só os eventos `ALLOWED_EVENT_TYPES` = approved, rejected, order_created, sent_to_client, expired (`:54`);
- recebe no corpo `external_quote_id` (o UUID do orçamento no Gifts), `crm_quote_id`, `event_type`, `occurred_at` e `payload` {order_id, order_number, rejection_reason, approved_by, total_value};
- é idempotente via `crm_callback_events` (cerca de 110 linhas);
- aplica a mudança pela RPC `fn_apply_crm_callback`.

**Provável defeito.** `fn_apply_crm_callback` só aceita `approved` quando o orçamento está em `draft`. Mas o envio ao Champions (canal A) já grava `sent`. Resultado provável:
- a aprovação vinda do Champions é recusada com `invalid_transition: sent->approved`;
- por isso, `order_created`, que exige `approved`, também é recusado.

**NÃO VERIFICADO em produção:** não foram lidos os logs nem `crm_callback_events.result`. Também não se sabe se o Champions chega a chamar essa edge; ver o dossiê do Champions.

O reprocessamento manual fica em `/admin/v4-callbacks` (`crm-callback-reprocess`). O alerta (`crm-callback-alerts`) **não tem cron**.

**Conflito de nome.** O plano do acervo cita a edge `notify-v4-quote-status` como o canal de volta (`claude-planos-04-Promo_Gifts_V4.md` §0). No Gifts, quem recebe é `receive-crm-callback`. **NÃO VERIFICADO** qual nome a edge tem do lado do Champions.

### 6.3 Saída: Gifts → Bitrix24 via n8n [REAL, legado a desligar]

- `sync-quote-bitrix` faz POST para `N8N_QUOTE_WEBHOOK_URL` (`repo:supabase/functions/sync-quote-bitrix/index.ts:82`). Leva o link do PDF da proposta, assinado por 7 dias no bucket `art-files` (`repo:src/pages/quotes/quote-view/QuoteBitrixSync.ts:140-166`). O n8n cria o negócio no Bitrix24.
- `quote-sync` também envia ao n8n e ao SalesPro (`SALESPRO_WEBHOOK_URL`, dormente) (`repo:supabase/functions/quote-sync/index.ts:132`).
- Isso **conflita com a aposentadoria do Bitrix24**. O plano GI §4 manda desligar por feature flag junto com a GI-18.

### 6.4 Entrada: SINGU → Gifts (clientes) [REAL, somente leitura]

- `crm-db-bridge` lê o projeto `pgxfvjmuubtbowutlide` (SINGU V2): companies, contacts, company_addresses, company_social_media, contact_emails, contact_phones, customers, suppliers, carriers (`repo:supabase/functions/crm-db-bridge/query-policy.ts:1`).
- O escopo por vendedor usa `crm_seller_identity_links` (auth do Gifts → `public.users.id` do SINGU; `link_source` = email_bootstrap ou manual).
- O orçamento guarda `client_id` e `contact_id` **sem chave estrangeira**.
- O Gifts **não escreve** no SINGU.

### 6.5 Entrada: fornecedores (catálogo) [REAL via n8n + SQL; Asia PARCIAL; Spot com estoque parado]

Ver §3.2. Entram XBZ (API e site), Spot/Stricker (webservice XML), Só Marcas (site com login, via Jina) e Asia Import (edge `asia-ingestion`). Tudo pousa no bronze e é promovido por cron. O plano GI-23 quer trazer os 13 fluxos n8n de catálogo para dentro do app [PLANEJADO]. O plano GI-22 registra o n8n "XBZ - GESTÃO DE PRODUTOS" falhando diariamente (registro de 11/2026; **NÃO VERIFICADO hoje**).

### 6.6 Integrações que **não existem** no Gifts (verificado por busca no código)

Uma busca por zapp, evolution, singu, promo lux, supply, estoki, fast, promo_design e finance em `src/` e `supabase/functions/` só achou nomes de tema visual (`src/lib/theme-presets.ts`) e palavras parecidas como "singular". Não há nenhuma chamada a esses sistemas. Em detalhe:

| Sistema / serviço | Situação | Evidência |
|---|---|---|
| Zapp Web V2 / Evolution (WhatsApp) | **Não existe**. Só há o link `wa.me` com o texto da proposta. | `useQuoteViewData.ts:255-274`; `QuoteActionHandlers.ts:48-60` |
| E-mail ao cliente com a proposta | **Não existe**. `send-transactional-email` (Resend) é usado para e-mails do sistema (login, relatórios); **NÃO VERIFICADO** se algum fluxo manda proposta. | `repo:supabase/functions/send-transactional-email` |
| Promo Design (pedido de layout e OS) | **Não existe** [PLANEJADO GI-11..14] | `repo:docs/ADR_FRONTEIRA_MOCKUP_MAGICUP.md`; plano GI |
| Promo Supply (fornecedor por SKU, ficha de gravação) | **Não existe** [PLANEJADO GI-03, GI-04, GI-27] | plano GI |
| Promo Finance, Estoki, Fast Gravações | **Não existe** | busca no código |
| Loggi (cotação de frete) | Só o contrato em doc [PLANEJADO] | `repo:docs/frete/contrato-cotacao-loggi.md`; `repo:src/lib/freight/quoteContract.ts` |
| Lalamove, Melhor Envio, Rodonaves | **Não existe** | busca no código |
| Promo Lux | **Não existe** | busca no código |
| Bling / NF / bancos | **Não existe** (fora do papel) | — |

### 6.7 Serviços externos que existem

| Serviço | Uso | Status |
|---|---|---|
| CNPJá | `cnpj-lookup` | [REAL] |
| Resend | `send-transactional-email` | [REAL] |
| Cloudflare (Turnstile, Images) | `check-login`, `/admin/cloudflare-images` | [REAL] |
| VirusTotal | `secure-upload` | [REAL] |
| ElevenLabs | `elevenlabs-tts`, `elevenlabs-scribe-token`, `voice-agent` | [REAL] |
| DeepSeek / provedores de IA | `mockup-assistant` (DeepSeek Flash), outras edges de IA | [REAL]; provedor por edge **NÃO VERIFICADO** |
| Jina | leitura de site da Só Marcas | [REAL] (README de fornecedores) |
| Sentry | `crm-callback-alerts`, front | [PARCIAL] |
| Dropbox | `dropbox-list` | [PARCIAL] |
| MCP (agentes) | `mcp-server` expõe orçamentos e pedidos | [REAL] técnico |

---

## 7. Linha do tempo no processo da empresa

Entrada no fluxo pedido-a-entrega: **etapa 1, Orçamento/Cotação**, segundo a BPMN de 25/10/2023 (`srv:02 - Planos e Análises/Portal_Promo_Doc_BPMN.pdf`) e a arquitetura aprovada.

1. **Antes do orçamento (contínuo), pelo time de Produtos/Compras e pelas rotinas automáticas.**
   - O catálogo é atualizado por n8n + cron (estoque XBZ e Só Marcas a cada cerca de 15 min, Spot pelo n8n, Asia por cron).
   - O time corrige cadastro, categorias e gravação em `/admin/cadastros`.
   - O dono aprova os modelos de gravação por categoria (R9).
2. **Gatilho de entrada:** o cliente pede orçamento. Hoje o pedido chega ao vendedor por WhatsApp ou e-mail, no Zapp ou no Champions; o Gifts não recebe esse pedido. O site público `Promo_Brindes_V1` lê o catálogo do Gifts (plano GI-17), mas o formulário de orçamento dele **não entra no Gifts** (**NÃO VERIFICADO**; ver o dossiê do Promo Brindes V1).
3. **Vendedor (Comercial), dentro do Gifts:**
   1. busca o produto (catálogo, filtros, foto, match) e confere o estoque somado dos fornecedores;
   2. escolhe cor, técnica, local e número de cores da gravação, e simula o preço (VP + VG) × M;
   3. põe no carrinho e converte o carrinho em orçamento;
   4. escolhe o cliente (vindo do SINGU), o frete CIF/FOB, o desconto e o markup de negociação;
   5. se o desconto passa da alçada, o orçamento vai para `pending_approval` e o supervisor decide;
   6. gera o mockup, que é rascunho, e o PDF da proposta.
4. **Gatilho de saída:** o vendedor clica em "Sincronizar com Promo Champions". O orçamento vira `sent` e o cabeçalho segue ao Champions; o trigger avisa a cada mudança de status. Opcionalmente, o vendedor abre o WhatsApp (`wa.me`) com o texto e anexa o PDF à mão.
5. **Depois (fora do Gifts):** o Champions envia ao cliente, faz o follow-up, recebe a aprovação, passa pela análise de crédito e cria o pedido. O Gifts deveria receber de volta `approved`, `order_created` etc. (§6.2, com o provável defeito) e, ao converter, avisar o vendedor apontando para `/pedidos`, uma rota que não existe.
6. **O Gifts não participa** de OS, compra, gravação, logística, faturamento nem pós-venda. Pelo plano D34, porém, Supply, Design e Fast deveriam **consumir o cadastro de produto e de gravação do Gifts** por API assinada (`produto.*`, `gravacao.*`). Isso ainda não existe.

---

## 8. Planejado e não feito, e lacunas

**Lacunas no fluxo orçamento → pedido:**
0. **O envio ao Champions está ligado ao banco errado e não chega ao vendedor.**
   - O canal A tem chumbado o projeto antigo `rapjswienfhkobhlamxb`; o atual é `usyxfpqlsspldubptrdl`.
   - Mesmo no banco certo, o evento só vira linha no espelho `quotes_inbound`.
   - Hoje, portanto, a ponte Gifts → Champions **não entrega um orçamento utilizável** (evidência no dossiê do Champions).
1. **Payload pobre para o Champions** [PLANEJADO GI-01, 02, 05, 06].
   - Hoje vão só o cabeçalho e o total.
   - Faltam os itens, a técnica, o local, as cores e o tamanho da gravação, o grupo de produção (liso ou fabricado), a tiragem de segurança (+2%), o NCM (GI-26) e os arquivos.
   - Sem isso, o Supply e o Design não recebem o que precisam vindo do orçamento.
2. **Provável bloqueio na volta:** `approved` só é aceito a partir de `draft`, mas o envio grava `sent` (§6.2). A conversão `order_created` fica bloqueada em cadeia. **NÃO VERIFICADO em produção.**
3. **Dois canais de envio ao Champions**, o botão (só `quote.sent`, segredo A) e o trigger (`quote.<status>`, segredo B, URL no Vault), com risco de duplicidade ou de rejeição. Além disso, o log do trigger marca `delivered` sem confirmar a resposta HTTP.
4. **Link de aprovação do cliente não existe.**
   - "Copiar link de aprovação" gera `${origin}/orcamentos/${id}`, uma rota interna que exige login.
   - A tabela `quote_approval_tokens`, com assinatura eletrônica MP 2.200-2, tem 0 linhas e não tem rota pública.
   - Pela arquitetura, quem aprova é o Champions, então a tabela pode ser resíduo; **decisão pendente**.
5. **Envio ao cliente pelo Zapp e follow-up**: pelo plano, cabem ao Champions (GI-18, GI-19). O Gifts ainda tem o lembrete `quote-followup-reminders` próprio, que pelo plano será reduzido ou desligado quando a cadência 4h/24h/48h estiver no Champions (D3).
6. **Bitrix ainda ligado**: `sync-quote-bitrix`, `quote-sync` e o botão "Sincronizar tudo" (Bitrix + Champions). O plano é desligar por flag (GI §4).
7. **Notificação de conversão aponta para `/pedidos`**, rota que não existe no Gifts. Deveria levar ao pedido no Champions.
8. **Restos de pedido, comissão e metas** no Gifts (`orders`, `sales_goals`, `orderService.ts`): o papel agora é do Champions. É preciso decidir se ficam como espelho de leitura ou saem; não apagar sem decisão.

**Lacunas no catálogo e na gravação:**
9. **Código de produto Promo (R1)**, **mesmo produto em vários fornecedores (R2)**, **travas de edição manual (R3)**, **"nada sai do catálogo" (R4)** e **6 modos de fornecimento (R5)**: decididos em 04/12/2026, ainda não implementados. Plano em `12-PLANO-UNICO-DE-EXECUCAO.md`.
10. **Modelo de gravação por categoria (R9)**, **variantes de técnica (43)** e **quantidade mínima por técnica (R8d)**: sem tabelas no banco. Hoje `fn_apply_print_profiles` copia técnicas do produto mais comum da categoria.
11. **Preço de gravação (R10) em aberto**: Jato de areia, Serigrafia epóxi, Bordado, Emborrachado e Heat Transfer sem cálculo; decalque sem o fator do tamanho da gravação.
12. **Spot sem atualização desde 22/06/2026** (R4c) e dependência do n8n fora do repo para Spot, XBZ e Só Marcas. A migração para jobs do app é o plano GI-23.
13. **Ficha técnica das técnicas** (área máxima, prazo, restrições por material), exposta para Design, Fast e Supply (GI-04, GI-27): não existe.

**Lacunas com o Design e o frete:**
14. **Pedido de layout ao Promo Design** (GI-11), status de mockup por item (GI-12), pedido de correção (GI-13), status do orçamento seguindo a etapa da arte (GI-14): nada existe. O mockup é interno, e o link público de aprovação de mockup é "futuro" (`repo:docs/MOCKUP_DECISOES_2026-10-08.md`).
15. **Cotação de frete por transportadora**: só o contrato da Loggi em doc; nenhuma chamada a Loggi, Lalamove ou Melhor Envio.

**Regras comerciais pendentes:**
16. Validade de 7 dias (GI-28), desconto acima de 15% travando o orçamento (GI-29; o padrão atual de alçada é 5%/10%), modo fiscal obrigatório (GI-30), peça piloto (GI-31) e condição de pagamento padrão do Finance (GI-32): [PLANEJADO]. **NÃO VERIFICADO** se a validade padrão de hoje é 7 dias.

**Conflitos de documentação** (não são regra):
- `regras/manual/regras.md` (branch contexto) cita status inexistentes (submitted, reviewing), descreve o "PromoChampions" como "programa de fidelidade" e dá descontos de 15%/30%. Tudo isso diverge do código.
- `docs/estado/11_INTEGRACOES.md` diz que não há API de fornecedor, o que está desatualizado.

**Segurança (do plano):** a GI-24 registrava uma chave service_role deste projeto guardada em variável do n8n, com pedido de rotação. **NÃO VERIFICADO** se já foi trocada.

---

## 9. Equivalente no Bitrix24

Fontes: `claude-planos-04-Promo_Gifts_V4.md` §1–§4 e §12; o plano cita a auditoria SPA a SPA, `24-Auditoria_Bitrix_SPA_a_SPA.md`.

| Bitrix24 (hoje) | No Gifts V4 |
|---|---|
| Negócio + itens do **funil de Orçamentos**, com os robôs 486, 498, 1506 e 1714 (número, PDF, lembrete) e o n8n "Orçamento Comercial", "Criar SPA Orçamento Comercial" e "Proposta Comercial PDF" | QuoteBuilder, número `NNNNN/YY`, PDF no navegador, lembrete de follow-up. O Gifts **ainda escreve no Bitrix** via `sync-quote-bitrix`. |
| **SPA 2018 Cotações \| Comercial**: fornecedor principal e secundários, tiragem +2%, valor unitário × total, técnica, local, cores e tamanho da gravação | Cotação e orçamento do Gifts. Tiragem e fornecedores por SKU estão [PLANEJADOS] (GI-03, GI-06, GI-34). |
| **SPA 1958** (ficha das 18 técnicas de gravação) e **SPA 2034** (cotação de gravação comercial) | `tecnicas_gravacao` + `tabela_preco_gravacao_oficial` + faixas. Ficha técnica completa [PLANEJADA] (GI-04, GI-08). |
| **SPA 2284** (status de mockup por item) e robô 522 (cria cartão em Artes \| Criação) | Não existe ponte com o Design [PLANEJADO GI-11..14]. |
| n8n "Classificar Grupo Produto - SPA ITEM NEGOCIO" (grupo de produção) | Campo de grupo e modo de fornecimento [PARCIAL]: 3 dos 6 modos (R5). |
| **SPA 1466 Produtos** (vazio) | Não migrar; o mestre de produtos é o Gifts (D34). |
| n8n "GIFTS-STORE → Bitrix24 \| Orçamento + Gravação" (webhook sem autenticação) | A desligar; o pedido da loja vai para o Champions via SINGU [PLANEJADO GI-17]. |

---

## 10. Fontes consultadas

**Repositório** `~/projetos/Promo_Gifts_V4` (main `801aba11a`, 2026-12-06):

*Documentos:*
- `AGENTS.md`, `STATUS.md`, `README.md`, `vercel.json`, `api/sitemap.ts`, `api/monitoring.ts`
- `docs/suppliers/README.md`, `docs/estado/11_INTEGRACOES.md`, `docs/QUOTE_NUMBERING.md`, `docs/RBAC_MATRIX.md`
- `docs/MOCKUP_DECISOES_2026-10-08.md`, `docs/ADR_FRONTEIRA_MOCKUP_MAGICUP.md`, `docs/frete/contrato-cotacao-loggi.md`, `docs/promo-champions/README.md`

*Front:*
- `src/routes/client-routes.tsx`, `admin-routes.tsx`, `tools-routes.tsx`
- `src/pages/admin/AdminCadastrosPage.tsx`, `src/pages/tools/EngravingRegistrationPage.tsx`
- `src/pages/quotes/quote-view/QuotePromoChampionsSync.ts`, `useQuoteViewData.ts`, `QuoteActionHandlers.ts`, `QuoteBitrixSync.ts`
- `src/hooks/quotes/*` (quoteMarkup, stale-price-guard, useSellerDiscountLimits, useDiscountApproval, useQuoteViewedMap …)
- `src/hooks/simulation/useGravacaoPriceV2.ts`, `src/lib/quote-status-config.ts`, `src/components/quotes/QuoteKanbanBoard.tsx`
- `src/lib/auth/auth-utils.ts`, `src/lib/freight/*`, `src/services/orderService.ts`

*Edges e migrations:*
- `supabase/functions/` (112 pastas), em especial `quote-sync-promo-champions`, `receive-crm-callback`, `sync-quote-bitrix`, `quote-sync`, `crm-db-bridge`
- `supabase/migrations/20261205160000_tecnica_jato_areia_e_uvdig_papel.sql`

**Branch `origin/contexto`:**
- `docs/contexto/00-INDEX.md`
- `codigo/rotas.json` e `codigo/edge-functions.json` (cópias em `~/projetos/_tmp/claude/manual/ps/gifts/`)
- `supabase/stats.md`, `supabase/cron.md`
- `supabase/tables/public/{quotes, quote_items, quote_item_personalizations, orders, tabela_preco_gravacao_oficial, tecnicas_gravacao, suppliers, crm_seller_identity_links, outbound_webhooks, webhook_dispatcher_log, follow_up_reminders, sales_goals, discount_approval_requests, seller_discount_limits, kit_quote_requests, quote_approval_tokens}.md`
- `supabase/functions/public/fn_apply_crm_callback__*.sql`, `fn_notify_champions_on_quote_status__*.sql`
- `regras/07-REGRAS-DE-NEGOCIO.md`, `regras/10-ACESSO-E-SEGURANCA.md`, `regras/manual/regras.md`

**Docs do dono** `~/projetos/_docs/Promo_Gifts_V4/`:
- `MAPA-INTEGRACAO.md`
- `analise-padronizacao-2026-12-03/` (`00`, `01-REGRAS-DE-NEGOCIO.md`, `02-MODELOS-DE-GRAVACAO.md`, `12-PLANO-UNICO-DE-EXECUCAO.md`, `13-O-QUE-FOI-DEFINIDO.md`)

**Acervo de IA:**
- `~/Acervo-IA/sistemas/promo-gifts/LEIAME.md`
- `~/Acervo-IA/memorias-claude/Ti01/areas/ecossistema-sistemas.md`
- `~/Acervo-IA/memorias-claude/Adm01/areas/singu-v2.md`
- `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/claude-planos-04-Promo_Gifts_V4.md`
- Busca `buscar "Champions" --tema promo-gifts` e `buscar "receive-quote-sync"`: conversas de 06/07 e 09/07/2026 sobre a integração Gifts↔Champions e revisões de PR do Champions #538 e #678.

**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Gifts\` (listagem em `~/projetos/_tmp/claude/manual/ps/gifts-ls.out`; cópias em `~/projetos/_tmp/claude/manual/ps/copias/gifts/`):
- `01 - Ideias e Requisitos` (gravação por categoria, badges, funcionalidades, datas comemorativas)
- `02 - Planos e Análises` (`ARQUITETURA_PROMO_BRINDES_v1.md`, que contém credenciais e não foi copiado; `DOCUMENTACAO_SISTEMA.md`; `Portal_Promo_Doc_BPMN.pdf`; tarefas de APIs dos fornecedores)
- `03 - APIs e Integrações`, `90 - Código - Versões Antigas`
- `Produtos`: cerca de 9.398 itens, histórico de 2014 a 2025, como codificação, catálogos, comparativos de fornecedores, NCM e fotos.
- `04 - Dados` e `_Credenciais` **não foram abertos**.

---

## Apêndice A — Todas as rotas declaradas (129)

Fonte: `ctx:docs/contexto/codigo/rotas.json`. As APIs `/api/*` da Vercel e os harnesses de teste `/__test/*` e `/__visual/*` não entram nesta lista. "→" indica redirecionamento.

| Rota | Componente | Arquivo | Redireciona |
|---|---|---|---|
| `/` | Index | src/pages/Index.tsx |  |
| `/*` | NotFound | src/pages/NotFound.tsx |  |
| `/admin` | (redirecionamento) | - | → /admin/usuarios |
| `/admin/aprovacoes-desconto` | (redirecionamento) | - | → /admin/usuarios?tab=discounts |
| `/admin/aprovacoes-desconto/:id` | DiscountRequestDetailPage | src/pages/admin/DiscountRequestDetailPage.tsx |  |
| `/admin/audit-suite` | AuditSuitePage | src/components/audit/AuditReport.tsx |  |
| `/admin/auditoria-propriedade` | OwnershipAuditAdminPage | src/pages/admin/OwnershipAuditAdminPage.tsx |  |
| `/admin/badges-inteligencia` | IntelligenceBadgeSettingsPage | src/pages/admin/IntelligenceBadgeSettingsPage.tsx |  |
| `/admin/cadastros` | AdminCadastrosPage | src/pages/admin/AdminCadastrosPage.tsx |  |
| `/admin/cadastros/produto/:id` | AdminProductFormPage | src/pages/admin/AdminProductFormPage.tsx |  |
| `/admin/client-performance` | AdminClientPerformancePage | src/pages/admin/AdminClientPerformancePage.tsx |  |
| `/admin/cloudflare-images` | AdminCloudflareImagesPage | src/pages/admin/AdminCloudflareImagesPage.tsx |  |
| `/admin/comissoes` | DeprecatedRoute | src/components/layout/DeprecatedRoute.tsx |  |
| `/admin/conexoes` | AdminConexoesPage | src/pages/admin/AdminConexoesPage.tsx |  |
| `/admin/conexoes/status` | AdminConexoesStatusPage | src/pages/admin/AdminConexoesStatusPage.tsx |  |
| `/admin/consumo-ia` | AdminAiUsagePage | src/pages/admin/AdminAiUsagePage.tsx |  |
| `/admin/descontinuados` | AdminDescontinuadosPage | src/pages/admin/AdminDescontinuadosPage.tsx |  |
| `/admin/design-tokens` | AdminDesignTokensPage | src/pages/admin/AdminDesignTokensPage.tsx |  |
| `/admin/ema-health` | EmaHealthPage | src/pages/admin/EmaHealthPage.tsx |  |
| `/admin/embalagens` | AdminEmbalagensPage | src/pages/admin/AdminEmbalagensPage.tsx |  |
| `/admin/external-db` | AdminExternalDbPage | src/pages/admin/AdminExternalDbPage.tsx |  |
| `/admin/frete` | AdminFreteSettingsPage | src/pages/admin/AdminFreteSettingsPage.tsx |  |
| `/admin/infra-ops` | AdminInfraOpsPage | src/pages/admin/AdminInfraOpsPage.tsx |  |
| `/admin/kit-templates` | KitTemplatesAdminPage | src/pages/admin/KitTemplatesAdminPage.tsx |  |
| `/admin/kit-templates/metricas` | KitTemplatesMetricsPage | src/pages/admin/KitTemplatesMetricsPage.tsx |  |
| `/admin/limites-desconto` | SellerDiscountLimitsAdminPage | src/pages/admin/SellerDiscountLimitsAdminPage.tsx |  |
| `/admin/login-attempts` | AdminLoginAttemptsPage | src/pages/admin/AdminLoginAttemptsPage.tsx |  |
| `/admin/observabilidade` | ObservabilityDashboardPage | src/pages/admin/ObservabilityDashboard.tsx |  |
| `/admin/performance` | DeprecatedRoute | src/components/layout/DeprecatedRoute.tsx |  |
| `/admin/performance-comercial` | DeprecatedRoute | src/components/layout/DeprecatedRoute.tsx |  |
| `/admin/permissoes` | PermissionsPage | src/pages/admin/PermissionsPage.tsx |  |
| `/admin/personalizacao` | (redirecionamento) | - | → /admin/cadastros |
| `/admin/produtos-sem-foto` | AdminProdutosSemFotoPage | src/pages/admin/AdminProdutosSemFotoPage.tsx |  |
| `/admin/prompts-ia` | AdminPromptsIAPage | src/pages/admin/AdminPromptsIAPage.tsx |  |
| `/admin/qa` | QAPage | src/pages/QAPage.tsx |  |
| `/admin/qa/sidebar` | SidebarQAPage | src/pages/SidebarQAPage.tsx |  |
| `/admin/rate-limit` | RateLimitDashboard | src/pages/system/RateLimitDashboardPage.tsx |  |
| `/admin/rbac-rotas` | AdminRbacRoutesPage | src/pages/admin/AdminRbacRoutesPage.tsx |  |
| `/admin/rls-denials` | RlsDenialsAdminPage | src/pages/admin/RlsDenialsAdminPage.tsx |  |
| `/admin/role-permissoes` | RolePermissionsPage | src/pages/admin/RolePermissionsPage.tsx |  |
| `/admin/roles` | RolesPage | src/pages/admin/RolesPage.tsx |  |
| `/admin/seguranca` | AdminSegurancaPage | src/pages/admin/AdminSegurancaPage.tsx |  |
| `/admin/seguranca-acesso` | AdminSegurancaAcessoPage | src/pages/admin/AdminSegurancaAcessoPage.tsx |  |
| `/admin/seguranca/chaves` | AdminSegurancaChavesPage | src/pages/admin/AdminSegurancaChavesPage.tsx |  |
| `/admin/seguranca/exemplos-challenge` | DevChallengeExamplesPage | src/pages/admin/DevChallengeExamplesPage.tsx |  |
| `/admin/seguranca/migracao-papeis` | AdminMigracaoPapeisPage | src/pages/admin/AdminMigracaoPapeisPage.tsx |  |
| `/admin/sessoes` | AdminSessionsPage | src/pages/admin/AdminSessionsPage.tsx |  |
| `/admin/status` | SystemStatusPage | src/pages/system/SystemStatusPage.tsx |  |
| `/admin/storage-test` | StorageTestPage | src/pages/admin/StorageTestPage.tsx |  |
| `/admin/telemetria` | AdminTelemetriaPage | src/pages/admin/AdminTelemetriaPage.tsx |  |
| `/admin/temas` | AdminTemasPage | src/pages/admin/AdminTemasPage.tsx |  |
| `/admin/usuarios` | AdminUsuariosPage | src/pages/admin/AdminUsuariosPage.tsx |  |
| `/admin/usuarios/promover` | AdminPromoverUsuarioPage | src/pages/admin/AdminPromoverUsuarioPage.tsx |  |
| `/admin/v4-callbacks` | AdminV4CallbacksPage | src/pages/admin/AdminV4CallbacksPage.tsx |  |
| `/admin/validade-precos` | PriceFreshnessSettingsPage | src/pages/admin/PriceFreshnessSettings.tsx |  |
| `/admin/video-variantes` | AdminVideoVariantsPage | src/pages/admin/AdminVideoVariantsPage.tsx |  |
| `/admin/vinculos-vendedor-crm` | AdminCrmSellerLinksPage | src/pages/admin/AdminCrmSellerLinksPage.tsx |  |
| `/admin/workflows` | AdminWorkflowsPage | src/pages/admin/AdminWorkflowsPage.tsx |  |
| `/api/health` | health | api/health.ts |  |
| `/api/monitoring` | monitoring | api/monitoring.ts |  |
| `/api/ready` | ready | api/ready.ts |  |
| `/api/sitemap` | sitemap | api/sitemap.ts |  |
| `/auth` | Auth | src/pages/auth/Auth.tsx |  |
| `/auth/callback` | SSOCallbackPage | src/pages/auth/SSOCallbackPage.tsx |  |
| `/busca-preco` | AdvancedPriceSearchPage | src/pages/tools/AdvancedPriceSearchPage.tsx |  |
| `/cadastro-gravacao` | (redirecionamento) | - | → /admin/cadastros |
| `/cadastro-produtos` | (redirecionamento) | - | → /admin/cadastros |
| `/carrinhos` | CartsListPage | src/pages/products/CartsListPage.tsx |  |
| `/carrinhos/:cartId` | SellerCartsPage | src/pages/products/SellerCartsPage.tsx |  |
| `/clientes` | ClientsPage | src/pages/clients/ClientsPage.tsx |  |
| `/clientes/:id` | ClientDetailPage | src/pages/clients/ClientDetailPage.tsx |  |
| `/colecoes` | CollectionsPage | src/pages/collections/CollectionsPage.tsx |  |
| `/colecoes/:id` | CollectionDetailPage | src/pages/collections/CollectionDetailPage.tsx |  |
| `/comissoes` | DeprecatedRoute | src/components/layout/DeprecatedRoute.tsx |  |
| `/comparar` | ComparePage | src/pages/products/ComparePage.tsx |  |
| `/configuracoes` | (redirecionamento) | - | → /admin/usuarios |
| `/dashboard` | CustomizableDashboard | src/pages/CustomizableDashboard.tsx |  |
| `/debug/images` | OptimizedImageDemo | src/pages/tools/OptimizedImageDemo.tsx |  |
| `/dropbox` | DropboxBrowserPage | src/pages/tools/DropboxBrowserPage.tsx |  |
| `/estoque` | StockDashboardPage | src/pages/admin/StockDashboardPage.tsx |  |
| `/external-db-test` | ExternalDatabaseTest | src/pages/system/ExternalDatabaseTest.tsx |  |
| `/favoritos` | FavoritesPage | src/pages/products/FavoritesPage.tsx |  |
| `/ferramentas/bi` | BusinessIntelligencePage | src/pages/bi/BusinessIntelligencePage.tsx |  |
| `/ferramentas/bi/comparar` | ClientComparatorPage | src/pages/clients/ClientComparatorPage.tsx |  |
| `/ferramentas/cobertura` | CoverageInsightsDashboardPage | src/pages/tools/CoverageInsightsDashboardPage.tsx |  |
| `/filtros` | FiltersPage | src/pages/products/FiltersPage.tsx |  |
| `/forgot-password-confirmation` | ForgotPasswordConfirmation | src/pages/auth/ForgotPasswordConfirmation.tsx |  |
| `/gerador-mockup` | (redirecionamento) | - | → /mockup-generator |
| `/inteligencia-comercial` | CommercialIntelligencePage | src/pages/bi/CommercialIntelligencePage.tsx |  |
| `/kit-builder` | KitBuilderLegacyRedirect | - |  |
| `/login` | Auth | src/pages/auth/Auth.tsx |  |
| `/magazine` | MagazineListPage | src/pages/magazine/MagazineListPage.tsx |  |
| `/magazine/:id` | MagazineEditorPage | src/pages/magazine/MagazineEditorPage.tsx |  |
| `/magazine/:id/print` | MagazinePrintPage | src/pages/magazine/MagazinePrintPage.tsx |  |
| `/magazine/print` | MagazinePrintPage | src/pages/magazine/MagazinePrintPage.tsx |  |
| `/magazine/templates` | MagazineTemplatesGalleryPage | src/pages/magazine/templates-gallery/MagazineTemplatesGalleryPage.tsx |  |
| `/magic-up` | MagicUp | src/pages/tools/MagicUp.tsx |  |
| `/match` | ProductMatchPage | src/pages/products/ProductMatchPage.tsx |  |
| `/meus-kits` | MeusKitsPage | src/pages/kit-builder/KitLibraryPage.tsx |  |
| `/mockup` | (redirecionamento) | - | → /mockup-generator |
| `/mockup-generator` | MockupGenerator | src/pages/mockups/MockupGenerator.tsx |  |
| `/mockups/historico` | MockupHistoryPage | src/pages/mockups/MockupHistoryPage.tsx |  |
| `/montar-kit` | KitBuilderRoute | - |  |
| `/novidades` | NoveltiesPage | src/pages/products/NoveltiesPage.tsx |  |
| `/orcamentos` | QuotesListPage | src/pages/quotes/QuotesListPage.tsx |  |
| `/orcamentos/:id` | QuoteViewPage | src/pages/quotes/QuoteViewPage.tsx |  |
| `/orcamentos/:id/editar` | QuoteBuilderPage | src/pages/quotes/QuoteBuilderPage.tsx |  |
| `/orcamentos/dashboard` | QuotesDashboardPage | src/pages/quotes/QuotesDashboardPage.tsx |  |
| `/orcamentos/kanban` | QuotesKanbanPage | src/pages/quotes/QuotesKanbanPage.tsx |  |
| `/orcamentos/lista` | QuotesListPage | src/pages/quotes/QuotesListPage.tsx |  |
| `/orcamentos/novo` | QuoteBuilderPage | src/pages/quotes/QuoteBuilderPage.tsx |  |
| `/orcamentos/templates` | QuoteTemplatesPage | src/pages/quotes/QuoteTemplatesPage.tsx |  |
| `/perfil` | (redirecionamento) | - | → /admin/usuarios |
| `/privacidade` | PrivacyPage | src/pages/auth/PrivacyPage.tsx |  |
| `/produto` | (redirecionamento) | - | → /produtos |
| `/produto/:id` | ProductDetail | src/pages/products/ProductDetail.tsx |  |
| `/produtos` | FiltersPage | src/pages/products/FiltersPage.tsx |  |
| `/promoflix-playground` | PromoFlixPlayground | src/pages/PromoFlixPlayground.tsx |  |
| `/raio-x` | VisualSearchPage | src/pages/tools/VisualSearchPage.tsx |  |
| `/reposicao` | ReplenishmentsPage | src/pages/products/ReplenishmentsPage.tsx |  |
| `/reset-password` | ResetPassword | src/pages/auth/ResetPassword.tsx |  |
| `/revista-publica/:token` | PublicMagazineView | src/pages/magazine/PublicMagazineView.tsx |  |
| `/simulacao` | SimulationPage | src/pages/Simulation.tsx |  |
| `/simulador` | SimuladorWizard | src/pages/tools/SimuladorWizard.tsx |  |
| `/simulador-frete` | FreightSimulatorPage | src/pages/freight/FreightSimulatorPage.tsx |  |
| `/simulador-precos` | PriceSimulatorPage | src/pages/tools/PriceSimulatorPage.tsx |  |
| `/tendencias` | TrendsPage | src/pages/bi/TrendsPage.tsx |  |
| `/termos` | TermsPage | src/pages/auth/TermsPage.tsx |  |
| `/unauthorized` | Unauthorized | src/components/access/UnauthorizedPage.tsx |  |
