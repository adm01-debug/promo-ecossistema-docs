# C7-A — Planos 01, 03 e 04 do projeto principal (Champions, Supply, Gifts)

- **Fatia:** A (ids `C7-A-NN`).
- **Data:** 08/12/2026.
- **Modo:** só leitura. Nada foi alterado fora deste arquivo. Nenhum `git` que muda estado (só `log`, `merge-base`, `rev-parse`).
- **Fonte:** `~/Acervo-IA/projetos-claude/Ti01/BITRIX 24 - MODELAGEM PROCESSOS - SISTEMAS NOVOS/docs/` (abaixo: `DOCS/`).
- **Comparado com:** `~/projetos/promo-ecossistema-docs/ECOSSISTEMA/` (manual 1.4, `sistemas/`, `capitulos/`, `anexos/`) e com os achados já feitos (`fontes/COB-C*.md`, `fontes/c5-partes/H1.md`, `~/projetos/_tmp/claude/manual/validacao/c5-partes/`).
- **Código conferido (só leitura, árvore de trabalho da `main`):** `Promo_Champions_V2.1` `6a9b7141f4` (07/12), `Promo_Supply_V2` `0d46b801` (07/12), `Promo_Gifts_V4` `3431ceb6c` (08/12).

**Contexto importante:** a COB-C5 (parte H1) já leu os planos de execução E01, E03 e E04. Eles são gerados dos planos 01, 03 e 04 (versão 4.1) e trazem o texto de cada item. Por isso quase todos os itens CH, SU e GI já estão no manual, e os dossiês do Supply e do Gifts citam o plano 03 e o 04 item a item. O que sobrou de novo está nas partes dos planos que **não são itens** (ficha do repositório, "sair do escopo", diagnóstico da cadência, decisões D15/D22) e na conferência com o código de hoje.

---

## 1. Tabela-resumo

| Arquivos na fatia | Lidos inteiros | Lidos por estrutura | Duplicatas (md5) | Excluídos | Segredos |
|---|---|---|---|---|---|
| 3 | 3 (227 + 166 + 115 linhas) | 0 | 0 (md5 único no Acervo: `3a3b7ca2…`, `a1a455df…`, `947d78e5…`) | 0 | Nenhum valor. Só nomes de segredos e URLs de funções sem credencial (plano 01, linha 13) — não copiadas. O plano 04 (GI-24) só diz que existe uma chave de serviço numa variável do n8n, sem o valor |

---

## 2. Arquivo a arquivo

| Arquivo | Como foi lido | Achado? |
|---|---|---|
| `DOCS/claude-planos-01-Promo_Champions_V2.1.md` | Inteiro (§0–§16, CH-01..CH-90) | Sim: C7-A-01, 02, 03, 04, 05, 06, 07 |
| `DOCS/claude-planos-03-Promo_Supply_V2.md` | Inteiro (§0–§17, SU-01..SU-50) | Sim: C7-A-05 (IA do Supply). O resto: nada novo — o dossiê `sistemas/Promo_Supply_V2.md` §2, §3.2 e §8.1 já cita o plano 03 item a item, e as regras de pagamento/comprovante estão no manual pela DD-43 (que revogou a SU-28 "Supply não envia comprovante") |
| `DOCS/claude-planos-04-Promo_Gifts_V4.md` | Inteiro (§0–§12, GI-01..GI-35) | Sim: C7-A-05 (IA do Gifts), C7-A-06 (repo público), C7-A-08. O resto: nada novo — `sistemas/Promo_Gifts_V4.md` §2, §8 e §9 já citam o plano 04 |

---

## 3. Achados

### C7-A-01 — NOVO — O que sai do Champions, o que fica, e como se retira uma tela

