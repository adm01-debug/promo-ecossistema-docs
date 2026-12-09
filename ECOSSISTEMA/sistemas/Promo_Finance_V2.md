# Dossiê — Promo Finance V2 (financeiro, crédito, cobrança, fiscal)

> Levantamento **somente leitura** em 2026-12-06. Repositório lido em `main` @ `1a48b2d38` (2026-12-04, PR #744) e o
> retrato do banco de produção na branch automática `origin/contexto` (`docs/contexto/**`, lida com `git show`, sem
> fetch). Nenhum SQL, MCP de banco, branch ou push. Contagens de linhas vêm do snapshot `docs/contexto/supabase/stats.md`
> e são **aproximadas**.
>
> Legenda: **[REAL]** funciona e tem uso/dado em produção · **[PARCIAL]** código existe mas falta configuração, dado,
> ligação ou só parte do caminho · **[PLANEJADO]** só em plano/decisão · **NÃO VERIFICADO** = sem prova nesta leitura.

---

## 1. Identidade

| Item | Valor | Evidência |
|---|---|---|
| Nome | Promo Finance V2 | `AGENTS.md` |
| Para quem | Departamento Financeiro e Controladoria | servidor `40 - SISTEMAS\Promo Finance\LEIA-ME.txt` |
| Repositório | `~/projetos/Promo_Finance_V2` (GitHub `adm01-debug/Promo_Finance_V2`) | `AGENTS.md` |
| Supabase oficial | `bwwbeyolnnzppeuhgkcd` | `AGENTS.md`, `docs/agentes/sistema.md` |
| URL de produção | `https://app.promo-finance.com` | `docs/agentes/sistema.md` |
| Hospedagem | Vercel, projeto `promo-finance-v2`, time `juca1` | `docs/agentes/sistema.md` |
| Pilha | Vite + React + TS + shadcn + TanStack Query; Supabase (Postgres + RLS + Edge Functions Deno) | `package.json`, `supabase/` |
| Tamanho | 273 tabelas, 114 edge functions, 1.124 migrations, 43 cron jobs ativos | `origin/contexto:docs/contexto/supabase/README.md`, `cron.md` |
| Grau declarado | "~80% pronto", multiempresa (isolamento por `empresa_id` via `empresa_acessivel`) | `AGENTS.md` |
| Grau real de uso | **baixo**: 1 empresa, ~10 clientes, ~20 contas a pagar, ~20 a receber, 6 boletos, 5 NFs; o que tem volume é `analises_credito` (~120) vindo do Champions | `origin/contexto:docs/contexto/supabase/stats.md` |

**Atenção — existe um "terceiro banco" financeiro que é o que a empresa usa hoje.** O *Painel Financeiro* da Atomica
(TIPROMO), em `financeiro.atomicabr.com.br`, roda num Supabase self-hosted na VPS, schemas `financeiro` e `vendas`,
com n8n + Bling v3. Lá estão ~5.256 parcelas de venda (`financeiro.vendas_parcelas`), ~3.281 vendas
(`vendas_unificadas`), ~1.278 NFs (`notas_fiscais`), ~2.960 pagamentos diários (`pagamentos_diarios`), 212 vales e 44
empréstimos (plano `claude-planos-02-Promo_Finance_V2.md`, itens FI-43..45/52/53; memória
`~/Acervo-IA/memorias-claude/Ti01/projects/Painel Financeiro*/overview.md`). O Finance V2 **ainda não substituiu** esse
painel; ele é o destino planejado.

Histórico de gerações (acervo `~/Acervo-IA/sistemas/promo-finance/LEIAME.md`): finance-hub (Lovable) → Promo_Finance_V1
→ Promo_Finance_V2 (atual); em paralelo, TIPROMO/Painel-Financeiro (em produção). Cópias antigas no servidor em
`40 - SISTEMAS\Promo Finance\90 - Código - Versões Antigas` (Lovable, finance-hub, V1, V2).

---

## 2. Papel e fronteiras

**Papel no desenho aprovado pelo dono** (memória `Ti01/areas/ecossistema-sistemas.md`; plano 02, seção "Papel"):
1. Analisar crédito do cliente na 1ª venda (pedido aprovado no Champions → Financeiro aprova/reprova, limite, parcelas).
2. Emitir **boleto** (Asaas) e **NF** (Bling) e **cobrar** atrasados (régua).
3. Ser o **único que paga** fornecedor (decisão **D1**): Compras/Supply pede, Finance autoriza e paga.
4. Contas a receber, contas a pagar, conciliação bancária, fluxo de caixa, DRE, centro de custo.
5. Receber a comissão apurada do Champions (D10) para pagar via DP/Finance.

**O que NÃO é dele:** dono do pedido (é o Champions), cotação/ordem de compra (Supply), frete (Loggi/Lalamove — o
`docs/ADR-001` tira Lalamove do escopo), estoque (Estoki), folha (Departamento Pessoal).

**Fronteiras hoje (o que o código faz de fato):**
- Entrada do Champions: **só crédito** (`credito.solicitado`). Pedido formalizado, faturamento, comissão: **não chegam**.
- Entrada do Supply: **nenhuma**. O pedido de pagamento a fornecedor (`pagamento.solicitado`, FI-10) não existe.
- O Finance tem um módulo **Compras próprio** (`/compras`, tabela `pedidos_compra`) que **concorre com o Supply** (ver §8).
- Muito escopo extra fora do fluxo de venda: Reforma Tributária, SPED, simulação de regimes, PER/DCOMP, SSO/SCIM,
  copilotos de IA (ver §3.3).

---

## 3. Funcionalidades exaustivas

### 3.1 Rotas (telas) — todas, por arquivo

Rotas de `src/App.tsx` + `src/routes/*Routes.tsx`. Papel exigido conforme `docs/MATRIZ_PAPEIS.md` (fonte derivada do
código e travada pelo teste `src/routes/__tests__/matriz-papeis.contract.test.ts`); as demais exigem só login, e a
autorização fina fica no RLS + `user_empresas`.

**Públicas / sistema (`src/App.tsx`)**
| Rota | O que é |
|---|---|
| `/auth`, `/auth/corporate`, `/reset-password` | login (e-mail, SSO corporativo), troca de senha |
| `/contador/:token` | acesso do contador externo por token (`validar-token-contador`) |
| `/status` | página de status |
| `/design-system-debug`, `/__especimes`, `/theme-diagnostics` | só em desenvolvimento |
| `*` | 404 |

**Análise (`analiseRoutes.tsx`)**: `/` (início), `/dashboard`, `/dashboard-empresa`, `/bi`, `/relatorios`, `/expert`
(agente IA), `/bitrix24` (tela da integração Bitrix).

**Financeiro (`financeiroRoutes.tsx`)**
| Rota | Função | Papel |
|---|---|---|
| `/contas-pagar` | contas a pagar | login |
| `/contas-receber` | contas a receber | login |
| `/fluxo-caixa` | fluxo de caixa | login |
| `/conciliacao` | conciliação bancária (OFX/IA) | login |
| `/cobrancas` | cobrança/régua (+ aba WhatsApp `#whatsapp`) | login |
| `/boletos` | boletos | login |
| `/clientes` | clientes | login |
| `/fornecedores` | fornecedores | login |
| `/contas-bancarias` | contas bancárias | login |
| `/aprovacoes` | fila de aprovações (alçada) | admin, financeiro |
| `/financeiro` | painel do módulo | login |
| `/pagamentos-recorrentes` | contas recorrentes | admin, financeiro |
| `/asaas` | painel Asaas | admin, financeiro |
| `/bling` | painel Bling | admin, financeiro |
| `/tesouraria` | tesouraria | admin, financeiro |
| `/metas` | metas | login |
| `/clientes/portal-tokens` | tokens do portal do cliente | login |
| `/clientes/scoring` | score de clientes | login |
| `/clientes/analise-credito` | **Análise de Crédito — 1ª Venda** | admin, financeiro |
| `/compras` | pedidos de compra (módulo próprio) | login |

**Contábil (`contabilRoutes.tsx`)**: `/dashboard-receber`, `/centro-custos`, `/demonstrativos` (DRE + Balanço + Fluxo),
`/contabilidade` (admin, financeiro), `/configuracoes/privacidade`.

**Fiscal (`fiscalRoutes.tsx`)**: `/notas-fiscais`.

**Geral (`geralRoutes.tsx`)**: `/contas-pagar/bloqueios`, `/empresas`, `/alertas`, `/organizacoes`, `/convite/:token`,
`/vendedores`, `/meu-perfil`, `/contratos`, `/simulador-antecipacao`, `/assinatura-digital`, `/comprovante-ocr`,
`/movimentacoes`, `/pix-hub`, `/orcamento-evento`, `/benchmarking`, `/inteligencia`, `/orcamentos`, `/categorias`,
`/style-guide`.

**Reforma tributária (`reformaTributariaRoutes.tsx`)**: `/reforma-tributaria`, `/reforma-tributaria/:tab`,
`/tributario/projecao-reforma`, `/tributario/split-payment`, `/tributario/cashback`.

**Tributário (`tributarioRoutes.tsx`)** — `/tributario` e `/tributario/…`: `consulta-rapida`, `simulacao-regimes`,
`historico-financeiro`, `oportunidades-elisao`, `catalogos-fiscais`, `arquitetura`, `auditoria-overlay`, `dashboard`,
`recomendacao`, `pf-vinculada`, `onboarding`, `certificados-digitais`, `nfe-recebidas`, `sefaz-observabilidade`,
`calculadora`, `conciliacao`, `incentivos`, `auditoria`, `comparativo`, `importacao-xml`, `sped`,
`relatorios-contabeis`, `per-dcomp`, `retencoes`, `fechamento-mensal`, `glossario`, `monofasico`, `folha-encargos`,
`icms-st`, `ipi-iss`, `pis-cofins`, `irpj-csll`, `darf`, `obrigacoes`, `comparativo-conformidade`,
`preferencias-digest`, `observabilidade-digest`.

**Administração (`adminRoutes.tsx`)** — quase todas só `admin`: `/configuracoes`, `/usuarios`, `/audit-logs`,
`/seguranca`, `/integracoes`, `/admin/erros-frontend`, `/admin/telemetria`, `/admin/edge-health`,
`/admin/system-health`, `/admin/sre`, `/admin/bloat-monitor`, `/admin/sso`, `/admin/sso-jit-events`,
`/admin/scim-audit`, `/audit-sso-profile-sync`, `/admin/sso-events`, `/admin/insights-ia` e
`/admin/insights-ia/anomalia/:id` (admin, financeiro), `/admin/compliance`, `/admin/auditoria-ia` (admin, financeiro),
`/configuracoes/filtros-salvos`, `/configuracoes/preferencias`, `/configuracoes/notificacoes/historico`,
`/configuracoes/notificacoes/sino`, `/admin/filtros-compartilhados`, `/admin/api`, `/admin/campos-customizados`.

**Menu lateral** (`src/components/layout/sidebar/sidebarNavGroupsData.ts`, `sidebarFiscalNavGroup.ts`): grupos *Visão
Geral*, *Financeiro* (pagar, receber, movimentações, conciliação, cobranças, fluxo, tesouraria, antecipação, Asaas,
metas, orçamentos, Compras), *Cadastros* (clientes, scoring, análise de crédito, tokens do portal, fornecedores,
vendedores, empresas, contas bancárias, centros de custo, categorias, orçamento de evento, boletos), *Fiscal &
Documentos*, *Administração*. Rotas que existem mas **não estão no menu** (só por link): `/bling`, `/pix-hub`,
`/pagamentos-recorrentes`, `/dashboard`, `/bitrix24`.

### 3.2 Funcionalidades de negócio — estado real

| Função | Estado | O que existe | Evidência |
|---|---|---|---|
| **Análise de crédito 1ª venda** | **[REAL]** | Champions manda `credito.solicitado` → `analises_credito` (~120 linhas). Tela com alertas automáticos, campos manuais (Escavador, consulta financeira), decisão aprovado/reprovado + `limite_aprovado` + `parcelas_max` (até 60) + parecer, callback `credito.decidido` assinado de volta ao Champions; grava `clientes.limite_credito` | `supabase/functions/credito-solicitacao/index.ts:3,59,131-133`; `credito-analise/index.ts:3,107-138,180,201`; `src/pages/clientes/AnaliseCredito.tsx` → `AnaliseCreditoPanel.tsx` |
| Alertas automáticos de crédito | [REAL] | `cnpj_ausente` e `situacao_cadastral` (críticos); `empresa_recente` (<12 meses), `mei`, `capital_menor_que_pedido` (atenção) — dados do CNPJá | `supabase/functions/_shared/credito/regras.ts:48,58,67,75,85` |
| Serasa / Escavador automáticos | [PLANEJADO] | hoje são texto digitado; Serasa é decisão D33 / FI-04 | `credito-analise/index.ts` (ação `atualizar_dados`); plano 02 FI-04 |
| Sinal de 50% para cliente novo; SLA de 2 h úteis | [PLANEJADO] | RN-07 / FI-05 — não há regra no código | plano 02 |
| Validade de 90 dias do limite | [PLANEJADO] | FI-56 | plano 02 |
| **Liberação do pedido** | [PARCIAL] | a liberação é o callback `credito.decidido` — quem trava/libera o pedido é o Champions | `credito-analise/index.ts:117` |
| **Contas a receber** | [PARCIAL] | CRUD, baixa (inclusive automática via extrato), status, etapa de cobrança; ~20 linhas. **Não nasce do pedido** (FI-21 planejado: nasce de `pedido.formalizado`, prazo 21/28 dias da entrega) | `src/pages/ContasReceber*`, `src/components/contas-receber/BaixaAutomaticaDialog.types.ts`; plano 02 FI-21 |
| **Boleto / PIX** | [PARCIAL] | emissão via `asaas-proxy` ação `criar_cobranca` (exige cliente já cadastrado no Asaas); proxy tem 30 ações (cobrança, PIX QR, 2ª via, assinatura, link de pagamento, antecipação, transferência PIX, extrato, saldo). Tabelas `asaas_*` com **0 linhas**, sem `asaas_config` → nunca usado de verdade; FI-24 diz "Asaas em sandbox" | `src/hooks/useBoletos.ts:140-180`; `supabase/functions/asaas-proxy/index.ts:44`; stats.md |
| Boleto via banco (Inter/Sicoob/Cresol) | [PLANEJADO] | "Hoje não existe nenhuma integração com o Inter"; plano de boleto+PIX com mTLS | `docs/agentes/banco-inter-api.md` |
| **NF-e de saída (emissão)** | **simulador** | `src/lib/sefaz-simulator/handlers.ts:29` gera resultado com `Math.random`; telas `NovaNFeForm.tsx:72`, `ContingenciaNFe.tsx:101`. `bling-proxy` tem `criar_nfe`/`enviar_nfe_sefaz`/`gerar_nfe_pedido`, mas tabelas `bling_*` com 0 linhas | `ESTADO_ATUAL.md` (16/08); `supabase/functions/bling-proxy/index.ts:23` |
| NF-e de saída — emissor real de hoje | [REAL, fora do repo] | n8n workflow `kfNhnBZZ50ITnlqk` "Nota Fiscal \| Painel Financeiro" + Bling (3 contas), acionado pelo Painel Financeiro da VPS (FI-35) | plano 02 FI-35; acervo LEIAME (conversas de NF Simples Remessa mai–jun/2026) |
| NF-e de entrada (recepção SEFAZ DF-e) | [PARCIAL] | `sefaz-dfe-puxar` faz SOAP real com certificado de `empresas_certificados` — tabela **0 linhas**; `nfe_recebidas` ~30 linhas; manifestação `sefaz-manifestar`; cron a cada 15 min | `supabase/functions/sefaz-dfe-puxar/index.ts:175-181`; cron.md |
| **Cobrança de atrasados (régua)** | [PARCIAL] | cron diário `executar-regua-cobranca` (12h UTC) + `processar-fila-cobrancas` (fila com `FOR UPDATE SKIP LOCKED`); envio por WhatsApp (Evolution) e e-mail; `fila_cobrancas`, `acordos_parcelamento`, `negativacoes`, `protestos` com **0 linhas**; auditoria de drift achou escrita em colunas inexistentes de `execucoes_cobranca`/`fila_cobrancas` | `executar-regua-cobranca/index.ts`; `processar-fila-cobrancas/index.ts`; `docs/agentes/auditoria-drift-banco-2026-11-17.md` |
| Faixas da régua do Bitrix; inadimplência N=15 dias | [PLANEJADO] | FI-27, FI-51 / RN-09 | plano 02 |
| **Contas a pagar** | [PARCIAL] | CRUD, recorrentes (cron `gerar-contas-recorrentes`), vencidas (cron `marcar-contas-vencidas`), alertas de vencimento, bloqueios (`/contas-pagar/bloqueios`); ~20 linhas | cron.md; `geralRoutes.tsx` |
| **Autorização de pagamento (alçada)** | [REAL no banco, sem uso] | trigger `trg_contas_pagar_alcada_aprovacao` exige aprovação acima da menor faixa ativa de `configuracoes_aprovacao` (hoje R$ 5.000) com quórum `aprovadores_obrigatorios`; RPC `aprovar_solicitacao_pagamento` bloqueia autoaprovação; `fn_valida_aprovacao_pedido_compra` aplica segregação de funções | `supabase/migrations/20261129061500_alcada_aprovacao_contas_pagar.sql`, `20261130150000_*`, `20261130160000_*` |
| Faixa R$ 3.000 para fornecedor; antifraude chave PIX | [PLANEJADO] | FI-07, FI-06 | plano 02 |
| **Pagamento a fornecedor pedido pelo Supply** | [PARCIAL] | **Corrigido em 09/12/2026 (v1.6):** não é mais "nada no código". Medido em produção (`bwwbeyolnnzppeuhgkcd`, `pg_proc`): a caixa de entrada do barramento já trata **5 tipos** — `pagamento.solicitado` (com recusa de origem que não seja `supply`/`promo_supply`, FI-10), `triagem.aprovada`/`triagem.ok`, `recebimento.conferido` e `coleta.liberada`, pela `private.processar_evento_recebido` → `private.processar_pagamento_solicitado` / `private.liberar_parcelas` (FI-11, parcelas com gatilho, com trava por OC). O que falta é **operação**: o despachante e o recebedor nunca foram publicados (montados em 09/12, ANDAMENTO EX-93) e `evento_destinos` tem **0 rotas**, logo nada chega. Asaas pagar (FI-12) e o evento "pago" de volta (FI-14) seguem sem código | plano 02; ANDAMENTO EX-93 |
| **Comissão de vendedor** | [PLANEJADO] | não há tabela de comissão; `/vendedores` cadastra 5 vendedores. D10: Champions apura e manda `comissao.apurada` | stats.md; plano 02 |
| **Conciliação bancária** | [PARCIAL] | importação OFX (`src/lib/ofx-parser.ts`, `ImportarExtratoDialog.tsx`), sugestões por IA (`conciliacao-ia`), regras, histórico, divergências, retroativa; `extrato_bancario` ~20 linhas, 8 contas bancárias; `conciliacoes` default `em_andamento` | `src/components/conciliacao/*`; `src/hooks/useConciliacao*.ts` |
| Open Finance | [PARCIAL/sandbox] | endpoints sandbox BB/Itaú/Bradesco; `open_finance_consents` 0 linhas | `supabase/functions/open-finance/index.ts:1,239-252` |
| **DRE / Balanço** | [PARCIAL] | `/demonstrativos` calcula por competência a partir de `partidas_contabeis` + contas pagar/receber (`useDemonstrativosContabeis.ts:50`; `src/lib/contabilidade/demonstrativos-competencia`); `lancamentos_contabeis` ~50, `plano_contas` ~10. A edge `gerar-dre-tributaria` é **stub determinístico** | `src/pages/Demonstrativos.tsx:12-13`; `gerar-dre-tributaria/index.ts` |
| **Centro de custo** | [PARCIAL] | tela `/centro-custos`, `centros_custo` 8 linhas | `src/hooks/useCentrosCusto.ts` |
| Fluxo de caixa / tesouraria / antecipação | [PARCIAL] | telas e hooks (`useFluxoCaixa.ts`); simulador de antecipação usa Asaas | `src/hooks/useFluxoCaixa*.ts` |
| Compras (módulo próprio) | [PARCIAL, conflitante] | `pedidos_compra` (6 linhas) com status rascunho/pendente_aprovacao/aprovado/recebido/cancelado, RLS por `user_id` | `src/pages/Compras.tsx`, `components/compras/PedidoCompraForm`, `DetailDialog` |
| Tributário / Reforma / SPED | [PARCIAL] | ~40 telas; SPED ECD/ECF/Contribuições geram arquivos; simuladores de regime; vários "stub determinístico" (DRE tributária, heatmap, benchmark) | edges `gerar-sped-*`, `simular-*`, `decidir-regime`, `gerar-heatmap-tributario` |
| Portal do contador | [PARCIAL] | convite + token (`convidar-contador`, `validar-token-contador`, `/contador/:token`) | edges citadas |
| Patrimônio | [PLANEJADO] | FI-59; plano 19 `claude-planos-19-Patrimonio_Finance_V2.md` | acervo |

### 3.3 Edge functions — todas (114), uma linha cada

Fonte: `supabase/functions/*/index.ts` (primeiro comentário de cada arquivo) e nome. Agrupadas por assunto.

**Crédito e clientes**
- `credito-solicitacao` — recebe `credito.solicitado` do Champions (HMAC), cria `analises_credito`, liga cliente por CNPJ/e-mail, consulta CNPJá.
- `credito-analise` — listar / atualizar dados manuais / decidir / reenviar callback `credito.decidido` ao Champions.
- `cnpja-lookup` — consulta CNPJ no CNPJá.

**Cobrança, boleto, bancos**
- `asaas-proxy` — proxy autenticado para a API Asaas (30 ações: cobrança, PIX, 2ª via, antecipação, transferência, extrato…).
- `asaas-webhook` — recebe eventos do Asaas (só POST, token).
- `executar-regua-cobranca` — executa a régua de cobrança (cron diário).
- `processar-fila-cobrancas` — consome a fila de cobranças (lock `SKIP LOCKED`).
- `open-finance` — endpoints Open Finance (sandbox).
- `conciliacao-ia` — sugere casamentos de extrato com títulos por IA.
- `conciliacao-proxy` — proxy autenticado para RPCs de conciliação (SECURITY DEFINER).

**Bling, NF-e, SEFAZ**
- `bling-proxy` — proxy para API Bling v3 (≈100 ações: contatos, produtos, pedidos, pedido de compra, contas pagar/receber, NF-e/NFC-e, estoque, logística).
- `bling-webhook` — recebe eventos do Bling (assinatura no corpo bruto).
- `sefaz-dfe-dispatcher` — agenda a puxada de DF-e por empresa (cron 15 min).
- `sefaz-dfe-puxar` — baixa NF-e recebidas na SEFAZ (SOAP + certificado A1).
- `sefaz-manifestar` — manifestação do destinatário (ciência/confirmação/desconhecimento).
- `nfe-upload-certificado` — guarda certificado digital da empresa.
- `nfe-vinculo-proxy` — proxy para RPCs `nfe_*` (vincular NF a título).
- `guardar-xml-nfe-autorizada` — guarda XML de NF-e autorizada (plano RT/RFB etapa 55).
- `processar-nf-ocr` — OCR de nota fiscal em imagem/PDF.
- `analyze-document` — IA lê documento enviado.
- `upload-anexo` — upload de anexos.

**Bitrix24 / n8n / externos**
- `bitrix24-sync` — sincroniza com Bitrix24 (token do banco).
- `bitrix24-webhook` — recebe eventos nativos do Bitrix24.
- `sincronizar-anomalia-bitrix24` — leva anomalia detectada para o Bitrix24.
- `enviar-bitrix24-tributario` — envia dado tributário ao Bitrix24.
- `log-sped-bitrix24` — registra SPED no Bitrix24.
- `sync-profile-to-bitrix` — sincroniza perfil do usuário com Bitrix24.
- `n8n-dispatch` — roteia eventos para workflows n8n (filtro por risco).
- `n8n-callback` — recebe retorno do n8n e grava no banco.
- `external-data` — lê o CRM "Gestão de Clientes" (`pgxfvjmuubtbowutlide`, só leitura).
- `mcp-query` — gateway do MCP Worker do Promo Finance.
- `whatsapp-webhook` — recebe mensagens WhatsApp (Evolution).
- `whatsapp-ia-proativo` — IA que dispara mensagens de cobrança/relacionamento.
- `whatsapp-ai-analyzer` — IA analisa conversas de WhatsApp.

**Contabilidade, DRE, análise**
- `contabilizar-evento` — gera lançamento contábil a partir de evento financeiro.
- `categorizar-despesa` — IA sugere categoria da despesa.
- `gerar-dre-tributaria` — DRE tributária (stub determinístico).
- `analise-fluxo-ia` — IA analisa fluxo de caixa.
- `analise-preditiva` — previsão financeira por empresa.
- `executar-analise-preditiva` — roda a análise preditiva de uma empresa.
- `detectar-anomalias-financeiras` — detecta anomalias (cron).
- `relatorio-diario-anomalias` — relatório diário por tipo de anomalia.
- `gerar-resumo-financeiro-diario` — resumo diário por empresa.
- `gerar-resumo-executivo-semanal` — resumo executivo semanal.
- `gerar-acoes-recomendadas` — ações recomendadas por empresa.
- `insights-relatorio` — insights de IA em relatórios.
- `executar-relatorios` — gera relatórios agendados.
- `gerar-relatorio-anual` — relatório anual.
- `benchmarking-setorial` — benchmark setorial por IA.
- `comparar-benchmark-setorial` — comparação de benchmark (stub).
- `expert-agent` — agente especialista (IA).
- `copilot-global` — copiloto de IA do app.

**Tributário / Reforma / SPED**
- `consulta-tributaria` — consulta tributária.
- `copilot-tributario` — chat IA tributário com ferramentas.
- `calculo-iva` — alíquotas de transição CBS/IBS.
- `projecao-reforma` — projeção da Reforma Tributária.
- `prever-carga-tributaria` — previsão de carga (determinística).
- `simular-simples` / `simular-presumido` / `simular-real` — simulam regimes.
- `decidir-regime` — recomenda regime.
- `gerar-heatmap-tributario` — heatmap (stub).
- `gerar-alertas-tributarios` — alertas tributários (cron diário).
- `gerar-pdf-tributario` — PDF tributário.
- `enviar-relatorios-tributarios-agendados` — envia relatórios tributários.
- `executar-fechamento-tributario` — fechamento tributário mensal.
- `verificar-conformidade-fiscal` — 8 checagens e nota 0–100.
- `gerar-snapshots-conformidade` — fotos periódicas de conformidade.
- `enviar-digest-conformidade` — e-mail de alertas de conformidade.
- `overlay-rejeicoes-auditoria` — auditoria de rejeições de catálogo fiscal.
- `reprocessar-creditos-ibscbs` — reprocessa créditos IBS/CBS.
- `sync-aliquota-referencia`, `sync-catalogo-cclasstrib`, `sync-catalogo-ncm-nbs`, `sync-fundamentacao-legal` — sincronizam catálogos fiscais.
- `gerar-sped-ecd` / `gerar-sped-ecf` / `exportar-sped-contribuicoes` — arquivos SPED.
- `gerar-pacote-evidencias` — pacote de evidências para auditoria.

**Usuários, acesso, segurança**
- `aceitar-convite`, `convidar-usuario`, `enviar-convite-organizacao`, `convidar-contador`, `validar-token-contador` — convites e acesso do contador.
- `api-keys-manage` — chaves de API.
- `sso-initiate`, `sso-callback`, `sso-logout`, `sso-test-login`, `sso-validate-config`, `sso-generate-metadata` — SSO/SAML.
- `scim-server` — SCIM 2.0 (provisionamento de usuários).
- `validate-ip-geo` — valida IP/país.
- `processar-solicitacao-lgpd` — pedidos LGPD.

**Alertas, notificação, operação**
- `gerar-alertas`, `gerar-alertas-dispatcher`, `enviar-alerta-email`, `send-device-alert`, `send-push-notification`, `get-vapid-key`, `notify-saved-filter`, `notify-performance-alert`, `digest-silenciamentos-erro` — alertas e notificações.
- `health`, `monitor-health`, `calcular-health-score-operacional`, `calcular-slo-metrics-diario`, `monitorar-erros-frontend`, `ci-security-gate-log`, `compare-schemas` — saúde e observabilidade.
- `webhook-retry-worker`, `webhook-replay`, `webhook-simulator` — reenvio/replay/simulação de webhooks.
- `get-mapbox-token` — token público do Mapbox.

### 3.4 Tabelas principais (de 273) e volume

| Assunto | Tabelas (linhas aprox.) |
|---|---|
| Crédito | `analises_credito` (~120), `clientes` (~10, com `limite_credito`) |
| Receber/cobrança | `contas_receber` (~20), `boletos` (6), `fila_cobrancas` (0), `execucoes_regua_cobranca`, `acordos_parcelamento` (0), `parcelas_acordo`, `negativacoes` (0), `protestos` (0) |
| Pagar/aprovação | `contas_pagar` (~20), `solicitacoes_aprovacao`, `configuracoes_aprovacao`, `fornecedores` |
| Compras (próprio) | `pedidos_compra` (6) |
| Fiscal | `notas_fiscais` (5), `nfe_recebidas` (~30), `empresas_certificados` (0), `darfs`, `retencoes_fonte`, `fechamentos_tributarios`, `per_dcomp` |
| Banco | `contas_bancarias` (8), `extrato_bancario` (~20), `transacoes_bancarias`, `conciliacoes`, `open_finance_consents` (0) |
| Contábil | `plano_contas` (~10), `lancamentos_contabeis` (~50), `partidas_contabeis`, `centros_custo` (8) |
| Integrações | `asaas_*` (0), `bling_*` (0), `bitrix_*` (0), `bling_sync_logs`, `webhooks_log` |
| Pessoas/empresa | `empresas` (1), `user_empresas`, `user_roles`, `vendedores` (5), `organizacoes` |

Drift grave: **188 de 272 tabelas** com colunas divergentes entre código e banco; **39 escritas em coluna inexistente**
(inclui trilha do Asaas, `execucoes_cobranca`, `fila_cobrancas`) — `docs/agentes/auditoria-drift-banco-2026-11-17.md`.
NÃO VERIFICADO quanto disso já foi corrigido depois de 17/11.

---

## 4. Ciclo de vida e estados (todos os enums/status)

Fonte: `origin/contexto:docs/contexto/regras/07-REGRAS-DE-NEGOCIO.md` (CHECKs e enums do banco real). "livre" = coluna
texto sem CHECK.

### 4.1 Crédito
| Tabela.coluna | Valores |
|---|---|
| `analises_credito.status` | `pendente` → `em_analise` → `aprovado` \| `reprovado` |
| `analises_credito.callback_status` | `pendente`, `enviado`, `falhou`, `nao_aplicavel` |

Ciclo: Champions envia → `pendente` (alertas calculados) → analista preenche dados → `decidir` grava `aprovado` ou
`reprovado` + limite + parcelas → callback `credito.decidido` (`callback_status` = `enviado` ou `falhou`; botão
"Reenviar ao Champions").

### 4.2 Títulos (receber, pagar, boleto)
| Tabela.coluna / tipo | Valores | Default |
|---|---|---|
| `contas_receber.status` | `pendente`, `parcial`, `pago`, `recebido`, `vencido`, `atrasado`, `em_acordo`, `cancelado` | — |
| `contas_receber.etapa_cobranca` | livre (o enum `etapa_cobranca` existe: `preventiva`, `lembrete`, `cobranca`, `negociacao`, `juridico`) | — |
| `contas_pagar.status` | `pendente`, `parcial`, `pago`, `vencido`, `cancelado` | `pendente` |
| `boletos.status` | `pendente`, `enviado`, `pago`, `vencido`, `cancelado` | `'emitido'` (**fora do CHECK — inconsistência**: insert sem status falha) |
| enum `status_pagamento` | `pago`, `pendente`, `vencido`, `parcial`, `cancelado`, `atrasado` | — |
| enum `tipo_cobranca` | `boleto`, `pix`, `transferencia`, `cartao`, `debito_automatico`, `dinheiro`, `cheque` | — |
| `acordos_parcelamento.status` | livre | `ativo` |
| `parcelas_acordo.status` | livre | `pendente` |
| `negativacoes.status` / `protestos.status` | livre | `ativo` |

### 4.3 Cobrança
| Tabela | Valores |
|---|---|
| `fila_cobrancas.status` | `pendente`, `enviado`, `falhou`, `cancelado` |
| `execucoes_regua_cobranca.status` | `processando`, `sucesso`, `erro`, `falha`, `ignorado` |

### 4.4 Aprovação e compras
| Tabela | Valores | Default |
|---|---|---|
| `solicitacoes_aprovacao.status` | livre | `pendente` |
| `pedidos_compra.status` | livre (UI usa `rascunho`, `pendente_aprovacao`, `aprovado`, `recebido`, `cancelado`) | `rascunho` |

### 4.5 Fiscal
| Tabela / tipo | Valores | Default |
|---|---|---|
| `notas_fiscais.status` | livre | `emitida` |
| enum `status_nfe` | `autorizada`, `pendente`, `cancelada`, `denegada`, `inutilizada` | — |
| `nfe_recebidas.manifestacao_status` | `pendente`, `ciencia`, `confirmada`, `desconhecida`, `nao_realizada` | — |
| enum `sefaz_ambiente` | `homologacao`, `producao` | — |
| `darfs.status` | `gerado`, `pago`, `vencido`, `cancelado` | — |
| `retencoes_fonte.status` | `pendente`, `recolhido`, `compensado`, `cancelado` | — |
| `fechamentos_tributarios.status` | `aberto`, `em_revisao`, `fechado`, `reaberto` | — |
| `per_dcomp.status` | 7 valores (ver 07-REGRAS) | — |

### 4.6 Banco, integração, IA
| Tabela / tipo | Valores | Default |
|---|---|---|
| `conciliacoes.status` | livre | `em_andamento` |
| `transacoes_bancarias.status` | livre | `pendente` |
| `bling_sync_logs.status` | `pendente`, `executando`, `sucesso`, `parcial`, `erro` | — |
| `webhooks_log.status` | `pending`, `processing`, `success`, `failed`, `retrying`, `dead` | — |
| enum `status_anomalia` | `nova`, `investigando`, `falso_positivo`, `confirmada` | — |

### 4.7 Alçada de pagamento (regra do banco)
`contas_pagar` acima do menor limite ativo em `configuracoes_aprovacao` (hoje R$ 5.000) não pode ir a `pago` sem
`solicitacoes_aprovacao` aprovada pelo quórum (`aprovadores_obrigatorios`); quem criou não aprova
(`20261129061500_alcada_aprovacao_contas_pagar.sql`, `20261130150000_*`). NÃO VERIFICADO se há faixas cadastradas além da
de R$ 5.000 em produção.

---

## 5. Perfis / papéis

Enum `app_role` no banco: `admin`, `financeiro`, `operacional`, `visualizador`, `contador`, `viewer`, `manager`,
`operator` (os três últimos são legado em inglês). Definições (`docs/MATRIZ_PAPEIS.md`):

| Papel | O que faz | Escopo |
|---|---|---|
| `admin` | administra tudo; **global** (sem empresa em `user_roles`) | plataforma |
| `financeiro` | opera e aprova lançamentos, conciliação, cobrança, crédito | empresa (`user_empresas`) |
| `operacional` | cadastros e movimentações sem aprovação; pode **criar** pedido de aprovação | empresa |
| `visualizador` | só leitura | empresa |
| `contador` | leitura do contador externo (proposto) | empresa |

Papéis de organização (outra camada): `RESPONSAVEL`, `ADMIN`, `MEMBRO` (`src/hooks/useOrganizacoes.ts`).
RLS de `solicitacoes_aprovacao`: INSERT para admin/financeiro/operacional; UPDATE só admin/financeiro (07-REGRAS).
Problema registrado: `has_role()` não olha empresa → admin de uma empresa é admin de todas (`docs/ADR-003-PAPEIS-POR-EMPRESA.md`, status "proposto").

---

## 6. Integrações (entrada e saída)

| Parceiro | Direção | Como | Estado | Evidência |
|---|---|---|---|---|
| **Promo Champions** | entra | `credito.solicitado` → `credito-solicitacao` (HMAC `x-webhook-signature`, segredo `CHAMPIONS_CREDITO_WEBHOOK_SECRET`) | **[REAL]** (~120 análises) | `credito-solicitacao/index.ts:9,59` |
| Promo Champions | sai | `credito.decidido` → URL `CHAMPIONS_CREDITO_CALLBACK_URL` (assinado) | **[REAL]** | `credito-analise/index.ts:107-138` |
| Promo Champions | entra | `pedido.formalizado` (nasce conta a receber), `comissao.apurada` | [PLANEJADO] FI-21, D10 | plano 02 |
| **Promo Supply** | entra/sai | `pagamento.solicitado` → Finance; `pagamento.efetuado` → Supply | [PLANEJADO] FI-10/14 | plano 02; Supply não tem produtor (ver dossiê Supply) |
| **Asaas** | sai/entra | `asaas-proxy` (API) + `asaas-webhook` | [PARCIAL] — 0 linhas, sandbox (FI-24); FI-25: código de uma integração Asaas antiga provavelmente num Worker Cloudflare, não localizado | `asaas-proxy/index.ts:44` |
| **Bling v3** | sai/entra | `bling-proxy` + `bling-webhook` | [PARCIAL] — 0 linhas | `bling-proxy/index.ts:23` |
| Bling via n8n (Painel VPS) | sai | workflow `kfNhnBZZ50ITnlqk` emite NF | [REAL, fora deste repo] | plano 02 FI-35 |
| **SEFAZ** | entra | DF-e (NF-e recebidas) + manifestação | [PARCIAL] — sem certificado cadastrado | `sefaz-dfe-puxar/index.ts:175-181` |
| SEFAZ (emissão própria) | sai | simulador | [simulador] | `src/lib/sefaz-simulator/handlers.ts:29` |
| **Bitrix24** | ida e volta | `bitrix24-sync`, `bitrix24-webhook`, envio de anomalia/tributário/SPED/perfil | [PARCIAL] — `bitrix_*` 0 linhas; Bitrix será aposentado | edges citadas |
| **n8n** | ida e volta | `n8n-dispatch`, `n8n-callback` | NÃO VERIFICADO se há workflow ligado | edges citadas |
| WhatsApp (Evolution) | ida e volta | `whatsapp-webhook`, `whatsapp-ia-proativo` | NÃO VERIFICADO em produção | edges citadas |
| CNPJá | sai | `cnpja-lookup` e dentro do crédito | [REAL] (usado na análise) | `credito-solicitacao/index.ts` |
| Escavador / Serasa | sai | — | [PLANEJADO] D33/FI-04 | plano 02 |
| Open Finance | entra | sandbox BB/Itaú/Bradesco | [PARCIAL] | `open-finance/index.ts:239-252` |
| Banco Inter / Sicoob / Cresol / Transfeera / Celcoin | — | — | [PLANEJADO] | `docs/agentes/banco-inter-api.md`; servidor `03 - APIs e Integrações\00 - API - Bancos` |
| VINDI | — | nenhuma referência no código nem no plano 02 (grep `vindi` só acha "reivindica"/"Indicator") | não existe | `grep -ri vindi` em `src/`, `supabase/`, `docs/` |
| Supabase CRM "Gestão de Clientes" `pgxfvjmuubtbowutlide` | entra (só leitura) | `external-data` | [PARCIAL] — NÃO VERIFICADO uso | `AGENTS.md:22`; `Visao_V2/AGENTS.md:100` |
| Estoki, Design, Loggi, Lalamove | — | nenhuma | — | — |

Mapa de bancos × empresas do grupo (planilha do servidor `02 - Planos e Análises\000 - Tarefas - Washington\…\000 -
Automação - Bancos - Washington.xlsx`, aba "BANCOS x EMPRESAS"): **Sicoob, Inter e Asaas** nas 3 empresas (Brasil
Marcas, João Rosa, Joaquim Rosa); **Transfeera** só na Brasil Marcas; Sicredi, Cresol, Celcoin, PicPay etc. listados
sem marcação. Aba "AJUSTES" lista o que se queria automatizar: emissão de boletos, pagamento de boletos, PIX
automático/agendado, movimentação bancária → centro de custo/plano de contas, "VPS segura separada", criptografia.

---

## 7. Linha do tempo no processo (onde o Finance entra no pedido)

```
Champions: orçamento aprovado pelo cliente
  │
  ├─(1) credito.solicitado ──────────────► FINANCE: análise de crédito (1ª venda)        [REAL]
  │                                         alertas CNPJá → analista → aprovado/reprovado
  ◄─(2) credito.decidido (limite, parcelas) ─┘                                            [REAL]
  │
  ├─(3) formalização do pedido no Champions
  │     └─ pedido.formalizado ───────────► FINANCE: nasce conta a receber (21/28 d)     [PLANEJADO FI-21]
  │
  ├─(4) Compras (Supply) e Design (OS) trabalham; material fabricado: OS fecha antes da compra
  │     └─ pagamento.solicitado ─────────► FINANCE: alçada/aprovação → paga fornecedor  [PLANEJADO FI-10..14]
  │                                         (hoje: alçada existe só dentro de contas_pagar do Finance)
  │     ◄─ pagamento.efetuado ───────────┘                                               [PLANEJADO]
  │
  ├─(5) faturamento: FINANCE emite NF (Bling) + boleto (Asaas/banco) e envia ao cliente
  │       hoje: NF via n8n+Bling do Painel da VPS [REAL fora]; no V2 é simulador; boleto Asaas [PARCIAL]
  │
  ├─(6) cobrança: régua (lembrete → cobrança → negociação → jurídico), acordo, protesto  [PARCIAL, 0 uso]
  │
  ├─(7) baixa/conciliação: extrato OFX/Open Finance → casamento → título pago           [PARCIAL]
  │
  └─(8) comissão: comissao.apurada do Champions → pagamento                              [PLANEJADO D10]
       fechamento: DRE/centro de custo/SPED                                              [PARCIAL]
```

Pipeline de referência do dono para "Contas a Receber — Boleto" (servidor `01 - Ideias e Requisitos\Departamento -
Financeiro\Pipeline - Contas a Receber - Boleto.xlsx`): gatilho anterior *Comercial/Closer/Pós-venda* → 1 escolher
forma de pagamento (boleto / transferência) → 3 validar dados de faturamento (*verificar se possui pedido de compra do
cliente*) → 4 escolher CNPJ emissor (nosso) → 5 emitir NF automática ou manual → 6 NF emitida → 7 escolher conta
bancária → 8 emitir boletos automático (API do banco) ou manual → 9 boletos emitidos → 10 enviar ao cliente NF +
boletos + pedido de compra (e-mail + WhatsApp automáticos) → 11 validar recebimento com o cliente. **Nada disso está
automatizado ponta a ponta no V2.**

---

## 8. Planejado e não feito; conflitos

### 8.1 Planejado (plano `claude-planos-02-Promo_Finance_V2.md`, FI-01..73) e não feito
- FI-04 Serasa/Escavador automáticos (D33); FI-05 SLA 2 h úteis + sinal 50% (RN-07); FI-06 antifraude PIX; FI-07
  faixa R$ 3.000 fornecedor; FI-56 validade do limite 90 dias.
- FI-10/11/12/14 pagamento a fornecedor pedido pelo Supply, parcelado com gatilho, pago via Asaas, aviso de volta.
- FI-21 conta a receber nascendo de `pedido.formalizado`; FI-28 boleto 14 dias à vista, até 3x só acima de R$ 5 mil
  (RN-10).
- FI-24/25/26 Asaas em produção + webhook; FI-27 régua com faixas do Bitrix; FI-51 inadimplência N=15 dias (RN-09).
- FI-33 `modo_fiscal` (D16); FI-35 emissor único n8n+Bling (3 contas); FI-37 evento `nf.autorizada`; FI-38 janela de
  cancelamento 24 h.
- FI-43..53 migração do Painel Financeiro da VPS (schemas `financeiro`/`vendas`) para o V2; FI-49 três empresas.
- Comissão (D10); Patrimônio (FI-59, plano 19); integração Inter/Sicoob (`docs/agentes/banco-inter-api.md`).
- Pendências fora da main: 4 trabalhos, PRs #478 e #479 (`~/projetos/_docs/Promo_Finance_V2/MAPA-INTEGRACAO.md`).

### 8.2 Conflitos
1. **Dois sistemas financeiros.** O que fatura e controla parcelas hoje é o Painel Financeiro da VPS (milhares de
   linhas); o V2 tem dados de teste/poucos. Qualquer manual que diga "o Finance emite NF" precisa dizer **qual**.
2. **Compras duplicado.** Finance tem `pedidos_compra` próprio (`src/pages/Compras.tsx`), e o Supply tem `pedidos` +
   `pagamentos` + trigger que cria conta a pagar na entrega (`auto_create_pagamento_on_delivery`). Pela D1 só o
   Finance paga e só o Supply compra — os dois módulos atravessam a fronteira.
3. **Alçada em dois lugares.** Finance: alçada R$ 5.000 em `contas_pagar`. Supply: `approval_workflows`/`approval_rules`
   (0 regras). D37 fala de homologação provisória com teto R$ 5.000 no Supply. Falta decidir qual alçada vale para o
   pagamento ao fornecedor.
4. **NF de emissão é simulador** no V2, mas há telas que parecem reais (`NovaNFeForm`, `ContingenciaNFe`) — risco de
   alguém "emitir" sem efeito fiscal.
5. **`boletos.status` default `emitido` fora do CHECK** — gravação sem status explícito falha.
6. **Drift de banco** (188/272 tabelas) e escrita em colunas inexistentes na cobrança/Asaas.
7. **Escopo inflado**: ~40 telas tributárias, SSO/SCIM, copilotos, benchmark — enquanto o básico do fluxo (receber do
   pedido, pagar a pedido do Supply, boleto real, NF real) não existe.
8. **Admin global** por construção (ADR-003 proposto, não decidido).

---

## 9. Equivalente no Bitrix24

| SPA Bitrix24 (entityTypeId) | Assunto | Vai para | Evidência |
|---|---|---|---|
| 1136 | Contas a Pagar | `contas_pagar` + alçada | plano 02 FI-62..73 |
| 1238 | Contas a Receber / Boleto | `contas_receber` + `boletos` | plano 02 |
| 1474 / 1470 | Nota Fiscal | `notas_fiscais` (+ Bling) | plano 02 |
| 2006 | Análise de Cadastro (crédito) | `analises_credito` | plano 02 |
| 1674, 1878, 1752, 1946, 1140, 1428, 2002, 1338, 1246, 1782, 1786, 1790, 2268 | demais SPAs financeiros listados no plano (vales, conciliação, faturamento etc.) | ver tabela FI-62..73 | plano 02 |

Material do servidor sobre o Bitrix financeiro: `01 - Ideias e Requisitos\00 - Financeiro\Financeiro - Bitrix24.xlsx`
(só links de vídeo de pipeline), `02 - Planos e Análises\Automação - Conciliação - Bancária.xlsx` (colunas da
conciliação: data, operação, banco/titular, valor, favorecido, nome fantasia, custo×despesa, grupo, categoria,
complemento; nota "catalogar todos os campos criados — conciliação bancária — Bitrix24"; "treinar IA com 6 meses de
movimentações"), `03 - APIs e Integrações\API - Bling\Requisitos - API - Bitrix + Bling.xlsx` (integração Bitrix↔Bling
via n8n nas 3 licenças Bling: cadastros, faturas/orçamentos/pedido de compra, contas a pagar/receber, emissão de NF).
O Bitrix24 será aposentado (arquitetura aprovada).

---

## 10. Fontes

**Repositório `~/projetos/Promo_Finance_V2`**: `AGENTS.md`; `ESTADO_ATUAL.md` (16/08, desatualizado);
`docs/agentes/sistema.md`; `docs/agentes/banco-inter-api.md`; `docs/agentes/auditoria-drift-banco-2026-11-17.md`;
`docs/MATRIZ_PAPEIS.md`; `docs/ADR-001*`, `docs/ADR-002*`, `docs/ADR-003-PAPEIS-POR-EMPRESA.md`; `src/App.tsx`;
`src/routes/*Routes.tsx`; `src/components/layout/sidebar/sidebarNavGroupsData.ts`, `sidebarFiscalNavGroup.ts`;
`src/pages/clientes/AnaliseCredito.tsx`; `src/pages/Compras.tsx`; `src/pages/Demonstrativos.tsx`;
`src/hooks/useBoletos.ts`, `useDemonstrativosContabeis.ts`, `useCentrosCusto.ts`, `useConciliacao*.ts`;
`src/lib/sefaz-simulator/handlers.ts`; `src/lib/ofx-parser.ts`; `supabase/functions/*/index.ts` (114);
`supabase/functions/_shared/credito/regras.ts`, `schemas.ts`; migrations `20261129061500_*`, `20261130150000_*`,
`20261130160000_*`.
**Branch `origin/contexto`**: `docs/contexto/regras/07-REGRAS-DE-NEGOCIO.md`, `docs/contexto/supabase/README.md`,
`stats.md`, `cron.md`.
**Acervo**: `~/Acervo-IA/sistemas/promo-finance/LEIAME.md`; `~/Acervo-IA/memorias-claude/Ti01/projects/Painel
Financeiro/overview.md` e `Painel Financeiro e Compras/overview.md`; `~/Acervo-IA/memorias-claude/Ti01/areas/
ecossistema-sistemas.md`; `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/
claude-planos-02-Promo_Finance_V2.md` e `claude-planos-19-Patrimonio_Finance_V2.md`;
`~/projetos/_docs/Promo_Finance_V2/MAPA-INTEGRACAO.md`.
**Servidor** `\\192.168.1.200\Gestão\40 - SISTEMAS\Promo Finance` (só listagem + LEIA-ME + planilhas de planejamento;
`04 - Dados`, `05 - Credenciais`/`_Credenciais`, certificados e o arquivo de credenciais sandbox do Asaas **não** foram
abertos): `01 - Ideias e Requisitos` (00 - Financeiro; Departamento - Controladoria; Departamento - Financeiro com
Conciliação Bancária, CP, CR, Faturamento, Auditoria; Funcionalidades/INVENTARIO_FUNCIONALIDADES.md), `02 - Planos e
Análises` (Automação Conciliação Bancária, Fluxograma-Financeiro.jpg, Portal_Promo_Doc_BPMN.pdf, Tarefas Caio — API
Bitrix/Consulta/CNPJá, Tarefas Washington — Automação Bancos, Automação Solicitação Vale), `03 - APIs e Integrações`
(Bancos: Inter, Cresol/CNAB, Sicoob; Bling v2/v3; Consulta Judicial; Consulta Restrições Cartório — lista de APIs de
risco de crédito: RTD Brasil, Serpro CartórioData, CNJ DataJud, IEPTB/protestos, Direct Data/TRT; Asaas), `90 -
Código - Versões Antigas`. Subpasta `Financeiro` (arquivo operacional histórico, **só nomes de pastas** — contém NFs,
boletos, extratos e documentos reais, não abertos): Acertos de colaboradores/vendedores 2020–21, Acerto de gravações
(Digital, Polo), Boletos Emitidos Banco Inter, Contas e Bancos de Fornecedores, Contratos Digitalizados, Extratos
(Inter, Caixa, Sicoob — Aquarella Print 2017–2021), Fechamento Mensal de gravadoras (Bom Silk, Impressão Express, JP,
Polo), Licitação (SEST SENAT), Lucro Real, Mapas de transportadoras/fornecedores, Notas Fiscais de Fornecedores (~45
fornecedores, ex.: XBZ, Spot Gifts, NewPen), O.S de Serviços, Pedidos de/para Fornecedores, Planilhas de Gestão (Contas
a Receber, Cheques, Saques, Controle de Fretes, Compras no Débito), Resíduos a Processar 2024/2025.

### NÃO VERIFICADO nesta leitura
- URL/estado do webhook do Asaas em produção; existência do Worker Cloudflare da integração Asaas antiga (FI-25).
- Se `n8n-dispatch`/`n8n-callback`, WhatsApp e Bitrix têm tráfego real em produção.
- Quais faixas de `configuracoes_aprovacao` existem além de R$ 5.000.
- Se `external-data` (CRM `pgxfvjmuubtbowutlide`) é chamado por alguma tela em uso.
- Quanto do drift de 17/11 já foi corrigido; contagens exatas (snapshot aproximado).
- VINDI: confirmado que não há integração; NÃO VERIFICADO se a empresa ainda usa VINDI fora dos sistemas.
