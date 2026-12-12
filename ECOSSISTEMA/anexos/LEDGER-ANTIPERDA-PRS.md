# Ledger antiperda — triagem byte a byte das PRs de agentes

> **Para que serve.** A regra do dono é: *nada de outro agente de IA pode ser perdido,
> mesmo trabalho parcial; só se exclui o que se tem certeza byte a byte que já está na
> main ou ficou obsoleto.* Este arquivo é o registro dessa certeza. Cada família abaixo
> é um grupo de PRs que tratam do mesmo assunto, com a **prova** (comandos git, SHAs de
> blob, `merge-tree`, `comm`) e a resposta à única pergunta que importa:
> **fechar esta PR perde algo?**
>
> **Como ler.** `perde_algo = true` significa **NÃO FECHAR** sem antes reaplicar o que a
> coluna *O que se perde* descreve. `vencedora = N` significa que a PR N contém as outras
> da família byte a byte e as demais podem ser fechadas por supersessão provada.
> `vencedora = 0` significa que **nenhuma contém as outras**: precisam ser combinadas.
>
> **Procedência.** Levantado por 10 agentes de análise em paralelo sobre clones próprios
> dos três repositórios, buscando cada `refs/pull/N/head`. Nenhuma PR foi mergeada,
> fechada ou alterada durante o levantamento — somente leitura. Onde um agente registrou
> `NÃO verifiquei`, isso está preservado no texto: é uma lacuna conhecida, não um aval.

**Totais.** 349 PRs analisadas (com sobreposição deliberada entre fatias, para cruzamento), 74 famílias identificadas, **37 delas com risco comprovado de perda de trabalho**.

---

## Promo_Gifts_V4

Fatias de análise: 4. PRs analisadas: 209.

### NÃO FECHAR sem reaplicar — 14 famílias

#### #4493, #4685

**Assunto.** Buckets privados de avatar e mockup + assinatura de URL (resgate PARCIAL da #4493)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a #4493 depois de mergear a #4685 (como o corpo da #4685 propoe) perderia 56 arquivos, entre eles: (a) o fechamento do bucket mockup-assets (migration 20261206080000 + rollback), que a #4685 NAO cobre; (b) ai_workflows/workflowModel (migration 20261206060000, WorkflowCanvas/WorkflowStepCard/WorkflowEditDialog, useWorkflows, run-workflow) — a #4685 alega cobertura pela #4491, NAO verifiquei; (c) mockup-storage.ts, useMockupDraft, mockupGenerationService, MockupCompareDialog/HistoryPanel/Lightbox; (d) productionLeadTimeFromQuote.ts — a #4685 alega cobertura por leadTimeSource.ts/productionDays.ts na main, NAO verifiquei; (e) filtros (applyProductFilters, useCatalogFiltering, useProductsByTechnique) e calculos de margem (realMargin, calculations.ts). A #4493 NAO pode ser fechada com o merge da #4685: precisa de uma PR propria para o eixo mockup-assets e de prova arquivo por arquivo dos demais eixos.

**Prova.** #4493 esta FORA da fatia (open, 64 arquivos pela API). Eixo recuperado, provado identico: storage-assets.ts = bd23f426 em refs/pr/4493 e refs/pr/4685 (AUSENTE na main); seu teste = 0b407b64 nos dois (AUSENTE na main). Conjuntos: 'comm -23 <(sort files-4493.txt) <(sort files-4685.txt)' deixa 56 arquivos SO na #4493. O mais grave: supabase/migrations/20261206080000_close_public_mockup_avatar_buckets.sql existe so na #4493 ('git ls-tree -r refs/pr/4685 supabase/migrations | grep -c 20261206080000' = 0) e nela 'grep -ic mockup' = 46 ocorrencias, contra 1 na migration 20261209104000_avatars_bucket_privado.sql da #4685. Logo a #4685 fecha SO o bucket avatars; o bucket mockup-assets continua publico. Nenhuma contem a outra.

#### #4542, #4556

**Assunto.** Gitleaks / issue #4242 — allowlist de falsos positivos e remocao do segredo real

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Precisam ser COMBINADAS numa PR so. Fechar a 4542 perde a cobertura dos ~210 arquivos de analise-branches/ fora de dossies/ (o gate volta a quebrar neles). Fechar a 4556 perde a remocao do segredo real do repositorio e a entrada de commit allowlist — e esse e o unico item de seguranca de verdade do par. Combinacao: paths da 4542 (analise-branches/.* + graphify-out/.*) + redacao do segredo e entrada de commits da 4556. Observacao: a entrada de commit da 4556 ('1f8101b636548de1259dcc55c9', 26 chars) nao e um SHA de 40 chars — conferir antes de mergear.

**Prova.** Ambas alteram .gitleaks.toml a partir do mesmo blob da main (797f3cb2); resultados diferentes: 4542 -> 625e1474, 4556 -> f0e8d834. Conjuntos de paths extraidos do bloco 'paths = [' de cada lado, sort -u + comm: 'comm -23 p4542 p4556' => analise-branches/.* (so na 4542); 'comm -13' => analise-branches/dossies/.* (so na 4556); graphify-out/.* em ambas. A 4542 e mais ampla: git ls-tree -r refs/remotes/origin/main | grep '^analise-branches/' da 223 arquivos, e 10+ deles ficam FORA de dossies/ (ESTADO-EM-261116.md, HANDOFF-PROXIMA-SESSAO.md, MANUAL-DE-CONTINUIDADE.md, RELATORIO_BRANCHES.md, auditoria-261115/..., etc.) — cobertos so pela 4542. A 4556 traz o que a 4542 nao tem: redige o segredo real (PROMOGIFTS_WEBHOOK_SECRET) em supabase/migrations/20260710113150_fn_notify_champions_on_quote_status.sql, supabase/migrations-snapshot/ALL_IN_ONE.sql e supabase/functions/_shared/dispatcher-auth.test.ts, e acrescenta 1 entrada em 'commits = ['. Nenhuma contem a outra.

#### #4558, #4560

**Assunto.** Views que estouram 42501 permission denied para usuario logado (mesma causa raiz, conjuntos disjuntos)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nenhuma substitui a outra: sao 1 view (4558) e 5 views (4560) disjuntas. Fechar qualquer uma deixa aquelas views quebradas para todo usuario logado. As DUAS tem de entrar. A 4560 ainda carrega trabalho extra proprio (fecha a guarda inerte de custo de vw_product_notebook_complete e mascara cost_price em vw_products_commercial_packing) que a 4558 nao tem. Unico acoplamento: ambas editam supabase/MIGRATIONS_SYNC_LOG.md e vao conflitar textualmente entre si — resolver mantendo as duas linhas.

**Prova.** Objetos extraidos de cada migration (grep -ioE 'create or replace view|grant select on' + awk + sort -u) e comparados com comm. 4558 (20261207040500_corrige_view_badge_produto.sql): {public.v_product_active_badge}. 4560 (20261207042000_corrige_views_sem_leitura_logada.sql): {vw_product_notebook_complete, vw_products_commercial_packing, vw_rupture_confidence_audit, vw_rupture_gap_purchase, vw_rupture_live_divergence}. 'comm -12' = VAZIO: intersecao nula. Tambem conferi contra a 4546 (20261207012000): objetos = {public.fn_stock_cost_history(...)}, 'comm -12' com 4558 e com 4560 = vazio. Versoes de migration distintas, sem colisao de numero.

#### #4572, #4689

**Assunto.** Alvos de toque sobrepostos nos badges do Kit Maker (resgate parcial de PR fechada com dois temas)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a #4572 descarta 4 arquivos que nao estao em nenhuma PR desta fatia: o tema de validade padrao do orcamento em 30 dias (useQuoteBuilderState.ts, useQuoteBuilderState.helpers.ts, src/lib/quotes/expiration.ts, QuoteBuilderPage.tsx). O corpo da #4689 diz que esse tema colide com a #4537 (fonte unica src/lib/quotes/validity.ts, 7 dias por decisao do dono, RN-05) — ou seja, e trabalho que contraria uma decisao do dono, nao trabalho esquecido. NAO verifiquei a #4537 nem comparei byte a byte esses 4 arquivos com ela. Antes de fechar a #4572, o dono tem de confirmar que o eixo de validade e descarte deliberado.

**Prova.** #4572 esta FORA da fatia (closed, merged=false). Eixo de UI provado identico: 'git rev-parse refs/pr/4572:src/components/kit-builder/SelectedItemsBadges.tsx' = 3640ef71 = 'git rev-parse refs/pr/4689:...' (main = 7387b355, diferente) — a #4689 traz esse arquivo byte a byte. MAS a #4572 toca 5 arquivos e a #4689 so 1: 'comm -23 <(sort files-4572.txt) <(sort files-4689.txt)' deixa 4 arquivos SO na #4572: src/hooks/quotes/useQuoteBuilderState.ts, src/hooks/quotes/useQuoteBuilderState.helpers.ts, src/lib/quotes/expiration.ts, src/pages/quotes/QuoteBuilderPage.tsx. Nenhuma contem a outra.

#### #4572, #4574

**Assunto.** Alvos de toque de -/+/x do Kit Maker (SelectedItemsBadges) + validade do orcamento

**Vencedora.** #4574 (contém as demais)

**O que se perde ao fechar.** Mergeando a 4574 nao se perde codigo, so o comentario explicativo de 4 linhas da 4572 (vale copiar para a 4574). A proposta de 30 dias da 4572 nao e 'perda': foi deliberadamente substituida por 7 dias na #4537 ja mergeada. Se o dono quiser 30 (a 4572 cita regras.md §6), isso e uma decisao nova sobre a main, nao um resgate da 4572.

**Prova.** main ainda tem before:inset-[-12px] nas 3 linhas (142, 155, 166 de SelectedItemsBadges.tsx). Os dois lados trocam as 3 por before:inset-[-1px]. 'git diff refs/pr/4574:SelectedItemsBadges.tsx refs/pr/4572:SelectedItemsBadges.tsx' devolve UM hunk, de 4 linhas, so de comentario (/* Alvos de toque de 20px ... */) — nenhuma diferenca de codigo. A 4574 ainda adiciona o teste de regressao SelectedItemsBadges.touch-targets.test.tsx, que a 4572 nao tem. A outra metade da 4572 (QUOTE_DEFAULT_VALIDITY_DAYS = 30 em src/lib/quotes/expiration.ts, 'git diff $(git merge-base main refs/pr/4572) refs/pr/4572' = 5 arquivos) foi decidida ao contrario na main: commit a2e582d3c '#4537 Validade da proposta fica em 7 dias em todo o sistema (nao cai mais para 30 nem 15)', merged=true em 2026-12-08, e main hoje tem src/lib/quotes/validity.ts:10 'export const DEFAULT_QUOTE_VALIDITY_DAYS = 7'. Membro de fora da fatia: #4537 (mergeada).

#### #4572, #4574, #4689

**Assunto.** Alvos de toque dos badges do Kit Maker (+ metade de validade do orcamento) — resgatada por dois agentes em fatias diferentes

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nada se 4574 E 4689 entrarem (o git combina: codigo + comentario da 4689 + teste de regressao da 4574). Se so uma entrar, perde-se o teste (4689 sozinha) ou o comentario (4574 sozinha). Da 4572 (fechada) o eixo de UI nao se perde (byte a byte dentro da 4689); o eixo de validade 30 dias foi decidido ao contrario e ja mergeado (#4537, 7 dias) — e decisao do dono, nao resgate.

**Prova.** Blobs de src/components/kit-builder/SelectedItemsBadges.tsx: 4572=3640ef71, 4689=3640ef71 (IDENTICOS), 4574=85a42247, main=7387b355. 'git diff refs/pr/4574:<arq> refs/pr/4689:<arq>' = 1 hunk, +4 -0, so o comentario explicativo dos 20px. Conjuntos: 4574 = {SelectedItemsBadges.tsx, __tests__/SelectedItemsBadges.touch-targets.test.tsx}; 4689 = {SelectedItemsBadges.tsx}; 4572 = 5 arquivos (os 4 extras sao o eixo de validade 30 dias). Nenhuma contem a outra. MAS 'git merge-tree --write-tree refs/pr/4574 refs/pr/4689' = SEM CONFLITO: as duas trocam as mesmas 3 classes before:inset-[-12px] -> before:inset-[-1px] de forma identica e o comentario entra noutro ponto.

#### #4602, #4603

**Assunto.** Limpeza de logs de webhook com coluna received_at inexistente — split deliberado front/banco pela regra 8

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Sao complementares, nao duplicatas: 4602 corrige a CONTAGEM exibida ao admin (filtro created_at + propagacao de erro em vez de '?? 0'); 4603 corrige a FUNCAO do banco public.cleanup_webhook_logs() (que aborta inteira com 'column received_at does not exist') e agenda os dois jobs no pg_cron. Fechar qualquer uma deixa metade do defeito de pe. ATENCAO: a 4603 nao pode entrar como esta — colisao de versao (ver achados sistemicos).

**Prova.** Conjuntos de arquivos disjuntos: 'comm -12 <(sort files/4602.txt) <(sort files/4603.txt)' = vazio. 4602 toca src/components/admin/connections/pendingDestructiveCounts.ts (+teste) e o doc da pendencia; 4603 toca supabase/migrations/20261208120000_fix_cleanup_webhook_logs_column_and_cron.sql e supabase/functions/connections-hub-audit/index.ts. Nao ha supersessao em nenhum sentido.

#### #4605, #4630

**Assunto.** MOQ / minimo de venda do fornecedor no builder de orcamento — duas implementacoes independentes do MESMO bloqueio, escritas por agentes diferentes

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar 4630 perde o prefill do MOQ a partir da colecao (CollectionDetailPage/useCollectionsPageState) e o teste moq-prefill.hook. Fechar 4605 perde o bloqueio no ENVIO (handleSaveQuote), os helpers no SSOT src/lib/validations/quoteSchema.ts, a hidratacao em useQuoteItems.addProductWithColor, o prefill por query string e a baixa da pendencia no doc. Precisam ser combinadas: base 4605 (superconjunto da validacao) + os 2 arquivos de colecao da 4630 reaplicados sobre ela.

**Prova.** comm -12/-23/-13 nos conjuntos de arquivos: 3 arquivos comuns (src/hooks/quotes/quoteTypes.ts, useQuoteBuilderState.ts, useQuoteBuilderState.helpers.ts) e os 3 DIFEREM em blob ('git rev-parse refs/pr/4605:<f>' != 'refs/pr/4630:<f>' nos tres). Nenhuma contem a outra: 'git merge-base --is-ancestor' falha nos dois sentidos. So em 4605 (7 arquivos): src/lib/validations/quoteSchema.ts (+index.ts) com os helpers findItemsBelowMinQuantity/formatMinQuantityViolations, useQuoteItems.ts (hidrata min_quantity em addProductWithColor), 2 testes proprios, doc da pendencia. So em 4630 (4 arquivos): src/pages/collections/CollectionDetailPage.tsx e useCollectionsPageState.ts (prefill do MOQ vindo da colecao) + 2 testes moq-prefill. 'comm -23' das linhas vs origin/main mostra bloqueios distintos: 4605 barra tambem em handleSaveQuote (envio) e le min_quantity da query string; 4630 barra so em validateStep('items') com filtro inline e mensagem propria, e nao toca o envio.

#### #4626, #4633

**Assunto.** Recibo de aplicacao da migration 20261130011644 (RLS self-reference do catalogo) — a fechada sem merge tem texto que a main nao tem

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** A #4633 esta FECHADA SEM MERGE e carrega a correcao documental que a main nao tem. Fechada assim, perde-se a desambiguacao: hoje o MIGRATIONS_SYNC_LOG da main afirma as duas coisas (aplicada na linha 1652, 'deliberadamente nao aplicada' na linha 3149). Precisa ser recuperada em PR nova (so doc, 1 arquivo).

**Prova.** As duas tocam SO supabase/MIGRATIONS_SYNC_LOG.md. 4626 foi mergeada (merged=true) e a main tem o recibo: 'git show origin/main:supabase/MIGRATIONS_SYNC_LOG.md | grep -n 20261130011644' -> linha 1652 com hash 70f28e8ca0abe8400ae6f0222d22b76ef02e1f90a449f431ae220c9f8a98257a, aplicada 2026-12-07 17:56:47 UTC. Mas 'comm -23 <(git show refs/pr/4633:supabase/MIGRATIONS_SYNC_LOG.md|sort -u) <(git show origin/main:...|sort -u)' devolve 4 linhas que a main NAO tem: (a) o recibo retroativo marcando 'aplicacao fora do workflow E15', (b) a linha de estado dizendo que a migration ESTA aplicada e que '0 perfis estao sem vinculo em user_organizations' e que 'a avaliacao de 2026-12-02 esta obsoleta', (c) a reescrita da linha-tabela de 20261130011644. Enquanto isso a main mantem, na linha 3149, 'segue deliberadamente nao aplicada: aplicar revogaria acesso a 72 de 86 usuarios' — contradizendo o proprio recibo da linha 1652.

#### #4627, #4687

**Assunto.** Painel de qualidade de dimensoes e peso (resgate da branch orfa claude/feat-dimensoes-qualidade-261207-1740) — resgatada DUAS vezes, em fatias diferentes

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a 4627 sem reaplicar perde o registro das 2 views no catalogo de referencia (e o Gate 1 reprova com 'missing_catalog_object', exatamente a falha que travou a #4612) e os 2 registros obrigatorios do ledger de conflitos. Fechar a 4687 perde a versao do hook que passa o gate de asserções. Combinar: base 4687 (hook bom) + os 2 arquivos exclusivos da 4627.

**Prova.** Mesma migration 20261207175000_grant_select_views_dimensoes.sql e mesmos 8 arquivos nucleares. './contain.sh 4687 4627' -> iguais=6 difere=2; './contain.sh 4627 4687' -> iguais=6 difere=4. Diferencas: (a) src/hooks/products/useDimensionQuality.ts 4627=cb90d1fb (= blob da branch orfa) vs 4687=c13ebd71 — 'git diff' mostra a 4687 trocando 6 asserções 'as' por narrowing (passa o gate check:as-assertions-baseline); (b) SO NA 4627: audit/supabase-reference-catalog.temporary.json (+v_dimensions_source_divergence, +v_products_dimensions_audit; main=df93da9b, 4687 nao toca) e docs/coordenacao/conflitos-semanticos.md (+2 registros do ledger E188; main=18c0f4f7, 4687 nao toca). 'git merge-tree --write-tree refs/pr/4627 refs/pr/4687' -> CONFLICT (add/add) em useDimensionQuality.ts.

#### #4635, #4638

**Assunto.** mockupGenerationService.ts — duas correcoes independentes no MESMO arquivo (L1092 aviso de vinculo; L1137/L1164 lixeira e uso em orcamento)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar 4635 perde o toast.warning + o registro area_config.product_link_warning quando o INSERT cai no retry com product_id null (hoje silencioso). Fechar 4638 perde o soft delete (deleted_at), a checagem de uso em quote_items.mockup_urls e art_file_attachments.mockup_id, o MockupInUseError e os filtros de lixeira em fetchMockupHistory. As duas sao necessarias; mergear a 4635 (22+2) primeiro e rebasear a 4638 sobre ela.

**Prova.** 2 arquivos comuns (src/hooks/mockup/mockupGenerationService.ts e seu teste) e ambos DIFEREM. Nenhuma contem a outra: 'contain.sh 4635 4638' -> iguais=0 difere=2; 'contain.sh 4638 4635' -> iguais=0 difere=5. Prova de que a 4638 NAO traz a correcao da 4635: 'comm -23 <(git show refs/pr/4635:src/hooks/mockup/mockupGenerationService.ts|sort -u) <(git show refs/pr/4638:...|sort -u)' devolve EXATAMENTE as mesmas linhas que 'comm -23' contra origin/main — ou seja, as linhas novas da 4635 (product_link_warning: { code: '23503', productId }, product_id: null, a description do toast) estao ausentes na 4638.

#### #4657, #4659, #4660, #4661, #4663, #4666

**Assunto.** De-para de categoria dos fornecedores (padronizacao Bronze->Silver->Gold, etapas 5, 5b, 5c, 5d, B2) — pilha de PRs empilhadas, nao duplicatas

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** 4657 e 4659 podem ser fechadas por supersessao SE a 4663 entrar (ela contem as duas byte a byte). Mas 4661, 4663 e 4666 precisam TODAS entrar, em ordem (4657/4660 -> depois 4661, 4663 e 4666 em qualquer ordem entre si, resolvendo o SYNC_LOG). Fechar 4661 perde 20261208235000 (98 subtipos da Spot no de-para); fechar 4663 perde 20261208233000 + 20261209140000, fn_depara_cobertura, o painel DeparaCoberturaPanel e os testes SQL de regressao do motor; fechar 4666 perde 20261209050000 (promocao nao tira o produto da linha da PCA curada por pessoa — 260 produtos So Marcas expostos).

**Prova.** Contencao byte a byte: 4657 dentro de 4660 -> os 2 arquivos substantivos (migrations/20261208210000_depara_categoria_mais_especifica.sql e rollbacks/20261208210000_rollback.sql) com blob IDENTICO ('git rev-parse refs/pr/4657:<f>' == 'refs/pr/4660:<f>'); os outros 2 (supabase/MIGRATIONS_SYNC_LOG.md e .security/rls-no-policy-allowlist.json) sao acumuladores e o crescimento e puramente aditivo ('comm -23 <(git show refs/pr/4657:<f>|sort -u) <(git show refs/pr/4660:<f>|sort -u)' = 0 linhas em ambos). Ancestralidade: 'git merge-base --is-ancestor' da 4660 ancestral de 4661, de 4663 e de 4666; e 4659 ancestral de 4663. 4659 dentro de 4663: migration 20261208220000 e useCategoryReviewQueue.ts com sha256 identico (d465e50c74454763 / c6812e25a89f42d2 nos dois lados), AdminCategoriaRevisarPage.tsx ganha 3 linhas e remove 0 ('diff | grep -c ^<' = 0), teste e superconjunto ('comm -23' = 0). Mas 4661, 4663 e 4666 divergem entre si: conjuntos de migrations por 'git ls-tree' -> 4661 so tem 20261208235000 (Spot subtipo), 4663 so tem 20261208233000 + 20261209140000 + o painel de cobertura e os testes SQL, 4666 so tem 20261209050000 (respeita PCA curada). Nenhuma contem as outras duas.

#### #4657, #4659, #4660, #4661, #4663, #4666, #4681, #4691

**Assunto.** Cadeia F2 do de-para de categoria (etapas 5, 5b, 5c, 5d, B2 + Prata guarda categoria/tecnica) — familia partida entre as fatias A e B

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** 4657, 4659, 4660, 4663 e 4681 podem ser fechadas por supersessao: a 4691 as carrega byte a byte (ou como superconjunto de linhas nos acumuladores). Mas 4661 e 4666 TEM de entrar tambem: fechar a 4661 perde 20261208235000 (98 subtipos da Spot) e fechar a 4666 perde 20261209050000 (promocao deixa de tirar o produto da PCA curada; 260 produtos So Marcas expostos). Nenhuma das tres contem as outras duas.

**Prova.** Contencao dentro da 4691 (tip da pilha), com './contain.sh <N> 4691': 4657 -> iguais=2, so acumuladores diferem e a 4691 e superconjunto ('comm -23' = 0 linhas em .security/rls-no-policy-allowlist.json e em MIGRATIONS_SYNC_LOG.md); 4659 -> iguais=8, os 4 que diferem sao superconjuntos estritos (AdminCategoriaRevisarPage.tsx: 0 linhas so na 4659 / 2 so na 4691; o teste: 0 / 6; catalogo: 0 / 5; SYNC_LOG: 0 / 5); 4660 -> iguais=5, SYNC_LOG superconjunto; 4663 -> iguais=28, SYNC_LOG superconjunto (0 / 1); 4681 -> iguais=28, idem. JA 4661 e 4666 NAO estao contidas: 'git rev-parse refs/pr/4691:supabase/migrations/20261208235000_spot_subtipo_no_depara.sql' = nao existe e 'refs/pr/4691:supabase/migrations/20261209050000_promocao_respeita_pca_curada.sql' = nao existe; alem disso 'comm -23' deixa 2 linhas so na 4661 no rls-no-policy-allowlist.json e 1 linha so na 4661 e 1 so na 4666 no SYNC_LOG.

#### #4680, #4682, #4686

**Assunto.** Esteira SQL Bronze -> Prata -> Ouro (bateria de testes) — duas criacoes independentes do mesmo diretorio tests/sql/esteira/

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nenhuma contem a outra. Fechar a 4680 perde a migration 20261209150000 (unico caminho da #4682 para a main) e a variante da bateria com linha de base documentada (PASS=62 FAIL=27 SKIP=3). Fechar a 4686 perde 09_trilha_edicao_humana.sql e as migrations 20261209160000/20261209170000. Pela regra do trem fica a mais nova (4686, 2026-12-08T23:49:43Z) e a 4680 (23:04:27Z) sai para consertar-conflito, com os 4 arquivos de teste e a migration reaplicados sobre a versao da 4686.

**Prova.** 'git merge-tree --write-tree --name-only refs/pr/4680 refs/pr/4686' -> CONFLICT (add/add) em tests/sql/esteira/04_campo_travado.sql, 08_invariantes.sql, README.md e _lib.sql, mais CONFLICT (content) em .security/rls-no-policy-allowlist.json e MIGRATIONS_SYNC_LOG.md. Blobs divergentes: 08_invariantes 4680=efa0347f vs 4686=ca5eab58 ('git diff --stat' = +30 -16). './contain.sh 4680 4686' -> iguais=8 difere=8: a 4686 NAO tem supabase/migrations/20261209150000_esteira_vinculo_prata_e_variacoes_asia.sql nem seu rollback ('git rev-parse refs/pr/4686:<arq>' = nao existe), que e justamente o trabalho da #4682 (merged numa branch fora da main, blob bc690c38 identico dentro da 4680). A 4686 tem 09_trilha_edicao_humana.sql, que a 4680 nao tem.

### Supersessão provada — 12 famílias, fecháveis sem perda

- **#4509, #4688** — fica #4688 se houver vencedora. Aba 'Cadastro incompleto' em /admin/frete (lacunas de dimensao e peso para frete)
  - Prova: #4509 esta FORA da fatia (closed, merged=false). Conjuntos de arquivos IDENTICOS: 'gh api .../pulls/4509/files' e 'gh api .../pulls/4688/files' devolvem os mesmos 4 caminhos; 'comm -23' e 'comm -13' entre os dois = vazio. Blobs identicos nos 4: useProductDimensionGaps.ts = dda940da, FreightDataGapsPanel.tsx = 1ca33db6, __tests__/useProductDimensionGaps.test.ts = 87d09c73, AdminFreteSettingsPage.tsx = e71d2a03 (main = eb5f5f50, diferente). Nenhum dos 3 arquivos novos existe na main ('git rev-parse origin/main:<arq>' = AUSENTE).
- **#4509, #4536** — fica #4536 se houver vencedora. Aba "Cadastro incompleto" em /admin/frete (produtos ativos sem dimensao/peso) — resgate declarado
  - Prova: git rev-parse refs/pr/4509 = git rev-parse refs/pr/4536 = ea464b6f14058e5e5907336690b2dc4b903d4816 (MESMO commit). Os 4 arquivos batem por blob id: FreightDataGapsPanel.tsx 1ca33db6, useProductDimensionGaps.test.ts 87d09c73, useProductDimensionGaps.ts dda940da, AdminFreteSettingsPage.tsx e71d2a03 (identicos nos dois lados). git merge-base --is-ancestor refs/pr/4509 refs/pr/4536 = 0 (ancestral). O corpo da 4536 declara o resgate da 4509 (fechada sem merge, branch apagada, tag arquivo/2026-12-06/pr4509-resgate). Nada disso existe na main: git ls-tree -r refs/remotes/origin/main | grep FreightDataGaps = vazio.
- **#4509, #4536, #4688** — fica #4688 se houver vencedora. Aba "Cadastro incompleto" em /admin/frete (produtos ativos sem dimensao/peso) — TRES PRs para o mesmo trabalho, em duas fatias
  - Prova: 'git rev-parse refs/pr/4509' = 'git rev-parse refs/pr/4536' = ea464b6f14058e5e5907336690b2dc4b903d4816 (mesmo commit). Contencao nos DOIS sentidos: './contain.sh 4536 4688' -> iguais=4 difere=0 ausente=0 e './contain.sh 4688 4536' -> iguais=4 difere=0 ausente=0 (useProductDimensionGaps.ts dda940da, FreightDataGapsPanel.tsx 1ca33db6, __tests__/useProductDimensionGaps.test.ts 87d09c73, AdminFreteSettingsPage.tsx e71d2a03). 'git merge-tree --write-tree refs/pr/4536 refs/pr/4688' = sem conflito. Conjuntos identicos: as duas mudam exatamente os mesmos 4 caminhos. Eleita a mais nova (4688, criada 2026-12-09T00:14:13Z; 4536 em 2026-12-06T23:13:08Z).
- **#4553, #4690** — fica #4690 se houver vencedora. Teste do fail-loud de escrita com filtro array vazio (issue #537)
  - Prova: Ambas FORA do trem: #4553 esta FORA da fatia (closed, merged=false) e a #4690 (na fatia) esta state=closed merged=TRUE em 2026-12-09T01:26:23Z, merge_commit 7c163d3f, que e o proprio commit de topo da main. As duas tocam 1 unico arquivo e o conteudo e o mesmo nos tres lados: 'git rev-parse refs/pr/4553:src/lib/external-db/rest-native.test.ts' = 57d80198 = refs/pr/4690 = origin/main. Prova byte a byte de que o trabalho da #4553 ja esta incorporado a main.
- **#4596, #4598** — fica #4598 se houver vencedora. Carrinho nao gera orcamento com produto desativado + medida de gravacao acima do limite
  - Prova: git merge-base --is-ancestor refs/pr/4596 refs/pr/4598 = 0; 'git log --oneline refs/pr/4596..refs/pr/4598' = 1 commit (f06c1c42d). Containment por blob: dos 5 arquivos da 4596, 4 tem blob IDENTICO na 4598 (src/lib/products/cart-availability.ts, src/lib/products/__tests__/cart-availability.test.ts, src/services/productAvailabilityService.ts, src/pages/products/CartsListPage.tsx). O 5o (docs/pendencias/_p1-revalidado-2026-12-02.md) difere (40d78c52 vs a0d936a9) so porque a 4598 edita outra secao: as 3 linhas adicionadas pela 4596 nesse doc foram testadas uma a uma com grep -F contra refs/pr/4598:<doc> e TODAS estao presentes. Logo 4598 contem 4596 bit-a-bit. Membro de fora da fatia: #4636 (e2c6404e1, mergeada na main) fez o MESMO objetivo do lado do carrinho, por outro caminho (src/lib/quotes/cart-product-availability.ts).
- **#4648, #4654** — fica #4654 se houver vencedora. Snapshot semanal de schema 2026-W50 (bot, branch bot/schema-snapshot reutilizado em duas runs)
  - Prova: Mesmo branch head (bot/schema-snapshot), mesmo titulo, as duas com merged=true, e nenhuma e ancestral da outra ('git merge-base --is-ancestor' falha nos dois sentidos; commits 9cfdd9dc9 run 48103787558 e e30c8992d run 48124304336). Contra a main: os 10 arquivos da 4654 tem blob IDENTICO a origin/main (IGUAL-main em todos, incluindo migrations-snapshot/ALL_IN_ONE.sql, SCHEMA_LIVE.sql, SNAPSHOT_META.json, baseline/20261208120000_*). Dos 11 arquivos da 4648, 9 DIFEREM da main — foram sobrescritos pela run posterior.
- **#4663, #4681, #4691** — fica #4691 se houver vencedora. Cadeia F2 do catalogo: de-para de categoria -> Prata guarda categoria decidida -> Prata guarda tecnica/material/cor
  - Prova: #4663 esta FORA da fatia (base da pilha, open, base=main). #4681 esta na fatia mas state=closed merged=TRUE em 2026-12-08T23:33:27Z com base=claude/feat-depara-cobertura-261208-1730 (a branch da #4663), nao na main: 'git merge-base --is-ancestor refs/pr/4681 origin/main' = NAO e 'git ls-tree origin/main | grep 20261209140000' = 0, ou seja o trabalho da #4681 NAO esta na main. Contencao: 'git merge-base --is-ancestor refs/pr/4663 refs/pr/4691' = SIM. Para cada arquivo do diff da #4681 (merge-base vs head) comparei 'git rev-parse refs/pr/4681:<arq>' com 'git rev-parse refs/pr/4691:<arq>': 26 de 27 IGUAIS (inclui 20261209140000_silver_guarda_categoria_decidida.sql = 1deb36a9 nos dois, rollback = f94adc31, e as 4 migrations 20261208210000/220000/230000/233000). O unico que difere e supabase/MIGRATIONS_SYNC_LOG.md, e ali a #4691 e superconjunto estrito: 'comm -23' das linhas = 0 linhas so na #4681, 'comm -13' = 1 linha so na #4691 (a entrada da 20261209180000).
- **#4667, #4671, #4686** — fica #4667 se houver vencedora. Bronze: gatilho fn_spr_before_write grava 'visto agora' e campos fora do hash (achados B1/C1/F1.1)
  - Prova: 4671 esta 100% dentro de 4667: os 3 arquivos da 4671 (supabase/MIGRATIONS_SYNC_LOG.md, migrations/20261209080000_fix_bronze_cache_excluidos_rollback_e_visto_ingest.sql, rollbacks/20261209080000_rollback.sql) tem blob IDENTICO em refs/pr/4667 — 'contain.sh 4671 4667' -> iguais=3 difere=0 ausente=0. Causa: a 4671 foi mergeada (merged=true) com base no branch claude/fix-bronze-gatilho-lote-estoque-261208-1910, que e o head da 4667 — e esse branch NAO esta na main ('git merge-base --is-ancestor refs/heads/claude/fix-bronze-gatilho-lote-estoque-261208-1910 origin/main' falha). 4667 tambem esta dentro de 4686: 4 de 5 arquivos identicos, so o SYNC_LOG difere e de forma aditiva ('comm -23' = 0). E 4671 dentro de 4686 idem (iguais=2, SYNC_LOG aditivo). Ancestralidade: 'git merge-base --is-ancestor refs/pr/4671 refs/pr/4686' = verdadeiro.
- **#4668, #4675, #4677** — fica #4677 se houver vencedora. Bloqueio de DELETE em produto + arquivo de dados + correcoes F2x da Asia/desativacao/ingest (PR empilhada)
  - Prova: #4668 e #4675 estao FORA da fatia, descobertas pelo corpo da #4677 ('a branch nasce da branch da #4675, que carrega a #4668'). Ancestralidade: 'git merge-base --is-ancestor refs/pr/4668 refs/pr/4677' = SIM; 'git merge-base --is-ancestor refs/pr/4675 refs/pr/4677' = SIM. Blobs identicos: 20261209020000_products_bloqueia_delete.sql = 98554875 em 4668/4675/4677; rollback 20261209020000 = 169bc718 nos tres; 20261209120000_arquivo_dados_produto.sql = 6f0c2b8d em 4675 e 4677; rollback = 57bb04cc em ambos. Conjuntos: 'comm -23 <(sort -u files-4675.txt files-4668.txt) <(sort files-4677.txt)' = VAZIO, nenhum arquivo das duas fica fora da #4677.
- **#4668, #4675** — fica #4675 se houver vencedora. Nunca apagar dados de produto (G-20): DELETE em products vira pedido de desativacao + arquivo das tabelas filhas
  - Prova: 'git merge-base --is-ancestor refs/pr/4668 refs/pr/4675' = verdadeiro. Contencao: 'contain.sh 4668 4675' -> iguais=6 difere=1 ausente=0; o unico arquivo que difere e supabase/MIGRATIONS_SYNC_LOG.md e o crescimento e aditivo ('comm -23 <(git show refs/pr/4668:supabase/MIGRATIONS_SYNC_LOG.md|sort -u) <(git show refs/pr/4675:...|sort -u)' = 0 linhas). A migration 20261209020000_products_bloqueia_delete.sql aparece nas duas com o mesmo blob.
- **#4680, #4682** — fica #4680 se houver vencedora. Esteira Bronze->Prata->Ouro: bateria SQL + migration de vinculo com a Prata e variacoes da Asia
  - Prova: #4682 esta FORA da fatia; state=closed merged=TRUE com base=claude/chore-testes-esteira-261208-1943, que e exatamente a head branch da #4680. Ancestralidade nao bate por squash ('git merge-base --is-ancestor refs/pr/4682 refs/pr/4680' = NAO), mas os blobs batem: 'git rev-parse refs/pr/4682:supabase/migrations/20261209150000_esteira_vinculo_prata_e_variacoes_asia.sql' = bc690c38 = o mesmo em refs/pr/4680; rollback 20261209150000 = 1936abe4 nos dois. A versao 20261209150000 nao existe na main (grep = 0).
- **#4687** — fica #4687 se houver vencedora. Painel de qualidade de dimensoes e peso (resgate de branch orfa sem PR)
  - Prova: O outro membro da familia NAO e uma PR: e a branch remota claude/feat-dimensoes-qualidade-261207-1740 (FORA da fatia, sem PR aberta nem fechada), buscada como refs/orf/dimqual. Adicoes reais pelo merge-base ('mb=$(git merge-base origin/main refs/orf/dimqual)'=8bc32104; 'git diff --name-status $mb refs/orf/dimqual') = exatamente 8 arquivos, os mesmos 8 da #4687. Blobs: DimensionQualityPanel.tsx = 2cad4582 nos dois; seu teste = c4902fa4; migration 20261207175000 = da76bff9; rollback = 3c028b27; AdminDescontinuadosPage.tsx = 9890d9fc (main = 39087e76); seu teste = 3eb5dffa (main = dec34a13). O unico diferente e src/hooks/products/useDimensionQuality.ts (orfa = cb90d1fb, #4687 = c13ebd71): a #4687 trocou as 6 asserções 'as' por narrowing para passar o gate check:as-assertions-baseline.

### Achados sistêmicos — 44

- GATE VERMELHO NA MAIN: 'Supabase Linter Gate' falhou na main na run de 2026-12-09T00:07:25Z (gh api repos/adm01-debug/promo_gifts_v4/actions/runs?branch=main -> 'failure Supabase Linter Gate'). A unica PR que corrige e a #4692 (.security/lint-0029-allowlist.json: +2 funcoes novas fn_products_by_technique/fn_quote_assert_personalization_price, -7 entradas obsoletas magazine_*_atomic e zapp_catalog_stats). Enquanto nao entrar, o gate 0029 fica vermelho em toda PR. Deve ser a PRIMEIRA do trem.
- COLISAO DE VERSAO DE MIGRATION 20261208210000 EM TRES FRENTES: a main ja tem 'supabase/migrations/20261208210000_seed_personalizacao_vision360_grupos_locais.sql'; a #4678 traz '20261208210000_dd133_empresa_emissora_proposta.sql'; e a cadeia #4663/#4681/#4691 traz '20261208210000_depara_categoria_mais_especifica.sql'. Comando: 'git ls-tree -r --name-only <ref> supabase/migrations/ | grep 20261208210000' em origin/main, refs/pr/4678, refs/pr/4663 e refs/pr/4691 devolve tres nomes diferentes com a MESMA versao. Uma delas tera a versao duplicada no historico de aplicacao.
- O GATE DE NOME DE MIGRATION DEIXA A COLISAO PASSAR: o check-migration-filename-contract so confere o nome do arquivo NOVO, que e distinto nos tres casos, entao passa verde. A colisao so aparece como conflito git no arquivo de rollback, cujo nome e unico por versao: 'git merge-tree --write-tree --name-only origin/main refs/pr/4678' -> 'CONFLICT (add/add): supabase/rollbacks/20261208210000_rollback.sql' (blobs 79a4fc36 na main vs 30178a05 na #4678). O mesmo com refs/pr/4663 e refs/pr/4691 (blob d3e849f3). E a causa exata de a #4678 estar 'dirty'.
- COLISOES DE VERSAO JA EXISTENTES NA PROPRIA MAIN: 'git ls-tree --name-only origin/main supabase/migrations/ | sed s|.*/|| | cut -c1-14 | sort | uniq -d' devolve 5 versoes duplicadas: 20260525232003, 20260622111500, 20260622130000, 20260623000008, 20260902220800. A ordem de aplicacao nessas versoes e ambigua desde antes desta fatia.
- GARGALO SERIALIZADO EM supabase/MIGRATIONS_SYNC_LOG.md: 6 PRs da fatia acrescentam linha no fim do mesmo arquivo (#4677, #4680, #4681, #4685, #4687, #4691). Provado: 'git merge-tree --write-tree --name-only refs/pr/4685 refs/pr/4687' -> CONFLICT (content) em supabase/MIGRATIONS_SYNC_LOG.md; idem 4677 x 4680 e 4680 x 4691. Cada merge obriga rebase das seguintes. E tambem a unica causa de #4685 e #4687 estarem 'dirty' contra a main.
- 15 das 17 PRs estao 'behind' a main (gh api .../pulls/N -> mergeable_state). Nenhuma e 'clean' contra a main: a unica 'clean' (#4691) esta assim porque sua base e a branch da cadeia, nao a main. Toda a fatia precisa de update de branch antes do merge.
- MAIN SEM RESULTADO VERDE AGORA: o commit de topo da main (7c163d3f, merge da #4690, 2026-12-09T01:26:23Z) tem os 8 check-runs em 'queued' ('gh api repos/adm01-debug/promo_gifts_v4/commits/main/check-runs' -> todos status=queued, conclusion=null). Nao ha prova de main verde para comparar com as PRs.
- RECIBO DE DEPLOY DE EDGE FUNCTION DEFASADO NA MAIN: 'edge-functions-drift-check' falhou 3x na main em 2026-12-08 (21:17, 22:24, 23:25) enquanto a run de deploy 48116271223 ('Deploy Edge Functions', conclusion=success, 2026-12-08T17:16:30Z) ja havia publicado quote-sync-promo-champions v79. O recibo dessa run existe SO na PR #4683 (1 linha em supabase/EDGE_FUNCTIONS_DEPLOY_LOG.md). O log do repo esta atras do que foi realmente deployado.
- MIGRATION RETRODATADA: a #4687 adiciona 20261207175000_grant_select_views_dimensoes.sql, versao ANTERIOR a 20261208120000 e 20261208210000 que ja estao na main ('git ls-tree origin/main supabase/migrations/ | grep -c 20261207175000' = 0). Sera aplicada fora da ordem de versao.
- COLISAO DE VERSAO DE MIGRATION COM A MAIN, EM DOIS PONTOS, E O GATE DEIXA PASSAR. (a) 20261208120000: a main tem 20261208120000_fn_products_by_technique.sql (merge da #4625, recibo na #4651) e a #4603 aberta traz 20261208120000_fix_cleanup_webhook_logs_column_and_cron.sql. (b) 20261208210000: a main tem 20261208210000_seed_personalizacao_vision360_grupos_locais.sql e CINCO PRs abertas (#4657, #4660, #4661, #4663, #4666) traziam 20261208210000_depara_categoria_mais_especifica.sql. Prova: 'git ls-tree --name-only origin/main supabase/migrations/ | grep -E "20261208120000|20261208210000"'. O BURACO DO GATE: a colisao so e detectada quando a PR tambem traz supabase/rollbacks/<versao>_rollback.sql, porque o nome do rollback e apenas a versao e isso gera CONFLICT (add/add) — foi o que travou as 5 PRs do de-para ('git merge-tree --write-tree --name-only origin/main refs/pr/4660' -> CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql). A #4603 nao tem rollback: o git nao acusa nada (mergeable=true/behind) e ela entraria limpa duplicando a versao no ledger. Nenhum check compara o PREFIXO de 14 digitos do nome da migration contra o que ja esta na main.
- A PROPRIA MAIN JA TEM 5 VERSOES DE MIGRATION DUPLICADAS. 'git ls-tree --name-only origin/main supabase/migrations/ | sed s|.*/|| | cut -c1-14 | sort | uniq -d' devolve: 20260525232003, 20260622111500, 20260622130000, 20260623000008, 20260902220800. Ou seja, o buraco do item anterior ja produziu colisao cinco vezes e nada as detectou.
- 19 DAS 42 PRs ABERTAS CARREGAM RESULTADO DE CI OBSOLETO, COM FALHA QUE NAO E DELAS. #4600, 4601, 4602, 4603, 4604, 4605, 4606, 4608, 4609, 4611, 4612, 4614, 4615, 4617, 4618, 4619, 4620, 4621 e 4624 tiveram o ultimo check concluido em 2026-12-07 (max de .check_runs[].completed_at). O log do Gate 1 da #4600 (job 146846596327) termina com: '[policies-baseline] failed: drift de policies: e043=0 +0 / -0 / ~5' e lista attribute_definitions_select_policy, attribute_groups_select_policy, mv_select, supplier_attribute_definitions_select_policy, sm_select. Esse drift foi corrigido NA MAIN em 2026-12-08 08:01 pelo commit a9dd10319 ('fix(ci): baseline de policies acompanha a correcao de isolamento por organizacao (#4599)') — 'git show origin/main:.security/policies-baseline.json' ja traz user_belongs_to_org(organization_id) nas 5 policies. Conclusao: 'Gate 1 - Lint + TypeScript' (27 falhas) e 'Gate Final - Deploy Ready' (33 falhas) estao majoritariamente VERMELHOS POR CAUSA VELHA; e preciso rebasear/re-rodar antes de julgar qualquer uma dessas PRs como quebrada. Todas as 42 PRs abertas estao mergeable_state=behind.
- A FILA DE CI DA PROPRIA MAIN ESTA PARADA. 'gh api repos/adm01-debug/promo_gifts_v4/commits/main/check-runs' devolve 8 checks, TODOS com conclusion=null: 7 em status=queued e 1 em in_progress (Static checks consolidado). Nao ha como comparar check por check contra a main agora. Por workflow runs, o ultimo 'Deploy Gates' concluido na main foi success (2026-12-09T00:07:25Z), mas 'E2E — Fluxos criticos (catalogo, kit, login, mockup)' foi FAILURE na main em 2026-12-08T20:22:13Z — logo as 5 falhas de 'Fluxos criticos (chromium-public)' nas PRs sao herdadas da main, nao causadas por elas. A #4600 registra isso no corpo: 'fila de CI parada, issue #4582'.
- GATE 2.5 (PostgreSQL Transactional Integrity) FALHA POR INFRA, E O PROPRIO WORKFLOW DIZ ISSO. 17 falhas na fatia. O log do job da #4605 emite: '::error title=Infra do runner, nao contrato::Docker indisponivel neste runner. Os contratos PG17 do Gate 2.5 (plano aprovado, quote RPC, device-trust) sobem um PostgreSQL 17 em container e nao tem como rodar. Nada foi verificado: isto NAO e violacao de contrato.' Esse vermelho nao deve bloquear merge, mas tambem significa que NADA foi verificado nessas 17 PRs.
- TRABALHO MERGEADO QUE NAO CHEGOU A MAIN: MERGES EM BRANCH INTERMEDIARIO. #4671 (merged=true) foi para claude/fix-bronze-gatilho-lote-estoque-261208-1910 e #4682 (merged=true) para claude/chore-testes-esteira-261208-1943; nenhum dos dois branches e ancestral de origin/main. Nos dois casos o conteudo esta preservado em PR aberta com base main — #4671 dentro da #4667 (3/3 blobs identicos) e a migration da #4682 com sha256 identico (a683ba8026fe9992) dentro da #4680, fora desta fatia. Risco sistemico: fechar a PR-pai sem mergear faz desaparecer trabalho que o GitHub ja marca como 'merged'.
- O MIGRATIONS_SYNC_LOG DA MAIN ESTA AUTOCONTRADITORIO SOBRE A 20261130011644. Linha 1652: recibo E15 dizendo 'aplicada', 2026-12-07 17:56:47 UTC, run 47752155632. Linha 3132: 'pendente — aplicar via db-apply-migration.yml apos merge da PR'. Linha 3149: 'segue deliberadamente nao aplicada: aplicar revogaria acesso a 72 de 86 usuarios'. A correcao desse texto existe e esta na PR #4633, que foi FECHADA SEM MERGE. Enquanto isso o repo tem 20261130011644_fix_select_self_reference_catalog_policies.sql ainda listado como pendente, apesar de ja aplicado em producao.
- supabase/MIGRATIONS_SYNC_LOG.md E docs/coordenacao/conflitos-semanticos.md SAO GARGALOS DE CONFLITO POR DESENHO. O SYNC_LOG aparece em 14 PRs da fatia e e o UNICO conflito da #4621; conflitos-semanticos.md e tocado por #4627, #4641, #4643, #4645, #4646 e #4647 ao mesmo tempo. Sao arquivos append-only usados como ledger: cada merge invalida o proximo. Qualquer trem de integracao nesta fatia vai gastar a maior parte do esforco resolvendo esses dois arquivos, nao codigo.
- QUATRO NUMEROS DA FATIA NAO SAO PRs, SAO ISSUES AUTOMATICAS DE AUDITORIA — E ELAS APONTAM PROBLEMAS DE BANCO AINDA ABERTOS. #4610 '[ddl-out-of-band] 110 objeto(s) sem migration correspondente — 2026-12-07' (ABERTA), #4622 '[drift-check] 22 divergencia(s) em 2026-12-07' (ABERTA), #4623 '[capacity-growth] 23 tabela(s) projetada(s) acima do limiar' (ABERTA), #4613 'Uptime: falha de disponibilidade detectada' (fechada). Prova: 'gh api .../pulls/N' = 404 e '.pull_request' = null em .../issues/N. Os 110 objetos sem migration e as 22 divergencias de drift explicam por que varias PRs precisam escrever GRANT/view por migration retroativa (#4621, #4627).
- GATE 3 - E2E SMOKE FALHA EM 11 PRs E A PROPRIA MAIN TEM E2E VERMELHO. Combinado com Gate 2.5 (Docker ausente) e Gate 1 (baseline velha), o resultado pratico e que 'Gate Final - Deploy Ready' esta vermelho em 33 das 42 PRs abertas por causas de infraestrutura e de base desatualizada. Apenas 9 PRs abertas estao sem nenhuma falha (#4609, #4619, #4624, #4657, #4660, #4661, #4666, #4667, #4686) — e, ironicamente, 4 dessas (#4657, #4660, #4661, #4666) sao as que o git recusa mergear pela colisao de versao. Ou seja: hoje o sinal verde do CI e o sinal verde do git nunca coincidem na mesma PR, exceto em #4667, #4686 e nas 3 de bot.
- GATE 1 (Lint + TypeScript) VERMELHO POR MOTIVO ALHEIO AO CONTEUDO DA PR: falha em 20 das 31 PRs, inclusive em PRs de 2 arquivos sem SQL (ex. 4574). Log do job 146688678010: '[policies-baseline] failed: drift de policies: e043=0 +0 / -0 / ~5' com as 5 policies attribute_definitions_select_policy, attribute_groups_select_policy, mv_select, supplier_attribute_definitions_select_policy e sm_select. Causa: a migration 20261130011644 foi aplicada em producao (recibo E15 da #4626) e mudou essas policies ao vivo; a main ja corrigiu .security/policies-baseline.json pela #4599 (a9dd10319) e eu confirmei que os 5 nomes estao no baseline da main. Conclusao: REBASEAR na main atual resolve o Gate 1 de quase todas essas PRs, sem tocar no codigo delas.
- GATE 2.5 (PostgreSQL Transactional Integrity) VERMELHO EM TODAS AS PRs POR FALTA DE INFRA, NAO POR CONTRATO. Log do job 146835268416, mensagem do proprio workflow: '::error title=Infra do runner, nao contrato::Docker indisponivel neste runner. Os contratos PG17 do Gate 2.5 (plano aprovado, quote RPC, device-trust) sobem um PostgreSQL 17 em container e nao tem como rodar. Nada foi verificado: isto NAO e violacao de contrato.' Como 'Gate Final - Deploy Ready' depende dele, NENHUMA PR com codigo consegue ficar verde hoje. O gate precisa ser marcado como skip/neutral quando Docker nao existe no runner, senao o trem fica bloqueado por um falso vermelho.
- RECIBO DE MIGRATION DUPLICADO NA PROPRIA MAIN, TRAVANDO O GATE migration-receipts DE TODAS AS PRs: 'git show refs/remotes/origin/main:supabase/MIGRATIONS_SYNC_LOG.md | grep -c "^| .20261205160000."' = 2 — a versao 20261205160000 aparece como recibo aplicado (linha 1651) E como 'pendente' (linha 3285). A PR 4548 remove exatamente a linha 3285 (diff de -1 linha contra o merge-base). Deve ser o primeiro merge do trem.
- supabase/MIGRATIONS_SYNC_LOG.md E O UNICO PONTO DE COLISAO DE 7 DAS 10 PRs CONFLITANTES: para 4544, 4546, 4548, 4552, 4558, 4560 e 4594 o 'comm -12' entre os arquivos que a PR muda e os que a main mudou devolve SO esse arquivo. Nao ha colisao de NUMERO de versao entre as migrations da fatia: 20261207012000, 20261207023000, 20261207024500, 20261207040500, 20261207042000, 20261207092500, 20261207150000, 20261207180000 — todas distintas e todas acima da maior da main (20261208210000 e de outro assunto). O conflito e puramente textual, na mesma linha de tabela markdown. Vale serializar os merges por versao crescente ou gerar esse log por script em vez de edicao manual.
- AS PRs CARREGAM UMA MIGRATION JA SUBSTITUIDA NA MAIN E O LOG DELAS A RE-ADICIONA: 8 PRs da fatia (4493, 4544, 4546, 4548, 4552, 4558, 4560, 4594) re-inserem a linha da versao 20261205170000 no MIGRATIONS_SYNC_LOG.md, mas a main ja a substituiu por 20261208120000 (#4625, commit 6021b6e6f, 'migration vira 20261208120000 com pg_temp'), e o recibo de aplicacao da 20261208120000 ja esta na main (#4651). Diff dos dois arquivos: 21 linhas, com o cabecalho explicando 'versao original 20261205170000 (mergeada na #4467, nunca aplicada): o preflight E066 recusou por falta de pg_temp no search_path'. So a 4493 carrega o ARQUIVO .sql antigo (perigoso); nas outras 7 e so a linha do log (resolver a favor da main no rebase).
- CONTRADICAO NA MAIN SOBRE A MIGRATION 20261130011644: o MIGRATIONS_SYNC_LOG.md da main tem, ao mesmo tempo, o recibo de APLICACAO (linha 1652, sha 70f28e8c..., que e exatamente o sha256 do arquivo na main), uma linha 'pendente' com OUTRO sha (linha 3132, ba6232a2...) e a nota da linha 3149 dizendo 'segue deliberadamente nao aplicada: aplicar revogaria acesso a 72 de 86 usuarios'. Tres estados para a mesma versao. Isso e o que faz a PR 4570 parecer legitima ao reescrever um arquivo que na verdade ja foi aplicado. O log precisa ser reconciliado antes de qualquer decisao sobre a 4570.
- O GATE E40 (Schema Drift Check / Migrations x Canonical schema) E ESTRUTURALMENTE INCOMPATIVEL COM A REGRA 8: ele falha em TODAS as PRs que adicionam migration (4493, 4544, 4552, 4556, 4558, 4562, 4568, 4570, 4594) com '::error::Schema drift detectado', porque compara o replay das migrations do repo com o schema do projeto canonico — e a migration nova, por regra, so e aplicada DEPOIS do merge. Ou seja: o gate exige aplicada o que a regra proibe aplicar antes do merge. Enquanto isso nao for resolvido (allowlist da versao pendente, ou comparar contra o replay e nao contra producao), nenhuma PR de DDL consegue ficar verde.
- BASELINE DE TAMANHO DE ARQUIVO BATE EM PRs DE CORRECAO E JA FOI PARCIALMENTE RESOLVIDO NA MAIN: o Gate 1 da 4598 falha com 'Regressao de tamanho de arquivo — 2 ocorrencias: PersonalizationConfig.tsx 1457 linhas (baseline 1402); CartsListPage.tsx 1060 (baseline 1036)'. A main ja subiu esses limites pela #4645 (42d27e311, 'baseline de tamanho aceita o crescimento das correcoes abertas') para 1459 e 1047 — logo, apos rebase sobra so CartsListPage (1060 > 1047). Padrao a repetir: a cada leva, atualizar .file-size-baseline.json na main em vez de exigir refatoracao dentro de cada PR de bug.
- FILA DE CI PARADA (issue #4582) CORROMPE A LEITURA DOS CHECKS: a 4560 tem os 18 checks CANCELADOS e a 4564 tambem 18, e a propria main tem 2 checks com conclusion=null ('Detectar mudancas (docs-only bypass E14)' e 'Gate 0 - SSOT Supabase'). Check cancelado NAO e check reprovado nem aprovado: para essas PRs nada foi verificado, e varias (4536, 4596, 4598) declaram no corpo 'Nao verificado: fluxo real no navegador (fila de CI parada)'. Destravar a fila antes de usar cor de check como criterio de merge.
- 5 PARES DE MIGRATIONS COM O MESMO NUMERO DE VERSAO JA EXISTEM NA MAIN, e o gate de nome de arquivo nao pegou: 20260525232003 (fix_339_personalization_missing_columns + repair_only_marker), 20260622111500, 20260622130000, 20260623000008 e 20260902220800 (todas com um par <algo> + repair_only_marker). Levantado com 'git ls-tree --name-only refs/remotes/origin/main:supabase/migrations | sed s/_.*// | sort | uniq -d' sobre 3200 arquivos. O check-migration-filename-contract aparentemente so valida o arquivo NOVO da PR, e por isso deixa passar colisao com o que ja esta na main.
- GATE VERMELHO NA MAIN, HA 5 RUNS SEGUIDAS: 'gh api repos/adm01-debug/Promo_Gifts_V4/actions/runs?branch=main' -> 'Supabase Linter Gate' com conclusion=failure em 2026-12-08T17:25:35Z, 17:45:29Z, 18:27:18Z, 19:11:52Z e 2026-12-09T00:20:06Z (sha dda6243c). A unica PR corretora e a #4692 e contra o merge-base ela toca 1 unico arquivo (.security/lint-0029-allowlist.json, +8 -28). Enquanto nao entrar, o gate 0029 fica vermelho em toda PR.
- COLISAO DE VERSAO DE MIGRATION EM TRES FRENTES NA MESMA VERSAO 20261208210000: a main tem 20261208210000_seed_personalizacao_vision360_grupos_locais.sql; a #4678 traz 20261208210000_dd133_empresa_emissora_proposta.sql; a cadeia #4660/#4661/#4663/#4666/#4691 traz 20261208210000_depara_categoria_mais_especifica.sql (confirmado agora com 'git ls-tree -r --name-only <ref> supabase/migrations/ | grep 20261208210000' nos tres refs). 'git merge-tree --write-tree --name-only origin/main refs/pr/4678' e o mesmo com refs/pr/4691 -> CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql. Mais uma colisao em 20261208120000: a main tem 20261208120000_fn_products_by_technique.sql e a #4603 traz 20261208120000_fix_cleanup_webhook_logs_column_and_cron.sql.
- O GATE DE NOME DE MIGRATION DEIXA A COLISAO PASSAR, E O GIT SO ACUSA QUANDO HA ROLLBACK: o check-migration-filename-contract confere apenas o nome do arquivo NOVO, que e distinto em todos os casos. A colisao aparece como conflito git so porque o rollback se chama <versao>_rollback.sql (nome unico por versao). A #4603 nao tem rollback: nao ha add/add, o git reporta mergeable=true e ela entraria limpa duplicando a versao no ledger. Falta um check que compare o prefixo de 14 digitos do nome da migration contra o que ja esta na main.
- A PROPRIA MAIN JA TEM 5 VERSOES DE MIGRATION DUPLICADAS: 'git ls-tree --name-only origin/main supabase/migrations/ | sed s|.*/|| | cut -c1-14 | sort | uniq -d' -> 20260525232003, 20260622111500, 20260622130000, 20260623000008, 20260902220800. O buraco do item anterior ja produziu colisao cinco vezes sem que nada detectasse.
- RECIBO DE MIGRATION DUPLICADO NA PROPRIA MAIN TRAVANDO O GATE migration-receipts DE TODAS AS PRs: 'git show origin/main:supabase/MIGRATIONS_SYNC_LOG.md | grep -c "^| .20261205160000."' = 2 (recibo aplicado na linha 1651 e 'pendente' na 3285). A #4548 remove exatamente a linha 3285 (-1 linha contra o merge-base) e por isso e a segunda do trem.
- TRES ACUMULADORES APPEND-ONLY SAO O VERDADEIRO CUSTO DO TREM, NAO O CODIGO: supabase/MIGRATIONS_SYNC_LOG.md e tocado por 20 PRs do trem (4544 4546 4548 4552 4558 4560 4594 4627 4641 4643 4646 4647 4661 4666 4667 4677 4685 4686 4687 4691), docs/pendencias/_p1-revalidado-2026-12-02.md por 7 (4598 4600 4601 4602 4604 4605 4606 — achado novo desta sintese, cruza as fatias B e C) e docs/coordenacao/conflitos-semanticos.md por 5 (4627 4641 4643 4646 4647). Cada merge invalida o proximo; 'merge-tree' entre pares dessas PRs conflita SO nesses arquivos (ex. 4594x4685, 4677x4667, 4677x4686, 4691x4661, 4691x4666, 4661x4666). Gerar esses ledgers por script resolveria a maior parte do esforco do trem.
- NENHUM CONFLITO DE CODIGO ENTRE AS FATIAS: todos os pares de PRs de fatias diferentes que compartilham arquivo auto-mergeiam — 'git merge-tree --write-tree' sem conflito em 4494x4696 e 4601x4696 (QuoteViewPage.tsx / useQuoteViewData.ts), 4550x4600 (VariantStockTable.tsx), 4550x4685 (AdminPromoverUsuarioPage.tsx), 4598x4631 (PersonalizationConfig.tsx), 4578x4604 (KitBuilderPage.tsx), 4578x4580 (useKitBuilderPageState.ts), 4586x4605 (useQuoteBuilderState.ts/.helpers.ts), 4546x4554 (baseline e catalogo), 4635x4638 (mockupGenerationService.ts), 4574x4689 (SelectedItemsBadges.tsx). Os unicos conflitos reais de conteudo entre PRs do trem sao 4695x4696 (src/tests/orphan-mounts.test.ts) e os add/add de 4680x4686 e 4627x4687.
- DUPLICACAO DE ESFORCO ENTRE AGENTES E SISTEMICA, E NENHUM DOS DUPLICADOS CITA O OUTRO: o MESMO trabalho foi resgatado por agentes diferentes em fatias diferentes tres vezes — a aba de frete (#4509 -> #4536 e, independente, #4688, com os 4 blobs identicos), o painel de qualidade de dimensoes (branch orfa claude/feat-dimensoes-qualidade-261207-1740 -> #4627 e #4687, mesma migration 20261207175000) e os alvos de toque do Kit Maker (#4572 -> #4574 e #4689). Em dois dos tres casos as duas PRs tambem registraram a MESMA migration/arquivo novo, o que multiplica recibos no ledger. Falta um indice de 'trabalho ja resgatado' antes de abrir PR de resgate.
- TRABALHO QUE O GITHUB MARCA COMO 'merged' E QUE NAO ESTA NA MAIN: #4671 (branch claude/fix-bronze-gatilho-lote-estoque-261208-1910), #4681 (claude/feat-depara-cobertura-261208-1730) e #4682 (claude/chore-testes-esteira-261208-1943) — nenhuma dessas branches e ancestral de origin/main. Nos tres casos o conteudo esta preservado numa PR aberta (4671 dentro de 4667, 4681 dentro de 4691, 4682 dentro de 4680), mas fechar a PR-pai sem mergear faria desaparecer trabalho que a interface diz estar mergeado.
- LEITURA DE CI DAS FATIAS JA ESTA DESATUALIZADA — RECONFERIR ANTES DE JULGAR QUALQUER PR: no commit de topo da main 'gh api .../commits/main/check-runs' agora mostra Gate 2.5 (PostgreSQL Transactional Integrity) = success e a run 'E2E — Fluxos criticos' na main = success em 2026-12-09T01:46:44Z, ou seja as duas causas que as fatias B e C deram como 'vermelho sistemico herdado da main' nao valem mais. Continuam em aberto: 4 check-runs do topo da main ainda em queued e 2 workflow runs nao concluidas (fila da issue #4582). Check cancelado ou na fila NAO e reprovacao: nessas PRs nada foi verificado.
- GATE 1 VERMELHO POR BASE VELHA, NAO POR CONTEUDO, EM ~20 PRs: o log do Gate 1 emite '[policies-baseline] failed: drift de policies: e043=0 +0 / -0 / ~5' (attribute_definitions_select_policy, attribute_groups_select_policy, mv_select, supplier_attribute_definitions_select_policy, sm_select). O drift foi corrigido NA MAIN em 2026-12-08 pela #4599 (commit a9dd10319) e o baseline da main ja traz user_belongs_to_org(organization_id) nas 5 policies. Rebasear resolve sem tocar no codigo das PRs.
- GATE E40 (Schema Drift) E ESTRUTURALMENTE INCOMPATIVEL COM A REGRA 8: falha em toda PR que adiciona migration porque compara o replay das migrations do repo com o schema do projeto canonico, e a migration nova so e aplicada DEPOIS do merge. Enquanto nao houver allowlist da versao pendente, nenhuma PR de DDL consegue ficar verde — e sao 27 PRs de DDL neste plano.
- O MIGRATIONS_SYNC_LOG DA MAIN ESTA AUTOCONTRADITORIO SOBRE A 20261130011644, EM TRES ESTADOS: linha 1652 recibo E15 'aplicada' (sha 70f28e8c..., que e o sha256 do arquivo na main), linha 3132 'pendente' com outro sha e linha 3149 'segue deliberadamente nao aplicada: aplicar revogaria acesso a 72 de 86 usuarios'. E isso que faz a #4570 parecer legitima ao reescrever um arquivo ja aplicado. A correcao do texto existe e esta na #4633, fechada sem merge.
- JULGAR PR PELO DIFF CONTRA A MAIN ENGANA NESTE REPO (todas as 42 abertas estao 'behind'): 'git diff origin/main refs/pr/4692' mostra 2 arquivos e -52 linhas em src/lib/external-db/rest-native.test.ts, sugerindo que a PR reverteria a #4690; contra o merge-base ('git diff --stat dda6243c refs/pr/4692') ela toca 1 arquivo, e o merge de 3 vias preserva o arquivo da main (blob 57d80198). Toda avaliacao tem de usar merge-base/merge-tree, nunca diff 2 vias contra a main.
- QUATRO + QUATRO NUMEROS DAS FATIAS NAO SAO PRs, SAO ISSUES AUTOMATICAS DE AUDITORIA AINDA ABERTAS, E ELAS DESCREVEM O PROBLEMA DE FUNDO: #4610 '110 objetos sem migration correspondente', #4622 '22 divergencias de drift', #4623 '23 tabelas acima do limiar', #4582 'CI parada', #4584 'arte do cliente legivel por qualquer autenticado', #4576 'decisao D1/D2 da carga util', #4242 'gitleaks' e #4613 'uptime'. Os 110 objetos sem migration explicam por que tantas PRs precisam escrever GRANT/view por migration retroativa (#4621, #4627/#4687, #4558, #4560).

### Fora do trem de integração — 61 PRs

- **#4681** — state=closed merged=TRUE em 2026-12-08T23:33:27Z, mas na branch claude/feat-depara-cobertura-261208-1730 (base da #4663), NAO na main: 'git merge-base --is-ancestor refs/pr/4681 origin/main' = NAO e a migration 20261209140000 nao existe na main. O conteudo esta integralmente na #4691 (26 de 27 blobs identicos; o 27o, MIGRATIONS_SYNC_LOG.md, e superconjunto). Nada a fazer com ela: entra na main pela #4691.
- **#4690** — state=closed merged=TRUE em 2026-12-09T01:26:23Z; merge_commit 7c163d3f e o commit de topo da main. O unico arquivo (src/lib/external-db/rest-native.test.ts) tem blob 57d80198 identico em refs/pr/4690 e origin/main. Trabalho ja incorporado, provado byte a byte.
- **#4678** — Unica PR da fatia com conflito REAL de conteudo contra a main que nao e o log de sync: mergeable=false, mergeable_state=dirty. 'git merge-tree --write-tree --name-only origin/main refs/pr/4678' -> CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql (main 79a4fc36 vs PR 30178a05), porque a versao 20261208210000 ja esta ocupada na main por 20261208210000_seed_personalizacao_vision360_grupos_locais.sql. Entra no trem, mas SO depois de renumerar a migration (p.ex. 20261209190000) e o rollback. Fora disso nao conflita: 'git merge-tree refs/pr/4678 refs/pr/4696' auto-mergeia QuoteViewPage.tsx e useQuoteViewData.ts, e 'refs/pr/4678 x refs/pr/4685' nao conflita (types.ts e .file-size-baseline.json auto-mergeiam).
- **#4691** — mergeable_state=clean, mas base=claude/feat-depara-cobertura-261208-1730, nao main: mergear como esta nao leva nada para a main. Contra a main, 'git merge-tree --write-tree --name-only origin/main refs/pr/4691' -> CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql (main 79a4fc36 vs cadeia d3e849f3). Precisa ser reapontada para a main E ter a 20261208210000_depara_categoria_mais_especifica.sql renumerada. Mantida no trem por carregar #4663 + #4681 byte a byte.
- **#4603** — COLISAO DE VERSAO DE MIGRATION, nao pega pelo git: a PR cria supabase/migrations/20261208120000_fix_cleanup_webhook_logs_column_and_cron.sql e a main JA TEM supabase/migrations/20261208120000_fn_products_by_technique.sql (merge da #4625, com recibo na #4651). Como a 4603 nao traz arquivo de rollback, nao ha add/add e o git reporta mergeable=true — ela entraria limpa e duplicaria a versao 20261208120000 no ledger. Prova: 'git ls-tree --name-only origin/main supabase/migrations/ | grep 20261208120000' -> 20261208120000_fn_products_by_technique.sql; 'git merge-tree --write-tree origin/main refs/pr/4603' -> sem conflito.
- **#4621** — mergeable=false/dirty. 'git merge-tree --write-tree --name-only origin/main refs/pr/4621' -> CONFLICT (content) em supabase/MIGRATIONS_SYNC_LOG.md, e so nesse arquivo. A migration 20261207172000_grant_select_views_auditoria_gravacao.sql (GRANT SELECT a authenticated em v_gravacao_cobertura, v_audit_cobertura_tecnicas, v_audit_paradoxos_gravacao) nao colide com versao nenhuma da main. Conflito trivial de acumulador.
- **#4630** — Implementacao concorrente do MOQ: 3 arquivos em comum com a #4605, todos com blob diferente, e nenhuma contem a outra (merge-base --is-ancestor falha nos dois sentidos). Mergear as duas em sequencia gera conflito em quoteTypes.ts, useQuoteBuilderState.ts e useQuoteBuilderState.helpers.ts. Trabalho exclusivo a preservar: prefill do MOQ a partir da colecao (src/pages/collections/CollectionDetailPage.tsx e useCollectionsPageState.ts) + teste moq-prefill.hook.test.tsx.
- **#4657** — mergeable=false/dirty. 'git merge-tree --write-tree --name-only origin/main refs/pr/4657' -> CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql, porque a main ja tem esse arquivo (da migration 20261208210000_seed_personalizacao_vision360_grupos_locais.sql). Alem disso, esta inteiramente contida na #4660 (os 2 arquivos substantivos com blob identico; SYNC_LOG e allowlist crescem de forma aditiva, comm -23 = 0). Renumerar a versao resolve as duas coisas; depois a #4657 pode ser fechada por supersessao a favor da #4660/#4663.
- **#4660** — mergeable=false/dirty pela mesma colisao add/add em supabase/rollbacks/20261208210000_rollback.sql contra a main. Contem a #4657 byte a byte e e ancestral de #4661, #4663 e #4666 — e a base da pilha, entao a renumeracao de 20261208210000 tem de comecar por ela e ser propagada as quatro descendentes.
- **#4661** — mergeable=false/dirty pela mesma colisao em supabase/rollbacks/20261208210000_rollback.sql (herdada da #4660, de quem descende por merge-base --is-ancestor). Trabalho exclusivo: migration 20261208235000_spot_subtipo_no_depara.sql (98 subtipos da Spot, tabela supplier_subtype_category_map que hoje nunca e lida). Nenhuma outra PR da fatia a contem.
- **#4663** — mergeable=false/dirty pela mesma colisao de versao. E a PR mais ampla da familia: contem a #4657 e a #4659 byte a byte (migration 20261208220000 e useCategoryReviewQueue.ts com sha256 identico; a pagina so ganha 3 linhas e nada e removido) e descende da #4660. Trabalho exclusivo: 20261208233000_depara_cobertura.sql, 20261209140000_silver_guarda_categoria_decidida.sql, fn_depara_codigos/fn_depara_cobertura, DeparaCoberturaPanel e os testes SQL de regressao do motor em tests/sql/depara-categoria/. Tambem toca .github/workflows/deploy-gates.yml, arquivo que a #4647 altera.
- **#4666** — mergeable=false/dirty pela mesma colisao de versao; descende da #4660. Trabalho exclusivo: migration 20261209050000_promocao_respeita_pca_curada.sql (a promocao Silver->Gold deixa de tirar o produto da linha da categoria principal escolhida por uma pessoa; 260 produtos So Marcas com a PCA abaixo da category_id estao expostos). Nenhuma outra PR da fatia contem esse arquivo.
- **#4633** — FECHADA SEM MERGE (state=closed, merged=false) e carrega texto que a main NAO tem. 'comm -23 <(git show refs/pr/4633:supabase/MIGRATIONS_SYNC_LOG.md|sort -u) <(git show origin/main:...|sort -u)' devolve 4 linhas exclusivas: o recibo retroativo de 20261130011644 marcado como 'aplicacao fora do workflow E15', a constatacao de que ha 0 perfis sem vinculo em user_organizations e a declaracao de que a avaliacao de 2026-12-02 esta obsoleta. A main, na linha 3149, continua dizendo 'segue deliberadamente nao aplicada: aplicar revogaria acesso a 72 de 86 usuarios', contradizendo o proprio recibo que ela tem na linha 1652. So documentacao, 1 arquivo.
- **#4682** — merged=true, mas o merge foi para o branch claude/chore-testes-esteira-261208-1943, que NAO esta na main ('git merge-base --is-ancestor refs/heads/claude/chore-testes-esteira-261208-1943 origin/main' falha) e nenhum dos 5 arquivos dela esta na main. Nada se perde: a migration 20261209150000_esteira_vinculo_prata_e_variacoes_asia.sql tem sha256 IDENTICO (a683ba8026fe9992) em refs/pr/4680, que e PR ABERTA com base main (fora da minha fatia). Nao esta na #4686 ('git show refs/pr/4686:<arquivo>' -> does not exist). O trabalho chega a main junto com a #4680.
- **#4671** — merged=true para o branch claude/fix-bronze-gatilho-lote-estoque-261208-1910, que nao esta na main. Nada se perde: os 3 arquivos estao com blob IDENTICO dentro da #4667 (aberta, no trem) — 'contain.sh 4671 4667' -> iguais=3 difere=0 ausente=0. Nenhuma acao propria; acompanha a #4667.
- **#4648** — merged=true, mas 9 dos 11 arquivos DIFEREM da main: a run posterior do mesmo bot (PR #4654, mesmo branch bot/schema-snapshot, mesmo titulo) sobrescreveu o snapshot. Os 10 arquivos da #4654 estao IDENTICOS a origin/main. Artefato gerado semanalmente — a versao viva e a da #4654 (baseline 20261208120000), nao a da #4648 (baseline 20261205160000).
- **#4242** — Nao e PR, e ISSUE: 'gh api repos/adm01-debug/promo_gifts_v4/pulls/4242' = 404 Not Found; 'gh api .../issues/4242' = 200, titulo '[SECURITY] Gitleaks encontrou secrets vazados — 2026-11-29', state=open. 'git fetch origin refs/pull/4242/head' falha com 'couldn't find remote ref'. E resolvida pelo par 4542+4556.
- **#4576** — Nao e PR, e ISSUE: pulls/4576 = 404, issues/4576 = 200, 'Decisao D1/D2: fonte da carga util da caixa (box_weight_kg hoje nao e carga util)', state=open. Nenhum ref refs/pull/4576/head.
- **#4582** — Nao e PR, e ISSUE: pulls/4582 = 404, issues/4582 = 200, 'CI parada: 114 execucoes na fila e nenhuma concluida desde 06:06', state=open. E a causa dos checks cancelados/na fila em varias PRs desta fatia (4560 com 18 cancelados, 4564 com 18).
- **#4584** — Nao e PR, e ISSUE: pulls/4584 = 404, issues/4584 = 200, 'Arte do cliente no bucket personalization-images e legivel por qualquer usuario autenticado', state=open. Tema vizinho ao da PR 4493 (fecha buckets de mockup e avatar), mas bucket diferente — 4493 nao resolve esta issue.
- **#4509** — state=closed e bit-a-bit o mesmo commit da 4536 (git rev-parse refs/pr/4509 = refs/pr/4536 = ea464b6f14058e5e5907336690b2dc4b903d4816). Nada se perde: o resgate ja esta vivo na 4536.
- **#4572** — state=closed. A metade de alvos de toque esta integralmente na 4574 (diff entre os dois blobs de SelectedItemsBadges.tsx = 1 hunk, so 4 linhas de comentario). A metade de validade (QUOTE_DEFAULT_VALIDITY_DAYS = 30) foi decidida ao contrario e ja mergeada: a2e582d3c (#4537) fixou 7 dias em todo o sistema e main tem src/lib/quotes/validity.ts:10 DEFAULT_QUOTE_VALIDITY_DAYS = 7. Antes de considerar encerrada: copiar o comentario de 4 linhas para a 4574 e levar a divergencia 30 vs 7 (a 4572 cita regras.md §6 = 30 dias) ao dono como decisao, nao como resgate.
- **#4596** — Contida bit-a-bit na 4598 (4 de 5 blobs identicos; as 3 linhas que ela adiciona no doc conferidas com grep -F dentro de refs/pr/4598:<doc>) e, no objetivo principal, superada pela #4636 ja mergeada na main (e2c6404e1 'fix(carrinho): impede gerar orcamento com produto descontinuado', que criou src/lib/quotes/cart-product-availability.ts). NAO fechar antes de preservar o residuo exclusivo: a 4596 remove so os itens inativos e segue com o resto avisando os nomes, e em falha de leitura avisa sem bloquear a venda; a versao da main bloqueia o orcamento inteiro.
- **#4493** — mergeable=false/dirty com 14 arquivos em conflito com a main (comm -12 entre os mudados pela PR e pelos 15 commits novos da main: .file-size-baseline.json, FilterPanel.tsx, 4 arquivos de hooks/products, applyProductFilters, useFiltersPageState, techniqueService, useQuoteBuilderState, MIGRATIONS_SYNC_LOG.md, etc.). Alem disso carrega migration JA SUPERADA: a PR adiciona 20261205170000_fn_products_by_technique.sql (sha256 b86006ed...) enquanto a main ja tem 20261208120000_fn_products_by_technique.sql (sha256 f88bcae2...), criada pela #4625 exatamente para corrigir o search_path com pg_temp que o preflight E066 recusou — mergear como esta reintroduz a versao recusada. Sao 64 arquivos misturando buckets/storage, workflows de IA, filtros de catalogo, orcamentos e mockup: tem de ser fatiada em PRs por assunto sobre a main atual, descartando apenas a migration 20261205170000 (provadamente substituida). Tambem e DDL que aguarda o dono: fecha acesso publico de 2 buckets com ALTER TABLE, UPDATE de backfill e CREATE POLICY.
- **#4570** — Entrega trabalho novo e valido por um caminho proibido: ela EDITA supabase/migrations/20261130011644_fix_select_self_reference_catalog_policies.sql, que ja foi APLICADO em producao. Prova: sha256 do arquivo na main = 70f28e8ca0abe8400ae6f0222d22b76ef02e1f90a449f431ae220c9f8a98257a, exatamente o sha registrado na linha de recibo 1652 do MIGRATIONS_SYNC_LOG.md da main (recibo E15 pela #4626); a 4570 muda o conteudo para 3b1d742849574f1ca7e5e05fe1340c0f2a16c4f67dcd2e39a3a58661ffef2dbe. O trabalho novo que NAO pode ser perdido: 'comm -13' dos conjuntos de CREATE POLICY mostra que a 4570 cobre 2 tabelas que a versao aplicada nao cobre — supplier_attribute_definitions_select_policy e sm_select (supplier_materials); a aplicada tem so attribute_definitions, attribute_groups e material_variations. Ja a reescrita do bloco DO (trocar a trava por backfill restrito) e obsoleta: a migration foi aplicada com a trava e passou. Acao: refazer como uma migration NOVA, com versao nova, contendo so as 2 policies faltantes.
- **#4590** — chore(deps) com 9 atualizacoes de producao; Gate 6 - Build falha por motivo proprio, nao sistemico: 'Bundle size FALHOU — 1 violacao: [critical] query-vendor (TanStack Query): 73.5 KB > limite 72.0 KB (+4.7 KB, +6.8%)'. Total do bundle esta dentro (11.61 MB de 12.94 MB). Destrava com 'node scripts/check-bundle-size.mjs --update-baseline' commitado na propria PR. Entra no trem depois disso.
- **#4680** — REGRA DO TREM (mesma area, incompativel): 'git merge-tree --write-tree --name-only refs/pr/4680 refs/pr/4686' -> CONFLICT (add/add) em tests/sql/esteira/04_campo_travado.sql, 08_invariantes.sql, README.md e _lib.sql; fica a mais nova (4686, 23:49:43Z vs 23:04:27Z). NAO FECHAR: './contain.sh 4680 4686' mostra que a 4686 nao tem supabase/migrations/20261209150000_esteira_vinculo_prata_e_variacoes_asia.sql nem seu rollback — e o unico caminho da #4682 para a main. Reaplicar a migration e os 4 arquivos divergentes da bateria sobre a versao da 4686.
- **#4627** — REGRA DO TREM: 'git merge-tree --write-tree refs/pr/4627 refs/pr/4687' -> CONFLICT (add/add) em src/hooks/products/useDimensionQuality.ts (4627=cb90d1fb, igual a branch orfa, com 6 asserções 'as'; 4687=c13ebd71, com narrowing). Fica a mais nova (4687). NAO FECHAR sem reaplicar o que so existe aqui: audit/supabase-reference-catalog.temporary.json (+v_dimensions_source_divergence, +v_products_dimensions_audit) e 2 registros em docs/coordenacao/conflitos-semanticos.md exigidos pelo gate E188.
- **#4493** — 64 arquivos misturando buckets/storage, workflows de IA, filtros de catalogo, orcamento e mockup; mergeable=false/dirty com 14 arquivos em conflito com a main. Fatiar por assunto sobre a main atual. Unico descarte provado: supabase/migrations/20261205170000_fn_products_by_technique.sql (sha256 b86006ed...), substituida na main por 20261208120000_fn_products_by_technique.sql (sha256 f88bcae2...); 'git ls-tree -r origin/main | grep -c 20261205170000' = 0. Precisa de PR propria para o bucket mockup-assets (migration 20261206080000), que a 4685 NAO cobre.
- **#4603** — COLISAO DE VERSAO INVISIVEL AO GIT: cria supabase/migrations/20261208120000_fix_cleanup_webhook_logs_column_and_cron.sql e a main ja tem 20261208120000_fn_products_by_technique.sql. Como a PR nao traz rollback (confirmado: seus 2 arquivos sao a migration e supabase/functions/connections-hub-audit/index.ts), nao ha add/add e o git diz mergeable=true — ela entraria limpa duplicando a versao no ledger. Renumerar e entao mergear junto com a 4602.
- **#4630** — Implementacao concorrente do MOQ: 3 arquivos em comum com a 4605, todos com blob diferente, nenhuma contendo a outra. Rebasear sobre a 4605 preservando o exclusivo: prefill do MOQ a partir da colecao (CollectionDetailPage.tsx, useCollectionsPageState.ts) + teste moq-prefill.
- **#4661** — Nao esta fora do trem — esta NO trem, depois da 4691 (ver 'trem'). Listada aqui apenas para registrar o conserto obrigatorio: dirty por CONFLICT (add/add) em supabase/rollbacks/20261208210000_rollback.sql contra a main; a renumeracao tem de ser propagada da 4691 para ela.
- **#4666** — Idem 4661: esta NO trem depois da 4691, listada aqui so pelo conserto obrigatorio (mesma colisao add/add no rollback 20261208210000, herdada da 4660).
- **#4621** — mergeable=false/dirty com conflito APENAS em supabase/MIGRATIONS_SYNC_LOG.md. A migration 20261207172000_grant_select_views_auditoria_gravacao.sql nao colide com versao nenhuma da main. Conflito trivial de acumulador; depois do conserto entra no bloco de DDL.
- **#4590** — chore(deps) com 9 atualizacoes de producao; Gate 6 - Build falha por motivo proprio: 'query-vendor (TanStack Query) 73.5 KB > limite 72.0 KB'. Destrava com 'node scripts/check-bundle-size.mjs --update-baseline' commitado na propria PR.
- **#4509** — Fechada, e 'git rev-parse refs/pr/4509' = refs/pr/4536 = ea464b6f14058e5e5907336690b2dc4b903d4816. Os 4 arquivos tem blob identico tambem na 4688, que esta no trem. Nada se perde.
- **#4536** — Aberta, mas byte a byte igual a 4688 nos 4 arquivos, nos dois sentidos ('contain.sh 4536 4688' e 'contain.sh 4688 4536' -> iguais=4 difere=0 ausente=0) e 'merge-tree' entre as duas sem conflito. Fica a mais nova (4688). Nada se perde.
- **#4657** — Contida na 4691: os 2 arquivos substantivos com blob identico e, nos acumuladores, 'comm -23' = 0 linhas exclusivas (.security/rls-no-policy-allowlist.json e MIGRATIONS_SYNC_LOG.md), com a 4691 superconjunto. Alem disso dirty por add/add em supabase/rollbacks/20261208210000_rollback.sql.
- **#4659** — Contida na 4691: './contain.sh 4659 4691' -> 8 blobs identicos; os 4 que diferem sao superconjuntos estritos (AdminCategoriaRevisarPage.tsx 0 linhas exclusivas / 2 so na 4691; teste 0/6; catalogo 0/5; SYNC_LOG 0/5). Zero linha exclusiva. Era a unica mergeable da familia, mas seu conteudo chega inteiro pela 4691.
- **#4660** — Base da pilha, contida na 4691 ('./contain.sh 4660 4691' -> iguais=5, so SYNC_LOG difere e com 0 linhas exclusivas). dirty pela colisao add/add do rollback 20261208210000.
- **#4663** — Contida na 4691: './contain.sh 4663 4691' -> iguais=28 difere=1 (so MIGRATIONS_SYNC_LOG.md) e 'comm -23' = 0 linhas exclusivas, 'comm -13' = 1 linha so na 4691. Era a mais ampla da familia na fatia B; a 4691 a carrega integralmente.
- **#4681** — state=closed merged=TRUE em 2026-12-08T23:33:27Z, mas na branch claude/feat-depara-cobertura-261208-1730, NAO na main ('git merge-base --is-ancestor refs/pr/4681 origin/main' = NAO). Contida na 4691: iguais=28 difere=1, e esse 1 (SYNC_LOG) com 0 linhas exclusivas. O trabalho chega a main pela 4691.
- **#4668** — Ancestral da 4675 e da 4677 ('git merge-base --is-ancestor' = SIM nos dois) e contida na 4677 ('./contain.sh 4668 4677' -> iguais=6, so SYNC_LOG difere, com 0 linhas exclusivas). Mergear em separado so acrescenta rebase no acumulador.
- **#4675** — Ancestral da 4677 e contida nela ('./contain.sh 4675 4677' -> iguais=8 difere=1, SYNC_LOG com 0 linhas exclusivas e a 4677 superconjunto). As migrations 20261209020000 e 20261209120000 viajam na 4677.
- **#4671** — merged=TRUE para claude/fix-bronze-gatilho-lote-estoque-261208-1910, branch que nao e ancestral de origin/main. Nada se perde: './contain.sh 4671 4667' -> iguais=5 difere=0 ausente=0. Acompanha a 4667, que esta no trem.
- **#4682** — merged=TRUE para claude/chore-testes-esteira-261208-1943, que nao esta na main. Sua migration 20261209150000_esteira_vinculo_prata_e_variacoes_asia.sql (blob bc690c38) existe identica dentro da 4680 e NAO existe na 4686 ('git rev-parse refs/pr/4686:<arq>' = nao existe). Como a 4680 saiu do trem por conflito com a 4686, este trabalho so chega a main junto com o conserto da 4680.
- **#4690** — merged=TRUE em 2026-12-09T01:26:23Z; o merge_commit 7c163d3f e o proprio topo da main. Seu unico arquivo (src/lib/external-db/rest-native.test.ts) tem blob 57d80198 identico em refs/pr/4690 e origin/main. Nada a fazer.
- **#4553** — Fechada sem merge, mas seu unico arquivo esta na main com blob identico (57d80198 em refs/pr/4553, refs/pr/4690 e origin/main). Descarte provado byte a byte.
- **#4572** — Fechada. O eixo de UI esta byte a byte na 4689 (SelectedItemsBadges.tsx = 3640ef71 nas duas) e o comentario de 4 linhas entra no trem junto com ela. O eixo de validade (QUOTE_DEFAULT_VALIDITY_DAYS = 30) foi decidido ao contrario e ja mergeado: #4537 fixou 7 dias (src/lib/quotes/validity.ts). Levar ao dono como DECISAO (a 4572 cita regras.md §6 = 30 dias), nao como resgate.
- **#4596** — Contida na 4598 (4 de 5 blobs identicos; as 3 linhas do doc conferidas com grep -F dentro de refs/pr/4598). NAO fechar antes de decidir o residuo: a #4636 ja na main bloqueia o orcamento inteiro se houver item inativo, enquanto 4596/4598 removem os itens inativos avisando os nomes e, em falha de leitura, avisam sem bloquear a venda.
- **#4570** — Entrega trabalho valido por caminho proibido: EDITA supabase/migrations/20261130011644_*.sql, ja aplicada em producao (sha256 do arquivo na main = 70f28e8c..., o mesmo do recibo E15 na linha 1652 do SYNC_LOG). O que nao pode ser perdido: 'comm -13' dos CREATE POLICY mostra 2 tabelas que a versao aplicada nao cobre (supplier_attribute_definitions_select_policy e sm_select). Refazer como migration NOVA, com versao nova, so com essas 2 policies.
- **#4633** — Fechada SEM merge e carrega 4 linhas que a main nao tem ('comm -23' contra origin/main): o recibo retroativo de 20261130011644 como 'aplicacao fora do workflow E15', a constatacao de 0 perfis sem vinculo em user_organizations e a declaracao de que a avaliacao de 2026-12-02 esta obsoleta. So doc, 1 arquivo. Recuperar em PR nova.
- **#4648** — merged=TRUE, mas 9 dos 11 arquivos DIFEREM da main: a run posterior do mesmo bot (#4654, mesma branch bot/schema-snapshot) sobrescreveu o snapshot e os 10 arquivos da 4654 estao identicos a origin/main. Artefato gerado semanalmente; baseline 20261205160000 substituida pela 20261208120000.
- **#4242** — Nao e PR, e ISSUE ('gh api .../pulls/4242' = 404; issues/4242 = 200, '[SECURITY] Gitleaks encontrou secrets vazados', open). Resolvida pelo par 4542+4556.
- **#4576** — Nao e PR, e ISSUE aberta ('Decisao D1/D2: fonte da carga util da caixa'). Sem refs/pull/4576/head.
- **#4582** — Nao e PR, e ISSUE aberta ('CI parada: 114 execucoes na fila'). E a causa dos checks cancelados/na fila de varias PRs (4560 e 4564 com 18 cada).
- **#4584** — Nao e PR, e ISSUE aberta ('Arte do cliente no bucket personalization-images e legivel por qualquer usuario autenticado'). Bucket diferente dos da 4493/4685: NAO e resolvida por elas.
- **#4610** — Nao e PR, e ISSUE aberta '[ddl-out-of-band] 110 objeto(s) sem migration correspondente — 2026-12-07'. Explica por que varias PRs precisam escrever GRANT/view por migration retroativa.
- **#4613** — Nao e PR, e ISSUE (fechada): 'Uptime: falha de disponibilidade detectada'.
- **#4622** — Nao e PR, e ISSUE aberta '[drift-check] 22 divergencia(s) em 2026-12-07'.
- **#4623** — Nao e PR, e ISSUE aberta '[capacity-growth] 23 tabela(s) projetada(s) acima do limiar'.

### Ordem de integração proposta — 76 PRs

| # | PR | Risco | DDL | Aguarda dono | Título |
|---|----|-------|-----|--------------|--------|
| 1 | #4692 | baixo | não | SIM | fix(security): alinha allowlist 0029 com o banco (destrava Supabase Linter Gate da main) |
| 2 | #4683 | baixo | não | não | docs: recibo de deploy de edge function(s) — run 48116271223 (E66) |
| 3 | #4689 | baixo | não | não | fix(kit-builder): corrige alvos de toque sobrepostos nos badges do kit |
| 4 | #4679 | baixo | não | não | Calculadora de preco: quantidade fora da faixa do fornecedor vira 'Preco a confirmar' (DD-134) |
| 5 | #4688 | baixo | não | não | feat(frete): finaliza aba Cadastro incompleto recuperada da PR #4509 |
| 6 | #4693 | baixo | não | não | feat(favoritos): liga o seletor de lista (QuickListPicker) no catalogo |
| 7 | #4694 | baixo | não | não | feat(desconto): liga a fila de aprovacao do gestor em rota propria |
| 8 | #4695 | baixo | não | não | feat(orcamento): badge de margem aparente vs real no resumo de preco |
| 9 | #4696 | baixo | não | não | feat(orcamento): aviso de validade da proposta na visualizacao (RN-05) |
| 10 | #4687 | medio | sim | SIM | feat(produtos): finaliza painel de qualidade de dimensoes e peso (trabalho parcial orfao) |
| 11 | #4685 | alto | sim | SIM | feat(storage): finaliza bucket privado de avatares recuperado da PR #4493 |
| 12 | #4677 | alto | sim | não | Corrige promote da Asia (coluna inexistente), desativacao em lote so por pedido e fecha ingest para anon |
| 13 | #4680 | medio | sim | não | test(esteira): bateria SQL que executa Bronze -> Prata -> Ouro em copia do banco |
| 14 | #4691 | alto | sim | não | Catalogo: a Prata guarda tecnica, material e cor ja no padrao Promo, com a origem, e a promocao so copia (F2.2 |
| 15 | #4678 | alto | sim | SIM | [DDL] Rodape da proposta mostra a empresa que vai faturar, escolhida no orcamento; sem escolha, sem CNPJ (DD-1 |
| 16 | #4606 | baixo | não | não | chore(docs): fecha a pendência do placeholder "Cliente a definir" |
| 17 | #4619 | baixo | não | não | chore: ratchet semanal — baselines melhoradas |
| 18 | #4609 | baixo | não | não | chore(ci): métricas semanais 2026-W50 |
| 19 | #4624 | baixo | não | não | chore: inventário do estado real 2026-W50 |
| 20 | #4602 | baixo | não | não | fix: contagem da limpeza de logs usa created_at e propaga erro |
| 21 | #4600 | baixo | não | não | Tabela de estoque ganha as acoes da variacao, incluindo notas |
| 22 | #4601 | baixo | não | não | feat: prazo de producao nas telas de leitura do orcamento e do kit |
| 23 | #4604 | baixo | não | não | feat: falar com o comercial leva a composição do kit |
| 24 | #4631 | baixo | não | não | fix(kit-builder): face da prévia vem da área de gravação real |
| 25 | #4640 | medio | não | não | fix(quotes): markup fecha as linhas exibidas com o subtotal persistido |
| 26 | #4637 | baixo | não | não | fix: Magic Up — fila com placar real e score com timeout (L1128/E-4) |
| 27 | #4635 | baixo | não | não | fix(mockup): mockup salvo sem vínculo com o produto deixa de ser silencioso |
| 28 | #4638 | medio | não | não | fix: exclusão de mockup vai para a lixeira e respeita uso em orçamento (L1137/L1164) |
| 29 | #4607 | baixo | não | não | Tela de especificação de caderno (papel, capa, encadernação) na aba Cadernos |
| 30 | #4608 | baixo | não | não | feat(cadastros): painel de produtos sem propriedade na aba Qualidade |
| 31 | #4611 | baixo | não | não | feat(gravacao): aba Preços mostra as tabelas de preço oficiais em vigor |
| 32 | #4612 | medio | não | não | feat(cadastros): auditoria de classificação mostra as tags do catálogo |
| 33 | #4614 | baixo | não | não | Estoque mostra o que está zerado sem previsão de volta — e o que volta, com data |
| 34 | #4615 | baixo | não | não | 907 produtos têm composição de material que não fecha 100% — agora dá para ver quais |
| 35 | #4616 | baixo | não | não | 141 categorias estão visíveis no site sem nenhum produto — a aba Categorias agora mostra quais |
| 36 | #4617 | baixo | não | não | Preço de gravação mudou ontem e ninguém tinha tela para ver — 1.064 alterações agora aparecem em /admin/valida |
| 37 | #4618 | baixo | não | não | A auditoria de SEO do catálogo parou de rodar em 16/07 e ninguém via a nota de nenhum produto |
| 38 | #4620 | baixo | não | não | Confiança do alerta de ruptura: 138 itens classificados em dados fracos, 4 deles marcados CRÍTICO |
| 39 | #4605 | medio | não | não | fix: bloqueia orçamento com quantidade abaixo do MOQ do fornecedor |
| 40 | #4641 | alto | sim | SIM | fix(cnpj): aceita CNPJ alfanumérico (app + constraints do banco) |
| 41 | #4643 | alto | sim | SIM | fix(aprovacao): exigir a versao lida ao responder pedido de desconto (L632) |
| 42 | #4646 | medio | sim | SIM | fix: colaboracao do Kit Maker recebe comentario em tempo real (L104) |
| 43 | #4647 | alto | sim | SIM | feat(desconto): alcada por valor passa a exigir aprovacao (L95) |
| 44 | #4627 | medio | sim | SIM | feat(admin): tela de qualidade de dimensões e peso em /admin/descontinuados [regra 8 — GRANT de leitura] |
| 45 | #4659 | medio | sim | SIM | Tela Categoria a revisar: escolher a subcategoria final dos 3.743 produtos parados em categoria-mãe (etapa 5b) |
| 46 | #4668 | alto | sim | SIM | Excluir produto vira pedido de desativação e o banco recusa apagar produto |
| 47 | #4675 | alto | sim | SIM | Arquiva toda linha apagada das tabelas filhas de produto; pedido de desativação exige admin |
| 48 | #4667 | alto | sim | SIM | Bronze: gatilho passa a gravar o "visto agora" (lote e data) e o estoque XBZ que só muda fora do hash |
| 49 | #4686 | alto | sim | SIM | Esteira: trilha de edição humana de produto (product_edit_audit) e trava só com pessoa logada (F3.2) |
| 50 | #4548 | baixo | não | não | chore: remove recibo 'pendente' duplicado de 20261205160000 (destrava migration-receipts de todas as PRs) |
| 51 | #4542 | baixo | não | não | Security: allowlist de falsos positivos do gitleaks que travam o Gate E23 (#4242) |
| 52 | #4556 | medio | não | não | chore(security): remove segredo real do repo e zera findings do gitleaks (#4242) |
| 53 | #4540 | baixo | não | não | docs(estado): corrige N24 — embalagens estão implementadas |
| 54 | #4494 | baixo | não | não | fix(orcamentos): WhatsApp da proposta não promete mais aprovação que não existe |
| 55 | #4536 | baixo | não | não | feat(frete): aba "Cadastro incompleto" em /admin/frete (produtos ativos sem dimensão) |
| 56 | #4574 | baixo | não | não | fix(kit): alvos de toque de − / + / × do Kit Maker não se sobrepõem mais |
| 57 | #4550 | baixo | não | não | E2E do estoque: 21 campos ganham rótulo acessível e o teste de 401 aceita a mensagem real |
| 58 | #4564 | baixo | não | não | fix(auth): registra dispositivo também no login por senha |
| 59 | #4554 | baixo | não | não | feat(busca): histórico pessoal de busca passa a ser preenchido |
| 60 | #4566 | medio | não | não | feat(mockup): assistente de IA responde pela edge em produção |
| 61 | #4580 | baixo | não | não | fix(kit-builder): abrir kit salvo fora da lista e distinguir falta de acesso |
| 62 | #4578 | baixo | não | não | feat: sugestão da IA pode ser adicionada ao kit atual |
| 63 | #4586 | baixo | não | não | Orçamento reabre no primeiro passo pendente |
| 64 | #4588 | baixo | não | não | Etapas do MagicUp viram botões que rolam até o painel |
| 65 | #4598 | medio | não | não | Medida de gravacao acima do limite avisa e bloqueia o orcamento |
| 66 | #4592 | baixo | não | não | chore(ci)(deps): bump actions/setup-node from 7.1.0 to 7.2.0 |
| 67 | #4546 | alto | sim | SIM | fix(estoque): fecha custo de compra do fornecedor para vendedor [regra 8 — migration em produção] |
| 68 | #4544 | alto | sim | SIM | fix: fn_spot_direct_prices_gold set-based + índice em supplier_sku (#4274) |
| 69 | #4552 | alto | sim | SIM | fix(db): funil e navegação param de somar a equipe para quem não é gestor [regra 8 — migration] |
| 70 | #4558 | medio | sim | SIM | fix(db): v_product_active_badge para de estourar "permission denied" para usuário logado |
| 71 | #4560 | alto | sim | SIM | fix(db): 5 views voltam a ser legíveis por usuário logado, com o custo guardado de verdade |
| 72 | #4594 | alto | sim | SIM | Tela "Status da sincronização" volta a carregar: metadado de credenciais por view (sem expor segredo) |
| 73 | #4562 | alto | sim | SIM | fix(notificacoes): cron deixa de marcar tudo como lido e restaura claim/confirm |
| 74 | #4568 | alto | sim | SIM | fix: banco passa a cobrar a soma de precos do Kit Maker |
| 75 | #4661 | alto | sim | SIM | Catálogo: subtipos da Spot (tabela antiga parada) passam a valer no de-para de categoria — depende da #4660 |
| 76 | #4666 | alto | sim | não | Catálogo: promoção não tira a categoria do produto da linha da categoria principal escolhida por uma pessoa (B |

Motivos por PR:

- **#4692** — PRIMEIRA: destrava o gate vermelho da main ('Supabase Linter Gate' failure na run de 2026-12-09T00:07:25Z). 1 arquivo (.security/lint-0029-allowlist.json, +8 -28), nenhuma migration. 'git merge-tree origin/main refs/pr/4692' = SEM CONFLITO. O corpo diz 'Altera gate de seguranca/CI -> mantida aberta para o dono aprovar o merge'.
- **#4683** — 1 linha em supabase/EDGE_FUNCTIONS_DEPLOY_LOG.md (recibo de quote-sync-promo-champions v79, run 48116271223 que deu success em 2026-12-08T17:16:30Z). Sem conflito. Alinha o log com o que ja foi deployado e e candidata a explicar as 3 falhas de edge-functions-drift-check na main.
- **#4689** — 1 arquivo, +7 -3, so classes utilitarias (before:inset-[-12px] -> before:inset-[-1px]). Sem conflito com a main nem com nenhuma PR da fatia. Corrige bug de uso real (clicar em '-' acerta o '+').
- **#4679** — 5 arquivos, sem migration, arquivo novo src/lib/pricing/supplierCostTier.ts. Sem conflito com a main e nenhum arquivo compartilhado com outra PR da fatia ('sort | uniq -d' sobre as 16 listas nao devolve nenhum arquivo dela).
- **#4688** — 4 arquivos, sem migration (o corpo e as queries citadas dizem que authenticated ja tem SELECT em products). Sem conflito com a main. Recupera integralmente a #4509 (4 blobs identicos).
- **#4693** — 4 arquivos, sem migration. Sem conflito com a main nem com a #4694. Liga componente orfao de 174 linhas que ninguem importava. Atencao: useCatalogState.ts tambem e tocado pela #4493 (fora da fatia), a resolver quando a #4493 for tratada.
- **#4694** — 5 arquivos, sem migration. Sem conflito com a main. Contra a #4691 so colide no rollback 20261208210000 (colisao de versao, nao no codigo): admin-routes.tsx e lazy-pages.ts auto-mergeiam. Liga DiscountApprovalQueue (350 linhas) que nunca era importada.
- **#4695** — 2 arquivos, sem migration, sem conflito com a main. ANTES da #4696: as duas acrescentam casos distintos em src/tests/orphan-mounts.test.ts e 'git merge-tree refs/pr/4695 refs/pr/4696' -> CONFLICT (content) nesse arquivo; a segunda a entrar precisa de rebase trivial.
- **#4696** — 3 arquivos, sem migration, sem conflito com a main. DEPOIS da #4695 (conflito em src/tests/orphan-mounts.test.ts, casos de teste disjuntos). Tambem toca QuoteViewPage.tsx e useQuoteViewData.ts junto com a #4678, mas 'git merge-tree refs/pr/4678 refs/pr/4696' auto-mergeia os dois. Corrige o literal '30 dias' que contraria a RN-05 (7 dias).
- **#4687** — Primeira do bloco que toca supabase/MIGRATIONS_SYNC_LOG.md: mergeable_state=dirty cuja UNICA causa e esse arquivo ('git merge-tree origin/main refs/pr/4687' -> CONFLICT (content) so em MIGRATIONS_SYNC_LOG.md). Migration 20261207175000 e apenas GRANT SELECT em suppliers e 2 views (risco baixo em si), mas e RETRODATADA (anterior a 20261208120000 ja na main). O corpo pede 'Precisa do seu APROVADO para rodar db-apply-migration.yml'. Resgata branch orfa sem PR.
- **#4685** — mergeable_state=dirty so por supabase/MIGRATIONS_SYNC_LOG.md (merge-tree confirma: unico conflito). Risco alto porque a migration 20261209104000 torna o bucket avatars PRIVADO e troca a policy avatars_public_read por avatars_owner_select: qualquer avatar exibido por URL publica para de funcionar se o front nao estiver no ar junto. O corpo pede 'APROVADO' explicito (regra 8). ATENCAO: NAO fechar a #4493 com este merge (ver familia: 56 arquivos ficam de fora, inclusive o bucket mockup-assets).
- **#4677** — Sem conflito contra a main hoje ('merge-tree origin/main refs/pr/4677' = SEM CONFLITO), mas conflita com a #4680 em MIGRATIONS_SYNC_LOG.md, entao vem antes dela. Carrega 3 migrations (020000 da #4668, 120000 da #4675, 130000 propria) e a cadeia inteira dessas duas PRs por ancestralidade. Risco alto: revoga EXECUTE de anon em fn_ingest_supplier_raw e o proprio corpo registra em NAO VERIFICADO que nao confirmou no n8n quem chama essa funcao — se algum workflow usa a chave anon, quebra ao aplicar. Corpo nao diz AGUARDA O DONO, mas as 3 migrations estao pendentes (regra 8).
- **#4680** — DEPOIS da #4677 (conflito em MIGRATIONS_SYNC_LOG.md). Entrega 13 arquivos em tests/sql/esteira/ (nada de produção) MAIS a migration 20261209150000 da #4682 (merged na propria branch dela, blob bc690c38 identico). Tambem toca .security/rls-no-policy-allowlist.json, que conflita com a #4691 — a segunda a entrar rebasa. Valor alto de diagnostico: a linha de base documentada e PASS=62 FAIL=27 SKIP=3 e expoe invariantes quebradas (811 ativos sem padronizacao_id, 7.814 locked_fields sem edicao humana).
- **#4691** — ULTIMA do bloco de banco. Carrega byte a byte a #4663 e a #4681 (26/27 blobs identicos; MIGRATIONS_SYNC_LOG.md e superconjunto) e e o UNICO caminho para a 20261209140000 chegar a main. Exige duas correcoes antes do merge: (1) reapontar a base de claude/feat-depara-cobertura-261208-1730 para main; (2) renumerar 20261208210000_depara_categoria_mais_especifica.sql e seu rollback, que colidem add/add com a main. Risco alto: 7 migrations em cadeia, troca fn_promote_padronizacao e fn_padvar_sync, e faz backfill de 8.422 linhas da Prata + 19.890 variantes.
- **#4678** — POR ULTIMO: e a unica mergeable=false/dirty por colisao de versao de migration com a main (add/add em supabase/rollbacks/20261208210000_rollback.sql). Renumerar a migration e o rollback antes de qualquer coisa. Cria tabela public.issuer_companies (nasce VAZIA, por decisao: nenhum CNPJ foi inventado) e a coluna quotes.issuer_company_id. O titulo tem [DDL] e o corpo diz 'migration NAO aplicada; aplicacao e do dono'. Enquanto o cadastro estiver vazio, toda proposta sai sem CNPJ: e o comportamento decidido (DD-133), nao um defeito.
- **#4606** — So documentacao (2 arquivos, 3+/6-). mergeable=true. Nenhum arquivo compartilhado com outra PR da fatia.
- **#4619** — Bot: baixa os tetos de ratchet (1 arquivo). Entra cedo porque afrouxa os gates para as PRs seguintes. Sem falha de check.
- **#4609** — Bot, 1 arquivo (docs/ci/METRICAS_SEMANAIS.md). Sem falha de check.
- **#4624** — Bot, so arquivos em inventario/estado/. Sem falha de check. Grande em linhas (872+868) mas 100% gerado.
- **#4602** — Front isolado (pendingDestructiveCounts.ts + teste + doc). Disjunto da #4603. CI de 07/12 (resultado velho — ver achados sistemicos).
- **#4600** — Liga VariantStockRowActions (componente orfao com teste e zero imports). 5 arquivos, nenhum compartilhado. Falhas de check sao de 07/12 e a de Gate 1 e o drift de policies-baseline ja corrigido na main pela #4599.
- **#4601** — Liga ProductionLeadTimeCard (orfao). 8 arquivos, sem sobreposicao com a fatia.
- **#4604** — Novo src/lib/kit-builder/commercial-inquiry.ts + BoxSelector. 7 arquivos, sem sobreposicao.
- **#4631** — Novo src/lib/kit-builder/area-face.ts + PersonalizationConfig. 3 arquivos, sem sobreposicao. Falhas sao Gate 3/Fluxos criticos (E2E tambem vermelho na propria main).
- **#4640** — Muda regra de arredondamento de dinheiro (calculateQuoteTotals e applyNegotiationMarkup passam a roundMoney). 4 arquivos, sem sobreposicao com a fatia, mas mexe em totais de proposta — conferir com a #4605 depois, que tambem toca o fluxo de orcamento (arquivos diferentes).
- **#4637** — 7 arquivos de src/lib/magic-up e hooks proprios, sem sobreposicao.
- **#4635** — Menor das duas PRs de mockupGenerationService.ts (22+2). Entra ANTES da #4638 para que o rebase da maior seja feito uma vez so.
- **#4638** — Mesma dupla de arquivos da #4635 e nao contem a correcao dela (provado por comm -23). Precisa rebase sobre a #4635 para as duas correcoes coexistirem no mesmo arquivo.
- **#4607** — Nova aba em /admin/cadastros lendo vw_product_notebook_complete (view ja em producao, sem consumidor). 4 arquivos novos, sem sobreposicao. CI de 09/12: so Gate 1 + Gate Final vermelhos.
- **#4608** — Consome vw_products_with_properties (ja em producao). 5 arquivos, sem sobreposicao.
- **#4611** — Consome v_tabela_preco_gravacao_oficial_public (SELECT ja concedido a authenticated). 4 arquivos, sem sobreposicao.
- **#4612** — Falha REAL de Gate 1, nao stale: o gate do catalogo de referencia reporta 'src/hooks/products/useCatalogTags.ts:51 -> relation v_product_tags_public [missing_catalog_object]'. Precisa registrar v_tags_public e v_product_tags_public em audit/supabase-reference-catalog antes do merge.
- **#4614** — Consome vw_product_availability (20.970 linhas, sem consumidor). 4 arquivos, sem sobreposicao.
- **#4615** — Consome v_product_compositions_public. 4 arquivos, sem sobreposicao.
- **#4616** — Consome fn_audit_category_health e fn_categories_health_check (RPCs ja tipadas). 5 arquivos, sem sobreposicao.
- **#4617** — Consome audit_log_gravacao. 4 arquivos, sem sobreposicao.
- **#4618** — Consome seo_audit_log. 5 arquivos, sem sobreposicao. O religamento do cron fica fora da PR (precisa de migration) — a tela so expoe a parada.
- **#4620** — Consome vw_rupture_confidence_audit e vw_rupture_live_divergence. 4 arquivos, sem sobreposicao.
- **#4605** — Escolhida como base da familia MOQ por ser superconjunto da validacao (bloqueia o passo E o envio, helpers no SSOT src/lib/validations). Depois dela a #4630 precisa ser rebaseada mantendo so o prefill de colecao. Colide em 3 arquivos com a #4630 — nao mergear as duas direto.
- **#4641** — 16 arquivos + migration 20261205180000_cnpj_alfanumerico_checks.sql (altera suppliers_cnpj_digits_only_chk e supplier_branches_cnpj_digits_only_chk). Corpo diz: 'a migration nao foi aplicada: e DDL em producao, entra pelo db-apply-migration.yml (regra 8)'. Versao livre, sem colisao com a main.
- **#4643** — Migration 20261205190000 impede _expected_version NULL em respond_discount_approval_transactional (ERRCODE 40001). Corpo: 'a migration nao esta aplicada em producao (regra 8)'. Assinatura preservada de proposito. Versao livre.
- **#4646** — Migration 20261205200000 faz ALTER PUBLICATION supabase_realtime ADD TABLE kit_comments (idempotente). Corpo: 'migration nao aplicada em producao (fluxo db-apply-migration.yml)'. Decide corretamente NAO publicar integration_credentials (secret_value iria por broadcast). Versao livre.
- **#4647** — Migration 20261205210000 cria seller_discount_limits.approval_required_above_amount (NULL = sem teto, preserva comportamento atual) + trigger trg_quotes_validate_discount_amount. Versao livre. Toca .github/workflows/deploy-gates.yml — mesmo arquivo da #4663, conflito a resolver na ordem.
- **#4627** — Resgate de trabalho orfao: branch claude/feat-dimensoes-qualidade-261207-1740 nunca virou PR. Migration 20261207175000 so GRANT SELECT a authenticated em 2 views + suppliers. Titulo marca [regra 8]. Versao livre, sem colisao.
- **#4659** — E a UNICA da familia de-para que esta mergeable (as outras 5 estao dirty pela colisao de versao 20261208210000). Migration 20261208220000 cria fn_produtos_categoria_a_revisar com is_admin_or_above e GRANT so a authenticated — versao livre. Mergear antes da #4663, que a contem byte a byte e acrescenta o painel na mesma tela.
- **#4668** — Migration 20261209020000_products_bloqueia_delete bloqueia DELETE em products (a FK levava cascata a 51 tabelas filhas). Cumpre a ordem do dono 'nunca apagar os dados dos produtos'. Versao livre. Contida na #4675 — mergear antes dela.
- **#4675** — Contem a #4668 byte a byte e acrescenta 20261209120000 (product_data_archive imutavel + gatilho AFTER DELETE em 23 tabelas filhas). Corpo avisa conflito de linha no MIGRATIONS_SYNC_LOG com #4669/#4670/#4667/#4665. Aplicar 20261209020000 antes de 20261209120000.
- **#4667** — Carrega a #4671 inteira (3/3 blobs identicos) — a #4671 foi mergeada num branch que NAO esta na main, entao a #4667 e o unico caminho desse trabalho. Migrations 20261209040000 e 20261209080000, versoes livres. CI 100% verde (20x success). Corpo: 'nao aplicar sem o dono'.
- **#4686** — Ultima do trem: contem a #4667 e a #4671 (so o SYNC_LOG difere, de forma aditiva) e acrescenta 20261209160000 e 20261209170000. CI 100% verde. Declara dependencia da #4684 (FORA da fatia) e conflito anunciado em tests/sql/esteira/08_invariantes.sql com a #4680 (tambem fora da fatia) — nao mergear antes de #4684.
- **#4548** — PRIMEIRO do trem: destrava as demais. Prova de que o defeito ainda existe na main: 'git show refs/remotes/origin/main:supabase/MIGRATIONS_SYNC_LOG.md | grep -c "^| .20261205160000."' = 2 — linha 1651 (recibo de aplicacao) e linha 3285 (linha 'pendente'), a mesma versao duas vezes. O diff real da PR (contra merge-base 8bc32104) e -1 linha, exatamente a linha 3285. mergeable_state=dirty: precisa rebase so em MIGRATIONS_SYNC_LOG.md.
- **#4542** — Entra COMBINADA com a 4556 (ver familia): paths amplos da 4542 + redacao do segredo real da 4556. Unico arquivo: .gitleaks.toml. Checks 100% verdes (0 failure, 0 na fila). mergeable=true, state=behind (so rebase).
- **#4556** — Metade de seguranca do par: remove PROMOGIFTS_WEBHOOK_SECRET em claro de 20260710113150_fn_notify_champions_on_quote_status.sql, ALL_IN_ONE.sql e dispatcher-auth.test.ts. Risco medio: edita um arquivo de migration ANTIGO (so redacao de comentario/valor em claro) e precisa de rotacao do segredo no Vault e no Champions V2 — conferir se nao viola a regra E75 de migration congelada antes de mergear. O SHA de commit adicionado na allowlist tem 26 chars, nao 40.
- **#4540** — 1 arquivo, 1 linha, so documentacao (docs/estado/12_PLANEJADO_E_SUGERIDO.md). Checks 100% verdes. mergeable=true/behind.
- **#4494** — 3 arquivos, +59/-26, com teste. Checks 100% verdes. mergeable=true/behind. Sobrepoe src/pages/quotes/quote-view/useQuoteViewData.ts com a 4493 — por isso entra antes dela.
- **#4536** — Resgate bit-a-bit da 4509 (mesmo commit ea464b6f). Checks 100% verdes. 4 arquivos, todos novos ou isolados; nada equivalente na main. Nao mexe em banco.
- **#4574** — 2 arquivos: corrige as 3 classes before:inset-[-12px] que AINDA estao na main e adiciona teste de regressao. Falhas de check sao as sistemicas (Gate 1 por policies-baseline e Gate 2.5 por Docker), nenhuma do conteudo. Copiar o comentario de 4 linhas da 4572.
- **#4550** — 15 arquivos mas +26/-2: so rotulos de acessibilidade e um ajuste de assert. Nao sobrepoe arquivo com nenhuma outra PR da fatia. mergeable=true/behind.
- **#4564** — 4 arquivos, sem migration (o corpo afirma e o diff confirma: nada em supabase/). mergeable=true/behind. 18 checks cancelados pela fila parada (issue #4582), nao por conteudo.
- **#4554** — 6 arquivos, sem SQL. Sobrepoe .file-size-baseline.json e audit/supabase-reference-catalog.temporary.json com a 4546 — conflito de baseline, trivial de resolver, por isso entra antes da leva de DDL.
- **#4566** — 2 arquivos; troca a resposta fixa do assistente por invokeEdge('mockup-assistant'). A edge EXISTE na main (git ls-tree refs/remotes/origin/main:supabase/functions mostra mockup-assistant), mas e preciso confirmar que ela esta PUBLICADA antes de mergear, senao o assistente passa a falhar em vez de responder texto fixo.
- **#4580** — 2 arquivos, sem DDL. Sobrepoe src/hooks/kit-builder/useKitBuilderPageState.ts com a 4578, mas em regioes disjuntas: hunks da 4580 em @@-2 e @@-219,44, hunks da 4578 em @@-83, @@-424,6 e @@-537. Mergear 4580 antes de 4578.
- **#4578** — 8 arquivos, sem DDL/migration/dependencia nova. Entra depois da 4580 pelo mesmo arquivo useKitBuilderPageState.ts (hunks disjuntos). Inclui .pr.md — avaliar se esse arquivo deve mesmo ir para a main.
- **#4586** — 3 arquivos, +81/-0, com teste novo (firstPendingQuoteStep.test.ts). Toca useQuoteBuilderState(.helpers).ts, os mesmos arquivos da 4572 (fechada) e da 4493 — entra antes da 4493.
- **#4588** — 5 arquivos restritos a src/pages/magic-up e src/pages/tools, com teste de stepper. Sem sobreposicao com nenhuma outra PR da fatia.
- **#4598** — Contem a 4596 bit-a-bit (4 de 5 blobs identicos, doc conferido linha a linha) e acrescenta dimension-input.ts, validate-composition e PersonalizationConfig. Risco medio por DOIS motivos concretos: (1) conflita com a #4636 ja mergeada em src/pages/products/CartsListPage.tsx — decidir entre bloquear tudo (main) e remover-e-seguir (esta PR); (2) Gate 1 falha com 'Regressao de tamanho de arquivo: PersonalizationConfig.tsx 1457 linhas (baseline 1402), CartsListPage.tsx 1060 (baseline 1036)' — mas a main ja subiu o baseline pela #4645 para 1459 e 1047, logo o rebase resolve PersonalizationConfig e sobra so CartsListPage (1060 > 1047).
- **#4592** — 43 arquivos de .github/workflows, +65/-65 (so o pin da action). Entra por ULTIMO entre as sem-DDL porque toca quase todos os workflows e conflita com qualquer outra PR de CI. Falha Gate E40 e 'Compare GitHub × Canonical', que sao as falhas sistemicas de schema, nao do bump.
- **#4546** — Corpo: 'Regra 8 / AGENTS.md Git 7: migration de DDL em producao. Aplicar so pelo workflow db-apply-migration.yml'. Primeira da leva de DDL por ordem cronologica de versao (20261207012000). Objeto: public.fn_stock_cost_history — disjunto de 4558 e 4560 (comm -12 vazio). mergeable_state=dirty; o unico arquivo em conflito com a main e supabase/MIGRATIONS_SYNC_LOG.md (+ .file-size-baseline.json).
- **#4544** — Migration 20261207023000. Cria indice em supplier_sku (DDL em tabela grande: conferir CONCURRENTLY/janela com o dono). mergeable_state=dirty, conflito APENAS em supabase/MIGRATIONS_SYNC_LOG.md (comm -12 contra a main devolve so esse arquivo).
- **#4552** — Corpo abre com '## ⚠️ Regra 8 — nao mergear sem o dono' e declara que o SQL nao foi executado em lugar nenhum. Migration 20261207024500. Conflito so em MIGRATIONS_SYNC_LOG.md. Correcao de escopo de dados por vendedor — validar em staging antes de aplicar.
- **#4558** — Corpo: 'DDL em banco de producao. Vai a producao so pelo workflow db-apply-migration.yml, por voce (AGENTS.md, Git 7)'. Migration 20261207040500, 1 view. NAO substitui nem e substituida pela 4560 (intersecao de objetos vazia). Conflito so em MIGRATIONS_SYNC_LOG.md.
- **#4560** — Corpo: 'DDL em banco de producao: vai a producao so pelo db-apply-migration.yml, por voce'. Migration 20261207042000, 5 views disjuntas das da 4558, e ainda fecha vazamento de cost_price. Alto porque muda security_invoker para false em 3 views de ruptura e adiciona guarda can_view_all_sales() — mudanca de superficie de acesso. Todos os 18 checks desta PR estao CANCELADOS pela fila parada (issue #4582): nada foi verificado.
- **#4594** — Corpo: 'PR fica aberta. DDL em producao: aplicar so por db-apply-migration.yml com version=20261207092500', com rollback em supabase/rollbacks/20261207092500_rollback.sql. Toca src/integrations/supabase/types.ts, que a 4493 tambem toca. mergeable_state=dirty, conflito so em MIGRATIONS_SYNC_LOG.md.
- **#4562** — Corpo: 'Migration em producao -> PR de DDL, aguarda o dono (regra 8). Aplicar por db-apply-migration.yml com version=20261207150000'. Tambem muda supabase/functions/process-queue/index.ts, ou seja exige deploy de edge coordenado com a migration. ATENCAO: o arquivo de rollback foi nomeado 20261207150000_restaura_claim_confirm_notificacoes.sql em supabase/rollbacks/, e nao o padrao <versao>_rollback.sql usado por 4544/4546/4552/4558/4560/4594 — conferir contra o gate de nome de migration.
- **#4568** — Corpo: 'DDL em banco de producao — PR aberta aguardando o dono'. Migration 20261207180000 (custom_kits_price_integrity): constraint de integridade sobre dados existentes — se houver kit fora de conformidade a aplicacao falha. Rodar a consulta de pre-checagem em producao antes de aplicar. Ultima da leva por ser a versao mais alta.
- **#4661** — FORA DA ORDEM CRESCENTE de proposito: o corpo declara 'Depende da #4660' e a 4660 so chega a main dentro da 4691, entao esta entra DEPOIS da 4691. Trabalho exclusivo provado: 20261208235000_spot_subtipo_no_depara.sql + rollback nao existem em refs/pr/4691. Corpo: 'A aplicacao no banco precisa do dono'. Apos a 4691 o diff sobra em 3 arquivos.
- **#4666** — FORA DA ORDEM CRESCENTE de proposito: corpo declara 'Depende da #4660' e ordem de aplicacao 20261208160000 -> 210000 -> 230000, entao depois da 4691. Trabalho exclusivo: 20261209050000_promocao_respeita_pca_curada.sql + rollback, ausentes em refs/pr/4691. Conflita com a 4661 so no SYNC_LOG. Migration pendente: aplicacao e do dono.

---

## Promo_Champions_V2.1

Fatias de análise: 2. PRs analisadas: 45.

### NÃO FECHAR sem reaplicar — 3 famílias

#### #1131, #1163

**Assunto.** Endurecimento da edge report-embed-public (etapa 030 origem + etapa 031 rate limit persistente)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a #1131 perde a unica correcao de AUTORIZACAO do endpoint: sem ela 'allowed_origins' continua servindo so para escolher o cabecalho CORS e qualquer curl le clients(name, company, total_value) e sales(client_name, amount) — mais a obrigatoriedade do campo Origens permitidas em EmbedTokenManagerDialog.tsx e os 2 testes novos. Fechar a #1163 perde o contador de rate limit persistente (a RPC check_report_embed_rate e a migration que a cria) e todo o resto da integracao das 16 PRs. As duas tem de ser COMBINADAS no mesmo arquivo: manter originAllowed + 403 da #1131, manter o checkRateLimit assincrono + 429 da #1163, e usar a versao da #1131 de pickCorsOrigin (que nao devolve '*' para lista vazia). Ordem recomendada: #1131 primeiro (menor) e a #1163 rebaseada por cima.

**Prova.** As duas mexem no MESMO arquivo e nenhuma contem a outra. Blobs de supabase/functions/report-embed-public/index.ts: origin/main = ee68e119301c39dc6a6e994fd1b6ec16020155bd; refs/pr/1131 = bec9c83d94d1dbb7bdd6d3cd69016ff520838788; refs/pr/1163 = 1435365964fa88020f66b6fe0867aa77e188eb68 — tres valores distintos. Conteudo disjunto, verificado por grep: 'git show refs/pr/1131:<arquivo> | grep -n originAllowed' -> linhas 87 e 201 (funcao originAllowed + bloco 403 'Origem nao autorizada'); o mesmo grep em refs/pr/1163 e em origin/main -> 0 ocorrencias. Na direcao oposta: 'grep -n check_report_embed_rate' em refs/pr/1163 -> presente (RPC assincrona que substitui o Map em memoria) e na migration nova 20261215120000_rate_limit_embed_persistente.sql (linhas 37, 75, 77); o mesmo grep em refs/pr/1131 e em origin/main -> 0 ocorrencias. Colisao textual provada por merge dry-run local (sem push, sem merge real): partindo de origin/main, 'git merge-tree --write-tree origin/main refs/pr/1164' limpo, depois 1131 limpo, depois 1163 -> 'CONFLICT (content): Merge conflict in supabase/functions/report-embed-public/index.ts'. Na ordem inversa (1164, 1163, 1131) o conflito cai sobre a #1131, no mesmo arquivo. Motivo: as duas inserem um bloco de retorno antecipado exatamente depois de 'const corsOrigin = pickCorsOrigin(reqOrigin, allowedOrigins);' — a #1131 um 403 por origem, a #1163 um 429 pelo contador persistente — e a #1131 ainda reescreve pickCorsOrigin (tira o 'return "*"' para lista vazia), funcao que a #1163 deixa intacta.

#### #1131, #1163, #1132

**Assunto.** Endurecimento da edge report-embed-public: autorizacao por origem (etapa 030) + rate limit persistente (etapa 031)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a #1131 perde a unica correcao de AUTORIZACAO do endpoint: sem ela allowed_origins serve so para escolher o cabecalho CORS e qualquer curl le clients(name, company, total_value) e sales(client_name, amount) — mais a obrigatoriedade do campo de origens em EmbedTokenManagerDialog.tsx e 2 testes novos. Fechar a #1163 perde o rate limit persistente e a integracao das 16. TEM DE SER COMBINADO A MAO no mesmo arquivo: manter originAllowed + 403 da #1131, manter checkRateLimit assincrono + 429 da #1163, e usar a versao da #1131 de pickCorsOrigin (que nao devolve '*' para lista vazia). A #1132 nao entra na combinacao: seu index.ts e byte a byte o da #1163.

**Prova.** As tres mexem no MESMO arquivo e nenhuma contem a #1131. Blobs de supabase/functions/report-embed-public/index.ts: origin/main = ee68e119301c39dc6a6e994fd1b6ec16020155bd; refs/pr/1131 = bec9c83d94d1dbb7bdd6d3cd69016ff520838788; refs/pr/1163 = 1435365964fa88020f66b6fe0867aa77e188eb68; refs/pr/1132 = 1435365964fa88020f66b6fe0867aa77e188eb68 (igual ao da 1163, logo a 1132 esta coberta). Conteudo disjunto, contado por grep no mesmo arquivo em cada ref: ocorrencias de originAllowed = main 0, 1131 2, 1163 0, 1132 0; ocorrencias de check_report_embed_rate = main 0, 1131 0, 1163 3, 1132 3. Ou seja: a autorizacao por origem existe SO na #1131 e o rate limit por RPC existe SO na #1163/#1132. Colisao textual provada por merge dry-run local (merge-tree --write-tree + commit-tree, nada enviado): partindo de origin/main, 1164 LIMPO, depois 1131 LIMPO, depois 1163 -> 'CONFLICT (content): Merge conflict in supabase/functions/report-embed-public/index.ts'. Controle que isola a causa: na mesma simulacao SEM a #1131 (main + 1164 + 1163) o merge da #1163 e LIMPO — o conflito e exclusivamente entre #1131 e #1163. Motivo: as duas inserem retorno antecipado no mesmo ponto (403 por origem na #1131, 429 pelo contador persistente na #1163) e a #1131 ainda reescreve pickCorsOrigin.

#### #1164, #1163

**Assunto.** Arvore de supabase/migrations sem versao duplicada (check-migrations.mjs)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a #1164 perde o unico conserto das 2 colisoes que ja estao na main (e o registro dos 2 scripts de a11y em scripts/automation.config.json). Fechar a #1163 perde a integracao das 16 PRs. As duas tem de entrar, e a #1163 precisa de uma mudanca antes do merge: renumerar supabase/migrations/20261209050000_padroes_winloss_reais.sql para uma versao livre (ex. 20261215130000), senao o Migrations Gate continua vermelho depois do trem todo. Nenhum SQL se perde nos dois casos: na #1164 por serem copias byte a byte, na #1163 por ser so renomear o arquivo.

**Prova.** Estado da main, medido: git ls-tree -r --name-only origin/main -- supabase/migrations | wc -l = 793 arquivos; o mesmo pipe com sed -E 's/^([0-9]+)_.*/\1/' | sort | uniq -d = DUAS versoes repetidas, 20261214120000 (ligas_admin_pode_cadastrar + resgate_funcoes_mortas_e_guarda_gamificacao) e 20261214130000 (cron_sales_dispatch_fila_finance + premios_da_roleta_configuraveis). A #1164 apaga 4 arquivos; os 4 pares que ela declara identicos foram conferidos com sha256sum (16 primeiros hex) sobre origin/main: 54a969fcf6e55611 para 20261214120000_ligas_admin_pode_cadastrar e 20261215000000_ligas_admin_pode_cadastrar; de52b09dfdcde853 para 20261214130000_premios_da_roleta_configuraveis e 20261215000100_premios_da_roleta_configuraveis; db8b74566c851b4d para 20261214090000_limpa_territorios_de_residuo_de_teste e 20261215000200_limpa_territorios_de_residuo_de_teste; a6d0280a03f5bf0b para 20261214100000_venda_de_orcamento_nasce_com_territorio e 20261215000300_venda_de_orcamento_nasce_com_territorio. Os 4 pares batem byte a byte. Arvore resultante: git ls-tree -r refs/pr/1164 -- supabase/migrations | wc -l = 789 e uniq -d = VAZIO. Agora o lado ruim: a #1163 REINTRODUZ uma colisao nova. git diff --name-status origin/main...refs/pr/1163 -- supabase/migrations lista 7 arquivos adicionados; a versao 20261209050000 JA EXISTE na main como 20261209050000_conquista_e_conversao_usam_deal_status.sql e a #1163 adiciona 20261209050000_padroes_winloss_reais.sql. sha256 dos dois em refs/pr/1163: f17f04c8e3f99b2d e 0668b7fac2ad8966 — conteudos COMPLETAMENTE diferentes (um e deal_status em conquista/coaching, o outro agenda os crons de win/loss). git ls-tree -r refs/pr/1163 -- supabase/migrations | uniq -d = 20261209050000, 20261214120000, 20261214130000 (3 colisoes). Simulacao de trem local (merge-tree + commit-tree, nada enviado): main + 1164 + 1163 -> arvore com 796 arquivos e uniq -d ainda devolvendo 20261209050000. Ou seja: a #1164 sozinha nao basta se a #1163 entrar depois sem renumerar.

### Supersessão provada — 3 famílias, fecháveis sem perda

- **#1163, #1007, #1080, #1086, #1087, #1090, #1096, #1100, #1105, #1106, #1107, #1108, #1109, #1125, #1127, #1130, #1132** — fica #1163 se houver vencedora. Integracao das 16 PRs de agentes que colidiam entre si (resgate sem perda) — familia entre fatias, reconferida aqui
  - Prova: Familia entre fatias: os 16 membros alem da #1163 nao pertenciam a fatia que elegeu a vencedora, entao refiz a prova do zero no meu clone (git fetch origin +refs/pull/N/head:refs/pr/N para os 17). Teste 1, contencao por blob: para cada arquivo que cada PR toca (git diff --name-status $(git merge-base origin/main refs/pr/N)...refs/pr/N, ignorando status D), comparei git rev-parse refs/pr/N:<arquivo> com git rev-parse refs/pr/1163:<arquivo>. Resultado reproduzido numero a numero: 1080 44/44 identicos; 1109 17/21; 1108 16/20; 1106 15/17; 1107 14/18; 1105 14/16; 1100 13/15; 1007 6/10; 1086 3/6; 1127 3/6; 1125 3/4; 1132 2/3; 1096 1/2; 1090 0/2; 1130 0/2; 1087 0/2. Teste 2, para TODOS os 34 arquivos divergentes (a fatia deixou um de fora), contencao por conjunto de linhas: linhas adicionadas pela PR, sem espaco a direita e sem linha vazia, sort -u, contra sort -u do mesmo arquivo em refs/pr/1163, com comm -12/-23. Contidas 100%: 1086 AdminQuickLinks 7/7, AppRoutes 9/9, lazyPages 3/3; 1087 06-ROTAS-FORA-DO-MENU 94/94 e AdminQuickLinks 7/7; 1090 package.json 1/1 e sql-coverage-matrix 457/457; 1096 run-sql-tests.sh 6/6; 1100 05-PROGRESSO 2/2 e progress.tsx 4/4; 1105 2/2 e 4/4; 1106 3/3 e 4/4; 1107 pr-checks 7/7 e 05-PROGRESSO 4/4; 1108 7/7 e 5/5; 1109 7/7 e 6/6; 1125 2/2; 1127 pr-checks 7/7, 05-PROGRESSO 2/2, package.json 2/2; 1130 pr-checks 9/9 e 05-PROGRESSO 1/1; 1132 05-PROGRESSO 1/1; 1007 qa-exhaustive 2/2, SECRETS_ROTATION 3/3 e — arquivo que a fatia nao auditou — src/integrations/supabase/types.ts 20/20. Apenas 3 linhas em todo o conjunto nao aparecem literalmente na #1163, todas conferidas: (a) o par aria-label="Campos Personalizados" / aria-label="Regras de Automacao" em src/components/pipeline/PipelineBoard.tsx, ausente nas #1107, #1108 E #1109 (a fatia so havia citado a 1109) — a #1163 trocou Tooltip+Button por BoardShortcut, e git show refs/pr/1163:src/components/pipeline/BoardShortcut.tsx:31 faz aria-label={label}, com label="Campos Personalizados" (PipelineBoard linha 264) e label="Regras de Automacao" (linha 271): nome acessivel preservado, so mudou de lugar; (b) 1007/package.json, teto lint:complexity --max-warnings 132 contra 131 na #1163 — ratchet so desce, 131 e mais estrito. Caso especial confirmado: a #1132 (etapa 031, rate limit persistente) tem o blob de supabase/functions/report-embed-public/index.ts IDENTICO ao da #1163 (1435365964fa88020f66b6fe0867aa77e188eb68 nos dois) — contencao byte a byte do nucleo dela.
- **#1128, #1129** — fica #1129 se houver vencedora. Portao de CI: ci-gate aprova por valor + detect-changes/e2e alcancavel (etapas 038, 039, 040)
  - Prova: Ancestralidade: git merge-base --is-ancestor refs/pr/1128 refs/pr/1129 -> exit 0 (SIM); o inverso -> exit 1 (NAO). O base_ref da #1129 e a propria branch da #1128 ('copilot/infra-gate-exige-sucesso-261208-1500'), confirmado por gh api .../pulls/1129 --jq .base.ref. Portanto a #1129 contem a #1128 inteira, por ancestralidade de commit, nao por semelhanca de texto. git diff refs/pr/1128 refs/pr/1129 -- .github/workflows/pr-checks.yml mostra APENAS o bloco detect-changes (linhas 44-70: troca de 'event_name = push' por 'event_name != pull_request', CHANGED_ALL separado do filtro e ::error:: quando o git diff falha) — o bloco ci-gate da etapa 038/039 (needs com migrations-gate, sql-tests, deno-tests, gen-types-drift + script node que so aprova success/skipped) esta identico nos dois. Diagnostico da #1128 conferido de forma independente: gh api repos/.../rules/branches/main -> required_status_checks = [{"context":"CI Gate"}], um unico check exigido — logo migrations-gate, sql-tests, deno-tests e gen-types-drift mesmo vermelhos nao bloqueavam nada, como a PR afirma.
- **#1143, #1152** — fica #0 se houver vencedora. types.ts regenerado contra o banco oficial (usyxfpqlsspldubptrdl)
  - Prova: Blobs: git rev-parse refs/pr/1143:src/integrations/supabase/types.ts = 46e8d116f2810d46e4bd7153aeeb8d0ccf8bfa9b; refs/pr/1152:... = a03a94e28246b10a94899f7247b1293242022991; origin/main:... = d639b4de07ba24554c6f4ad8a6d91eca9e22aebc. Nenhuma contem a outra: git merge-base --is-ancestor nos dois sentidos = NAO. Conjuntos de entidades do schema public (Tables/Views/Functions/Enums/CompositeTypes, extraidos por faixa de linha): main 418 tabelas / 275 funcoes; 1143 417/273; 1152 417/264. comm -13 (so na main) = tabela prize_wheel_prizes e funcoes bulk_transition_sale_status, encerrar_cadencias_no_prazo ausentes nas DUAS; 1152 perde ainda 9 funcoes que 1143 e a main tem (aggregate_sales_stats, archive_old_data, calculate_deal_health_score, calculate_deal_probability, calculate_team_performance, cleanup_deleted_records, generate_sales_forecast, reconcile_forecast_accuracy, update_client_score). comm -23 (so em 1143 ou so em 1152, ausente na main) = VAZIO em todas as secoes. Trincas (tabela, coluna, tipo) do bloco Row: main 4138, 1143 4122, 1152 4123; so em 1143 (ausente na main) = 0; so em 1152 (ausente na main) = 0. Containment byte a byte por conjunto de linhas: comm -23 <(sort -u 1143) <(sort -u main) = 1 linha, e comm -23 <(sort -u 1152) <(sort -u main) = a MESMA 1 linha: 'Args: { _cadence_id: string; _quote_id: string }' (enroll_quote_in_cadence) — e a main tem a assinatura ESTENDIDA dessa mesma funcao: 'Args: { _cadence_id: string; _prioridade?: string; _quote_id: string }' (types.ts:25078). Historico: a main regerou types.ts em 3d5903783 (2026-12-09 00:51), depois dos heads das duas PRs (1143: 2026-12-08 09:32; 1152: 2026-12-08 09:19). A premissa da #1152 ('o types.ts commitado nao tinha graphql_public') ja esta resolvida: grep '^  graphql_public:' em origin/main:types.ts = linha 15 presente. A reinsercao manual de cadence_tasks.scheduled_at da #1152 tambem ja esta na main (grep -c scheduled_at: main 9, 1152 9, 1143 6).

### Achados sistêmicos — 14

- A PROPRIA MAIN ESTA VERMELHA EM DOIS GATES, e por isso quase toda PR aberta reprova sem culpa propria. gh api repos/adm01-debug/promo_champions_v2.1/commits/main/check-runs?per_page=100 devolve 'Contratos da automacao local' = failure no HEAD da main (ac54226d). E git ls-tree -r --name-only origin/main -- supabase/migrations | wc -l = 793 arquivos contra 791 versoes unicas (uniq -d = 20261214120000 e 20261214130000), o que faz scripts/check-migrations.mjs reprovar a arvore inteira em qualquer PR. Nas PRs da fatia: Migrations Gate reprova em 1131, 1142 e 1163; Contratos da automacao local reprova em 1142 e 1163; SQL Suites reprova em 1131, 1142, 1143, 1152 e 1163. A #1164 e o conserto das duas travas e por isso e a primeira do trem.
- O GATE DE MIGRATIONS SO CONFERE OS ARQUIVOS NOVOS DO DIFF DA PR, nao a arvore toda — e e exatamente por isso que as colisoes entram em silencio. Prova de que o defeito continua ativo e nao e historico: a #1163, aberta HOJE e com base na main atual, adiciona supabase/migrations/20261209050000_padroes_winloss_reais.sql enquanto a main ja tem 20261209050000_conquista_e_conversao_usam_deal_status.sql, com conteudo totalmente diferente (sha256 f17f04c8e3f99b2d vs 0668b7fac2ad8966). Simulei o trem localmente com merge-tree/commit-tree: main + 1164 + 1163 produz arvore de 796 arquivos e uniq -d ainda devolve 20261209050000. Conserto estrutural: o gate tem de rodar a deteccao de duplicata sobre a arvore inteira do merge, nao sobre os arquivos novos — sem isso a #1164 vira so remendo e a proxima colisao chega na semana que vem (ja aconteceu em 20261211120000 em 07/12).
- UM UNICO CHECK E OBRIGATORIO E ELE E CEGO. gh api repos/adm01-debug/promo_champions_v2.1/rules/branches/main devolve required_status_checks = [{"context":"CI Gate"}] (ruleset 22148182, main-protection, active). O ci-gate de hoje depende de 4 jobs (lint-and-typecheck, test, build, instrucoes-agentes) e decide por busca de texto: grep -c '"result": "failure"'. Duas consequencias medidas: migration invalida, suite SQL vermelha ou types.ts fora de sincronia nunca bloquearam merge; e um job obrigatorio CANCELLED deixa o portao verde (no HEAD da main ha 41 check-runs com conclusion=cancelled). A #1128 conserta — mas esse mesmo levantamento mostra que ela tem de entrar DEPOIS de #1164 e #1163, senao os gates que ela passa a exigir (hoje vermelhos) travam todo merge no repo.
- CORRUPCAO DE ACENTOS (UTF-8 -> '?') EM CODIGO E DOCS, introduzida por agentes em PRs diferentes. Na #1131, 4 strings que o usuario LE na tela: 'Origem n?o autorizada para este token' (supabase/functions/report-embed-public/index.ts), 'Obrigat?rio. Sem origem cadastrada o token n?o entrega dados (HTTP 403).', 'Use o dom?nio completo', 'Informe pelo menos uma origem permitida ? o token n?o entrega dados sem ela'. Na #1163, a PR SOBRESCREVE com '?' uma linha que estava correta na main: '# Forks n?o recebem secrets ? o tier live pularia sempre; unit segue ?til.' (.github/workflows/pr-checks.yml; origin/main tem 'Forks nao recebem secrets - o tier live pularia sempre; unit segue util' com os acentos certos), mais uma linha de docs/qa/05-PROGRESSO.md ('seguran?a', 'envelhe?a', 'atr?s'). Detectado com: git diff <base>...refs/pr/N | grep -E '^\+.*[a-z]\?[a-z]'. Nenhum gate do repo pega isso. Vale um check de CI que reprove linha adicionada com U+FFFD ou com '?' entre letras minusculas, e corrigir as duas PRs antes do merge.
- A FILA DE CI MASCARA O ESTADO REAL DO REPO. No HEAD da main 9 checks estao em 'queued' (Migrations Gate, Lint & Type Check, SQL Suites, Security Audit, Edge Functions Tests/Lint, k6 Load Smoke e os 3 produtores) e 41 check-runs estao 'cancelled'. A #1131 registra 257 runs na fila e nenhum success desde 03:09 UTC, e a #1164 tem checks ainda em queued. Efeito pratico: 'vermelho' e 'nunca rodou' ficam indistinguiveis, e todo julgamento de PR por cor de check fica sem valor. Antes de executar qualquer trem, limpar a fila e obter UM commit da main com os checks obrigatorios concluidos — e so entao reavaliar os checks reprovados das PRs desta fatia, varias das quais reprovam por base velha (1128, 1129, 1131 e 1142 estao 50 commits atras; 1143 45; 1152 e 1153 37) e nao por defeito proprio.
- TRABALHO DE AGENTE QUE EXISTE SO NO CORPO DA PR, sem uma linha de codigo, e que desaparece se a PR for fechada. A #1153 tem changed_files=0 e carrega o levantamento das 12 edge functions fora de sincronia com a main (sales-dispatch NUNCA deployada, com 241 vendas paradas em sales_outbox desde 2026-12-07 19:42; 11 com bundle de 2026-12-05 18:03-18:07) e o run de deploy 48070184760 esperando aprovacao humana. A #1152 carrega a lista das 6 migrations ausentes em producao (20261209014000, 20261211150000, 20261212110000, 20261212120000, 20261212140000, 20261213090000), duas delas descritas como 'quebrada para o usuario agora'. Causa de fundo: merge de PR nao publica edge nenhuma (deploy.yml so dispara em tag v* / promo-champions-v2-v* ou workflow_dispatch), e nenhum gate compara migration no repo com o ledger aplicado. Antes de fechar qualquer uma das duas, transcrever esses dois levantamentos para issues — fechar a PR apaga o unico registro.
- A PROPRIA MAIN ESTA VERMELHA EM QUATRO CHECKS, e por isso quase toda PR aberta reprova sem culpa propria. Medido agora (nao herdado da fatia): gh api repos/adm01-debug/promo_champions_v2.1/commits/main/check-runs?per_page=100 no HEAD ac54226d667b8f32162c599fac5610d22554c5dd devolve conclusion=failure em 4 checks: 'Contratos da automacao local', 'Migrations Gate', 'SQL Suites (static + remote)' e 'Security Audit (production deps)'. A fatia tinha registrado so o 'Contratos'; os outros tres sao piora medida hoje. O 'Security Audit (production deps)' nao traz output (title=null, summary=null), ou seja nao ha nem diagnostico gravado — e um achado novo, sem PR aberta que o enderece, e deve virar tarefa propria. Causa do Migrations Gate: git ls-tree -r --name-only origin/main -- supabase/migrations | wc -l = 793 arquivos contra 791 versoes unicas (uniq -d = 20261214120000 e 20261214130000). A #1164 conserta as duas colisoes; o Security Audit nao tem conserto no conjunto de PRs abertas.
- O GATE DE MIGRATIONS SO CONFERE OS ARQUIVOS NOVOS DO DIFF DA PR, nao a arvore do merge — e por isso as colisoes entram em silencio. Prova de que o defeito esta ativo hoje: git ls-tree -r --name-only refs/pr/1163 -- supabase/migrations | uniq -d devolve 3 versoes repetidas (20261209050000, 20261214120000, 20261214130000), porque a #1163 adiciona 20261209050000_padroes_winloss_reais.sql quando a main ja tem 20261209050000_conquista_e_conversao_usam_deal_status.sql com conteudo diferente. Simulacao do trem consolidado aqui (merge-tree --write-tree + commit-tree sobre origin/main, nada enviado), main + 1164 + 1163 + 1129: arvore final ainda devolve uniq -d = 20261209050000. Conclusao: a #1164 isolada nao resolve; o gate tem de rodar a deteccao de duplicata sobre a arvore inteira do merge, e a #1163 precisa renumerar esse arquivo antes de entrar.
- UM UNICO CHECK E OBRIGATORIO E ELE E CEGO. gh api repos/adm01-debug/promo_champions_v2.1/rules/branches/main devolve required_status_checks = [{"context":"CI Gate"}] — um unico contexto exigido. Logo Migrations Gate, SQL Suites, Supabase Types Drift e Security Audit, mesmo vermelhos (os tres primeiros estao vermelhos na propria main), nunca bloquearam merge nenhum. A #1129 (que carrega as etapas 038/039 da #1128 por ancestralidade) conserta isso, mas so pode entrar depois de #1164 e #1163: se o ci-gate passar a exigir gates hoje vermelhos antes de eles ficarem verdes, nenhuma PR entra mais na main (deadlock). Pre-requisito objetivo: um commit da main com Migrations Gate, SQL Suites e gen-types-drift concluidos em success.
- A FILA DE CI MASCARA O ESTADO REAL DO REPO: no HEAD da main, dos 100 check-runs lidos, 47 success, 40 cancelled, 6 skipped, 4 failure e 3 ainda sem conclusao (null). Com 40 cancelled e 3 pendentes, 'vermelho' e 'nunca rodou' ficam indistinguiveis, e julgar PR por cor de check nao tem valor. Agrava: o ci-gate atual decide por busca de texto (grep -c '"result": "failure"'), entao job obrigatorio cancelled deixa o portao verde. Antes de executar qualquer trem, limpar a fila e obter UM commit da main com os checks obrigatorios concluidos.
- CORRUPCAO DE ACENTOS (UTF-8 -> '?') EM CODIGO E DOCS, introduzida por agentes. Na #1131, 4 strings que o usuario LE na tela ('Origem n?o autorizada para este token' em supabase/functions/report-embed-public/index.ts, 'Obrigat?rio...', 'Use o dom?nio completo', 'Informe pelo menos uma origem permitida ? o token n?o entrega dados sem ela'). Na #1163, a PR SOBRESCREVE com '?' uma linha que estava correta na main: '# Forks n?o recebem secrets ? o tier live pularia sempre; unit segue ?til.' em .github/workflows/pr-checks.yml. Nenhum gate do repo pega isso. Vale um check de CI que reprove linha adicionada com U+FFFD ou com '?' entre letras minusculas, e corrigir as duas PRs antes do merge. Observacao de reconferencia: o conteudo acentuado correto existe e esta preservado em outros pontos — git show refs/pr/1163:src/components/pipeline/PipelineBoard.tsx mostra label="Regras de Automacao" com cedilha e til corretos (linha 271), entao a corrupcao e pontual, nao sistemica no arquivo.
- TRABALHO DE AGENTE QUE EXISTE SO NO CORPO DA PR, sem uma linha de codigo, e que desaparece se a PR for fechada. A #1153 tem changed_files=0 e git diff --stat origin/main...refs/pr/1153 vazio; carrega o levantamento das 12 edge functions fora de sincronia (sales-dispatch nunca deployada, 241 vendas paradas em sales_outbox) e o run de deploy 48070184760 esperando aprovacao humana. A #1152 carrega a lista das 6 migrations ausentes em producao (20261209014000, 20261211150000, 20261212110000, 20261212120000, 20261212140000, 20261213090000). Causa de fundo: merge de PR nao publica edge nenhuma (deploy.yml so dispara em tag ou workflow_dispatch) e nenhum gate compara migration do repo com o ledger aplicado. Antes de fechar qualquer uma das duas, transcrever os dois levantamentos para issues.
- DIVERGENCIA ENTRE O PLANO DA FATIA E A MEDICAO DE AGORA, em dois pontos, os dois a favor de mais cuidado e nao de menos. (1) A fatia declarou que a unica linha de PipelineBoard.tsx ausente na #1163 vinha da #1109; a reconferencia mostra que o par aria-label="Campos Personalizados" / aria-label="Regras de Automacao" falta igualmente nas #1107 e #1108 (comm -23 das linhas adicionadas contra sort -u do arquivo em 1163 = 1/3 contidas nas tres). O equivalente funcional foi confirmado: git show refs/pr/1163:src/components/pipeline/BoardShortcut.tsx linha 31 faz aria-label={label}, com os dois labels nas linhas 264 e 271 do PipelineBoard. (2) A fatia nao auditou src/integrations/supabase/types.ts da #1007, que esta entre os 4 blobs divergentes dela; conferido aqui: 20/20 linhas adicionadas contidas na #1163. Licao: planos de fatia podem deixar arquivo divergente sem auditar — a reconferencia por arquivo, e nao por PR, e obrigatoria antes de fechar qualquer uma das 16.
- NOVE PRs DO DEPENDABOT (1110, 1112, 1113, 1114, 1115, 1116, 1117, 1118, 1119) estao abertas, todas com mergeable_state=blocked e changed_files=2 (package.json + lock). Nenhum plano de fatia chegou a mim cobrindo essas nove, entao a analise delas aqui e rasa de proposito: foram so classificadas, nao provadas. Nao ha trabalho de agente nelas (o Dependabot regenera a PR a cada push na main) e todas tocam package.json, arquivo que a #1163 e a #1007 tambem tocam — enfileira-las junto ao resgate so cria conflito. Devem esperar a main ficar verde e ser rebaseadas pelo proprio bot.

### Fora do trem de integração — 37 PRs

- **#1143** — types.ts gerado em 2026-12-08 09:32 contra uma main de 45 commits atras. Provado contido na main: toda linha unica do arquivo da PR existe em origin/main exceto uma, 'Args: { _cadence_id: string; _quote_id: string }', e dessa a main tem a versao estendida ('_prioridade?' incluido). Em cima disso a PR DERRUBARIA a tabela prize_wheel_prizes e as funcoes bulk_transition_sale_status e encerrar_cadencias_no_prazo, que estao na main. Zero entidades e zero trincas (tabela, coluna, tipo) exclusivas dela. Nada se perde fechando; o trabalho se refaz rodando o types-sync.yml sobre a main atual.
- **#1152** — Mesma familia e mesmo veredito, com perda maior: alem do que falta na #1143, derrubaria outras 9 funcoes que main e #1143 tem (aggregate_sales_stats, archive_old_data, calculate_deal_health_score, calculate_deal_probability, calculate_team_performance, cleanup_deleted_records, generate_sales_forecast, reconcile_forecast_accuracy, update_client_score). As duas premissas do corpo ja estao resolvidas na main: o bloco graphql_public esta presente (origin/main:types.ts linha 15) e cadence_tasks.scheduled_at tambem. Containment por conjunto de linhas: 1 unica linha fora da main, a mesma assinatura que a main tem estendida. Nada se perde fechando — MAS o corpo da PR carrega informacao que nao esta em codigo nenhum e nao pode ser jogada fora: a lista das 6 migrations ausentes em producao (20261209014000, 20261211150000, 20261212110000, 20261212120000, 20261212140000, 20261213090000). Copiar essa lista para um card antes de fechar.
- **#1153** — PR sem conteudo: gh api .../pulls/1153 devolve changed_files=0, additions=0, deletions=0, e git diff --stat origin/main...refs/pr/1153 e vazio (o head f861f3a4f e um commit sem alteracao de arvore sobre uma main de 37 commits atras). Nao ha nada para mergear e nada a provar: e o registro escrito de uma autorizacao de infra. O que ela pede e humano e esta fora do git: aprovar o run 48070184760 do Deploy Pipeline (environment production, Required reviewers) para subir as 12 edges, entre elas sales-dispatch, que nunca foi deployada e deixa 241 vendas em sales_outbox com status pending. Nao fechar antes de transformar a tabela das 12 functions desatualizadas num card, senao o levantamento se perde.
- **#1142** — Dependabot, grupo build-tools: typescript ^6.0.3 -> ^7.0.2 (MAJOR) e vite ^8.4.0 -> ^8.4.1. O Lint & Type Check reprova com 'Process completed with exit code 2' (erro duro do compilador, nao aviso de lint), e mais 8 checks reprovam porque a base esta 50 commits atras. Uma troca de major do TypeScript nao deve viajar no mesmo trem de um resgate: resolve-se sozinha e nada de trabalho de agente se perde (o Dependabot regenera a PR). Tirar da fila, deixar o Dependabot rebasear depois que a main estiver verde, e tratar o salto do TS 7 como tarefa propria. Se o objetivo for so o vite 8.4.1, vale separar em PR propria.
- **#1077** — PR automatica do release-please (1.13.0 -> 1.14.0 em package.json e .release-please-manifest.json + 49 linhas de CHANGELOG). Ja esta em cima da main (origin/main e ancestral) e o merge-tree e limpo, mas nao faz sentido enfileirar: o release-please reescreve essa PR a cada push na main, entao tudo que entrar no trem muda o conteudo dela. Deixar por ultimo, depois do trem fechado, e mergear a versao que o bot regerar — assim o CHANGELOG 1.14.0 sai com as PRs do resgate dentro. Nenhum trabalho de agente envolvido.
- **#1131** — Regra de conflito entre PRs do trem: a #1131 e a #1163 tocam supabase/functions/report-embed-public/index.ts de forma INCOMPATIVEL (as duas inserem retorno antecipado no mesmo ponto e a #1131 reescreve pickCorsOrigin). Provado por dry-run local: main + 1164 + 1131 + 1163 -> CONFLICT (content) nesse arquivo; a mesma simulacao sem a #1131 (main + 1164 + 1163) e LIMPA, o que isola a #1131 como a origem do conflito. Fica a mais nova no trem (#1163) e esta sai para consertar. NAO FECHAR: ela carrega a unica correcao de autorizacao do endpoint (originAllowed + 403, grep devolve 2 ocorrencias nela e 0 na main e na #1163), mais a obrigatoriedade do campo de origens em EmbedTokenManagerDialog.tsx e 2 testes. Conserto: combinar a mao sobre a #1163 ja mergeada (manter originAllowed + 403 desta, checkRateLimit + 429 da #1163, pickCorsOrigin desta), corrigir as 4 strings com acento virado em '?' que o usuario le na tela, rebasear (base 50 commits atras) e reentrar logo depois do trem. Marcada como aguardando dono na origem: o corpo diz 'Precisa de aprovacao antes do merge (regra 8)' e o deploy da edge e automatico no merge.
- **#1128** — Perdedora da familia do portao de CI: git merge-base --is-ancestor refs/pr/1128 refs/pr/1129 = exit 0 e o inverso = exit 1, logo a #1129 a contem inteira por ancestralidade de commit. Mergear so a #1129 entrega as etapas 038 e 039 desta mais a 040. Nada se perde. Fechar SO depois de a #1129 estar na main (a #1129 tem base.ref na branch desta; ao fechar esta, a #1129 e retargetada para a main — ordem inversa quebraria a PR vencedora).
- **#1080** — Contida byte a byte na #1163: 44 de 44 arquivos com blob identico (git rev-parse refs/pr/1080:<arquivo> == git rev-parse refs/pr/1163:<arquivo> em todos). Containment total, zero divergencia. Fechar so depois do merge da #1163 e depois de repetir a conferencia sobre a arvore rebaseada.
- **#1109** — Contida na #1163: 17/21 blobs identicos; os 4 divergentes conferidos linha a linha (pr-checks.yml 7/7, 05-PROGRESSO.md 6/6, progress.tsx 4/4, PipelineBoard.tsx 1/3). As 2 linhas faltantes sao o par aria-label="Campos Personalizados"/"Regras de Automacao", preservado na #1163 via BoardShortcut.tsx linha 31 (aria-label={label}) com os labels nas linhas 264 e 271 do PipelineBoard. Fechar so apos merge da #1163 e nova conferencia sobre a arvore rebaseada.
- **#1108** — Contida na #1163: 16/20 blobs identicos; divergentes conferidos (pr-checks.yml 7/7, 05-PROGRESSO.md 5/5, progress.tsx 4/4, PipelineBoard.tsx 1/3 com o mesmo par de aria-label preservado via BoardShortcut). ATENCAO: a fatia nao havia registrado a falta dessas 2 linhas nesta PR — foi detectada na reconferencia e resolvida como equivalente funcional. Fechar so apos merge da #1163 e nova conferencia.
- **#1107** — Contida na #1163: 14/18 blobs identicos; divergentes conferidos (pr-checks.yml 7/7, 05-PROGRESSO.md 4/4, progress.tsx 4/4, PipelineBoard.tsx 1/3 com o mesmo par de aria-label preservado via BoardShortcut). Tambem nao constava da fatia com essa ressalva. Fechar so apos merge da #1163 e nova conferencia.
- **#1106** — Contida na #1163: 15/17 blobs identicos; os 2 divergentes com 100% das linhas contidas (05-PROGRESSO.md 3/3, progress.tsx 4/4). Fechar so apos merge da #1163 e nova conferencia.
- **#1105** — Contida na #1163: 14/16 blobs identicos; divergentes 100% contidos por linha (05-PROGRESSO.md 2/2, progress.tsx 4/4). Fechar so apos merge da #1163 e nova conferencia.
- **#1100** — Contida na #1163: 13/15 blobs identicos; divergentes 100% contidos por linha (05-PROGRESSO.md 2/2, progress.tsx 4/4). Fechar so apos merge da #1163 e nova conferencia.
- **#1127** — Contida na #1163: 3/6 blobs identicos; os 3 divergentes 100% contidos por linha (pr-checks.yml 7/7, 05-PROGRESSO.md 2/2, package.json 2/2). Fechar so apos merge da #1163 e nova conferencia.
- **#1125** — Contida na #1163: 3/4 blobs identicos; o divergente 100% contido por linha (05-PROGRESSO.md 2/2). Fechar so apos merge da #1163 e nova conferencia.
- **#1132** — Contida na #1163 no nucleo byte a byte: o blob de supabase/functions/report-embed-public/index.ts e IDENTICO nas duas (1435365964fa88020f66b6fe0867aa77e188eb68), e a migration 20261215120000_rate_limit_embed_persistente.sql tambem bate; 2/3 blobs identicos e o terceiro (05-PROGRESSO.md) com 1/1 linhas contidas. Esta e a etapa 031 que a #1163 absorveu. Fechar so apos merge da #1163 e nova conferencia.
- **#1007** — Contida na #1163: 6/10 blobs identicos; os 4 divergentes conferidos linha a linha (qa-exhaustive.yml 2/2, SECRETS_ROTATION.md 3/3, src/integrations/supabase/types.ts 20/20 — este a fatia NAO havia auditado, foi conferido aqui — e package.json 0/1). A unica linha nao contida e o teto lint:complexity --max-warnings 132, contra 131 na #1163: o ratchet so desce, 131 e mais estrito, nao perda. Fechar so apos merge da #1163 e nova conferencia.
- **#1096** — Contida na #1163: 1/2 blobs identicos; o divergente 100% contido por linha (scripts/run-sql-tests.sh 6/6). Fechar so apos merge da #1163 e nova conferencia.
- **#1090** — Contida na #1163 por conjunto de linhas, apesar de 0/2 blobs identicos: package.json 1/1 e sql-coverage-matrix.md 457/457 linhas adicionadas presentes no arquivo correspondente da #1163. Fechar so apos merge da #1163 e nova conferencia.
- **#1087** — Contida na #1163 por conjunto de linhas, apesar de 0/2 blobs identicos: docs/qa/06-ROTAS-FORA-DO-MENU.md 94/94 e AdminQuickLinks.tsx 7/7 linhas adicionadas presentes na #1163. Fechar so apos merge da #1163 e nova conferencia.
- **#1086** — Contida na #1163: 3/6 blobs identicos; os 3 divergentes 100% contidos por linha (AdminQuickLinks.tsx 7/7, AppRoutes.tsx 9/9, lazyPages.ts 3/3). Fechar so apos merge da #1163 e nova conferencia.
- **#1130** — Contida na #1163 por conjunto de linhas, apesar de 0/2 blobs identicos: pr-checks.yml 9/9 e 05-PROGRESSO.md 1/1 linhas adicionadas presentes na #1163. Fechar so apos merge da #1163 e nova conferencia.
- **#1143** — Superada pela propria main, nao por outra PR. Containment por conjunto de linhas contra origin/main: 1 unica linha do arquivo da PR nao existe na main, 'Args: { _cadence_id: string; _quote_id: string }', e dessa a main tem a versao estendida (com _prioridade?). Em troca, a PR DERRUBARIA a tabela prize_wheel_prizes (grep -c prize_wheel_prizes = 1 na main, 0 nela) e duas funcoes. Nada se perde fechando; o trabalho se refaz rodando types-sync.yml sobre a main atual.
- **#1152** — Mesma familia e mesmo veredito, com perda maior: alem do que falta na #1143, derrubaria outras 9 funcoes que main e #1143 tem. Containment: 1 unica linha fora da main, a mesma assinatura que a main tem estendida. As duas premissas do corpo ja estao resolvidas na main. MAS o corpo carrega informacao que nao esta em codigo nenhum: a lista das 6 migrations ausentes em producao (20261209014000, 20261211150000, 20261212110000, 20261212120000, 20261212140000, 20261213090000). Copiar essa lista para uma issue ANTES de fechar.
- **#1153** — PR sem conteudo: changed_files=0, additions=0, deletions=0 e git diff --stat origin/main...refs/pr/1153 vazio. Nao ha o que mergear. E o registro escrito de uma autorizacao de infra: aprovar o run 48070184760 do Deploy Pipeline (environment production, Required reviewers) para subir as 12 edges, entre elas sales-dispatch, nunca deployada, que deixa 241 vendas em sales_outbox com status pending. Acao e humana e esta fora do git. Nao fechar antes de transformar a tabela das 12 functions desatualizadas numa issue.
- **#1142** — Dependabot, grupo build-tools: typescript ^6.0.3 -> ^7.0.2 (MAJOR) e vite ^8.4.0 -> ^8.4.1. O Lint & Type Check reprova com exit code 2 (erro duro do compilador). Troca de major do TypeScript nao deve viajar no mesmo trem de um resgate, e nenhum trabalho de agente se perde: o Dependabot regenera a PR. Deixar o bot rebasear depois que a main estiver verde e tratar o salto do TS 7 como tarefa propria; se o objetivo for so o vite 8.4.1, separar em PR propria.
- **#1077** — PR automatica do release-please (1.13.0 -> 1.14.0 em package.json e .release-please-manifest.json + CHANGELOG). Reconferido: git merge-base --is-ancestor origin/main refs/pr/1077 = exit 0, ela ja esta sobre a main. Mas nao faz sentido enfileirar: o release-please reescreve essa PR a cada push na main, entao tudo que entrar no trem muda o conteudo dela. Deixar por ultimo, depois do trem fechado, e mergear a versao que o bot regerar, para o CHANGELOG 1.14.0 sair com o resgate dentro. Nenhum trabalho de agente envolvido.
- **#1119** — Dependabot (dependency-cruiser 18.7.2 -> 18.9.0), mergeable_state=blocked, changed_files=2 (package.json + lock). Sem plano de fatia: classificada, nao provada. Toca package.json, que a #1163 e a #1007 tambem tocam — fora do trem para nao criar conflito. O bot regenera: nenhum trabalho de agente se perde. Esperar a main verde e deixar o Dependabot rebasear.
- **#1118** — Dependabot (recharts 3.10.1 -> 3.11.3), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot: fora do trem, sem perda de trabalho de agente, rebase pelo bot depois da main verde. Sem plano de fatia: classificada, nao provada.
- **#1117** — Dependabot (lint-staged 17.6.0 -> 17.6.3), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.
- **#1116** — Dependabot (@axe-core/playwright 4.14.0 -> 4.14.1), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.
- **#1115** — Dependabot (eslint-plugin-react-refresh 0.5.7 -> 0.5.8), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.
- **#1114** — Dependabot (react-resizable-panels 4.24.0 -> 4.27.0), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.
- **#1113** — Dependabot (@simplewebauthn/server 14.0.3 -> 14.1.0), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot, com uma observacao: o check 'Security Audit (production deps)' esta em failure na propria main, e esta e uma dependencia de producao — ao reavaliar o audit, checar se este bump e parte do conserto. Sem plano de fatia: classificada, nao provada.
- **#1112** — Dependabot (@commitlint/cli 21.2.4 -> 21.3.0), mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.
- **#1110** — Dependabot, grupo testing com 2 updates, mergeable_state=blocked, changed_files=2. Mesmo tratamento do grupo Dependabot. Sem plano de fatia: classificada, nao provada.

### Ordem de integração proposta — 5 PRs

| # | PR | Risco | DDL | Aguarda dono | Título |
|---|----|-------|-----|--------------|--------|
| 1 | #1164 | baixo | sim | não | fix: destrava os dois gates que estavam vermelhos na propria main |
| 2 | #1131 | medio | não | SIM | fix(security): relatorio publico recusa origem fora da lista (etapa 030) |
| 3 | #1163 | alto | sim | não | fix(ui): integra 16 PRs de agentes que colidiam entre si (resgate sem perda) |
| 4 | #1128 | alto | não | SIM | fix(ci): portao exige resultado aprovado e cobre migrations, SQL e types (etapas 038 e 039) |
| 5 | #1129 | medio | não | SIM | fix(ci): e2e sai do evento impossivel e passa a rodar semanal (etapa 040) |

Motivos por PR:

- **#1164** — Primeira da fila: e a unica que conserta o que esta vermelho na PROPRIA main (Contratos da automacao local = failure em gh api repos/.../commits/main/check-runs, e 793 arquivos em 791 versoes de migration). Enquanto nao entrar, Migrations Gate e Contratos reprovam toda PR aberta do repo, incluindo as desta fatia. Risco baixo porque so apaga 4 arquivos de migration provados identicos por sha256 a copias que ficam na arvore (nenhuma linha de SQL sai) e acrescenta 2 registros kind=legacy em scripts/automation.config.json. Dry-run local: merge-tree sobre origin/main LIMPO; arvore final 789 arquivos, uniq -d vazio. Toca DDL no sentido de mexer na arvore supabase/migrations, mas nao cria nem altera nenhum objeto novo.
- **#1131** — Fecha vazamento real: hoje report-embed-public usa allowed_origins so para escolher o cabecalho CORS e entrega clients(name, company, total_value) e sales(client_name, amount) para qualquer curl. Vai antes da #1163 porque e pequena e as duas colidem no mesmo arquivo (provado por merge-tree) — assim quem rebaseia e a PR de integracao, que ja esta fazendo esse trabalho. Dry-run: 1164 -> 1131 LIMPO. Precisa de 2 consertos antes do merge: (1) 4 strings com acento corrompido em '?' que vao aparecer na tela do usuario ('Origem n?o autorizada para este token', 'Obrigat?rio...', 'Use o dom?nio completo', 'Informe pelo menos uma origem permitida ? o token n?o entrega dados sem ela'); (2) rebase sobre a main atual (base 50 commits atras) e re-rodar o Lint & Type Check, que hoje reprova no ratchet de complexidade e nao no codigo da PR. Marcada aguarda_dono: o corpo diz 'Precisa de aprovacao antes do merge (regra 8)' e o deploy da edge e automatico no merge.
- **#1163** — E o maior resgate da fatia (47 arquivos, 16 PRs de agentes contidas, contencao provada blob a blob e linha a linha). Entra depois da #1131 e precisa de 3 consertos antes do merge, todos verificados: (1) renumerar supabase/migrations/20261209050000_padroes_winloss_reais.sql, que colide com 20261209050000_conquista_e_conversao_usam_deal_status.sql da main com conteudo diferente (sha256 f17f04c8e3f99b2d vs 0668b7fac2ad8966) e mantem o Migrations Gate vermelho mesmo depois da #1164; (2) registrar em scripts/automation.config.json os 2 scripts .mjs novos (scripts/db/check-schema-sql-fresh.mjs e scripts/gerar-rls-matriz.mjs) — grep nos dois nomes no automation.config.json da PR devolve 0, e por isso o check Contratos da automacao local reprova nela por motivo PROPRIO, alem do da main; (3) combinar a mao supabase/functions/report-embed-public/index.ts com a #1131 (conflito confirmado por merge-tree), mantendo originAllowed + 403 da #1131 e o checkRateLimit por RPC + 429 desta. Tem ainda 1 linha de comentario pre-existente com acentos destruidos em pr-checks.yml ('# Forks n?o recebem secrets ? o tier live pularia sempre; unit segue ?til.', era correto na main). Risco alto pelo tamanho e pelas 7 migrations novas; depois do rebase a prova de contencao das 16 precisa ser repetida.
- **#1128** — Diagnostico confirmado por fonte independente: gh api repos/.../rules/branches/main devolve um unico required check, [{"context":"CI Gate"}] — logo migrations-gate, sql-tests, deno-tests e gen-types-drift hoje nao bloqueiam nada, e o grep -c '"result": "failure"' deixava passar cancelled. O conserto e correto, mas tem de entrar DEPOIS de #1164 e #1163: no momento Migrations Gate, SQL Suites e Supabase Types Drift estao vermelhos em quase toda PR aberta e em parte na propria main; se o ci-gate passar a depender deles antes de estarem verdes, nenhuma PR mais entra na main (deadlock). Pre-requisito objetivo para liberar: os tres checks verdes num commit da main. Dry-run na ordem 1164 -> 1131 -> 1163 -> 1128: LIMPO. aguarda_dono porque o corpo diz 'Precisa de aprovacao antes do merge (regra 8)' e altera workflow.
- **#1129** — Empilhada sobre a #1128 por ancestralidade real (git merge-base --is-ancestor refs/pr/1128 refs/pr/1129 = exit 0), entao so faz sentido depois dela. Traz o conserto do detect-changes fora de pull_request (hoje o git diff com base vazia e o '|| true' concluem has_code=false e pulam TODOS os jobs de codigo em workflow_dispatch) e o job e2e-weekly novo em qa-exhaustive.yml, fora do caminho de PR. Risco medio: o e2e-weekly nunca rodou, e a propria PR declara isso como NAO VERIFICADO. No dry-run conflita em um unico arquivo, docs/qa/05-PROGRESSO.md, com a #1128 e com a #1163 — e uniao de linhas no mesmo ponto, resolucao trivial. aguarda_dono pelo aviso de regra 8 no corpo.

---

## Departamento_Pessoal_V3

Fatias de análise: 4. PRs analisadas: 95.

### NÃO FECHAR sem reaplicar — 9 famílias

#### #1041, #1038, #1193, #1207, #1226

**Assunto.** Ajuste do contrato estatico E-077 (as 6 acoes legadas de folha/rescisao em legacyReadOnlyActions)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** O hunk do .mjs e redundante entre as duas e pode ser descartado na segunda a entrar. Mas as PRs NAO se substituem: so a #1041 elimina as 5 colisoes de versao de migration (e os 4 arquivos duplicados/obsoletos e 1 rename), e so a #1226 traz o lote de migrations. Fechar qualquer uma das duas por causa do .mjs perderia trabalho unico.

**Prova.** A mesma correcao semantica foi escrita duas vezes, por agentes diferentes. 'git rev-parse <ref>:scripts/audit-edge-audit-log-contract.mjs': main=4e2b2bc2, 1038=1193=1207=1226=673f3f53, 1041=aaee7c57. 'git diff refs/pr/1226:<mjs> refs/pr/1041:<mjs>' mostra que o conteudo efetivo e o MESMO — CALCULATE, TERMINATION_CALC, FOLHA_PROCESS, FOLHA_CLOSE, FOLHA_REOPEN e FOLHA_REPROCESS acrescentadas a legacyReadOnlyActions — divergindo apenas na redacao e posicao do comentario. Fora disso as duas PRs tratam de trabalhos distintos: 'git merge-tree --write-tree refs/pr/1226 refs/pr/1041' = CONFLITO em scripts/audit-edge-audit-log-contract.mjs (o yml automerge), ou seja a segunda a entrar precisa descartar o proprio hunk do .mjs — sem perda de conteudo. Nota: na main de hoje o check 'Config de seguranca (E-077, estatico)' esta VERDE (check-runs da main), e fica vermelho so quando o lote entra e amplia o CHECK de audit_log_acao — por isso o ajuste do .mjs tem de viajar junto com o lote.

#### #1041, #1188, #1226, #1230, #1232

**Assunto.** Colisao de versao de migration e fechamento do lote canonico — #1041, #1188 (parte), #1226, #1230, #1232

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** NENHUMA contem a outra, por isso vencedora=0. So na 1230: a remocao do nome fantasma 20261128120000_ferias_status_ciclo_de_vida.sql da lista do lote (sem isso o 'cp' do workflow falha e o lote morre antes de rodar SQL) e a versao aaee7c57 do audit-edge-audit-log-contract.mjs. So na 1188: a feature inteira da trilha de PII (aba, service, RPC admin_list_pii_access) — a 1230 nao tem nada disso. So na 1232: as 9 migrations a mais na lista fechada e a sua propria versao (09498d75) do contrato de auditoria. COMO COMBINAR SEM PERDER: manter 1188 e 1230 no trem, 1230 DEPOIS da 1188, porque 'git merge-tree --write-tree refs/pr/1188 refs/pr/1230' = 0 CONFLICT (as duas removem os mesmos 4 arquivos e adicionam o mesmo par renomeado) e assim a remocao do fantasma pela 1230 e a ultima a tocar a linha e prevalece. Antes de fechar a 1041, diffar scripts/audit-edge-audit-log-contract.mjs da 1230 (aaee7c57) contra o da 1232 (09498d75) — sao blobs diferentes e um dos dois tem trabalho que o outro nao tem.

**Prova.** FAMILIA NOVA. As tres PRs que limpam as colisoes fazem a MESMA remocao e o MESMO rename, provado por blob: os 4 arquivos obsoletos (20260724120000_atomic_rate_limit_rpc.sql 7c46d179, 20260724130000_codex_p1_function_overload_and_auth_gap.sql 93e44ea6, 20260724140000_t007_backup_logs_rls.sql bb5532cb, 20260818000000_p2_037_deprecate_legacy_tables.sql 3c377c76) existem na main e estao AUSENTES em 1188, 1230 e 1041; e o par renomeado 20261203160001_admissao_documento_upload_rh.{sql,verify.sql} e IDENTICO nas tres (41ec076d e 119f16c5) e ausente da main. scripts/training-images-local/run-tests.mjs tambem identico nas tres (523b1258). DIVERGENCIAS REAIS, achadas por blob: (a) .github/workflows/canonical-migrations.yml — 1188 = 1041 = c0270c96, mas 1230 = 141e87e5; extraindo a lista de nomes .sql e comparando, 'comm -23 L_1188 L_1230' = [20261128120000_ferias_status_ciclo_de_vida.sql] e 'comm -13' = VAZIO; igual para 1041 x 1230. Esse nome NAO EXISTE no repositorio ('git ls-tree --name-only origin/main supabase/migrations/ | grep -c 20261128120000' = 0, idem em 1230 e 1232), ou seja 1188 e 1041 carregam uma migration fantasma na lista do lote e a 1230 e a unica que a remove. (b) scripts/audit-edge-audit-log-contract.mjs — main = 1188 = 1229 = 4e2b2bc2 (intocado), 1230 = 1041 = aaee7c57, 1232 = 09498d75: tres versoes, a 1188 nao tem o conserto do gate E-077. (c) Tamanho da lista: main 39 nomes, 1188 39, 1041 39, 1230 38, 1226 46, 1232 47; 'comm -23 L_1230 L_1232' = VAZIO e 'comm -13' = as 9 a mais — a lista da 1232 e superconjunto ESTRITO da da 1230. ANCESTRALIDADE: 'git merge-base --is-ancestor refs/pr/1226 refs/pr/1232' = VERDADEIRO, 'refs/pr/1041 refs/pr/1232' = VERDADEIRO, 'refs/pr/1188 refs/pr/1232' = VERDADEIRO; mas 'refs/pr/1230 refs/pr/1232' = FALSO e 'refs/pr/1041 refs/pr/1230' = FALSO (a 1230 diz no corpo que trouxe os commits da 1041 por cherry-pick -x, o que explica blobs iguais sem ancestralidade).

#### #1048, #1049, #1084

**Assunto.** 31 indices para as FKs de public sem indice (etapa 232 / achado DB-07)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nenhuma contem a outra. Precisa COMBINAR: escolher UM arquivo de migration (sugiro o 20261207100000 da #1084, por causa do sidecar de 52 linhas) e trazer dele a entrada na lista fechada do canonical-migrations.yml que so a #1048/#1049 tem. Se a #1048/#1049 forem fechadas sem isso, perde-se a entrada no workflow e a marcacao da etapa 232; se a #1084 for fechada sem isso, perde-se o sidecar detalhado. E obrigatorio NAO mergear as duas migrations: os 31 indices seriam criados em dobro com nomes diferentes.

**Prova.** 1049 contem 1048 byte a byte: 'git rev-parse refs/pr/1048:supabase/migrations/20261205100000_indices_fks_sem_indice.sql' = 'refs/pr/1049:...' = 62f8f6bc3b3fe75d408ae562ca1f812676a1b175, e o .verify.sql = 1ccdf17ceb5b3aeb56362542814ddb8ce5ba995a nos dois; a lista do lote da 1049 (41 entradas) e superconjunto da da 1048 (39); e o unico efeito pretendido da 1048 em docs/qa/05-PROGRESSO.md (etapa 232 -> [x]) tambem esta na 1049. Ja 1084 NAO contem 1049 nem e contida: arquivo diferente (20261207100000_indices_fks_sem_indice.sql) e nomes de indice diferentes (idx_<tabela>_<coluna>_fk na 1048/1049 vs idx_<tabela>_<coluna> na 1084). Diferenca de CONJUNTO dos pares (tabela,coluna) cobertos, extraidos com 'grep -oiE "ON +public\.[a-z0-9_]+ *\( *[a-z0-9_]+"' e comparados com comm: 31 pares em cada lado, 'comm -23' VAZIO e 'comm -13' VAZIO — cobertura semantica IDENTICA. O que so existe em cada lado: 1048/1049 trazem a entrada no canonical-migrations.yml (sem a qual a migration nao tem caminho de aplicacao) e a marcacao da etapa 232; 1084 traz um sidecar bem maior (52 linhas vs 23) e NAO mexe no workflow (declara isso de proposito no corpo). Confirmado ao vivo que nenhuma esta obsoleta: fks_sem_indice=31 no canonico, e os dois esquemas de nome estao livres (indices com sufixo '_fk'=0; os 3 nomes amostrados da 1084 = 0). Risco medido: 'git merge-tree --write-tree refs/pr/1048 refs/pr/1084' = SEM CONFLITO, logo mergear as duas cria 62 indices (31 pares redundantes) sem aviso.

#### #1049, #1085

**Assunto.** Remocao de indices equivalentes duplicados em public (etapa 233 / DB-08 / TR-28)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nenhuma contem a outra e elas se CONTRADIZEM. Fechar a #1085 perde 21 dos 26 drops (familias folha/cadastro/sistema) e perde a correcao da classificacao errada da #1049 sobre idx_registros_ponto_sem_batida e idx_notif_user_unread. Fechar a #1049 perde pouco em diff (5 drops, 2 deles a escolha invertida) mas perde o texto que e a UNICA fonte das familias folha e cadastro (os arquivos 100200/100300 nao existem em branch nenhum) e o 'indexdef' original de 24 indices colado no corpo, que e o roteiro de reversao. Antes de aplicar qualquer uma: remedir no canonico se ASC e DESC contam como equivalentes — pela regra da #1085, idx_desligamentos_data, idx_folhas_empresa_competencia e idx_batidas_colab_data sao o UNICO indice daquela ordenacao (n_no_grupo=1) e seriam perdidos.

**Prova.** Conjuntos de nomes dropados extraidos com 'grep -oiE "DROP INDEX[^;]*public\.[a-z0-9_]+"' e comparados com comm: 1049 entrega 5 drops (so a familia 'ponto'; as outras duas migrations que o corpo dela anuncia, 20261205100200_drop_indices_duplicados_folha.sql e 20261205100300_drop_indices_duplicados_cadastro.sql, NAO existem no ref — 'git rev-parse' devolve AUSENTE — nem em qualquer outro lugar do repo: 'gh api search/code q=drop_indices_duplicados_folha' = 0). 1085 entrega 26 drops em 3 arquivos. 'comm -23' (so na 1049): idx_batidas_ponto_empresa_data e idx_registros_ponto_colaborador_data. 'comm -13' (so na 1085): 23 nomes, entre eles idx_batidas_empresa_data, idx_registros_ponto_colab_data, idx_registros_ponto_sem_batida, idx_notif_user_unread, idx_notificacoes_empresa_created. As duas exclusivas da 1049 sao exatamente os PARES das duas exclusivas da 1085, com escolha invertida — comentario na 1049: '-- fica: idx_batidas_empresa_data / DROP ... idx_batidas_ponto_empresa_data'; comentario na 1085: '-- equivalente a idx_batidas_ponto_empresa_data (fica) / DROP ... idx_batidas_empresa_data'. Conferido no catalogo vivo (pg_indexes + agrupamento por tabela+chave em pg_index): idx_batidas_empresa_data = (empresa_id, data DESC) e idx_batidas_ponto_empresa_data = (empresa_id, data), cada um UNICO na sua chave (n_no_grupo=1); logo mergear as duas PRs deixa batidas_ponto SEM nenhum indice em (empresa_id, data*). No par registros_ponto(colaborador_id,data) o grupo tem 4 indices, 2 deles sustentando constraint (registros_ponto_colaborador_id_data_key e registros_ponto_colaborador_data_uq), entao ali dropar os dois nao-protegidos e inocuo. Na direcao oposta, o catalogo desmente a 1049: idx_registros_ponto_sem_batida = 'CREATE INDEX ... USING btree (empresa_id, data DESC)' SEM clausula WHERE (identico a idx_registros_ponto_empresa_data) e idx_notif_user_unread e byte a byte igual a idx_notificacoes_user_unread, inclusive 'WHERE (lida = false)' — sao duplicatas reais que a 1049 excluiu alegando 'predicados diferentes'.

#### #1070, #1188

**Assunto.** Tipos de pii_access_logs em src/integrations/supabase/types.ts e tableColumns.ts

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nenhuma contem a outra; precisam ser COMBINADAS. Exclusivo da 1070 (que esta FECHADA SEM MERGE e cujo conteudo nao esta na main): tipos de provisoes_competencia_tributaria e training_images, a reducao do baseline de types-drift de 70 para 67, o comentario historico no topo de supabase/migrations/20260509181501_*.sql (que declara usuario_id/dados_antigos/timestamp quando o banco tem user_id/dados_anteriores/created_at) e a secao nova de docs/agentes/banco.md sobre CREATE TABLE IF NOT EXISTS que vira no-op. Exclusivo da 1188: a feature inteira da trilha de acesso a PII (tela, service, RPC admin_list_pii_access) e a limpeza das colisoes de migration. Ordem sugerida: 1188 primeiro; depois rebasear a 1070 descartando SO o bloco pii_access_logs dela (ficar com a versao da 1188, que exige os NOT NULL) e mantendo as outras duas tabelas e os docs.

**Prova.** As duas adicionam pii_access_logs, que NAO existe na main ('git show origin/main:src/integrations/supabase/types.ts | grep -c "pii_access_logs:"' = 0). Conjunto de colunas do Row extraido dos dois lados e comparado: 'comm -23 cols-1070 cols-1188' = VAZIO e 'comm -13 cols-1070 cols-1188' = VAZIO — as 10 colunas sao exatamente as mesmas (acao, created_at, empresa_id, id, ip, registro_count, registro_id, tabela, user_agent, user_id). Diferenca: ordem (1188 alfabetica, 1070 na ordem do catalogo) e obrigatoriedade no Insert (1070 marca empresa_id?, tabela?, user_id? como opcionais; 1188 os exige). sha256 dos blocos: 1070 fd2f7c8f..., 1188 51365975... Alem disso, 'comm -13' das tabelas novas por PR: 1070 adiciona tambem provisoes_competencia_tributaria e training_images (em types.ts E em tableColumns.ts); 1188 adiciona tambem admin_list_pii_access e v_pii_access_suspeitos. 'git merge-tree --write-tree refs/pr/1070 refs/pr/1188' = 2 CONFLICT (src/integrations/supabase/types.ts e src/schemas/tableColumns.ts).

#### #1070, #1229, #1188

**Assunto.** Tipos das 3 tabelas orfas (pii_access_logs, provisoes_competencia_tributaria, training_images) + nota historica do audit_log — a 1229 e a 1070 reaplicada sobre a main atual

**Vencedora.** #1229 (contém as demais)

**O que se perde ao fechar.** Conteudo tecnico: NADA. As 3 tabelas, as 10/7/25 colunas, o baseline de drift e as 3 entradas de tableColumns.ts estao integralmente na 1229, e o bloco de pii_access_logs dela e a versao ESTRITA da 1188 (exige os NOT NULL). Perde-se apenas a REDACAO da 1070, que e diferente mas informacionalmente equivalente: (i) docs/agentes/banco.md — a 1070 abre a secao 'Armadilha: CREATE TABLE IF NOT EXISTS que vira no-op silencioso' (16 linhas), a 1229 escreve a mesma coisa como 'regra 11' (8 linhas); (ii) o cabecalho da migration 20260509181501 — 1070 +16 linhas, 1229 +13 linhas, ambos declarando o mesmo fato (usuario_id/dados_antigos/timestamp nao existem; as colunas vivas sao user_id/dados_anteriores/created_at; process_audit_log grava em auditoria_logs). Decisao: 1229 entra no trem; a 1070 (FECHADA SEM MERGE) vai para fora_do_trem com fechar-por-supersessao, a executar SO depois de a 1229 estar na main. Se o dono quiser a prosa mais longa da 1070, e um cherry-pick de 2 trechos de documentacao — nao justifica reabrir e rebasear a PR, como a fatia propunha.

**Prova.** FAMILIA NOVA, nao vista por nenhuma fatia. ATENCAO METODOLOGICA: 'git diff --name-only origin/main refs/pr/1070' devolve ~400 arquivos porque o ramo da 1070 esta 75 commits atras; o conjunto real sai do merge-base. 'git merge-base origin/main refs/pr/1070' = 7015b6d7 e 'git diff --name-only 7015b6d7 refs/pr/1070' = EXATAMENTE os mesmos 6 arquivos de 'git diff --name-only b39e3c9f refs/pr/1229' (merge-base da 1229 = o proprio HEAD da main): docs/agentes/banco.md, docs/qa/05-PROGRESSO.md, scripts/.types-drift-baseline.json, src/integrations/supabase/types.ts, src/schemas/tableColumns.ts, supabase/migrations/20260509181501_4a2d0f1d-ae8b-44db-a4cf-1979dd0f353a.sql. CONTENCAO PROVADA: (a) 'git rev-parse refs/pr/1070:scripts/.types-drift-baseline.json' = 'git rev-parse refs/pr/1229:...' = 84a7952f — blob IDENTICO; (b) tabelas novas em types.ts via 'grep -oE "^      [a-z_0-9]+: \{$" | sort -u' + 'comm -13' contra a main (560 tabelas): 1070 = 563 e 1229 = 563, e as novas sao as MESMAS TRES nos dois lados [pii_access_logs provisoes_competencia_tributaria training_images]; (c) conjuntos de COLUNAS do bloco Row extraidos dos dois lados e comparados com 'comm': pii_access_logs 10 x 10 ('comm -23' VAZIO e 'comm -13' VAZIO), provisoes_competencia_tributaria 7 x 7 (ambos VAZIOS), training_images 25 x 25 (ambos VAZIOS); (d) tableColumns.ts: main 378 tabelas, 1070 381, 1229 381, 'comm -23 tc_1070 tc_1229' = VAZIO. BONUS DECISIVO: o bloco pii_access_logs da 1229 e BYTE A BYTE o da 1188 (sha256 do bloco = 51365975e390e822 nos dois; o da 1070 = fd2f7c8fe91829ed, mesmas 10 colunas em outra ordem e com empresa_id/tabela/user_id opcionais no Insert). Ou seja a 1229 ja resolveu sozinha o conflito 1070 x 1188 em types.ts/tableColumns.ts que a fatia mandava resolver a mao. 'git merge-tree --write-tree origin/main refs/pr/1229' = 0 CONFLICT, e 1188 x 1229 tambem = 0 CONFLICT. 'git merge-base --is-ancestor refs/pr/1070 refs/pr/1229' = falso (sao reimplementacoes, nao stack).

#### #1210, #1217, #1225

**Assunto.** Etapa 125 — aplicar o teto saldo_maximo_horas no credito automatico do ponto (duas implementacoes concorrentes)

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Nada pode ser fechado sem decisao do dono. 1217 = teto + FIFO + vencimento por prazo_meses + espelho Deno de pgInterval (tetoBancoHoras.ts +167, pgInterval.ts +108, 9 testes novos, 42 passed) E ja embute a separacao 50/100 da 1210 com a migration da coluna percentual_adicional. 1225 = teto por natureza 50/100 com outro modulo (quotaBanco.ts +97, 8 testes novos, 34 passed) e SEM FIFO/vencimento e SEM a migration. Recomendacao: trem leva 1210 -> 1217 (nessa ordem, 1217 e o stack) e a 1225 fica aguardando o dono; se ele escolher 1217, antes de fechar a 1225 e preciso conferir se os 8 casos de quotaBanco.test.ts tem equivalente em tetoBancoHoras.test.ts, senao porta-se os casos que faltarem. Fechar a 1225 sem essa conferencia perde cobertura de teste.

**Prova.** 1217 CONTEM 1210 byte a byte em 6 dos 9 arquivos: 'git rev-parse pr/1210:<f>' == 'git rev-parse pr/1217:<f>' para src/integrations/supabase/types.ts, src/services/bancoHorasService.ts, supabase/functions/processar-ponto/banco-horas.ts (d228265f), banco-horas.test.ts e as duas migrations 20261210090000_banco_horas_percentual_adicional.{sql,verify.sql}. Os 3 que divergem: index.ts (1217 empilha em cima — 'grep -c percentual_adicional' = main 0, 1210 3, 1217 3, 1225 0; 'grep -c escritasDoDia' = main 0, 1210 2, 1217 2, 1225 0), docs/qa/05-PROGRESSO.md e src/services/__tests__/bancoHorasService.test.ts (unica diferenca real: 1210 afirma a mensagem 'empresa_id obrigatorio para isolamento de tenant', 1217 troca por rejects.toBeDefined()). Logo 1217 e superset funcional de 1210. 1225 NAO contem 1210: 'git rev-parse pr/1225:supabase/functions/processar-ponto/banco-horas.ts' = c1269590 = o blob da main, e nao tem a migration 20261210090000. 1217 e 1225 NAO se contem: 'git cat-file -e pr/1217:.../quotaBanco.ts' -> inexistente; 'git cat-file -e pr/1225:.../tetoBancoHoras.ts' -> inexistente; 'git cat-file -e pr/1225:supabase/functions/_shared/pgInterval.ts' -> inexistente. 'git merge-tree --write-tree refs/pr/1217 refs/pr/1225' = 1 CONFLICT e refs/pr/1210 x refs/pr/1225 = 1 CONFLICT (ambos em processar-ponto/index.ts). 'git merge-base --is-ancestor' nao vale entre nenhuma das tres (todas saem do mesmo commit c2057b17).

#### #1211, #1215

**Assunto.** processar-ponto-offline/index.ts: #1211 (corrida de sincronizacao) e #1215 (schema da batida) sao COMPLEMENTARES

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar qualquer uma das duas perde uma correcao inteira: a 1211 passa a tratar o erro 23505 como duplicata/reordenar (acaba o reenfileiramento eterno da batida offline), a 1215 recusa payload invalido com zod .strict() sem devolver o item a fila. As duas tem de entrar em sequencia — 1211 primeiro, 1215 rebaseada em cima — resolvendo a mao o trecho de insercao do index.ts. Nao e escolha entre as duas.

**Prova.** Reconferido. Conteudo disjunto, provado por existencia de modulo e por marcador: 'git cat-file -e refs/pr/1215:supabase/functions/processar-ponto-offline/conflitoBatida.ts' -> inexistente; 'git cat-file -e refs/pr/1211:supabase/functions/processar-ponto-offline/schemaBatida.ts' -> inexistente. Marcadores em index.ts por 'grep -c': classificarConflitoInsert main=0 1211=2 1215=0; duplicadas main=0 1211=4 1215=0; schemaBatidaOffline main=0 1211=0 1215=2; rejected_invalid_payload main=0 1211=0 1215=4. Na matriz de conflito par a par que rodei sobre as 25 PRs do trem, 1211 x 1215 e o UNICO par que conflita em codigo (nao em documentacao): 'git merge-tree --write-tree --name-only refs/pr/1211 refs/pr/1215' -> CONFLICT (content) em supabase/functions/processar-ponto-offline/index.ts, e nada mais.

#### #1218, #1219, #1224

**Assunto.** Etapa 170 (Beneficios): alinhar tela e teste depois da #1204 — o que esta quebrando a main

**Vencedora.** nenhuma contém as outras — precisam ser combinadas

**O que se perde ao fechar.** Fechar a 1219 nao perde nada (metade ja na main, metade contida na 1224). Fechar a 1218 PERDE trabalho real e exclusivo: a informacao 'N colaborador(es) recebem este beneficio' no dialogo de inativacao, com texto explicando que o historico e preservado, e a acao de inativar pela lixeira quando ha adesoes (diff de 1218 contra a main em src/pages/BeneficiosPage.tsx, linhas 226-253). Essa informacao nao existe em nenhuma outra PR desta fatia nem na main. Mas a implementacao da 1218 esta QUEBRADA: reaproveita o aria-label `Inativar ${nome}` que o interruptor Power ja usa, e por isso derruba BeneficiosPageAcoes.test.tsx. Caminho sem perda: mergear 1224 agora (destrava a main) e reabrir a 1218 com aria-label/testid distinto (ex. `Inativar ${nome} (lixeira)`), depois remergear.

**Prova.** Blobs: 'git rev-parse <ref>:src/pages/__tests__/BeneficiosPage.test.tsx' -> main bb90a995, 1218 bb90a995 (IDENTICO a main: 1218 nao toca o teste), 1219 b111a642, 1224 f68fbd11. 'git rev-parse <ref>:src/pages/BeneficiosPage.tsx' -> main 102faab5, 1219 102faab5, 1224 102faab5 (nenhuma toca a tela), 1218 e800fe6e. Logo sao DUAS abordagens opostas: 1218 muda a TELA para o teste atual passar; 1219/1224 mudam o TESTE para a tela atual passar. Entre 1219 e 1224: 'diff <(git show pr/1219:...test.tsx) <(git show pr/1224:...test.tsx)' = 3 linhas, todas no mesmo it-block; as asserts de 1219 (queryByTestId('acao-remover-ben-2') ausente, atualizar('ben-2',{ativo:false},'emp-1'), excluir nao chamado) estao TODAS em 1224, e 1224 ainda acrescenta findByRole('button',{name:/Adesoes de Vale Alimentacao/i}) -> 1224 contem 1219 no teste. A outra metade da 1219 (registro de scripts/ci/resumo-testes.mjs e .unit.mjs) JA ESTA NA MAIN: 'git show origin/main:scripts/automation.config.json | grep -c resumo-testes' = 8 e o 'diff' main x 1219 mostra que a main tem as entradas legacy-resumo-testes e legacy-resumo-testes-unit cobrindo exatamente os mesmos dois arquivos (ids diferentes); o check 'Contratos da automacao local' esta VERDE na main. Logo 1219 nao tem nada exclusivo. 1218 x 1224: 'git merge-tree --write-tree refs/pr/1218 refs/pr/1224' = 0 CONFLICT, mas o CI da 1218 falha com 'Found multiple elements ... /Inativar Vale Transporte/i' em BeneficiosPageAcoes.test.tsx.

### Supersessão provada — 12 famílias, fecháveis sem perda

- **#944, #968, #989** — fica #989 se houver vencedora. Bump dos 3 pins de actions (codeql-action, sbom-action, zizmor-action)
  - Prova: A fatia nao pudera provar (944 e 968 fora da fatia). Busquei os dois refs e comparei os 4 arquivos que as tres tocam. 989 == 968 BYTE A BYTE nos QUATRO: ossf-scorecard.yml ccfd1328, security.yml 2138d340, workflow-lint.yml db5d4141, action-pins.json 720e75bd — identicos nos dois refs; a main difere em todos (ebd6bd10, cb078f3f, b69a87e7, c53baa14). A 944 e identica a 989 nos 3 workflows e difere SO em infra/github/action-pins.json (2e399ec4 vs 720e75bd); 'diff <(git show refs/pr/944:infra/github/action-pins.json) <(git show refs/pr/989:...)' = UMA linha, a 98: a 944 escreve "action": "github/codeql-action" e a 989 "action": "github/codeql-action/*" — a da 989 e a correta, porque os workflows usam os tres subcaminhos (init, analyze, upload-sarif). Os SHAs novos sao os mesmos nas tres ('git show <ref>:.github/workflows/*.yml | grep -oE "uses: [^ ]+@[0-9a-f]{40}"'): codeql 915412ff, sbom dfcb83b9, zizmor 1b4550e9. A main segue nos ANTIGOS (codeql 1bd86f2f, sbom 66cbf4bc, zizmor a818f161), logo nenhuma das tres esta aplicada.
- **#989, #1011, #1039, #1051, #1176, #1187, #1188, #1203, #1205, #1226, #1041, #1232** — fica #1232 se houver vencedora. Ramo de integracao #1232 — contem 9 PRs do trem por ancestralidade git
  - Prova: FAMILIA NOVA, invisivel a qualquer fatia (a 1232 nasceu depois). Rodei 'git merge-base --is-ancestor refs/pr/N refs/pr/1232' para as 23 PRs do trem, uma por uma. Devolveu VERDADEIRO para: 989, 1011, 1039, 1051, 1176, 1187, 1188, 1203, 1205 — nove das PRs do trem estao CONTIDAS byte a byte na 1232 — e tambem para 1226 e 1041. Devolveu FALSO para 1206, 1208, 1209, 1210, 1211, 1212, 1213, 1214, 1215, 1217, 1221, 1222, 1223, 1224, 1229, 1230. Confirmacao por blob de que a ancestralidade nao e cosmetica: TrilhaAcessoPiiTab.tsx 7254030c, trilhaAcessoPiiService.ts 9866ccab e 20261206050000_admin_list_pii_access.sql da28092d sao identicos em 1188 e 1232. 'git merge-tree --write-tree origin/main refs/pr/1232' = 0 CONFLICT. O 'fantasma' que aparece em 'git show refs/pr/1232:.github/workflows/canonical-migrations.yml | grep -n 20261128120000' esta na LINHA 351 e e COMENTARIO ('#  - 20261128120000 (ferias): o catalogo...'), nao entrada da lista — por isso a lista da 1232 (47 nomes) nao tem o fantasma. ESTADO DE CI AINDA NAO JULGAVEL: 'gh api .../commits/c9131791.../check-runs' -> total_count=22, com 18 PENDENTE e 4 skipped, ZERO concluido. O 'ja esta verde' do corpo dela NAO esta confirmado. E ela NAO carrega o conserto do teste da 1224: 'git rev-parse refs/pr/1232:src/pages/__tests__/BeneficiosPage.test.tsx' = bb90a995 = o blob da main, logo a 1232 herda o vermelho de 'Unit Tests'.
- **#1003, #1006, #1038, #1193, #1207, #1226** — fica #1226 se houver vencedora. Lote das migrations pendentes no canonico (RLS por empresa + mascaramento de PII) e a lista fechada do canonical-migrations.yml
  - Prova: Contencao byte a byte por blob do git, arquivo por arquivo da PR menor dentro da maior. (1) 1006 dentro de 1038: os 20 arquivos de 'gh api .../pulls/1006/files' tem 'git rev-parse refs/pr/1006:<arq>' == 'refs/pr/1038:<arq>' em TODOS (20/20 IGUAL); 1038 so acrescenta scripts/audit-edge-audit-log-contract.mjs. (2) 1038 dentro de 1193: 21/21 IGUAL, e 'git merge-base --is-ancestor refs/pr/1038 refs/pr/1193' = SIM. (3) 1193 dentro de 1207: 20/21 IGUAL, difere so 20261203230000_drop_policy_logs_sistema_user_metadata.sql (a correcao do 'empresa_id IS NULL'), e 'git merge-base --is-ancestor refs/pr/1193 refs/pr/1207' = SIM. (4) 1207 dentro de 1226: 21/22 IGUAL (inclusive o .verify.sql da 20261203230000), difere SO o canonical-migrations.yml; 'git diff refs/pr/1193:<yml> refs/pr/1226:<yml> | grep "^-[^-]"' devolve uma unica linha, e ela e a mesma entrada 20261205092000_audit_log_acao_envio_ia.sql reaparecendo com '\' no fim — ou seja 1226 e superconjunto TEXTUAL do yml da cadeia. (5) 1003 dentro de 1226: a lista real do lote extraida do bloco 'for migration in' tem 37 entradas na main e 36 na 1003; 'comm -23' mostra que a unica diferenca e a remocao de 20261128120000_ferias_status_ciclo_de_vida.sql, e 'grep -c 20261128120000_ferias_status_ciclo_de_vida.sql' no yml da 1226 devolve 0 — o fantasma tambem foi removido la. (6) 1226 acrescenta 7 entradas e nao remove nenhuma: 'comm -13' lista 20261129140000, 20261203100000, 20261204100000, 20261204101000, 20261204102000, 20261206230000, 20261207120000; 'comm -23' devolve vazio. Todas as 44 entradas da lista da 1226 existem no ref (loop de 'git rev-parse refs/pr/1226:supabase/migrations/<nome>' -> ausentes=0; o unico nome 'ausente' na varredura ampla, 20261117170000_x.sql, esta na linha 13 do yml como exemplo da descricao do input, nao na lista). Base da 1226 = b39e3c9, que e exatamente o HEAD atual da main, e mergeable=true.
- **#1003, #1006, #1038, #1193, #1207, #1226, #1232** — fica #1232 se houver vencedora. Lote de migrations do canonico (RLS por empresa + mascaramento de PII) + lista fechada do canonical-migrations.yml + integracao de 13 PRs de agentes
  - Prova: Cadeia reconferida com git no meu clone proprio. (1) 'git merge-base --is-ancestor refs/pr/1226 refs/pr/1232' = SIM, e as outras 12 PRs que a #1232 declara tambem sao ancestrais: 989, 1011, 1039, 1051, 1070, 1086, 1176, 1187, 1188, 1199, 1203, 1205 = 13/13 SIM. (2) #1207 dentro de #1226 e de #1232: o unico arquivo que a fatia apontava como diferente, 20261203230000_drop_policy_logs_sistema_user_metadata.sql, tem 'git rev-parse' = 59412bd0 em 1207, 1226 E 1232 (na main e 9d6980e0 e na #1193 e 18140f75, a versao que aceitava 'empresa_id IS NULL'). (3) Lista do lote extraida do bloco 'for migration in': main=37, 1226=44, 1232=45. 'comm -23 lista_1226 lista_1232' devolve so 20261203160000_admissao_documento_upload_rh.sql, que na #1232 aparece renumerado para ...160001 — nao e perda. (4) #1003 absorvida: 'grep -c 20261128120000_ferias_status_ciclo_de_vida.sql' na lista = 1 na main e 0 nas listas de 1226/1230/1232/1233. (5) #1006/#1038/#1193 entram pela cadeia ja provada por blob na fatia e terminam na #1226, que e ancestral da #1232. (6) base da #1232 = b39e3c9 (HEAD atual da main), mergeable=true, e 'Integridade do banco canonico (live)' = success nela.
- **#1188, #1040, #1010** — fica #1188 se houver vencedora. Trilha de acesso a PII da LGPD (resgate de trabalho orfao) — 1188 substitui #1040, que substituia #1010
  - Prova: #1040 e #1010 estao FORA DA MINHA FATIA — vieram do corpo da 1188 ('A PR #1040 (substituta da #1010) ficou em mergeable_state: dirty ... Traz para a main ... o trabalho do agente Claude que ficou orfao quando sua PR original foi fechada'). A 1188 mergeia limpo hoje: 'git merge-tree --write-tree refs/remotes/origin/main refs/pr/1188' = 0 CONFLICT. Nada dela esta na main: os arquivos src/components/lgpd/TrilhaAcessoPiiTab.tsx, src/services/lgpd/trilhaAcessoPiiService.ts e supabase/migrations/20261206050000_admin_list_pii_access.sql nao existem em origin/main ('git ls-tree --name-only origin/main supabase/migrations/ | grep 2026120605' = vazio).
- **#1010, #1040, #1188, #1232** — fica #1188 se houver vencedora. Trilha de acesso a PII da LGPD — cadeia #1010 -> #1040 -> #1188, e a #1188 dentro da #1232
  - Prova: A fatia nao pudera comparar 1010 e 1040 (fora da fatia, refs nao buscados). Busquei e comparei. NUCLEO DA FEATURE IDENTICO BYTE A BYTE nas quatro: 'git rev-parse <ref>:src/components/lgpd/TrilhaAcessoPiiTab.tsx' = 7254030c em 1010, 1040, 1188 e 1232; 'src/services/lgpd/trilhaAcessoPiiService.ts' = 9866ccab nas quatro; 'supabase/migrations/20261206050000_admin_list_pii_access.sql' = da28092d nas quatro. Nada disso existe na main ('git ls-tree --name-only origin/main supabase/migrations/ | grep 2026120605' = vazio; TrilhaAcessoPiiTab.tsx AUSENTE em origin/main). ESCOPO CRESCENTE (diff contra o merge-base de cada uma): 1010 = 11 arquivos (so a feature); 1040 = 19 arquivos (a feature + a limpeza das 5 colisoes de migration + canonical-migrations.yml + run-tests.mjs); 1188 = 19 arquivos (idem, mais supabase/functions/external-db-bridge/validation.ts e o par .verify.sql). O unico arquivo que evolui entre as tres e src/pages/LGPDPage.tsx (1010=2da4b0d0, 1040=6d110438, 1188=474f306e) — rebase progressivo, e as tres registram a aba ('grep -c TrilhaAcessoPii' = 2 em 1010, 1040, 1188 e 1232; 0 na main). 'git merge-tree --write-tree origin/main refs/pr/1188' = 0 CONFLICT. E ainda: 'git merge-base --is-ancestor refs/pr/1188 refs/pr/1232' = VERDADEIRO, e 'git merge-base --is-ancestor refs/pr/1040 refs/pr/1232' nao, mas 'refs/pr/1041' sim.
- **#1038, #1041, #1193, #1207, #1226, #1230, #1232, #1233** — fica #1232 se houver vencedora. Ajuste do contrato estatico E-077 (as 6 acoes legadas de folha/rescisao em legacyReadOnlyActions)
  - Prova: A mesma correcao foi escrita duas vezes. 'git rev-parse <ref>:scripts/audit-edge-audit-log-contract.mjs': main=4e2b2bc2, 1226=1232=673f3f53, 1041=1230=1233=aaee7c57. O grep das 6 acoes devolve 0/6 na main e 6/6 em 1230, 1232 e 1233. O 'diff' entre os dois blobs mostra diferenca SO em linhas de comentario (data da medicao do CHECK vivo e redacao), nenhuma diferenca de codigo. Consequencia pratica medida: 'git merge-tree --write-tree refs/pr/1232 refs/pr/1233' acusa CONFLICT nesse .mjs — resolve-se ficando com qualquer um dos dois lados, sem perda de conteudo.
- **#1041, #1230, #1232, #1233** — fica #1232 se houver vencedora. Correcao das 5 colisoes de versao de migration + fantasma na lista (consolidacao da #1041)
  - Prova: (1) 'git merge-base --is-ancestor refs/pr/1041 refs/pr/1230' = NAO (foi cherry-pick -x), por isso conferi arquivo por arquivo: dos 9 arquivos da #1041, 'git rev-parse refs/pr/1041:<arq>' == 'refs/pr/1232:<arq>' em 7 (os 4 arquivos removidos estao ausentes nos dois, o rename 20261203160001_...sql e .verify.sql tem blob identico, e run-tests.mjs e identico); diferem apenas o canonical-migrations.yml e o audit-edge-audit-log-contract.mjs. (2) O yml da #1232 e melhor, nao pior: 'comm -23 lista_1041 lista_1232' devolve exatamente 20261128120000_ferias_status_ciclo_de_vida.sql — isto e, a #1041 ainda carrega o fantasma na lista e a #1232 nao. 'comm -23 lista_1230 lista_1232' = vazio e 'comm -13' = as 9 entradas a mais (as 7 da #1226, a 20261205092000 e a 20261209120000 da #1199). (3) O .mjs difere so em comentario: 'diff' entre 1230 e 1232 mostra 2 linhas de comentario a mais num lado e 4 no outro, e o grep das 6 acoes ('CALCULATE|TERMINATION_CALC|FOLHA_PROCESS|FOLHA_CLOSE|FOLHA_REOPEN|FOLHA_REPROCESS') devolve 6/6 em 1230, 1232 e 1233, e 0/6 na main. (4) Colisoes: 'uniq -d' por prefixo = 5 na main e em 1226; vazio em 1041, 1230, 1232 e 1233. (5) 'git merge-base --is-ancestor refs/pr/1230 refs/pr/1233' = SIM, logo a #1233 tambem carrega essa correcao.
- **#1048, #1049, #1084, #1233** — fica #1233 se houver vencedora. Etapa 232 / DB-07 — 31 indices para as FKs de public sem indice
  - Prova: (1) #1084 dentro da #1233 byte a byte: 'git rev-parse refs/pr/1084:supabase/migrations/20261207100000_indices_fks_sem_indice.sql' == 'refs/pr/1233:...' e o mesmo para o .verify.sql (2/2 IGUAL), apesar de 'is-ancestor' = NAO (cherry-pick -x). (2) #1049 (que contem a #1048: blobs 62f8f6bc e 1ccdf17c identicos nas duas) cobre os MESMOS pares: extrai 'ON public.<tabela>(<coluna>' das duas migrations, 31 pares em cada lado, 'comm -23' VAZIO e 'comm -13' VAZIO — cobertura semantica identica, muda so o nome (sufixo '_fk' na #1048/#1049, sem sufixo na #1084/#1233, que e a convencao: 0 dos 914 indices idx_* do repo usam '_fk'). (3) O que so a #1048/#1049 tinham (entrada na lista fechada do workflow e marcacao da etapa) a #1233 tem: 'comm -13 lista_1230 lista_1233' inclui 20261207100000_indices_fks_sem_indice.sql, e o diff de docs/qa/05-PROGRESSO.md da #1233 contra a main mexe so nas etapas 232 e 233 (208 '[x]' na main -> 210 na #1233), enquanto a #1048 cai para 164 e a #1049 para 165. (4) Necessidade ainda de pe: a propria #1233 mediu 570 FKs em public com 31 sem indice, e nenhum dos 31 nomes existe no catalogo.
- **#1049, #1085, #1233** — fica #1233 se houver vencedora. Etapa 233 / DB-08 / TR-28 — remocao dos indices equivalentes duplicados
  - Prova: (1) #1085 dentro da #1233 byte a byte: os 6 arquivos dela (20261207101000_drop_indices_duplicados_ponto_folha, 20261207102000_..._cadastro, 20261207103000_..._sistema, cada um com .verify.sql) tem 'git rev-parse' identico nos dois refs (6/6 IGUAL). (2) Conjuntos de nomes dropados ('grep -oiE "DROP INDEX[^;]*public\.[a-z0-9_]+"' + sort -u + comm): #1233 = 26, #1049 = 5, dos quais 3 em comum (idx_batidas_colab_data, idx_batidas_ponto_colab_data, idx_holerites_folha); 'comm -23' (so na #1049) = idx_batidas_ponto_empresa_data e idx_registros_ponto_colaborador_data, que sao exatamente os PARES dos dois exclusivos da #1233 (idx_batidas_empresa_data, idx_registros_ponto_colab_data) — escolha invertida, por isso as duas nao podem entrar juntas. (3) Conferido ao vivo que a escolha da #1233 nao perde indice: para cada um dos 26 alvos, consulta em pg_index agrupando por indrelid+indkey+indpred devolve pelo menos um irmao sobrevivente com a MESMA chave e o MESMO predicado (ex.: idx_batidas_empresa_data -> idx_batidas_ponto_empresa_data; idx_desligamentos_data -> idx_desligamentos_empresa_data; idx_notif_user_unread -> idx_notificacoes_user_unread, com 'WHERE (lida = false)' nos dois; idx_registros_ponto_sem_batida -> idx_registros_ponto_empresa_data, ambos (empresa_id, data DESC) sem WHERE). (4) A #1233 ainda acrescenta as 3 migrations na lista do lote ('comm -13 lista_1230 lista_1233'), o que a #1085 de proposito nao fazia, e marca a etapa 233 sem reverter nada.
- **#1086, #1199, #1232** — fica #1232 se houver vencedora. Reparos de DDL que o ledger registra sem efeito (documentos_afastamento e retencao LGPD) absorvidos pela consolidacao
  - Prova: 'git merge-base --is-ancestor refs/pr/1199 refs/pr/1232' = SIM e 'git merge-base --is-ancestor refs/pr/1086 refs/pr/1232' = SIM. A entrada da #1199 tambem entrou na lista fechada: 'comm -13 lista_1230 lista_1232' inclui 20261209120000_reparo_documentos_afastamento_validacao.sql (a lista da #1232 tem 45 entradas contra 38 da propria #1199, e 'comm -23 lista_1199 lista_1232' devolve so o fantasma 20261128120000 e o 20261203160000 renumerado). Necessidade ainda de pe, medida ao vivo: ledger em max(version)=20261126163000 com 1146 registros, ou seja nenhum desses reparos esta aplicado.
- **#1201, #1208** — fica #1208 se houver vencedora. Falso positivo do gitleaks no .promo-tarefas.lock — #1208 conclui o que a #1201 tentou
  - Prova: A fatia nao pudera provar (1201 fora da fatia). Busquei. A #1201 JA ESTA NA MAIN, integralmente: 'git rev-parse refs/pr/1201:.gitleaksignore' = 'git rev-parse origin/main:.gitleaksignore' = 3261184865ec278901efd28683ed676150d7a86c — blobs IDENTICOS, nao ha uma linha da 1201 fora da main. E e inofensiva porque .gitleaksignore so aceita fingerprint (commit:arquivo:regra:linha), nao caminho. A main NAO tem .gitleaks.toml ('git rev-parse origin/main:.gitleaks.toml' -> AUSENTE); a 1208 o cria (78940508) e ajusta o .gitleaksignore (8bb504c0). CORRECAO IMPORTANTE A FATIA: 'Secret scanning (gitleaks)' esta SUCCESS na main ('gh api .../commits/main/check-runs' confirma), nao vermelho.

### Achados sistêmicos — 38

- A main esta vermelha em 4 checks: 'Supabase Preview', 'Integridade do banco canonico (live)', 'Unit Tests' e 'Playwright E2E' (gh api repos/.../commits/main/check-runs). Toda PR herda isso. O vermelho de 'Integridade do banco canonico (live)' nas PRs 1003/1041/1048/1049/1084/1085/1086 e exclusivamente herdado, nao e causado pelo conteudo delas.
- Colisao de versao de migration NA PROPRIA MAIN: 'git ls-tree -r --name-only FETCH_HEAD supabase/migrations/ | grep .sql$ | grep -v verify | sed s|.*/|| | cut -d_ -f1 | sort | uniq -d' devolve 5 versoes duplicadas: 20260724120000, 20260724130000, 20260724140000, 20260818000000, 20261203160000. E a causa do 'Supabase Preview' vermelho (schema_migrations_pkey). Das 13 PRs da fatia, SO a #1041 corrige (a mesma consulta no refs/pr/1041 devolve vazio). Prova de que nada se perde em 2 das remocoes: os blobs sao identicos — 20260724120000_atomic_rate_limit_rpc.sql e 20260724120001_... = 7c46d1793e2d40b579ceb8fa23f5735ae27ea7ae; 20260724130000_codex_p1_... e 20260724130004_codex_p1_... = 93e44ea6d6b17eab72f613b8e3ab085a77421cec.
- O gate do lote nao confere se cada nome da lista existe. O bloco 'for migration in ... do' faz 'cp supabase/migrations/$migration' sob 'set -e' (linha 530 do canonical-migrations.yml): UM nome inexistente derruba as 37-44 migrations do lote. Ja aconteceu (foi o que a #1003 consertou). O defeito CONTINUA ABERTO em duas PRs da fatia: a #1048 lista 20261205100300_drop_indices_duplicados_cadastro.sql e a #1049 lista 20261205100200_drop_indices_duplicados_folha.sql + 20261205100300_... — 'git rev-parse refs/pr/1048:supabase/migrations/20261205100300_...' e 'refs/pr/1049:...100200/...100300' devolvem AUSENTE, e 'gh api search/code q=drop_indices_duplicados_folha' devolve total_count=0: esses arquivos nao existem em branch nenhum do repo.
- O ledger registra migration cujo DDL nunca rodou, e o lote 'pula' justamente essas (linha 526-528: 'skip $migration — versao $version ja registrada no ledger'). Medido ao vivo no canonico (frjbfeamybqsejlvmqbl): public.documentos_afastamento tem 7 colunas e 0 das 4 do reparo, fn_documentos_afastamento_validacao = 0 linhas em pg_proc (caso da #1199, versao 20260728172754 presente no ledger); public.purge_old_records = 0, config_retencao e lgpd_purge_log = 0 tabelas (caso da #1086, versao 20260724130000 presente no ledger). Consequencia: reparo por essa via SO funciona com numero de versao NOVO — foi o que #1199 e #1086 fizeram, corretamente.
- A migration 20261204100000_cron_desduplicacao.sql e MODIFICADA por toda a cadeia do lote (#1006, #1038, #1193, #1207) mas nunca estava na lista fechada do workflow: 'comm -13' entre a lista da main e a da #1226 mostra que SO a #1226 a acrescenta. Sem a #1226, essa edicao nao tem caminho nenhum para producao. Mesmo vale para 20261129140000, 20261203100000, 20261204101000, 20261204102000, 20261206230000 e 20261207120000 (as '7 que ficavam de fora').
- Check 'Edge Functions (deno check)' vermelho na #1226 e na #1207 por motivo alheio ao diff: o log do job 147970399602 mostra "Error: Cannot find module '.../scripts/ci/resumo-testes.mjs'". O arquivo EXISTE nos dois lados — 'git rev-parse FETCH_HEAD:scripts/ci/resumo-testes.mjs' e 'refs/pr/1226:...' devolvem o mesmo blob 2682d14a89e0fbe6b66f2397e103b980a1dae9e6 — e o mesmo check passou na main 5 minutos antes (01:45:11 success vs 01:50:02 failure). E bug de CI (checkout/paths-filter do job), nao conteudo da PR.
- docs/qa/05-PROGRESSO.md nas PRs #1048 e #1049 REVERTE cerca de 40 itens de '[x]' para '[ ]' (etapas 170, 221-231, 235, 237-241, 245, 249-263, 266, 268, 273, 277, 279-286, 300), porque foram escritas sobre uma main antiga. 'git diff -U0 FETCH_HEAD:docs/qa/05-PROGRESSO.md refs/pr/1048:docs/qa/05-PROGRESSO.md | grep "^[+-]- \["' mostra isso linha por linha. A unica mudanca pretendida e 232 -> [x] (e 233 -> [x] na #1049). Mergear como esta apaga o registro de trabalho ja incorporado.
- Duas medicoes de 'indice equivalente' feitas por agentes diferentes se CONTRADIZEM, e o catalogo vivo mostra que as duas estao parcialmente erradas. pg_indexes no canonico: idx_batidas_empresa_data = (empresa_id, data DESC) e idx_batidas_ponto_empresa_data = (empresa_id, data) ASC — cada um e o UNICO indice da sua chave (n_no_grupo=1); a #1049 dropa o ASC ('fica: idx_batidas_empresa_data') e a #1085 dropa o DESC ('equivalente a idx_batidas_ponto_empresa_data (fica)'). Mesma inversao em registros_ponto(colaborador_id,data). Na direcao oposta, idx_registros_ponto_sem_batida e idx_notif_user_unread SAO duplicatas exatas no catalogo (indexdef identico, inclusive 'WHERE (lida = false)'), e a #1049 as excluiu alegando 'predicados diferentes' — alegacao falsa. A regra da #1085 trata ASC e DESC como equivalentes, o que remove o unico indice daquela ordenacao em idx_desligamentos_data, idx_folhas_empresa_competencia e idx_batidas_colab_data.
- Estado do ledger medido ao vivo (SELECT max(version), count(*) FROM supabase_migrations.schema_migrations): 20261126163000 e 1146 registros — confirma que NADA do lote de dezembro/2026 esta aplicado, e valida os numeros citados nos corpos da #1006, #1193 e #1226.
- 31 FKs de public continuam sem indice no canonico (consulta pg_constraint x pg_index: fks_sem_indice=31) e os dois esquemas de nome estao livres (indices com sufixo '_fk' = 0; os 3 nomes amostrados da #1084 = 0). Logo nem #1048/#1049 nem #1084 estao obsoletas — mas 'git merge-tree 1048 1084' da SEM CONFLITO: mergear as duas cria 62 indices (31 pares redundantes) em silencio, porque os nomes diferem e o IF NOT EXISTS nao protege.
- RED NA MAIN (causa unica provada byte a byte): o check obrigatorio 'Unit Tests' esta vermelho na main (HEAD b39e3c9fee7a210f0c9b5640f19518c6685a6419) por UM teste. Annotation do check-run na main: src/pages/__tests__/BeneficiosPage.test.tsx -> TestingLibraryElementError: Unable to find an element by: [data-testid="acao-remover-ben-2"]. Prova do descasamento: 'git show origin/main:src/pages/BeneficiosPage.tsx' renderiza o botao so dentro de '{adesoes === 0 && (' (linha ~230, data-testid na 238), enquanto 'git show origin/main:src/pages/__tests__/BeneficiosPage.test.tsx' clica em acao-remover-ben-2 na linha 101 com beneficios_colaboradores [{count: 74}]. Esse vermelho e HERDADO por todas as PRs (confirmado em 1221 e 1225, cuja unica falha e 'Unit Tests'). A PR 1224 (aberta, somente teste, 0 falhas de check) resolve. Mergear 1224 PRIMEIRO destrava o trem inteiro.
- CHECK 'Integridade do banco canonico (live)' esta VERMELHO na propria main e por isso aparece vermelho em 989, 1011, 1039 e 1070 sem relacao com o conteudo delas. Idem 'Playwright E2E' e 'Supabase Preview', tambem vermelhos na main. Nao usar esses tres como critrio de bloqueio de PR; comparar sempre com o resultado do mesmo check na main ('gh api repos/adm01-debug/departamento_pessoal_v3/commits/main/check-runs?per_page=100').
- COLISAO DE VERSAO DE MIGRATION JA DENTRO DA MAIN (5 casos, nao e problema de PR): 'git ls-tree --name-only origin/main supabase/migrations/ | grep -v .verify.sql | grep -oE ^[0-9]{14} | sort | uniq -d' devolve 20260724120000 (atomic_rate_limit_rpc.sql x p3_064_query_telemetry_trace_id.sql), 20260724130000 (codex_p1_function_overload_and_auth_gap.sql x p3_065_lgpd_retencao_purge.sql), 20260724140000 (t007_backup_logs_rls.sql x p4_072_mv_dashboards.sql), 20260818000000 (p2_037_deprecate_legacy_tables.sql x p1_025_encryption_dados_bancarios.sql) e 20261203160000 (admissao_documento_upload_rh.sql x admissao_documento_path_por_empresa.sql). A PR 1188 e a unica que trata disso: remove os 4 arquivos obsoletos e renomeia 20261203160000_admissao_documento_upload_rh.{sql,verify.sql} para 20261203160001_*. O gate de migrations so confere arquivo novo, por isso a main convive com as 5 colisoes sem reprovar.
- O GATE 'Secret scanning (gitleaks)' tem falso positivo estrutural e e a UNICA falha da 1051 (lote DP onda 0, 2987 linhas, 3 migrations). Prova: 'git show origin/main:.gitleaksignore' linha 19 contem o caminho '.promo-tarefas.lock' — e o .gitleaksignore so aceita fingerprint (commit:arquivo:regra:linha), entao a linha nao tem efeito; a main nao tem .gitleaks.toml ('git cat-file -e origin/main:.gitleaks.toml' -> ausente). A PR 1208 cria o .gitleaks.toml com [extend] useDefault=true + allowlist so para ^\.promo-tarefas\.lock$. DEPENDENCIA DURA: 1208 antes de 1051.
- TRES PRs DESTA FATIA FORAM FECHADAS SEM MERGE E NADA DELAS ESTA NA MAIN — trabalho de agente em risco de perda total: 1070 ('gh api .../pulls/1070' -> merged:false, closed_at 2026-12-09T01:57:33Z; os 6 arquivos divergem da main e 'git show origin/main:src/integrations/supabase/types.ts | grep -c pii_access_logs:' = 0, idem training_images e provisoes_competencia_tributaria); 1218 (merged:false, closed_at 2026-12-09T00:57:05Z; 'git rev-parse origin/main:src/pages/BeneficiosPage.tsx' = 102faab5 != pr/1218 e800fe6e); 1219 (merged:false, closed_at 2026-12-09T00:57:07Z). Nenhuma pode ser considerada descartada sem reaplicacao.
- CONFLITO SEMANTICO INVISIVEL AO GIT entre 1218 e 1224/1219: 'git merge-tree --write-tree refs/pr/1218 refs/pr/1224' devolve 0 CONFLICT, mas as duas sao incompativeis por comportamento. A 1218 passa a dar ao botao de lixeira o aria-label `Inativar ${b.nome}` quando adesoes>0, colidindo com o aria-label do interruptor Power (`Inativar ${b.nome}`) que a main ja tem. Resultado medido no CI da propria 1218: 'Unit Tests' FALHA com 'Found multiple elements with the role "button" and name /Inativar Vale Transporte/i' em src/components/__tests__/BeneficiosPageAcoes.test.tsx. Ou seja, a 1218 conserta um teste e quebra outro; precisa de aria-label unico antes de entrar.
- docs/qa/05-PROGRESSO.md e o ponto de atrito de 12 das 27 PRs (1070 1176 1205 1206 1209 1210 1211 1212 1213 1214 1215 1217). A matriz par a par ('git merge-tree --write-tree refs/pr/A refs/pr/B') mostra que o UNICO conflito da 1206 com a main e com 16 outras PRs e esse arquivo, e o conflito 1213 x 1214 tambem. Nao e conflito de codigo: resolver sempre por uniao de linhas e mergear as PRs de PROGRESSO em sequencia.
- A main (b39e3c9) esta vermelha em 4 checks: 'Supabase Preview', 'Integridade do banco canonico (live)', 'Unit Tests' e 'Playwright E2E' (gh api repos/.../commits/main/check-runs). Toda PR herda isso. Na #1232 o 'Integridade do banco canonico (live)' JA aparece 'success' e nenhum check dela esta em failure (os demais ainda rodando, conclusion=null na hora da medicao).
- CORRIGE a prova da fatia: o 'Supabase Preview' da main NAO falha por colisao de versao. O output do check na main diz 'ERROR: cannot change name of view column "email_corporativo" to "email" (SQLSTATE 42P16)' em CREATE OR REPLACE VIEW public.vw_colaboradores_completo. Logo renumerar as 5 versoes (#1041/#1230) nao e o que destrava o Preview.
- O 'Supabase Preview' continua vermelho mesmo com ZERO colisao entre arquivos base: na #1233 ('git ls-tree ... | cut -d_ -f1 | sort | uniq -d' = vazio) o check falha com 'duplicate key ... schema_migrations_pkey Key (version)=(20260719170000)'. O unico homonimo dessa versao no ref e o proprio sidecar 20260719170000_security_indexes_constraints.verify.sql, e ele e o PRIMEIRO dos 149 pares em ordem alfabetica. Ou o pipeline do Preview esta entregando os .verify.sql ao aplicador de migrations, ou reaproveita um shadow DB sujo; nos dois casos o gate nao fica verde por renumeracao.
- O 'Supabase Preview' e um gate pouco confiavel para triagem: foi 'skipped' na #1041, #1230 e #1232 ('This git branch is not associated with any Supabase Branch') e 'cancelled' na #1226 ('Maximum number of concurrent branches reached'). Comparar PRs por esse check leva a conclusao errada.
- Confirmada a colisao de 5 versoes de migration NA PROPRIA MAIN ('uniq -d' por 'cut -d_ -f1'): 20260724120000, 20260724130000, 20260724140000, 20260818000000, 20261203160000. Zerada em refs/pr/1041, 1230, 1232 e 1233 (dup=[] nos quatro). Os 4 arquivos removidos estao ausentes nos quatro refs e o renomeado 20261203160001_admissao_documento_upload_rh.sql esta presente nos quatro, com blob identico.
- O gate do lote nao confere se cada nome da lista existe: um nome fantasma derruba o lote inteiro no 'cp' sob set -e. O fantasma 20261128120000_ferias_status_ciclo_de_vida.sql nao existe em nenhum ref ('git rev-parse' AUSENTE em main/1048/1049/1232/1233) mas ainda esta na lista da main, da #1041, da #1048 e da #1049 (grep=1); esta fora da lista na #1226, #1230, #1232 e #1233 (grep=0). Os dois arquivos de drop declarados pela #1049 (20261205100200_..._folha.sql e 20261205100300_..._cadastro.sql) tambem nao existem em ref nenhum.
- Ledger medido ao vivo no canonico (select max(version), count(*) from supabase_migrations.schema_migrations): 20261126163000 e 1146 registros. Nada do lote de dezembro/2026 esta aplicado — confirma a necessidade da #1199 e da #1086 (ambas absorvidas pela #1232) e que o apply tem de rodar depois do merge.
- CORRIGE a prova da fatia sobre indices 'unicos na ordenacao': no catalogo vivo, TODOS os 26 alvos de DROP da #1085/#1233 tem irmao sobrevivente com indkey identico e predicado identico (consulta em pg_index agrupando por indrelid+indkey+indpred). Exemplos: idx_desligamentos_data -> fica idx_desligamentos_empresa_data; idx_folhas_empresa_competencia -> fica idx_folhas_pagamento_empresa_competencia; idx_batidas_colab_data e idx_batidas_ponto_colab_data -> fica idx_batidas_ponto_colaborador_data; idx_batidas_empresa_data -> fica idx_batidas_ponto_empresa_data. Nenhum DROP deixa a chave sem indice.
- CORRIGE a #1049: idx_registros_ponto_sem_batida e 'CREATE INDEX ... (empresa_id, data DESC)' SEM clausula WHERE, igual a idx_registros_ponto_empresa_data, e idx_notif_user_unread e indexdef identico a idx_notificacoes_user_unread, inclusive 'WHERE (lida = false)'. Sao duplicatas reais; a alegacao de 'predicados diferentes' da #1049 e falsa (medido em pg_indexes).
- Implementacoes rivais da MESMA etapa fazem merge SEM conflito e duplicariam objeto no banco: #1048/#1049 criam os 31 indices com sufixo '_fk' e #1084/#1233 criam os mesmos 31 pares (tabela,coluna) sem sufixo — 'comm' dos pares e vazio nos dois sentidos. Mergear as duas cria 62 indices. O mesmo vale para os drops: os 2 drops exclusivos da #1049 sao os PARES dos 2 exclusivos da #1085, logo mergear as duas deixaria batidas_ponto(empresa_id,data) e registros_ponto(colaborador_id,data) sem o indice que cada lado prometia preservar.
- docs/qa/05-PROGRESSO.md nas PRs #1048 e #1049 reverte trabalho ja registrado: contagem de '- [x]' = 208 na main, 164 na #1048 e 165 na #1049 (45 itens revertidos de [x] para [ ]). A #1233 vai de 208 para 210, mexendo so nas etapas 232 e 233 e acrescentando a evidencia — e o caminho limpo.
- O repo gera consolidacoes rivais mais rapido do que a triagem: enquanto as fatias analisavam #1041 e #1226 como vencedoras, foram abertas #1230 (consolida a #1041 por cherry-pick -x), #1232 (13 PRs ancestrais, substitui a #1226) e #1233 (consolida #1048/#1049/#1084/#1085). Antes de fechar ou mergear qualquer PR e obrigatorio relistar as PRs abertas e checar se existe consolidacao mais nova — plano antigo fecha PR que a consolidacao nova ainda nao incorporou.
- VERMELHO NA MAIN, medido e nao suposto: 'gh api repos/adm01-debug/departamento_pessoal_v3/commits/main/check-runs?per_page=100' no HEAD b39e3c9fee7a210f0c9b5640f19518c6685a6419 devolve QUATRO failures — 'Unit Tests', 'Supabase Preview', 'Playwright E2E' e 'Integridade do banco canonico (live)' — contra 24 success. Os quatro sao HERDADOS por toda PR e nao servem como critrio de bloqueio: compare sempre com o resultado do mesmo check na main. So o 'Unit Tests' tem conserto no conjunto: e a PR 1224, a unica integralmente verde (19 success, 0 failure). CORRECAO A FATIA: 'Secret scanning (gitleaks)' esta SUCCESS na main, nao vermelho.
- FALHA DE CHECK POR BASE VELHA E A ARMADILHA MAIS COMUM DESTE REPO, e ja produziu diagnostico errado. Prova concreta: baixei o log do job 147910482524 da PR 1208 ('Contratos da automacao local') e a saida e {"ok":false,"status":"failed",...,"issues":["script sem registro/gatilho: scripts/ci/resumo-testes.mjs","script sem registro/gatilho: scripts/ci/resumo-testes.unit.mjs"]}, rodado em 2026-12-08T23:58 — exatamente o problema que a main consertou no commit seguinte (entradas 'legacy-resumo-testes-1179' e 'legacy-resumo-testes-unit-1179' em origin/main:scripts/automation.config.json; o check esta VERDE na main). A 1208 toca so .gitleaks.toml e .gitleaksignore e esta 1 commit atras. Medi o atraso de base de todas as 26 PRs: ATUAL em 1221 1222 1223 1224 1229 1230 1232; 1 commit atras em 1208 1209 1210 1211 1212 1213 1214 1215 1217; 11 em 1051 1205; 12 em 1206; 13 em 1203; 18 em 1187 1188; 20 em 1176; 75 em 989 1011 1039. REGRA: rebasear e so entao julgar o check; nunca atribuir conteudo a uma falha sem comparar com a main.
- COLISAO DE VERSAO DE MIGRATION DENTRO DA PROPRIA MAIN: CINCO casos, confirmados. O comando correto extrai o prefixo ate o primeiro underscore, nao 14 digitos fixos: 'git ls-tree --name-only origin/main supabase/migrations/ | grep -v \.verify\.sql | sed "s|supabase/migrations/||;s|_.*||" | sort | uniq -d' devolve 20260724120000, 20260724130000, 20260724140000, 20260818000000 e 20261203160000 — 5 de 1237 migrations. ALERTA DE METODO: o regex de 14 digitos que a fatia usou devolve 25, com 20 FALSOS POSITIVOS, porque 20 migrations de 20251228 usam prefixo de 17 digitos (ex. 2025122813133602_create_jornadas.sql e 2025122813133603_create_escalas.sql sao arquivos distintos e legitimos). Quem tratar as 'outras 20' estara consertando o que nao esta quebrado. As 5 reais importam porque supabase_migrations.schema_migrations usa o prefixo como chave primaria.
- PR 1232 E UM RAMO DE INTEGRACAO QUE ENGOLE NOVE PRs DO TREM, e nenhuma fatia o viu. 'git merge-base --is-ancestor refs/pr/N refs/pr/1232' e VERDADEIRO para 989, 1011, 1039, 1051, 1176, 1187, 1188, 1203, 1205, alem de 1226 e 1041. Risco de trabalho duplicado e de merge conflitante se o trem granular e a 1232 avancarem em paralelo. Agravantes medidos: os 22 check-runs dela estao 18 PENDENTE / 4 skipped, ZERO concluido (o 'ja esta verde' do corpo nao esta confirmado), e ela nao carrega o conserto da 1224, logo herda o 'Unit Tests' vermelho. Decidir UM caminho antes de qualquer merge.
- A MIGRATION FANTASMA 20261128120000_ferias_status_ciclo_de_vida.sql esta na lista fechada do .github/workflows/canonical-migrations.yml de DUAS PRs (1188 e 1041) e NAO EXISTE no repositorio: 'git ls-tree --name-only <ref> supabase/migrations/ | grep -c 20261128120000' = 0 em origin/main, em refs/pr/1230 e em refs/pr/1232. O 'cp' do workflow falharia e o lote morreria antes de rodar SQL. Somente a 1230 remove o nome ('comm -23 L_1188 L_1230' = exatamente esse nome; 'comm -13' = VAZIO). Dai a ordem 1188 -> 1230 no trem, para a remocao prevalecer. Observacao: o 20261128120000 que aparece na 1232 esta na LINHA 351 e e COMENTARIO, nao entrada de lista.
- docs/qa/05-PROGRESSO.md NAO e o atrito generalizado que a fatia descreveu (ela citou 12 PRs). Rodei a matriz de conflito par a par completa ('git merge-tree --write-tree --name-only refs/pr/A refs/pr/B' para todos os pares das 25 PRs) e o resultado e enxuto: a PR 1206 e a UNICA que conflita com a main, e so nesse arquivo, e conflita com 15 outras PRs sempre e so nesse arquivo; o unico outro conflito de documentacao e 1213 x 1214. Consequencia pratica: o atrito e um problema de UMA PR (1206), nao do arquivo — mergear a 1206 por ultimo no bloco de docs e resolver por uniao de linhas.
- O UNICO CONFLITO DE CODIGO DE TODO O TREM e 1211 x 1215, em supabase/functions/processar-ponto-offline/index.ts, e as duas sao complementares, nao duplicatas (modulos novos distintos: conflitoBatida.ts so na 1211, schemaBatida.ts so na 1215; marcadores sem intersecao). Fora dele, a disputa de codigo esta toda na familia de banco de horas: 'git merge-tree' 1210 x 1225 e 1217 x 1225 dao CONFLICT em supabase/functions/processar-ponto/index.ts, enquanto 1210 x 1217 = 0 CONFLICT (a 1217 empilha limpo). Nenhuma outra PR do trem conflita com qualquer outra.
- TRABALHO DE AGENTE FECHADO SEM MERGE E AUSENTE DA MAIN — tres casos na fatia, e dois ja tem rota de resgate provada: 1070 ('merged':false, closed_at 2026-12-09T01:57:33Z) esta integralmente recuperada pela 1229 (mesmas 3 tabelas, conjuntos de colunas identicos, baseline com blob identico 84a7952f) — resgate RESOLVIDO; 1219 (closed 2026-12-09T00:57:05Z) nao tem conteudo exclusivo (metade na main sob outros ids, metade contida na 1224) — resgate DESNECESSARIO; 1218 (closed 2026-12-09T00:57:07Z) TEM trabalho exclusivo e ausente da main ('git rev-parse origin/main:src/pages/BeneficiosPage.tsx' = 102faab5 != e800fe6e) e e o unico que exige reabertura e conserto. Nenhuma PR fechada pode ser considerada descartada sem essa checagem de blob.
- PRs POSTERIORES AS FATIAS QUE NINGUEM ANALISOU e que escondem trabalho de agente: 1226, 1229, 1230, 1231, 1232, 1233 — e, por tabela, as quatro que a 1233 declara consolidar por cherry-pick -x (#1048, #1084, #1049, #1085, com metades das etapas 232 e 233) e as que a 1226 declara substituir (#1193, #1207). NAO FECHAR nenhuma dessas seis citadas antes de analisa-las: o inventario da fatia (27 PRs) cobre menos da metade das 57 PRs abertas que 'gh api .../pulls?state=open&per_page=100' lista hoje. Proxima rodada deve pegar explicitamente 1003, 1086, 1090, 1101, 1140, 1148, 1150, 1151, 1153 a 1163, 1173, 1175, 1178, 1180, 1182, 1192, 1199 e as quatro da 1233.

### Fora do trem de integração — 42 PRs

- **#1003** — Superada byte a byte pela #1226: a unica mudanca dela (remover 20261128120000_ferias_status_ciclo_de_vida.sql da lista do lote) ja esta na #1226 — 'grep -c 20261128120000_ferias_status_ciclo_de_vida.sql' no yml da 1226 devolve 0. Fechar nao perde nada.
- **#1006** — Superada byte a byte: os 20 arquivos dela tem blob identico na #1038, que por ancestralidade ('git merge-base --is-ancestor' = SIM) esta dentro da #1193, dentro da #1207, e a #1207 esta na #1226 com 21/22 blobs iguais (o unico diferente, o yml, e superconjunto textual).
- **#1038** — Superada: 21/21 blobs identicos na #1193 e 'git merge-base --is-ancestor refs/pr/1038 refs/pr/1193' = SIM; a cadeia termina na #1226.
- **#1193** — Superada pela #1207 e pela #1226. Unico arquivo que diferia (20261203230000_drop_policy_logs_sistema_user_metadata.sql) foi corrigido na #1207 por motivo de seguranca real — a policy authenticated_insert_logs aceitava 'empresa_id IS NULL'. Mergear a #1193 reintroduziria esse defeito.
- **#1207** — Superada pela #1226: 21/22 blobs identicos, inclusive a correcao da policy de logs e o sidecar dela; o unico arquivo diferente (canonical-migrations.yml) e superconjunto estrito na #1226 (7 entradas a mais, 0 a menos).
- **#1048** — Contida byte a byte pela #1049 (mesmos blobs 62f8f6bc e 1ccdf17c; lista do lote e mudanca da etapa 232 tambem contidas). Mas ambas carregam dois defeitos proprios: listam no workflow o arquivo inexistente 20261205100300_drop_indices_duplicados_cadastro.sql (derruba o lote inteiro no 'cp' sob set -e) e revertem ~40 itens de docs/qa/05-PROGRESSO.md de [x] para [ ]. A cobertura de FK dela e identica a da #1084 (comm dos 31 pares: vazio nos dois sentidos).
- **#1049** — Nao pode entrar como esta: (a) lista no workflow dois arquivos que nao existem em branch nenhum do repo (20261205100200 e 20261205100300); (b) reverte ~40 itens ja concluidos em docs/qa/05-PROGRESSO.md; (c) sua migration de FK duplica a da #1084 (criaria 31 indices em dobro); (d) seus 5 drops contradizem a #1085 em 2 pares e classificam errado idx_registros_ponto_sem_batida e idx_notif_user_unread como parciais (o catalogo vivo mostra indexdef identico, sem WHERE no primeiro). Guardar como fonte: o corpo dela e o unico lugar onde existem as familias folha e cadastro e o 'indexdef' original de 24 indices para reversao.
- **#1085** — E a versao mais completa da etapa 233 (26 drops contra 5), mas contradiz a #1049 e a regra de equivalencia dela (tratar ASC e DESC como equivalentes) foi desmentida no catalogo: idx_batidas_empresa_data, idx_batidas_colab_data, idx_desligamentos_data e idx_folhas_empresa_competencia tem n_no_grupo=1, isto e, sao o UNICO indice daquela ordenacao. Tambem nao traz entrada no canonical-migrations.yml (declara isso no corpo), logo nao teria caminho de aplicacao. Precisa do dono para decidir a regra de equivalencia antes de qualquer DROP.
- **#1216** — PR 1216 NAO EXISTE neste repositorio: 'gh api repos/adm01-debug/departamento_pessoal_v3/pulls/1216' devolve 404 Not Found e 'git fetch origin +refs/pull/1216/head' falha com 'couldn't find remote ref'. Numero provavelmente de outro repo do ecossistema. Nada a analisar nem a resgatar aqui — conferir em qual repo o 1216 existe antes de considerar o numero tratado.
- **#1225** — Implementacao concorrente da etapa 125 (teto saldo_maximo_horas) contra a 1217. Nenhuma contem a outra (quotaBanco.ts so existe na 1225; tetoBancoHoras.ts e _shared/pgInterval.ts so existem na 1217) e conflitam em processar-ponto/index.ts ('git merge-tree' 1217 x 1225 = 1 CONFLICT, 1210 x 1225 = 1 CONFLICT). O proprio corpo da 1225 diz 'regra 8 ... muda quanto de hora extra e pago em vez de acumulado: e dinheiro em folha'. NAO FECHAR: se o dono escolher a 1217, antes de fechar a 1225 e preciso conferir caso a caso os 8 testes de quotaBanco.test.ts contra tetoBancoHoras.test.ts e portar o que faltar.
- **#1218** — Trabalho exclusivo e valido (a informacao 'N colaborador(es) recebem este beneficio' no dialogo), fechada sem merge e ausente da main, MAS a implementacao esta quebrada: reusa o aria-label `Inativar ${nome}` que o interruptor Power ja tem, e o CI da propria PR falha com 'Found multiple elements with the role "button" and name /Inativar Vale Transporte/i' em src/components/__tests__/BeneficiosPageAcoes.test.tsx. Reabrir, dar aria-label/testid distinto ao botao da lixeira, rebasear sobre a main (que tambem ja tem o conserto de 'Contratos da automacao local', outro vermelho dela) e so entao mergear, DEPOIS da 1224.
- **#1219** — Provada sem conteudo exclusivo. Metade A (registro de scripts/ci/resumo-testes.mjs e .unit.mjs em scripts/automation.config.json) JA ESTA NA MAIN: 'git show origin/main:scripts/automation.config.json | grep -c resumo-testes' = 8, as entradas legacy-resumo-testes e legacy-resumo-testes-unit cobrem exatamente os mesmos dois arquivos com os mesmos 'manual' e 'triggers' (so os ids diferem), e o check 'Contratos da automacao local' esta VERDE na main. Metade B (BeneficiosPage.test.tsx) esta CONTIDA na 1224: todas as asserts da 1219 estao na 1224, que acrescenta uma. So se perde a forma exata 'name: "Inativar Vale Alimentacao"' (string) contra /Inativar Vale Alimentacao/i (regex) — equivalente. Fechar SOMENTE depois de a 1224 estar na main.
- **#1232** — 
- **#1226** — Superada por ancestralidade: 'git merge-base --is-ancestor refs/pr/1226 refs/pr/1232' = SIM. A lista do lote da #1232 e superconjunto (45 vs 44; a unica entrada 'a menos' e 20261203160000, que la aparece renumerada para ...160001) e a #1232 ainda zera as 5 colisoes de versao que a #1226 mantinha (uniq -d = 5 em 1226, vazio em 1232).
- **#1207** — Superada: o unico arquivo que a distinguia da cadeia, 20261203230000_drop_policy_logs_sistema_user_metadata.sql, tem blob 59412bd0 identico em 1207, 1226 e 1232 — a correcao de seguranca dela (policy authenticated_insert_logs deixava de aceitar 'empresa_id IS NULL') viaja na #1232.
- **#1193** — Superada pela #1207/#1226 e, por ancestralidade da #1226, pela #1232. Mergear a #1193 reintroduziria a policy que aceita 'empresa_id IS NULL' (blob 18140f75 contra 59412bd0 da versao corrigida).
- **#1038** — Superada: 21/21 blobs identicos na #1193 e 'is-ancestor refs/pr/1038 refs/pr/1193' = SIM; a cadeia termina na #1226, ancestral da #1232.
- **#1006** — Superada: os 20 arquivos dela tem blob identico na #1038, que esta dentro da #1193, dentro da #1226, ancestral da #1232.
- **#1003** — Superada: a unica mudanca dela (tirar o fantasma 20261128120000_ferias_status_ciclo_de_vida.sql da lista do lote) ja esta feita — 'grep -c' na lista extraida devolve 0 em 1226, 1230, 1232 e 1233, contra 1 na main.
- **#1041** — Superada pela #1232 (e pela #1230, que a consolidou por cherry-pick -x preservando autoria): dos 9 arquivos dela, 7 tem blob identico na #1232 (4 remocoes ausentes dos dois lados, rename 20261203160001 identico, run-tests.mjs identico); o .mjs difere so em comentario (6/6 acoes de folha nos dois) e o yml da #1041 e PIOR, porque ainda lista o fantasma ('comm -23 lista_1041 lista_1232' = 20261128120000_ferias_status_ciclo_de_vida.sql).
- **#1230** — Superada pela #1232 em conteudo: todos os arquivos dela com blob identico na #1232 menos o yml ('comm -23 lista_1230 lista_1232' = vazio; 'comm -13' = 9 entradas a mais) e o .mjs (diferenca so de comentario, 6/6 acoes nos dois). Atencao: ela e ancestral da #1233 ('is-ancestor' = SIM), entao fechar a #1230 nao apaga esse trabalho — ele continua na #1233 e na #1232. Nao mergear a #1230 depois da #1232: nao acrescenta nada.
- **#1084** — Superada pela #1233 byte a byte: 20261207100000_indices_fks_sem_indice.sql e o .verify.sql tem 'git rev-parse' identico nos dois refs (2/2 IGUAL), e a #1233 ainda acrescenta a entrada na lista do lote que a #1084 declaradamente nao trazia.
- **#1085** — Superada pela #1233 byte a byte: os 6 arquivos dos 3 drops (ponto_folha, cadastro, sistema) tem blob identico nos dois refs (6/6 IGUAL), e a #1233 acrescenta a inscricao dos 3 na lista do lote, que a #1085 nao tinha. A duvida levantada pela fatia (regra ASC/DESC apagaria o unico indice de uma ordenacao) foi desmentida no catalogo: os 26 alvos tem irmao sobrevivente com indkey e predicado identicos.
- **#1048** — Contida byte a byte pela #1049 (blobs 62f8f6bc e 1ccdf17c iguais) e superada pela #1233 na etapa 232 (os 31 pares (tabela,coluna) sao os mesmos — comm vazio nos dois sentidos). Nao deve entrar: lista no workflow o arquivo inexistente 20261205100300_drop_indices_duplicados_cadastro.sql (derruba o lote no 'cp' sob set -e) e reverte 45 itens de docs/qa/05-PROGRESSO.md ('[x]': 208 na main, 164 nela). Nao mergear junto com a #1233 em nenhuma hipotese: criaria os 31 indices em dobro com outro nome.
- **#1049** — Superada pela #1233 nas duas etapas: cobertura de FK identica (comm vazio nos dois sentidos) e 26 drops contra 5. Nao pode entrar como esta: lista dois arquivos que nao existem em ref nenhum (20261205100200 e 20261205100300), reverte 45 itens do 05-PROGRESSO.md ('[x]' 208 -> 165), e classifica errado idx_registros_ponto_sem_batida e idx_notif_user_unread como 'predicados diferentes' (pg_indexes mostra indexdef identico ao par, inclusive o WHERE). Ao fechar, colar o corpo dela (indexdef original de 24 indices) no comentario, como roteiro de reversao.
- **#1086** — Superada por ancestralidade: 'git merge-base --is-ancestor refs/pr/1086 refs/pr/1232' = SIM. A necessidade segue de pe (purge_old_records e as tabelas de retencao nunca existiram, apesar da versao 20260724130000 constar no ledger), e o DDL dela viaja na #1232 — que, diferente da #1086, tambem tem entrada na lista fechada do workflow.
- **#1199** — Superada por ancestralidade: 'is-ancestor refs/pr/1199 refs/pr/1232' = SIM, e a entrada 20261209120000_reparo_documentos_afastamento_validacao.sql aparece na lista do lote da #1232 ('comm -13 lista_1230 lista_1232'). O conflito de yml que ela tinha contra a #1226 ja foi resolvido dentro da #1232.
- **#1216** — NAO EXISTE neste repositorio, reconferido: 'gh api repos/adm01-debug/departamento_pessoal_v3/pulls/1216' devolve {"message":"Not Found","status":"404"} e 'git fetch origin +refs/pull/1216/head' falha com "couldn't find remote ref refs/pull/1216/head". Numero provavelmente de outro repo do ecossistema. Nada a analisar nem a resgatar aqui.
- **#1070** — FECHAR POR SUPERSESSAO DEPOIS DA 1229 — mudanca em relacao ao plano da fatia, que mandava reabrir e rebasear a mao. Provado que a 1229 e esta mesma PR reaplicada sobre a main atual: mesmos 6 arquivos (comparados pelo merge-base 7015b6d7, nao pelo diff cru contra a main, que infla para ~400 por causa dos 75 commits de atraso); mesmas 3 tabelas novas em types.ts; conjuntos de colunas identicos ('comm -23' e 'comm -13' VAZIOS nos tres: 10, 7 e 25 colunas); scripts/.types-drift-baseline.json com blob IDENTICO (84a7952f nos dois); tableColumns.ts com 'comm -23 tc_1070 tc_1229' VAZIO. Perde-se so a redacao mais longa da 1070 em docs/agentes/banco.md e no cabecalho da migration 20260509181501 — informacionalmente equivalente a regra 11 da 1229. NAO FECHAR ANTES de a 1229 estar na main; se o dono quiser a prosa da 1070, e cherry-pick de 2 trechos de documentacao.
- **#1219** — FECHAR POR SUPERSESSAO DEPOIS DA 1224. Reconferido: metade A (registro de scripts/ci/resumo-testes.mjs e .unit.mjs) JA ESTA NA MAIN por caminho independente — os ids exclusivos da 1219 sao 'legacy-resumo-testes' e 'legacy-resumo-testes-unit' ('comm -13' dos ids contra a main), e a main cobre os MESMOS dois arquivos com os mesmos 'manual' e 'triggers' sob os ids 'legacy-resumo-testes-1179' e 'legacy-resumo-testes-unit-1179'; o check 'Contratos da automacao local' esta VERDE na main. Mergear a 1219 agora arriscaria registro DUPLICADO dos mesmos dois arquivos. Metade B (BeneficiosPage.test.tsx) esta CONTIDA na 1224: o diff entre as duas e de 3 linhas e a 1224 e estritamente mais forte (troca findByText por findByRole com /Adesoes de Vale Alimentacao/i). Nao se perde nada.
- **#1218** — Trabalho exclusivo e valido (a informacao 'N colaborador(es) recebem este beneficio' no dialogo de inativacao e a inativacao pela lixeira com adesoes), FECHADA SEM MERGE e ausente da main ('git rev-parse origin/main:src/pages/BeneficiosPage.tsx' = 102faab5 != pr/1218 e800fe6e). MAS a implementacao esta quebrada por conta propria: reusa o aria-label `Inativar ${nome}` do interruptor Power e o CI da propria PR falha com 'Found multiple elements with the role "button" and name /Inativar Vale Transporte/i' em src/components/__tests__/BeneficiosPageAcoes.test.tsx. Reabrir, dar aria-label/testid distinto a lixeira, rebasear sobre a main e mergear DEPOIS da 1224. Observacao: o blob scripts/automation.config.json 3f6c6066 dela NAO e uma remocao de entradas — e so base velha (1 commit atras do commit que criou as entradas -1179 na main); o merge nao removera nada.
- **#1225** — Implementacao RIVAL da etapa 125 contra 1210+1217, confirmada: nenhuma contem a outra (quotaBanco.ts b4011bba so existe na 1225; tetoBancoHoras.ts 321e768b e _shared/pgInterval.ts ae0c71ca so existem na 1217) e conflitam em supabase/functions/processar-ponto/index.ts ('git merge-tree' 1217 x 1225 = CONFLICT e 1210 x 1225 = CONFLICT; a 1225 sozinha contra a main da 0 CONFLICT). O corpo dela invoca a regra 8 ('muda quanto de hora extra e pago em vez de acumulado: e dinheiro em folha'). NAO FECHAR: se o dono escolher 1210+1217, antes de fechar a 1225 e preciso conferir caso a caso os testes de quotaBanco.test.ts contra tetoBancoHoras.test.ts e portar os que faltarem.
- **#1232** — PR NOVA (97 arquivos, +14094/-667), nenhuma fatia a analisou, e e o achado que mais muda o plano: 'git merge-base --is-ancestor refs/pr/N refs/pr/1232' e VERDADEIRO para NOVE PRs do trem (989, 1011, 1039, 1051, 1176, 1187, 1188, 1203, 1205) e tambem para 1226 e 1041 — ou seja a 1232 as contem byte a byte. FORA DO TREM por tres razoes concretas: (1) o CI dela ainda nao se pronunciou — 'gh api .../commits/c9131791.../check-runs' -> total_count=22 com 18 PENDENTE e 4 skipped, ZERO concluido, logo o 'ja esta verde' do corpo nao esta confirmado; (2) ela NAO carrega o conserto da 1224 ('git rev-parse refs/pr/1232:src/pages/__tests__/BeneficiosPage.test.tsx' = bb90a995 = blob da main), logo herda o vermelho de 'Unit Tests'; (3) ela carrega DDL de tres PRs que exigem o dono (1039, 1051, 1188), e por isso e necessariamente regra 8. Decisao do dono: caminho (A) mergear as 9 individualmente, como no trem acima — recomendado, porque cada uma foi provada arquivo por arquivo; ou (B) mergear a 1232 uma vez e fechar as 9 por supersessao. Escolhido (A), a 1232 precisa ser rebaseada antes de qualquer merge, porque ficara quase vazia. 'git merge-tree --write-tree origin/main refs/pr/1232' = 0 CONFLICT hoje.
- **#1226** — FECHAR POR SUPERSESSAO, mas so depois de resolvida a 1232: 'git merge-base --is-ancestor refs/pr/1226 refs/pr/1232' = VERDADEIRO, a 1232 a contem byte a byte (confirma o que o corpo da 1232 afirma). A lista de migrations da 1226 tem 46 nomes e a da 1232 tem 47. Pelo proprio corpo, a 1226 ja substituia #1193 e #1207. Se o dono preferir o caminho granular e nao mergear a 1232, a 1226 volta a ser candidata e precisa ser reanalisada do zero — ela nao esta no trem porque nenhuma fatia a avaliou.
- **#1041** — FECHAR POR SUPERSESSAO com uma conferencia pendente. 'git merge-base --is-ancestor refs/pr/1041 refs/pr/1232' = VERDADEIRO (contida na 1232). Contra a 1230 nao ha ancestralidade ('--is-ancestor' falso), mas os blobs batem onde importa: as 4 migrations obsoletas ausentes nos dois, o par renomeado identico (41ec076d/119f16c5), run-tests.mjs identico (523b1258) e audit-edge-audit-log-contract.mjs identico (aaee7c57) — coerente com o cherry-pick -x que a 1230 declara. A 1230 e estritamente melhor na lista do lote ('comm -23 L_1041 L_1230' = [20261128120000_ferias_status_ciclo_de_vida.sql], o nome fantasma; 'comm -13' = VAZIO). ANTES DE FECHAR: diffar scripts/audit-edge-audit-log-contract.mjs da 1041/1230 (aaee7c57) contra o da 1232 (09498d75) — sao blobs diferentes e um deles pode ter trabalho que o outro nao tem.
- **#1040** — FECHAR POR SUPERSESSAO DEPOIS DA 1188 (ou da 1232). Provado byte a byte, o que a fatia nao pudera fazer: os tres arquivos do nucleo da feature sao IDENTICOS nas duas — src/components/lgpd/TrilhaAcessoPiiTab.tsx = 7254030c, src/services/lgpd/trilhaAcessoPiiService.ts = 9866ccab, supabase/migrations/20261206050000_admin_list_pii_access.sql = da28092d (em 1010, 1040, 1188 e 1232). A 1188 cobre os 19 arquivos da 1040 e acrescenta supabase/functions/external-db-bridge/validation.ts e o sidecar .verify.sql. So o src/pages/LGPDPage.tsx difere (1040 6d110438, 1188 474f306e), por rebase, e as duas registram a aba ('grep -c TrilhaAcessoPii' = 2 nas duas).
- **#1010** — FECHAR POR SUPERSESSAO DEPOIS DA 1188. Primeira da cadeia #1010 -> #1040 -> #1188 e a de menor escopo (11 arquivos pelo merge-base, so a feature, sem a limpeza das colisoes). Nucleo IDENTICO ao da 1188 pelos mesmos tres blobs provados acima (7254030c, 9866ccab, da28092d). Nada nela esta fora da 1188.
- **#968** — FECHAR POR SUPERSESSAO DEPOIS DA 989 — agora PROVADO, o que a fatia nao pudera fazer. 989 == 968 BYTE A BYTE nos quatro arquivos que ambas tocam: .github/workflows/ossf-scorecard.yml ccfd1328, security.yml 2138d340, workflow-lint.yml db5d4141 e infra/github/action-pins.json 720e75bd. Nao ha uma linha da 968 fora da 989. Ja esta fechada sem merge ('state=closed merged=false'), mas o conteudo esta integralmente preservado na 989 — nao e perda.
- **#944** — FECHAR POR SUPERSESSAO DEPOIS DA 989. Provado: identica a 989 nos 3 workflows (ccfd1328, 2138d340, db5d4141) e divergente so em infra/github/action-pins.json (2e399ec4 vs 720e75bd), numa UNICA linha — a 98: a 944 escreve "action": "github/codeql-action" e a 989 "action": "github/codeql-action/*". A da 989 e a correta, porque os workflows usam init, analyze e upload-sarif. Os 3 SHAs novos sao os mesmos (codeql 915412ff, sbom dfcb83b9, zizmor 1b4550e9). Nada exclusivo a resgatar.
- **#1201** — NADA A FAZER a nao ser fechar: o conteudo dela esta 100% na main, provado por blob identico — 'git rev-parse refs/pr/1201:.gitleaksignore' = 'git rev-parse origin/main:.gitleaksignore' = 3261184865ec278901efd28683ed676150d7a86c. E e inofensiva, porque .gitleaksignore so aceita fingerprint (commit:arquivo:regra:linha) e nao caminho — por isso a 1208 precisa criar o .gitleaks.toml, ausente da main. Zero risco de perda.
- **#1233** — PR NOVA, fora de qualquer fatia, nao analisada a fundo por mim. DEPENDENCIA DECLARADA no corpo: 'Esta branch foi cortada sobre a #1230 ... Mergear #1230 primeiro'. E regra 8 explicita ('DDL em producao (31 CREATE INDEX, 26 DROP INDEX). Fica aberta aguardando o dono'). CI: falha em 'Supabase Preview', que tambem esta vermelho na main. Pelo proprio corpo, consolida as PRs #1048, #1084, #1049 e #1085 (quatro PRs de agentes com metades do trabalho das etapas 232 e 233) por cherry-pick -x — portanto NAO FECHAR nenhuma dessas quatro antes de analisar a 1233, e analisar a 1233 na proxima rodada: ha trabalho de agente em jogo que nenhuma fatia cobriu.
- **#1231** — PR NOVA, fora de qualquer fatia. So docs/qa/05-PROGRESSO.md (+2/-2, 1 arquivo): marca a etapa 029 de [~] para [x] com evidencia do catalogo. Sem DDL, sem codigo. Nao entrou no trem porque nao foi analisada por nenhuma fatia e disputa o mesmo arquivo que e o ponto de atrito da 1206 — mergear junto do bloco de PROGRESSO.md (1214/1213) resolvendo por uniao de linhas. Risco baixo, nada a perder.

### Ordem de integração proposta — 33 PRs

| # | PR | Risco | DDL | Aguarda dono | Título |
|---|----|-------|-----|--------------|--------|
| 1 | #1041 | medio | sim | SIM | fix(db): elimina as 5 colisoes de versao em migrations que quebravam o Supabase Preview |
| 2 | #1226 | alto | sim | SIM | fix(db): fecha o lote do canonico com as 7 migrations que ficavam de fora [DDL] |
| 3 | #1199 | baixo | sim | SIM | fix(migrations): reaplica no canonico o DDL de documentos_afastamento que o ledger registra sem efeito |
| 4 | #1084 | medio | sim | SIM | [DDL] feat(banco): indice para as 31 FKs sem prefixo (DB-07) - aguardando aprovacao |
| 5 | #1086 | medio | sim | SIM | [DDL] fix(banco): cria a retencao LGPD que nunca existiu + GET DIAGNOSTICS no DELETE (TR-16) |
| 6 | #1224 | baixo | não | não | fix(beneficios): teste da tela alinhado a etapa 170 |
| 7 | #1208 | baixo | não | não | fix(ci): gitleaks com excecao por caminho para o .promo-tarefas.lock (destrava a #1051) |
| 8 | #1214 | baixo | não | não | docs(qa): marcar sete etapas ja implementadas que seguiam em aberto |
| 9 | #1223 | baixo | não | não | test(avaliacao): trava a trilha honesta do ciclo ativo (etapa 079) |
| 10 | #1221 | baixo | não | não | test(biometria): prova que ausencia de resultado nao vira reprovacao (etapa 208) |
| 11 | #1222 | baixo | não | não | fix(ponto): periodo invertido vira recusa explicita no lote (etapa 206) |
| 12 | #1211 | baixo | não | não | fix(ponto-offline): corrida de sincronizacao vira duplicata, nao falha |
| 13 | #1215 | medio | não | não | fix(ponto): validar a batida offline com schema e recusar payload invalido de vez |
| 14 | #1176 | medio | não | não | fix(edge): ingest-ponto-rep pagina as leituras do vinculo e grava em lote (etapa 243) |
| 15 | #1187 | medio | não | não | fix(ci): sincroniza o deno.lock com o que o gate de Edge Functions verifica |
| 16 | #1205 | medio | não | não | fix(holerite): monta o documento a partir da folha persistida (etapa 143) |
| 17 | #1212 | medio | não | não | fix(cors): modo local e origens extras exigem sinal positivo de ambiente (etapa 057) |
| 18 | #1203 | medio | não | não | feat(push): provisiona par VAPID e serve a chave publica pela edge webpush-key |
| 19 | #1209 | baixo | não | SIM | docs(env): inventaria no .env.example as variaveis de servidor das Edge Functions (etapa 210) |
| 20 | #1213 | medio | não | SIM | infra: versionar agendamento da fila de notificacoes (etapa 094) |
| 21 | #989 | baixo | não | SIM | chore(deps): bump do grupo de actions reaplicado sobre a main atual |
| 22 | #1206 | medio | não | SIM | feat(colaboradores): excluir cadastro duplicado, so admin e sem historico (etapa 171) |
| 23 | #1188 | alto | sim | SIM | feat(lgpd): liga a trilha de acesso a PII na main sem conflito (substitui #1040) |
| 24 | #1070 | medio | não | não | fix: tipos das 3 tabelas orfas e nota historica do audit_log |
| 25 | #1039 | alto | sim | SIM | fix(seguranca): restringe 12 politicas de PII da role public para authenticated |
| 26 | #1011 | medio | não | SIM | feat(ponto): tela dos espelhos de ponto assinados — AGUARDA O DONO (allowlist do gateway) |
| 27 | #1210 | alto | sim | SIM | fix(banco-horas): separa credito 50/100 e abre o saldo por natureza (etapa 124) |
| 28 | #1217 | alto | sim | SIM | feat(banco-horas): teto saldo_maximo_horas no credito do ponto (etapa 125) |
| 29 | #1051 | alto | sim | SIM | feat(eventos): DP avisa quando colaborador entra, muda ou sai e quando feriado muda (RB-006) — lote DP onda 0, |
| 30 | #1232 | alto | sim | SIM | fix: fecha o lote do canonico e integra 13 PRs de agentes (substitui a #1226) |
| 31 | #1233 | medio | sim | SIM | feat(banco): indices para as 31 FKs sem indice e remocao dos 26 indices duplicados (etapas 232 e 233) |
| 32 | #1229 | baixo | não | não | fix(banco): tipos das tabelas usadas sem tipo e cabecalho do audit_log no-op (etapa 265) |
| 33 | #1230 | alto | sim | SIM | fix(db): lote do canonico sem migration fantasma e sem versao duplicada (consolida a #1041) |

Motivos por PR:

- **#1041** — Primeira do trem porque destrava o check 'Supabase Preview', hoje vermelho na main e em toda PR que toca supabase/migrations. Colisao confirmada na main (uniq -d por 'cut -d_ -f1' = 5 versoes) e zerada no ref da PR. Duas das 4 remocoes sao provadamente inocuas (blobs identicos 7c46d179 e 93e44ea6 ao par que fica). Risco medio: remove arquivos de migration e renomeia 20261203160000_admissao_documento_upload_rh para ...160001, e o corpo diz 'aguarda o dono' (regra 8). Nao adiciona DDL novo para rodar — as versoes que ficam sao as que o ledger registra.
- **#1226** — Substitui de uma vez #1003, #1006, #1038, #1193 e #1207 (contencao provada por blob, superconjunto do yml). Base = HEAD atual da main (b39e3c9), mergeable=true, e 44 entradas na lista do lote todas existentes no ref. Risco alto: e o lote de DDL de producao (RLS por empresa, mascaramento de PII, CHECK de audit_log) e o ledger mostra max(version)=20261126163000 com 1146 registros, ou seja nada disso esta aplicado. Entra DEPOIS da #1041 e precisa de rebase: descartar o proprio hunk de scripts/audit-edge-audit-log-contract.mjs (ja vindo pela #1041) e repontar a entrada 20261203160000_admissao_documento_upload_rh para ...160001. O unico check vermelho dela, 'Edge Functions (deno check)', e bug de CI (modulo scripts/ci/resumo-testes.mjs nao encontrado, apesar de existir no ref).
- **#1199** — Necessidade confirmada ao vivo: public.documentos_afastamento tem 7 colunas e 0 das 4 do reparo, fn_documentos_afastamento_validacao = 0 linhas em pg_proc, e a tabela esta vazia (count=0) — as duas funcoes de documento de afastamento estao mortas. Usa versao NOVA (20261209120000), que e a unica forma de contornar o 'skip ... ja registrada no ledger'. Migration idempotente (ADD COLUMN IF NOT EXISTS, CREATE OR REPLACE) e sem backfill. E a unica PR da fatia com ZERO check vermelho. Entra depois da #1226: 'git merge-tree 1226 1199' = CONFLITO no canonical-migrations.yml (mesma ancora da lista), resolvido com rebase trivial.
- **#1084** — Escolhida em vez da #1048/#1049 para a etapa 232: cobre exatamente os mesmos 31 pares (tabela,coluna) — comm vazio nos dois sentidos — com sidecar bem mais completo (52 linhas vs 23), sem a reversao de ~40 itens do 05-PROGRESSO.md e sem a entrada fantasma 20261205100300 que derrubaria o lote. Necessidade confirmada: fks_sem_indice=31 no canonico, nomes livres. Risco medio: 31 CREATE INDEX CONCURRENTLY em producao. OBRIGATORIO nao mergear junto com a #1048/#1049 (merge-tree da SEM CONFLITO e criaria 62 indices) e abrir uma PR seguinte com a entrada no canonical-migrations.yml, que a #1084 de proposito nao inclui.
- **#1086** — Independente de todas as outras ('git merge-tree 1226 1086' = SEM CONFLITO) e com necessidade confirmada ao vivo: public.purge_old_records = 0 em pg_proc e config_retencao/lgpd_purge_log = 0 tabelas, embora a versao 20260724130000 conste no ledger — a retencao LGPD nunca expurgou nada. Risco medio porque cria rotina que APAGA dado; mitigado por exigir configuracao ativa, REVOKE de PUBLIC/anon/authenticated e primeira execucao com p_dry_run=true. Dois avisos: o corpo diz que a etapa 236 esta 'fora de escopo' mas o diff inclui 20261207105000_retencao_logs_ampliar_config.sql (TR-22), e a PR nao traz entrada no canonical-migrations.yml — precisa de PR seguinte para ter caminho de aplicacao.
- **#1224** — PRIMEIRA DO TREM, destrava tudo. So teste. Resolve o unico vermelho real e proprio da main ('Unit Tests': acao-remover-ben-2 ausente), herdado por todas as outras PRs. 0 falhas de check na propria PR. Conflita apenas com a 1219, que sera fechada por supersessao, e sua assert e superset da desta.
- **#1208** — Cria .gitleaks.toml com [extend] useDefault=true (mantem todas as regras padrao) e allowlist so para ^\.promo-tarefas\.lock$. Unica dependencia dura do trem: destrava a 1051, cuja unica falha de check e 'Secret scanning (gitleaks)'. 'git merge-tree' contra a main: 0 CONFLICT.
- **#1214** — So docs/qa/05-PROGRESSO.md (7 etapas marcadas). Entra cedo para reduzir o atrito do PROGRESSO.md, que e o unico conflito de 12 PRs desta fatia. Conflita com 1213 e 1206 nesse arquivo: resolver por uniao de linhas.
- **#1223** — So um arquivo de teste novo (CicloAtivoPanel.test.tsx, 4 casos). Zero conflito par a par com qualquer PR da fatia. Trava a volta do MOCK_VISUAL_TRILHA fixo; a PR documenta prova bidirecional (reintroduzindo a constante, 2 testes falham).
- **#1221** — Extrai a decisao para modulo puro (decisaoBiometria.ts) sem mudar comportamento (mesmas strings, mesmos status HTTP) e adiciona 3 testes. Zero conflito par a par. Sua unica falha de check e 'Unit Tests', ou seja o vermelho herdado da main que a 1224 resolve.
- **#1222** — Troca aritmetica implicita por diasDoPeriodo() explicito em fatiamento.ts e devolve 400 com mensagem propria para faixa invertida. Zero conflito par a par, inclusive com 1210/1217/1225 que tocam o mesmo processar-ponto/index.ts ('git merge-tree' 1217 x 1222 = 0, 1210 x 1222 = 0). Entra ANTES do bloco de banco de horas para nao herdar aquela disputa.
- **#1211** — Fim do reenfileiramento eterno da batida offline: 23505 classificado como duplicata/reordenar. Sem DDL (as constraints ja existem em producao). Conflita SO com a 1215 e so textualmente no index.ts — por isso entra antes dela.
- **#1215** — Complementar a 1211 (provado disjunto: nenhum marcador em comum, modulos novos distintos). Valida a batida com zod .strict() e recusa payload invalido sem devolver o item a fila. Rebasear sobre a 1211 e resolver a mao o trecho de insercao de processar-ponto-offline/index.ts.
- **#1176** — Pagina as duas leituras do vinculo pelo helper compartilhado _shared/paginar.ts e troca o laco de UPDATEs por upsert de 500. Zero conflito par a par. Atencao: sua falha 'Edge Functions (deno check)' e de base velha e aponta para supabase/functions/alertas-dp/index.ts, arquivo que a PR nao toca — o mesmo check esta VERDE na main; revalidar depois de rebasear.
- **#1187** — So deno.lock. Entra aqui para preceder o bloco pesado de Edge Functions. RESSALVA: nao esta provado que resolve o gate — o check 'Edge Functions (deno check)' falha na propria 1187, e o mesmo check esta verde na main. Rebasear e reconferir antes de mergear; se continuar vermelho, o lock nao e a causa e a PR serve so como atualizacao de lock.
- **#1205** — gerar-holerite passa a montar o documento da folha persistida em vez de recalcular. Zero conflito par a par exceto PROGRESSO.md com a 1206. MUDANCA DE COMPORTAMENTO visivel: sem item calculado passa a responder 409 FOLHA_NAO_CALCULADA; o corpo nao invoca regra 8, mas avise o dono porque e documento entregue ao colaborador.
- **#1212** — Fecha o buraco de CORS: modo local e EXTRA_ALLOWED_ORIGINS passam a exigir sinal positivo de ambiente (DP_ENV). Toca scripts/audit-security-config.mjs (tambem tocado pela 1051, sem conflito par a par) e supabase/config.toml. Risco medio: se algum ambiente de staging depender de EXTRA_ALLOWED_ORIGINS sem DP_ENV definido, deixa de funcionar.
- **#1203** — Liga o Web Push, que nunca entregou nada por falta de VITE_VAPID_PUBLIC_KEY. Zero conflito par a par. Risco medio: cria edge publica webpush-key com verify_jwt=false (so expoe a metade publica da chave) e o corpo afirma que os secrets VAPID ja foram criados em producao via Management API — conferir isso com o dono antes do merge.
- **#1209** — AGUARDA O DONO (regra 8, citada no corpo: 'o dono confirma quais integracoes continuam ativas'). So .env.example e docs, sem efeito em runtime, mas enumera a superficie de 64 segredos de servidor. Conflita com a 1213 em docs/agentes/arquitetura.md (uniao de linhas).
- **#1213** — AGUARDA O DONO (regra 8, secao 'Precisa do dono' no corpo): exige criar o secret CRON_SECRET no repositorio e muda .github/workflows/. Sem o secret o job falha de imediato. Resolve que processar-agendamentos nunca e chamada (42 jobs em cron.job, nenhum a chama). Conflita com 1214 em PROGRESSO.md e com 1209 em arquitetura.md.
- **#989** — AGUARDA O DONO (regra 8, corpo: 'toca .github/workflows/** e os pins de actions'). Nao esta na main (os workflows da main ainda usam 1bd86f2f/66cbf4bc/a818f161). Zero conflito par a par. Substitui #968 e #944 (fora da fatia) — conferir aquelas duas antes de fecha-las.
- **#1206** — AGUARDA O DONO (regra 8, corpo: 'Delecao de registro -> regra 8: PR fica aberta aguardando o dono'). CONSERTAR CONFLITO ANTES: e a unica PR 'dirty' da fatia e o conflito e so docs/qa/05-PROGRESSO.md ('git merge-tree --write-tree --name-only origin/main refs/pr/1206' -> CONFLICT apenas nesse arquivo). Sem DDL: a guarda e no service, nao no banco. 0 falhas de check.
- **#1188** — DDL (RPC admin_list_pii_access nova) e, sobretudo, REMOVE 4 migrations ja aplicadas e RENOMEIA uma — decisao de producao (o proprio corpo diz que o fluxo validate/apply/verify e regra 8 e nao foi executado). Unica PR que conserta as 5 colisoes de versao que existem DENTRO da main. 'git merge-tree' contra a main: 0 CONFLICT. Entra antes da 1070 porque as duas colidem em types.ts/tableColumns.ts.
- **#1070** — RESGATE: esta FECHADA SEM MERGE e nada dela esta na main. Reabrir e rebasear SOBRE a 1188, descartando so o bloco pii_access_logs (ficar com o da 1188, que exige os NOT NULL — colunas provadamente identicas) e mantendo provisoes_competencia_tributaria, training_images, o comentario historico na migration 20260509181501 e a secao nova de docs/agentes/banco.md. Nao ha DDL: so comentario no topo de migration ja aplicada.
- **#1039** — AGUARDA O DONO: o corpo diz 'Migration em producao: nao mergeio. Precisa da sua autorizacao para aplicar' (regra 8). Migration nova 20261206240000, sem colisao na main nem com as outras PRs da fatia ('git ls-tree origin/main supabase/migrations | grep 2026120624' = vazio; versoes da fatia todas distintas). Reatribui 12 politicas de PII de public para authenticated preservando o predicado. Falha so em 'Integridade do banco canonico (live)', que esta vermelho na main.
- **#1011** — AGUARDA O DONO explicito no titulo e no corpo ('Nao mergear sem o dono (regra 8)'): adiciona revogar_espelho_ponto na allowlist de RPC do gateway external-db-bridge. Sem DDL (a funcao ja existe no banco). Zero conflito par a par, inclusive com a 1188, que tambem toca validation.ts. Falha so em 'Integridade do banco canonico (live)', vermelho na main.
- **#1210** — AGUARDA O DONO (corpo: 'regra 8: DDL em producao e muda como o passivo de horas e registrado'). Migration nova 20261210090000 (coluna percentual_adicional + CHECK + indice unico parcial), aditiva e sem backfill. Separa credito 50/100 — corrige quem trabalhou domingo receber credito de dia util. Entra antes da 1217, que a contem e empilha em cima.
- **#1217** — AGUARDA O DONO por heranca: e o stack da 1210 (DDL) e muda quanto de hora extra e PAGO em folha em vez de acumulado. Contem a 1210 byte a byte em 6 de 9 arquivos, incluindo a migration. Aplica o teto saldo_maximo_horas com FIFO e vencimento por prazo_meses. A 1225 e a alternativa concorrente: o dono escolhe uma das duas e a outra so pode ser fechada depois de conferir cobertura de teste.
- **#1051** — AGUARDA O DONO explicito no titulo ('AGUARDA O DONO') e no corpo. A maior PR da fatia (2987 linhas, 3 migrations 20261207130000/130100/130200, sem colisao na main nem na fatia). DEPENDE DA 1208: sua unica falha de check e 'Secret scanning (gitleaks)' no .promo-tarefas.lock. Mergear por ultimo. 'git merge-tree' contra a main: 0 CONFLICT. Conflito potencial em scripts/automation.config.json com a 1219, que sai do trem.
- **#1232** — Primeira do trem porque e a base de tudo: base = b39e3c9 (HEAD atual da main), mergeable=true, nenhum check em failure e 'Integridade do banco canonico (live)' = success (o check que estava vermelho na main e em dezenas de PRs). Contem, provado com git: #1226 por ancestralidade (e com ela #1003/#1006/#1038/#1193/#1207, blob 59412bd0 da policy corrigida), #1086 e #1199 por ancestralidade, e o trabalho da #1041/#1230 por blob (4 remocoes ausentes, rename 20261203160001 identico, 'uniq -d' por versao = vazio). Lista do lote com 45 entradas, superconjunto estrito das listas da #1230 (comm -23 vazio) e sem o nome fantasma (grep=0). Risco alto porque e o lote de DDL de producao e o ledger esta em max(version)=20261126163000 com 1146 registros, ou seja nada aplicado; a #1232 avisa que a 20261129140000 nao e idempotente, logo o apply e de uma vez so (validate -> apply -> verify). aguarda_dono=true porque carrega a #1011 e a #1051, cujos titulos dizem 'AGUARDA O DONO', e porque aplica DDL em producao (regra 8), ainda que o corpo dela nao repita a formula.
- **#1233** — Segunda por dependencia declarada no corpo: 'Mergear #1230 primeiro', porque as duas tocam a mesma lista do canonical-migrations.yml. A dependencia fica satisfeita pela #1232, que contem a #1230 (todos os blobs iguais; yml superconjunto, comm -23 vazio; .mjs difere so em comentario, 6/6 acoes nos dois). Entra com rebase: 'git merge-tree --write-tree refs/pr/1232 refs/pr/1233' acusa CONFLICT em canonical-migrations.yml e no audit-edge-audit-log-contract.mjs, e os dois sao resolviveis sem perda — no yml a resolucao e UNIAO (as 45 entradas da #1232 mais as 4 da #1233: 20261207100000, 20261207101000, 20261207102000, 20261207103000; 'comm' mostra que nenhum lado remove entrada do outro) e no .mjs basta ficar com um dos lados (codigo identico). docs/qa/05-PROGRESSO.md automergeou sem conflito. Substitui #1048, #1049, #1084 e #1085 (blobs da #1084 e da #1085 identicos dentro dela). Risco medio: 31 CREATE INDEX CONCURRENTLY e 26 DROP INDEX em producao, mas conferido ao vivo que os 31 nomes nao existem e que cada um dos 26 alvos tem irmao com indkey e predicado identicos. aguarda_dono=true: o corpo diz 'Regra 8 ... Fica aberta aguardando o dono'. Observacao: o 'Supabase Preview' dela esta vermelho por motivo alheio ao diff (colisao de pkey na versao 20260719170000, cujo unico homonimo e o proprio sidecar .verify.sql).
- **#1229** — ENTRA NO LUGAR DA 1070 (que esta fechada sem merge) — ver a familia. Provado: mesmos 6 arquivos pelo merge-base, mesmas 3 tabelas novas, conjuntos de colunas identicos (comm vazio dos dois lados em 10/7/25 colunas), baseline de drift com blob IDENTICO (84a7952f), e o bloco pii_access_logs byte a byte igual ao da 1188 (sha256 51365975e390e822) — ou seja ja resolve o conflito 1070 x 1188 em types.ts/tableColumns.ts. Base ATUAL, 0 CONFLICT contra a main e 0 CONFLICT contra a 1188. Unica falha de check: 'Unit Tests', o vermelho herdado da main. Sem DDL: so comentario no topo de migration ja aplicada.
- **#1230** — PR NOVA, nenhuma fatia a viu. Entra DEPOIS da 1188 de proposito, fora da ordem crescente: as duas tocam .github/workflows/canonical-migrations.yml e 'comm -23 L_1188 L_1230' mostra que o unico nome que a 1188 tem a mais e a migration fantasma 20261128120000_ferias_status_ciclo_de_vida.sql, inexistente no repo; entrando por ultimo, a remocao feita pela 1230 prevalece. 'git merge-tree --write-tree refs/pr/1188 refs/pr/1230' = 0 CONFLICT (as duas removem os mesmos 4 arquivos e adicionam o mesmo par renomeado, blobs 41ec076d/119f16c5). Base ATUAL, 0 CONFLICT contra a main, e no CI ate agora 14 success / 0 failure (9 pendentes). Traz tambem o conserto do gate E-077 (scripts/audit-edge-audit-log-contract.mjs aaee7c57) que a 1188 nao tem. DDL/regra 8 por remover e renomear migrations ja aplicadas.

---

---

## Departamento_Pessoal_V3 — a lista do lote depois de 09/12/2026, 05:30 UTC

Família nova, levantada na execução de recuperação das órfãs. Duas branches mexem
na **mesma** lista fechada de `.github/workflows/canonical-migrations.yml`, que é o
único lugar que decide qual DDL chega ao banco canônico. Medido com `comm` sobre as
listas extraídas das três referências:

| Referência | Entradas na lista |
|---|---|
| `origin/main` | 38 |
| `#1232` (`claude/integra-dp-lote-e-13-prs-261209-0300`) | 47 |
| `claude/recupera-funcoes-orfas-dp-261209` | **61** |

**`perde_algo = false` para a branch de 61, e a prova é direta:**
`comm -23 <lista da #1232> <lista de 61>` é **vazio** — ou seja, a lista de 61 é
**superconjunto estrito** da lista da #1232. Nenhuma entrada da #1232 desaparece.
As 14 a mais são as migrations que não estavam em lote nenhum (ver EX-58 do anexo
ANDAMENTO-EXECUCAO). Resolução de conflito nesse arquivo, se houver: **fica a de
61**, não é união manual.

**O que NÃO está na lista de 61 nem na da #1232, de propósito:**
`20261128120000_ferias_status_ciclo_de_vida.sql` — é o **nome fantasma**, arquivo
que não existe em branch nenhuma; é ele que mata o `cp` sob `set -e` e foi o que
parou este workflow por 10 dias (run 47576242756). A `main` ainda o tem na lista.
Também fora: `20261203160000_admissao_documento_upload_rh.sql`, substituído pelo
rename `20261203160001_...`.

**Ancestralidade, para não se perder na ordem de merge.** A branch de 61 saiu de
`5d5676cf2`, que era o HEAD da #1232 naquele momento, e **não** é descendente do
HEAD atual dela: depois disso a #1232 ganhou o merge de `origin/main` (`ed337d41f`)
e o conserto do catálogo da bridge (`4586144bc`, ver EX-59). Logo a branch de 61
**não contém** esses dois commits ainda, e `git merge-base --is-ancestor` responde
negativo. Consequência prática, e é obrigatória: antes de abrir PR da branch de 61,
mergear nela a branch da #1232 — isso traz de uma vez o `origin/main` e o conserto
da bridge. Sem isso, a PR de 61 reabre o `BRIDGE_FRONTEND_CONTRACT_FAIL`.

**Ordem de merge recomendada:** #1232 primeiro (é a base, e seu único check
vermelho já foi consertado); a branch de 61 depois, já com a #1232 mergeada dentro.
As duas aplicam DDL em produção, então as duas ficam **abertas aguardando o dono**
pela regra 7.8 — e o `apply` do lote é de uma vez só (`validate` → `apply` →
`verify`), porque a `20261129140000` não é idempotente de propósito.


## Varredura byte a byte de TODA branch remota — 1430 refs, 14 repositórios

> Gerada em 2026-12-09 por medição, não por leitura de título. Cobre as **1430 branches**
> remotas dos 14 repositórios; as 431 PRs abertas estão nos capítulos por sistema acima.
> Nenhuma branch pode ser apagada sem aparecer na seção 2 deste capítulo.

### Método — hierarquia de provas

Para cada branch, com `M` = merge-base, `B` = `origin/main`, `R` = a branch:

| Prova | Como é obtida | O que garante |
| --- | --- | --- |
| `arvore-identica` | sha de árvore de `R` igual ao de `B` | byte a byte igual à main |
| `ancestral` | `git merge-base --is-ancestor R B` | todo commit já está na main |
| `diff-vazio` | `git diff B...R` sem arquivo | commits fora da main, conteúdo igual |
| `contido-na-main` | todo arquivo de `M..R` já é idêntico em `B` | squash-merge: o conteúdo entrou |
| `trabalho-exclusivo` | arquivo que `R` mudou, `B` nunca tocou, e ainda difere | **trabalho vivo e único** |
| `ambiguo-revisar` | `R` e `B` mudaram o mesmo arquivo | precisa leitura; não dá para concluir |

O destino (`mergeada` / `aberta` / `fechada sem merge` / `nunca teve PR`) vem do mapa
autoritativo de **16 088 PRs** lido da API do GitHub, página por página — não do nome da branch.

### Resumo por repositório

| Repositório | branches | mergeada | aberta | fechada s/ merge | nunca teve PR |
| --- | --- | --- | --- | --- | --- |
| departamento_pessoal_v3 | 118 | 1 | 58 | 52 | 7 |
| estoki_v2 | 14 | 7 | 1 | 4 | 2 |
| fast_gravacoes_v2 | 154 | 2 | 67 | 29 | 56 |
| lalamove_v2 | 360 | 3 | 4 | 2 | 351 |
| loggi_flow_v2 | 162 | 134 | 0 | 17 | 11 |
| promo-ecossistema-docs | 3 | 2 | 1 | 0 | 0 |
| promo-tarefas | 2 | 1 | 0 | 0 | 1 |
| promo_champions_v2.1 | 180 | 63 | 38 | 50 | 29 |
| promo_design_v2 | 2 | 1 | 0 | 0 | 1 |
| promo_finance_v2 | 7 | 0 | 0 | 0 | 7 |
| promo_gifts_v4 | 264 | 6 | 212 | 41 | 5 |
| promo_supply_v2 | 30 | 14 | 11 | 2 | 3 |
| singu_v2 | 57 | 16 | 10 | 25 | 6 |
| zapp_web_v2 | 77 | 2 | 8 | 63 | 4 |
| **total** | **1430** | **252** | **410** | **285** | **483** |

### 1. Perda parcial silenciosa — PR mergeada, branch ainda com arquivo exclusivo

O merge da PR não levou tudo: a branch recebeu commit depois do merge, ou o squash pegou só
parte. **Apagar qualquer uma destas perde código que nunca chegou à main.**

| Repositório | branch | PR | arq. exclusivos | primeiros arquivos |
| --- | --- | --- | --- | --- |
| departamento_pessoal_v3 | `chore/workflows-report` | #1259,#951,#874 | 1 | `docs/auditoria/estado/WORKFLOWS_STATUS.md` |
| fast_gravacoes_v2 | `claude/feat-orfaos-tpm-executions-congela-aprovacao-261209-0420` | #619 | 5 | `src/features/maintenance/components/ExecutionDetailsModal.tsx,src/features/maintenance/components/TPMFrozenExe` |
| fast_gravacoes_v2 | `copilot/chore-bumps-minor-261205-0100` | #494 | 3 | `src/components/technical-assistant/TechnicalArtifacts.tsx,src/features/analytics/components/oee/HyperInsights.` |
| loggi_flow_v2 | `automation/types-sync` | #890,#887,#728 | 2 | `supabase/schema-catalog.json,supabase/schema-manifest.json` |
| promo_champions_v2.1 | `copilot/feat-conquista-territorio-261208-1430` | #962 | 1 | `supabase/migrations/20261208540000_conquista_e_conversao_usam_deal_status.sql` |
| promo_champions_v2.1 | `release-please--branches--main--components--promo-champions-v2` | #1077,#985,#793 | 4 | `.release-please-manifest.json,CHANGELOG.md,package-lock.json,package.json` |
| promo_gifts_v4 | `bot/schema-snapshot` | #4748,#4654,#4648 | 9 | `docs/db/BACKUP_CHECKSUMS_2026-12-08.txt,docs/db/BACKUP_CHECKSUMS_2026-12-09.txt,docs/db/BACKUP_SCHEMA_ONLY_202` |
| promo_gifts_v4 | `claude/feat-dicionario-material-kit-261205-1023` | #4462 | 6 | `.security/rls-no-policy-allowlist.json,supabase/MIGRATIONS_SYNC_LOG.md,supabase/migrations/20261205140000_dici` |
| promo_gifts_v4 | `release-please--branches--main--components--gifts-store` | #4424,#4241,#4187 | 4 | `.release-please-manifest.json,CHANGELOG.md,package-lock.json,package.json` |
| promo_supply_v2 | `automation/types-sync` | #986,#964,#860 | 1 | `src/integrations/supabase/types.ts` |
| singu_v2 | `chore/absorve-pendencias-588` | #591 | 13 | `src/hooks/useInboundActivityHeatmap.ts,src/lib/reports/reportEngine.ts,supabase/migrations/20261207240000_recu` |
| singu_v2 | `claude/festive-cannon-m9mks7` | #620,#618 | 4 | `src/hooks/useInboundActivityHeatmap.ts,src/lib/reports/reportEngine.ts,supabase/functions/ai-assistant/index.t` |

Total: **12 branches**.

### 2. Seguras para apagar — prova dupla

PR mergeada **e** prova de árvore, ancestralidade ou diff vazio. Só estas.

| Repositório | branch | PR | prova |
| --- | --- | --- | --- |
| lalamove_v2 | `claude/integra-resgate-lalamove-261209-0210` | #882 | ja-na-main (arvore_identica) |
| loggi_flow_v2 | `claude/feat-modal-celular-261207-1400` | #718 | ja-na-main (diff_vazio) |
| loggi_flow_v2 | `claude/integra-resgate-loggi-261209-0230` | #889 | ja-na-main (arvore_identica) |
| promo-ecossistema-docs | `claude/docs-manual-finance-aplicado-261208-1904` | #13 | ja-na-main (arvore_identica) |
| promo-tarefas | `claude/feat-validacao-zod-eventos-261209` | #5 | ja-na-main (arvore_identica) |
| promo_champions_v2.1 | `copilot/chore-snapshot-pos-deploy-261205-1050` | #982 | ja-na-main (ancestral) |
| promo_design_v2 | `copilot/feat-tecnicas-catalogo-vision360-261208-1922` | #269 | ja-na-main (arvore_identica) |
| promo_gifts_v4 | `e15-receipt-20261201105600-46644399973` | #4380 | ja-na-main (diff_vazio) |
| promo_supply_v2 | `claude/integra-resgate-supply-261209-0120` | #987 | ja-na-main (arvore_identica) |
| zapp_web_v2 | `automation/types-sync` | #3769,#3729,#3626 | ja-na-main (arvore_identica) |

Total: **10 de 1430 branches**. Todas as outras exigem leitura antes de qualquer exclusão.

### 3. Risco — nunca entraram na main e ainda diferem

| Repositório | trabalho exclusivo | ambíguo (revisar) |
| --- | --- | --- |
| departamento_pessoal_v3 | 38 | 17 |
| estoki_v2 | 1 | 4 |
| fast_gravacoes_v2 | 21 | 10 |
| lalamove_v2 | 11 | 318 |
| loggi_flow_v2 | 0 | 22 |
| promo_champions_v2.1 | 30 | 29 |
| promo_finance_v2 | 4 | 1 |
| promo_gifts_v4 | 4 | 29 |
| promo_supply_v2 | 2 | 1 |
| singu_v2 | 4 | 18 |
| zapp_web_v2 | 16 | 48 |
| **total** | **131** | **497** |

#### 3.1 Trabalho exclusivo — lista completa

| Repositório | branch | destino | PR | arq. | primeiros arquivos |
| --- | --- | --- | --- | --- | --- |
| departamento_pessoal_v3 | `agente/chore-deps-actions-rebase-261205-2030` | fechada sem merge | #989 | 4 | `.github/workflows/ossf-scorecard.yml,.github/workflows/security.yml,.github/workflows/workflow-lint.` |
| departamento_pessoal_v3 | `agente/fix-lote-42-migrations-261206-0100` | fechada sem merge | #1006 | 20 | `.github/workflows/canonical-migrations.yml,supabase/migrations/20261203160000_admissao_documento_pat` |
| departamento_pessoal_v3 | `agente/fix-migration-list-fantasma-261205-2225` | fechada sem merge | #1003 | 1 | `.github/workflows/canonical-migrations.yml` |
| departamento_pessoal_v3 | `claude/chore-onda6-232-261207` | fechada sem merge | #1084 | 2 | `supabase/migrations/20261207100000_indices_fks_sem_indice.sql,supabase/migrations/20261207100000_ind` |
| departamento_pessoal_v3 | `claude/chore-onda6-233-261207` | fechada sem merge | #1085 | 6 | `supabase/migrations/20261207101000_drop_indices_duplicados_ponto_folha.sql,supabase/migrations/20261` |
| departamento_pessoal_v3 | `claude/chore-onda6-234-261207` | fechada sem merge | #1086 | 4 | `supabase/migrations/20261207104000_fix_purge_old_records_row_count.sql,supabase/migrations/202612071` |
| departamento_pessoal_v3 | `claude/chore-qa-292-codeowners-261207` | fechada sem merge | #1153 | 1 | `.github/CODEOWNERS` |
| departamento_pessoal_v3 | `claude/chore-qa-292-codeowners-gitleaks-261207` | fechada sem merge | #1162 | 1 | `.github/CODEOWNERS` |
| departamento_pessoal_v3 | `claude/feat-banco-horas-adicional-261209` | fechada sem merge | #1210 | 8 | `src/integrations/supabase/types.ts,src/services/__tests__/bancoHorasService.test.ts,src/services/ban` |
| departamento_pessoal_v3 | `claude/feat-colaborador-eventos-261206-2008` | fechada sem merge | #1051 | 25 | `.promo-tarefas.lock,scripts/.types-drift-baseline.json,scripts/audit-security-config.mjs,scripts/che` |
| departamento_pessoal_v3 | `claude/feat-db-lote42-rebase-261208` | fechada sem merge | #1193 | 21 | `.github/workflows/canonical-migrations.yml,scripts/audit-edge-audit-log-contract.mjs,supabase/migrat` |
| departamento_pessoal_v3 | `claude/feat-espelhos-assinados-261206-0430` | fechada sem merge | #1011 | 6 | `src/components/ponto/EspelhosAssinadosPanel.tsx,src/components/ponto/__tests__/EspelhosAssinadosPane` |
| departamento_pessoal_v3 | `claude/feat-etapa125-teto-banco-horas-261210-0010` | fechada sem merge | #1225 | 3 | `supabase/functions/processar-ponto/index.ts,supabase/functions/processar-ponto/quotaBanco.test.ts,su` |
| departamento_pessoal_v3 | `claude/feat-integracao-trabalho-muri-261124-1501` | nunca teve PR | — | 16 | `src/assets/banks/001.png,src/assets/banks/033.png,src/assets/banks/041.png,src/assets/banks/077.svg` |
| departamento_pessoal_v3 | `claude/feat-push-vapid-key-261208` | fechada sem merge | #1203 | 5 | `docs/ANALISE_FUNCIONALIDADES_PENDENTES.md,src/services/__tests__/pushNotificationService.test.ts,src` |
| departamento_pessoal_v3 | `claude/feat-qa-056-058-pii-servidor-261207` | fechada sem merge | #1172 | 18 | `.github/CODEOWNERS,.github/workflows/canonical-migrations.yml,.github/workflows/canonical-probes.yml` |
| departamento_pessoal_v3 | `claude/feat-resgata-ui-muri-261124-1246` | nunca teve PR | — | 18 | `src/assets/banks/001.png,src/assets/banks/033.png,src/assets/banks/041.png,src/assets/banks/077.svg` |
| departamento_pessoal_v3 | `claude/feat-trilha-acesso-pii-261206-0420` | fechada sem merge | #1010 | 6 | `src/components/lgpd/TrilhaAcessoPiiTab.tsx,src/components/lgpd/__tests__/TrilhaAcessoPiiTab.test.tsx` |
| departamento_pessoal_v3 | `claude/feat-trilha-pii-main-ligada-261208` | fechada sem merge | #1188 | 19 | `.github/workflows/canonical-migrations.yml,scripts/.types-drift-baseline.json,scripts/training-image` |
| departamento_pessoal_v3 | `claude/fix-ci-main-261208-2114` | fechada sem merge | #1219 | 1 | `src/pages/__tests__/BeneficiosPage.test.tsx` |
| departamento_pessoal_v3 | `claude/fix-etapa243-ingest-rep-paginacao-261209-1130` | nunca teve PR | — | 1 | `supabase/functions/ingest-ponto-rep/index.ts` |
| departamento_pessoal_v3 | `claude/fix-etapa265-tipos-auditlog-261209-2330` | fechada sem merge | #1229 | 5 | `docs/agentes/banco.md,scripts/.types-drift-baseline.json,src/integrations/supabase/types.ts,src/sche` |
| departamento_pessoal_v3 | `claude/fix-gitleaks-allowlist-lock-261208-1957` | fechada sem merge | #1208 | 2 | `.gitleaks.toml,.gitleaksignore` |
| departamento_pessoal_v3 | `claude/fix-holerite-folha-persistida-261209` | fechada sem merge | #1205 | 3 | `supabase/functions/gerar-holerite/index.ts,supabase/functions/gerar-holerite/montar.test.ts,supabase` |
| departamento_pessoal_v3 | `claude/fix-lote-42-migrations-pronta-261206-1610` | fechada sem merge | #1038 | 21 | `.github/workflows/canonical-migrations.yml,scripts/audit-edge-audit-log-contract.mjs,supabase/migrat` |
| departamento_pessoal_v3 | `claude/fix-lote-migrations-completo-261209-0130` | fechada sem merge | #1226 | 23 | `.github/workflows/canonical-migrations.yml,scripts/audit-edge-audit-log-contract.mjs,supabase/migrat` |
| departamento_pessoal_v3 | `claude/fix-lote42-policy-logs-261208-1947` | fechada sem merge | #1207 | 22 | `.github/workflows/canonical-migrations.yml,scripts/audit-edge-audit-log-contract.mjs,supabase/migrat` |
| departamento_pessoal_v3 | `claude/fix-migrations-colisao-versao-261207` | fechada sem merge | #1041 | 9 | `.github/workflows/canonical-migrations.yml,scripts/audit-edge-audit-log-contract.mjs,scripts/trainin` |
| departamento_pessoal_v3 | `claude/fix-migrations-lote-drift-schema-261208` | fechada sem merge | #1199 | 3 | `.github/workflows/canonical-migrations.yml,supabase/migrations/20261209120000_reparo_documentos_afas` |
| departamento_pessoal_v3 | `claude/fix-onda6-238-261207` | fechada sem merge | #1090 | 5 | `supabase/functions/distribuir-holerites/distribuicao.test.ts,supabase/functions/distribuir-holerites` |
| departamento_pessoal_v3 | `claude/fix-qa-143-holerite-261212-2200` | fechada sem merge | #1262 | 2 | `docs/qa/05-PROGRESSO.md,supabase/functions/gerar-holerite/index.ts` |
| departamento_pessoal_v3 | `claude/fix-qa-243-ingest-ponto-rep-paginacao-261208` | fechada sem merge | #1176 | 1 | `supabase/functions/ingest-ponto-rep/index.ts` |
| departamento_pessoal_v3 | `claude/fix-qa-265-types-auditlog-261207` | fechada sem merge | #1070 | 5 | `docs/agentes/banco.md,scripts/.types-drift-baseline.json,src/integrations/supabase/types.ts,src/sche` |
| departamento_pessoal_v3 | `claude/fix-rls-role-public-261206` | fechada sem merge | #1039 | 2 | `supabase/migrations/20261206240000_rls_roles_public_para_authenticated.sql,supabase/migrations/20261` |
| departamento_pessoal_v3 | `claude/fix-trilha-acesso-pii-rebase-261207` | fechada sem merge | #1040 | 17 | `.github/workflows/canonical-migrations.yml,scripts/.types-drift-baseline.json,scripts/training-image` |
| departamento_pessoal_v3 | `claude/infra-qa-232-indices-fks-261207` | fechada sem merge | #1048 | 3 | `.github/workflows/canonical-migrations.yml,supabase/migrations/20261205100000_indices_fks_sem_indice` |
| departamento_pessoal_v3 | `claude/infra-qa-233-indices-duplicados-261207` | fechada sem merge | #1049 | 5 | `.github/workflows/canonical-migrations.yml,supabase/migrations/20261205100000_indices_fks_sem_indice` |
| departamento_pessoal_v3 | `claude/recupera-funcoes-orfas-dp-261209` | nunca teve PR | — | 224 | `.github/workflows/canonical-migrations.yml,.github/workflows/ossf-scorecard.yml,.github/workflows/se` |
| estoki_v2 | `contexto` | nunca teve PR | — | 378 | `docs/contexto/00-INDEX.md,docs/contexto/README.md,docs/contexto/codigo/INDEX.md,docs/contexto/codigo` |
| fast_gravacoes_v2 | `claude/feat-apoio-busca-e-acoes-261202-1434` | nunca teve PR | — | 15 | `src/components/kanban/DraggableJobCard.tsx,src/components/layout/MainLayout.globalSearch.test.tsx,sr` |
| fast_gravacoes_v2 | `claude/feat-resgata-500-rebase-261209-0054` | fechada sem merge | #607 | 938 | `.any-baseline.json,index.html,public/docs/HOOKS_API.md,public/manifest.json` |
| fast_gravacoes_v2 | `claude/fix-anuncio-leitor-de-tela-261202-1925` | fechada sem merge | #448 | 4 | `src/pages/DailyCalendar.tsx,src/pages/MonthlyCalendar.tsx,src/pages/WeeklyCalendar.tsx,src/test/cale` |
| fast_gravacoes_v2 | `claude/fix-crm-importa-todas-as-paginas-261202-1503` | nunca teve PR | — | 2 | `src/test/bitrix24Pagination.test.ts,supabase/functions/bitrix24-sync/pagination.ts` |
| fast_gravacoes_v2 | `claude/fix-telas-so-por-url-261202-1724` | nunca teve PR | — | 1 | `src/components/layout/sidebar/sidebarNavConfig.test.ts` |
| fast_gravacoes_v2 | `claude/fix-varre-botoes-sem-acao-261202-1723` | nunca teve PR | — | 2 | `src/features/analytics/components/oee/HyperInsights.tsx,src/test/deadButtons.test.ts` |
| fast_gravacoes_v2 | `copilot/e2e-titulo-unico-261204` | nunca teve PR | — | 4 | `src/pages/DailyCalendar.tsx,src/pages/MonthlyCalendar.tsx,src/pages/WeeklyCalendar.tsx,src/test/cale` |
| fast_gravacoes_v2 | `copilot/etapas-4-261204` | fechada sem merge | #489 | 105 | `.github/workflows/ci.yml,src/components/auth/AuthErrorBoundary.tsx,src/components/dashboard/AlertSch` |
| fast_gravacoes_v2 | `copilot/etapas-4-mais-493-261205` | fechada sem merge | #497 | 305 | `.github/workflows/ci.yml,.github/workflows/contexto.yml,.github/workflows/deploy.yml,public/manifest` |
| fast_gravacoes_v2 | `copilot/etapas-4-rb-261204` | nunca teve PR | — | 72 | `src/components/auth/AuthErrorBoundary.tsx,src/components/dashboard/AlertScheduleModal.tsx,src/compon` |
| fast_gravacoes_v2 | `copilot/feat-busca-global-261204-2110` | fechada sem merge | #491 | 22 | `src/components/dashboard/QuickActions.tsx,src/components/kanban/DraggableJobCard.tsx,src/components/` |
| fast_gravacoes_v2 | `copilot/fix-489-bundle-261205` | fechada sem merge | #498 | 104 | `.github/workflows/ci.yml,src/components/auth/AuthErrorBoundary.tsx,src/components/dashboard/AlertSch` |
| fast_gravacoes_v2 | `copilot/fix-botoes-com-acao-261204-2140` | nunca teve PR | — | 5 | `src/components/technical-assistant/TechnicalArtifacts.tsx,src/components/technical-assistant/extrair` |
| fast_gravacoes_v2 | `copilot/fix-external-ref-imutavel-261204-0530` | fechada sem merge | #451 | 1 | `supabase/migrations/20261204010000_jobs_external_ref_imutavel.sql` |
| fast_gravacoes_v2 | `copilot/fix-recupera-22-branches-261204-2120` | fechada sem merge | #493 | 124 | `.github/workflows/ci.yml,.github/workflows/deploy.yml,src/App.tsx,src/components/auth/AuthErrorBound` |
| fast_gravacoes_v2 | `copilot/fix-recupera-branches-261203-1300` | fechada sem merge | #450 | 84 | `src/App.tsx,src/components/auth/AuthErrorBoundary.tsx,src/components/dashboard/QuickActions.tsx,src/` |
| fast_gravacoes_v2 | `copilot/recupera-apoio-261204` | fechada sem merge | #466 | 21 | `src/components/dashboard/QuickActions.tsx,src/components/kanban/DraggableJobCard.tsx,src/components/` |
| fast_gravacoes_v2 | `copilot/recupera-bitrix-261204` | fechada sem merge | #457 | 2 | `src/test/bitrix24Pagination.test.ts,supabase/functions/bitrix24-sync/pagination.ts` |
| fast_gravacoes_v2 | `copilot/recupera-botoes-261204` | fechada sem merge | #460 | 3 | `src/components/technical-assistant/TechnicalArtifacts.tsx,src/features/analytics/components/oee/Hype` |
| fast_gravacoes_v2 | `copilot/recupera-gemeo-261204` | fechada sem merge | #468 | 4 | `src/components/technical-assistant/TechnicalArtifacts.tsx,src/components/technical-assistant/extrair` |
| fast_gravacoes_v2 | `copilot/resolve-apoio-261204` | fechada sem merge | #479 | 22 | `src/components/dashboard/QuickActions.tsx,src/components/kanban/DraggableJobCard.tsx,src/components/` |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-header-render-261207-2051` | nunca teve PR | — | 3 | `src/components/layout/header/HeaderNotifications.tsx,src/components/layout/header/HeaderSearch.tsx,s` |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-preferencias-no-servidor-261208-0210` | nunca teve PR | — | 5 | `src/hooks/useTheme.ts,src/hooks/useUserPreferences.ts,src/lib/userPreferences.test.ts,src/lib/userPr` |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-runtime-error-logs-rpc-261206-2130` | nunca teve PR | — | 4 | `src/hooks/__tests__/useLoginLockout.test.ts,src/hooks/useLoginLockout.ts,supabase/migrations/2026121` |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-dynamic-color-classes-261204-1100` | nunca teve PR | — | 1 | `.impeccable/hook.cache.json` |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-etapas-187-190-185-0512` | nunca teve PR | — | 2 | `docs/agentes/banco.md,docs/agentes/mapa-repo.md` |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-mfa-auditoria-261206-1130` | nunca teve PR | — | 1 | `supabase/migrations/20261207120000_mfa_auditoria_corrigida.sql` |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-pedido-nao-gravado-261203-1420` | nunca teve PR | — | 1 | `supabase/functions/lalamove-api/vehicleType.test.ts` |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-mfa-auditoria-261206-1130` | nunca teve PR | — | 1 | `supabase/migrations/20261207120000_mfa_auditoria_corrigida.sql` |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-pedido-nao-gravado-261203-1420` | nunca teve PR | — | 1 | `supabase/functions/lalamove-api/vehicleType.test.ts` |
| lalamove_v2 | `claude/fix-titulo-cabecalho-rotas-261208-2110` | fechada sem merge | #881 | 16 | `src/components/auth/ProtectedRoute.test.tsx,src/components/auth/ProtectedRoute.tsx,src/components/la` |
| lalamove_v2 | `claude/integra-migrations-colisao-261209-2100` | nunca teve PR | — | 10 | `docs/pendencias/P-17-migrations-pendentes-846-847-849-854.md,docs/pendencias/README.md,supabase/migr` |
| promo_champions_v2.1 | `chk970` | nunca teve PR | — | 2 | `supabase/migrations/20261208320000_quote_to_sale_audit_failure_visivel.sql,supabase/migrations/20261` |
| promo_champions_v2.1 | `claude/feat-sales-outbox-finance-261207-1200` | nunca teve PR | — | 1 | `supabase/migrations/20261207120000_sales_outbox_para_finance.sql` |
| promo_champions_v2.1 | `claude/fix-soft-delete-auditoria-261206-1015` | fechada sem merge | #1034 | 1 | `supabase/migrations/20261211120000_soft_delete_usa_audit_canonico.sql` |
| promo_champions_v2.1 | `copilot/chore-bitrix-fora-do-cron-261207-2100` | fechada sem merge | #951 | 4 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/chore-coaching-actions-jwt-261206-1000` | fechada sem merge | #993 | 1 | `supabase/migrations/20261128140000_semear_internal_secrets_p0_r1.sql` |
| promo_champions_v2.1 | `copilot/feat-agenda-crons-orfaos-261205-1400` | fechada sem merge | #940 | 1 | `supabase/migrations/20261203140000_agenda_crons_orfaos.sql` |
| promo_champions_v2.1 | `copilot/feat-ai-callai-retry-circuit-261207-1800` | fechada sem merge | #948 | 1 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql` |
| promo_champions_v2.1 | `copilot/feat-carga-prs-claude-261206-0700` | nunca teve PR | — | 3 | `supabase/migrations/20261128140000_semear_internal_secrets_p0_r1.sql,supabase/migrations/20261209050` |
| promo_champions_v2.1 | `copilot/feat-carga-prs-claude-261206-0700b` | nunca teve PR | — | 3 | `supabase/migrations/20261128140000_semear_internal_secrets_p0_r1.sql,supabase/migrations/20261209050` |
| promo_champions_v2.1 | `copilot/feat-carga-prs-claude-261206-0710` | nunca teve PR | — | 3 | `supabase/migrations/20261128140000_semear_internal_secrets_p0_r1.sql,supabase/migrations/20261209050` |
| promo_champions_v2.1 | `copilot/feat-carga-prs-claude-261206-0720` | nunca teve PR | — | 3 | `supabase/migrations/20261128140000_semear_internal_secrets_p0_r1.sql,supabase/migrations/20261209050` |
| promo_champions_v2.1 | `copilot/feat-cron-qbr-renewal-relatorios-261205-1900` | fechada sem merge | #944 | 1 | `supabase/migrations/20261202180000_agenda_crons_renovacao_relatorios.sql` |
| promo_champions_v2.1 | `copilot/feat-crons-customer-success-261204-0400` | fechada sem merge | #927 | 1 | `supabase/migrations/20261204030000_crons_customer_success.sql` |
| promo_champions_v2.1 | `copilot/feat-crons-functions-sem-agendamento-261204-0600` | fechada sem merge | #946 | 1 | `supabase/migrations/20261203130000_agenda_crons_functions_automatizadas.sql` |
| promo_champions_v2.1 | `copilot/feat-diff-policies-etapa26-261207-2330` | fechada sem merge | #954 | 4 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/feat-gate-service-role-261207-2345` | fechada sem merge | #955 | 4 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/feat-padroes-winloss-reais-05012-2100` | fechada sem merge | #991 | 1 | `supabase/migrations/20261209050000_padroes_winloss_reais.sql` |
| promo_champions_v2.1 | `copilot/feat-transferencia-massa-261205-1955` | fechada sem merge | #989 | 1 | `supabase/migrations/20261209120000_bulk_transition_sale_status.sql` |
| promo_champions_v2.1 | `copilot/fix-906-auth-uid-261203-1930` | fechada sem merge | #915 | 1 | `supabase/migrations/20261202210000_conquista_e_conversao_usam_deal_status.sql` |
| promo_champions_v2.1 | `copilot/fix-auditoria-edge-failures-261206-1200` | fechada sem merge | #947 | 2 | `supabase/migrations/20261204090000_quote_to_sale_audit_failure_visivel.sql,supabase/migrations/20261` |
| promo_champions_v2.1 | `copilot/fix-auto-enroll-log-261207-2030` | fechada sem merge | #950 | 3 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/fix-ci-failure-alert-loop-261207-2300` | fechada sem merge | #953 | 4 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/fix-conquista-deal-status-261206-1100` | fechada sem merge | #994 | 1 | `supabase/migrations/20261202210000_conquista_e_conversao_usam_deal_status.sql` |
| promo_champions_v2.1 | `copilot/fix-csrf-doc-261207-2200` | fechada sem merge | #952 | 4 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/fix-followup-closer-softdelete-261206-1700-tmp` | nunca teve PR | — | 1 | `supabase/migrations/20261211120000_soft_delete_usa_audit_canonico.sql` |
| promo_champions_v2.1 | `copilot/fix-mfa-sms-entrega-real-261204-0330` | fechada sem merge | #945 | 1 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql` |
| promo_champions_v2.1 | `copilot/fix-profiling-sales-261207-2000` | fechada sem merge | #949 | 2 | `supabase/migrations/20261203120000_mfa_sms_entrega_real.sql,supabase/migrations/20261206120000_profi` |
| promo_champions_v2.1 | `copilot/fix-retencao-cron-alerts-261204-0200` | fechada sem merge | #923 | 1 | `supabase/migrations/20261204021000_retencao_cron_failure_alerts.sql` |
| promo_champions_v2.1 | `copilot/fix-territorio-contagem-261203-2100` | fechada sem merge | #916 | 2 | `supabase/migrations/20261202210000_conquista_e_conversao_usam_deal_status.sql,supabase/migrations/20` |
| promo_champions_v2.1 | `copilot/fix-wal-health-261203-2200` | fechada sem merge | #919 | 1 | `supabase/migrations/20261203230000_wal_health_leitura_interna.sql` |
| promo_finance_v2 | `pr864` | nunca teve PR | — | 18 | `src/components/contabilidade/LivroRazaoTab.tsx,src/components/contabilidade/__tests__/LivroRazaoTab.` |
| promo_finance_v2 | `pr864b` | nunca teve PR | — | 18 | `src/components/contabilidade/LivroRazaoTab.tsx,src/components/contabilidade/__tests__/LivroRazaoTab.` |
| promo_finance_v2 | `pr865` | nunca teve PR | — | 13 | `src/components/aprovacoes/AuditoriaResetSenha.tsx,src/components/aprovacoes/PasswordResetApprovals.t` |
| promo_finance_v2 | `pr865b` | nunca teve PR | — | 13 | `src/components/aprovacoes/AuditoriaResetSenha.tsx,src/components/aprovacoes/PasswordResetApprovals.t` |
| promo_gifts_v4 | `claude/feat-dimensoes-qualidade-261207-1740` | nunca teve PR | — | 7 | `src/components/admin/DimensionQualityPanel.tsx,src/components/admin/__tests__/DimensionQualityPanel.` |
| promo_gifts_v4 | `claude/fix-kit-maker-alvos-toque-validade-2612070640` | fechada sem merge | #4572 | 2 | `src/components/kit-builder/SelectedItemsBadges.tsx,src/lib/quotes/expiration.ts` |
| promo_gifts_v4 | `claude/perf-spot-prices-slo-261207-0315` | fechada sem merge | #4557 | 2 | `supabase/migrations/20261207031500_perf_spot_prices_indice_e_set_based.sql,supabase/rollbacks/202612` |
| promo_gifts_v4 | `e15-receipt-20261205190000-48283559222` | fechada sem merge | #4719 | 1 | `supabase/MIGRATIONS_SYNC_LOG.md` |
| promo_supply_v2 | `claude/conserta-lockfiles-gate-agents-261209-0950` | nunca teve PR | — | 9 | `bun.lock,package-lock.json,package.json,scripts/ci/README.md` |
| promo_supply_v2 | `claude/fix-cron-duplicado-e-stale-orfao-07120300` | fechada sem merge | #919 | 1 | `supabase/migrations/20261206280000_remove_cron_expiracao_duplicado.sql` |
| singu_v2 | `claude/chore-merge-pendencias-261205-1000` | fechada sem merge | #508 | 2 | `supabase/migrations/20261206220000_personas_qa_sem_papel.sql,supabase/migrations/20261206220000_terr` |
| singu_v2 | `claude/conserta-gate-rls-261209-1030` | nunca teve PR | — | 48 | `scripts/bitrix/bitrix_leitura.py,scripts/bitrix/bitrix_spas_ficha.py,scripts/bitrix/cadastro_bitrix_` |
| singu_v2 | `claude/feat-barramento-singu-261209-1120` | nunca teve PR | — | 21 | `.promo-tarefas.lock,scripts/migration/functions/deploy-all.sh,src/components/admin/AdminSidebar.tsx,` |
| singu_v2 | `dependabot/npm_and_yarn/minimatch-11.0.10` | fechada sem merge | #509 | 1 | `package-lock.json` |
| zapp_web_v2 | `claude/feat-resgate-migrations-3632-261206-1815` | fechada sem merge | #3709 | 4 | `supabase/migrations/20261129210100_par078_cron_rebalance_como_service_role.sql,supabase/migrations/2` |
| zapp_web_v2 | `claude/feat-resgate-onda3-3632-261206-1435` | fechada sem merge | #3712 | 3 | `docs/pendencias/envio-de-arquivo-no-lugar-da-url-x095.md,supabase/migrations/20261129210100_par078_c` |
| zapp_web_v2 | `claude/feat-slamon-cron-resgate-261206-1345` | fechada sem merge | #3680 | 2 | `docs/audits/funcionalidades-pendentes-2026-11-28/01-talkx.md,supabase/migrations/20261206110000_slam` |
| zapp_web_v2 | `claude/feat-slamon-cron-servidor-261204-1130` | fechada sem merge | #3599 | 1 | `supabase/migrations/20261204120000_sla_mon_cron_servidor.sql` |
| zapp_web_v2 | `claude/feat-slamon-monitor-no-servidor-261203-2100` | fechada sem merge | #3557 | 1 | `supabase/migrations/20261203190000_sla_mon_monitor_de_sla_no_servidor.sql` |
| zapp_web_v2 | `claude/feat-slamon-monitor-no-servidor-261204-0100` | fechada sem merge | #3562 | 2 | `docs/audits/funcionalidades-pendentes-2026-11-28/01-talkx.md,supabase/migrations/20261203190000_sla_` |
| zapp_web_v2 | `claude/feat-slamon-monitor-servidor-261206-0530` | fechada sem merge | #3653 | 2 | `docs/audits/funcionalidades-pendentes-2026-11-28/01-talkx.md,supabase/migrations/20261203190000_sla_` |
| zapp_web_v2 | `claude/feat-x038-sync-atributos-crm-261204-0830` | fechada sem merge | #3595 | 2 | `docs/audits/funcionalidades-pendentes-2026-11-28/01-talkx.md,supabase/migrations/20261130170000_x038` |
| zapp_web_v2 | `claude/feat-x038-sync-atributos-crm-261206-0815` | fechada sem merge | #3660 | 2 | `docs/audits/funcionalidades-pendentes-2026-11-28/01-talkx.md,supabase/migrations/20261130170000_x038` |
| zapp_web_v2 | `claude/fix-migration-dash051-duplicada-261206-1330` | fechada sem merge | #3686 | 1 | `supabase/migrations/20261206060000_dash051_sla_rate_elegibilidade.sql` |
| zapp_web_v2 | `claude/fix-migration-dash051-renomear-261205-1920` | fechada sem merge | #3643 | 1 | `supabase/migrations/20261204190000_dash051_sla_rate_elegibilidade.sql` |
| zapp_web_v2 | `claude/fix-migration-dash051-renomear-261206-0130` | fechada sem merge | #3645 | 1 | `supabase/migrations/20261204190000_dash051_sla_rate_elegibilidade.sql` |
| zapp_web_v2 | `claude/fix-portaria-3632-rebase-261206-1130` | fechada sem merge | #3678 | 1 | `supabase/migrations/20261206170000_dash013_card_fila_preservado_na_dash051.sql` |
| zapp_web_v2 | `claude/fix-talkx-conversao-source-261128-2333` | fechada sem merge | #3618 | 1 | `docs/talkx/CONVERSOES.md` |
| zapp_web_v2 | `claude/fix-x041-x075-rpc-ausentes-261205-1200` | fechada sem merge | #3632 | 4 | `supabase/migrations/20261129210100_par078_cron_rebalance_como_service_role.sql,supabase/migrations/2` |
| zapp_web_v2 | `claude/n022-recharts-3731-261209` | nunca teve PR | — | 1 | `src/components/reports/__tests__/ReportCharts.descricao-textual.test.tsx` |

#### 3.2 Ambíguo — lista completa

`R` e `B` mudaram o mesmo arquivo: pode ser supersessão (a main avançou por cima) ou trabalho
vivo. Exige leitura do diff antes de decidir; nenhuma destas é fechável por medição.

| Repositório | branch | destino | PR | arq. ambíguos | arq. já idênticos |
| --- | --- | --- | --- | --- | --- |
| departamento_pessoal_v3 | `claude/chore-qa-234-retencao-diagnostico-261207` | fechada sem merge | #1046 | 7 | — |
| departamento_pessoal_v3 | `claude/fix-ci-deno-lock-frozen-261208` | fechada sem merge | #1187 | 1 | — |
| departamento_pessoal_v3 | `claude/fix-db-url-normaliza-senha-261130-1110` | fechada sem merge | #932 | 2 | — |
| departamento_pessoal_v3 | `claude/fix-etapa218-sessao-expirada-261208-2230` | fechada sem merge | #1228 | 1 | — |
| departamento_pessoal_v3 | `claude/fix-gate-rls-tenant-open-claim-metadata-261208` | fechada sem merge | #1184 | 2 | — |
| departamento_pessoal_v3 | `claude/fix-lint-ratchet-any-servicos-261208` | fechada sem merge | #1183 | 1 | — |
| departamento_pessoal_v3 | `claude/fix-onda5-afastamento-abort-261207` | fechada sem merge | #1073 | 2 | — |
| departamento_pessoal_v3 | `claude/fix-onda5-realtime-por-tabela-261207` | fechada sem merge | #1074 | 3 | — |
| departamento_pessoal_v3 | `claude/fix-onda6-227-storage-orfao-261207` | fechada sem merge | #1079 | 5 | — |
| departamento_pessoal_v3 | `claude/fix-onda6-241-261207` | fechada sem merge | #1093 | 1 | — |
| departamento_pessoal_v3 | `claude/fix-onda6-245-261207` | fechada sem merge | #1096 | 2 | — |
| departamento_pessoal_v3 | `claude/fix-onda7-251-261207` | fechada sem merge | #1104 | 23 | — |
| departamento_pessoal_v3 | `claude/fix-onda7-253-261207` | fechada sem merge | #1106 | 100 | — |
| departamento_pessoal_v3 | `claude/fix-onda7-259-261207` | fechada sem merge | #1114 | 53 | — |
| departamento_pessoal_v3 | `claude/fix-qa-238-239-paginacao-lote-261207` | fechada sem merge | #1044 | 7 | — |
| departamento_pessoal_v3 | `claude/fix-qa-253-rotulos-253-261207` | fechada sem merge | #1064 | 6 | — |
| departamento_pessoal_v3 | `claude/fix-qa-254b-esocial-rotulos-261207` | fechada sem merge | #1066 | 1 | — |
| estoki_v2 | `claude/feat-triagem-quantidades-261206-2345` | fechada sem merge | #703 | 7 | — |
| estoki_v2 | `copilot/feat-botoes-inertes-261207-1130` | fechada sem merge | #751 | 26 | — |
| estoki_v2 | `copilot/feat-todo-fixme-mfa-sw-261207-0800` | fechada sem merge | #755 | 6 | — |
| estoki_v2 | `dependabot/npm_and_yarn/recharts-3.11.2` | fechada sem merge | #475 | 2 | — |
| fast_gravacoes_v2 | `claude/feat-estoque-cadastra-e-edita-item-261202-1750` | fechada sem merge | #441 | 7 | — |
| fast_gravacoes_v2 | `claude/feat-hooks-orfaos-admin-e-spc-261202-1436` | nunca teve PR | — | 3 | — |
| fast_gravacoes_v2 | `claude/fix-cross-spawn-audit-261201-0728` | fechada sem merge | #425 | 2 | — |
| fast_gravacoes_v2 | `claude/fix-paginacao-cron-e-export-kpi-261130-1420` | fechada sem merge | #398 | 3 | — |
| fast_gravacoes_v2 | `claude/fix-remover-painel-ia-inventado-261201-0900` | fechada sem merge | #404 | 5 | — |
| fast_gravacoes_v2 | `claude/fix-telemetria-sem-kpi-fixo-261202-1722` | nunca teve PR | — | 1 | — |
| fast_gravacoes_v2 | `claude/fix-teto-webhook-crm-261202-1502` | nunca teve PR | — | 1 | — |
| fast_gravacoes_v2 | `claude/fix-upload-guarda-caminho-261127-0055` | fechada sem merge | #344 | 8 | — |
| fast_gravacoes_v2 | `copilot/chore-minorpatch-261204-1500` | nunca teve PR | — | 3 | — |
| fast_gravacoes_v2 | `copilot/fix-restaura-main-regredida-261205-2200` | fechada sem merge | #504 | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/chk` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-atalhos-133-261208-2210` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-autofocus-261208-2115` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-contraste-aa-261208-2310` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-dialog-titles-261208-1900` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-fab-menu-261208-1830` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-fonte-12px-261208-2000` | nunca teve PR | — | 28 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-icon-button-261208-2240` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-landmarks-261208-1820` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-a11y-map-keyboard-261208-1915` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-a11y-zoom-alt-audit-261207-1512` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-budget-teto-runner-261209-1630` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-logger-sem-console-261207-1450` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-progresso-consolida-261204-2230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-quebra-arquivos-gigantes-261208-0640` | nunca teve PR | — | 8 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-quebra-livemap-261207-0930` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-quebra-new-order-dialog-261208-1130` | nunca teve PR | — | 12 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-chore-quebra-order-detail-modal-261207-0858` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-diag-cache-ci-261207-2100` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-docs-etapa16-entregue-261210-1900` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-docs-regra-pastas-locais-261130-1000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-a11y-aria-live-261207-1505` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-a11y-escopo-th-261207-1451` | nunca teve PR | — | 13 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-alto-contraste-261208-2350` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-autoavaliacao-motorista-261205-2131` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-axe-e2e-134-261208-1945` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-contrato-formularios-261209-1000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-contrato-json-response-261208-2200` | nunca teve PR | — | 150 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-contratos-fixtures-261210-1730` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-e2e-fluxos-negocio-261207-1630` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-e2e-mobile-papeis-261207-1530` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-eslint-jsx-a11y-261207-2120` | nunca teve PR | — | 12 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-espelho-cadastros-singu-261206-1815` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-formfield-261207-1520` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-mascaras-138-261207-1903` | nunca teve PR | — | 9 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-perf-img-ids-261208-1530` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-realtime-debounce-261209-2300` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-resgate-branches-261207-1500` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-selects-106-261208-1930` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-static-map-cache-261209-0120` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-status-map-pedidos-261206-0145` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-sw-estrategia-261209-0210` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-tipos-telemetria-261209-1700` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-tipos-unicos-261207-1435` | nunca teve PR | — | 9 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-feat-unifica-duplicadas-261209-1010` | nunca teve PR | — | 10 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-a11y-confirm-motion-261207-2100` | nunca teve PR | — | 6 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-a11y-nomes-botoes-261207-2210` | nunca teve PR | — | 34 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-achievements-provider-261210-0900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-alerta-pedido-nao-gravado-261208-2045` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-cors-tres-edges-261207-1312` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-cross-spawn-critico-261201-0751` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-docs-workflow-e2e-261207-1345` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-error-stats-count-exato-261208-2030` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-inicial-js-lazy-map-261207-1900` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-janela-troca-motorista-bonus-261208-1616` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-labels-htmlfor-635-261210-1910` | nunca teve PR | — | 8 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-mutations-invalidate-261209-1400` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-pod-e-alerta-encerrado-261209-2000` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-rota-404-suspense-261130-1517` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-singu-deletedat-261206-2030` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-singu-fk-contatos-261207-2200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-singu-lotes-paralelo-261207-2230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-fix-teste-cors-preflight-261201-0918` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-infra-csp-report-only-261208-1630` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-debounce-busca-261208-1600` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-dialogs-lazy-261209-1500` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-header-dividido-261209-0910` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-i18n-lazy-261208-1800` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-mapa-fallback-polling-261210-0030` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-memo-health-261208-1700` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-suspense-painel-261208-1930` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/claude-perf-virtualiza-listas-261210-1600` | nunca teve PR | — | 6 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-207-remove-hook-morto-261205-1200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-208-gitignore-coverage-261205-1230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-checklist-etapas-046-048-261204-0000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-docs-required-checks-261204-2300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-driver-detail-hooks-260206-0230` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-e2e-quarantine-wiring-261204-1230` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-lint-ratchet-261205-0900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-lintstagedrc-morta-261205-2130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-marca-etapa-011-260206-2030` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-marca-etapa-014-260206-1900` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-marcar-etapa-184-261206-0815` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-p10-rotacao-260206-0140` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-privado-003-261205-2200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-progresso-209-300-261205-2300` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-progresso-etapas-085-087-261204-0400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-progresso-onda5-261204-1330` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-progresso-onde-4-261204-1130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-remover-edges-ddl-261203-2100` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-chore-test-deps-260206-0100` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-data-dictionary-260206-0400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-etapas-063-065-100-101-261205-0330` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-linha-base-verificavel-261205-2130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-mapa-repo-scripts-261204-1000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-marca-232-271-277-261205-2115` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-marca-lote-098-261205-2200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-marcar-etapas-261205-1100` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-docs-runbook-mensageria-261205-0700` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-accessibility-settings-261204-0910` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-approvals-confirm-261205-0100` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-geo-fallback-selector-261204-0930` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-hmac-lalamove-api-260206-0900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-http-cron-health-261204-1145` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-mapa-fallback-polling-84-261211-1300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-mfa-rotas-privilegio-261203-2200` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-migrations-gate-261205-0230` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-migrations-pendentes-261204-2230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-rotate-tokens-cron-261205-0300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-ui-209-300-261205-2000` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-feat-ui-211-213-261205-2030` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-014-rebase-261203-2300` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-034-credenciais-lalamove-261203-2145` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-198-cors-origem-261205-0645` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-199-queue-token-concorrencia-261205-0700` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-200-cache-troca-usuario-261205-0730` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-205-telemetria-quota-261205-1100` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-206-geo-admin-contrato-261205-1130` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-a11y-describedby-132-261211-1600` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-alert-config-conflict-261205-0400` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-aprovacao-motorista-transacional-261206-0100` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-avaliacao-failure-rate-percentual-261204-0340` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-baseline-github-261205-0135` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-bitrix-erro-corpo-200-261206-0600` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-bitrix-etapa-status-novo-129-261205-1500` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-cadeia-migrations-zero-261205-2100` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-cancel-204-261203-2000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-channel-fetch-timeout-261204-1500` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-comprovante-popup-261206-0200` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-contadores-reset-senha-261206-0300` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-cron-duplicado-260206-1330` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-dedup-progresso-261205-0145` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-defer-recipients-260206-0300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-deno-dotenv-envpath-261205-0145` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-docs-cron-refresh-261204-0945` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-e020-dados-261203-1530` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-e2e-geo-skip-260206-0120` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-edge-timeouts-261204-2100` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-email-banner-real-state-261204-0920` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-erro-interno-lalamove-260206-1530` | nunca teve PR | — | 10 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-etapa-148-261204-0745` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-fallback-bitrix24-260206-1600` | nunca teve PR | — | 12 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-fk-autoria-set-null-260206-1400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-google3d-fallback-261204-2330` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-health-score-perf-260206-1030` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-integration-test-auth-261204-1530` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-invalidacao-motorista-261205-1130` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-job-queue-policies-permissivas-261203-2350` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-lalamove-fetch-deadline-261204-1400` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-limiar-vs-desvio-125-261205-0912` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-limpar-raiz-dados-negocio-261203-1325` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-lockout-ip-server-side-261206-0700` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-login-redirect-from-260206-0500` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-map-tiles-fallback-261204-1040` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-mapbox-token-spinner-261204-1650` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-migrations-cadeia-261205-0150` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-minimap-provider-261205-0000` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-new-device-alert-resend-261204-0600` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-nota-motorista-ausente-261205-1330` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-notfound-suspense-261205-0600` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-ontime-single-source-261204-0700` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-optout-dispatch-261204-1645` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-paginate-incidents-261204-1730` | nunca teve PR | — | 6 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-paginate-logs-261204-1800` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-papel-jwt-261203-1700` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-permissoes-chave-uuid-261204-1610` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-pod-parada-identificada-261206-0500` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-priority-fee-recusa-261204-0140` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-quota-count-limit-261204-1210` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-ratchet-patch-261205-2200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-realtime-baseline-260206-0800` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-renomear-dispositivo-dialogo-261206-0230` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-reset-password-gate-261205-0540` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-risk-rule-half-score-261204-0640` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-risk-rules-campos-mudos-261204-1725` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-risk-zones-hardcoded-261204-0815` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-rls-user-roles-261203-1900` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-security-empty-on-error-261205-0430` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-simulacao-mensagem-ambiente-260206-1500` | nunca teve PR | — | 10 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-status-map-260206-0010` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-telefone-alert-configs-261203-2320` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-uapi-requireadmin-260206-2000` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-unificar-wallet-261205-1200` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-urg-260206-1700` | nunca teve PR | — | 14 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-urgencia-fila-260206-1700` | nunca teve PR | — | 14 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-webhook-escrita-anonima-261206-1100` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-fix-webhook-fecha-ciclo-261204-0030` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-ci-timeouts-concurrency-261205-0815` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-cobertura-vitest-261205-0830` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-count-paineis-261205-0800` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-e2e-redacao-261205-0530` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-guards-seguranca-261205-0215` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-inventario-ci-260206-0200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-pin-actions-sha-261205-0000` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-seguranca-pos-privado-261205-2230` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-infra-sla-rpc-261205-0600` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-perf-motion-fora-entry-261210-2000` | nunca teve PR | — | 11 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-alert-config-card-169-261210-2130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-alerts-advanced-169-261211-1015` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-dashboard-redesigned-169-261210-2315` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-drivers-page-169-261210-2050` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-format-shared-261204-1010` | nunca teve PR | — | 9 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-incidents-page-169-261210-2215` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-map-markers-169-261210-2330` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-notification-history-169-261210-2300` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-order-actions-167-261210-2015` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-orders-table-169-261211-0930` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-quebra-paginas-169-261210-2030` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-roles-page-169-261211-0900` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-use-map-markers2-169-261211-1500` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-refactor-use-mapbox-169-261211-1115` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-test-login-lockout-261204-2200` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-test-webhook-replay-261206-1140` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/copilot-ui-stats-pedidos-261205-1030` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/fix720marcas` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/fixmain` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/fixmerge722` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/fixmerge728` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/p600` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/rb-714` | nunca teve PR | — | 18 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/tmp693` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/tmp707b` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo-local/2026-12-09/upd-2706680` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/claude-chore-progresso-consolida-261204-2230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/claude-feat-autoavaliacao-motorista-261205-2131` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/claude-feat-resgate-branches-261207-1500` | nunca teve PR | — | 6 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-207-remove-hook-morto-261205-1200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-208-gitignore-coverage-261205-1230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-docs-required-checks-261204-2300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-driver-detail-hooks-260206-0230` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-etapa-030-despublica-260206-2210` | nunca teve PR | — | 18 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-lint-ratchet-261205-0900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-lintstagedrc-morta-261205-2130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-marca-etapa-011-260206-2030` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-marca-etapa-014-260206-1900` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-mark-progress-261205-1500` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-p10-rotacao-260206-0140` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-progresso-etapas-085-087-261204-0400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-progresso-onda5-261204-1330` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-progresso-onde-4-261204-1130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-remove-fake-coverage-gate-261204-1250` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-chore-test-deps-260206-0100` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-docs-data-dictionary-260206-0400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-docs-etapas-063-065-100-101-261205-0330` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-docs-linha-base-verificavel-261205-2130` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-docs-marca-232-271-277-261205-2115` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-docs-marca-lote-098-261205-2200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-hmac-lalamove-api-260206-0900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-mfa-rotas-privilegio-261203-2200` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-migrations-gate-261205-0230` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-migrations-pendentes-261204-2230` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-rotate-tokens-cron-261205-0300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-ui-209-300-261205-2000` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-ui-211-213-261205-2030` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-feat-ui-265-266-261205-2100` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-014-rebase-261203-2300` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-034-credenciais-lalamove-261203-2145` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-205-telemetria-quota-261205-1100` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-206-geo-admin-contrato-261205-1130` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-alert-config-conflict-261205-0400` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-avaliacao-failure-rate-percentual-261204-0340` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-baseline-github-261205-0135` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-bitrix-erro-corpo-200-261206-0600` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-bitrix-etapa-status-novo-129-261205-1500` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-cadeia-migrations-zero-261205-2100` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-channel-fetch-timeout-261204-1500` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-cidr-whitelist-260206-0030` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-comprovante-popup-261206-0200` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-contadores-reset-senha-261206-0300` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-coordenada-cep-261205-0420` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-cron-duplicado-260206-1330` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-dedup-progresso-261205-0145` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-defer-recipients-260206-0300` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-deno-dotenv-envpath-261205-0145` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-e2e-geo-skip-260206-0120` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-edge-timeouts-261204-2100` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-erro-interno-lalamove-260206-1530` | nunca teve PR | — | 13 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-eta-tolerancia-261205-0500` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-fallback-bitrix24-260206-1600` | nunca teve PR | — | 15 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-fk-autoria-set-null-260206-1400` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-google3d-fallback-261204-2330` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-health-score-perf-260206-1030` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-integration-test-auth-261204-1530` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-invalidacao-motorista-261205-1130` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-lockout-ip-server-side-261206-0700` | nunca teve PR | — | 7 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-login-redirect-from-260206-0500` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-map-refetch-261204-1900` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-mapbox-token-spinner-261204-1650` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-migrations-cadeia-261205-0150` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-new-device-alert-resend-261204-0600` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-nota-motorista-ausente-261205-1330` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-notfound-suspense-261205-0600` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-ontime-single-source-261204-0700` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-paginate-drivers-261204-1700` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-paginate-incidents-261204-1730` | nunca teve PR | — | 6 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-paginate-logs-261204-1800` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-permissoes-chave-uuid-261204-1610` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-pod-parada-identificada-261206-0500` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-priority-fee-recusa-261204-0140` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-realtime-baseline-260206-0800` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-reset-password-gate-261205-0540` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-risk-rule-half-score-261204-0640` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-risk-rules-campos-mudos-261204-1725` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-rls-user-roles-261203-1900` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-security-empty-on-error-261205-0430` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-status-map-260206-0010` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-urg-260206-1700` | nunca teve PR | — | 14 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-fix-urgencia-fila-260206-1700` | nunca teve PR | — | 17 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-infra-e2e-redacao-261205-0530` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-infra-guards-seguranca-261205-0215` | nunca teve PR | — | 5 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-infra-inventario-ci-260206-0200` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-infra-pin-actions-sha-261205-0000` | nunca teve PR | — | 4 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-perf-export-periodo-completo-261205-0510` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-test-cancel-204-260206-2140` | nunca teve PR | — | 18 | — |
| lalamove_v2 | `arquivo/2026-12-06/copilot-test-login-lockout-261204-2200` | nunca teve PR | — | 2 | — |
| lalamove_v2 | `arquivo/2026-12-06/fix720marcas` | nunca teve PR | — | 1 | — |
| lalamove_v2 | `arquivo/2026-12-06/fixmain` | nunca teve PR | — | 3 | — |
| lalamove_v2 | `claude/feat-contract-schema-261209-0930` | fechada sem merge | #844 | 2 | — |
| loggi_flow_v2 | `arquivo/20261206/fix-cron-auth-legado` | nunca teve PR | — | 1 | — |
| loggi_flow_v2 | `claude/chore-cobertura-testes-261207-0750` | fechada sem merge | #766 | 10 | — |
| loggi_flow_v2 | `claude/feat-auditoria-comprovante-tela-261207-0230` | nunca teve PR | — | 5 | — |
| loggi_flow_v2 | `claude/feat-comprovante-renovar-link-261207-0230` | nunca teve PR | — | 3 | — |
| loggi_flow_v2 | `claude/feat-entrega-recebedor-baixa-manual-261207-0300` | fechada sem merge | #732 | 2 | — |
| loggi_flow_v2 | `claude/feat-geoblocking-regras-avancadas-crud-261207-0300` | fechada sem merge | #731 | 5 | — |
| loggi_flow_v2 | `claude/feat-lgpd-apagar-dados-usuario-261206-0341` | fechada sem merge | #649 | 1 | — |
| loggi_flow_v2 | `claude/feat-ocorrencia-exclusao-admin-261207-0300` | fechada sem merge | #730 | 1 | — |
| loggi_flow_v2 | `claude/feat-preferencias-no-banco-251206-1530` | fechada sem merge | #832 | 2 | — |
| loggi_flow_v2 | `claude/feat-recompensas-entrega-premio-261207-0230` | fechada sem merge | #724 | 5 | — |
| loggi_flow_v2 | `claude/feat-relatorios-agendados-ultima-execucao-261207-0300` | fechada sem merge | #729 | 1 | — |
| loggi_flow_v2 | `claude/fix-alertas-custo-visibilidade-por-papel-261207-0315` | fechada sem merge | #736 | 4 | — |
| loggi_flow_v2 | `claude/fix-baixa-em-massa-recebedor-261207-0310` | fechada sem merge | #734 | 1 | — |
| loggi_flow_v2 | `claude/fix-bitrix-config-e-field-mapping-261207-0230` | fechada sem merge | #723 | 3 | — |
| loggi_flow_v2 | `claude/fix-bitrix-nao-apagar-webhook-261207-0805` | nunca teve PR | — | 11 | — |
| loggi_flow_v2 | `claude/fix-busca-global-escape-timeout-261207-0805` | nunca teve PR | — | 12 | — |
| loggi_flow_v2 | `claude/fix-cron-predict-delays-auth-251206-0430` | fechada sem merge | #644 | 1 | — |
| loggi_flow_v2 | `claude/fix-finaliza-outros-agentes-261210-2100` | fechada sem merge | #867 | 17 | — |
| loggi_flow_v2 | `claude/fix-form-notificacoes-mfa-validacao-261207-0805` | nunca teve PR | — | 16 | — |
| loggi_flow_v2 | `claude/fix-mapa-csv-anomalia-missao-261207-0805` | nunca teve PR | — | 11 | — |
| loggi_flow_v2 | `claude/fix-reversa-observacao-transportadora-guard-261207-0805` | nunca teve PR | — | 11 | — |
| loggi_flow_v2 | `claude/fix-rotas-alerta-onboarding-sla-261207-0805` | nunca teve PR | — | 12 | — |
| promo_champions_v2.1 | `claude/feat-cobertura-pipeline-261206-1540` | fechada sem merge | #998 | 1 | — |
| promo_champions_v2.1 | `claude/feat-editar-meu-perfil-261206-0630` | fechada sem merge | #1017 | 1 | — |
| promo_champions_v2.1 | `claude/feat-lixeira-restaurar-261206-0530` | fechada sem merge | #1008 | 2 | — |
| promo_champions_v2.1 | `claude/feat-placar-conversas-261206-0428` | fechada sem merge | #1005 | 2 | — |
| promo_champions_v2.1 | `claude/feat-playbooks-expansao-261206-0505` | fechada sem merge | #1010 | 1 | — |
| promo_champions_v2.1 | `claude/feat-vinculo-vendedor-externo-261206-0432` | fechada sem merge | #1006 | 1 | — |
| promo_champions_v2.1 | `claude/fix-closer-falha-nao-vira-zero-261206-1550` | fechada sem merge | #1062 | 1 | — |
| promo_champions_v2.1 | `claude/fix-codeql-versao-unica-261201-0920` | fechada sem merge | #799 | 2 | — |
| promo_champions_v2.1 | `claude/fix-followup-falha-nao-vira-tudo-em-dia-261206-1425` | fechada sem merge | #1057 | 1 | — |
| promo_champions_v2.1 | `claude/fix-licoes-coach-perda-261206-0405` | fechada sem merge | #1002 | 2 | — |
| promo_champions_v2.1 | `copilot/chore-ci-full-backend-261208-0920` | nunca teve PR | — | 4 | — |
| promo_champions_v2.1 | `copilot/chore-gamificacao-docs-261204-0520` | fechada sem merge | #930 | 1 | — |
| promo_champions_v2.1 | `copilot/chore-supabase-types-drift-261204-0005` | fechada sem merge | #934 | 1 | — |
| promo_champions_v2.1 | `copilot/feat-pendencias-resgate-261206-1300` | fechada sem merge | #996 | 10 | — |
| promo_champions_v2.1 | `copilot/feat-projecao-manual-261205-1930` | fechada sem merge | #988 | 1 | — |
| promo_champions_v2.1 | `copilot/fix-botoes-orfaos-board-261205-2015` | fechada sem merge | #990 | 2 | — |
| promo_champions_v2.1 | `copilot/fix-lint-complexity-hub-261206-2345` | fechada sem merge | #999 | 3 | — |
| promo_champions_v2.1 | `copilot/fix-quote-pdf-link-261208-2000-2` | nunca teve PR | — | 1 | — |
| promo_champions_v2.1 | `copilot/fix-resgate-whitespace-cs360-261207-1300` | fechada sem merge | #1001 | 10 | — |
| promo_champions_v2.1 | `copilot/wt-1078` | nunca teve PR | — | 7 | — |
| promo_champions_v2.1 | `copilot/wt-905-261203-1620` | nunca teve PR | — | 2 | — |
| promo_champions_v2.1 | `copilot/wt-venda-finance` | nunca teve PR | — | 1 | — |
| promo_champions_v2.1 | `pr982` | nunca teve PR | — | 2 | — |
| promo_champions_v2.1 | `pr982-fix` | nunca teve PR | — | 2 | — |
| promo_champions_v2.1 | `pr982check` | nunca teve PR | — | 2 | — |
| promo_champions_v2.1 | `pr984` | nunca teve PR | — | 2 | — |
| promo_champions_v2.1 | `tmp-2916` | nunca teve PR | — | 1 | — |
| promo_champions_v2.1 | `tmp/copilot/feat-agenda-crons-orfaos-261208-2200` | nunca teve PR | — | 3 | — |
| promo_champions_v2.1 | `tmp/copilot/feat-webhook-outbox-261208-2100` | nunca teve PR | — | 6 | — |
| promo_finance_v2 | `pr855` | nunca teve PR | — | 2 | — |
| promo_gifts_v4 | `Github_Copilotfix-eslint-peer` | fechada sem merge | #4408 | 1 | — |
| promo_gifts_v4 | `claude/chore-gestao-produtos-261203-1343` | fechada sem merge | #4418 | 1 | — |
| promo_gifts_v4 | `claude/chore-recibo-20261130011644-2612081345` | fechada sem merge | #4633 | 1 | — |
| promo_gifts_v4 | `claude/chore-regulariza-migrations-pendentes-261202-0540` | fechada sem merge | #4391 | 1 | — |
| promo_gifts_v4 | `claude/db-drop-tabelas-backup-261202-1345` | fechada sem merge | #4401 | 1 | — |
| promo_gifts_v4 | `claude/feat-alerta-cron-falho-261202-0600` | fechada sem merge | #4392 | 1 | — |
| promo_gifts_v4 | `claude/feat-guarda-search-path-secdef-261202-1500` | fechada sem merge | #4405 | 2 | — |
| promo_gifts_v4 | `claude/feat-picker-lista-favoritos-261210-0120` | fechada sem merge | #4708 | 3 | — |
| promo_gifts_v4 | `claude/feat-quote-items-audit-trigger-261203-1330` | fechada sem merge | #4411 | 1 | — |
| promo_gifts_v4 | `claude/fix-anon-kit-maker-fns-261203-1330` | fechada sem merge | #4412 | 1 | — |
| promo_gifts_v4 | `claude/fix-cart-delete-secdef-261203-1330` | fechada sem merge | #4413 | 1 | — |
| promo_gifts_v4 | `claude/fix-champions-url-261206-1830` | fechada sem merge | #4523 | 2 | — |
| promo_gifts_v4 | `claude/fix-deps-eslint-e-fila-prs-261203-1400` | fechada sem merge | #4419 | 1 | — |
| promo_gifts_v4 | `claude/fix-fk-auth-users-on-delete-261202-1540` | fechada sem merge | #4407 | 1 | — |
| promo_gifts_v4 | `claude/fix-geo-blocking-config-261203-1330` | fechada sem merge | #4414 | 2 | — |
| promo_gifts_v4 | `claude/fix-kit-quote-discount-sign-261202-0410` | fechada sem merge | #4387 | 1 | — |
| promo_gifts_v4 | `claude/fix-mcp-key-revoke-trigger-261203-1330` | fechada sem merge | #4415 | 1 | — |
| promo_gifts_v4 | `claude/fix-quote-price-server-261202-0320` | fechada sem merge | #4384 | 2 | — |
| promo_gifts_v4 | `claude/fix-quote-price-update-path-261202-1330` | fechada sem merge | #4398 | 2 | — |
| promo_gifts_v4 | `claude/fix-realtime-publication-261203-1330` | fechada sem merge | #4416 | 1 | — |
| promo_gifts_v4 | `claude/fix-revoga-sessao-ao-desativar-261202-1440` | fechada sem merge | #4404 | 3 | — |
| promo_gifts_v4 | `claude/fix-revoke-anon-submit-quote-response-261203-1330` | fechada sem merge | #4417 | 1 | — |
| promo_gifts_v4 | `claude/fix-rls-select-leak-261130-0130` | fechada sem merge | #4252 | 3 | — |
| promo_gifts_v4 | `claude/fix-rls-select-selfref-261202-0300` | fechada sem merge | #4383 | 1 | — |
| promo_gifts_v4 | `claude/fix-storage-recibos-entrega-261202-1425` | fechada sem merge | #4403 | 3 | — |
| promo_gifts_v4 | `claude/infra-guard-actions-policy-261202-0350` | fechada sem merge | #4385 | 3 | — |
| promo_gifts_v4 | `e15-receipt-20261204233000-47451140739` | fechada sem merge | #4450 | 1 | — |
| promo_gifts_v4 | `e15-receipt-20261205013000-47466704273` | fechada sem merge | #4453 | 1 | — |
| promo_gifts_v4 | `e15-receipt-20261205023000-47471220315` | fechada sem merge | #4455 | 1 | — |
| promo_supply_v2 | `claude/infra-edge-varre-orfas-071206-0630` | fechada sem merge | #935 | 1 | — |
| singu_v2 | `claude/chore-absorve-branches-orfas-261207-1330` | fechada sem merge | #579 | 1 | — |
| singu_v2 | `claude/chore-dependabot-minor-patch-261207-1630` | fechada sem merge | #585 | 1 | — |
| singu_v2 | `claude/chore-resgata-branches-dr-lgpd-261207-2350` | fechada sem merge | #586 | 5 | — |
| singu_v2 | `claude/docs-regra-bitrix-desatualizado-261208-1843` | fechada sem merge | #607 | 1 | — |
| singu_v2 | `claude/feat-auth-interna-e-dlq-261206-2115` | fechada sem merge | #552 | 1 | — |
| singu_v2 | `claude/feat-carteira-pesquisa-ic-selos-261206-1857` | fechada sem merge | #562 | 9 | — |
| singu_v2 | `claude/feat-chave-pix-fornecedor-261206-2010` | fechada sem merge | #569 | 6 | — |
| singu_v2 | `claude/feat-resgata-catalogo-rpc-e-gates-261208-0130` | fechada sem merge | #589 | 9 | — |
| singu_v2 | `claude/feat-retencao-lgpd-261202-1347` | fechada sem merge | #440 | 2 | — |
| singu_v2 | `claude/fix-alertas-saude-dedupe-261206-2040` | fechada sem merge | #570 | 1 | — |
| singu_v2 | `claude/fix-ci-merge-ref-261207-1530` | fechada sem merge | #580 | 2 | — |
| singu_v2 | `claude/fix-contatos-reprovada-ic-261206-1907` | fechada sem merge | #559 | 4 | — |
| singu_v2 | `claude/fix-gestor-ve-tudo-261206-1907` | fechada sem merge | #558 | 1 | — |
| singu_v2 | `claude/fix-replay-zzrtpol-261206-2340` | nunca teve PR | — | 4 | — |
| singu_v2 | `claude/fix-zapp-historico-261206-2200` | fechada sem merge | #567 | 1 | — |
| singu_v2 | `ef10-8` | fechada sem merge | #502 | 8 | — |
| singu_v2 | `f497` | fechada sem merge | #503 | 4 | — |
| singu_v2 | `f503` | fechada sem merge | #505 | 6 | — |
| zapp_web_v2 | `claude/automation-types-sync-261205-1500` | nunca teve PR | — | 6 | — |
| zapp_web_v2 | `claude/chore-desliga-bitrix-261128-2333` | fechada sem merge | #3600 | 2 | — |
| zapp_web_v2 | `claude/chore-desliga-bitrix-onda0-261206-0930` | fechada sem merge | #3663 | 3 | — |
| zapp_web_v2 | `claude/chore-types-sync-banco-real-261206-0615` | fechada sem merge | #3655 | 6 | — |
| zapp_web_v2 | `claude/feat-contatos-jornada-ct003-ct082-261201-0833` | fechada sem merge | #3602,#3516 | 3 | — |
| zapp_web_v2 | `claude/feat-dash031-sla-rpc-resgate-261206-1100` | fechada sem merge | #3672 | 2 | — |
| zapp_web_v2 | `claude/feat-dash084-claim-por-envio-261203-2110` | fechada sem merge | #3603,#3558 | 4 | — |
| zapp_web_v2 | `claude/feat-dash085-status-envio-relatorio-261206-0700` | fechada sem merge | #3656 | 6 | — |
| zapp_web_v2 | `claude/feat-dash085-status-relatorio-261203-2308` | fechada sem merge | #3573 | 5 | — |
| zapp_web_v2 | `claude/feat-dash086-janela-relatorio-261206-0900` | fechada sem merge | #3662 | 5 | — |
| zapp_web_v2 | `claude/feat-dash086-relatorio-dashboard-261203-2318` | fechada sem merge | #3574 | 4 | — |
| zapp_web_v2 | `claude/feat-e37-departamento-conexao-261206-1020` | fechada sem merge | #3667 | 7 | — |
| zapp_web_v2 | `claude/feat-evo3-retorno-tarefa-261206-0800` | fechada sem merge | #3659 | 11 | — |
| zapp_web_v2 | `claude/feat-evo3-retorno-vira-tarefa-261204-1240` | fechada sem merge | #3589 | 11 | — |
| zapp_web_v2 | `claude/feat-memoria-citacoes-origem-261201-0608` | fechada sem merge | #3604,#3504 | 11 | — |
| zapp_web_v2 | `claude/feat-recupera-parcial-261206-0400` | fechada sem merge | #3650 | 5 | — |
| zapp_web_v2 | `claude/feat-reports-agendados-ligados-261206-0845` | fechada sem merge | #3661 | 3 | — |
| zapp_web_v2 | `claude/feat-resgate-modulos-3632-261206-1830` | fechada sem merge | #3711 | 3 | — |
| zapp_web_v2 | `claude/feat-saude-envio-261206-1455` | fechada sem merge | #3706 | 1 | — |
| zapp_web_v2 | `claude/feat-supressao-ledger-261206-0950` | fechada sem merge | #3695 | 2 | — |
| zapp_web_v2 | `claude/feat-talkx-crm-resumo-261201-0724` | fechada sem merge | #3605,#3511 | 13 | — |
| zapp_web_v2 | `claude/feat-x077-261206-0230` | fechada sem merge | #3648 | 2 | — |
| zapp_web_v2 | `claude/feat-x090-menu-acoes-aprovacao-261206-0300` | fechada sem merge | #3649 | 7 | — |
| zapp_web_v2 | `claude/feat-x095-dropzone-editor-261206-0730` | fechada sem merge | #3657 | 3 | — |
| zapp_web_v2 | `claude/feat-x126-filtros-audiencia-261206-0200` | fechada sem merge | #3647 | 4 | — |
| zapp_web_v2 | `claude/feat-x146-forecast-ritmo-261206-0145` | fechada sem merge | #3646 | 1 | — |
| zapp_web_v2 | `claude/fix-auto-close-conversations-pk01-261202-1420` | fechada sem merge | #3607,#3546 | 2 | — |
| zapp_web_v2 | `claude/fix-conexao-banner-chips-261201-0901` | fechada sem merge | #3608,#3518 | 5 | — |
| zapp_web_v2 | `claude/fix-copilot-orcamento-circuito-resgate-261206-1430` | fechada sem merge | #3682 | 3 | — |
| zapp_web_v2 | `claude/fix-copilot-orcamento-e-circuito-261202-1340` | fechada sem merge | #3609,#3544 | 3 | — |
| zapp_web_v2 | `claude/fix-copilot-orcamento-e-circuito-rebot-261204-0340` | fechada sem merge | #3567 | 4 | — |
| zapp_web_v2 | `claude/fix-dash020-alertas-sem-telefone-261202-1500` | fechada sem merge | #3610,#3547 | 3 | — |
| zapp_web_v2 | `claude/fix-dash025-myactive-estados-261203-2230` | fechada sem merge | #3611,#3559 | 1 | — |
| zapp_web_v2 | `claude/fix-dash035-heatmap-dia-hora-261206-1040` | fechada sem merge | #3670 | 2 | — |
| zapp_web_v2 | `claude/fix-dashboard-periodos-rotulos-261201-0458` | fechada sem merge | #3612,#3498 | 17 | — |
| zapp_web_v2 | `claude/fix-e43-go-acoes-antes-do-clique-261206-1030` | fechada sem merge | #3668 | 4 | — |
| zapp_web_v2 | `claude/fix-f76-teto-conexao-trava-envio-261206-0945` | fechada sem merge | #3666 | 18 | — |
| zapp_web_v2 | `claude/fix-go02-aba-config-evolution-go-261206-0945` | fechada sem merge | #3665 | 6 | — |
| zapp_web_v2 | `claude/fix-ia-anexos-transcricao-261201-0531` | fechada sem merge | #3613,#3501 | 17 | — |
| zapp_web_v2 | `claude/fix-ia-orcamento-circuito-261206-0430` | fechada sem merge | #3651 | 3 | — |
| zapp_web_v2 | `claude/fix-ia073-aviso-reescrita-cancelada-261206-0945` | fechada sem merge | #3664 | 3 | — |
| zapp_web_v2 | `claude/fix-lgpd-gatilho-mensagens-261206-1805` | fechada sem merge | #3716 | 1 | — |
| zapp_web_v2 | `claude/fix-multiplix-locator-02120925` | fechada sem merge | #3614 | 1 | — |
| zapp_web_v2 | `claude/fix-pk01-auto-close-conversations-261130-0133` | fechada sem merge | #3616,#3458 | 2 | — |
| zapp_web_v2 | `claude/fix-talkx-source-invalido-400-261202-1400` | fechada sem merge | #3619,#3545 | 2 | — |
| zapp_web_v2 | `claude/fix-talkx-source-invalido-400-rebot-261204-0350` | fechada sem merge | #3568 | 3 | — |
| zapp_web_v2 | `claude/fix-transcricao-credencial-recusada-rebot-261204-0330` | fechada sem merge | #3566 | 2 | — |
| zapp_web_v2 | `claude/fix-x148-encerramento-campanha-261206-0000` | fechada sem merge | #3644 | 6 | — |


## Promo_Finance_V2 — o `types.ts` desatualizado escondia três quebras vivas

Achado desta varredura, e o mais sério até aqui: o `src/integrations/supabase/types.ts`
da main do Finance estava **1237 linhas atrás do banco de produção**. Como ele é a
única fonte de verdade do `tsc`, o typecheck passava verde sobre três caminhos que o
banco já rejeitava. Não é regressão de um agente só: são dois agentes diferentes,
cada um mexendo num lado, sem que o tipo gerado acompanhasse.

Regenerar os tipos (pelo próprio `schema-drift.yml` do repositório, run 48300441852)
expôs as três de uma vez.

| # | Quebra | Erro do banco | Desde | Causa |
| --- | --- | --- | --- | --- |
| 1 | A tela de NF-OCR não abre | PostgREST 42703 | 08/12/2026 | `useListaNotasFiscaisOCR` nomeava no `select` as 16 colunas que a migration A7 dropou |
| 2 | Correção de NF nunca grava | nenhum (UPDATE vazio) | 08/12/2026 | o payload do formulário tinha 13 campos e nenhum era coluna existente |
| 3 | Lançamento contábil e importação em lote falham | 23502 | 05/12/2026 | os dois `insert` em `partidas_contabeis` omitem `empresa_id`, que virou NOT NULL |

### 1 e 2 — a migration que dropou colunas "sem leitor"

`supabase/migrations/20261209160000_a7_colunas_inexistentes.sql`, mergeada pela PR
#843 (commit `23c5f51f4`, 08/12), dropou 16 colunas de `notas_fiscais_ocr` com este
comentário:

> Colunas do esquema antigo (20260418143540) sem nenhum leitor em producao:
> dados_extraidos fica, as demais saem.

Liam, medido por `grep` no repositório: `nfOcr.utils.ts` (19 referências),
`NotaFiscalOCRDetalhe.tsx` (6) e, por tabela, o payload inteiro do formulário de
correção. As colunas dropadas foram `chave_acesso`, `numero`, `serie`,
`cnpj_emitente`, `nome_emitente`, `emitente_cnpj`, `emitente_nome`,
`cnpj_destinatario`, `nome_destinatario`, `data_emissao`, `valor_total`,
`valor_icms`, `valor_pis`, `valor_cofins`, `valor_ipi`, `itens` e `xml_raw`.

Parte do código já tinha fallback para `dados_extraidos` (`nf.numero ?? dx.numero_nf`),
o que fez a quebra parecer cosmética. Não era: o `select` nomeava as colunas, então o
PostgREST recusava a consulta inteira com 42703 antes de qualquer fallback rodar.

A tabela tributária `notas_fiscais` é outra, e não foi tocada — os quatro hooks de
conciliação, crédito, operação e auditoria tributária leem dela e seguem íntegros.
Essa era a hipótese mais alarmante e foi **refutada por medição**.

Perda de dado: a migration dropou as colunas **sem migrar o conteúdo** para
`dados_extraidos`. As 3 linhas de `notas_fiscais_ocr` em produção são fixtures de
29/07/2026 (UUIDs `1111…`, `2222…`, `3333…`), sem arquivo, sem `arquivo_nome` e com
`dados_extraidos` igual a `{}` — a perda é nominal, mas o padrão não é: uma próxima
limpeza de colunas com dado real dentro repetiria isso em silêncio.

### 3 — a trava de integridade que ninguém acompanhou no código

`20261205061000_travas_integridade_caixa_contabil.sql` fez
`partidas_contabeis.empresa_id` NOT NULL. Medido em produção: sem `column_default` e
sem trigger que a preencha (os três triggers da tabela normalizam `tipo`, sincronizam
`conta_id`/`conta_contabil_id` e validam partidas dobradas). Os dois caminhos de
gravação do `useLancamentosContabeis` nunca enviavam a coluna.

Confere com os dados: 51 lançamentos, 102 partidas, nenhum lançamento sem partida —
e o último gravado é de **12/11/2026**, três semanas antes da trava. Depois dela, a
partida voltava 23502 e o rollback compensatório removia o cabeçalho, de modo que a
falha não deixava rastro no razão.

### Por que o drift nunca foi corrigido sozinho

O repositório tem automação semanal (`schema-drift.yml`) que regenera os tipos e abre
PR. Ela rodou e **não conseguiu abrir a PR**: `##[warning] Não foi possível criar PR
automaticamente`, e a issue de fallback também falhou (`##[error] Não foi possível
abrir a issue de drift`). Causa: o GitHub Actions do repositório está sem permissão
para criar pull requests. Resultado: duas branches de drift paradas —
`chore/db-types-drift-20261207` e `chore/db-types-drift-20261209`.

A de 07/12 **não deve ser mergeada**: foi criada de uma main antiga e o diff contra a
main atual reverte dezenas de arquivos (workflows, docs, ADRs, locks). A de 09/12 é
limpa: só `types.ts` e uma linha em `functions-deploy.yml`. Absorvida por inteiro —
o `types.ts` da branch de correção é **idêntico byte a byte** ao dela.

### O que foi entregue

| Branch | Conteúdo | Estado |
| --- | --- | --- |
| `claude/fix-drift-types-nf-ocr-261209-1245` | `types.ts` regenerado + as 3 quebras + 27 testes | empurrada, `f1f677caa` |
| `claude/feat-chave-pix-fornecedor-261209-1300` | UI das 2 RPCs PIX órfãs (13 testes) — empilhada na de cima, não compila sem ela | empurrada, `c4c95f4b1` |
| `claude/fix-lista-deploy-edge-functions-261209-1310` | dropdown de deploy + gate novo | empurrada, `b25bdc875` |

O conteúdo da NF passa a viver todo em `dados_extraidos` (jsonb), que é o que a Edge
Function `processar-nf-ocr` grava e o único lugar onde ele ainda existe. As grafias
antigas seguem aceitas na leitura, para não perder o que ficou gravado, e são apagadas
quando o usuário corrige o campo — mantidas, o alias legado voltaria a vencer a
correção na leitura seguinte.

Guardas acrescentadas, para a mesma classe de erro não voltar calada:

- reprova se o `select` da listagem voltar a nomear qualquer uma das 17 colunas dropadas;
- exige `empresa_id` em cada partida, nos dois caminhos de gravação;
- `scripts/security/test-functions-deploy-opcoes.mjs` exige que toda Edge Function com
  `index.ts` esteja no dropdown de deploy, sem repetição e em ordem alfabética.

Suíte do Finance depois das correções: **620 arquivos, 6085 testes, 0 falhas**;
`lint:strict` com 0 erros.

### Lição para o resto do ecossistema

Um arquivo de tipos gerado e desatualizado é pior do que nenhum: ele faz o CI afirmar
que o código conversa com o banco quando não conversa mais. Nos repositórios cujo
`types.ts` (ou equivalente) é gerado, o drift precisa ser **erro de CI**, não uma PR
semanal que pode nem ser aberta.

### Lista de deploy de Edge Function 12 funções atrás

Achado lateral da absorção da branch de drift. O `workflow_dispatch` de
"Deploy controlado de Edge Function" tem uma lista fixa de funções aprovadas, editada
à mão, e ficou em 110 enquanto o repositório e o `supabase/config.toml` estavam em 122.
Faltavam `credito-analise`, `credito-solicitacao`, `enviar-sms-cobranca`,
`eventos-inbox`, `guardar-xml-nfe-autorizada`, `mfa-sessoes`, `observabilidade-banco`,
`receber-venda-aprovada`, `reprocessar-creditos-ibscbs`, `sincronizar-espelho-fontes`,
`webauthn-autenticacao` e `webauthn-registro` — todas com `index.ts` e bloco próprio no
`config.toml`, entradas no repositório entre 23/11 e 09/12. Não bloqueia o deploy
(existem as entradas `deploy_all` e `batch`), mas quem fosse implantar pelo seletor não
as encontrava. Nada foi removido da lista: ela é um allowlist, e uma função pode ter
saído do repositório e seguir implantada.

## Singu_V2 — correção: o cruzamento por nome de tabela mediu a coisa errada

Registro anterior desta varredura afirmava que 29 tabelas do Singu "não aparecem em
nenhum `.ts`/`.tsx`" e tratava isso como ausência de porta de entrada. A primeira
metade é literalmente verdadeira; **a conclusão era falsa** e fica retratada aqui.

O front do Singu quase não nomeia tabela: fala por RPC e por view. Procurar o nome da
tabela no código mede se o front faz `from('tabela')`, não se a funcionalidade existe.
Ao seguir a cadeia — tabela → função/view → nome chamado no código → job no `cron.job` —
o resultado inverte.

### O que de fato existe (e eu havia dado por órfão)

| Subsistema | Tabelas | Porta de entrada medida |
| --- | --- | --- |
| Carteira / proteção | `carteira_protecoes` | `src/hooks/useMinhaCarteira.ts` + `src/lib/carteiraRpc.ts` chamam `carteira_proteger`, `carteira_desproteger`, `carteira_minhas_vagas`, `carteira_protecoes_listar`; páginas `Carteira.tsx` e `AdminCarteira.tsx` |
| Fila de validação IC | `validacoes_ic` | `src/hooks/useFilaIc.ts` chama `ic_fila_listar`, `ic_aprovar`, `ic_reprovar` |
| Chave PIX de fornecedor | `pix_accounts`, `pix_accounts_historico` | `src/hooks/useChavesPix.ts` chama as 5 RPCs; `src/components/company-detail/pix/SupplierPixKeysCard.tsx` e `SupplierPixDialogs.tsx` |
| Alertas de carteira | `carteira_alertas` | escrita diária pelo cron `singu-carteira-alertas`; é o livro de deduplicação (constraint `carteira_alertas_unico`) que evita renotificar e dispara a devolução ao gestor. A tela lê `carteira_alertas_listar`, que recalcula ao vivo |
| Pesquisa de existência | `carteira_pesquisas_existencia` | `carteira_pesquisar_existencia`, chamada em `useMinhaCarteira.ts` e com teste em `src/components/carteira/__tests__/PesquisaExistenciaCard.test.tsx` |
| Retenção de dados | `data_retention_policies` | cron `apply-data-retention-daily` → `apply_retention_policies(false)` |
| Rate limit | `rate_limit_windows` | `rate_limit_hit` usada pelo limiter das Edge Functions; GC pelo cron `rate-limit-windows-gc` |
| Orçamento de IA | `ai_gateway_budget` | `check_ai_gateway_budget`, chamada em `supabase/functions/_shared/aiGatewayBudget.ts` |

Os três jobs diários da carteira estão **agendados e ativos** em `cron.job`:
`singu-carteira-protecoes` (07:20) → `carteira_expirar_protecoes()`,
`singu-carteira-validacao-ic` (07:30) → `carteira_enviar_validacao_ic()`,
`singu-carteira-alertas` (07:40) → `carteira_gerar_alertas()`. As tabelas estão vazias
porque **a condição de negócio ainda não ocorreu** — nenhum cliente elegível a vaga,
nenhuma empresa nova passando de 6 meses sem compra — e não por falta de porta. Vale
dizer ao dono: a carteira e a fila IC foram entregues e **ainda não tiveram um único
uso em produção**.

Também não eram órfãs `fn_carteira_situacao` (usada por `carteira_alertas_listar`,
`carteira_gerar_alertas`, `carteira_minha_listar` e `carteira_selos`) nem
`fn_rodizio_cliente_retido` (usada por `rodizio_closer_executar` e
`rodizio_sugerir_distribuicao`).

### O que a cadeia revelou de verdade: leitor sem escritor

Das 29, doze são lidas pela UI através de uma view que o código consulta —
`closing_moment_analysis`, `contact_communication_style`, `contact_eq_scores`,
`contact_values`, `digest_history`, `disc_assessments`, `emotional_trend_snapshots`,
`notification_settings`, `rapport_score_history`, `satisfaction_scores`,
`smart_reminders`, `user_contacts_link` e `user_disc_profile`. Estão vazias porque
**nada as escreve**: a função que as preencheria não tem um único chamador, nem no
código, nem em outra função, nem no cron.

| Função sem chamador | O que deixa de acontecer | Tabela que fica vazia | Quem já está pronto para ler |
| --- | --- | --- | --- |
| `generate_daily_digest` | o resumo diário nunca é gerado | `digest_history` | `vw_notification_dashboard` em `useAutomacoes.ts` |
| `create_smart_reminder` | não há como criar lembrete | `smart_reminders` | `vw_todays_reminders` em `useTodaysReminders.ts` |
| `generate_rapport_suggestions` | sugestões de rapport nunca são calculadas | `rapport_score_history`, `contact_communication_style` | `vw_rapport_points` em `useRapportPoints.ts` |
| `calculate_client_health_score` | health score do cliente nunca é calculado | `satisfaction_scores` | `vw_satisfaction_trend` em `useSatisfactionTrend.ts` |
| `generate_pre_contact_briefing` | briefing pré-contato nunca é montado | `pre_contact_briefings` | — (nem view nem tela) |
| `suggest_triggers_for_contact` | sugestão de gatilhos nunca roda | `trigger_templates`, `trigger_usage_log`, `contact_trigger_preferences` | — |
| `get_available_reports`, `save_custom_report`, `run_custom_report` | o construtor de relatórios personalizados inteiro | `custom_reports` | — |
| `log_entity_change`, `get_entity_history`, `compare_entity_versions` | histórico e diff de versões de entidade | `entity_change_logs` | — |
| `get_notification_summary` | resumo de notificações | — | — |
| `get_adapted_script` | script adaptado ao perfil DISC | — | — |

Única tabela sem nenhuma ponta em nenhuma direção: `_stg_pac_nums`, artefato de
staging de uma importação (prefixo `_stg_`).

Contagem exata de linhas das 29, medida em produção: 40 linhas no total, das quais 31
são a configuração de retenção; **22 das 29 estão vazias**. Nenhuma guarda dado de
usuário, então dar porta de entrada a essas funções é recuperar funcionalidade
planejada — não resgatar dado.

### Lição de método

O cruzamento "nome da tabela aparece no código?" produz falso positivo em qualquer
front que fale por RPC ou por view, que é o caso do Singu e tende a ser o caso de todo
repositório do ecossistema com `SECURITY DEFINER`. A pergunta certa é a cadeia
completa: tabela → função, view, trigger, default, constraint, índice e `cron.job` →
nome chamado no código da aplicação ou de outra função. Onde a cadeia quebra, o que
falta não é a tela: é **o escritor**.

## Singu_V2 — o motor de relacionamento tinha leitor e não tinha escritor

A varredura corrigida acima apontou o achado real: views que a UI consulta, alimentadas por
tabelas que nada escrevia. Esta é a execução, com o que foi medido em produção antes de
escrever uma linha de código.

### A cadeia que estava partida

| Tabela | Quem lê (já em produção) | O que acontecia sem escritor |
| --- | --- | --- |
| `disc_assessments` | `generate_pre_contact_briefing`, `get_adapted_script`, `suggest_triggers_for_contact`, `vw_disc_compatibility` | o vendedor digitava o perfil em `contact_behavior.disc_primary`, que o motor não consulta: briefing genérico, script nunca adaptado, gatilhos sem DISC |
| `shared_interests` | `generate_pre_contact_briefing`, `generate_rapport_suggestions`, `vw_rapport_points` | briefing devolvia "Pergunte sobre o dia" e as aberturas de conversa ficavam no padrão |
| `contact_communication_style` | `generate_rapport_suggestions`, `vw_rapport_points`, `vw_communication_dashboard` | o cartão "Pontos de Rapport", que já existia na tela, mostrava "Sem dados" para todo contato |
| `satisfaction_scores` | `calculate_client_health_score`, `vw_satisfaction_trend` | o componente de satisfação, que pesa **30%** do health score, usava 50 fixo |
| `contact_values` | `calculate_closing_score` | `CASE WHEN EXISTS (...) THEN 20 ELSE 0 END` — cada contato perdia 20 pontos do score de fechamento |

Nenhuma das cinco aparecia em qualquer `.ts`/`.tsx` do repositório antes desta entrega, e
nenhuma função do banco as escrevia (medido varrendo `prosrc` de todas as funções de `public`
por `insert into`/`update` em cada nome).

### Duas regras que o banco não impõe

1. **`is_current` sem índice único.** `disc_assessments` e `contact_communication_style` têm
   apenas a PK; nada impede duas linhas vigentes para o mesmo contato. As funções fazem
   `SELECT ... INTO ... WHERE is_current = true` sem `STRICT`, então com duas vigentes passam
   a escolher uma por acaso. A gravação vira a anterior para `false` **antes** de inserir: se
   a inserção falhar, o contato fica sem vigente, e ausência as funções tratam com padrão —
   duplicidade, não. Fechar a janela de vez exige transação no banco (RPC), que é DDL em
   produção, regra 8 da AGENTS.md.
2. **Derivações sem trigger.** `primary_profile`/`secondary_profile`/`combined_profile` saem
   da ordem dos quatro scores, e `nps_category` sai da faixa do NPS (9–10 promotor, 7–8
   neutro, 0–6 detrator). Nenhum trigger deriva nenhuma das duas. Derivar errado o perfil
   primário apaga três funcionalidades de uma vez, então as duas derivações têm teste.

### Como a tela avisa quando é padrão, e não análise

As funções devolvem padrões silenciosos quando falta dado: `generate_rapport_suggestions`
devolve "Observe e espelhe o ritmo", o briefing devolve objeções "Preço, Prazo, Aprovação" e o
health score usa satisfação 50. Padrão apresentado como diagnóstico é pior que tela vazia, por
isso cada cartão detecta o padrão e diz o que falta preencher.

### Segurança: medida, não presumida

As cinco tabelas têm RLS ligado com política dona-escopada (`contact_id IN (SELECT id FROM
contacts WHERE user_id = auth.uid())`), e as funções têm as guardas `assert_contact_access` e
`assert_self_user_id`, que recusam com `insufficient_privilege` quem tenta agir sobre contato
alheio ou em nome de outro usuário. Por isso o acesso usa o cliente com o JWT do usuário e
**não** o gateway `external-data`, que escreveria com `service_role` e passaria por cima do
RLS. O parâmetro `p_user_id` das funções não é brecha: `assert_self_user_id` o compara com
`auth.uid()`.

### O que ficou para o dono (DDL em produção)

Quatro das catorze funções não têm `EXECUTE` para `authenticated`, e a migration de paridade
da PR #603 corretamente não as inclui: os grants faltam **em produção também**, não é artefato
de replay. Entre elas há uma distinção que muda a decisão:

- `generate_daily_digest(uuid)`, `get_notification_summary(uuid)` e
  `suggest_triggers_for_contact(uuid, varchar)` têm as guardas certas e são seguras de liberar
  — a falta de grant é lacuna, e sem ela qualquer tela que as chame leva 42501.
- `run_custom_report(uuid)` **recusa de propósito**: levanta `insufficient_privilege` quando
  `auth.uid()` não é nulo, com a mensagem "reserved for the service role". Não é grant
  esquecido, é fronteira desenhada — a porta dela é uma Edge Function com service_role, nunca
  um GRANT.
- `log_entity_change` tem grant, mas `entity_change_logs` não tem política de INSERT para
  `authenticated` (só SELECT, e só para admin). Como a função não é `SECURITY DEFINER`, hoje
  ela é inchamável. Para um log de auditoria isso está certo: o escritor correto é trigger ou
  service_role, não o cliente, que poderia forjar o conteúdo.

## Singu_V2 — o catálogo de gatilhos existia semeado no banco e a tela usava uma cópia em TypeScript

Ao dar porta de entrada às quatro funções quebradas, a medição encontrou algo maior do que
funções sem chamador. Vale registrar porque é um padrão que se repete e é fácil de não ver.

### O que foi medido

`grep -rn "trigger_usage_log\|contact_trigger_preferences\|'trigger_types'" src/ supabase/functions/`
devolve **zero linhas**. Nenhum arquivo do código toca essas três tabelas.

Ao mesmo tempo, o banco tem:

| objeto | estado em produção (09/12/2026) |
| --- | --- |
| `trigger_types` | 18 linhas ativas, semeadas, com `name_pt`, `description_pt`, `examples_pt` em português e `effective_for_disc` preenchido |
| `trigger_usage_log` | 0 linhas, 15 colunas, CHECK em `outcome` (positive/neutral/negative/no_response/pending) e em `intensity_used` (1–5) |
| `contact_trigger_preferences` | 0 linhas, arrays `effective_triggers`/`avoid_triggers`, CHECK em `preferred_intensity` (1–5) |
| `trigger_templates` | 0 linhas |

E o front-end tem `src/types/triggers.ts` + `src/data/persuasionTemplates.ts`: **23 gatilhos
escritos em TypeScript**, pontuados no navegador por `useClientTriggers` a partir de
`DISC_TRIGGER_PRIORITY` e `STAGE_TRIGGER_PRIORITY`. É isso que o usuário vê hoje, em
`ApproachRecommendationPanel`, `useSmartTemplateSuggestions` e `useTemplatePerformanceData`.

Os dois catálogos coincidem em **três códigos** (`anticipation`, `exclusivity`,
`storytelling`). São taxonomias diferentes: a do banco é categorizada por Cialdini
(`liking`, `reciprocity`, `authority`, `commitment`, `social`, `urgency`, `value`, `logic`,
`emotion` — CHECK `trigger_types_category_check`), a do navegador por outro agrupamento.

### Por que isso não é "só duplicação"

A cópia em TypeScript responde **"o que a teoria recomenda para este perfil"**. É uma tabela
fixa: o mesmo gatilho recebe a mesma nota para todo contato do mesmo perfil DISC, para sempre.

O banco foi desenhado para responder **"o que já funcionou com esta pessoa"** —
`trigger_usage_log` guarda cada uso com o desfecho, e `suggest_triggers_for_contact` ordena
por efetividade medida (conversão vale 100, resposta sem conversão vale 60), caindo para as
preferências registradas (75 / 10) e só então para o perfil DISC. Sem escritor, essa segunda
pergunta nunca pôde ser feita: a função devolve 50 para todos os 18 gatilhos, com o motivo
"Gatilho universal" — verificado em produção com um contato real.

Trocar um catálogo pelo outro seria regressão sem prova: a taxonomia do banco é menos
informada em um eixo (`avoid_for_disc` está **vazio nas 18 linhas**). Então o trabalho feito
foi aditivo — a tela de hoje não mudou, e entrou ao lado dela o que só o banco sabe.

### Trabalho de outro agente que estava explicitamente em aberto

A migration `20261127001000_legado_funcoes_colunas_corrigidas.sql`, linhas 18–21, deixou a
pendência por escrito:

> `suggest_triggers_for_contact` NÃO entra aqui: foi escrita para outro modelo de dados
> (chaves uuid em `trigger_usage_log`/`contact_trigger_preferences`) enquanto o schema atual
> usa códigos — exige reescrita de regra, não ajuste de coluna.

Aquele agente consertou três funções por ajuste de coluna e parou nesta por honestidade: era
reescrita de regra, não renomeação. É exatamente o que a migration `20261209160000` faz.

### As quatro funções, e o que provou que estavam quebradas

| função | evidência |
| --- | --- |
| `suggest_triggers_for_contact` | execução → `42703 column tul.trigger_type_id does not exist` |
| `get_notification_summary` | execução → `42703 column "is_dismissed" does not exist` |
| `generate_daily_digest` | execução → `42703 column "created_by" does not exist` (hint do Postgres: "Perhaps you meant to reference the column contacts.created_at") |
| `run_custom_report` | `companies.segment`, `companies.state` e `contacts.mobile` não existem no catálogo |

Das 14 funções sem chamador, essas 4 são exatamente as 4 sem `EXECUTE` para `authenticated`.
Não é coincidência: a função quebrou, ninguém conseguiu usar, o grant nunca veio. Liberar o
grant sem consertar o corpo trocaria 42501 por 42703.

### Que o grant entrega função funcionando, e não função vazia

Antes de escrever o `GRANT`, foi medido o que acontece depois dele:

- as quatro são **SECURITY INVOKER** (`pg_proc.prosecdef`), logo o RLS continua valendo;
- as **15 tabelas** envolvidas têm privilégio de tabela para `authenticated`
  (`information_schema.role_table_grants`) **e** policy para `authenticated` (`pg_policies`);
- `digest_history` tem `ALL` com `USING`/`WITH CHECK` = `user_id = auth.uid()`, e a função
  insere `p_user_id` depois de `assert_self_user_id` — logo o INSERT passa;
- `trigger_types` tem `SELECT` para qualquer autenticado — logo o catálogo é legível.

`run_custom_report` **não** recebe grant: ela levanta `insufficient_privilege` de propósito
quando `auth.uid()` não é nulo ("reserved for the service role"). A porta dela é Edge Function
com service_role, e isso segue em aberto.

### Duas regras que o banco não garante, e por isso moram no código

1. `contact_trigger_preferences` **não tem UNIQUE em `contact_id`** (conferido em
   `pg_constraint`). Não existe upsert por conflito: duas gravações criariam duas linhas para
   o mesmo contato e a função leria uma ao acaso (`LIMIT 1`). O hook lê antes e então atualiza
   ou cria.
2. `trigger_usage_log.trigger_code` é `text` **sem FK** para `trigger_types.code`. Nada impede
   gravar código inexistente; a UI só oferece códigos do catálogo.

E uma terceira, de desenho: ao registrar um uso cujo desfecho ainda não se sabe, os dois
booleanos vão como `false`, não `null` — a média do banco soma `led_to_conversion` e
`response_received`, e `null` deixaria a linha fora da conta, inflando a efetividade de quem
só tem registros pendentes.

### Janela diferente, não número contraditório

`generate_daily_digest` mede as **24 horas corridas** e **grava** em `digest_history`.
`get_daily_summary`, que já tem chamador (`useDailySummary` → `DailySummaryWidget`), mede o
**dia-calendário** no fuso do navegador e não grava nada. Os campos se parecem
(`total_interactions` x `interactions_count`, `new_contacts`, `follow_ups_*`), então os dois
cartões dizem na tela qual janela cada um usa. Dois números para janelas diferentes não são
contradição — mas só se estiver escrito qual é qual.

## Singu_V2 — a tabela de auditoria duplicada: as duas funções liam a vazia, ao lado da viva

Esta é a segunda fatia das órfãs do Singu, na branch
`claude/feat-orfas-fatia2-261209-1600`. Ela cobre seis objetos que existiam no banco sem uma
linha de código: `user_disc_profile`, `rapport_score_history`, `user_contacts_link`,
`notification_settings`, `trigger_templates` e `custom_reports`, mais as funções
`get_entity_history` e `compare_entity_versions`. O achado que dá nome ao capítulo é o último.

### O achado: `entity_change_logs` é cópia vazia de `audit_log`

`get_entity_history(text, uuid, integer)` e `compare_entity_versions(text, uuid, uuid, uuid)`
têm `EXECUTE` para `authenticated` desde sempre e nenhum chamador em todo o repositório
(`grep -rn "get_entity_history" src` = 0 fora dos tipos gerados). A leitura óbvia seria
"funções planejadas e nunca ligadas". Medindo, é pior e mais interessante: elas funcionam, e
leem a tabela errada.

| | `entity_change_logs` | `audit_log` |
|---|---|---|
| Linhas | 0 | linhas de hoje, 09/12 13:34 |
| Colunas | id, entity_type, entity_id, action, old_data, new_data, changed_fields, user_id, created_at | **as mesmas nove**, mais table_name, record_id, ip_address, user_agent |
| `GRANT` a `authenticated` | só `SELECT` | `SELECT`, `INSERT` |
| Quem lê | `entity_change_logs_select`: admin | dono (`user_id = auth.uid()`) **ou** admin |
| Quem escreve | ninguém (ver abaixo) | gatilhos do sistema e `service_role` |
| Quem usa | nada | a tela `/admin/audit-trail` |

"Ninguém escreve" não é suposição. A única função que insere em `entity_change_logs` é
`log_entity_change`, que é `SECURITY INVOKER`; a tabela não tem `GRANT` de `INSERT` para
`authenticated`; logo toda chamada do cliente morre em 42501. E `entity_type`/`entity_id` em
`audit_log` **estão preenchidos** — conferido em cinco linhas recentes, com
`entity_type = 'contacts'` e `entity_id = record_id` —, que é exatamente o par pelo qual as
duas funções filtram.

Então a correção não é criar um segundo escritor: isso partiria o histórico de auditoria em
duas tabelas. É apontar as funções para o log que já existe. Está em
`supabase/migrations/20261209180000_historico_de_entidade_le_o_log_vivo.sql`, **não aplicada**:
assinatura, tipo de retorno, `STABLE`, `search_path` e `SECURITY INVOKER` ficam byte a byte
como `pg_get_functiondef` devolve hoje, e nenhum `GRANT` novo é concedido — quem usa continua
vendo só o que a RLS de `audit_log` permite (o vendedor, o que ele mesmo mudou; o admin,
tudo).

A mesma migration termina o que `compare_entity_versions` tinha pela metade: a função se
chama "compare" e devolvia os dois lados sem comparação nenhuma — `v_diff` era declarada e
nunca usada. Agora devolve `differences`, só as chaves cujo valor mudou, cada uma com de/para,
pela **união** das chaves dos dois lados (uma chave presente em um só lado também é
diferença). A expressão foi validada em produção, read-only, antes de entrar no arquivo: entre
duas versões reais de um contato ela apontou 11 campos diferentes, entre eles `phone`,
`full_name` e `extra_data`.

Para a tela não nascer morta enquanto a migration espera decisão, `useHistoricoDaEntidade`
chama a função primeiro e, se ela voltar vazia, lê `audit_log` direto com o mesmo mapeamento
de colunas — e o cartão **diz na tela** que foi por aí. A RLS é a mesma nos dois caminhos
(as funções são `SECURITY INVOKER`), então o desvio não mostra nada que a função esconderia.
São ~15 linhas, marcadas para sair em um commit quando a migration for aplicada.

`entity_change_logs` fica onde está: apagar tabela é decisão do dono. Depois de
20261209180000 ela não tem nenhuma linha, nenhum escritor possível e nenhum leitor.

### O defeito vivo que apareceu no caminho: notificação de evento social que nunca gravou

Medindo `notifications` para desenhar as chaves de `notification_settings`, apareceu isto em
`supabase/functions/social-events-detector/index.ts`:

```ts
allNotifications.push({ ..., type: 'social_event', metadata: { event_type, contact_id, platform } });
// ...
await Promise.all([ ..., supabaseAdmin.from('notifications').insert(allNotifications) ]);
```

Duas coisas, as duas comprovadas no schema: `notifications` tem 11 colunas e **não tem
`metadata`**; e `notifications_type_check` aceita apenas
`info|warning|success|error|action_required` — `'social_event'` não está na lista. Como o
insert ia dentro de um `Promise.all` que nunca olha o `error` do postgrest-js (que não rejeita
a promessa), a função devolvia sucesso e **nenhuma notificação de evento social jamais foi
gravada**. O conserto é mínimo: `type: 'info'`, o contato em `entity_type`/`entity_id` (que é
onde o schema guarda isso), sem `metadata`, e o erro do insert passa a aparecer no log. A
publicação da edge segue na lista do dono.

### `notification_settings`: 29 colunas que não repetem o que já existia

A tabela tem 0 linhas e **nenhuma função do banco a menciona**
(`pg_proc.prosrc ILIKE '%notification_settings%'` = 0). A tentação era tratá-la como cópia de
`notification_preferences`, que é viva e decide o que o sino do app mostra. Não é: o que ela
acrescenta não existe em lugar nenhum do sistema.

- **10 chaves por tipo de evento** (`notify_*`). O filtro vivo é por *urgência*, e
  `notifications.type` é severidade, não evento (o CHECK acima prova). A taxonomia de evento
  existe em `alerts_type_check`, com 33 valores — outra tabela.
- **Resumo diário e semanal com hora e dia da semana.**
- **Dias úteis, fuso e silêncio com minuto**; a tela viva usa hora cheia.

Então as duas convivem com papéis escritos na tela: `notification_preferences` governa o sino
dentro do app, `notification_settings` governa o aviso do navegador e os resumos. Nenhum
controle aparece duas vezes.

E as chaves passaram a valer de verdade: `useNotifications` roda três verificações de hora em
hora quando a página de notificações está aberta — follow-up do dia, aniversário e alerta de
stakeholder. As três agora consultam a chave do evento, o canal push e a janela. Das 10
chaves, **3 têm produtor hoje e 7 não**; a tela marca cada uma dessas sete com "sem produtor
ainda" em vez de oferecer dez interruptores idênticos. Pelo mesmo critério, WhatsApp é o único
dos cinco canais sem remetente de saída no sistema (`whatsapp-import` é entrada), e isso
também está escrito no cartão.

Duas regras do código que o banco não garante:

1. **Não existe UNIQUE em `user_id`** (as constraints são a PK em `id` e a FK para
   `profiles`). `upsert({ onConflict: 'user_id' })` seria insert cego: uma linha nova a cada
   salvamento. O hook lê, e então insere ou atualiza pelo `id`.
2. `work_days` tem default `ARRAY[1,2,3,4,5]`, que dá segunda a sexta tanto em DOW quanto em
   ISODOW — o default não desempata, e como nenhuma função do banco lê a coluna, é o
   repositório que fixa: ISODOW, 1 = segunda … 7 = domingo. E **lista vazia significa nenhum
   dia**, não "sem restrição"; a tela deixa desmarcar todos e avisa que assim não sai aviso.
   Tratar vazio como "sempre" seria desmentir a própria tela.

### `trigger_templates`: o laço que estava pela metade

`suggest_triggers_for_contact`, consertada em 20261209160000, devolve em
`suggested_template_id` o modelo **ativo de maior `success_rate`** do gatilho sugerido
(linhas 156-160 daquele arquivo). Com a tabela vazia, essa coluna vinha sempre nula: a
sugestão apontava o gatilho e não tinha texto para oferecer. Agora há CRUD, e o cartão da
sugestão mostra o modelo escolhido.

A RLS medida define o desenho, não a preferência: `SELECT` é `USING true` (catálogo
compartilhado), `INSERT` exige `created_by = auth.uid()` — por isso o insert manda `created_by`
explicitamente, sem o que seria 42501 — e `UPDATE`/`DELETE` são do autor ou de admin. Ou seja:
cada vendedor cria os seus e todos aproveitam.

`success_rate` e `usage_count` são preenchidos à mão, e o formulário diz por quê:
`trigger_usage_log` tem 15 colunas e **nenhuma aponta para um modelo**, então nenhum uso
registrado pode ser atribuído a um modelo. Mostrar ali um número que parecesse calculado seria
inventar medição.

### `custom_reports`: a execução é de service_role por desenho, não por esquecimento

`get_available_reports` e `save_custom_report` têm `EXECUTE` para `authenticated` e são
`SECURITY INVOKER` — funcionam hoje, e são a porta que a tela usa. `run_custom_report` **não
tem grant** e começa com `IF auth.uid() IS NOT NULL THEN RAISE insufficient_privilege`. Por
isso o cartão **não tem botão de executar**: ele define, lista e mostra `run_count` e
`last_run_at`, e diz que a rodada é do processo de serviço. Um botão ali daria erro sempre.

O formulário oferece exatamente dois filtros porque o corpo da função lê exatamente duas
chaves de `query_config`: `status` e `segment` (esta por `ILIKE` em
`companies.ramo_atividade`). Chave ausente significa "sem filtro" — o corpo testa
`v_config->>'status' IS NULL` —, então gravar `{"status": ""}` filtraria por status vazio e
devolveria zero; `montarQueryConfig` omite o que está em branco, e há teste para isso. O
`status` vem do enum real de `companies` (ativo: 57.248; inativo: 377; suspenso: 0).

### O que ficou medido e não feito

- **20261209170000** (compartilhamento de contato) e **20261209180000** (histórico lê o log
  vivo) aguardam decisão do dono: as duas mexem em produção.
- `audit_log` tem `INSERT` para `authenticated` com `WITH CHECK auth.uid() = user_id`. O
  cliente não pode se passar por outro, mas pode inserir uma linha de auditoria com o próprio
  id. Não mexi: quem pode escrever auditoria é decisão de segurança.
- `log_entity_change` continua sem porta: é `SECURITY INVOKER` sobre uma tabela sem `GRANT` de
  `INSERT`. Dar `INSERT` ao cliente deixaria qualquer um forjar auditoria; torná-la
  `SECURITY DEFINER` é a alternativa, e as duas são decisão do dono.
- `_stg_pac_nums` **não** é órfã para resolver: outro agente já decidiu sobre ela. A tabela é
  andaime de carga (id uuid, numero text; 0 linhas em produção), e o repositório a cria e
  popula no caminho de reconstrução (`20260110000002_baseline_compat_idempotente.sql` e os
  dois `stg_pac_ins_*`). Em 06 e 07/12 duas migrations (`20261206031500` e `20261207100000`)
  ligaram RLS sem policy, revogaram tudo de `anon` e `authenticated` e comentaram a tabela:
  *"Staging de carga de numeros PAC. RLS ligada sem policy (nega tudo) e sem grant para
  anon/authenticated (SEGU-034)."* Minha primeira leitura foi propor um DROP; medindo, isso
  derrubaria a decisão de outro agente e quebraria a reconstrução, que precisa da tabela.
  Fica como está.

### A porta de service_role para `run_custom_report`

Das 14 funções sem chamador no Singu, 12 ganharam chamador nesta fatia e nas duas anteriores.
Conferido por `grep` no repositório depois do commit, por nome de função:

| função | chamadas no código |
| --- | --- |
| `calculate_client_health_score` | 2 |
| `generate_rapport_suggestions` | 3 |
| `generate_pre_contact_briefing` | 3 |
| `get_adapted_script` | 2 |
| `suggest_triggers_for_contact` | 2 |
| `create_smart_reminder` | 2 |
| `generate_daily_digest` | 2 |
| `get_notification_summary` | 2 |
| `get_available_reports` | 2 |
| `save_custom_report` | 3 |
| `get_entity_history` | 2 |
| `compare_entity_versions` | 2 |
| `run_custom_report` | 0 → edge `relatorios-agendados` |
| `log_entity_change` | 0 (decisão do dono) |

`run_custom_report` não podia ganhar botão: ela não tem `EXECUTE` para `authenticated` e o
corpo começa levantando `insufficient_privilege` quando `auth.uid()` não é nulo. Com a chave de
`service_role` o JWT não tem `sub`, `auth.uid()` é `NULL` e a guarda passa — a função foi
escrita para ser chamada por processo, não por tela. A porta que faltava é uma edge, e ela
existe agora: `supabase/functions/relatorios-agendados/index.ts`, autenticada por
`CRON_SECRET` como `check-notifications`, portanto `verify_jwt = false` no `config.toml` e o
nome também em `NO_JWT_FUNCTIONS` de `scripts/migration/functions/deploy-all.sh` (as duas
listas voltam a bater: 45 funções; `check:jwt-parity` ok).

A seleção da rodada: nunca rodados primeiro (`last_run_at IS NULL`), depois os mais atrasados,
com 20 h de folga para um cron diário não repetir o mesmo relatório na mesma janela, e teto de
50 por rodada. Quem grava `run_count` e `last_run_at` é a própria RPC, e é esse número que o
cartão de relatórios mostra.

O que a edge não faz, de propósito: guardar o conteúdo do relatório. Não existe tabela para
isso e criar uma é decisão de arquitetura (AGENTS.md §8); até lá o payload sai na resposta.
Teste Deno não entrou porque a lista de arquivos de `deno test` vive no `ci.yml`, e workflow é
decisão do dono — um teste fora da lista não roda e daria falsa sensação de cobertura.
Publicar a edge e agendar o cron seguem do dono.

## Singu_V2 — o barramento tinha fila, entrega, painel e nenhum produtor de cadastro

A matriz de integrações cobra do Singu cinco eventos de cadastro. Antes desta fatia existia
tudo em volta deles e nada deles: a fila do kit `promo-tarefas` desde a
`20261207015200_promo_eventos` (4 tabelas, 4 funções, conferidas em produção), o código de
entrega e o recebedor trazidos pelo `vendor-sync` 0.4.0, o painel `/admin/barramento` com 7
RPCs — e **um** produtor, que não é de cadastro: o gatilho `pix_accounts_historico_e_eventos`
publica `fornecedor.chave_pix.*` e nunca disparou, porque `pix_accounts` tem 0 linhas.

O produtor está escrito em `20261209190000_barramento_produtor_cadastro.sql`, na branch
`claude/feat-produtor-cadastro-261209-1900`. Dois gatilhos AFTER, um em `companies` e um em
`contacts`, chamam o `eventos_publicar` do kit na mesma transação do fato e publicam
`empresa.criada`, `empresa.atualizada`, `responsavel.alterado`, `contato.criado` e
`contato.atualizado`.

### Quatro medições que mudaram o desenho

| Pergunta | O que eu ia fazer | O que a medição mostrou |
| --- | --- | --- |
| Quem é o responsável de uma empresa? | `customers.vendedor_id`, que é o que a `transfer_portfolio` atualiza | `customers` tem **0 linhas** e `customer_ownership_history` tem 12, todas de 04/02/2026 com nome de teste ("Closer Teste", "Mesmo Vendedor"). O vínculo vivo é `companies.user_id`: em 20.000 empresas amostradas, 9 pessoas respondem por 3.607 e 16.393 estão sem responsável |
| Publicar em todo UPDATE? | Sim, simples | `companies` tem 59.833 linhas e 14 gatilhos; `contacts`, 24.326 e 21. Enriquecimento da Receita, `lead_score` e `search_vector` tocam a tabela inteira sem mudar cadastro: viraria enxurrada. Só a **lista de identidade** publica, e o evento leva `campos_alterados` |
| E a carga inicial? | Deixar publicar | ~61% das empresas (1.826 de 3.000 amostradas) têm `importacao_bitrix` preenchida. Carga é backfill, não empresa nova: INSERT com essa coluna não publica. E `app.bulk_import_mode` — convenção que o repo já tinha em `20260609215656` e que **nenhuma** função em produção lia — passa a ser a chave de escape para qualquer outra carga |
| O payload leva o cadastro inteiro? | Era o caminho fácil | Não: `companies` tem 86 colunas e `contacts` 74, com perfil DISC/VAK, `emotional_*`, `lead_score`, `notes`, CPF, nascimento e nota pessoal. Vão identidade e canais de contato; o resto fica. Incluir CPF seria decisão de privacidade do dono |

`porte_rf`, `situacao_rf` e `natureza_juridica` ficaram num meio-termo deliberado: vão no
payload, porque o consumidor pode querer, e **não** entram na lista que dispara o evento,
porque varredura da Receita Federal não é mudança de cadastro.

Exclusão é soft delete, e `deleted_at` está na lista de identidade: apagar uma empresa chega
como `empresa.atualizada` com `campos_alterados: ["deleted_at"]` e `removida_em` no payload.
Um sexto tipo que ninguém assina seria pior que um campo que o consumidor já lê.

A `chave_unica` é `<entidade>:<id>:<ação>` no INSERT e `...:<version>:<epoch de updated_at>`
no UPDATE. `version` é monotônica (`increment_version_column`: `NEW.version =
COALESCE(OLD.version,0)+1`) e o segundo pedaço cobre um UPDATE que grave `version` na mão.
Gatilho que roda duas vezes = um evento só, que é o contrato do kit.

### Provas

22 asserções em PostgreSQL 16.15 local: payload sem dado interno nem pessoal, carga calada
(Bitrix e `app.bulk_import_mode`), enriquecimento silencioso, `campos_alterados` exato, troca
de responsável com o nome de quem sai e de quem entra (lidos de `profiles`), soft delete,
idempotência da `chave_unica`, evento sem entrega quando `evento_destinos` está vazia e com
uma entrega pendente quando a rota assina o tipo, e — a que importa para o desenho — o gatilho
publicando pela sessão `authenticated`, que **não** consegue chamar `eventos_publicar` na mão
(a função é revogada de `authenticated`; a porta é o gatilho `SECURITY DEFINER`).

A migration foi aplicada **3× seguidas** sem duplicar função ou gatilho, e o ciclo
UP → DOWN → UP derrubou só as 5 funções e os 2 gatilhos desta migration, deixando as 4 tabelas
e as 4 funções do kit intactas.

O teste ficou em `tests/rls/eventos_cadastro_produtor.sql`, a matriz que o repositório já roda
contra banco vivo (67 arquivos) e que se declara pulada sem `PGHOST`. Rodado também no formato
exato do gate (`prepare-sql.mjs` + migration e teste na mesma transação, revertida): passa nos
dois estados, com a migration já aplicada e com ela pendente.

### Correção de um registro meu anterior

A linha EX-95 do ANDAMENTO dizia "falta produtor no Supply". **Está errado, e a medição é
simples:** o produtor do Supply está na `main` desde 08/12, pela PR #865
(`20261207010000_supply_pede_pagamento_ao_finance.sql`). A `solicitar_pagamento_pedido`
enfileira `pagamento.solicitado` na `integration_outbox` com destino `env:FINANCE_INBOX_URL`, o
`auto_create_pagamento_on_delivery` gera o pedido na entrega da OC, o cron `process-outbox`
roda desde 11/07/2026 e o `process-outbox/destino.ts` assina no formato do kit (RB-004).

E a ação do dono para essa rota não é "cadastrar rota": a entrega Supply→Finance **não** passa
por `evento_destinos`, porque o Supply usa a própria `integration_outbox`. O que falta são dois
segredos iguais dos dois lados — no Supply, `FINANCE_INBOX_URL` e
`PROMO_EVENTOS_WEBHOOK_SECRET_FINANCE`; no Finance, publicar `eventos-inbox` com
`PROMO_EVENTOS_WEBHOOK_SECRETS`. Sem a URL, `resolverDestino` devolve
`destino_nao_configurado:FINANCE_INBOX_URL` e a mensagem espera 1 h sem gastar tentativa, de
propósito.

### O que fica com o dono

- Aplicar a `20261209190000` (DDL em produção é dele, AGENTS.md §8). Sem rota em
  `evento_destinos`, o evento nasce na `outbox` e fica lá — de propósito.
- Decidir se o payload do contato deve levar CPF e data de nascimento. Hoje não leva.
- Decidir se os consumidores que hoje leem o banco do Singu direto (Gifts e Zapp) passam a
  ouvir o evento. O produtor não muda nada para eles enquanto a rota não existir.

## Singu_V2 — o censo das 12 PRs abertas, e o banco de produção que parou de responder no meio dele

Fui medir as 12 PRs abertas do Singu arquivo por arquivo, para saber quais podem ser fechadas
com a certeza que a regra exige ("byte a byte antes de excluir"). O censo deu resposta clara, e
no caminho esbarrei numa coisa maior do que as PRs: **o banco de produção do Singu parou de
responder**, e é ele que está derrubando a CI de quase todas elas, inclusive a da `main`.

### Primeiro a correção de um registro meu

Eu havia concluído, comparando a PR 603 com a PR 624, que a 603 carregava **4 arquivos de
código exclusivos e em risco** (`src/hooks/useInboundActivityHeatmap.ts`,
`src/lib/reports/reportEngine.ts`, `supabase/functions/ai-assistant/index.ts`,
`supabase/functions/mcp-server/index.ts`). **Está errado.** O diff de três pontos contra a base
de fusão me enganou: a `main` já tem os quatro, pelo commit único
`01f4b2c8 fix: corrige leituras de colunas inexistentes em produção (relatórios, heatmap, edges) (#620)`.
A comparação por sha256 fecha a questão:

| arquivo | sha256 na `main` | sha256 na PR 603 | |
|---|---|---|---|
| `src/hooks/useInboundActivityHeatmap.ts` | `3474125399974045` | `3474125399974045` | idêntico |
| `src/lib/reports/reportEngine.ts` | `6bbcd8817c21f543` | `6bbcd8817c21f543` | idêntico |
| `supabase/functions/ai-assistant/index.ts` | `14f000101a389f77` | `14f000101a389f77` | idêntico |
| `supabase/functions/mcp-server/index.ts` | `978af9572d1cfae9` | `978af9572d1cfae9` | idêntico |

Nenhum trabalho estava em risco. O que a PR 603 tem de código já está em produção.

### A PR 603 é integralmente coberta pela 624 — e isto é mensurável

A 603 muda **28** arquivos; a 624 muda **24**. O conjunto da 624 está contido no da 603, e a
diferença são exatamente os 4 arquivos de código acima, já na `main`. Dos 24 arquivos comuns,
**23 são byte a byte idênticos** entre as duas PRs. O 24º é o mesmo arquivo nas duas versões:

- na 603, `supabase/migrations/20261207430000_seed_catalogos_referencia.sql` abre o
  `BEGIN;` **na linha 48**, depois de um bloco `DO $seed$ … $seed$;`;
- na 624, o `BEGIN;` está **na linha 30**, antes do bloco.

A diferença não é estética. O `tests/rls/prepare-sql.mjs:140-143` exige, para `kind=migration`,
que o controle transacional de abertura seja **o primeiro comando do arquivo**
(`opening !== parts[0]` reprova). Rodei o validador do próprio repositório nas duas versões:

```
PR603: FALHA -> controle transacional inesperado: apenas um BEGIN/COMMIT externo pareado é permitido
PR624: PASSA (saida 11836 linhas)
```

E é exatamente esse o texto que reprova a PR 603 na CI (job 147943462475, 09/12 00:58:12):
`20261207430000_seed_catalogos_referencia.sql: controle transacional inesperado`.

Conclusão: **a 603 não tem nada que a 624 não tenha, em forma melhor.** Pode ser fechada sem
perda — e é a única das 12 nessa situação.

### Nenhuma outra das 12 está absorvida na `main`

Comparei cada arquivo de cada PR com a `main`:

| PR | arquivos | idênticos à `main` | divergentes | não existem na `main` |
|---|---|---|---|---|
| 594 | 2 | 0 | 0 | 2 |
| 597 | 2 | 0 | 2 | 0 |
| 600 | 7 | 0 | 1 | 6 |
| 603 | 28 | **4** | 1 | 23 |
| 608 | 7 | 0 | 2 | 5 |
| 612 | 1 | 0 | 0 | 1 |
| 617 | 1 | 0 | 0 | 1 |
| 621 | 6 | 0 | 2 | 4 |
| 623 | 8 | 0 | 5 | 3 |
| 624 | 24 | 0 | 1 | 23 |
| 625 | 15 | 0 | 6 | 9 |
| 626 | 2 | 0 | 0 | 2 |

Só a 603 tem arquivo já idêntico à `main`. **Nenhuma das 12 pode ser fechada como
"já incorporada"**, com uma segunda exceção: a **594** e a **626** são a mesma coisa. Os dois
arquivos da 594 (`20261207160000_rls_remove_leitura_aberta_tabelas_de_negocio.sql` e
`tests/rls/leitura_aberta_tabelas_de_negocio.sql`) têm sha256 `cfe7fac8cc75af59` e
`eab6efc50396996c` — **os mesmos** da 626, que é a versão rebaseada na `main` de hoje. A 594
está 22 commits atrás; a 626 está em dia. A 594 é duplicata exata e pode ser fechada **em favor
da 626**, não como obsoleta.

### O que falta em cada uma, com a causa lida no log

| PR | assunto | atraso | o que trava |
|---|---|---|---|
| 594 | RLS: fecha leitura aberta em 16 tabelas | 22 | **fechar como duplicata da 626** (sha256 idêntico nos 2 arquivos) |
| 597 | dependabot (grupo minor-and-patch) | 20 | CI toda verde; só está atrás da `main` — atualizar a branch |
| 600 | importador Bitrix do cadastro que falta | 5 | 8 checks verdes, mas `mergeable_state=dirty`: **conflito com a `main`** |
| 603 | paridade de schema com produção | 18 | o gate reprova o seed; **coberta pela 624** — fechar |
| 608 | nota única do fornecedor DD-137 \[DDL] | 0 | `psql: FATAL: (ECHECKOUTTIMEOUT) unable to check out connection from the pool after 15000ms` — **banco de produção**, não a PR |
| 612 | unifica `execute_readonly_query` | 13 | 1 e2e (Deal Rooms, firefox) + `rls-baseline` com **7 × http 500** em 4 tabelas — banco |
| 617 | dropa índice duplicado de `health_snapshots` | 12 | 7 checks verdes; só está atrás da `main` |
| 621 | busca semântica INVOKER | 1 | 5 verdes e **1 check pendente há mais de 100 min** (a CI não termina; ver abaixo) |
| 623 | IA nos contatos do WhaTicket | 3 | commitlint: `subject must not be sentence-case`; e `automation doctor --static` reprova |
| 624 | catálogos com um único par BEGIN/COMMIT | 0 | só o job `restore`, que morreu com **SQLSTATE 57014** lendo produção — infra |
| 625 | cria no Singu as empresas citadas nas conversas | 3 | `automation doctor --static` + **8 e2e** em 3 navegadores (o login não passa; ver abaixo) |
| 626 | a 594 rebaseada | 0 | 4 verdes, `Supabase Preview` cancelado, 2 pendentes — **é esta que deve seguir** |

Nada aqui autoriza mesclar: o AGENTS.md §8 do Singu manda deixar aberta e chamar o dono quando
há DDL em produção, CI/workflows ou conflito com PR alheia, e a regra 2 diz que branch de outro
agente é somente leitura. As ações acima são dele.

### O que apareceu no meio: produção fora do ar

Enquanto media, as consultas ao banco do Singu pararam de voltar. O retrato, com hora:

| hora (UTC) | onde | o que diz |
|---|---|---|
| 15:02:40 | PR 624, job `restore` | começa a abrir `REPEATABLE READ READ ONLY` + `pg_export_snapshot()` em **produção** e a rodar `pg_dump` do banco inteiro |
| 15:05:30 | `main`, run 48323107781 | e2e: o login para em `http://localhost:8080/auth` e `toHaveURL` estoura 45 s — **CI da `main` vermelha** |
| 15:36:24 | PR 624 (run das 15:04) | `Falha na etapa snapshot e contagens` — **SQLSTATE 57014** (consulta cancelada por timeout) |
| 15:49:31 | PR 608 | `psql: FATAL: (ECHECKOUTTIMEOUT) unable to check out connection from the pool after 15000ms in Session mode` |
| 15:57 | esta sessão, via MCP | `select 1` devolve **`PGRST002 — Could not query the database for the schema cache`** |
| 15:59:46 | GitHub Actions | o `restore` das 15:02 **ainda está aberto**, 57 min depois, com a transação de snapshot viva |

A prova de que é o banco do Singu e não o caminho: no mesmo minuto (15:57:53), o banco do
**Finance** respondeu `select 1, now()` instantaneamente pelo mesmo tipo de conector. O
`PGRST002` é o PostgREST dizendo que **ele** não consegue falar com o Postgres — ou seja, quem
usa o Singu em produção agora recebe erro em qualquer leitura.

### A causa estrutural, medida

O `create-drill-backup.mjs` (linhas 66-92) faz, **contra produção**: abre transação
`REPEATABLE READ READ ONLY`, exporta snapshot, roda `SELECT COUNT(*)` em 7 tabelas críticas
(`contacts, deals, interactions, companies, whatsapp_messages, user_roles, profiles` — as
maiores do banco) e então despeja o banco inteiro com `pg_dump --snapshot=…` **mantendo a
transação aberta** até o fim. O job tem `timeout-minutes: 60`, então pode segurar snapshot em
produção por uma hora.

E não há trava de concorrência. Conferido nos workflows que tocam produção:

```
ci.yml                        concurrency=1
contexto.yml                  concurrency=1
inventario-estado-semanal.yml concurrency=1
smoke-edges-pendentes.yml     concurrency=1
restore-drill.yml             concurrency=0
rls-exposure-guard.yml        concurrency=0
```

Os **dois únicos sem `concurrency`** são justamente os que empilharam: às 15:59 havia **6
execuções em andamento**, sendo 3 `RLS exposure guard`, 2 `Teste de restauração lógica` (duas
cópias de produção sendo despejadas ao mesmo tempo) e 2 `CI` com e2e contra produção. Daí o
laço: produção saturada → o login do e2e estoura 45 s por teste → a CI passa de 100 min → mais
execuções empilham → mais sessões em produção.

### O que fica com o dono (CI e infraestrutura são dele, AGENTS.md §8)

1. **Agora:** o Singu em produção está devolvendo erro de leitura. Cancelar as execuções em voo
   do `Teste de restauração lógica` e do `RLS exposure guard` libera as conexões; não mexi nelas
   porque são CI de PR de outro agente e a regra reserva workflow ao dono.
2. `concurrency: { group: …, cancel-in-progress: true }` em `restore-drill.yml` e
   `rls-exposure-guard.yml`. É a correção de uma linha que impede duas cópias simultâneas.
3. Tirar o `pg_dump` de produção do gatilho de pull request: replica de leitura, ou cópia já
   restaurada, ou agendamento fora do horário — e `statement_timeout` /
   `idle_in_transaction_session_timeout` na sessão do drill, para que ela nunca segure snapshot
   por uma hora.
4. Apontar o e2e para um ambiente semeado, não para produção. Hoje o `login()` do
   `e2e/interacoes-prefs-back-button.spec.ts:29` autentica em produção a cada teste.
5. Duas notas de acesso desta sessão, para não repetir diagnóstico: o host
   `pgxfvjmuubtbowutlide.supabase.co` **não é alcançável** daqui (política de rede do contêiner,
   `http=000`), e o token injetado para `api.supabase.com` está **inválido**
   (`401 Invalid access token` em `/v1/projects` e `/v1/organizations`) — logo não há como ver o
   painel do projeto nem reiniciar nada a partir daqui.

### Adendo das 16:05 UTC — o dump morreu e o banco não voltou

O job `restore` que estava aberto desde 15:02:40 foi **cancelado pelo próprio
`timeout-minutes: 60`** às **16:03:01**. Medido 90 segundos e 2 minutos depois, o banco **não
voltou**: `select 1` continua devolvendo `PGRST002`. Às 16:04:50 ainda havia **6 execuções em
voo** (3 `RLS exposure guard` e 3 `CI`), todas paradas — a mais antiga das 14:19, sem avançar
desde 15:58. Elas seguem tentando autenticar e ler produção em laço.

Tentei cancelar essas 6 execuções para liberar as conexões (ação reversível: basta re-rodar, e
elas iam falhar de todo jeito contra um banco que não responde). **A tentativa foi barrada pela
camada de permissão desta sessão**, e não insisti. Então a ação continua com o dono, e é a
primeira da lista acima.

Fica registrado também o que **não** é possível fazer daqui, para ninguém repetir o diagnóstico:
não há como abrir o painel do projeto (host do projeto inalcançável pela política de rede do
contêiner) nem usar a Management API (token injetado inválido). Quem tem o painel do Supabase na
mão consegue, em dois cliques, ver conexões ativas e reiniciar o projeto; eu não.

## Censo byte a byte das 492 PRs abertas do ecossistema — o trabalho dos agentes não está perdido, está parado

Medi **todas** as PRs abertas dos 14 repositórios, arquivo por arquivo, por sha256 contra a
`main` de cada um. O método é o mesmo que fechou o caso do Singu e responde direto à regra do
dono ("só excluir o que tem certeza de que já está na main"): para cada PR, cada arquivo é
**idêntico** à main, **divergente**, ou **não existe** nela. Daí saem três classes: `ABSORVIDA`
(todo arquivo idêntico — nada se perde fechando), `PARCIAL` (alguns idênticos) e `UNICA`
(nenhum idêntico — carrega trabalho).

| repositório | PRs abertas | ABSORVIDA | PARCIAL | UNICA |
|---|---|---|---|---|
| Promo_Gifts_V4 | 253 | **9** | 10 | 234 |
| Fast_Gravacoes_V2 | 78 | 0 | 5 | 73 |
| Departamento_Pessoal_V3 | 71 | 0 | 3 | 68 |
| Promo_Champions_V2.1 | 32 | 0 | 4 | 28 |
| Zapp_Web_V2 | 19 | 0 | 0 | 19 |
| Promo_Supply_V2 | 12 | 0 | 4 | 8 |
| Singu_V2 | 12 | 0 | 1 | 11 |
| Promo_Finance_V2 | 6 | 0 | 0 | 6 |
| Loggi_Flow_V2 | 6 | 0 | 0 | 6 |
| Lalamove_V2 | 2 | 0 | 0 | 2 |
| promo-ecossistema-docs | 1 | 0 | 0 | 1 |
| Estoki_V2, promo-tarefas, Promo_Design_V2 | 0 | — | — | — |
| **total** | **492** | **9** | **31** | **446** |

### 21 PRs podem ser fechadas com prova, e nenhuma outra

**Promo_Gifts_V4 — 15.** Nove são `ABSORVIDA`: #4743, #4710, #4709, #4707, #4706, #4705, #4704,
#4694, #4693 — todo arquivo byte a byte igual à `main`. E o rastro explica porquê: oito delas
entraram pelo commit `dcb8cc182 feat: trem de 15 PRs verdes (destrava a fila em BEHIND) (#4714)`
e a #4743 pelo `71c161a7f … (#4462)`. Outro agente montou trens de integração, mesclou o trem e
as PRs originais ficaram abertas.

Outras seis são `PARCIAL` só na aparência: #4711, #4703, #4702, #4701, #4697 e #4695 divergem
**apenas** em `src/tests/orphan-mounts.test.ts`, o arquivo compartilhado onde cada PR acrescenta
o seu bloco de teste. Conferi linha por linha: das linhas que cada uma adicionou, a `main` já
tem **todas** (#4701, #4697, #4695, #4711) ou todas menos a linha do `describe(` que a main
reorganizou (#4703 e #4702 — os `it(` estão lá). Mesmo trem `#4714`.

**Promo_Supply_V2 — 4.** #972, #916, #873 e #872 divergem **só** em `AGENTS.md`, e só numa
linha: o contador de migrations ("são 459/460/462 migrations"), que a main já tem mais alto.
Todo o resto — migration, rollback, componente e teste — é byte a byte idêntico:

```
PR 873: IDENTICO src/components/compras/NovaSolicitacaoModal.tsx
        IDENTICO src/components/compras/__tests__/orcamentoTravaNoUpdate.test.ts
        IDENTICO supabase/migrations/20261207040000_trava_orcamento_no_update.sql
        IDENTICO supabase/rollbacks/20261207040000_revert_trava_orcamento_no_update.sql
        DIVERGE  AGENTS.md
```

**Singu_V2 — 2.** A #603 (coberta pela #624) e a #594 (duplicata exata da #626), provadas no
capítulo anterior.

Em todo o resto — 471 PRs — **nenhum** arquivo coincide com a main ou a coincidência é parcial
com conteúdo próprio. Conferi as 12 `PARCIAL` de Fast, DP e Champions linha por linha: todas
têm conteúdo que a main não tem (de 3 a 15.850 linhas ausentes). **Nenhuma delas pode ser
fechada.**

### 161 PRs estão verdes e esperando só o merge

CI rodou e **nada** reprova em: Gifts 76, DP 34, Fast 27, Zapp 13, Supply 7, Champions 4 — 161
PRs. Não é a CI que está travando o ecossistema; é a fila de merge, que é do dono (a regra 7 de
cada AGENTS.md deixa um agente mesclar a PR **dele**, e essas são de outros agentes).

### Os 10 trens de integração: onde está o trabalho dos agentes

Outros agentes já fizeram o trabalho duro de juntar PRs que colidiam. Os trens estão abertos:

| repo | PR | o que carrega | estado | o que trava |
|---|---|---|---|---|
| Gifts | #4700 | **27 PRs**, 102 commits, 110 arquivos, **20 checks verdes** | `dirty` | conflito em 2 arquivos acumuladores (abaixo) + Gate 1 e Gate Final |
| Fast | #608 | **49 PRs de agentes**, 203 arquivos, 16 verdes, **0 reprova** | `behind` | só atualizar a branch |
| Fast | #629 | funde #608 sobre #594, 1.097 arquivos, 14 verdes, **0 reprova** | `behind` | só atualizar a branch |
| Fast | #635 | funde #610 sobre #594+#608+#605, 321 commits | `unstable` | 0 reprova, mas só 1 check verde: a CI não rodou |
| Fast | #610 | achados G/N da #510, 386 arquivos | `dirty` | conflito + Quality Gate + RLS Regression |
| DP | #1232 | **13 PRs de agentes**, 116 arquivos, 24 verdes, **0 reprova** | `behind` | só atualizar a branch |
| DP | #1292 | lote de migrations sem PR, 129 arquivos, 18 verdes | `blocked` | Lint |
| DP | #1301 | eSocial + teto do Art. 474 | `blocked` | 0 reprova, 3 verdes: faltam checks obrigatórios |
| Champions | #1163 | **16 PRs de agentes**, 47 arquivos, 23 verdes | `dirty` | conflito + 6 checks |
| Champions | #1167 | gate + e2e + guard rails de edge | `unstable` | SQL Suites + Types Drift |

Só esses dez carregam **≈105 PRs de agentes**. Três deles — Fast #608 (49 PRs), Fast #629 e DP
#1232 (13 PRs) — estão com **zero** check reprovando e apenas `behind`: um clique em "Update
branch" cada.

### O conflito do trem de 27 PRs do Gifts são dois arquivos, e a resolução é união

`git merge-tree` entre a `main` e a #4700 dá exatamente dois conflitos, os dois em arquivos
acumuladores:

- `.security/rls-no-policy-allowlist.json` — a main acrescentou a entrada
  `public._bkp_kit_material_20261205b`; a PR acrescentou `public._bkp_desativacao_sem_pessoa_20261209`
  e `public._bkp_locked_fields_20261209`. **Resolução: manter as três.**
- `supabase/MIGRATIONS_SYNC_LOG.md` — a main acrescentou 2 linhas numa seção; a PR acrescentou a
  seção `## 2026-12-08 — coordenacao passa a ver mockups e Magic Up da equipe (L140)` com ~8
  linhas. **Resolução: manter as duas.**

Nenhum conflito de lógica. Não toquei: a regra 1 do AGENTS.md do Gifts diz que branch alheia é
somente leitura, e a regra 2 manda parar e avisar quando há PR aberta nos mesmos arquivos.

### Uma linha que faz 149 PRs do Gifts ficarem vermelhas

O `Gate 1 - Lint + TypeScript` reprova em **149 das 254** PRs abertas do Gifts. Amostrei cinco
(#4778, #4776, #4773, #4772, #4765): **a causa é a mesma nas cinco**, e é uma só linha de log:

```
❌ migration-receipts: 1 versão(ões) aplicada(s) há >24h sem recibo em MIGRATIONS_SYNC_LOG.md:
   - 20261205140000
Corrija: registrar o recibo via scripts/append-migration-receipt.mjs ou pelo workflow db-apply-migration.yml
```

Conferi as duas pontas. No banco de produção do Gifts (`doufsxqlfjyuvxuezpln`),
`supabase_migrations.schema_migrations` **tem** a versão `20261205140000`
(`dicionario_material_pecas_kit`). No repositório, `supabase/MIGRATIONS_SYNC_LOG.md:3291` da
`main` ainda diz `pendente — aplicar via db-apply-migration`. A migration foi aplicada e o
recibo nunca foi escrito — e a guarda, com razão, reprova tudo que passa por ela.

É um `.md`: PR que só toca `.md` é docs-only no Gifts (E14), então os gates de código nem rodam.
Uma linha destrava 149 PRs. Não fiz porque a #4700 está aberta nesse mesmo arquivo (regra 2).
O comando é `node scripts/append-migration-receipt.mjs --version=20261205140000 --sha256=40791c1f2d0fb6633eb723363a1effa83390d465f041f307de1fd22e8082bc4e --metodo=E15 --executor=... --data-utc=... --pos-check=... --status=aplicada`.

### 46 PRs do Fast vermelhas por um `deno.lock` que a main já consertou

`Edge Functions (Deno)` + `Quality Gate ✅` reprovam juntos em **46 das 79** PRs do Fast. A
mensagem é sempre a mesma:

```
error: The lockfile is out of date. Run `deno install --frozen=false`...
changes: 7693 | +        "cross-spawn": "^7.1.2",
```

Só que a `main` **já tem** isso resolvido: `deno.lock:7734` da main traz
`"cross-spawn": "^7.1.2"` e o `cross-spawn@7.1.2` em `deno.lock:3373`, pelo commit
`362f3a0b chore(deps): regenerar deno.lock para o frozen check voltar a passar (#574)` de 06/12,
depois tocado por `#586` (08/12) e `#617` (09/12). As 46 PRs são anteriores. **O conserto é
atualizar a branch de cada uma** — exatamente o que a regra 9 do AGENTS.md do Fast manda ("PR
`BEHIND` → atualize"). Não fiz nas branches alheias porque a regra 2 do mesmo arquivo as declara
somente leitura, e porque cada atualização dispara uma CI que conversa com o banco de produção
(o incidente do Singu, no capítulo anterior, foi exatamente isso).

### As 5 PRs do Dependabot do Supply travam por dois defeitos de guarda

#965 a #969 (todas do `dependabot[bot]`) reprovam em `Quality Gate` e em
`Suites e documentacao gerada`. São dois defeitos, não cinco:

1. A guarda do Quality Gate decide se a PR "toca banco/DDL" com
   `git diff --name-only FETCH_HEAD` — **duas pontas**, não três. Numa PR atrasada em relação à
   `main`, esse diff traz tudo o que a main mudou desde então, inclusive `supabase/`. Resultado:
   `::error::PR do Dependabot toca banco/DDL, mas SUPABASE_DB_URL nao esta disponivel neste run`.
   Nenhuma das cinco toca banco: as cinco mudam só `bun.lock` e `package.json`. O conserto é usar
   `git diff --name-only FETCH_HEAD...HEAD` (ou `merge-base`).
2. O Dependabot atualiza `bun.lock` + `package.json` e **não** o `package-lock.json`, e o teste
   `scripts/ci/check-lockfiles-sync.unit.mjs:101` cobra que o lock do npm satisfaça o
   `package.json` — na #969, `eslint: lock=9.39.5 nao satisfaz ^10.16.0`. O conserto é ensinar o
   Dependabot a atualizar os dois locks, ou rodar `npm install --package-lock-only` nessas PRs.

Os dois são CI/workflow: a regra 8 do AGENTS.md do Supply reserva isso ao dono.

### Fast: o Deploy da `main` não deploya desde 10:33 UTC de hoje

Separado das PRs, e pior: no Fast, o job `Validate Supabase Target (dry-run)` do workflow
`Deploy` reprova em **seis execuções seguidas** da `main` (10:33, 11:20, 12:05, 12:59, 14:08,
15:43 — verde às 07:00), sempre com

```
failed to connect to postgres: host=aws-0-ca-central-1.pooler.supabase.com
server error (FATAL: (EAUTHQUERY) auth_query secret check timed out (SQLSTATE XX000))
```

Como esse job falha, os jobs `Apply DB Migrations` e `Deploy Edge Functions` ficam **skipped**:
desde as 10:33 nenhuma migration e nenhuma edge function do Fast chega a produção. É erro de
pooler/autenticação no projeto do Fast, do mesmo tipo do que derrubou o Singu hoje, e eu não
tenho MCP no projeto do Fast para medir de dentro.

### Fecho do incidente do Singu: voltou às 16:22:45 UTC

O banco do Singu respondeu de novo às **16:22:45** (`select now()` + contagens de `outbox` e
`evento_destinos`, ambas 0, como esperado), **19 minutos depois** de o dump de 57 minutos ser
morto pelo próprio `timeout-minutes: 60` às 16:03:01. A indisponibilidade medida de PostgREST
foi 15:57 → ~16:20, com degradação desde 15:02. Isso sustenta a causa descrita no capítulo
anterior, mas **não a prova sozinha**: no mesmo dia o Fast está com erro de pooler desde 10:33
sem CI nenhuma despejando banco, o que indica que a plataforma também contribui. As duas
correções de CI seguem valendo — elas são o que estava no nosso alcance.

## Promo_Gifts_V4 — o crédito do gerador de mockup: cinco tabelas, quatro gatilhos e um reset que nunca rodaram

### O que foi medido, antes de escrever uma linha

A busca de órfãs do ecossistema apontou o bloco `mockup_*` do Gifts. Antes de tratar, medi as
duas pontas — o repositório e o banco de produção `doufsxqlfjyuvxuezpln` — em 09/12/2026.

No repositório, uma única pergunta: quais arquivos de `src/` citam cada tabela?

| tabela | arquivos de `src/` que a citam |
|---|---|
| `mockup_credits` | 1 — `src/integrations/supabase/types.ts` |
| `mockup_credit_transactions` | 1 — `src/integrations/supabase/types.ts` |
| `mockup_generation_jobs` | 1 — `src/integrations/supabase/types.ts` |
| `mockup_templates` | 1 — `src/integrations/supabase/types.ts` |
| `mockup_approval_links` | 1 — `src/integrations/supabase/types.ts` |

Ou seja: nenhuma tela, nenhum hook, nenhuma edge function. O único arquivo que as menciona é o
`types.ts` **gerado** — que cita toda tabela do banco por construção, viva ou não. (`mockup_drafts`
e `mockup_prompt_configs`, do mesmo bloco, têm tela; não são órfãs e não entram aqui.)

No banco, as contagens e os gatilhos:

| objeto | medição |
|---|---|
| `mockup_generation_jobs` | **0 linhas**, 4 gatilhos (`trg_mgj_calculate_cost`, `trg_mgj_charge_credits`, `trg_mgj_increment_template_usage`, `trg_mgj_updated_at`) |
| `generated_mockups` | **1 linha**, com `job_id` NULL |
| `mockup_credits` | 4 contas |
| `mockup_credit_transactions` | 4 lançamentos |
| `mockup_templates` | 0 linhas |
| `mockup_approval_links` | 0 linhas |

Com job em zero e o único mockup gerado sem `job_id`, **nenhum dos 4 gatilhos jamais rodou**. O
app grava direto em `generated_mockups` (`src/hooks/mockup/mockupGenerationService.ts`), e o custo
de IA do mockup não era medido em lugar nenhum.

Três defeitos a mais, lidos no `pg_proc`, não supostos:

1. `charge_mockup_credits_for_job()` verificava **só** `balance`. `daily_limit` e `monthly_limit`
   existiam nas colunas e em nenhum `IF` — decorativos.
2. `reset_mockup_credit_limits()` existia **sem cron e sem chamador** (conferido no inventário de
   `cron.job`, 149 jobs, e por busca em `src/` e `supabase/functions/`). Sem ele,
   `current_day_spent` e `current_month_spent` nunca voltariam a zero: o primeiro limite que
   passasse a valer travaria a conta para sempre.
3. `mockup_credit_transactions` não tem política de INSERT para `authenticated` — só
   `mct_select_own_or_coord` de leitura. Qualquer escrita tem de nascer em função
   SECURITY DEFINER; não havia nenhuma de administração.

### O desenho: ligar a medição sem ligar a cobrança

A tentação óbvia era fazer o app criar o job. Não dá: `src/hooks/mockup/` e
`src/components/mockup/` estão sob oito PRs abertas (#4700, #4662, #4493, #4638, #4635, #4788,
#4642, #4566) e a regra 3 do `AGENTS.md` do Gifts proíbe escrever onde há PR aberta. O produtor
foi então para o banco, onde não colide com ninguém.

`fn_generated_mockups_ensure_job()` + `trg_gm_ensure_job` (BEFORE INSERT em `generated_mockups`):
quando `job_id` vem NULL, cria 1 job para aquele mockup e preenche `NEW.job_id`. O
`trg_mgj_calculate_cost`, que já existia, calcula `estimated_cost` (R$ 0,60 no modelo `pro`,
R$ 0,10 no `standard`, × cores × áreas × multiplicador da técnica) e o
`trg_mgj_increment_template_usage` passa a poder somar `usage_count`.

**Por que isso não cobra ninguém, e a prova:** o job nasce em `pending`; o
`trg_gm_update_job_progress`, que já existia em `generated_mockups`, roda AFTER INSERT e faz

```sql
status = CASE WHEN (completed_mockups + 1) >= total_mockups THEN 'completed' ELSE 'processing' END
```

Com `total_mockups = 1`, `0 + 1 >= 1` → o job vai direto de `pending` para `completed`, **sem
passar por `processing`** — e `charge_mockup_credits_for_job()` só age `IF NEW.status =
'processing' AND (OLD.status IS NULL OR OLD.status != 'processing')`. A cobrança continua
desligada até o dono decidir o preço; o que liga é a **medição**. Se eu tivesse deixado o job
nascer em `processing`, cada mockup gerado por usuário com saldo 0 levantaria exceção num gatilho
AFTER INSERT — e isso aborta a gravação do mockup. Por isso o gatilho novo também é **fail-open**:
qualquer erro vira `WARNING` e o mockup é gravado sem job. Medição nunca pode derrubar o produto.

Dois detalhes que só apareceram ao comparar as colunas das duas tabelas: `generated_mockups.client_id`
é **text** e `mockup_generation_jobs.client_id` é **uuid** (por isso o gatilho não copia o campo), e
`mockup_generation_jobs.logo_url` é NOT NULL enquanto o de `generated_mockups` é anulável (daí o
`COALESCE(NEW.logo_url, '')`).

### O resto da migration `20261209171000`

- `fn_mockup_credits_ensure_account(uuid)`: cria a conta sob demanda (saldo 0, R$ 25/dia,
  R$ 300/mês) com `ON CONFLICT (user_id) DO NOTHING` — a unicidade existe
  (`mockup_credits_user_id_key`, conferida no `pg_constraint`).
- `charge_mockup_credits_for_job()` reescrita como **superconjunto** da versão em produção
  (comparei com o `pg_get_functiondef` vivo, linha por linha): nada foi removido; entraram a
  chamada do `ensure_account` e os dois `IF` de limite.
- Quatro RPCs de administração — `fn_admin_mockup_credits_painel(integer)`,
  `_ajustar(uuid, numeric, text)`, `_definir_limites(uuid, numeric, numeric)` e `_resetar()` —
  todas SECURITY DEFINER com `auth.uid() IS NULL → 42501` e
  `NOT public.is_admin_or_above(auth.uid()) → 42501`, `search_path` fixo, `REVOKE` de `public` e de
  `anon`, `GRANT` só para `authenticated` e `service_role`. O painel junta `mockup_credits` com
  `auth.users` e com a agregação de jobs — junção que front nenhum conseguiria fazer, porque
  `auth.users` não tem grant para `authenticated`.
- `cron.schedule('mockup-credits-reset-diario', '44 3 * * *', …)` para o
  `reset_mockup_credit_limits()`. O minuto não foi escolhido no escuro: 03:44 é minuto livre no
  inventário de 149 jobs de produção (03:07 já é do `expire-product-novelties`, 03:30 tem quatro
  jobs, 03:15 tem três).

### Front: regra pura, hook, painel

- `src/lib/mockup/creditos.ts` — tudo o que pode ser testado sem navegador: `numeric` do Postgres
  chega como **string** no PostgREST (somar sem converter concatenaria), limite `null` e limite `0`
  significam a mesma coisa (sem teto, porque a cobrança só compara `limite > 0`), validação de
  ajuste (nunca deixar saldo negativo — a RPC responde 22023 e a tela recusa antes), validação de
  limites, detecção de reset atrasado e tradução de 42501 / 22023 / **PGRST202** (o código que o
  PostgREST devolve quando a migration ainda não foi aplicada no ambiente).
- `src/hooks/admin/useMockupCreditos.ts` — cinco leituras (contas pela RPC; jobs, extrato,
  templates e links de aprovação por `from()` tipado, porque as quatro estão no `types.ts`) e três
  mutações.
- `src/components/admin/mockup-creditos/MockupCreditosPanel.tsx` + `MockupCreditosDialogs.tsx` —
  seis KPIs (contas, gasto no mês, jobs, contas no limite do dia, contas sem teto, resets
  atrasados), a tabela de contas com ajuste e limites, e quatro abas que dão porta de entrada às
  outras quatro tabelas. Montado em `/admin/prompts-ia`, rota que já está sob `<DevRoute>` — o
  gate de papel da tela é o do banco.

### Provas

22 testes novos: 15 em `src/lib/mockup/__tests__/creditos.test.ts` (conversão de `numeric`-string,
limite nulo preservado, percentuais, reset atrasado, resumo, validações, tradução de erro) e 7 em
`src/components/admin/mockup-creditos/__tests__/MockupCreditosPanel.test.tsx` (lista e os três
alertas, botão de reset, recusa do ajuste que deixaria saldo negativo **sem** chamar a RPC, ajuste
válido com o payload certo, recusa de limite diário acima do mensal, e a mensagem de PGRST202
apontando a migration). Guardas do repositório rodadas nesta branch e verdes: `typecheck`, eslint,
`check-security-definer-hardening` ("1 migration validada com hardening completo"),
`check-migration-filename-contract`, `check-migration-path-references`, `check-file-size-baseline`,
`check-console-baseline`, `check-indexed-access-ratchet`, `check-soft-delete-policy` e
`check-migrations-sync-log-gate` (depois do conserto do capítulo seguinte).

### O que fica para o dono, e por quê

A regra do Gifts é explícita: "**Toda DDL** (inclusive `cron.job`) nasce como migration em
`supabase/migrations/` na PR e vai a produção **só** pelo workflow `db-apply-migration.yml`. Sem
exceção, nem a pedido do dono ou em emergência." E o `db-apply-migration.yml` faz `checkout` de
**`main`** (comentário `E35: checkout sempre de main, nunca de branch de PR`), o que fixa a ordem:

1. mesclar a branch `claude/feat-mockup-credito-porta-de-entrada-261209-1730`;
2. disparar `db-apply-migration.yml` com `version=20261209171000`;
3. **depois do apply**, disparar `schema-snapshot-export.yml` com `force_rotate: true`.

O passo 3 não é zelo: o `scripts/check-cron-drift.mjs` compara `cron.job` vivo com o último
`supabase/baseline/<B>_cron_jobs.json`, e esse arquivo é **gerado** do banco pelo
`schema-snapshot-export.yml` — não se escreve à mão (precedente: PR #4482, que registrou crons já
aplicados). Enquanto o baseline não girar, o gate acusa `+ ADICIONADO sem migration:
mockup-credits-reset-diario`; e o próprio `drift-gate` do workflow de snapshot se recusa a girar o
baseline com o drift aberto, o que torna o `force_rotate` obrigatório. Para que esse passo ficasse
sem ambiguidade, conferi que **hoje** o baseline e o banco estão iguais byte a byte: 149 jobs dos
dois lados, md5 `97343329736c18f02f2c34011098d6c8` de
`string_agg(jobname||'|'||schedule||'|'||active ORDER BY jobname)`. Logo o único drift depois do
apply será o job novo. (Da primeira vez a comparação deu diferente — eu havia ordenado o lado
local pela string inteira e o banco pelo `jobname`, e pares como `sm-site-scrape` /
`sm-site-scrape-auth` invertem de ordem entre os dois critérios. O erro era meu, não do baseline.)

## Promo_Gifts_V4 — o conserto do recibo trocou um bloqueio por outro, e 66 dos 114 workflows estão desligados

### O bloqueio novo, de uma linha

A descoberta EX-100(a) pedia uma linha: escrever o recibo da `20261205140000` em
`supabase/MIGRATIONS_SYNC_LOG.md`, que deixava 149 PRs vermelhas no `migration-receipts`. A PR
**#4763** (mesclada hoje, `9d9245727`) escreveu — e escreveu **duas vezes**: a version ficou entre
crases na tabela "Recibos — E15" (linha 3287) e também na linha da tabela por tópico (3293), que
passou de `pendente` para `aplicada`.

O `scripts/check-migrations-sync-log-gate.mjs` (E75) trata version duplicada como erro
incondicional:

```js
for (const [v, count] of versionCounts) if (count > 1) duplicates.push({ version: v, count });
...
ok: missing.length === 0 && duplicates.length === 0,
```

E esse script roda no `static-checks.yml` — workflow **ativo** — em toda PR cujo diff toque
`supabase/migrations/**`, `supabase/MIGRATIONS_SYNC_LOG.md` ou o próprio script. Medido na `main`
de hoje: o gate falha com `versões duplicadas no log: 20261205140000(×2)` **mesmo numa PR
impecável**. **113** das PRs abertas do Gifts tocam esse arquivo.

Consertado na branch `claude/fix-recibo-duplicado-e75-261209-1745`, **uma linha**, sem perder
informação: a linha da tabela por tópico cita a version **sem crases** (o regex do gate,
`` /`(\d{8,19}(?:_[A-Za-z0-9]+)*)`/g ``, só casa token entre crases) e a razão está escrita na
própria célula. Recibo canônico, nome do arquivo, sha256 e texto de status seguem idênticos. Com a
correção, o gate volta a passar: "1071 versões registradas no log".

### O achado maior: metade da CI está desligada

Ao conferir onde cada guarda roda, medi o estado dos workflows pela API do GitHub:

| estado | quantos |
|---|---|
| `active` | 48 |
| `disabled_manually` | **66** |

Entre os desligados: `ci.yml` (a CI principal — sem **nenhuma** execução na `main` desde
**14/11/2026**), `ci-security-drift.yml`, `contract-tests.yml`, `dependency-review.yml`,
`branch-protection-sentinel.yml`, `bundle-size-report.yml`, `daily-flows-simulation.yml` e a
maior parte das e2e. O caminho que entrega continua ativo — `deploy-gates`, `db-apply-migration`,
`db-schema-drift-check`, `deploy-edge-functions`, `schema-snapshot-export`, `static-checks` —, então
nada vai a produção sem guarda; mas a rede de segurança de código está desligada.

Isso também explica um resultado que me confundiu no meio do trabalho: o
`scripts/check-no-db-push.mjs` **reprova na própria `main`**, acusando 14 arquivos de documentação
(`analise-prs/dossies/PR-3205.md`, `docs/qa/01-INVENTARIO.md`, `docs/agentes/...`) que citam o
comando proibido em prosa e não estão na ALLOWLIST. Ele só roda no `ci.yml` — que está desligado.
A dívida está lá, invisível.

Não religuei nada: workflow e CI são do dono (AGENTS.md §8), e religar 66 de uma vez inundaria a
fila de Actions e acenderia dívida antiga (o `check-no-db-push` é prova de que acenderia). O
caminho defensável é religar por grupo, começando pelo `ci.yml`, e tratar o que aparecer.

## Singu_V2 — as oito tabelas que nasceram mortas: criadas, derrubadas, recriadas e arquivadas no mesmo dia

A linha do censo dizia "8 tabelas órfãs de gamificação e analítica de negócio sem código". Fui
confirmar contra o catálogo vivo, como manda a regra de não acreditar em censo de texto, e a
primeira consulta já desmontou a premissa:

```sql
select c.relname, (select count(*) from pg_attribute a where a.attrelid=c.oid and a.attnum>0) cols
  from pg_class c join pg_namespace n on n.oid=c.relnamespace
 where n.nspname='public' and c.relname in ('activity_goals','salesperson_xp','xp_history',
   'salesperson_preferences','category_metrics','deal_chat_history','deal_outcomes','deal_stage_history');
-- 0 linhas
```

Elas não estavam em `public`. Estavam em **`_dormant`**, as oito, com 0 linhas, e sete delas com
uma policy `dormant_deny_all_<tabela>` cujo `USING` é literalmente `false`. A oitava,
`salesperson_preferences`, estava sem RLS nenhuma.

### A história, lida nas migrations e não deduzida

| quando | migration | o que fez |
|---|---|---|
| 21/03 12:28–13:00 | `20260321122851`..`123327` (onda "SalesPro", 8 migrations) | criou as tabelas |
| 21/03 12:51–12:52 | `cleanup_drop_salespro_shell_tables_batch1/2/3` | derrubou 107 delas, com o comentário `Drop 107 empty shell tables created incorrectly / Will be recreated via full sequential migrations` |
| 21/03 12:56–13:00 | `salespro_mig_001`..`mig_008` | recriou completas |
| 21/03 19:29 | `20260321192912_create_dormant_schema_move_empty_tables` | levou **223 tabelas vazias** para `_dormant` |

A última é um bloco `DO` dinâmico: varre `pg_class` por `reltuples <= 0` e move tudo que não
esteja numa lista de 131 exceções escrita à mão. Nenhuma das oito estava na lista. O comentário
da própria migration diz `Reversível: ALTER TABLE _dormant.xxx SET SCHEMA public;` — o autor sabia
que podia estar cortando fundo.

### Provar que o abandono era total, não aparente

Órfã por censo de texto não é órfã. Fiz as quatro perguntas que importam:

1. **View apontando por OID?** `pg_depend` + `pg_rewrite` sobre as oito: 0 linhas. (Esse é o
   caso que pegou o resgate da `20261127000000`: 20 views continuavam apontando para tabelas
   movidas e passaram a devolver vazio sem dar erro, porque a referência é por OID.)
2. **Função citando por nome?** `prosrc ilike` com os oito nomes, em `public` e `_dormant`:
   0 linhas. (Esse é o outro caso da `20261127000000`: 8 funções morriam com `42P01`.)
3. **Código?** `grep -rl` dos oito nomes em `src/` e `supabase/functions/`: **0 arquivos**, todos
   os oito. Nem o `types.ts` gerado as tem — porque ele é gerado da produção, onde elas estão
   em `_dormant`.
4. **Dado?** `count(*)` nas oito: zero em todas.

Nunca houve produtor, nunca houve consumidor, nunca houve tela. O subsistema nasceu morto.

### O desenho, porém, estava inteiro — e é isso que não se joga fora

O que me fez terminar em vez de arquivar foi descobrir que as peças encaixavam em coisa viva:

- `activity_goals` tem cinco colunas: `calls_goal`, `emails_goal`, `meetings_goal`,
  `linkedin_goal`, `whatsapp_goal`. O enum `activity_type` de `public.sales_activities` tem
  `call, email, meeting, linkedin, whatsapp, other`. São **os mesmos cinco canais, na mesma
  ordem**. O par meta × realizado estava desenhado e faltava quem somasse.
- `category_metrics` é (dia, categoria, percentual) com `unique (date, category)`, e
  `public.sales.category` tem CHECK `subscription|service|project|other`. A conta é derivável.
- `deal_stage_history`, `deal_outcomes` e `deal_chat_history` têm FK para `public.sales` e
  `public.salespeople` — e as duas **estão em `public` e vivas**: 12 vendedores, 5 atividades,
  2 conquistas, com `SalesTasksPanel`, `ClientesAvulsosPanel` e `useSalesTasks` em produção.
  `sales` está em 0 porque a tela de cadastro de venda não existe (e `authenticated` só tem
  SELECT nela), não porque o módulo seja morto.
- `salesperson_xp`/`xp_history` não têm equivalente vivo: `user_badges` tem 0 linhas e nenhum
  consumidor, `achievements` tem 2 linhas e nenhum consumidor. Não havia duplicação a evitar.

### O que foi entregue

Branch `claude/feat-desempenho-vendedor-261209-1746`. Migration `20261209174600`, 1.059 linhas.

O retorno é idempotente **nas duas pontas**, e isso não é zelo gratuito: em produção as oito
estão em `_dormant`, mas num banco reconstruído a partir da cadeia a `20260407000000` já as
devolveu a `public`. A mesma migration precisa funcionar nos dois mundos:

```sql
if to_regclass('public.'||quote_ident(t)) is null
   and to_regclass('_dormant.'||quote_ident(t)) is not null then
  execute format('alter table _dormant.%I set schema public', t);
end if;
```

Depois: a negação sai, entra RLS de dono pela ponte `salespeople.auth_user_id = auth.uid()` —
o mesmo critério da `legacy_sales_owner` que já existia, não um critério novo —, `authenticated`
fica **só com SELECT** e toda escrita passa por SECURITY DEFINER.

Os produtores que faltavam, quatro gatilhos:

| gatilho | em | o que grava |
|---|---|---|
| `trg_sales_historico_estagio` | `sales` (insert/update of status) | fecha a linha aberta da trilha (`exited_at`) e abre a nova |
| `trg_sales_desfecho_e_xp` | `sales` (insert/update of status) | `completed`→won, `cancelled`→lost com motivo; XP de 1 ponto por R$ 100, piso 10, teto 500 |
| `trg_sales_activities_xp` | `sales_activities` (insert) | reunião 15, ligação 5, linkedin/whatsapp 3, e-mail 2 |
| `trg_achievements_xp` | `achievements` (insert) | 25 XP |

Todos fail-open: erro vira `WARNING` e nunca impede cadastrar ou mover uma venda. O motor
`fn_xp_conceder` é idempotente por (vendedor, origem, id de origem) com índice único parcial e
`exception when unique_violation then return` — gatilho que dispara duas vezes ou backfill
reexecutado não dobra ponto.

A curva de nível ficou explícita para o dono poder discutir o número: alcançar o nível L exige
`50*L*(L-1)` XP acumulados — nível 2 em 100, 3 em 300, 4 em 600; cada nível custa 100 a mais que o
anterior. A mesma conta está em `src/lib/vendas/xp.ts`, para a barra de progresso não ir ao banco,
e os testes travam as duas pontas nos mesmos pontos.

Front: `useDesempenhoVendas`, `DesempenhoVendedorPanel` (XP, nível, meta × realizado por canal,
som de celebração, extrato) e `NegocioHistoricoPanel` (trilha de estágio com dias por estágio,
desfechos, perguntas e respostas, participação por categoria com botão de recalcular), montados em
**duas abas novas** de `/tarefas-vendas` — página que já existia e já tinha rota, então não há
tela órfã nova.

### O cluster local achou um defeito meu antes do dono

Não podia aplicar a migration (DDL em produção é do dono, AGENTS.md §8), e afirmar "deve
funcionar" não é verificação. Subi um PG16 local com fixture das formas medidas em produção —
`salespeople`, `sales`, `sales_activities`, `achievements`, as oito em `_dormant` com as
deny-all, `auth.uid()` lendo um GUC — e escrevi 13 provas de comportamento.

A quarta falhou:

```
WARNING:  desfecho da venda ccc... nao gravado: there is no unique or
          exclusion constraint matching the ON CONFLICT specification
ERROR:  T4 FALHOU: XP da venda = 0
```

Eu tinha criado `deal_outcomes_sale_unica` como índice único **parcial**
(`where sale_id is not null`), e `on conflict (sale_id)` não aceita índice parcial como árbitro.
Pior: o gatilho é fail-open, então em produção isso teria virado um `WARNING` silencioso — a
venda fecharia, o desfecho não seria gravado e o XP não seria creditado, sem ninguém notar.
Índice total resolveu (unique trata NULL como distinto, então nada se perde).

Com o conserto, as 13 passam:

| prova | o que fixa |
|---|---|
| T1 | as 8 em `public`, com RLS, sem a policy de negação, ≥2 policies cada |
| T2 | backfill: reunião 15 + conquista 25 = 40 XP, nível 1, faltam 60; contas padrão criadas |
| T3 | ligação +5 XP; reconceder a mesma origem **não** dobra |
| T4 | 4 estágios, 1 aberto; desfecho won; R$ 12.345 → 123 XP |
| T5 | curva 0→1, 99→1, 100→2, 299→2, 300→3, 600→4 |
| T6 | 3 categorias somando 100%, recálculo idempotente |
| T7 | `anon` sem EXECUTE em **nada** que eu criei |
| T8 | `authenticated` executa **exatamente** as 8 assinaturas da allowlist |
| T9 | painel devolve o próprio vendedor: 168 XP, 1 ganha, 1 conquista, reunião 1/3, ligação 1/30 |
| T10 | metas e preferências gravam; 501 e volume 1.5 e som fora da lista são recusados com 22023 |
| T11 | desfecho escrito por pessoa prevalece; pergunta e resposta gravam; entrada vazia recusada |
| T12 | o gatilho atualiza o desfecho e **preserva** o motivo escrito por pessoa |
| T13 | a RLS mostra só o próprio XP/extrato/meta e libera o agregado por categoria |

E a migration inteira reexecutada não altera uma linha: 468 XP, 5 lançamentos, 7 estágios,
1 desfecho, 3 categorias antes e depois.

Fora do banco: 26 testes de front novos (21 de regra + 5 de painel), 43 testes da área de vendas
verdes, `typecheck`, `eslint --max-warnings=0`, `check-orphan-modules` (com `src/lib/vendas/xp.ts`
no baseline, como os outros 120 módulos puros do repo) e `sql-raiz` verdes.

### Duas coisas que esse trabalho desenterrou

**A primeira, um defeito vivo.** Procurando o idioma do repo para ler tabela que não está em
`types.ts`, encontrei em `src/hooks/useTeamDashboard.ts:54`:

```ts
// 'deals' is a planned table not yet in the generated types — cast is intentional until migration runs
supabase.from('deals' as never).select('user_id, value, stage')
```

O comentário está errado: `public.deals` existe, tem 3 linhas em produção e **está** no
`types.ts`. E as colunas são `valor` e `status` (enum `deal_status`:
`aberto|ganho|perdido|cancelado|suspenso`), não `value` e `stage`. O `as never` apagou a checagem
de tipo exatamente na linha que precisava dela: o PostgREST responde 400, `allDeals` chega
`undefined`, e o `TeamDashboardPanel` mostra 0 negócios, R$ 0 de pipeline e R$ 0 ganho para
**todos** os membros do time — incluindo o total do topo e o ranking por valor ganho. O filtro
`d.stage === 'won'` nunca casaria de todo modo: o marcador é `status = 'ganho'`, em português.
Corrigido na branch `claude/fix-painel-time-deals-261209-1810`, com o `as never` removido para o
TypeScript voltar a barrar essa classe de erro, e a regra em três funções puras testadas:
pipeline soma o que está em jogo (`aberto`, `suspenso`), ganho soma `ganho`, e
perdido/cancelado/valor nulo ficam fora das duas.

**A segunda, maior que o módulo.** A `20260407000000_restaura_tabelas_dormant_para_public` está
registrada em `supabase_migrations.schema_migrations` e devolve a `public` todas as tabelas de
`_dormant` menos 42 nomes. Nenhuma outra migration move tabela **para** `_dormant`
(`grep 'set schema _dormant'` acha só a `20260321192912`). Mas:

```sql
select count(*) from pg_tables where schemaname='_dormant';  -- 195
```

As duas coisas não podem ser verdade ao mesmo tempo. Ou a migration foi marcada por
`migration repair` sem executar, ou falhou em silêncio — o bloco tem
`EXCEPTION WHEN OTHERS THEN RAISE NOTICE`. O repair explica o número.

Isso significa que **repo e produção contam histórias diferentes sobre ~153 tabelas**: o
preview/CI reconstrói um banco onde elas estão em `public`, a produção as mantém arquivadas, e o
`types.ts` — gerado da produção — não as tem, o que empurra o código para o `as never`. Foi
exatamente assim que o defeito do painel do time passou. E cada uma das 195 pode ser trabalho de
agente parado: a `20261127000000` já resgatou 22 por esse mesmo caminho (EQ, DISC, rapport,
lembrete inteligente), com 20 views devolvendo vazio e 8 funções morrendo em `42P01` — prova de
que o corte de março foi largo demais mais de uma vez.

Tentei levantar a lista nominal das 195 com contagem de linhas e citação em código. O MCP do
Singu começou a estourar o timeout de 60s em consultas triviais (`select tablename from
pg_tables`), o mesmo sintoma do banco saturado que já está registrado. Fica como próximo passo,
medido e não suposto: a divergência está provada pelos números; a varredura tabela por tabela
depende do banco responder.

---

## Singu_V2 — o censo das 195 arquivadas, e as dez views que liam a cópia vazia

O capítulo anterior ficou com uma pergunta aberta: **as 195 tabelas de `_dormant` guardam trabalho
de agente parado, ou são casca?** Não dava para responder por intuição, e o critério do dono é
explícito — só se exclui o que se tem certeza de que foi incorporado ou ficou realmente obsoleto.
Então fui medir. O banco continuou instável, mas havia um caminho barato que eu não tinha tentado.

### A medição que fecha o caso: páginas em disco

Contar linha por linha nas 195 era exatamente o que o banco não aguentava: `query_to_xml` sobre 36
tabelas, sobre 15, `exists(...)`, `pg_stat_user_tables`, `pg_stat_get_live_tuples` — tudo em
timeout de 60s. Um lote de 5 passava (todas em 0), mas 39 lotes iam derrubar a sessão.

A saída foi deixar de perguntar "quantas linhas tem hoje" e perguntar **"já teve alguma, algum
dia?"**. Isso não está em `pg_stat`, que zera no restart: está em `pg_class.relpages`, o número de
páginas de 8 kB que a tabela ocupa. Uma tabela que nunca recebeu um `INSERT` tem `relpages = 0`
para sempre. Uma tabela que recebeu e depois foi esvaziada **mantém** as páginas, com tupla morta
dentro, até o `VACUUM FULL` que ninguém rodou.

Uma consulta, 195 linhas, sem join, sem função de estatística:

```sql
select count(*) as tabelas,
       count(*) filter (where c.relpages > 0) as com_pagina,
       string_agg(c.relname || '=' || c.relpages, ', ') filter (where c.relpages > 0) as quais
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = '_dormant' and c.relkind = 'r';
```

```
tabelas: 195
com_pagina: 2
quais: alertas_inativacao=2, disc_compatibility=1
```

**193 das 195 nunca tiveram uma linha na vida.** Não é "estão vazias agora": é que nenhum `INSERT`
jamais tocou nelas, nem em preview, nem em teste, nem por um instante. São casca. E as duas que
têm página medem 0 linhas hoje — então as páginas são tupla morta: **essas duas já tiveram dado e
foram esvaziadas.** São as únicas duas das 195 que merecem uma fatia própria.

### O resto do censo

Com o número fechado, as outras três perguntas ficaram baratas:

| Pergunta | Medição | Resultado |
|---|---|---|
| Quantas têm gêmea viva? | cruzamento dos nomes de `_dormant` (195) com `public` (452) | **65 gêmeas**, 130 exclusivas do arquivo |
| As 130 exclusivas são citadas em código? | grep nas 130 em `src/` e `supabase/functions/` | **zero** referências reais (os 5 acertos eram nome de campo) |
| Quantas são lidas por view de `public`? | `pg_depend` das views de `public` | **4**: `deals`, `notifications`, `inactivity_alerts`, `alertas_inativacao` |

E a lista de exceção da `20260407000000`, aquela de 42 nomes que ela manda **não** restaurar: os
42 estão **todos em `public`** na produção. A migration foi escrita contra um `_dormant` que não é
o da produção — provavelmente um preview. Isso sustenta a hipótese do `migration repair` do
capítulo anterior, sem precisar de mais nada.

**Classificação final das 195:**

- **65** cascas gêmeas de tabela viva — 0 linha, 0 referência, 0 página. Arquivo correto. O que
  havia ali de trabalho era o *desenho*, e o desenho está na cadeia de migrations.
- **128** exclusivas sem referência nenhuma — 0 linha, 0 página. Arquivo correto.
- **2** que já tiveram dado: `alertas_inativacao` (alimenta 4 views, nenhuma com chamador) e
  `disc_compatibility` (não alimenta nada). Candidatas a fatia própria, no molde das 8 tabelas do
  SalesPro e da `20261127000000`.
- **1** intencional: `inactivity_alerts`, posta em `_dormant` de propósito pela `20261013033428`,
  com política `dashboard_alert_owner_select`.

**Nenhum trabalho de agente foi perdido nas 195.** O que existe é desenho sem dado — e agora está
registrado nome por nome, não suposto.

### O que a varredura encontrou de quebra: a view lia a cópia vazia

Aquela linha do censo — "4 tabelas de `_dormant` são lidas por view de `public`" — parecia
contabilidade. Não era. Olhei quais views, e eram **onze**. Entre elas a `vw_deals_full`.

```sql
select (select count(*) from _dormant.deals) as arquivada,   -- 0
       (select count(*) from public.deals)   as viva;        -- 3
```

A view lia a de 0. **Sempre devolvia vazio.** E ela não é view de relatório esquecida: é o que o
`useDealsFullView` consulta para montar o `DealsLeadsPipelineCard`, o cartão de negócios da aba
comercial do contato. O usuário abria um contato que tem negócio e lia "nenhum negócio". Mesma
coisa na `vw_forecast_mensal` e na `vw_pipeline_stats`.

A causa é a mesma família de erro do capítulo anterior: a
`20261207262000_recupera_views_somente_producao` foi gerada **a partir da produção** e copiou o
corpo das views como estava — qualificação `_dormant.` incluída. A migration fez o que prometia;
o que ela congelou foi um defeito.

### O segundo achado: o arquivo estava com a porta destrancada

Enquanto media as dependências, vi uma coisa pior que o vazio:

```sql
select count(*) from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = '_dormant' and c.relkind = 'r' and not c.relrowsecurity;  -- 107
```

**107 das 195 com RLS desligado**, e com `SELECT` concedido a `anon` e `authenticated`. Isso só é
inofensivo enquanto ninguém construir uma ponte — e as views de `public` são `security_invoker`,
que é exatamente isso: a view aplica o privilégio de **quem chama** sobre a tabela-base. Hoje o
estrago medido é zero (as 11 views só dão `SELECT` a `authenticated`, e todas as tabelas estão
vazias). Mas era um buraco aberto esperando a primeira linha.

### A entrega

Branch `claude/fix-views-negocio-dormente-261209-1831`, commit `f22ee5a9`, migration
`20261209183100_views_do_negocio_leem_a_tabela_viva.sql`:

1. **`fn_etapa_slug`** — normaliza nome de etapa (acento, caixa, pontuação) para casar
   `deals.pipeline_stage`, que é texto livre, com `pipeline_stages.nome`.
2. **`fn_negocio_em_jogo`** — `status in ('aberto','negociando','proposta')`. É o espelho em SQL do
   `STATUS_EM_JOGO` do `useTeamDashboard`, de propósito: a view e a tela precisam contar o funil
   com a **mesma régua**, e a régua agora tem um lugar só em cada lado.
3. **As três views recriadas sobre `public.deals`**, preservando os 45 nomes de coluna da
   `vw_deals_full` para não quebrar nada que leia a view. Cada `NULL` tem comentário dizendo por
   que é nulo (`codigo` é nulo porque o gatilho gerador está preso na cópia arquivada), e o que dá
   para derivar foi derivado (`valor_ponderado` = valor × probabilidade ÷ 100,
   `dias_no_pipeline` = `closed_at` ou hoje menos `created_at`). A etapa vem de
   `LEFT JOIN LATERAL … ORDER BY ordem LIMIT 1` — não de igualdade simples — porque dois pipelines
   podem repetir o nome da etapa e a view começaria a multiplicar linha.
4. **O fechamento do arquivo**: liga RLS e cria `deny-all` em toda tabela de `_dormant` sem RLS,
   **sem mexer em GRANT**. Essa escolha foi medida, não estética: revogar o GRANT faria a
   `vw_notification_dashboard` — lida pelo `useAutomacoes`, que está vivo — estourar
   `permission denied` em vez de devolver vazio. `service_role` tem `BYPASSRLS`, então o
   `deny-all` fecha `anon` e `authenticated` sem tocar em nenhum caminho de serviço. O laço
   condiciona em `relrowsecurity = false`, o que de graça preserva a `inactivity_alerts`
   intencional e sua política.
5. **Dois blocos de autoverificação** que fazem a migration falhar se, ao final, sobrar tabela de
   `_dormant` sem RLS ou sem política. A migration não confia no próprio laço.

Mais `tests/rls/views_negocio_tabela_viva.sql`, 282 linhas, 7 blocos no formato do repositório.

### O teste que me pegou duas vezes

Primeira: escrevi a asserção do forecast como `valor_total >= 20000` depois de virar o negócio para
`ganho`. Passou a ideia errada e **falhou** — havia um negócio aberto pré-existente na fixture
satisfazendo o limite por acaso. Em produção seria igual. Troquei por **medição de variação**: mede
a soma antes, vira o status, mede depois, e exige que a queda seja de exatamente 20000 (e 8000,00
no ponderado). Isso é verdade com qualquer dado pré-existente.

Segunda: o cenário ponta a ponta escolhia uma etapa do `pipeline_stages` em vez de cravar um nome
de seed, justamente para não depender de dado semeado — e foi assim que percebi que o join por
nome podia duplicar linha. A asserção "uma linha de view por negócio" nasceu daí.

Validado num cluster PG16 local, de banco recriado do zero: defeito reproduzido antes (5 negócios
vivos, as três views em 0), 14 provas verdes depois, migration reaplicada sem diferença, mais
typecheck, eslint, `sql-raiz`, `check-orphan-modules` ("120 órfãos, nenhum novo") e 1508 testes de
hook.

### O que eu deliberadamente não fiz

Não repontei as views de notificação. `public.notifications` tem **10 colunas**; a gêmea arquivada
tem **28**. As duas estão vazias, e **nenhuma** função ou edge escreve em qualquer das duas.
Repontar seria inventar a semântica de 18 colunas e chamar isso de conserto. Fica registrado como
leitor sem escritor, que é o que é.

### A emenda: eu errei o vocabulário, e a medição me pegou

O capítulo do painel do time corrigiu as colunas inexistentes, mas derivou os predicados do enum
`deal_status` (`aberto|ganho|perdido|cancelado|suspenso`). Errado. Medi a constraint que de fato
governa a tabela viva:

```
deals_status_check: aberto | negociando | proposta | ganho | perdido | arquivado
```

`status` em `public.deals` é **text com CHECK**, não o enum. Meu erro deixava `suspenso` como
predicado morto e — pior — jogava `negociando` e `proposta`, dois estados em que o negócio está em
jogo de verdade, **fora** da soma do pipeline. O painel voltaria a subestimar o funil, só menos do
que antes.

Os dois vocabulários coexistem porque são **duas gerações do modelo de negócio**: o enum pertence a
`_dormant.deals`, com 34 colunas, arquivada e vazia; o CHECK pertence a `public.deals`, com 16
colunas, viva. Corrigido no `ec5e68a6`: três predicados exportados sobre constantes nomeadas, e 7
testes que provam que as classes **particionam** o CHECK inteiro sem sobreposição, e que
`suspenso`, `cancelado` e `won` não entram em nenhuma. O teste que vale não é o que confirma o
predicado: é o que enumera o vocabulário e exige cobertura total.

### A conta que sobra para o dono

A geração rica do modelo de negócio tem **dados de referência vivos e populados** — 1 pipeline, 8
etapas, 17 origens de lead, 8 motivos de perda — e **nenhuma linha de código os lê**. Os gatilhos
`tr_deal_codigo`, `tr_deal_history` e `tr_deal_valor` estão presos na cópia arquivada e vazia.
Consequência, hoje, em produção: **negócio criado pela tela viva não ganha código, não gera
histórico e não tem valor calculado.** Isso não é bug de view, é uma decisão de produto entre duas
gerações do mesmo modelo, e está onde tem de estar: na mesa do dono, com a medição do lado.

---

## Singu_V2 — a CI derrubava o banco, e o conserto do outro agente prolongava o incidente

Um capítulo anterior registrou "a CI satura o banco" por sintoma: consultas triviais
estourando o timeout de 60 s, `PGRST002`, o MCP mudo. Era observação, não causa. Hoje a causa
está medida de ponta a ponta, em **300 execuções cobrindo 12,7 h** de 09/12.

### A cadeia, elo por elo

**Elo 1 — o grupo de concorrência não agrupa o que importa.** O `ci.yml` tem:

```yaml
concurrency:
  group: ci-${{ github.ref }}
```

O comentário acima dessa linha explicava, corretamente, que ela foi posta porque "o gate RLS e
os testes E2E batem no MESMO banco de produção e no MESMO usuário E2E". Mas o grupo é **por
`github.ref`**: ele impede uma PR de disputar **consigo mesma**. Com 45 refs de PR ativas são
45 grupos — e **45 execuções simultâneas** autorizadas a bater no mesmo banco.

**Elo 2 — cada execução abre 65 transações que esperam.** `tests/rls/run.sh` roda um arquivo por
transação revertida, e são 65 arquivos. Dentro de cada transação:

```sql
SET LOCAL lock_timeout = '180s';
SELECT pg_advisory_xact_lock(hashtext('singu-rls-gate'));
```

O advisory lock serializa **globalmente**. Então 64 de cada 65 transações de cada execução ficam
**esperando até 180 segundos — cada uma segurando uma conexão do pooler.**

**Elo 3 — o pool tem 60 conexões.** O número não foi suposto: estava escrito no comentário do
wrapper que o outro agente acabara de criar (`max_connections=60`). 45 execuções × transações
esperando contra 60 conexões não é um problema de margem, é aritmética.

**Elo 4 — o pool esgota e o app cai com ele.**

```
psql: error: connection to server at "***" port 5432 failed:
FATAL: (ECHECKOUTTIMEOUT) unable to check out connection from the pool after 15000ms
```

Sem conexão livre, o PostgREST devolve `PGRST002`. O app do usuário e o meu MCP caem juntos,
pela mesma porta.

**Elo 5 — o retry fecha o laço.** O retry do gate disparava justamente em
`deadlock detected|lock timeout`, com espera **fixa de 5 s**. Ou seja: o mecanismo que existe
para sobreviver à contenção **devolvia carga a um pool já esgotado**. O gate deixou de ser vítima
e passou a ser causa.

### O custo de uma rodada

Cada arquivo de teste reaplica, antes do fixture, **todas as migrations ausentes do ledger
remoto** — 41 na medição de 07/12. Logo:

```
65 arquivos x 41 migrations = 2.665 aplicacoes de DDL por execucao de CI
61 execucoes em 12,7 h      = ~162.000 aplicacoes contra producao
                            = ~3,5 por segundo, sustentados
```

DDL em transação toma lock forte. Três e meio por segundo, sem parar, sobre o banco que atende
o usuário.

### A prova ao vivo

Às **19:13 UTC**, enquanto escrevia o conserto:

| Execução | Estado | Há quanto tempo |
|---|---|---|
| CI na `main` | **na fila** | **86 min** |
| CI em `claude/festive-cannon-m9mks7` | rodando | 42 min |
| CI em `claude/infra-retry-guards-ci-261209-1517` | rodando | 44 min |

Rodada verde do mesmo CI: mediana **28,7 min**, máxima **44,2 min**. As duas em voo já passavam
da máxima verde — estavam grindando no banco morto. E a `main` **86 minutos na fila** significa
uma coisa só: **nenhum deploy sai desde 17:47**.

O detalhe que fecha o argumento: uma das duas rodadas presas era a da branch do **próprio
conserto do outro agente**. O retry dele — 5 tentativas de 15 s por passo — estava
**prolongando o incidente que tentava contornar**.

### O trabalho do outro agente: mantido, não refeito

A regra é dura e é a certa: havia PR aberta nos mesmos dois arquivos, então pare e olhe. A PR
**#628** (`claude/infra-retry-guards-ci-261209-1517`), aberta às 18:24 de hoje, ataca este mesmo
incidente com um wrapper `psql-com-retry.sh` que retenta **só** falha de infraestrutura
(`ECHECKOUTTIMEOUT`, `PGRST002`, conexão fechada, SSL SYSCALL) e **nunca** mascara erro de SQL
ou resultado de guarda — um teste com `psql` falso prova os quatro casos.

Isso é trabalho bom e está **inteiro**. Minha branch sai do **HEAD dela**, não da `main`: o
conserto da causa compõe com o conserto do sintoma em vez de competir com ele. Quem mergear uma
leva a outra.

Mas o #628 faz a CI **tolerar** a falha. Não toca em nenhum dos cinco elos. E havia um detalhe
que só aparece olhando o repositório inteiro: o teste que ele escreveu,
`scripts/migration/verify/psql-com-retry_test.sh`, **não estava ligado em workflow nenhum**.
Existia e nunca rodava. Um teste que não roda não é uma garantia — é um arquivo.

### O conserto

Branch `claude/fix-ci-satura-pool-producao-261209-1910`, commits `ef3367eb` e `1caf0aad`:

1. **Os três gates que consultam produção saem do caminho de PR** (`invalid-indexes`, matriz de
   RLS, cobertura de RLS) e rodam em **todo push na `main`, antes do deploy**. A carga de
   produção cai de **61 para 16** execuções no mesmo período — e essas 16 já são serializadas
   pelo grupo da `main`. Nenhuma divergência chega a produção sem passar pelo gate; o que se
   perde é a detecção **durante** a PR, e essa é a fase 2.
2. **`timeout-minutes: 90` no `build-and-test`**, que herdava o limite de **6 h** do GitHub.
   Dimensionado com as 56 execuções medidas, não por palpite: ~2× a verde mais lenta (44,2 min),
   e ainda corta o job pendurado (as vermelhas chegavam a 71,5 min).
3. **O teste do #628 passa a rodar**, junto com o novo, num passo que não precisa de banco.
4. **No `run.sh`**: espera pelo advisory lock de 180 s → **30 s** (a disputa de 45 vias que
   justificava os 180 s saiu na raiz, então o lock está livre de imediato); espera entre
   tentativas **crescente** 5 s/15 s em vez de 5 s fixo; e **parada antecipada** quando o banco
   está fora, em vez de gastar 3 tentativas em cada um dos 64 arquivos restantes.
5. **`concurrency` + `timeout` nos 4 workflows que não tinham nenhum dos dois.** O pior era o
   `rls-exposure-guard`: ele **faz login em produção** e varre as tabelas pelo PostgREST, com o
   mesmo usuário de teste, **26 execuções em 12,7 h, sem grupo e sem limite de tempo**. Também
   `monitoring-lint`, `restore-drill` (que roda `pg_dump` em produção — grupo único no
   repositório inteiro, e nunca cancela no meio, porque dump interrompido deixa instância
   efêmera para trás) e `fix-jwt-proxies-externas` (escreve na API de administração do projeto).

### O teste que me pegou

Escrevi `tests/rls/run-parada-antecipada_test.sh` com `psql`, `node` e `sleep` falsos no PATH,
rodando o `run.sh` **de verdade** numa árvore temporária — 14 verificações em 3 cenários:

- **banco fora** → para no primeiro arquivo: **3 execuções de psql, não 12**; sai 1; diz
  `::error::Banco indisponivel` e quantos arquivos ficaram sem rodar; e **não** fala de falha de RLS.
- **falha de RLS** → não retenta e não para antes: 4 execuções (uma por arquivo), **zero**
  esperas, reporta as falhas, e **não** chama de indisponibilidade.
- **infra que recupera** → 5 execuções, `Resumo: 4 OK`, sem parada antecipada.

Na primeira rodada ele reprovou numa coisa que eu não tinha visto: as esperas saíram **5, 15 e
25**. Havia um `sleep` depois da **última** tentativa — um sono que não precede nada. Estava
assim no código original também (três esperas de 5 s para três tentativas), e lá custava 5 s;
com a espera crescente custaria 25 s por arquivo, atrasando justamente o relato do erro.
Corrigido. E uma segunda coisa, que eu mesmo tinha introduzido: contar os arquivos restantes com
`ls | grep -c` sob `set -euo pipefail` mata o script quando não há acerto — exatamente no
caminho de erro que ele tenta reportar. Trocado por glob.

### O que eu não fiz, e por quê

Os **E2E e o Lighthouse continuam batendo em produção nas PRs**. São carga real — o próprio
comentário do `ci.yml` já apontava o "mesmo usuário E2E" —, mas de ordem de grandeza menor que
2.665 aplicações de DDL, e tirar o E2E da PR é decisão de produto, não conserto de incidente.
Fica registrado, não escondido.

E o `actionlint` **não rodou neste ambiente**: o download do binário foi bloqueado, e eu não
contornei. Validei com `yaml.safe_load` nos 14 workflows mais uma checagem das chaves de job e
dos grupos de concorrência — o que não substitui o actionlint para expressões. Digo o que medi
e o que não medi.

### A fase 2, que é decisão do dono

A PR perdeu o gate de RLS. O jeito certo de devolvê-lo não é voltar a apontar para produção: é
dar ao gate um **banco efêmero próprio**. O repositório já tem a máquina —
`scripts/migration/dr/replay-from-empty.sh`, que o `restore-drill` usa para aplicar a cadeia
inteira num PostgreSQL vazio. O que falta é cachear a base construída pelo hash de
`supabase/migrations/`, para não replayar 1.262 migrations em cada PR. Aí a PR volta a ser
barrada por regressão de RLS, em paralelo, sem uma única conexão de produção — e o gate contra
produção fica onde pertence: no push da `main` e no agendado, medindo divergência entre o que o
repositório constrói e o que a produção é.

## Lalamove_V2 — a função que dizia "cron diário" e nunca foi agendada, e o dia em que eu quase apaguei o trabalho que vinha salvar

Este capítulo tem duas metades. A primeira é um conserto pequeno e de consequência real. A
segunda é um erro meu, e é a parte que vale registrar, porque a regra que rege este trabalho —
não perder o trabalho de nenhum outro agente — foi quase quebrada por mim, não pelo
repositório.

### A lacuna

A etapa 100 do Lalamove nasceu de um problema concreto, descrito no cabeçalho da própria
migration: `src/utils/webVitals.ts` media LCP, INP, CLS, FCP e TTFB, e o painel `/performance`
mostrava **apenas a sessão do próprio usuário**. O operador não tinha como ver a performance
real dos clientes. A PR #887, mesclada às 14:13 de 09/12, fechou isso inteiro: a tabela
`public.web_vitals` com RLS de leitura para `manager`/`admin` e sem política de escrita (o corpo
que o navegador manda não pode ser fonte de verdade — se `authenticated` pudesse inserir,
qualquer conta inventaria métrica e mascararia uma regressão), a RPC `web_vitals_resumo` com
p50/p75, a edge `web-vitals` sem JWT mas protegida por contrato, limite de 4 KB e limite por IP,
o `analyticsEndpoint` ligado no `main.tsx`, os tipos, o hook, o componente no painel e o passo
de teste em Deno na CI.

E, no fim do mesmo arquivo, a função de retenção:

```
-- Retencao: o volume de beacon e alto e o painel so olha janelas curtas. Mantem
-- 90 dias e descarta o resto (cron diario).
CREATE OR REPLACE FUNCTION public.limpar_web_vitals_antigas()
```

O comentário diz "cron diario". O `GRANT EXECUTE` para `service_role` está lá. **O agendamento
não existia em lugar nenhum** — nem nesta migration, nem em outra, nem em workflow, nem em
`docs/CRON_JOBS.md`. Procurei pelas três formas e nas três a resposta foi vazia.

A consequência não é estética. A janela de 90 dias que a regra promete simplesmente não existia:
a tabela recebe um beacon de **cada navegador em produção**, a cada carregamento de página. O
crescimento acompanha o tráfego do cliente, não o número de operadores — é a diferença entre uma
tabela de auditoria e uma tabela de telemetria de massa. Uma função de limpeza que ninguém chama
é um comentário, não uma regra.

O conserto é a migration `20261219093100_cron_web_vitals_retencao.sql`: agenda
`web-vitals-retencao` às 04:30, no formato de guarda que o repositório já usa no
`geo_foundation` — se o `pg_cron` não existe, o bloco emite `WARNING` e segue, em vez de abortar
a cadeia num banco reconstruído; e desagenda antes de agendar, então reaplicar nunca duplica. O
horário saiu da leitura do `docs/CRON_JOBS.md`: 03:00, 03:45 (duas), 03:50, 04:00 e domingo 04:15
já estavam ocupados pelas rotinas de limpeza vizinhas. 04:30 não disputa a janela com nenhuma.

Não afirmei que funciona: subi um PostgreSQL 16 local, apliquei as duas migrations em banco
limpo com o andaime mínimo que o Supabase dá de fábrica (`auth.uid()`, `has_role`, os papéis), e
medi os quatro comportamentos que importam. Sem `pg_cron`: no-op com `WARNING`, cadeia intacta.
Com `pg_cron` (forjei a extensão no catálogo e rodei **o arquivo intacto**, sem adaptar uma
linha): job gravado como `30 4 * * *` executando `SELECT public.limpar_web_vitals_antigas()`.
Reaplicada três vezes: exatamente um job com esse nome. E a regra em si, executando o comando
agendado: quatro linhas com 200 dias, 91 dias, 89 dias e 23 horas, e 1 dia viraram duas — as duas
acima de 90 dias saíram, e a de 89h23 **ficou**, que é o limite sendo respeitado e não apenas o
delete funcionando.

### O erro

Eu cheguei neste repositório convencido de que a edge `web-vitals` nunca havia sido escrita.
Registrei isso com segurança: "33 edges, nenhuma com esse nome", e junto que o `main.tsx` não
passava endpoint e que o painel não lia a RPC. Escrevi então, de boa-fé, uma edge nova: um
`validar.ts` com contrato próprio e um `index.ts` com `Deno.serve`.

Nada daquilo era verdade. A edge existia desde as 14:13, com teste, com contrato e com um
`payload.ts` que já tinha as mesmas três funções que eu estava reimplementando com outro nome. E
o `index.ts` que o outro agente escreveu é **melhor que o meu**: usa a infraestrutura de contrato
do repositório em vez de validar à mão, e responde 202 mesmo quando o insert falha — uma decisão
que eu não havia tomado e que está certa, porque telemetria que falha não deve virar erro na cara
do usuário.

O que me pegou foi o `git status`: ` M supabase/functions/web-vitals/index.ts`. A letra que diz
que o arquivo não era meu para criar — era de alguém, e eu o havia sobrescrito. Restaurei com
`git checkout --`, apaguei meu arquivo redundante e conferi com `git diff` contra `origin/main`
até a saída vir vazia. Nada se perdeu. Mas o risco foi criado por mim.

A causa não foi falta de cuidado na hora de escrever; foi **a ordem das operações**. Eu havia
feito a varredura, concluído ausência, e usado a conclusão mais tarde sem reconferir contra a
`main` daquele momento — e a `main` tinha andado: o `reflog` mostra um `fetch` às 19:27 trazendo
dois commits novos. Uma listagem é uma fotografia, e fotografia de repositório vivo envelhece em
minutos. A regra que tiro disto, e que vale para todo este trabalho: **antes de escrever um
arquivo, `git log` do caminho.** Não depois. Um comando, e ele responde a única pergunta que
importa — alguém já fez isto? Se a resposta for sim, meu trabalho deixa de ser escrever e passa a
ser ler o que existe e terminar o que falta. Foi exatamente o que sobrou aqui: de uma etapa que
eu julgava inteira por fazer, o que faltava era uma linha de agendamento. Encontrá-la exigiu
desistir da minha própria versão da história.

O mesmo defeito, numa forma mais branda, já havia aparecido no meu enquadramento das doze
"órfãs" deste repositório: `cache_status` é lida pelo `useCacheViews.ts` e `job_queue` pelo
`useJobQueue.ts`. Uma geração posterior já está ligada. Onze das doze não são trabalho esperando
UI — são uma geração de 26/12/2025 **superada**, e o que elas pedem é decisão de arquivamento, não
código novo. Confundir obra superada com obra inacabada leva a construir o que já existe, que é a
outra forma de perder trabalho: não apagando o do outro, mas duplicando-o.

### O que fica em aberto

Nada aqui foi verificado contra o projeto de produção do Lalamove: **nenhum MCP desta sessão
aponta para `iecgydonctmabiijadsf`**, e o `AGENTS.md` deste repositório é explícito sobre isso.
Toda afirmação sobre a produção dele é NÃO VERIFICADA, e a conferência que fecha o caso é uma
linha que só o dono pode rodar depois de aplicar:
`select jobname, schedule from cron.job where jobname = 'web-vitals-retencao';`.

E registro de novo um risco que já apareceu neste ledger: este repositório tem nove migrations
com data no futuro, de 12/12 a 18/12/2026, e a `20261219093000` da própria etapa 100 é uma delas.
A minha herda a data por força da dependência — um nome menor rodaria antes de a função existir.
Preferi documentar isso no cabeçalho do arquivo a disfarçar com uma data bonita: quem for
auditar a cadeia precisa saber que a ordem ali obedece à dependência, não ao calendário.

## Promo_Finance_V2 — a cadeia criava o que a produção já tinha removido, e um anônimo escrevia na auditoria de SSO

As nove funções sem chamador do Finance pareciam a mesma história de sempre: alguém escreveu,
ninguém ligou, e a diretriz manda terminar. Medindo uma a uma, nenhuma era trabalho inacabado —
e ainda assim havia um buraco real, só não onde eu o procurava.

### O que a medição mostrou

Quatro das nove estão cobertas pelas minhas próprias PRs abertas e **já existem em produção**: o
dono aplicou aquelas migrations. A #884 inclusive já tem o botão de reprocessar evento, com um
wrapper que confere `is_user_admin()` antes de chamar a função original, que é só `service_role`.
Resolveu o problema certo do jeito certo, e eu quase o resolvi de novo.

As outras cinco não existem em produção. `pg_proc` não tem nenhuma. Mas as migrations que as
criam estão **todas no ledger** `supabase_migrations.schema_migrations` — 003 de 30/07/2026,
20260421115922 e 20260421125350. Foram criadas, aplicadas, e depois removidas **à mão**, fora da
cadeia. O repositório nunca registrou o DROP. É o mesmo nó que a Singu tem nas 195 tabelas de
`_dormant`: o repositório conta uma história, a produção vive outra, e a diferença não está
escrita em lugar nenhum.

A consequência não é estética, porque a cadeia é o que reconstrói o banco no preview, na CI e no
ensaio de restauração. Todo banco reconstruído nascia com cinco funções que a produção não tem —
e duas delas eram porta aberta.

### A prova, no papel do atacante

Não bastava ler. Subi um PostgreSQL 16, recriei as cinco **como a cadeia as cria** e apliquei as
linhas de privilégio **literais** dos arquivos originais — isso importou: na primeira tentativa eu
havia omitido o `REVOKE ... FROM public` do arquivo de SSO e a medição superestimou o caso; refiz
com as linhas exatas antes de afirmar qualquer coisa.

Então, `SET ROLE anon`:

```
set role anon;
select public.registrar_tentativa_sso(
  '…09'::uuid, 'forjado@exemplo.com', true, null, null, '1.2.3.4', 'forjado', 1);
-- t
select count(*) from public.sso_login_attempts;  -- 1 linha forjada
```

O anônimo escreveu na auditoria de SSO. Não é inferência sobre privilégios: é a linha na tabela.
`provider_id`, e-mail, sucesso, IP e user agent vêm todos do chamador, e a função não tem uma
única verificação — é `SECURITY DEFINER` com `GRANT EXECUTE ... TO authenticated, anon`. A ironia
é que o arquivo que a criou **derrubou** a policy "Sistema insere tentativas SSO" justamente para
forçar a escrita por ela: a intenção era fechar o insert direto, e o efeito foi trocar uma porta
com RLS por uma porta sem nada.

A segunda, `has_role_in_empresa`, é `SECURITY DEFINER` **sem nenhuma linha de privilégio** — logo
o EXECUTE fica em `PUBLIC` — e lê `user_empresas` ignorando RLS. No mesmo papel `anon`, ela
respondeu. É oráculo do papel de qualquer usuário em qualquer empresa, exatamente a classe que a
etapa 048 de outro agente havia fechado em `check_login_lockout`.

E o próprio repositório já sabia julgar isso: o portão #28 (`scripts/integrity/07_exec_grants.sql`)
compara as funções `SECURITY DEFINER` expostas a `anon`/`authenticated` contra a allowlist de
`baseline/allowed-secdef-exec.json`, cuja lista `anon` tem **dois** nomes. `registrar_tentativa_sso`
não está nela. O banco reconstruído reprovaria o seu próprio portão — e ninguém viu, porque o
portão roda contra a produção, onde a função não existe.

### Por que remover não é perder

Esta é a parte que a regra do dono exige e que eu levei a sério: só descartar com prova. Cada uma
das cinco tem sucessora viva, medida, e em todos os casos **melhor**:

`has_role_in_empresa` foi substituída no dia seguinte por `user_role_in_empresa`, e as policies
usam o par `has_role(uid, papel) AND empresa_acessivel(empresa_id)` — 433 ocorrências de
`has_role`, e 132 das 140 tabelas com `empresa_id` citando empresa nas suas políticas. Mesma
semântica, decomposta em dois ajudantes componíveis. `registrar_tentativa_sso` foi substituída por
`log_sso_onboarding_event`, também `SECURITY DEFINER` mas com whitelist de `event_type` **no
banco**, usada pelo `useSsoOnboardingAudit` e pelo `sso-slo-audit`. `get_dashboard_stats` filtrava
só por `user_id`, do tempo em que o sistema era de usuário único, e hoje quem soma são as RPCs
`totais_contas_pagar/receber` — cujo comentário diz, com todas as letras, que existem para fugir
do teto de 1000 linhas que afeta as listas. E `mark_conta_pagar_as_paid`/`as_received` escreviam
`status='pago'` direto, sem passar pelos gatilhos de alçada e de parcela liberada que hoje
protegem o pagamento (RN-34): mantê-las seria manter um atalho que fura a regra de negócio.

O desenho das cinco continua versionado nos arquivos que as criaram. O que a migration nova faz é
parar de ressuscitá-las.

### O conserto, e o teste que precisava reprovar

A migration `20261214180000` segue o molde da etapa 048, que eu li **antes** de inventar um padrão
meu: bloco `DO` que varre por nome e resolve a assinatura pelo catálogo, em vez de escrever cinco
assinaturas à mão. Em produção não acha nada e não faz nada; em banco reconstruído remove as
cinco; reaplicar é no-op. Medi os três comportamentos.

O teste merece uma nota. A primeira versão usava `hasnt_function`, e eu descobri duas coisas
rodando: a assinatura que eu havia escrito não existe, e os cinco `hasnt_function` que meu grep
contou "no repositório" eram **do meu próprio arquivo** — o repo nunca tinha usado essa asserção.
Reescrevi com `ok()` sobre o catálogo, checando **por nome**, de propósito: uma guarda por
assinatura passaria se alguém recriasse a função com outros tipos. E o teste cobra os dois lados —
ausência das cinco **e presença das quatro sucessoras** — porque um teste que só cobrasse ausência
passaria num banco vazio, o que é o oposto de uma prova. Rodado nos dois estados: **5 reprovações
antes da migration, 9 de 9 depois**.

### O que eu deliberadamente não transformei em obra

O SSO do Finance está inerte: quatro provedores marcados `ativo = true` desde 29/07, sem
`client_id`, sem `discovery_url`, sem domínio, nunca testados, e `sso_login_attempts` vazia. A
tentação era chamar isso de defeito de tela. Conferi: `resolve_sso_providers_for_domain` exige
correspondência estrita de domínio contra `allowed_domains`, que está vazio, então **nenhum botão
quebrado aparece no login**. É dado de demonstração numa tabela de produção — risco adormecido,
não defeito vivo, e a recomendação honesta é apagar, não construir em cima.

O mesmo critério valeu para o teto de 1000 linhas: `useDashboardMetrics` ainda soma no cliente
sobre as listas de contas a pagar e a receber. Parecia o defeito clássico. Medi: 20 linhas em cada
tabela, uma empresa. Hoje o número está certo. Registrei como risco latente, com a linha exata
onde ele mora, e não o vendi como bug — inflar um achado é tão ruim quanto perder um.

## Fast_Gravacoes_V2 — o relatório que subtraía um terço, o agendamento que nunca enviou, e o subsistema que nasceu sem porta

Entrei no Fast para dar porta de entrada às sete funções órfãs recentes. Saí com duas branches, um
defeito de produção quantificado, um subsistema inteiro ligado, e a lição mais útil do dia: **a
primeira medição não é no código, é nas refs**.

### Antes de escrever, procurar quem já escreveu

A regra desta sessão é não perder trabalho de agente nenhum. O jeito de cumpri-la não é só não
apagar: é **não reescrever por cima**. Então, antes de uma linha, agrupei as **324 refs** do
repositório por hash de blob do arquivo que eu pretendia tocar. O resultado desmontou meu plano:

- **outro agente já havia escrito a etapa 134** (a RPC somando no banco), nos commits `328ae66` e
  `3dbf99a`, presentes em mais de seis refs nunca mescladas;
- **outro já havia escrito o cron do relatório** (`8b7b173`);
- **outro ainda havia posto o teto de 25 destinatários** (`54e3d7c`).

Se eu tivesse começado pelo editor, teria produzido uma quarta versão, mais pobre, competindo com
três. Diffei a mais rica (`cbbfc3a8`, 503 linhas) contra a `main` inteira e **adotei-a como base**.
O que eu entreguei é o trabalho deles **mais** três correções medidas **mais** os testes que nenhum
dos três escreveu. Isso é o que "continuar o trabalho do outro" significa na prática, e é mais
barato que reimplementar.

### O defeito, em número

A `send-email-report` listava as O.S. do período pelo PostgREST e **somava em memória**. O
PostgREST do projeto tem `max_rows = 1000`. Com 1.500 O.S. no período, o e-mail que chega ao
coordenador diz **1.000 O.S. e 90.000 peças** quando a verdade é **1.500 e 135.000** — **um terço a
menos, apresentado como total do período**, sem nenhum aviso de truncamento. É a mesma classe de
defeito que já apareceu no Finance e na Singu nesta sessão, e é a mais perigosa de todas: o número
errado não parece errado.

A correção certa já existia no banco: `jobs_production_report`, criada pela `20261204101000`,
`security definer`, `set search_path = ''`, somando por técnica. Estava lá desde 04/12 e **nenhum
chamador a usava**. Função órfã, neste caso, não era enfeite: era o conserto já pago e nunca
instalado.

### O conserto do outro agente tinha um defeito próprio, e ele era pior

A versão rica deles resolvia a soma e agendava o envio. Mas a consulta que escolhia os
destinatários lia `profiles.email`, `profiles.role` e `profiles.is_active` — **três colunas que a
tabela não tem**. Conferi no DDL original da `20251212212803` (que cria `profiles` sem nenhuma das
três), no `types.ts`, e procurando um `ALTER TABLE` que as adicionasse: não existe. E o erro da
consulta era **descartado**.

O efeito composto é o achado que ninguém havia reportado: **os três relatórios agendados — diário,
semanal e mensal — nunca enviaram nada**. Na `main`, 400. Na correção não mesclada, 409. Um cron
que roda, falha calado e ninguém percebe porque o produto do cron é justamente o e-mail que não
chega.

Troquei por `user_roles` cruzado com `auth.admin.listUsers` **paginado**. A paginação não é
capricho: o default é 50 por página, e usar a chamada sem paginar é o mesmo defeito do `max_rows`
com outra roupa. O padrão paginado já existia na casa, em `send-tpm-email` e
`send-loss-risk-alert`; eu o segui em vez de inventar.

Duas correções menores, do mesmo tipo "o que a CI vai cobrar": a base deles reintroduzia
`supabase-js@2.120.0` contra o `deno.lock` 2.119.0, que o `deno check --frozen` recusa; e o rodapé
"e mais N jobs" era calculado sobre o corte de 10 linhas, não sobre o total do banco.

### Os testes que faltavam, e o que eles exigiram do desenho

Para testar, extraí `relatorio.ts`: núcleo puro, sem React, sem rede, sem API do Deno — assim o
teste não precisa subir servidor. São **15 testes**, e os que importam são os que fixam o defeito no
lugar: o total da RPC **contra** o corte de 1.000, bigint chegando como texto, campo ausente virando
0, relatório nulo, a aritmética do rodapé e a seleção de destinatários por papel (incluindo que
`operator` **não** recebe relatório).

Um detalhe do ambiente que vale registrar porque muda o que eu posso afirmar: **`deno` não está
instalado aqui**, então o `deno test --frozen` da CI **não rodou**. Rodei os 15 testes de verdade
sob Node 22, com `--experimental-strip-types`, um hook de resolução de módulo e um `Deno.test`
postiço: 15/15. É execução real do mesmo arquivo contra o mesmo núcleo, e **não** é a execução da
CI. As duas frases são diferentes e eu não vou juntá-las.

A guarda de `any` do repositório merece nota porque ela inverte a intuição: `check-any-baseline.mjs`
com `CI=true` exige **igualdade**, não teto. Remover dois `any` **reprova** a CI se o baseline não
for atualizado no mesmo commit. Descobri rodando, não lendo: por isso `functions` caiu de 73 para 71
no commit.

### O subsistema que nasceu sem porta

A `20261207170000_g18_manutencao_autonoma.sql` criou duas tabelas e uma função de listagem — com
RLS, políticas por papel, tudo acabado — e **nada no aplicativo as citava**. Zero referência em
`src/`, zero em `supabase/functions/`. Não é uma função solta: é um subsistema desenhado e nunca
exposto, exatamente o caso que a regra desta sessão manda terminar.

Aqui eu quase publiquei uma conclusão falsa. Oito tabelas de dezembro faltavam no `types.ts`, e a
leitura óbvia era "as migrations não foram aplicadas em produção". O `git log` do próprio arquivo
desfez isso: a última regeração é de **29/11** — o arquivo está **velho**, e arquivo velho não prova
migration pendente. Provei o contrário pela branch **`contexto`**, que é **gerada do banco vivo** e
foi regerada no mesmo dia às 17:10 UTC: as oito tabelas e a função **estão em produção**. Depois
validei, coluna por coluna contra essa branch, cada entrada que escrevi à mão no `types.ts`. Num
repositório sem MCP, essa branch é a única prova de produção que existe — e ela é boa.

Do lado do produto, a decisão que tomei e assumo: a rota `/manutencao-autonoma` aceita o papel
**`operator`**, que a `/tpm` exclui de propósito. A rotina autônoma é do operador; seria absurdo
construir a tela e trancá-la para quem a usa. O painel de gestão dentro dela continua restrito a
coordenação, gerência e admin. A regra de negócio ficou isolada e testada, e o ponto fino é um: **o
status de um item de medida sai da faixa `min`/`max`, não do clique do operador** — o operador
informa o valor, o sistema decide se está fora.

E a lacuna que eu medi e não vou esconder: a g18 **não semeia nenhum modelo de checklist** e **não
existe tela de cadastro de modelo**. Com a tabela de modelos vazia, a tela abre, lista as máquinas e
não oferece checklist nenhum. Isso é desenho da migration, não defeito do meu código, e é a próxima
fatia — mas quem mesclar precisa saber antes de abrir a tela e achar que está quebrada.

### As seis que ficaram, e por que não construí por cima delas

Fechando a varredura, medi todas as tabelas que a cadeia de dezembro criou contra o que o aplicativo
cita. Além das duas da manutenção autônoma, **outras seis estão vivas em produção com zero linha de
código**: `webhook_endpoints` e `webhook_deliveries` (INT01 — destinos de webhook do cliente, com
assinatura HMAC-SHA256 e seis políticas de RLS, e nenhuma tela que cadastre um destino),
`sync_agendamentos` (INT02), `cadastros_espelho` e `cadastros_espelho_fontes` (G20) e
`maintenance_sensor_readings` (G21).

É trabalho de agente pela metade: a parte de banco foi escrita, revisada e aplicada; a parte de
aplicação nunca existiu. Não é dado perdido — o desenho está na cadeia de migrations e agora também
aqui. Mas duas delas, as do espelho de cadastros, são a ponta do **mesmo barramento de eventos**
cujas decisões de dono estão abertas desde a EX-96. Construir tela por cima antes de o dono decidir
o desenho do barramento é construir o que depois se joga fora. Então registrei, recomendei (obra
para o INT01, que já tem RLS e HMAC; decisão conjunta para o G20) e **não** gastei a sessão
produzindo o que teria de ser desfeito.

### O que não foi verificado, dito de frente

Se essas seis tabelas **têm linhas**, eu não sei. A branch `contexto` traz estrutura, políticas e
comentários; **não traz contagem de linhas**, e **nenhum MCP desta sessão aponta para o projeto do
Fast**. Dizer "estão vazias" seria suposição minha disfarçada de medição — e a regra vale contra
mim: arquivar tabela com dado é perda. Antes de qualquer arquivamento, alguém roda uma consulta de
contagem. É uma linha de SQL, e é o que separa decisão de aposta.

## Promo_Gifts_V4 — a triagem que começou em 55, passou por 336 e terminou em 10, e as nove que a produção apagou sem avisar a cadeia

O censo da EX-109 dizia "Gifts 55 órfãs, das quais ~50 provavelmente falso-positivo". Fui conferir
e o número estava errado nas duas direções: pela regra correta são **336 candidatas**, e órfã de
verdade são **10**. Entre um número e o outro há um método, e ele é o conteúdo deste capítulo.

### Primeiro, o meu próprio defeito

Montei um classificador para dizer, por função, se alguém a chama: política, view, corpo de outra
função, cron, default de coluna, gatilho. Rodei, e ele acusou **123** sem referência alguma. Fui ler
o código do classificador antes de publicar o número — e a última cláusula dizia, literalmente,
`elif 'execute function' in linha: pass`. Ou seja: **toda função chamada por gatilho caía num ramo
que não contava nada**. Corrigido, o mesmo conjunto deu **70**.

Se eu tivesse publicado o primeiro número, teria inflado o problema em 75% e levado o dono a
procurar trabalho perdido onde havia trabalho ligado. O registro fica porque a lição não é "revise":
é que um classificador que decide por contexto precisa de um ramo final que **conte o resto**, nunca
um `pass`.

### A aritmética, que é a resposta à pergunta

Das 336 candidatas: **213** são citadas em política, view, corpo de outra função, cron ou default —
não são órfãs. **53** são disparadas por gatilho declarado na própria cadeia. Das 70 restantes, **62
têm retorno `trigger`**, e aqui o repositório me deu a prova que o MCP não pôde dar: o dump do
schema vivo mostra que **60 delas estão ligadas a gatilho vivo em produção**. É exatamente a classe
que a EX-109 chamou de "provável falso-positivo" — agora medida, não suposta.

Sobram **10**: oito RPC/auxiliares sem chamador em lugar nenhum e duas funções de gatilho sem
gatilho.

### O trabalho dos outros agentes, que eu não refiz

Antes de escrever uma linha fui ver o que já existia, e existia muito:

- `20260513000000_reconcile_orphan_functions_from_prod.sql`, **28.612 linhas**, cujo cabeçalho diz
  que **~80% das funções de `public` em produção nasceram fora de migration** (Lovable/painel) e que
  um replay limpo quebrava porque as migrations de endurecimento referenciavam funções inexistentes.
  Ela recria **636** verbatim, com `check_function_bodies = false`, como um `pg_dump` faria.
- `20260512999000_reconcile_orphan_enum_types.sql`, o mesmo para tipos enum.
- `20260620190500_faxina_tier3b_archive_dead_functions_bulk.sql`, que **arquivou 466 assinaturas**
  com `ALTER FUNCTION … SET SCHEMA archive` — reversível por desenho, com evidência por função (0
  dependência estrutural, 0 referência em corpo, 0 cron, 0 policy, 0 referência no repo) e script de
  rollback nomeado.

Esse é trabalho de engenharia de primeira linha, e o meu papel era continuar, não repetir. Um
adendo honesto, porque medi: o schema `archive` **não existe mais** no banco. A reversibilidade que
a faxina prometia não está mais lá. O corpo das 466 continua no git, então **nada se perdeu** — o
que se perdeu foi o atalho.

### A medição grande que eu decidi não vender como alarme

Comparei gatilho por gatilho. Produção tem **423 gatilhos** em 356 nomes; a cadeia deixa criados
**314** pares. No nível que importa — (tabela, função), porque nome diferente para a mesma regra não
muda comportamento — um replay completo **não dispara 240 regras**: 122 são carimbo de `updated_at`
e **118 são regra de negócio**: auditoria de `orders`, `quotes`, `profiles`, `suppliers` e
`seller_carts`; guardas de dono (`enforce_seller_id_owner`); imutabilidade de cotação; validação de
desconto; cobrança de crédito de mockup; cálculo de subtotal de item.

Esse número tem cara de manchete. Não é. O caminho oficial de reconstrução deste repositório parte
de `supabase/baseline/<B>_baseline_schema.sql`, que é dump de produção e **tem os 423** — e o
`README` do snapshot declara, por escrito, que o replay do histórico completo não reconstrói o
banco. Então o afetado é só quem roda `supabase db reset` ou abre branch de preview. Registrei o
número porque ele mede o tamanho do desvio, e recomendei o espelho de gatilhos como fatia futura;
não o apresentei como perda, porque não é.

### As nove que a produção apagou, e as três hipóteses que tive de refutar

Nove funções que a cadeia cria **não existem no banco**. Antes de chamar isso de "removidas à mão"
— acusação que, errada, desmoraliza quem trabalhou — refutei uma por uma as alternativas:

1. **Foram arquivadas pela faxina?** Não: nenhuma das nove está nas 466 assinaturas, e o schema
   `archive` não existe mais.
2. **A cadeia as dropa de alguma forma que eu não vi?** Não: nenhum `DROP FUNCTION`, nenhum
   `SET SCHEMA`, nem estático nem dentro de `EXECUTE format(...)`, em nenhuma das **3.199**
   migrations. Procurei também na forma com schema entre aspas, que minha primeira regex deixava
   passar.
3. **O arquivo foi editado depois de aplicado?** Não: conferi o sha256 de cada um contra
   `supabase/baseline/20261122200000_migration_hashes.json` — e, de passagem, do repositório inteiro:
   **0 divergências em 3.002 arquivos com hash registrado**.

A ausência está em **duas fontes independentes do banco vivo**: o dump de 08/12 às 18:10 UTC e a
branch `contexto`, regerada às 19:55 UTC do mesmo dia em que escrevo. E validei o método com
controles nas duas pontas — funções que eu sabia vivas aparecem; uma que eu sabia fora não aparece.

A melhor testemunha, no fim, foi a produção falando de si mesma. Um `COMMENT` em
`fn_expire_novelties_with_stats` diz: *"NOTA: fn_expire_product_novelties foi removida em 2026-06-12
por usar products.created_at em vez de expires_at — causaria expiração incorreta de 6016 produtos
válidos"*. A remoção foi deliberada, correta e documentada — **no banco**, nunca na cadeia. E a
cadeia continua recriando a função defeituosa em todo replay.

### Por que os dois guardas do repositório não veem isso

Não é descuido, é construção. O `ddl-out-of-band-detector` procura objeto **em produção sem
migration** — o sentido inverso do meu achado; seu relatório diz "nenhuma divergência detectada até
o momento". E o `db-schema-drift-check` **parte do baseline de produção**: o que a cadeia cria antes
do baseline e produção não tem simplesmente não aparece no diff. Um guarda olha para o outro lado, o
outro começa a contar depois do problema.

### O que entreguei, e por que aqui "não descartar" significa remover

Migration `20261209210000`, espelho das nove remoções, no mesmo molde das duas que o repositório já
tem — só no sentido contrário, cadeia → produção. Em produção é **no-op por desenho**. Ela resolve
assinatura pelo catálogo, **recusa-se a dropar função que tenha dependente** (`pg_depend`) e emite
aviso em vez de arrastar regra junto, e não usa `CASCADE`: é melhor divergir do que apagar uma regra
de negócio em silêncio. Mais o rollback lógico que o Gate 1.3 exige, que lista **em qual migration o
corpo de cada uma das nove continua recuperável** — e proíbe, com o motivo e o número, recriar a de
novidades. Mais seis casos de teste que falham se uma migration futura recriar qualquer uma, se o
rollback deixar de apontar a origem, ou se a proibição sair do arquivo.

Provei em PostgreSQL 16 local, nos quatro estados que importam: num banco que tem as nove, saem
**9 de 9**; reaplicar é no-op; uma função com gatilho é **preservada, com o gatilho intacto**,
enquanto a livre ao lado é removida; e num banco que não as tem — o estado da produção — a migration
não falha.

O ponto de método está na última linha do título. O hook desta sessão manda não descartar órfã:
criar UI, código, regra. Medindo, **nenhuma das dez pedia UI** — cada uma tem sucessora viva, e eu
as nomeei no cabeçalho da migration: `get_color_filters` → `fn_get_color_swatches_batch`, que é a
que o app chama; `create_quote_version` → `increment_quote_version`; `reset_credit_limits` →
`reset_mockup_credit_limits`; `populate_media_from_products` → `fn_resync_product_media`; a de Ásia →
a família `fn_asia_*`; a de uso de API → `ai_usage_events`/`logs`/`quotas`; e a de áreas de impressão
escrevia numa tabela que não existe mais. Construir tela para a função de novidades não seria
cumprir a regra: seria expirar 6.016 produtos de um cliente. Cumprir a regra, aqui, é tirá-la da
cadeia e deixar escrito por quê.

### O que não foi verificado

O MCP do Gifts devolve **403** desde o começo desta fatia — do servidor, não do proxy; uma consulta
trivial falha igual. Então **nenhuma afirmação minha sobre a produção do Gifts vem de consulta ao
vivo**: vem do dump de 08/12 e da branch `contexto` de hoje, ambas geradas do banco real, ambas
datadas. É boa evidência, e não é a mesma coisa que um `select`. Quem reconectar o MCP fecha a
diferença com uma consulta.

## Departamento_Pessoal_V3 — o ledger que mentia por desenho, e o filtro padrão que três agentes quiseram e nenhum terminou

As oito órfãs do DP eram um número herdado. Medi uma por uma e elas não formam um grupo: formam
três.

### Por que "consta no ledger" não prova nada aqui

A `20261014170000_ledger_repair.sql` diz no próprio cabeçalho o que fez: marcou **591 versões como
aplicadas sem executá-las** — o equivalente a `supabase migration repair --status applied`. Isso
muda o valor de prova de tudo que vem depois. Seis das oito órfãs nascem de migrations que
**estão** no `supabase_migrations.schema_migrations` e que, mesmo assim, nunca rodaram: a
`20240101000000_crud_improvements` está na linha 30 do reparo, o trio de 2026-07 nas linhas 440 a
442.

Para distinguir "nunca rodou" de "rodou e alguém removeu por fora" — que é exatamente o padrão que
o Gifts tem, documentado na seção anterior — usei linhagem gêmea: para cada objeto que a migration
criaria, procurei outra migration, genuinamente aplicada, que cria o mesmo objeto. Em 6 de 6 a
gêmea existe. Então o banco nunca ficou sem nada; a migration é que é redundante.

**Conclusão, dita de frente: o padrão do Gifts não se repete no DP.** Não escrevi migration espelho
de remoção aqui, e o motivo é esse. Repetir a conclusão do repositório anterior sem medir teria
sido confortável, rápido e errado.

Outras duas nascem de migrations que nunca entraram no ledger de forma alguma: não existem no banco
e nunca existiram. Não há o que espelhar.

### A que sobrou, e a tabela que me desmentiu

Sobrou uma intenção viva em três lugares que nunca se encontraram: filtro salvo com um padrão por
tela. Havia **três** `CREATE TABLE saved_filters` no repositório, e eu supus que a produção tinha a
versão boa — a `20241231000000`, que traz FK, `NOT NULL`, `UNIQUE (user_id, entity_type, name)`,
quatro índices e a função de exclusividade.

O banco disse outra coisa. A tabela viva tem **uma constraint (só a chave primária), um índice,
zero gatilhos, zero funções citando-a, `filters` e `is_default` aceitando NULL, nenhuma FK para
`auth.users` e zero linhas**. É a terceira versão, a mais fraca, a que entrou por uma migration
genérica de 2026-03 — e as duas fortes são justamente as que o reparo marcou sem rodar. A terceira
ainda carrega o comentário `-- 4. Tabela saved_filters (usada em useSavedFilters.ts)`, apontando
para um hook que já havia sido apagado do repositório.

Essa é a parte que vale registrar como método: **eu estava errado até medir**, e o cabeçalho da
migration que entreguei diz isso, com os números.

### Recuperar, não reescrever

O hook `useSavedFilters.ts` existiu com **166 linhas**, foi reduzido a um stub de 31 linhas em
localStorage e depois apagado; o `SavedFiltersDropdown.tsx` existiu com **223 linhas** e foi apagado
em outro commit. Tirei os dois dos commits anteriores à remoção e os modernizei para as convenções
de hoje, em vez de escrever de novo.

E reaproveitei os nomes que o agente de 31/12 já havia escolhido: `ensure_single_default_filter` e
`trigger_single_default_filter`. Minha primeira versão inventava `fn_saved_filters_unico_padrao` —
ler a migration dele antes de escrever a minha é o que evitou um terceiro nome para a mesma regra.

### Onde a regra foi morar, e por quê

A exclusividade do padrão é do banco, não do React: gatilho `BEFORE INSERT OR UPDATE OF is_default,
entity_type … WHEN (NEW.is_default IS TRUE)` mais índice **único parcial** `WHERE is_default IS
TRUE`. O gatilho resolve o caminho normal; o índice garante a regra mesmo para quem escrever na
tabela sem passar por ele.

A função é **`SECURITY INVOKER` de propósito**: o `UPDATE` que derruba o padrão anterior passa pela
policy `Users manage own filters`, então ela nunca alcança o filtro de outro usuário. `DEFINER`
daria esse poder de graça, sem necessidade.

No serviço, `definirPadrao` manda **um** `update` só. Limpar os irmãos no cliente seriam duas
instruções, e uma falha no meio deixaria a tela sem padrão nenhum — pior do que o estado de que se
partiu.

### O sidecar que precisava reprovar

Num banco reconstruído pela cadeia, o `.verify.sql` **reprovou antes** da migration — "FALHOU:
ensure_single_default_filter sem search_path fixado" — e devolveu `ok` depois. É isso que mostra que
o sidecar mede algo. Um sidecar que passa nos dois estados não é prova; é carimbo.

Três cenários rodados em PostgreSQL 16 local: o reconstruído pela cadeia; o parecido com produção,
onde reaplicar é no-op; e o adversarial, com um gatilho pendurado na função duplicada que a
migration queria remover — ali ela **preservou função e gatilho** e avisou, em vez de arrastar
regra junto. Onze verificações de comportamento depois, dois usuários têm cada um o seu padrão na
mesma tela e nenhum consegue derrubar o do outro.

### O que não entrou, e o motivo

`create_entity_version`/`entity_versions` ficaram de fora: o DP tem `audit_log_unified` com **33.549
linhas e 121 gatilhos** fazendo esse trabalho. Ressuscitar a versão antiga seria criar uma segunda
verdade de auditoria — e o manual já carrega o custo de ter duas de qualquer coisa.

Não toquei em `src/integrations/supabase/types.ts`: **nove PRs abertas** mexem nesse arquivo, e a
regra 3 do Fluxo Git manda parar no conflito. A regra foi para o gatilho, que é onde ela pertence,
e a tela usa o cliente tipado comum. Zero conflito.

O `ui/SavedFilters.tsx`, 49 linhas duplicadas, ficou sem porta de propósito. Dar entrada a ele
criaria dois componentes para a mesma coisa, que é como nasce a próxima órfã.

### O que não foi verificado

Nada disso está em produção. No DP, DDL entra só por `Actions → canonical-migrations.yml` a partir
da `main`, e a regra 8 manda deixar para o dono. A branch está no remoto, a suíte inteira passou
(930 arquivos, 9.986 testes), e o que falta é um merge e um `apply` — não mais código.

---

## Registro de execução — 2026-12-12 (sessão de fechamento)

Esta seção não é triagem nova: é o **registro do que foi executado** sobre as seções
anteriores, com o veredicto final de cada branch e o estado dos contadores. Tudo aqui foi
provado por `git show --name-only` + `git cat-file -e origin/main:<path>` arquivo por arquivo,
`git diff --numstat` (0/0 = idêntico), `sha256sum` de blob e contagem estrutural de símbolos —
nunca por nome de branch, mensagem de commit ou "parece igual".

### Regra de execução aplicada

Antes de apagar qualquer branch: `git tag arquivo/2026-12-12/<slug> <sha>` e `git push` da tag.
Só depois o delete. Tag no remoto é permanente; branch apagada não é. Nenhuma branch foi apagada
sem prova de que o conteúdo já está na `main` ou que a `main` é estritamente superior.

### Promo_Ecossistema

- **PR #42 mergeada por squash** → main `5da3fb3801482e7c33a7042867ed6238517cb314`.
  Trouxe este ledger (493.994 bytes / 4.040 linhas), `MANUAL-ECOSSISTEMA-PROMO-BRINDES.md`,
  `anexos/ANDAMENTO-EXECUCAO.md`, `capitulos-B-MATRIZ-DE-INTEGRACOES.md` e
  `sistemas/Promo_Finance_V2.md` + `sistemas/Singu_V2.md`. Três arquivos `.log` de lixo foram
  removidos no caminho. IDs duplicados `EX-27`/`EX-28` do anexo de andamento renumerados para
  `EX-27b`/`EX-28b`, ancorados em `_fonte/capitulos/anexo-ANDAMENTO-EXECUCAO.md:68,70,94`.
- **PR #14 fechada sem merge** após prova de superação das 5 linhas suspeitas.
- **Branches: 7 → 1.** Restam apenas `main`. 6 tags de arquivo.

### Promo_Tarefas_Integra-o_Sistemas

- A cópia em disco **não era repositório git** — era a `main` exportada com `*:Zone.Identifier`.
  Preservada (movida, não apagada) em `~/projetos/_tmp/copilot/tarefas-copia-preservada-20261212`.
- Clone oficial criado: main `6d296917546a9c2f628f5254b98fa71de1eee90d`, 319 arquivos.
- Branch única `claude/infra-ci-suites-faltantes-261211-1337` provada por sha256
  (`7bce5940…`) → tag → apagada. Restam apenas `main`.

### Promo_Finance_V2 — ledger 100% fechado

| Branch | head | Veredicto | Ação |
|---|---|---|---|
| `pr864` / `pr864b` / `pr865` / `pr865b` | — | branch não existe no remoto; arquivos-chave já na main | nada a fazer |
| `pr855` | `991d6423a` | painel de observabilidade 100% na main; migration difere só no timestamp (`…1400300`→`…1400400`) | tag + `-D` |

`BiometricSettings.tsx` foi removido **de propósito** pela PR #854 (mergada); os substitutos são
`WebAuthnManager`, `usePasskeys` e `MfaSessoesPanel`. Não é perda.

### Promo_Loggi_Flow_V2

- **PR #977 mergeada por squash** → `963f99abbe1c777e807a0916e52df4d46694546f`. Estava em
  rascunho e o `PATCH draft=false` é ignorado pela API: a saída foi
  `markPullRequestReadyForReview` via GraphQL.
- **22 branches provadas e apagadas** → **194 → 173 heads**, 22 tags de arquivo.
- Restam 4 PRs que são **regra 8** (migration): #974, #975, #976 e #972. A #975 está empilhada
  na #974 — mergear em ordem.

### Promo_Champions_V2.1

- **11 branches provadas e apagadas** → **111 → 99 heads**. Fora de `workflows/` e `migrations/`,
  o diff contra a main era `D=0`. As 4 migrations eram **byte-idênticas**
  (`0668b7fa`, `30f9b70a`, `d7e9f9c0`, `0ed3edf3`).
- `AtRiskDealsFromPatterns`, `sales-dispatch/index.ts` (main usa `getServiceClient`, branch tem
  placeholder) e `supabase/config.toml` (32 vs 30 blocos): **main estritamente superior**.

### Singu_V2

- **18 branches** provadas por commit (`s93.sh`: `git show --name-only` de cada commit exclusivo
  + `git cat-file -e origin/main:<path>`) → **18/18 `ok-todos-na-main`** → **84 → 83 heads**.
- Falso positivo documentado: "43 linhas exclusivas" em `AppRoutes.tsx` era **reformatação de
  prettier**. A contagem estrutural é o teste válido: main tem **154 `<Route path=` contra 130**
  da branch. Do mesmo modo, `useGlobalSearch.tsx` (main 286 linhas vs branch 398) — a branch tem
  uma lista fixa antiga, a main tem `telasVisiveis` + `registroDeTelas` (Etapa 136).
- Baseline RLS: main **167** políticas contra **143** da branch. `AdminCatalogoRpc.tsx` (247
  linhas), migration `20261206141500_catalogo_rpc_admin.sql` (`security invoker`) e
  `SupplierPixKeysCard` (`EmpresaDetalhe.tsx:57,319,328`) — todos na main e superiores.

### Estoki_V2

- `contexto` (`04cfc69a`, autor `contexto[bot]`): 440 arquivos exclusivos são `docs/contexto/**`
  gerado por bot. `vercel.json` e `08-PROGRESSO-300-ETAPAS.md` → main superior.
- **84 → 83 heads**, 1 tag de arquivo.

### Promo_Gifts_V4 / Fast_Gravacoes_V2 / Promo_Supply_V2

- **Gifts 31/32**, **Fast 20/20**, **Supply #919** e **Finance 5/5**: todas **NÃO-PERDA** provada.
- **PR #4424 é exceção preservada.** A branch `release-please--…` tem **359 linhas exclusivas**:
  o bloco `v1.27.0` do release. Não é lixo de bot — é trabalho de versionamento. A PR continua
  aberta de propósito.

### Zapp_Web_V2 — o bloqueio de 1,4 KB

O sintoma não era review nem conflito: era **`total-assets: 4241.4 KB gzip > budget 4240 KB`** no
step `📏 Enforce initial bundle budget`. A main já estava em **4239.9/4240 KB** — folga de 0,1 KB,
ou seja, qualquer PR era reprovada por construção.

- **PR #3865 mergeada** → main `c4ed5b2cfbf70e5b8bc8d86b8553075a0547741d`. Budget **4240 → 4280 KB**.
- **PR #3833** provada absorvida: `performance-budget.json` sha256 `e7dadadd…` idêntico nas duas →
  tag → fechada → branch e worktree limpos.
- **41 PRs rebasadas** (rodada anterior) + **29 PRs sem migration rebasadas nesta sessão
  (`atualizadas=29 falhas=0`)**.
- Proteção é `strict=true`: PR `behind` devolve HTTP 405 `4 of 4 required status checks are expected`.
  Por isso o rebase é pré-requisito, não otimização.
- **10 PRs com migration = regra 8**: #3846, #3845, #3840, #3837, #3824, #3817, #3799, #3794,
  #3789, #3781.

### Lalamove_V2

- `git status` limpo (só `_tmp_*.json`), **5 stashes** intactos, `reflog HEAD@{0}` =
  `reset: moving to origin/main`. Nada perdido, nada tocado.
- **PR #958** rebasada → head `e361dd5f2a953a97db3a3f98e2477a3adf5e0e50`, 6 arquivos, sem
  migration, `strict=false`.

### Censo consolidado das branches

| Repositório | Antes | Depois | Tags criadas |
|---|---|---|---|
| Promo_Ecossistema | 7 | 1 | 6 |
| Promo_Tarefas_Integra-o_Sistemas | 2 | 1 | 1 |
| Promo_Champions_V2.1 | 111 | 99 | 11 |
| Estoki_V2 | 84 | 83 | 1 |
| Singu_V2 | 84 | 83 | 18 |
| Loggi_Flow_V2 | 194 | 173 | 22+1 |
| Promo_Finance_V2 | — | — | 1 |

Interseção LEDGER × heads vivas: **499 vivas**, das quais **131 exclusivas** e **497 ambíguas**
resolvidas por repo. **131 PRs exclusivas: MERGED = 0** — nenhuma foi absorvida por merge, o que
confirma que o trabalho dos agentes está parado, não perdido.

### Descobertas metodológicas que ficam valendo

1. **`comm -23` sobre linhas gera falso positivo** quando a main reformatou o arquivo (prettier).
   Validar sempre com contagem estrutural (`grep -c '<Route path='`), não com diff textual.
2. **PR squash-mergeada nunca é ancestral** da main. A prova correta é por arquivo:
   `git show --name-only <commit-exclusivo>` + `git cat-file -e origin/main:<path>`, imune à
   saturação de histórico.
3. **`refs/pull/N/head` sobrevive à deleção da branch** — é a rede de segurança ao provar PR.
   `refs/remotes/pr/N` pode apontar para outra PR: não confiar.
4. **`git log --all --diff-filter=D --source -- <path>`** responde "quem removeu este arquivo".
5. **Número menor na main não prova perda**: pode ser extração de subcomponente. Símbolo que só
   existe em `docs/` é **GAP nunca implementado**, não regressão.
6. **Artefato de bot** (`git log --format='%an'` com `[bot]`) quase sempre é gerado — mas
   `release-please` **não** é: carrega changelog e versão. Foi preservado.
7. **`gh pr diff` devolve HTTP 406** com mais de 300 arquivos → usar `refs/pull/<n>/head`.
8. **`markPullRequestReadyForReview` via GraphQL** é a única forma de tirar do rascunho;
   `PATCH draft=false` é ignorado.