- **Fato:** o plano decide quais telas e gatilhos do Champions pertencem a outros sistemas e como tirá-los. **Saem:** catálogo de produtos (`/produtos`) e preço (comparador, evolução de preço, inteligência de preço) → Gifts; fornecedores, previsão de demanda e inteligência de compras → Supply (o cadastro de fornecedor depois passou ao Singu pela D34); estoque (`/estoque`) e os 3 gatilhos que mexem em estoque a cada venda (`tr_manage_stock`, `tr_handle_stock_on_sale`, `tr_update_product_stock`) → Estoki; ICP, pontuação de lead, fonte de leads, deduplicação e `enrich-lead` → Singu/Lux; tela `/bitrix24` → desligar. **Ficam no Champions** (é histórico de venda): curva ABC de clientes, ranking de produtos mais vendidos, mapa de clientes, territórios, comissão, metas, ranking e gamificação. **Regra de retirada:** primeiro sai do menu; os dados ficam só leitura; apagar só depois de 30 dias sem uso **e** com OK do dono.
- **Fonte:** `DOCS/claude-planos-01-Promo_Champions_V2.1.md:70-83` (CH-40 a CH-46); `:62` (CH-33).
- **Conferência no manual:** o manual só diz que essas telas "sobrepõem" Gifts, Supply e Estoki (`sistemas/Promo_Champions_V2.1.md:50-56`; MANUAL linhas 4863 e 4895). Não há a lista do que fica, nem a regra de retirada, nem cartão RB para esconder as telas (os RB do Champions em `anexos/PLANO-REPLICACAO-BITRIX.md` não tratam disso).
- **Código hoje: NÃO EXISTE.** Todas ainda estão no menu: `src/components/layout/sidebar/sidebarMenuData.ts:138,234,349` (Produtos), `:310` (Inteligência de Compras), `:320` (Evolução Preços), `:321` (Comparador de Preços), `:326` (Previsão de Demanda), `:340` (Estoque), `:342` (Deduplicação), `:350` (Fornecedores), `:173,256,305` (Lead Scoring), `:397` (ICP), `:399` (Fonte de Leads). O gatilho `tr_manage_stock` continua no `supabase/schema.sql`.
- **Onde entra:** dossiê `sistemas/Promo_Champions_V2.1.md` §2, depois da lista "Conflitos de responsabilidade" (linha 56); catálogo, Promo Champions, "Divergências entre o desenho-alvo e o código" (MANUAL linha 4895).
- **Texto sugerido:**
  > **O que sai e o que fica (plano 01, CH-40 a CH-46, 26/11/2026):** saem do Champions o catálogo e o preço de produtos (vão para o Gifts), fornecedores, previsão de demanda e inteligência de compras (Supply; cadastro de fornecedor no Singu, D34), o estoque e os 3 gatilhos que mexem em estoque a cada venda (Estoki), ICP, pontuação e fonte de leads, deduplicação e enriquecimento (Singu/Lux) e a tela do Bitrix24. **Ficam** no Champions, por serem histórico de venda: curva ABC de clientes, ranking de produtos mais vendidos, mapa de clientes, territórios, comissão, metas, ranking e gamificação. **Como retirar:** primeiro a tela sai do menu; os dados ficam só para leitura; apagar só depois de 30 dias sem uso e com OK do dono. **[A CONSTRUIR]** — em 07/12/2026 todas essas telas ainda estão no menu (`sidebarMenuData.ts`).

### C7-A-02 — CONTRADIÇÃO — A ponte Champions ↔ Bitrix24 já não roda de hora em hora

- **Fato:** o manual diz que o Champions sincroniza com o Bitrix24 de hora em hora, nos dois sentidos. No código, o agendamento foi **retirado**: a migration `20261209013000_bitrix24_sai_do_cron.sql` desliga o job `bitrix24-sync-hourly` e tira a função da lista de rotinas permitidas; ela diz que em produção o job já era recusado (`internal_edge_job_not_allowed`). As funções e as tabelas do Bitrix continuam no projeto (nada foi apagado). Esse commit (`c3120913e3`, 05/12) já estava na `main` usada pelo dossiê (`358f1da28b`, 06/12). Antes disso, o `PENDENCIAS.md` do próprio repositório (01/12) registra que, sem as credenciais do Bitrix, a sincronização falhava a cada ~17 min e **o CRM não recebia venda nova desde 06/10**. Isso responde o "NÃO VERIFICADO" do cartão RB-193.
- **Fonte:** plano `DOCS/claude-planos-01-Promo_Champions_V2.1.md:76` (CH-40, "desligar") e `:14` (aponta o `PENDENCIAS.md`); código `Promo_Champions_V2.1/supabase/migrations/20261209013000_bitrix24_sai_do_cron.sql:1-35`; `Promo_Champions_V2.1/PENDENCIAS.md:20-24`.
- **Conferência no manual:** `sistemas/Promo_Champions_V2.1.md:454-457` ("[REAL, ainda ligado]… hora em hora"); MANUAL linhas 4880, 4890, 4898; `anexos/PLANO-REPLICACAO-BITRIX.md:339` (RB-193, NÃO VERIFICADO).
- **Aplicação da migration em produção:** NÃO VERIFICADO (sem acesso ao banco nesta leitura).
- **Texto sugerido (substitui o §6.7 do dossiê e as linhas 4880/4890 do catálogo):**
  > **6.7 Bitrix24 — [DESLIGADO no agendamento; funções e tabelas mantidas].** Na `main` desde 05/12/2026 (`supabase/migrations/20261209013000_bitrix24_sai_do_cron.sql`), o job `bitrix24-sync-hourly` foi desagendado e a função saiu da lista de rotinas permitidas; em produção o job já era recusado. Segundo o `PENDENCIAS.md` do repositório (01/12), faltavam as credenciais do Bitrix e o CRM não recebia venda nova desde 06/10. As funções `bitrix24-sync`/`bitrix24-oauth`, a tela `/bitrix24` (rota em `AppRoutes.tsx:956`, fora do menu) e as tabelas continuam no projeto até a remoção ser decidida pelo dono (plano CH-40). Aplicação da migration em produção: NÃO VERIFICADO.

### C7-A-03 — COMPLEMENTO — No Champions, nenhum e-mail sai sem o remetente que o dono precisa escolher

- **Fato:** todo e-mail do Champions passa pela função `send-transactional-email`, inclusive a **proposta ao cliente** (`send-quote-to-client` chama essa função). Sem a variável do remetente (`BULK_EMAIL_FROM`; os alertas usam `ALERT_FROM_EMAIL`), ela responde erro 503 `email_provider_not_configured` e **nenhum e-mail sai**: proposta, cadência, alerta, churn, relatório agendado. A chave da Resend já existe; falta o **dono decidir qual remetente usar** e verificar o domínio na Resend. O mesmo arquivo lista mais 3 pendências que só o dono resolve: canal Slack de alerta (o alerta de saúde do banco está "cego"), chave da IA para o briefing executivo e o helpdesk, e credenciais de helpdesk.
- **Fonte:** plano `DOCS/claude-planos-01-Promo_Champions_V2.1.md:14` e `:67` (CH-38: verificar segredos ausentes); código `Promo_Champions_V2.1/supabase/functions/send-transactional-email/index.ts:235-239`, `send-quote-to-client/index.ts:218`; `Promo_Champions_V2.1/PENDENCIAS.md:25-37` (01/12). Estado dos segredos em produção: NÃO VERIFICADO por mim (fonte é o arquivo do repositório).
- **Conferência no manual:** o dossiê diz "E-mail — [REAL em código]" (`sistemas/Promo_Champions_V2.1.md:448-452`) e o catálogo marca o e-mail da proposta como [CONSTRUÍDO] (MANUAL linha 4877); nenhum arquivo do manual cita `BULK_EMAIL_FROM`, remetente ou domínio verificado.
- **Onde entra:** dossiê Champions §6.6 (linha 448) e catálogo, linha de "Sai | Cliente | Proposta" (MANUAL 4877); lista de pendências do dono (Parte 9).
- **Texto sugerido:**
  > **Pendência do dono — remetente do e-mail do Champions:** todo e-mail do Champions (proposta ao cliente, cadência, alertas, churn, relatórios) passa pela `send-transactional-email`, que exige o remetente configurado (`BULK_EMAIL_FROM`; alertas: `ALERT_FROM_EMAIL`). Sem ele a função responde 503 e nada sai (`send-transactional-email/index.ts:235-239`). A chave da Resend já existe; falta o dono escolher o remetente e verificar o domínio na Resend (`PENDENCIAS.md` do repositório, 01/12/2026). Também pendentes, pela mesma fonte: canal Slack dos alertas de saúde do banco e chave de IA do briefing executivo e do helpdesk.

### C7-A-04 — COMPLEMENTO — Telas que gravam regras que nenhuma rotina lê

- **Fato:** o plano mostra que algumas telas de automação do Champions gravam configuração que o motor não usa. Conferido hoje: (a) a tela `/automacoes` grava regras na tabela `workflow_rules`, mas **só a própria tela lê** essa tabela — nenhuma função nem gatilho do banco a usa; (b) os limites de contato por vendedor (máximo de ligações e de mensagens por dia, intervalo mínimo entre contatos), gravados pela tela de regras de frequência, **não são lidos** por nenhuma função do servidor (a cadência só respeita o limite por minuto). O plano mandava esconder `/workflows` e `/automacoes` com aviso "em migração" (CH-50) e aplicar os limites (CH-52); as duas telas continuam no menu. Melhorou: o executor de `/workflows` (`workflow-executor`) hoje grava de verdade (o plano dizia que só simulava).
- **Fonte:** plano `DOCS/claude-planos-01-Promo_Champions_V2.1.md:87`, `:91` (CH-50), `:93` (CH-52). Código: `src/hooks/useWorkflowRules.ts:123-208` (único leitor/escritor de `workflow_rules`; busca em `supabase/functions` e `supabase/migrations` sem leitor); limites só em `src/components/cadences/ContactRulesDialog.tsx` e `src/components/sales/cadence/ContactFrequencyRules.tsx` (busca de `max_calls_per_day` em `supabase/functions` = 0); menu `src/components/layout/sidebar/sidebarMenuData.ts:126,195,378` (Automações), `:384` (Workflow Builder), `:426` (Workflows); `supabase/functions/workflow-executor/index.ts:146-160` (grava de verdade).
- **Conferência no manual:** o dossiê só marca as telas de automação como [PARCIAL] (`sistemas/Promo_Champions_V2.1.md:130`); nada sobre regras gravadas sem efeito.
- **Onde entra:** dossiê Champions §3.1 (linha 130) e §8 (lacunas, nova linha); catálogo, módulo "Prospecção e cadências" (MANUAL 4857).
- **Texto sugerido:**
  > **Configurações sem efeito (07/12/2026):** a tela `/automacoes` grava regras em `workflow_rules` que nenhuma rotina lê (só a própria tela, `useWorkflowRules.ts`), e os limites de contato por vendedor (ligações e mensagens por dia, intervalo mínimo) ficam gravados sem que a cadência os respeite. O gestor pode configurar e nada acontece. Pelo plano (CH-50/CH-52), essas telas saem do menu com aviso "em migração" até o porte do Sales Machine (plano-D21) trazer os limites por número do vendedor. **[DEFEITO]**

### C7-A-05 — COMPLEMENTO — IA pelo Fator X: o que fazer quando o Fator X cai, e onde a IA ainda vai direto

- **Fato:** a decisão D22 (26/11) diz que o Champions **não escreve gateway de IA próprio: é cliente do `llm-gateway` do Fator X**, com chave e orçamento por sistema. O módulo comum de IA do Champions vira só um cliente assinado e, se o Fator X estiver fora, **o pedido de IA vai para uma fila (`ai_jobs`) e o sistema segue funcionando sem IA** — nunca chama o provedor direto. Hoje os três sistemas da fatia chamam o OpenRouter direto: Champions (`supabase/functions/_shared/ai-gateway.ts:1-11`, "Chat e embeddings apontam para o OpenRouter"), Supply (`supabase/functions/_shared/ai_gateway.ts:12`) e Gifts (ex.: `supabase/functions/kit-ai-builder`, `comparison-ai-advisor`, `market-intelligence-insights`). Nenhum dos três cita o Fator X para IA de texto (busca `fator.?x|llm-gateway`: Champions 0, Supply 0; no Gifts só 2 funções de busca visual).
- **Fonte:** plano `DOCS/claude-planos-01-Promo_Champions_V2.1.md:165` (CH-31 alterado, D22); `DOCS/claude-planos-03-Promo_Supply_V2.md:123` (D27, bot do Fator X lê a resposta do fornecedor); `DOCS/claude-planos-04-Promo_Gifts_V4.md:91` (GI-26, NCM pelo Fator X).
- **Conferência no manual:** a regra geral está (MANUAL linha 146; `anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:122`, FA-23), mas **não a regra de queda** ("Fator X fora → fila e segue sem IA; nunca provedor direto"), que só existe para o Zapp (MANUAL 5399). A matriz lista "Promo Champions → Lovable AI Gateway / OpenRouter — [CONSTRUÍDO, SEM TESTE]" sem dizer que contraria a D22 (MANUAL 8226).
- **Onde entra:** FA-23 (coluna "o que fazer"); `capitulos/B-MATRIZ-DE-INTEGRACOES.md` linha 438 (= MANUAL 8226); dossiê Champions §6.8 (linha 470).
- **Texto sugerido:**
  > **Regra de queda da IA (plano-D22, 26/11/2026):** cada sistema chama a IA só pelo `llm-gateway` do Fator X, com chave e orçamento próprios. Se o Fator X estiver fora, o pedido de IA entra numa fila e o sistema **continua funcionando sem IA**, com aviso; nunca chama o provedor direto. **Hoje (07–08/12/2026):** Champions, Supply e Gifts chamam o OpenRouter direto (`Champions _shared/ai-gateway.ts:1-11`, `Supply _shared/ai_gateway.ts:12`, várias funções do Gifts) — **[DEFEITO]** frente à D22.

### C7-A-06 — COMPLEMENTO — Repositório público: o dono já decidiu em 26/11 (D15)

- **Fato:** na D15 (26/11/2026) o dono decidiu **manter os repositórios públicos** (no plano do Gifts: "público por decisão do dono, sem verba para privado") e **fazer o upgrade do plano do Supabase**. A consequência vira regra de trabalho: antes de qualquer PR nova, conferir que nenhum segredo, URL interna ou CNPJ real está no repositório; o `.env.example` só leva nomes; nenhum segredo, chave ou URL de webhook com token em código, teste, dado de teste ou documento. Sobre o upgrade: o "teto de 100 funções" que justificava a D15 no Champions foi medido como falso em 01/12 (175 funções no repositório e 175 publicadas).
- **Fonte:** `DOCS/claude-planos-01-Promo_Champions_V2.1.md:171` (D15) e `:118`; `DOCS/claude-planos-04-Promo_Gifts_V4.md:7`; `Promo_Champions_V2.1/PENDENCIAS.md:15` (175 × 175, 01/12).
- **Conferência no manual:** a FA-02 trata o assunto como decisão de custo ainda aberta e recomenda tornar privados os repositórios com dado de cliente, folha e dinheiro (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:24` e `:85`; MANUAL 10571). Nenhum arquivo do manual cita a D15 nem a regra de checagem antes da PR.
- **Classificação:** não é erro do manual — é uma decisão de 26/11 que o manual não registrou. A recomendação da FA-02 pode continuar, mas como **pedido de revisão** de uma decisão já tomada.
- **Onde entra:** FA-02 (`anexos/FALHAS-E-LACUNAS-DA-ARQUITETURA.md:85`) e o item 7 da tabela de pendências do dono (MANUAL 10571); Parte 10 (decisões).
- **Texto sugerido (acrescentar à FA-02):**
  > **Decisão já tomada (plano-D15, 26/11/2026):** os repositórios continuam públicos por falta de verba, e o plano do Supabase seria ampliado. Regra que vale enquanto isso: antes de qualquer PR, conferir que nenhum segredo, URL interna ou CNPJ real está no repositório; `.env.example` só com nomes; nada de chave ou URL de webhook com token em código, teste ou documento. A recomendação desta FA (tornar privados os repositórios com dado de cliente, folha e dinheiro) é um **pedido para o dono rever a D15**. O "teto de 100 funções" do Champions foi medido como falso em 01/12 (175 publicadas; `PENDENCIAS.md:15` do repositório).

### C7-A-07 — DIVERGÊNCIA HISTÓRICA (com lacuna) — Comissão quando o cliente devolve ou troca depois da entrega

- **Fato:** a versão 2 do plano (CH-69) previa, na troca ou devolução pós-venda, o **estorno da comissão**. A regra final do dono (D10 = RN-02, 26/11) diz que o **único** estorno é o cancelamento depois que a comissão consolidou (15 dias), e que redução de quantidade ou valor (`pedido.alterado`) não mexe na comissão. O plano 01 mantém as duas frases, e o manual segue a D10 (DD-21). Mas o manual **não diz** o que acontece com a comissão quando o cliente **devolve tudo** depois da entrega, nem quando o defeito (RN-26) vira **nota de crédito**: é "cancelamento depois" (estorno total) ou "redução de valor" (sem estorno)?
- **Fonte:** `DOCS/claude-planos-01-Promo_Champions_V2.1.md:149` (CH-69, v2) × `:164` (CH-22 v3, D10 final) e `:207` (CH-84, RN-26: decisão vira `pedido.alterado` ou nota de crédito).
- **Conferência no manual:** DD-21 (MANUAL 10616) e P44 (MANUAL 865) não citam devolução nem nota de crédito; "Defeito depois da entrega (RN-26)" (MANUAL 896) não fala da comissão.
- **Onde entra:** Parte 10, DD-21 (como pergunta ao dono) e P44.
- **Texto sugerido:**
  > **Divergência histórica:** o plano de 25/11 (CH-69) mandava estornar a comissão em troca ou devolução pós-venda; vale a D10/RN-02 de 26/11 (só o cancelamento depois de consolidada estorna). **Pergunta ao dono:** devolução total depois da entrega conta como "cancelamento depois" (estorno total no mês) ou como redução de valor (sem estorno)? E a nota de crédito por defeito (RN-26) mexe na comissão? Hoje o manual não responde.

### C7-A-08 — COMPLEMENTO — Gifts: o PDF da proposta tem trava de qualidade na esteira de testes

- **Fato:** o Gifts tem um teste automático que barra mudança que estrague o PDF da proposta (`pdf-quality.yml`, com testes visuais), e o plano fixa a regra "não regredir": PR que aumenta erro de TypeScript ou de ESLint ou quebra o teste do PDF não entra. Estado registrado no plano (outubro): TypeScript de 337 para 0 erros (PR #619), ESLint de 73 para 7 (congelado), RLS em 100% das tabelas, 5 travas de CI. O arquivo existe hoje: `Promo_Gifts_V4/.github/workflows/pdf-quality.yml`.
- **Fonte:** `DOCS/claude-planos-04-Promo_Gifts_V4.md:8` e `:67`; GI-16 (`:37`).
- **Conferência no manual:** nenhum arquivo cita `pdf-quality` (busca = 0). O dossiê descreve o PDF em §3.6 (`sistemas/Promo_Gifts_V4.md:194`) sem a trava.
- **Onde entra:** dossiê Gifts §3.6 (linha 194) ou §3.10 (linha 265).
- **Texto sugerido:**
  > **Trava de qualidade do PDF:** a esteira de testes do Gifts tem o `pdf-quality.yml`, com testes visuais do PDF da proposta. Regra do plano 04: PR que aumenta erro de TypeScript ou de ESLint, ou que quebra esse teste, não entra (estado de outubro/2026: TypeScript com 0 erro, ESLint congelado em 7 avisos, RLS em 100% das tabelas).

---

## 4. Conferência dos itens dos planos com o código (07–08/12/2026)

Só os itens com efeito de negócio. EXISTE = feito na `main`; PARCIAL = parte feita; NÃO EXISTE = busca sem resultado. Itens que o manual já marca com o mesmo estado e a mesma prova não geraram achado.

### Plano 01 — Promo Champions V2.1

| Item | Estado | Evidência |
|---|---|---|
| CH-01 ciclo de crédito (ida e volta) | EXISTE (código) | `supabase/functions/credit-dispatch`, `receive-credit-decision/index.ts`; `src/hooks/admin/useCreditAnalysis.ts` |
| CH-02 crédito além da 1ª venda | NÃO EXISTE | só `aguardando_credito` na 1ª venda (`supabase/functions/credit-dispatch`, migration `20261128130000`); RB-023 no manual |
| CH-03 estado do crédito para o vendedor, com "reenviar" | PARCIAL | selo em `src/components/orders/orderHelpers.ts`; "reenviar solicitação" = 0 resultados |
| CH-04 formalização por e-mail do cliente | NÃO EXISTE | `formaliz` = 0 em `src` e `supabase` |
| CH-05 desmembrar só depois de crédito e formalização | NÃO EXISTE | gatilho `trg_supply_enqueue_from_order_item` segue em `20261126090000_champions_supply_outbox.sql` |
| CH-06 faturamento e entrega vindos do Singu | NÃO EXISTE | nenhuma chamada ao Singu |
| CH-07 mesmo número e `order_item_id` em todo evento | PARCIAL | só no envio ao Supply (`supabase/functions/supply-dispatch/index.ts`) |
| CH-08 grupo de produção e gravação no item | NÃO EXISTE | `grupo_producao` = 0 |
| CH-10 despacho ao Design | NÃO EXISTE | nenhum destino "design" |
| CH-11 fila única de saída/entrada | NÃO EXISTE | `integration_outbox`/`integration-inbound` = 0 (há `webhook_outbox` genérico) |
| CH-12 linha do tempo por eventos | PARCIAL | `order_status_events` em `src/hooks/orders/useOrder.ts` |
| CH-14 pedido de mudança | NÃO EXISTE | 0 resultados |
| CH-15/CH-16 proposta pelo Zapp; tirar Z-API/Twilio/Meta da tela | NÃO EXISTE | `zapp` = 0 |
| CH-17 cadência 4/24/48 h | NÃO EXISTE | só em migrations de ledger; RB-043 |
| CH-18 motivo de perda obrigatório | EXISTE | `src/components/pipeline/motivoDePerda.ts`, `MotivoDePerdaDialog.tsx` (#1081, 07/12) |
| CH-20 pós-venda ao entregar | PARCIAL | `supabase/functions/csat-ces-trigger` existe; sem evento de entrega |
| CH-25 XSS do briefing executivo | EXISTE (corrigido) | `src/components/executive-briefing/BriefingNarrative.tsx:1,27` usa `react-markdown` |
| CH-27 feed de ligação inventado | EXISTE (corrigido) | `src/hooks/conversational/useLiveIntelligenceFeed.ts:1-25` lê `call_insights` e `competitor_mentions` |
| CH-28 reações sorteadas na Arena | EXISTE (corrigido de outro jeito) | o selo sorteado foi retirado e o nível vem das metas (`src/components/arena/progressoDaArena.ts:1-10`); não usa `feed_reactions` como o plano pedia |
| CH-29 assinatura digital | PARCIAL | botão responde "indisponível até haver integração" (`src/hooks/useDigitalSignatures.ts:36-37,125-140`); sem provedor |
| CH-30 agenda Google/Outlook | NÃO EXISTE | 0 resultados |
| CH-31 IA pelo Fator X | NÃO EXISTE | ver C7-A-05 |
| CH-34 servidor MCP do CRM | NÃO EXISTE | `supabase/functions/mcp` não existe |
| CH-38(a) funções acima do teto | EXISTE (resolvido) | `PENDENCIAS.md:15` (175 × 175) |
| CH-40 Bitrix | PARCIAL | cron retirado (C7-A-02); funções e rota ficam |
| CH-41..46 telas fora do escopo | NÃO EXISTE | ver C7-A-01 |
| CH-50 esconder `/workflows` e `/automacoes` | NÃO EXISTE | ver C7-A-04 |
| CH-52 limites de contato por vendedor | NÃO EXISTE (só tela) | ver C7-A-04 |
| CH-53 dias úteis e feriados | NÃO EXISTE | 0 resultados (dono do calendário passou ao DP V3 pela DEC-02) |
| CH-54 resposta de férias | NÃO EXISTE | 0 resultados |
| CH-55..61 / D21 porte do Sales Machine | NÃO EXISTE | `tick-cadence`, `journey_*`, `sender_health` = 0 |
| CH-58 consentimento | PARCIAL | `consent_records` existe (`supabase/schema.sql`) |
| CH-64 funções de ranking do banco antigo | NÃO EXISTE | `ranking_vendas`/`parabens_enviados` = 0 |
| CH-71 painel de saúde das integrações | PARCIAL | `integration_health_checks` de conexões (`src/hooks/admin/useIntegrationConnections.ts`), não da fila entre sistemas |
| CH-72/CH-83 lead do Hello/Zapp na fila do gestor | NÃO EXISTE | `lead.criado` = 0 |
| CH-73 pedido pai/filho e margem | NÃO EXISTE | 0 resultados |
| CH-76 cadastro rápido no Singu | NÃO EXISTE | 0 resultados |
| CH-77 apuração mensal da comissão | NÃO EXISTE | `comissao.apurada` = 0 |
| CH-78/SU-39 item indisponível | NÃO EXISTE | `compra.indisponivel` = 0 nos dois repositórios |
| CH-79 `registrar_pedido_erp` no Singu | NÃO EXISTE | 0 resultados (manual já diz) |
| CH-80 comissão do SDR pelo crédito do Singu | NÃO EXISTE | `sdr_credito_id` = 0 |
| CH-85/86 cota de IA e "Minha IA" | NÃO EXISTE | 0 resultados |
| Acesso pelo DP V3 (`acesso.provisionar`) | NÃO EXISTE | 0 resultados |

### Plano 03 — Promo Supply V2

| Item | Estado | Evidência |
|---|---|---|
| SU-01 uma solicitação por item (`order_item_id`, finalidade) | NÃO EXISTE | `supabase/functions/receive-os-sync/mapping.ts:15,210` usa `external_ref = os_id`; `order_item_id` = 0 |
| SU-02 grupo, prioridade e tiragem no item | NÃO EXISTE | `mapping.ts:13,111,198` grava `prioridade: "alta"` para tudo; `grupo_producao` = 0 |
| SU-04 aviso ao comprador | PARCIAL | `supabase/functions/send-push-notification` existe; sem ligação ao evento do Champions |
| SU-05 status de volta ao Champions | NÃO EXISTE | `process-outbox` existe, sem destino Champions (dossiê §8.2) |
| SU-08/09/10 cotação automática, envio pelo Zapp, critério gravado | PARCIAL | escolha com justificativa (`src/pages/cotacao/Cotacao.tsx:164-166`); envio e geração automática = 0 |
| SU-14/SU-38 homologação com trava e provisória | NÃO EXISTE | só qualificação por score (dossiê §3.2) |
| SU-17 consulta antes de reenviar | NÃO EXISTE | `xbz_pedido_buscar` = 0 |
| SU-20 status XBZ/SPOT pelo app | PARCIAL | `xbz-sync-pedidos` existe (cron 30 min; o plano pedia 15 min em horário comercial); parado desde 04/12 (dossiê) |
| SU-21/SU-36 cancelamento com retorno da importadora | NÃO EXISTE | `cancelamento_solicitado` = 0 |
| SU-22 arquivo final obrigatório | NÃO EXISTE | 0 resultados |
| SU-23/SU-27 pagamento em parcelas pedido ao Finance | NÃO EXISTE | `pagamento.solicitado` = 0 (Supply ainda paga: dossiê §8.2) |
| SU-24/25/26 ficha técnica, piloto, O.S. da gravadora | NÃO EXISTE | só status `primeira_peca` |
| SU-29 coleta ao Loggi | NÃO EXISTE | `coleta_autorizada` = 0 |
| SU-37 OC pelo modelo `vendas.ordens_compra` | NÃO EXISTE | 0 resultados |
| SU-40 `compra.criada` | NÃO EXISTE | 0 resultados |
| SU-41 compra interna com centro de custo | PARCIAL | centro de custo existe (`src/components/compras/solicitacao/SolicitacaoFormSteps.tsx`); evento ao Finance não |
| SU-42 ocorrência de fornecedor (OCF) | NÃO EXISTE | 0 resultados |
| D34 Singu mestre de fornecedor | NÃO EXISTE | `singu` só em teste e em `punchout-receive` |

### Plano 04 — Promo Gifts V4

| Item | Estado | Evidência |
|---|---|---|
| GI-01 grupo de produção no produto | PARCIAL | campo "Modo de Fornecimento" com Pronta Entrega Liso / Fabricado Personalizado / Fabricado Liso (`src/components/admin/products/sections/ProductInfoSection.tsx:257-273`); não vai no envio ao Champions |
| GI-02/GI-05 liso × fabricado e gravação no envio | NÃO EXISTE | `quote-sync-promo-champions` manda só cabeçalho (dossiê §8) |
| GI-03 fornecedores por SKU para o Supply | NÃO EXISTE | 0 resultados |
| GI-06 tiragem +2% | NÃO EXISTE | só calculadora de preço por tiragem; sem `1,02` no orçamento |
| GI-11..14 ciclo de layout com o Design | NÃO EXISTE | 0 resultados |
| GI-16 PDF da proposta com trava de qualidade | EXISTE | `.github/workflows/pdf-quality.yml` (C7-A-08) |
| GI-19 lembrete de follow-up no Gifts | EXISTE (a reduzir) | `quote-followup-reminders` |
| GI-24 chave de serviço no n8n | NÃO VERIFICADO | `SUPABASE_KEY` = 0 no repo (a chave estava no n8n, fora do repo) |
| GI-28 validade de 7 dias | NÃO EXISTE na `main` | `src/hooks/quotes/useQuoteBuilderState.helpers.ts:516` usa 30 dias; PR #4537 aberta (manual já diz) |
| GI-30 modo fiscal obrigatório | NÃO EXISTE | `modo_fiscal` = 0 |
| GI-26 NCM | PARCIAL | NCM no catálogo (161 arquivos); sem Fator X |
| Bitrix (`sync-quote-bitrix`) | PARCIAL | funções ainda no repo; botão desligado em 28/11 (manual já diz) |

---

## 5. O que foi conferido e não deu achado (nada novo)

- Papel e fronteiras dos três sistemas (plano 01 §0, 03 §0, 04 §0): já nos dossiês (§2 de cada um).
- Crédito, formalização, pedido de mudança, cancelamento por fase, comissão em 15 dias, desconto acima de 15 %, validade de 7 dias, modo fiscal, peça piloto, lead em 1 h útil e volta ao gestor em 15 dias, ausência e desligamento do vendedor, presente do comprador, filial, perfil do comprador (SPA 1954), Item | Negócio (SPA 2054), SDR (SPA 2010): já no manual (COB-C5 H1 e DDs).
- Envio de e-mail pelo Gmail do vendedor via Zapp (CH-63) e calendário no Champions (CH-53): divergências históricas já registradas (DD-03, DEC-02).
- Comprovante ao fornecedor (SU-28 "Supply não envia"): revogado pela DD-43, já no manual.
- Gamificação do n8n e funções de ranking do banco antigo (CH-64..66): já no manual (Parte 8-B, ranking_vendas).
- SPAs 1370, 2074, 1806, 1320, 1440, 1444, 1998, 2018, 1466 (SU-44..50, GI-34/35): já no manual pelo plano 24 e pelos anexos do Bitrix.
- "Migram os 1.320 fornecedores do Bitrix" (plano 03, linha 8): o número parece ser o id da SPA 1320 (591 itens); o Singu tem 754 fornecedores (dossiê Singu). Sem fato novo.
